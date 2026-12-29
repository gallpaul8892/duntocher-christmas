# ================================================= bridges: deck, parapets, piers and the walls they land on. The ground beneath already runs at the lower way's level
import cbspan as SP
def footprof(b):
    """a footbridge's own ups and downs, as the survey measured them"""
    l = b['l']; n = max(4, int(l.length / 1.5)); d = np.linspace(0, l.length, n + 1); p = np.array([l.interpolate(t).coords[0][:2] for t in d]); g = SP.gd(p); h = np.nan_to_num(SP.nd(p)); h = np.where(h < 11, h, np.nan); y = g + h; k = np.arange(len(y)); ok = np.isfinite(y); y = np.interp(k, k[ok], y[ok]); from scipy.ndimage import median_filter, gaussian_filter1d; y = median_filter(y, 5, mode='nearest'); y = gaussian_filter1d(y, 1.4, mode='nearest'); return d, y
def deck_of(b):
    """[(distance, world height)] along the deck"""
    if b.get('prof'): return b['prof']
    l = b['l']
    if b['k'] == 'foot':
        d, y = footprof(b); y = SP.Y_(y if b['id'] not in SP.FIXH else np.interp(d, [0, b['l'].length / 2, b['l'].length], SP.FIXH[b['id']])); e0, e1 = hgt.h1(*l.coords[0][:2]) + KH, hgt.h1(*l.coords[-1][:2]) + KH; own = [q for q in SP.BRIDGES if q is not b and q['k'] == 'foot']
        for k, (e, end) in enumerate(((e0, l.coords[0]), (e1, l.coords[-1]))):          # it meets the ground, or the deck of the next one along
            o = next((q for q in own if q['l'].distance(Point(end)) < 1.2), None)
            if o is not None and o['id'] < b['id']: dd, yy = zip(*deck_of(o)); e = float(np.interp(o['l'].project(Point(end)), dd, yy))
            i = 0 if k == 0 else -1; t = np.clip((d if k == 0 else l.length - d) / min(7., l.length * .4), 0, 1); y = y * t + e * (1 - t)
        lo = np.array([hgt.h1(*l.interpolate(t).coords[0][:2]) + KH + .02 for t in d]); y = np.maximum(y, lo); b['prof'] = [(float(a), float(c)) for a, c in zip(d, y)]
    else:
        n = max(4, int(l.length / 3)); d = np.linspace(0, l.length, n + 1); b['prof'] = [(float(t), float(SP.deckh(b, *l.interpolate(t).coords[0][:2]))) for t in d]
    return b['prof']
def _sect(b):
    """cross-sections along the deck: distance, centre, sideways direction (mitred), height"""
    l = b['l']; pr = deck_of(b); c = np.array(l.coords)[:, :2]; cd = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); D_ = sorted({round(t, 3) for t, _ in pr} | {round(float(t), 3) for t in cd}); D_ = [t for i, t in enumerate(D_) if i == 0 or t - D_[i - 1] > .02 or i == len(D_) - 1]; dd, yy = zip(*pr); out = []
    for t in D_:
        p = np.array(l.interpolate(t).coords[0][:2]); a, e = np.array(l.interpolate(max(0, t - .05)).coords[0][:2]), np.array(l.interpolate(min(l.length, t + .05)).coords[0][:2]); u0 = (p - a) if t > .06 else (e - p); u1 = (e - p) if t < l.length - .06 else u0; u0 = u0 / (np.linalg.norm(u0) + 1e-9); u1 = u1 / (np.linalg.norm(u1) + 1e-9); m = u0 + u1; m = m / (np.linalg.norm(m) + 1e-9); k = 1 / max(.5, float(m @ u0)); out.append((t, p, np.array([-m[1], m[0]]) * k, float(np.interp(t, dd, yy))))
    return out
