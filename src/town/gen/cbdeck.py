"""How high the bridges carry whatever goes over them, and how far each deck runs on past the cutting it crosses. Shared by the town and by the map the trains follow."""
from base import *; import hgt, cbspan as SP
KH = .082
def footprof(b):
    """a footbridge's own ups and downs, as the survey measured them"""
    l = b['l']; n = max(4, int(l.length / 1.5)); d = np.linspace(0, l.length, n + 1); p = np.array([l.interpolate(t).coords[0][:2] for t in d]); g = SP.gd(p); h = np.nan_to_num(SP.nd(p)); h = np.where(h < 11, h, np.nan); y = g + h; k = np.arange(len(y)); ok = np.isfinite(y); y = np.interp(k, k[ok], y[ok]); from scipy.ndimage import median_filter, gaussian_filter1d; y = median_filter(y, 5, mode='nearest'); y = gaussian_filter1d(y, 1.4, mode='nearest'); return d, y
UPEND = {188983084: -41.3 * S, 1393943727: -41.3 * S}
# the way over to the shopping centre from Kilbowie Road: one broad deck, as the survey shows it, not two thin footbridges. Drawn by malldeck in cbpaulg3.py
MALLD = {188983084: ([(557.5, 1420.3), (552.6, 1416.3), (548.3, 1412.9)], 2.9), 1393943727: ([(568.1, 1414.35), (556.0, 1412.6), (548.3, 1411.5)], 1.5)}; MALLY = -41.3 * S
def mally(x, z):
    """its surface: level with the pavement where it starts, and down a little to the doors"""
    e = float(np.interp(z, [1409.5, 1411.5, 1414., 1417.5], [-28.585, -28.60, -28.79, -29.06])); t = float(np.clip((x - 548.3) / 8.2, 0, 1)); return e + (MALLY - e) * t
for _b in SP.BRIDGES:
    if _b['id'] in MALLD: _l, _b['half'] = MALLD[_b['id']]; _b['l'] = LineString(_l); _b['wide'] = True; _n = max(4, int(_b['l'].length / 1.2)); _b['prof'] = [(float(_d), mally(*_b['l'].interpolate(_d).coords[0][:2])) for _d in np.linspace(0, _b['l'].length, _n + 1)]
def deck_of(b):
    """[(distance, world height)] along the deck"""
    if b.get('prof'): return b['prof']
    l = b['l']
    if b['id'] in SP.STNFB:
        top = max(hgt.h1(*q[:2]) for q in l.coords) if 0 else max(float(hgt.h1(x, z)) for x, z in ((563.3, 1839.6), (560.6, 1841.0), (565.8, 1845.2))) + 5.35 * S; g0, g1 = (float(hgt.h1(*l.coords[e][:2])) + KH for e in (0, -1)); L = l.length; n = 8; ya, yb = {SP.STNFB[0]: (g0, top), SP.STNFB[1]: (top, top), SP.STNFB[2]: (g0, top)}[b['id']]
        b['prof'] = [(L * i / n, ya + (yb - ya) * i / n) for i in range(n + 1)]; return b['prof']
    if b['k'] == 'foot':
        d, y = footprof(b); y = SP.Y_(y if b['id'] not in SP.FIXH else np.interp(d, [0, b['l'].length / 2, b['l'].length], SP.FIXH[b['id']])); e0, e1 = hgt.h1(*l.coords[0][:2]) + KH, hgt.h1(*l.coords[-1][:2]) + KH; own = [q for q in SP.BRIDGES if q is not b and q['k'] == 'foot']
        lk = {o[1] for o in b['low']}                                                        # over water it goes nearly level: what the survey saw above it was the trees
        if lk <= {'burn', 'canal'} and b['id'] not in SP.FIXH: t = d / max(l.length, 1e-6); y = np.minimum(y, e0 + (e1 - e0) * t + (min(.05 * l.length, .9 * S) if lk <= {'burn'} else min(.11 * l.length, 2.6 * S)) * (1 - (2 * t - 1) ** 2))
        if 'rail' in lk and b['id'] not in SP.FIXH: y = np.minimum(y, max(e0, e1) + 6.3 * S)
        for k, (e, end) in enumerate(((e0, l.coords[0]), (e1, l.coords[-1]))):          # it meets the ground, or the deck of the next one along
            o = next((q for q in own if q['l'].distance(Point(end)) < 1.2), None)
            if o is not None and o['id'] < b['id']: dd, yy = zip(*deck_of(o)); e = float(np.interp(o['l'].project(Point(end)), dd, yy))
            i = 0 if k == 0 else -1; t = np.clip((d if k == 0 else l.length - d) / min(7., l.length * .4), 0, 1); y = y * t + e * (1 - t)
        if b['id'] in UPEND: o = next((q for q in own if q['l'].distance(Point(l.coords[-1])) < 1.2 and q['id'] < b['id']), None); e1 = e1 if o is None else float(np.interp(o['l'].project(Point(l.coords[-1])), *zip(*deck_of(o)))); y = UPEND[b['id']] + (e1 - UPEND[b['id']]) * d / l.length      # it lands at an upstairs door
        lo = np.array([hgt.h1(*l.interpolate(t).coords[0][:2]) + KH + .02 for t in d]); y = np.maximum(y, lo); b['prof'] = [(float(a), float(c)) for a, c in zip(d, y)]
    else:
        n = max(4, int(l.length / 3)); d = np.linspace(0, l.length, n + 1); b['prof'] = [(float(t), float(SP.deckh(b, *l.interpolate(t).coords[0][:2]))) for t in d]
    return b['prof']
