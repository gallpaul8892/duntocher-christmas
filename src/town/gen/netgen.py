"""net.json: the lanes traffic drives along, worked out from the same streets the town is built from. Junction points, the streets between them, how far out a car has to swing past what's parked, signals and bus stops."""
import os, sys, glob; os.environ.setdefault('MODE', 'night'); sys.argv = sys.argv[:1]
from stage import *; import cbspan as SP
from scipy.spatial import cKDTree
RANK = {'trunk': 5, 'primary': 5, 'trunk_link': 4, 'primary_link': 4, 'secondary': 4, 'tertiary': 3, 'tertiary_link': 3, 'unclassified': 2, 'residential': 2, 'living_street': 1}
near = PLAYN.buffer(260); R_ = [r for r in ROADS if r['hw'] in RANK and r['line'].intersects(near) and r['line'].length > 1 and not r['tun']]; RAWG = {i: [tuple(p) for p in W2(rings(g)[0])] for t, i, tg, g in D if t == 'w' and tg.get('highway') in HWD or t == 'w' and tg.get('highway') in ('trunk', 'trunk_link', 'living_street')}
use = {}
for r in R_:
    for p in {(round(x, 2), round(z, 2)) for x, z in RAWG.get(r['id'], [])}: use.setdefault(p, set()).add(r['id'])
cand = []; cuts = []
for k, r in enumerate(R_):
    l = r['line']; d = [0., l.length]
    for p in RAWG.get(r['id'], []):
        if len(use[(round(p[0], 2), round(p[1], 2))]) > 1 and l.distance(Point(p)) < 2.5: d.append(l.project(Point(p)))
    d = sorted(d); d = [v for i, v in enumerate(d) if i == 0 or v - d[i - 1] > 1.2]; d[-1] = l.length; cuts.append(d); cand += [(l.interpolate(v).coords[0][:2], k) for v in d]
P_ = np.array([c for c, _ in cand]); T = cKDTree(P_); lab = -np.ones(len(P_), int); N = []
for i in range(len(P_)):
    if lab[i] >= 0: continue
    q = [i]; lab[i] = len(N)
    while q:
        for j in T.query_ball_point(P_[q.pop()], 1.3):
            if lab[j] < 0: lab[j] = len(N); q.append(j)
    N.append(P_[lab == len(N)].mean(0))
E = []; c = 0; from shapely.ops import substring
for r, d in zip(R_, cuts):
    n = [int(lab[c + i]) for i in range(len(d))]; c += len(d)
    for a, b, na, nb in zip(d, d[1:], n, n[1:]):
        s = substring(r['line'], a, b)
        if s.geom_type != 'LineString' or s.length < 1.5 or na == nb and not r['loop'] and s.length < 12: continue
        E.append(dict(a=na, b=nb, l=s, w=r['w'], rank=RANK[r['hw']] + (10 if r['loop'] else 0), one=r['oneway'] or r['loop'], name=r['name'], hw=r['hw'], loop=r['loop'], id=r['id'], br=r['br']))
deg = {}
for e in E: deg.setdefault(e['a'], []).append(e); deg.setdefault(e['b'], []).append(e)
# what's parked, in both looks
cars = {}
for f in glob.glob(TMP + 'g_*_[nd].pkl'):
    q = os.path.basename(f).split('_'); 
    if (int(q[1]), int(q[2])) not in set(TILES): continue
    for i in pickle.load(open(f, 'rb'))['inst']:
        if i[0].startswith('car_'): cars[(round(i[1], 1), round(i[3], 1))] = (i[5], i[6])
CP = np.array(list(cars) or [(1e6, 1e6)]); CT = cKDTree(CP); print(len(CP), 'parked')
HWc, GAP = .66, .16
def swing(e, dr):
    """how far left of the middle a car going this way keeps, every 3 units"""
    l = e['l']; n = max(1, int(round(l.length / 3))); w = e['w']; lanes = 1; base = w * .5 if not e['one'] else (0. if w < 2.3 else w * .48); o = np.full(n + 1, base); lo = np.full(n + 1, -9.); hi = np.full(n + 1, 9.)
    for i in range(n + 1):
        d = l.length * i / n; p = np.array(l.interpolate(d).coords[0][:2]); a, b = np.array(l.interpolate(max(0, d - .5)).coords[0][:2]), np.array(l.interpolate(min(l.length, d + .5)).coords[0][:2]); u = (b - a) / (np.linalg.norm(b - a) + 1e-9) * dr; lf = np.array([u[1], -u[0]])          # x east, z south: left of travel
        for j in CT.query_ball_point(p, 6.5):
            v = CP[j] - p; s, t = v @ u, v @ lf
            if abs(s) > 4.2 or abs(t) > w + 1.2: continue
            if t > 0: hi[i] = min(hi[i], t - 2 * HWc - GAP)
            else: lo[i] = max(lo[i], t + 2 * HWc + GAP)
    o = np.minimum(o, hi); bad = o < lo; o = np.where(bad, np.where(hi < 9, (np.maximum(lo, -9) + np.minimum(hi, 9)) / 2, lo), o); o = np.clip(o, -w * .62, max(base, w * .55)); q = np.minimum(np.minimum(np.pad(o, 1, mode='edge')[:-2], o), np.pad(o, 1, mode='edge')[2:]); k = np.array([.25, .5, .25]); q = np.convolve(np.pad(q, 1, mode='edge'), k, 'valid'); return q if dr > 0 else q[::-1]
