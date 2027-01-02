"""Everything known about the town before any modelling: map data, heights, roads, pavements, buildings and what kind each is."""
import sys, os, math, json, pickle, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); GAME = os.path.dirname(ROOT); TMP = ROOT + '/tmp/'; OUT = os.environ.get('OUTD', ROOT + '/out/')
sys.path[:0] = [HERE, ROOT]; sys.path.append(GAME + '/real/src')
from shapely.geometry import LineString, Polygon, Point, MultiPolygon, box as sbox, MultiLineString
from shapely.ops import unary_union, nearest_points
from shapely.strtree import STRtree
import dem
S = .7114; X0, Z0, TS, NX, NZ = -672, -768, 96, 24, 10
Mx = 44366.; Mz = 79193.
wx = lambda lo: (lo + 4.418) * Mx - 54.32
wz = lambda la: -190.4 - (la - 55.9262) * Mz
def osm():
    s = json.load(open(GAME + '/osm/osm.json'))[0]['text'].strip()
    if s.startswith('"'): s = json.loads(s[:s.rindex('"') + 1])
    return json.JSONDecoder().raw_decode(s[s.index('['):])[0]
D = osm()
# the corner of Dalgleish Avenue, measured off the map and photographs of 2021 and 2024: two footpaths the map leaves out
_fw = lambda i, p: ('w', i, {'highway': 'footway', 'surface': 'asphalt'}, [[55.9262 - (z + 190.4) / Mz, (x + 54.32) / Mx - 4.418] for x, z in p])
D += [_fw(9000001, [(-182.7, 6.6), (-182.95, 4.8), (-184.5, -4.0), (-187.3, -13.5), (-190.4, -23.4), (-192.0, -32.6), (-194.4, -36.5), (-203.4, -35.3)]), _fw(9000002, [(-190.4, -23.4), (-193.4, -22.4), (-208.9, -17.5), (-216.4, -15.1)])]
import gmap; D += gmap.ways()
rings = lambda g: [g] if not isinstance(g[0][0], list) else g
W2 = lambda r: [(wx(q[1]), wz(q[0])) for q in r]
def cached(name, f, dep=''):
    p = TMP + name + '.pkl'
    if os.path.exists(p) and 'fresh' not in sys.argv: return pickle.load(open(p, 'rb'))
    v = f(); pickle.dump(v, open(p, 'wb')); return v
def chaikin(p, n=2):
    for _ in range(n): p = [p[0]] + [q for a, b in zip(p, p[1:]) for q in ((a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75))] + [p[-1]]
    return p
# ------------------------------------------------ the strip that already exists: a stretch of Dumbarton Road with its own ground
_road = [(-215, 47), (-185, 46), (-160, 44.3), (-123.5, 38.9), (-81.8, 30.4), (-69, 27.4), (-41.9, 19.5), (-21.8, 12.6), (1.3, 4.1), (13.2, -.4), (28.8, -7.9), (46.6, -17.1), (61.7, -25.4), (80.7, -37.5), (90.6, -43.8), (116.7, -60), (143.3, -73.4), (167.2, -85), (190, -93.8), (212, -100)]
def _chk(p, n=3): return chaikin(p, n)
CL = np.array(_chk(_road)); SEG = np.linalg.norm(np.diff(CL, axis=0), axis=1); CS = np.concatenate([[0], np.cumsum(SEG)])
def at(s, t=0):
    i = min(max(np.searchsorted(CS, s) - 1, 0), len(SEG) - 1); d = (CL[i+1] - CL[i]) / SEG[i]; p = CL[i] + d * (s - CS[i]); a = max(i-1, 0); b = min(i+2, len(CL)-1); e = CL[b] - CL[a]; e /= np.linalg.norm(e); return np.array([p[0] + e[1] * t, p[1] - e[0] * t])
def st(x, z):
    p = np.array([x, z]); a, b = CL[:-1], CL[1:]; d = b - a; t = np.clip(((p - a) * d).sum(1) / (d * d).sum(1), 0, 1); q = a + d * t[:, None]; Q = np.linalg.norm(q - p, axis=1); i = Q.argmin(); e = d[i] / SEG[i]; return CS[i] + t[i] * SEG[i], Q[i] * np.sign(e[1] * (p[0] - q[i][0]) - e[0] * (p[1] - q[i][1]))
