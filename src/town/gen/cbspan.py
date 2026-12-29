"""Where one way crosses over another in Clydebank: bridges (the ground is the lower level, the deck is built above it) and tunnels (the ground is the upper level, a floor runs under it)."""
from base import *; import lid
from shapely.ops import linemerge, substring
def gd(p): p = np.atleast_2d(np.asarray(p, float)); return lid.gd_at(p[:, 0], p[:, 1])
def nd(p): p = np.atleast_2d(np.asarray(p, float)); return lid.nd_at(p[:, 0], p[:, 1])
Y_ = lambda m: (m - 57.5) * S
def ext(l, d):
    """a line carried on d units past both ends"""
    c = np.array(l.coords)[:, :2]; a = c[0] - c[1]; b = c[-1] - c[-2]; return LineString([c[0] + a / np.linalg.norm(a) * d, *c, c[-1] + b / np.linalg.norm(b) * d])
def prof(l, n=None):
    n = n or max(3, int(l.length / 2)); t = np.linspace(0, l.length, n); p = np.array([l.interpolate(q).coords[0][:2] for q in t]); return t, p
FOOTK = ('footway', 'path', 'cycleway', 'steps', 'pedestrian', 'bridleway')
def _ways():
    out = []
    for t, i, g, p in cbmap.RAW:
        if t != 'w' or len(p) < 2: continue
        h, r, w = g.get('highway'), g.get('railway'), g.get('waterway')
        if not (h or r in ('rail', 'abandoned', 'disused') or w in ('canal', 'river', 'stream', 'drain')): continue
        if h in ('street_lamp', 'proposed', 'platform') or r and not h and r not in ('rail', 'abandoned', 'disused'): continue
        l = LineString(W2(p))
        if not l.intersects(FULL) or not newside(l.interpolate(.5, normalized=True).x, l.interpolate(.5, normalized=True).y): continue
        k = 'foot' if h in FOOTK else 'road' if h else 'rail' if r == 'rail' else 'oldrail' if r else 'canal' if w == 'canal' else 'burn'; hw = cbmap.width(g) if k == 'road' else None; w_ = (hw[0] if hw else 1.4 if k == 'foot' else 2.2 if k == 'rail' else 2.5 if k == 'oldrail' else 5.5 if k == 'canal' else 1.2); out.append(dict(id=i, k=k, l=l, w=w_, side=hw[1] if hw else 0, g=g, br=g.get('bridge', 'no') not in ('no',), tun=g.get('tunnel', 'no') not in ('no', 'building_passage'), lay=g.get('layer', '0'), name=g.get('name', '')))
    return out
SKIP = {3758958, 216151933, 59232813, 59233241, 1216271728, 1552289646,      # the Erskine Bridge is built on its own
        1385084274, 122301276, 131414190, 122301275, 62046633, 292287929, 62046736, 292287926}
def _spans():
    W_ = _ways(); T = STRtree([w['l'] for w in W_]); B, U = [], []
    for w in W_:
        if w['id'] in SKIP or not (w['br'] or w['tun']) or w['k'] in ('burn', 'canal'): continue
        if w['k'] == 'oldrail': continue
        low = [W_[j] for j in T.query(w['l'].buffer(1)) if W_[j] is not w and W_[j]['l'].crosses(w['l']) and W_[j]['id'] not in SKIP]
        if w['br']:
            low = [o for o in low if not o['br'] and o['k'] != 'oldrail' or o['br'] and int(float(o['lay'] or 0)) < int(float(w['lay'] or 1))]
            if not low: continue
            half = (w['w'] + (1.95 if w['side'] else .35)) * S; l = ext(w['l'], .1); e = ext(w['l'], 4.); a, b = gd(e.coords[0])[0], gd(e.coords[-1])[0]; t, p = prof(l, 9); g_ = gd(p); n_ = nd(p); top = g_ + np.where(n_ < 9.5, n_, 0); lowg = min(np.nanmin(gd(np.array(o['l'].coords))) if 0 else 1e9 for o in low) if 0 else None
            if w['k'] == 'foot': mid = float(np.nanmedian(top[3:6])) if np.nanmedian(n_[3:6]) > 2 else float(np.nanmedian(g_[3:6]))
            else: mid = float(np.nanmedian(g_[3:6] + np.where(n_[3:6] < .35, n_[3:6], 0)))
            a_, b_ = float(np.nanmedian(gd(prof(LineString([e.coords[0], l.coords[0]]), 4)[1]))), float(np.nanmedian(gd(prof(LineString([l.coords[-1], e.coords[-1]]), 4)[1]))); lin_ = (a_ + b_) / 2
            if w['k'] != 'foot' and abs(mid - lin_) > 1.2: mid = lin_
            if w['k'] == 'rail': a_ = max(a_, mid - .4); b_ = max(b_, mid - .4)
            if w['k'] == 'foot' and mid > max(a_, b_) + 1.2: a_ = max(a_, mid - .3); b_ = max(b_, mid - .3)
            B.append(dict(id=w['id'], k=w['k'], l=w['l'], half=half, w=w['w'] * S, side=w['side'], h=(a_, mid, b_), low=[(o['id'], o['k'], o['l'], o['w'] * S, o['side']) for o in low], name=w['name'], g=w['g']))
        else:
            e = ext(w['l'], 3.); a_, b_ = float(np.nanmedian(gd(prof(LineString([e.coords[0], w['l'].coords[0]]), 4)[1]))), float(np.nanmedian(gd(prof(LineString([w['l'].coords[-1], e.coords[-1]]), 4)[1])))
            if w['k'] == 'rail' or np.isnan(a_ + b_): continue
            U.append(dict(id=w['id'], k=w['k'], l=w['l'], half=(w['w'] + (1.2 if w['side'] else .3)) * S, w=w['w'] * S, side=w['side'], h=(a_, b_), name=w['name'], g=w['g']))
    return B, U