out = []; nar = 0
for e in E:
    A = swing(e, 1); B = None if e['one'] else swing(e, -1); narrow = B is not None and bool((A + B < 1.42).any()); nar += narrow; flat = lambda q: [round(float(v), 1) for v in q] if q is not None and np.ptp(q) > .12 else None if q is None else round(float(q[0]), 1); pts = np.array(e['l'].simplify(.06).coords)[:, :2]
    out.append([e['a'], e['b'], e['rank'], round(e['w'], 2), int(e['one']), int(narrow), [round(float(v), 1) for p in pts for v in p], flat(A), flat(B), 1 if e['br'] else 0])
# signals: each cluster of lights works together, one direction at a time
import cbmap as CM; sg = np.array([(wx(p[0][1]), wz(p[0][0])) for t, i, g, p in CM.RAW if t == 'n' and (g.get('highway') == 'traffic_signals' or g.get('highway') == 'crossing' and g.get('crossing') == 'traffic_signals')]); sg = sg[[near.contains(Point(p)) for p in sg]] if len(sg) else sg; grp = -np.ones(len(sg), int); G = []
if len(sg):
    ST_ = cKDTree(sg)
    for i in range(len(sg)):
        if grp[i] >= 0: continue
        q = [i]; grp[i] = len(G)
        while q:
            for j in ST_.query_ball_point(sg[q.pop()], 17): 
                if grp[j] < 0: grp[j] = len(G); q.append(j)
        G.append(sg[grp == len(G)].mean(0))
ET = STRtree([e['l'] for e in E]); lights = []; GA = {}
for p, g in zip(sg, grp):
    k = ET.query_nearest(Point(p)); k = int(k[0]); e = E[k]; d = e['l'].project(Point(p))
    if e['l'].distance(Point(p)) > 4: continue
    a, b = e['l'].interpolate(max(0, d - 1)), e['l'].interpolate(min(e['l'].length, d + 1)); an = math.atan2(b.y - a.y, b.x - a.x) % math.pi; GA.setdefault(int(g), an); ph = 0 if abs(math.sin(an - GA[int(g)])) < .6 else 1; lights.append([k, round(float(d), 1), int(g), ph])
heads = []
for i, j in TILES:
    f = TMP + f'g_{i}_{j}_n.pkl'
    if not os.path.exists(f): continue
    for x, y, z, dx, dz in pickle.load(open(f, 'rb')).get('sig', []):
        if not len(G): continue
        g = int(np.linalg.norm(np.array(G) - [x, z], axis=1).argmin()); an = math.atan2(dz, dx) % math.pi; ph = 0 if abs(math.sin(an - GA.get(g, an))) < .6 else 1; heads.append([round(x, 2), round(y, 2), round(z, 2), round(dx, 2), round(dz, 2), g, ph])
two = {g for _, _, g, p in lights if p == 1}; stops = []
for i, j in TILES:
    f = TMP + f'g_{i}_{j}_n.pkl'
    if os.path.exists(f):
        for x, z, n in pickle.load(open(f, 'rb')).get('stops', []):
            k = int(ET.query_nearest(Point(x, z))[0]); e = E[k]; d = e['l'].project(Point(x, z)); p = np.array(e['l'].interpolate(d).coords[0][:2]); b = np.array(e['l'].interpolate(min(e['l'].length, d + 1)).coords[0][:2]) - np.array(e['l'].interpolate(max(0, d - 1)).coords[0][:2]); lf = np.array([b[1], -b[0]]); stops.append([k, round(float(d), 1), 1 if (np.array([x, z]) - p) @ lf > 0 else -1, n])