sx = lambda x: float(np.interp(x, CL[:, 0], CS))
SA, SB = sx(-126), sx(132)
def ribbon(s0, s1, t0, t1, n=1.5): q = np.linspace(s0, s1, max(3, int((s1 - s0) / n))); return Polygon([tuple(at(s, t0)) for s in q] + [tuple(at(s, t1)) for s in q[::-1]])
ZONE = ribbon(SA, SB, -9.5, 13.5).buffer(0)                                # inside this the old street's own ground is used as it stands
PLAY0 = Polygon([(-655, -335), (-655, -8), (-560, 2), (-430, 14), (-340, 32), (-275, 50), (-215, 54), (-160, 51.5), (-81, 37), (-42, 26), (1, 11), (47, -10), (91, -37), (143, -66.5), (190, -87), (212, -93), (260, -107), (330, -122), (400, -119), (470, -103), (540, -84), (560, -50), (585, -10), (588, 48), (690, 48), (700, 4), (720, -36), (900, -30), (1000, -30), (1090, -48), (1180, -66), (1300, -72), (1400, -98), (1480, -160), (1525, -260), (1540, -380), (1490, -480), (1360, -560), (1350, -720), (1180, -745), (900, -745), (790, -760), (640, -690), (520, -640), (430, -640), (300, -600), (200, -500), (60, -530), (-20, -560), (-200, -640), (-290, -560), (-420, -440)]).buffer(0)
FULL = PLAY0.buffer(46).union(Point(228, -20).buffer(40))                                                    # built in full detail this far out
# ------------------------------------------------ Clydebank: the rest of the current street map, joined on to the first town
import cbmap; FULL0 = FULL; OLDID = {(t, i) for t, i, *_ in D}; from shapely.prepared import prep as _prep0; _f0 = _prep0(FULL0); D += cbmap.ways(OLDID, lambda x, z: _f0.contains(Point(x, z)))
_boxes = lambda T, m=0: unary_union([sbox(X0 + i * TS - m, Z0 + j * TS - m, X0 + i * TS + TS + m, Z0 + j * TS + TS + m) for i, j in T]); TILE0, TILE1 = sorted(cbmap.OLDT), sorted(cbmap.NEWT); RIVER = cbmap.RIVER
FULL = unary_union([FULL0, _boxes(TILE1), cbmap.REGION.buffer(1)]).buffer(.5).buffer(-.5); _f1 = _prep0(FULL0.buffer(2)); newside = lambda x, z: not _f1.contains(Point(x, z))      # what stands on the Clydebank side of the join
# ------------------------------------------------ roads
HWD = {'primary': (4.35, 1), 'primary_link': (3.2, 0), 'secondary': (3.8, 1), 'tertiary': (3.7, 1), 'tertiary_link': (3, 0), 'residential': (2.9, 1), 'unclassified': (2.9, 0), 'service': (1.75, 0), 'pedestrian': (1.6, 0), 'construction': (2.6, 0)}
def _roads():
    out = []
    for t, i, tg, g in D:
        h = tg.get('highway')
        if t != 'w' or h not in HWD and h not in ('trunk', 'trunk_link', 'living_street'): continue
        p = W2(rings(g)[0])
        if min(q[0] for q in p) > 2060 or max(q[1] for q in p) < -900 or max(q[0] for q in p) < -2800 or min(q[1] for q in p) > 3000: continue
        nw = (t, i) not in OLDID or all(newside(*q) for q in p[::max(1, len(p) // 4)]); hw, sw = HWD.get(h, (2.9, 0)); n = tg.get('name', '')
        if n == 'Great Western Road': hw, sw = 3.9, 0
        if nw: hw, sw = cbmap.width(tg)
        if n in ('Cochno Road',) and np.mean([q[1] for q in p]) < -560: sw = 0
        if n in ('Glasgow Road', 'Faifley Road') and not nw: hw = 4.0
        if n in ('Duntocher Road',) and not nw: sw = 0
        if h == 'residential' and LineString(p).length < 22 and not nw: hw = 2.5
        loop = tg.get('junction') in ('roundabout', 'circular')
        if i == 60184445: p = [q for q in p if q[0] < -214] + [(-206.6, -1.8), (-202.7, 3.0), (-199.6, 6.9), (-196.4, 8.7), (-192.5, 9.35), (-188.4, 9.3), (-184.6, 9.5), (-181.1, 10.4), (-178.1, 11.9)]      # the mapped line cuts across the shop's forecourt
        if i == 431724075: sw = 0                                                # a car park, not a street
        q = p if len(p) < 3 or loop else chaikin(p, 2)
        out.append(dict(id=i, name=n, hw=h, line=LineString(q), w=hw * S, side=sw, loop=loop, oneway=tg.get('oneway') == 'yes', new=nw, br=nw and tg.get('bridge', 'no') != 'no', tun=nw and tg.get('tunnel', 'no') not in ('no', 'culvert'), tag=tg))
    return out
ROADS = cached('roads', _roads)
# where people may walk: the drawn outline, plus the whole width of any street that runs along or just over it, pavements included
PLAY = max(parts_, key=lambda g: g.area) if hasattr((_u := unary_union([PLAY0] + [r['line'].intersection(PLAY0.buffer(17)).buffer(r['w'] + 1.95 * S * r['side'] + 1.6) for r in ROADS if r['name'] and r['name'] != 'Great Western Road' and r['line'].distance(PLAY0) < 8 and r['line'].intersection(PLAY0.buffer(17)).length > .55 * r['line'].length]).buffer(1.2).buffer(-1.2)), 'geoms') and (parts_ := list(_u.geoms)) else _u
PLAY = Polygon(PLAY.union(Point(230, -20).buffer(33)).union(sbox(203, -98, 247, -30)).exterior).simplify(.25)      # and up to Trinity's door
def _polys():
    GR = [r for r in ROADS if not r['br'] and not r['tun']]; core = unary_union([r['line'].buffer(r['w'], quad_segs=6) for r in GR]); ROAD = core.buffer(2.6, quad_segs=6).buffer(-2.6, quad_segs=6)
    sv = unary_union([r['line'].buffer(r['w'], quad_segs=6) for r in GR if r['side']]).buffer(2.6, quad_segs=6).buffer(-2.6, quad_segs=6)
    walk = unary_union([r['line'].buffer(r['w'] + 1.95 * S, quad_segs=6, cap_style=1) for r in GR if r['side']])
    bl = unary_union([Polygon(W2(max(rings(g), key=len))).buffer(.25 * S) for t, i, tg, g in D if 'building' in tg])
    paths = []; WG = [r['line'].buffer(r['w'] + 1.95 * S + 1.0, quad_segs=3) for r in GR if r['side']]; WT = STRtree(WG)
    for t, i, tg, g in D:
        if t == 'w' and tg.get('highway') in ('footway', 'path', 'cycleway', 'steps', 'track'):
            l = LineString(W2(rings(g)[0])); h = tg['highway']
            if (t, i) not in OLDID and (tg.get('bridge', 'no') != 'no' or tg.get('tunnel', 'no') != 'no' or tg.get('footway') == 'crossing' or tg.get('indoor') == 'yes'): continue
            if h in ('footway', 'cycleway') and l.length:
                k = WT.query(l); near = unary_union([WG[q] for q in k]) if len(k) else None
                if near is not None and l.intersection(near).length > .7 * l.length: continue
            paths.append((h, l, tg.get('surface', '')))
    P1 = unary_union([l.buffer(.85 * S, cap_style=2, quad_segs=4) for h, l, s in paths if h in ('footway', 'cycleway')]); P2 = unary_union([l.buffer(.75 * S, cap_style=2, quad_segs=4) for h, l, s in paths if h in ('path', 'track')])
    return dict(ROAD=ROAD, WALK=walk, PATH=P1, TRAIL=P2, paths=paths, BL=bl)
P = cached('polys', _polys)
# ---- streets that the pictures show wider between the kerbs than the map's lanes suggest: id -> half the width in metres, and points for the middle of the road between its two ends (None: as mapped)
WIDER = {45392377: (4.75, [(881.2, 2131.9), (943.6, 2186.3)]), 97696451: (4.75, [(953.6, 2194.9), (1020.6, 2254.9)]), 85257414: (4.3, None), 28842300: (4.2, None), 45392376: (4.4, [(862.3, 2122.6), (848.7, 2138.4), (843.0, 2144.6)]), 45392378: (4.0, None)}
# ---- kerb lines read off air pictures pulled out straight along the road: id -> (distance along in map units, left kerb, right kerb in metres off the mapped middle; left is the side of (-uz, ux) < 0)
KERB = {199915286: [(0, 6.0, 6.0), (20, 6.0, 5.7), (135, 5.8, 5.6), (142, 6.7, 5.7), (148, 7.3, 7.6), (152, 7.4, 8.2), (167, 7.4, 8.2), (171, 5.2, 8.2), (190, 5.0, 8.0), (197, 4.8, 7.6), (203, 4.9, 7.2), (207, 5.0, 4.4), (212, 5.1, 4.3), (215.5, 7.6, 4.3), (228, 7.6, 4.5), (231, 5.1, 4.6), (256, 5.3, 4.6), (262, 6.1, 4.5), (281, 6.2, 4.5), (292, 5.0, 4.4)],
 199915288: [(0, 4.6, 4.6), (110, 4.7, 4.7), (128, 5.4, 5.4), (140, 6.2, 7.2), (275, 6.2, 7.2), (292, 6.0, 6.1)], 2408: [(0, 4.6, 4.3), (14, 3.3, 4.2), (308, 3.4, 4.1)], 349325051: [(0, 3.4, 4.0), (455, 3.8, 4.0), (620, 4.0, 4.0), (690, 4.4, 4.9)],
 119787788: [(0, 7.2, 6.8), (8, 6.4, 6.7), (16, 6.0, 6.4), (26, 6.0, 6.1), (197, 5.9, 6.1)], 198653397: [(0, 5.9, 6.3), (10, 5.7, 6.5), (64, 5.7, 6.5), (74, 5.8, 5.9), (127, 5.9, 5.9)], 1222020927: [(0, 6.0, 5.9), (38, 6.1, 6.1), (77, 6.2, 6.1)], 198653401: [(0, 6.2, 6.1), (14, 6.0, 5.7)],
 219331858: [(0, 6.0, 5.6), (42, 6.1, 5.5), (50, 6.5, 5.6), (62, 6.5, 5.7), (70, 6.0, 5.8), (120, 5.9, 5.8), (140, 5.9, 5.3), (170, 5.9, 5.4), (184, 6.5, 5.6), (211, 6.6, 5.9)], 198799972: [(0, 6.3, 5.9), (12, 6.0, 5.7), (103, 6.1, 5.7)],
 199915173: [(0, 6.0, 6.2), (338, 5.9, 6.5)], 206884932: [(0, 5.9, 6.8), (382, 5.9, 6.8)], 412509588: [(0, 5.9, 6.7), (40, 5.7, 6.6), (437, 5.9, 6.8)], 102332602: [(0, 5.0, 5.6), (22, 6.0, 6.8), (158, 6.0, 6.8)], 412509587: [(0, 6.0, 6.8), (13, 5.9, 6.7)],
 31725508: [(0, 3.6, 3.6), (12, 4.8, 4.4), (459, 4.8, 4.4)], 31725509: [(0, 4.8, 4.4), (446, 4.8, 4.4), (458, 3.6, 3.6)]}
HATCH = {199915286: [(138, 186)]}                                          # where the middle of the road is hatched, so no dashes up it
def kerbo(r, d, sg):
    """how far the kerb is from the mapped middle at d along, on the side sg (+1 towards (-uz, ux))"""
    k = KERB.get(r['id'])
    if not k: return r['w']
    q = np.array(k); return float(np.interp(d, q[:, 0], q[:, 2 if sg > 0 else 1])) * S
def _between(r, extra=0.):
    """the road between its two kerbs, or with the pavements when extra is given"""
    l = r['line']; ds = sorted({float(v) for v in np.linspace(0, l.length, max(2, int(l.length / 1.5)))} | {min(l.length, float(q[0])) for q in KERB[r['id']]}); A, B = [], []
    for d in ds:
        p = np.array(l.interpolate(d).coords[0][:2]); u = np.array(l.interpolate(min(l.length, d + 1.5)).coords[0][:2]) - np.array(l.interpolate(max(0, d - 1.5)).coords[0][:2]); u = u / np.linalg.norm(u); n = np.array([-u[1], u[0]]); A.append(p - n * (kerbo(r, d, -1) + extra)); B.append(p + n * (kerbo(r, d, 1) + extra))
    return unary_union([Polygon([A[i], A[i + 1], B[i + 1], B[i]]).buffer(.02) for i in range(len(A) - 1)]).buffer(.05).buffer(-.05)
def _widen():
    add, wk = [], []
    for r in ROADS:
        if r['id'] in KERB: r['w'] = float(np.mean([q[1] + q[2] for q in KERB[r['id']]]) / 2) * S; add.append(_between(r)); wk.append(_between(r, 1.95 * S)); continue
        if r['id'] not in WIDER: continue
        w, mid = WIDER[r['id']]; l = r['line']; r['w'] = w * S
        if mid: a, b = l.coords[0][:2], l.coords[-1][:2]; mid = mid if Point(a).distance(Point(mid[0])) < Point(a).distance(Point(mid[-1])) else mid[::-1]; r['line'] = LineString(chaikin([a, *mid, b], 2))
        add.append(r['line'].buffer(r['w'], quad_segs=6)); wk.append(r['line'].buffer(r['w'] + 1.95 * S, quad_segs=6, cap_style=1))
    add = unary_union(add); z = add.buffer(9); z2 = add.buffer(16); P['ROAD'] = P['ROAD'].difference(z).union(P['ROAD'].intersection(z2).union(add).buffer(2.6, quad_segs=6).buffer(-2.6, quad_segs=6).intersection(z)).buffer(.01).buffer(-.01); P['WALK'] = unary_union([P['WALK'], *wk]); return z, unary_union(wk)
KADD = unary_union([_between(r) for r in ROADS if r['id'] in KERB])
WIDZ, WIDW = _widen()
# ------------------------------------------------ Glasgow Road: Hillside Park stands on a shelf behind a retaining wall
def _shelf():
    a = next(r for r in ROADS if r['id'] == 198645723); l = substring_(a['line'], 421., 500.9); l2 = LineString(list(substring_(a['line'], 498., 520.9).coords) + [(566.8, -68.8)]); wl = lambda t: l.offset_curve(t); W_ = [tuple(p[:2]) for p in wl(4.73).coords]; W_ = W_ if W_[0][0] < W_[-1][0] else W_[::-1]; e = W_[-1]
    ret = [(500.0, -81.5), (499.1, -75.5), (497.7, -65.5)]; wall = LineString(W_ + ret); ter = Polygon(W_ + ret + [(495, -50), (421, -50)]).buffer(0); arc = lambda t0, t1: Polygon([tuple(p[:2]) for p in l.offset_curve(t0).coords] + [tuple(p[:2]) for p in l.offset_curve(t1).coords][::-1]).buffer(0)
    q = [(d, l2.interpolate(d)) for d in np.arange(0, l2.length, .5)]; nr = np.array([(lambda u: (-u[1], u[0]))((lambda v: v / np.linalg.norm(v))(np.array(l2.interpolate(min(d + 1.5, l2.length)).coords[0][:2]) - np.array(l2.interpolate(max(0, d - 1.5)).coords[0][:2]))) for d, _ in q]); sm_ = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1)); x = np.array([p.x for _, p in q]); P_ = np.array([(p.x, p.y) for _, p in q]); kw = 3.09 - .74 * sm_(499, 507, x) * (1 - sm_(529, 540, x))      # the road narrows past the two tenements
    kerb_ = P_ + nr * kw[:, None]; narrow = Polygon(np.vstack([kerb_, (P_ + nr * 4.46)[::-1]])).buffer(0)
    return dict(line=l, line2=l2, kerb=LineString(kerb_), narrow=narrow, wall=wall, ter=ter, pave=arc(3.09, 4.46), slot=arc(4.46, 5.0), n=len(W_), hp=next(r['line'] for r in ROADS if r['name'] == 'Hillside Park'))
def substring_(l, x0, x1):
    c = [tuple(p[:2]) for p in l.coords]; c = c if c[0][0] < c[-1][0] else c[::-1]; f = LineString(c); at = lambda x: next(f.project(Point(p[0] + (q[0] - p[0]) * (x - p[0]) / (q[0] - p[0]), p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]))) for p, q in zip(c, c[1:]) if p[0] <= x <= q[0] and q[0] > p[0]); from shapely.ops import substring; return substring(f, at(x0), at(x1))