def _growrail(b):
    """a railway bridge over a street: the deck meets the bank on both sides, and the track runs straight over it"""
    if not any(q[1] == 'road' for q in b['low']): return
    c = [np.array(q[:2]) for q in b['l'].coords]; g_ = [0., 0.]; ys = []
    for e in (0, 1):
        p, q = (c[0], c[1]) if e == 0 else (c[-1], c[-2]); u = (p - q) / np.linalg.norm(p - q); n = np.array([-u[1], u[0]]); lo = lambda d: min(float(hgt.h1(*(p + u * d + n * o))) for o in (-1.2, 0, 1.2)); ref = np.median([lo(d) for d in (4.5, 5.5, 6.5)])
        d = next((d for d in np.arange(0, 6.1, .25) if all(lo(d + k) > ref - .16 for k in (0, .5, 1.))), 3.); d = d + .3 if d else 0.; z = p + u * d; g_[e] = d; ys.append(float(np.median([hgt.h1(*(p + u * k)) for k in (d + .4, d + 1., d + 1.8)]))); c = ([z] + c if e == 0 else c + [z]) if d else c
    l = LineString(c); b['l'] = l; b['grown'] = g_; n = max(4, int(l.length / 3)); b['prof'] = [(l.length * i / n, ys[0] + (ys[1] - ys[0]) * i / n) for i in range(n + 1)]
def _grow():
    """road decks run on until the street has climbed back out of the cutting"""
    for b in SP.BRIDGES:
        if b['k'] == 'rail': _growrail(b); continue
        if b['k'] != 'road': continue
        pr = deck_of(b); c = [np.array(q[:2]) for q in b['l'].coords]; got = [0., 0.]
        for e in (0, 1):
            p, q = (c[0], c[1]) if e == 0 else (c[-1], c[-2]); u = (p - q) / np.linalg.norm(p - q); n = np.array([-u[1], u[0]]); y = pr[0][1] if e == 0 else pr[-1][1]; w = b['w'] * .85
            low = lambda d: min([hgt.h1(*(p + u * d + n * o)) for o in (-w, 0, w)] + [hgt.h1(*(p + u * d + n * o)) + .12 for o in (-b['half'] + .25, b['half'] - .25)])
            if low(0.) > y - .14 and low(.8) > y - .16: continue
            d = next((d for d in np.arange(.3, 9.1, .3) if low(d) > y - .14 and low(d + .9) > y - .3), None)
            if d is None and max(low(q) for q in np.arange(.3, 9.1, .6)) < y - 1.5: continue                 # it runs on to another bridge, not to the ground
            if d is None: d = max(np.arange(.3, 9.1, .3), key=low)
            d = max(d, SP.GROWMIN.get(b['id'], (0, 0))[e]); d += .25; got[e] = d; z = p + u * d; h = float(hgt.h1(*z)) + .01; k = max(2, int(d / 1.5)); more = [(d * i / k, y + (max(h, y - .5) - y) * i / k) for i in range(1, k + 1)]
            if e == 0: c = [z] + c; pr = [(d - t, h_) for t, h_ in more[::-1]] + [(t + d, h_) for t, h_ in pr]
            else: L = pr[-1][0]; c = c + [z]; pr = pr + [(L + t, h_) for t, h_ in more]
        if max(got) > 0: b['l'] = LineString(c); b['prof'] = [(float(a), float(h_)) for a, h_ in pr]; b['grown'] = got
_grow()
# ---- Dock Street, Yoker: two one-way bridges that meet over the burn. The street is one sloping surface there, so it's laid as strips side by side
TWIN = (1539800056, 1539800057); _TW = np.array([(1143.2, 2637.6), (1136.4, 2650.4)]); _TE = np.array([(1149.4, 2641.1), (1144.3, 2651.7)]); TWN = 9
def twin(n, k=6):
    """line n of the surface, 0 the north edge to TWN the south: [(x, y, z)] from west to east"""
    f = n / TWN; a, e = _TW[0] * (1 - f) + _TW[1] * f, _TE[0] * (1 - f) + _TE[1] * f; ya, ye = float(hgt.h1(*a)) + .02, float(hgt.h1(*e)) + .02; o = []
    for i in range(k + 1): t = i / k; p = a * (1 - t) + e * t; o.append((float(p[0]), max(ya + (ye - ya) * t, float(hgt.h1(*p)) + .02 if i in (0, k) else -1e9), float(p[1])))
    return o
def _twinprof():
    from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
    q = np.array([v for n in range(TWN + 1) for v in twin(n)]); f, g = LinearNDInterpolator(q[:, [0, 2]], q[:, 1]), NearestNDInterpolator(q[:, [0, 2]], q[:, 1])
    for b in SP.BRIDGES:
        if b['id'] in TWIN: l = b['l']; d = np.linspace(0, l.length, 7); p = np.array([l.interpolate(t).coords[0][:2] for t in d]); y = f(p); y = np.where(np.isfinite(y), y, g(p)); b['prof'] = [(float(a), float(c)) for a, c in zip(d, y)]
if any(b['id'] in TWIN for b in SP.BRIDGES): _twinprof()
_RB = [b for b in SP.BRIDGES if b['k'] == 'rail' and max(b.get('grown', [0])) > 0]; _RBT = STRtree([b['l'] for b in _RB]) if _RB else None
def rail_y(x, z):
    """the bed of the track at a spot that is not on a bridge of its own: the ground, or the end of a deck that has run on to meet it"""
    p = Point(x, z); y = float(hgt.h1(x, z)) + .05
    for i in (_RBT.query(p.buffer(.5)) if _RBT is not None else ()):
        b = _RB[i]
        if b['l'].distance(p) < .5: dd, yy = zip(*b['prof']); y = float(np.interp(b['l'].project(p), dd, yy)) + .02
    return y