BRIDGES, TUNNELS = cached('spans', _spans)
FIXH = {118929627: (10.1, 10.55, 10.1)}                # the survey saw the canopy over the shopping centre's canal bridge, not its deck
for _b in BRIDGES: _b['h'] = FIXH.get(_b['id'], _b['h'])
def deckh(b, x, z):
    """height of a deck (world units) at a point"""
    l = b['l']; t = l.project(Point(x, z)) / max(l.length, 1e-6); a, m, e = b['h']; return Y_(a + (m - a) * t * 2 if t < .5 else m + (e - m) * (t * 2 - 1))
def floorh(u, x, z): l = u['l']; t = l.project(Point(x, z)) / max(l.length, 1e-6); return Y_(u['h'][0] + (u['h'][1] - u['h'][0]) * t)
def corridors():
    """[(polygon, line, [(distance, metres)...])]: strips under the bridges that go down to the lower way's own level"""
    out = []
    for b in BRIDGES:
        dk = b['l'].buffer(b['half'] + .4, cap_style=2)
        for i, k, l, w, side in b['low']:
            if k in ('canal',): continue
            wd = w + (1.95 * S if side else .4); g = l.buffer(wd, cap_style=2).intersection(dk); 
            if g.is_empty: continue
            x = l.intersection(dk); x = x if x.geom_type == 'LineString' else max(x.geoms, key=lambda q: q.length) if hasattr(x, 'geoms') and len(x.geoms) and x.geoms[0].geom_type == 'LineString' else None
            if x is None or x.length < .3: continue
            d0, d1 = sorted((l.project(Point(x.coords[0])), l.project(Point(x.coords[-1])))); m_ = 3.2 if k != 'burn' else 2.; q0, q1 = l.interpolate(max(0, d0 - m_)), l.interpolate(min(l.length, d1 + m_)); a, e = gd((q0.x, q0.y))[0], gd((q1.x, q1.y))[0]
            top = b['h'][1]; clr = {'rail': 4.6, 'road': 4.4, 'foot': 2.5, 'burn': 1.2}[k] if b['k'] != 'foot' or 1 else 2.5; a = a if np.isfinite(a) and a < top - clr * .55 else top - clr; e = e if np.isfinite(e) and e < top - clr * .55 else top - clr; out.append((g, l, d0 - m_, d1 + m_, float(a), float(e), k, b['id']))
    return out
CORR = cached('corr', corridors)
if __name__ == '__main__':
    for b in BRIDGES: print(b['id'], b['k'], b['name'][:22], 'len%.0f half%.1f' % (b['l'].length, b['half']), [round(v, 1) for v in b['h']], [(k, round(w, 1)) for i, k, l, w, s in b['low']], [(k, round(a, 1), round(e, 1)) for g, l, d0, d1, a, e, k, i in CORR if i == b['id']])
    print('TUN'); [print(u['id'], u['k'], u['name'][:20], round(u['l'].length), [round(v, 1) for v in u['h']]) for u in TUNNELS]