SHELF = _shelf()
PLAY = Polygon(PLAY.union(unary_union([SHELF['hp'].buffer(5.4), Polygon([(421, -98), (421, -78), (455, -71), (497.5, -63), (502.6, -63), (504.4, -89), (470, -94)])])).buffer(.6).buffer(-.6).exterior).simplify(.25)      # and round Hillside Park
def shelf_y(x, z):
    """level of the ground up there: a ramp from the junction, then flat, running out behind the flats"""
    x, z = np.asarray(x, float), np.asarray(z, float); t = np.clip((x - 417) / 30., 0, 1); t = t * t * (3 - 2 * t); d = np.maximum(0, (z + 88.6 + (x - 470) * -.2) / 1.02 - 14.5); return 7.0 + .97 * t - .07 * d
_sq = np.array(Polygon(W2(max(rings(next(g for t, i, tg, g in D if i == 1375781762)), key=len))).minimum_rotated_rectangle.exterior.coords)[:4]; SHC = _sq.mean(0); SHU = max((_sq[1] - _sq[0], _sq[2] - _sq[1]), key=np.linalg.norm); SHL = np.linalg.norm(SHU) / S; SHU = SHU / np.linalg.norm(SHU) * (1 if SHU[0] > 0 else -1); SHD = np.array([-SHU[1], SHU[0]]); SHW = min(np.linalg.norm(_sq[1] - _sq[0]), np.linalg.norm(_sq[2] - _sq[1])) / S
def shq(u, w): return SHC + SHU * (u - SHL / 2) * S + SHD * (w + SHW / 2) * S      # by the corner shop: u metres along its front from the west end, w metres out from it
SHY = 2.42; TERR = Polygon([shq(*p) for p in ((-2.8, 1.8), (6.4, 1.8), (8.6, 4.2), (14.35, 4.2), (14.35, -2.5), (12.6, -2.5), (12.6, .2), (-1.6, .2), (-2.8, .8))]).buffer(0)
CARP = Polygon([(-220.4, 19.2), (-217, 18.6), (-205.3, 17.1), (-195, 16.3), (-183.2, 14.9), (-181.7, 25.3), (-189.6, 26.6), (-205, 28.9), (-212, 29.9), (-220.4, 31.0)])      # block paving between the flats and the terraces on Antonine Gate
def _merge():
    """the old street keeps its own kerb lines; everything else comes from the map"""
    s = pickle.load(open(TMP + 'strip_ground.pkl', 'rb')); Z = ZONE; hole = P['BL']
    road = unary_union([P['ROAD'].difference(Z), s['ROAD'].intersection(Z)] + [Polygon(q).difference(P['BL']) for q in gmap.JOIN]).buffer(.02).buffer(-.02)
    pave = unary_union([P['WALK'].difference(Z), s['PAVE'].intersection(Z)]).buffer(.25).buffer(-.25).difference(road)
    road = road.difference(CARP).difference(sbox(-184, 15, -178.32, 25.4)); pave = unary_union([pave.difference(CARP), P['WALK'].intersection(sbox(-181.7, 15, -178.32, 25.4))]).difference(road); h = SHELF; far_ = h['hp'].buffer(4.0).intersection(sbox(463, -100, 510, -70)); a8 = h['line'].buffer(4.46); path_ = P['PATH'].buffer(.05); road = road.difference(h['pave']).difference(h['narrow']).difference(h['slot']).difference(h['wall'].buffer(.27)); road = road.difference(far_.difference(h['ter']).difference(a8))
    pave = unary_union([pave.difference(far_.difference(a8)), h['pave'], h['narrow'].difference(P['BL'])]).difference(h['wall'].buffer(.27)).difference(road)
    pave = pave.difference(hole.difference(Z)).buffer(-.12).buffer(.12); path = P['PATH'].difference(road).difference(pave).difference(hole); trail = P['TRAIL'].difference(road).difference(pave).difference(path).difference(hole); return dict(ROAD=road, PAVE=pave, PATH=path, TRAIL=trail)