def bridge(s, b):
    if not b['l'].buffer(b['half'] + 3).intersects(s.box): return
    W = s.w; Q = _sect(b); k = b['k']; foot = k == 'foot'; hw = min(b['half'], 1.0) if foot else b['half']; th = (.28 if foot else .9 if k == 'road' else 1.1) * S; CO = (.36, .35, .33); ST = (.13, .17, .20) if foot or k == 'rail' else (.30, .29, .27); r = random.Random(b['id']); wr = b['w']; steps = b['g'].get('highway') == 'steps'
    low = unary_union([l.buffer(w + (.6 if kk != 'rail' else 1.3), cap_style=2) for i, kk, l, w, sd in b['low']]) if b['low'] else Polygon(); under = lambda x, z: hgt.h1(x, z)
    for (t0, p0, n0, y0), (t1, p1, n1, y1) in zip(Q, Q[1:]):
        m = (p0 + p1) / 2
        if not s.inside(*m) or t1 - t0 < .02: continue
        L = t1 - t0; P3 = lambda p, n, o, y: (p[0] + n[0] * o, y, p[1] + n[1] * o); top = lambda a, c, mat, col, dy=0.: (lambda v: (W.mesh(mat).add(v, Y, np.stack([v[:, 0], -v[:, 2]], 1), col, .5, 'g', [[0, 1, 2], [0, 2, 3]] if np.cross(v[1] - v[0], v[2] - v[0])[1] > 0 else [[0, 2, 1], [0, 3, 2]])))(np.array([P3(p0, n0, a, y0 + dy), P3(p1, n1, a, y1 + dy), P3(p1, n1, c, y1 + dy), P3(p0, n0, c, y0 + dy)]))
        if foot: top(-hw, hw, 'pave2', GCOL['pave'])
        elif k == 'road':
            sd = b['side']; top(-wr, wr, 'road', GCOL['road'], .03)
            for g in (1, -1):
                a, c = (wr, hw) if g > 0 else (-hw, -wr); top(a, c, 'pave2', GCOL['pave'], .03 + KH); v = [P3(p0, n0, wr * g, y0 + .03), P3(p1, n1, wr * g, y1 + .03), P3(p1, n1, wr * g, y1 + .03 + KH), P3(p0, n0, wr * g, y0 + .03 + KH)]; W.poly('plain', v if g < 0 else v[::-1], (.23, .225, .215), None, .4, dens=4)
        else: top(-hw, hw, 'chips', (.13, .12, .11))
        # edge beams and the underside
        for g in (1, -1):
            v = [P3(p0, n0, hw * g, y0 - th), P3(p1, n1, hw * g, y1 - th), P3(p1, n1, hw * g, y1 + .06), P3(p0, n0, hw * g, y0 + .06)]; v = v if (np.cross(np.array(v[1]) - v[0], np.array(v[2]) - v[0]) @ np.array([n0[0] * g, 0, n0[1] * g])) > 0 else v[::-1]; W.poly('plain', v, ST, None, .5, dens=4)
        v = [P3(p0, n0, -hw, y0 - th), P3(p1, n1, -hw, y1 - th), P3(p1, n1, hw, y1 - th), P3(p0, n0, hw, y0 - th)]; v = v if np.cross(np.array(v[1]) - v[0], np.array(v[2]) - v[0])[1] < 0 else v[::-1]; W.poly('plain', v, tuple(x * .8 for x in ST), None, .5, dens=3)
        # parapets
        for g in (1, -1):
            a, c = p0 + n0 * hw * .97 * g, p1 + n1 * hw * .97 * g; LL = np.linalg.norm(c - a)
            if LL < .05 or max(y0 - under(*a), y1 - under(*c)) < .55 * S: continue
            u = (c - a) / LL; q = (a + c) / 2
            if foot or k == 'road' and not b['g'].get('stone'):
                m_ = max(1, round(LL / (2.0 * S)))
                for i in range(m_): e0, e1 = a + (c - a) * i / m_, a + (c - a) * (i + 1) / m_; f0, f1 = y0 + (y1 - y0) * i / m_, y0 + (y1 - y0) * (i + 1) / m_; z = (e0 + e1) / 2; W.put('rail', (z[0], (f0 + f1) / 2 + .05, z[1]), u, LL / m_, 1.2 * S, (1, 1, 1), r.random(), sh=(f1 - f0) / (LL / m_), n=0.)
            else:
                h = 1.15 * S; v = [(a[0], y0, a[1]), (c[0], y1, c[1]), (c[0], y1 + h, c[1]), (a[0], y0 + h, a[1])]; W.poly('plain', v, ST, None, .5, dens=5); W.poly('plain', v[::-1], ST, None, .5, dens=5)
    # piers, kept out of the way beneath
    LN = Q[-1][0]; gap = 9.5 if foot else 13.; n = max(0, int(LN / gap)); at = [LN * (i + 1) / (n + 1) for i in range(n)]
    for t in at:
        for o in (0, 1.5, -1.5, 3, -3, 4.5, -4.5):
            z = min(max(t + o, .5), LN - .5); i = max(0, min(len(Q) - 2, next((j for j in range(len(Q) - 1) if Q[j + 1][0] >= z), 0))); f = (z - Q[i][0]) / max(1e-6, Q[i + 1][0] - Q[i][0]); p = Q[i][1] * (1 - f) + Q[i + 1][1] * f; nn = Q[i][2] / np.linalg.norm(Q[i][2]); y = Q[i][3] * (1 - f) + Q[i + 1][3] * f - th; bx = Polygon([p + nn * a * (.35 if foot else hw * .85) + np.array([nn[1], -nn[0]]) * c * .35 for a, c in ((1, 1), (1, -1), (-1, -1), (-1, 1))])
            if low.intersects(bx) or s.rp.intersects(bx) or y - under(*p) < 1.6 * S or RIVER.contains(Point(p)): continue
            if s.inside(*p):
                g = under(*p) - .3
                if foot: W.cyl('plain', (p[0], g, p[1]), (p[0], y, p[1]), .20 * S, .20 * S, CO, 10); W.solids.append([[float(p[0] + a), float(p[1] + c)] for a, c in ((-.15, -.15), (.15, -.15), (.15, .15), (-.15, .15))])
                else: c = list(bx.exterior.coords)[:-1]; c = c if not bx.exterior.is_ccw else c[::-1]; [W.poly('plain', [(e[0], g, e[1]), (q[0], g, q[1]), (q[0], y, q[1]), (e[0], y, e[1])][::k_], CO, None, .6, dens=4) for e, q in zip(c, c[1:] + c[:1]) for k_ in (1, -1)]; W.solids.append([list(map(float, q)) for q in c])
            break
    # where it lands: a wall from the lower ground up to the deck
    if not foot:
        for t, p, n, y in (Q[0], Q[-1]):
            if not s.inside(*p): continue
            g = min(under(*(p + n * o)) for o in (-hw, 0, hw)) - .8; a, c = p - n * hw, p + n * hw; v = [(a[0], g, a[1]), (c[0], g, c[1]), (c[0], y, c[1]), (a[0], y, a[1])]; W.poly('rubble2' if r.random() < .5 else 'brick', v, (.22, .18, .135), None, .7, dens=5); W.poly('plain', v[::-1], CO, None, .7, dens=3)
def deckdata():
    """for the game: decks people and cars can go over"""
    return [dict(p=[[round(float(p[0]), 2), round(float(y), 2), round(float(p[1]), 2)] for t, p, n, y in _sect(b)], w=round(min(b['half'], 1.0) if b['k'] == 'foot' else b['half'], 2), k=b['k'], r=round(float(b['w']), 2)) for b in SP.BRIDGES if b['k'] != 'rail']
BRT = STRtree([b['l'].buffer(b['half'] + 3) for b in SP.BRIDGES])
def bridges(s): [bridge(s, SP.BRIDGES[i]) for i in BRT.query(s.box)]