# the railway: four running lines, each a long list of points with a height, in the direction trains use it
def rails():
    from shapely.geometry import LineString as LS; from base import RAIL; import hgt, cbspan as SP; src = open(HERE + '/cbbridge.py').read(); i0 = src.index('def deck_of'); ns = dict(globals(), hgt=hgt, SP=SP); exec(src[i0:src.index('\ndef ', i0 + 5)], ns); deck_of = ns['deck_of']
    BD = {b['id']: b for b in SP.BRIDGES}; W_ = [r for r in RAIL if r['line'].length > .5]; key = lambda p: (round(p[0], 1), round(p[1], 1)); at = {}
    for i, r in enumerate(W_): c = r['line'].coords; at.setdefault(key(c[0]), []).append((i, 0)); at.setdefault(key(c[-1]), []).append((i, 1))
    ST = {'Singer': (500, 1290), 'Clydebank': (565, 1843), 'Dalmuir': (-440, 935), 'Drumry': (1384, 1520), 'Yoker': (1310, 2445), 'Kilpatrick': (-1595, -20)}
    def walk(i, fwd):
        """on from one end of a way, always the straightest road"""
        out = []; seen = {i}
        while True:
            c = list(W_[i]['line'].coords); c = c if fwd else c[::-1]; e, h = np.array(c[-1][:2]), np.subtract(c[-1][:2], c[max(0, len(c) - 2)][:2]); h = h / (np.linalg.norm(h) + 1e-9); best = None
            for j, end in at.get(key(c[-1]), []):
                if j in seen: continue
                d = list(W_[j]['line'].coords); d = d if end == 0 else d[::-1]; g = np.subtract(d[1][:2], d[0][:2]); g = g / (np.linalg.norm(g) + 1e-9); k = float(h @ g)
                if k > .9 and (best is None or k > best[0]): best = (k, j, end == 0)
            if best is None: return out
            _, i, fwd = best; seen.add(i); out.append((i, fwd))
    R_ = []
    for nm in ('Singer', 'Clydebank'):
        p = Point(ST[nm]); near = sorted(range(len(W_)), key=lambda i: W_[i]['line'].distance(p)); pick = [near[0]]; pick += [i for i in near[1:] if W_[i]['line'].distance(Point(W_[near[0]]['line'].interpolate(W_[near[0]]['line'].project(p)).coords[0])) > 1.5][:1]
        for a, i in enumerate(pick):
            ch = [(j, not f) for j, f in walk(i, False)][::-1] + [(i, True)] + walk(i, True); X = []
            for j, f in ch:
                l = W_[j]['line']; b = BD.get(W_[j]['id']) if W_[j]['br'] else None; dd, yy = zip(*deck_of(b)) if b else (None, None); n = max(1, int(l.length / 5)); D = [l.length * q / n for q in range(n + 1)]; D = D if f else D[::-1]
                for d in D:
                    q = l.interpolate(d); y = (float(np.interp(d, dd, yy)) + .02 if b else float(hgt.h1(q.x, q.y)) + .05) + .165 * S + .06
                    if W_[j]['tun']: y = None
                    if not X or math.hypot(q.x - X[-1][0], q.y - X[-1][1]) > .5: X.append([q.x, q.y, y])
            o = W_[pick[1 - a]]['line'] if len(pick) > 1 else None; L_ = LS([x[:2] for x in X]); d = L_.project(p)
            if o is not None: m = L_.interpolate(d); e = L_.interpolate(d + 1); z = o.interpolate(o.project(m)); right = (e.x - m.x) * (z.y - m.y) - (e.y - m.y) * (z.x - m.x) > 0; X = X if right else X[::-1]; L_ = LS([x[:2] for x in X])
            ys = np.array([np.nan if x[2] is None else x[2] for x in X]); k = np.arange(len(ys)); ok = np.isfinite(ys); ys = np.interp(k, k[ok], ys[ok]); w = np.ones(5) / 5; ys = np.convolve(np.pad(ys, 2, mode='edge'), w, 'valid'); ins = [FULL.buffer(160).contains(Point(x[:2])) for x in X]; f0, f1 = ins.index(True), len(ins) - ins[::-1].index(True); X, ys = X[f0:f1], ys[f0:f1]; L_ = LS([x[:2] for x in X]); R_.append(dict(p=[round(float(v), 2) for x, y in zip(X, ys) for v in (x[0], y, x[1])], st=sorted(round(float(L_.project(Point(q))), 1) for q in ST.values() if L_.distance(Point(q)) < 60), n=nm))
    return R_
RL = rails(); print('rails', [(r['n'], len(r['p']) // 3, r['p'][:3], r['p'][-3:], r['st']) for r in RL])
J = dict(n=[[round(float(a), 1), round(float(b), 1)] for a, b in N], e=out, lights=lights, groups=[1 if g in two else 0 for g in range(len(G))], heads=heads, stops=stops, rails=RL); s = json.dumps(J, separators=(',', ':')); open(OUT + 'net.json', 'w').write(s); print('net', len(N), 'junctions', len(E), 'streets', nar, 'narrow', len(lights), 'lights', len(heads), 'heads', len(stops), 'stops', len(s) // 1024, 'KB', 'dead ends', sum(1 for v in deg.values() if len(v) == 1))