_MEDP = ((4356308, 4356309), (4356309, 1421594702), (1421594702, 1421594703), (4830193, 45886533), (31725508, 31725509))
def _medians():
    """the planted strips down the middle of the dual carriageways, and the line along the middle of each"""
    R = {r['id']: r for r in ROADS}; out = []; pr = {i for p in _MEDP for i in p}; T = STRtree([r['line'] for r in ROADS])
    for i, k in _MEDP:
        A, B = R[i]['line'], R[k]['line']; q = [(A.interpolate(d), B.interpolate(B.project(A.interpolate(d)))) for d in np.arange(0, A.length + .1, 5.) if 1 < B.project(A.interpolate(d)) < B.length - 1]
        if len(q) < 3: continue
        g = float(np.median([a.distance(b) for a, b in q])); m = A.buffer(g + .5).intersection(B.buffer(g + .5)).difference(A.buffer(2.65)).difference(B.buffer(2.65)); cut = [ROADS[j]['line'].buffer(ROADS[j]['w'] + 1.) for j in T.query(m) if ROADS[j]['id'] not in pr and not ROADS[j]['tun']]; m = m.difference(unary_union(cut or [Polygon()])).buffer(-.25).buffer(.25)
        m = unary_union([z for z in getattr(m, 'geoms', [m]) if z.area > 5]) if not m.is_empty else m
        if not m.is_empty: out.append((m, LineString([((a.x + b.x) / 2, (a.y + b.y) / 2) for a, b in q])))
    return out
MEDIANS = [(m, l) for m, l in ((m.difference(KADD).buffer(-.12).buffer(.12) if m.intersects(KADD) else m, l) for m, l in cached('medians', _medians)) if not m.is_empty]; MEDP = unary_union([m for m, l in MEDIANS] or [Polygon()])
DECKF = pickle.load(open(TMP + 'deckfoot.pkl', 'rb')) if os.path.exists(TMP + 'deckfoot.pkl') else None      # mkfoot.py
_GP = {}
def _verges():
    """rounding off the corners also filled the strip between two roads that run side by side: those strips are verges, not road"""
    GR = [r for r in ROADS if not r['br'] and not r['tun']]; core = unary_union([r['line'].buffer(r['w'], quad_segs=6) for r in GR]); o = []
    for g in P['ROAD'].difference(core.buffer(.02)).geoms:
        if g.area < 14 or not newside(g.centroid.x, g.centroid.y): continue
        c = list(g.minimum_rotated_rectangle.exterior.coords); L = max(math.dist(c[0], c[1]), math.dist(c[1], c[2]))
        if L < 24: continue
        for q in (lambda z: getattr(z, 'geoms', [z]))(g.buffer(-.62).buffer(.60)):
            if q.geom_type == 'Polygon' and q.area > 9: o.append(q)
    return unary_union(o)
VERGE = cached('verge', _verges)
def _ground2():
    g = dict(cached('ground', _merge)); g['ROAD'] = g['ROAD'].difference(MEDP).difference(VERGE); g['PAVE'] = g['PAVE'].union(P['WALK'].intersection(VERGE).difference(P['BL'])).buffer(.02).buffer(-.02).difference(g['ROAD'])
    if DECKF: g['ROAD'] = g['ROAD'].union(DECKF['R'].difference(P['BL'])).buffer(.03).buffer(-.03); g['PAVE'] = g['PAVE'].union(DECKF['P'].difference(P['BL'])).difference(g['ROAD']).buffer(-.05).buffer(.05); g['PATH'] = g['PATH'].difference(DECKF['P']); g['TRAIL'] = g['TRAIL'].difference(DECKF['P'])
    return g
def _between2(f, ms):
    A = f['line']; M = [m['line'] for m in ms]; q = []
    for d in np.arange(0, A.length + .01, 2.): p = A.interpolate(min(d, A.length)); m = min(M, key=lambda l: l.distance(p)); e = m.interpolate(m.project(p)); q.append((p, e) if 5 < p.distance(e) < 15 else None)
    return unary_union([Polygon([(a[0].x, a[0].y), (b[0].x, b[0].y), (b[1].x, b[1].y), (a[1].x, a[1].y)]).buffer(.02) for a, b in zip(q, q[1:]) if a and b])
def _frontages():
    """side roads that run along a dual carriageway: the strip between is grass with trees on it, its footpath at the edge of the main road"""
    R = {r['id']: r for r in ROADS}; ms = [R[i] for i in (31725508, 31725509)]; Z = unary_union([_between2(R[i], ms) for i in (119336650, 119344117)]); core = unary_union([r['line'].buffer(r['w'], quad_segs=6) for r in ROADS if r['line'].intersects(Z.buffer(6)) and not r['tun']]).buffer(1.6).buffer(-1.6)
    return Z, core.intersection(Z.buffer(.05)), Z.intersection(unary_union([m['line'].buffer(m['w'] + 1.5) for m in ms])).difference(core)
def _ground3():
    g = dict(cached('ground2', _ground2)); rd = P['ROAD'].intersection(WIDZ); wk = WIDW.difference(P['BL']); g['ROAD'] = g['ROAD'].union(rd).buffer(.02).buffer(-.02); g['PAVE'] = g['PAVE'].union(wk).difference(g['ROAD']).buffer(-.05).buffer(.05)
    for k in ('PATH', 'TRAIL'): g[k] = g[k].difference(WIDZ.intersection(unary_union([rd, wk])))
    Z, rd, wk = cached('frontage', _frontages); g['ROAD'] = g['ROAD'].difference(Z).union(rd).buffer(.02).buffer(-.02).difference(MEDP); g['PAVE'] = g['PAVE'].difference(Z).union(wk).difference(g['ROAD']).buffer(-.05).buffer(.05); g['PATH'] = g['PATH'].difference(rd)
    return g
# stretches with grass at the edge of the road and the footpath behind it, or no footpath at all: checked against street pictures
VERG4 = [('Glasgow Road', (768, -45), (1037, -42), 'S'), ('Glasgow Road', (1037, -42), (1078, -45), 'S', 1), ('Glasgow Road', (1022, -41), (1445, -160), 'N'), ('Great Western Road', (-1085, -44), (-812, -17), 'N'), ('Faifley Road', (600, -112), (617, -192), 'W'), ('Faifley Road', (604, -122), (628, -310), 'E'), ('Faifley Road', (626, -312), (607, -430), 'E'), ('Argyll Road', (694, 1895), (661, 2022), 'E'), ('Argyll Road', (690, 1905), (664, 2012), 'W'), ('Livingstone Street', (792, 1636), (1330, 1640), 'M')]
def _verge4():
    from shapely.ops import substring
    Z, K = [], []
    for nm, a, b, sd, *mk in VERG4:
        box = LineString([a, b]).buffer(70)
        for r in ROADS:
            if r['name'] != nm or r['tun'] or not r['line'].intersects(box): continue
            l = LineString(np.array(r['line'].coords)[:, :2]); d0, d1 = sorted((l.project(Point(a)), l.project(Point(b))))
            if d1 - d0 < 3: continue
            g = substring(l, d0, d1); c = np.array(g.coords); u = c[-1] - c[0]; n = np.array([-u[1], u[0]])
            if sd == 'M':                                                     # the strip between the two halves of one street
                m_ = g.interpolate(.5, True); ot = [q['line'] for q in ROADS if q is not r and q['name'] == nm]; ot = min(ot, key=lambda z_: z_.distance(m_)) if ot else None
                if ot is None or not 3.5 < ot.distance(m_) < 16: continue
                e_ = ot.interpolate(ot.project(m_)); k = n @ np.array([e_.x - m_.x, e_.y - m_.y])
            else: k = n @ dict(N=(0, -1), S=(0, 1), E=(1, 0), W=(-1, 0))[sd]
            if g.distance(LineString([a, b])) > 30: continue
            oth = unary_union([q['line'].buffer(q['w'] + 2.6, cap_style=2) for q in ROADS if q is not r and q['name'] != nm and q['line'].intersects(box) and not q['tun'] and not q['br']] + [Point(0, 1e5).buffer(1)])
            E_ = []; sg = 1 if k > 0 else -1
            for d in np.linspace(0, g.length, max(2, int(g.length / 2.5))): p = np.array(g.interpolate(d).coords[0]); u = np.array(g.interpolate(min(g.length, d + 1)).coords[0]) - np.array(g.interpolate(max(0, d - 1)).coords[0]); n = np.array([-u[1], u[0]]) / np.hypot(*u) * sg; E_.append((p + n * (r['w'] - .3), p + n * (r['w'] + 1.95 * S + .12)))
            Z.append(unary_union([Polygon([a_[0], b_[0], b_[1], a_[1]]).buffer(.01) for a_, b_ in zip(E_, E_[1:])]).difference(oth))
            if mk: o_ = [a_[0] + (a_[1] - a_[0]) / np.linalg.norm(a_[1] - a_[0]) * 2.55 for a_ in E_]; K.append(LineString(o_).buffer(.68, cap_style=2))      # a footpath of its own behind the grass
    return unary_union(Z), unary_union(K + [Point(0, 1e5).buffer(.1)])
# the square where Alexander Street used to run down to Glasgow Road: paved from wall to kerb
SQR17 = Polygon([(508.2, 1886.0), (510.8, 1879.6), (519.0, 1879.9), (528.4, 1881.3), (533.8, 1883.0), (536.9, 1888.9), (557.2, 1906.2), (553.6, 1912.5), (545.5, 1921.5), (544.0, 1922.5)]).difference(unary_union([r['line'].buffer(r['w']) for r in ROADS if r['id'] == 45886533])); SQR17 = max(getattr(SQR17, 'geoms', [SQR17]), key=lambda g: g.area)
for r in ROADS:
    if r['id'] == 121391103: r['line'] = (lambda g: max(getattr(g, 'geoms', [g]), key=lambda q: q.length))(r['line'].difference(SQR17.buffer(.3)))
def _ground4():
    g = dict(cached('ground3', _ground3)); z, k4 = cached('verge4', _verge4); zz = z.buffer(3.); g['PAVE'] = unary_union([g['PAVE'].difference(zz), g['PAVE'].intersection(zz).difference(z).buffer(-.12).buffer(.12), k4.difference(P['BL']).difference(g['ROAD'])]); g['PATH'] = g['PATH'].difference(k4); g['ROAD'] = g['ROAD'].difference(SQR17); g['PAVE'] = g['PAVE'].difference(SQR17); g['PATH'] = g['PATH'].difference(unary_union([r['line'].buffer(8.1) for r in ROADS if r['id'] == 45886533]).intersection(sbox(545, 1915, 645, 2012))); return g
def ground_polys():
    if not _GP: _GP.update(cached('ground4', _ground4))
    return dict(_GP)
# ------------------------------------------------ water, woods, open land
def _nature():
    burns, woods, green, pitch, play = [], [], [], [], []
    for t, i, tg, g in D:
        for r in rings(g):
            if len(r) < 2: continue
            q = W2(r)
            if tg.get('waterway') and t == 'w': burns.append((LineString(q), 'tunnel' in tg, tg.get('name', '')))
            if len(q) < 4: continue
            pg = Polygon(q).buffer(0)
            if tg.get('natural') in ('wood', 'scrub') or tg.get('landuse') == 'forest': woods.append(pg)
            if tg.get('leisure') == 'pitch': pitch.append((pg, tg.get('sport', '')))
            if tg.get('leisure') == 'playground': play.append(pg)
            if tg.get('landuse') in ('grass', 'recreation_ground', 'meadow') or tg.get('leisure') in ('park',): green.append(pg)
    return dict(burns=burns, wood=unary_union(woods), green=unary_union(green), pitch=pitch, play=play)
NAT = cached('nature', _nature)
_AIR = sbox(-686, -711, 1566, 42); NAT['wood'] = unary_union([NAT['wood'].difference(_AIR)] + [Polygon(q[0], q[1:]).buffer(0) for q in json.load(open(HERE + '/gmap_w.json'))])      # where the photographs from the air show trees standing close
# ------------------------------------------------ Clydebank's water, railway and crossings
WLV = 1.0                                                                    # the river at half tide, metres above datum
def _cbwater():
    """[(polygon, surface level in metres or None for the river)]"""
    import lid; out = []; seen = []
    for t, i, g, p in cbmap.RAW:
        if g.get('natural') != 'water' and not (g.get('waterway') == 'dock'): continue
        for m, r in ([('outer', p)] if t != 'r' else p):
            if len(r) < 4 or m == 'inner': continue
            q = Polygon(W2(r)).buffer(0)
            if q.is_empty or not FULL.intersects(q) or not newside(q.representative_point().x, q.representative_point().y): continue
            if g.get('waterway') == 'dock' or g.get('water') == 'river' and q.area > 5000: continue
            if g.get('water') == 'wastewater': continue
            e = np.array([q.exterior.interpolate(k, normalized=True).coords[0] for k in np.linspace(0, 1, 60)]); a = q.buffer(-1.0); a = a if not a.is_empty else q; b = a.bounds; X, Z = np.meshgrid(np.linspace(b[0], b[2], 40), np.linspace(b[1], b[3], 40)); from shapely import contains_xy; k = contains_xy(a, X, Z); v = lid.gd_at(X[k], Z[k]) if k.sum() > 3 else lid.gd_at(e[:, 0], e[:, 1]); v = v[np.isfinite(v)]
            if len(v): out.append((q, float(np.percentile(v, 12)), g.get('water', '')))
    return out
CWATER = cached('cbwater', _cbwater)
def _rail():
    return [dict(id=i, line=LineString(W2(rings(g)[0])), br=tg.get('bridge', 'no') != 'no', tun=tg.get('tunnel', 'no') != 'no', tag=tg) for t, i, tg, g in D if t == 'w' and tg.get('railway') == 'rail' and len(rings(g)[0]) > 1 and LineString(W2(rings(g)[0])).intersects(FULL.buffer(30))]
RAIL = _rail(); RAILP = cached('railp', lambda: unary_union([r['line'].buffer(2.0 * S, cap_style=2) for r in RAIL if not r['tun'] and not r['br']]).buffer(.7).buffer(-.7))
