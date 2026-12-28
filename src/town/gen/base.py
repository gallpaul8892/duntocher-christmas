"""Everything known about the town before any modelling: map data, heights, roads, pavements, buildings and what kind each is."""
import sys, os, math, json, pickle, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); GAME = os.path.dirname(ROOT); TMP = ROOT + '/tmp/'; OUT = ROOT + '/out/'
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
# ------------------------------------------------ roads
HWD = {'primary': (4.35, 1), 'primary_link': (3.2, 0), 'secondary': (3.8, 1), 'tertiary': (3.7, 1), 'tertiary_link': (3, 0), 'residential': (2.9, 1), 'unclassified': (2.9, 0), 'service': (1.75, 0), 'pedestrian': (1.6, 0), 'construction': (2.6, 0)}
def _roads():
    out = []
    for t, i, tg, g in D:
        h = tg.get('highway')
        if t != 'w' or h not in HWD: continue
        p = W2(rings(g)[0])
        if min(q[0] for q in p) > 1640 or max(q[1] for q in p) < -900: continue
        hw, sw = HWD[h]; n = tg.get('name', '')
        if n == 'Great Western Road': hw, sw = 3.9, 0
        if n in ('Cochno Road',) and np.mean([q[1] for q in p]) < -560: sw = 0
        if n in ('Glasgow Road', 'Faifley Road'): hw = 4.0
        if n in ('Duntocher Road',): sw = 0
        if h == 'residential' and LineString(p).length < 22: hw = 2.5
        loop = tg.get('junction') in ('roundabout', 'circular')
        q = p if len(p) < 3 or loop else chaikin(p, 2)
        out.append(dict(id=i, name=n, hw=h, line=LineString(q), w=hw * S, side=sw, loop=loop, oneway=tg.get('oneway') == 'yes'))
    return out
ROADS = cached('roads', _roads)
# where people may walk: the drawn outline, plus the whole width of any street that runs along or just over it, pavements included
PLAY = max(parts_, key=lambda g: g.area) if hasattr((_u := unary_union([PLAY0] + [r['line'].intersection(PLAY0.buffer(17)).buffer(r['w'] + 1.95 * S * r['side'] + 1.6) for r in ROADS if r['name'] and r['name'] != 'Great Western Road' and r['line'].distance(PLAY0) < 8 and r['line'].intersection(PLAY0.buffer(17)).length > .55 * r['line'].length]).buffer(1.2).buffer(-1.2)), 'geoms') and (parts_ := list(_u.geoms)) else _u
PLAY = Polygon(PLAY.union(Point(230, -20).buffer(33)).union(sbox(203, -98, 247, -30)).exterior).simplify(.25)      # and up to Trinity's door
def _polys():
    core = unary_union([r['line'].buffer(r['w'], cap_style=1 if r['hw'] == 'service' else 1, quad_segs=6) for r in ROADS]); ROAD = core.buffer(2.6, quad_segs=6).buffer(-2.6, quad_segs=6)
    sv = unary_union([r['line'].buffer(r['w'], quad_segs=6) for r in ROADS if r['side']]).buffer(2.6, quad_segs=6).buffer(-2.6, quad_segs=6)
    walk = unary_union([r['line'].buffer(r['w'] + 1.95 * S, quad_segs=6, cap_style=1) for r in ROADS if r['side']])
    bl = unary_union([Polygon(W2(max(rings(g), key=len))).buffer(.25 * S) for t, i, tg, g in D if 'building' in tg])
    paths = []
    for t, i, tg, g in D:
        if t == 'w' and tg.get('highway') in ('footway', 'path', 'cycleway', 'steps', 'track'):
            l = LineString(W2(rings(g)[0])); h = tg['highway']
            if h in ('footway', 'cycleway') and l.length and l.intersection(walk.buffer(1.0)).length > .7 * l.length: continue
            paths.append((h, l, tg.get('surface', '')))
    P1 = unary_union([l.buffer(.85 * S, cap_style=2, quad_segs=4) for h, l, s in paths if h in ('footway', 'cycleway')]); P2 = unary_union([l.buffer(.75 * S, cap_style=2, quad_segs=4) for h, l, s in paths if h in ('path', 'track')])
    return dict(ROAD=ROAD, WALK=walk, PATH=P1, TRAIL=P2, paths=paths, BL=bl)
P = cached('polys', _polys)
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
def _merge():
    """the old street keeps its own kerb lines; everything else comes from the map"""
    s = pickle.load(open(TMP + 'strip_ground.pkl', 'rb')); Z = ZONE; hole = P['BL']
    road = unary_union([P['ROAD'].difference(Z), s['ROAD'].intersection(Z)]).buffer(.02).buffer(-.02)
    pave = unary_union([P['WALK'].difference(Z), s['PAVE'].intersection(Z)]).buffer(.25).buffer(-.25).difference(road)
    h = SHELF; far_ = h['hp'].buffer(4.0).intersection(sbox(463, -100, 510, -70)); a8 = h['line'].buffer(4.46); path_ = P['PATH'].buffer(.05); road = road.difference(h['pave']).difference(h['narrow']).difference(h['slot']).difference(h['wall'].buffer(.27)); road = road.difference(far_.difference(h['ter']).difference(a8))
    pave = unary_union([pave.difference(far_.difference(a8)), h['pave'], h['narrow'].difference(P['BL'])]).difference(h['wall'].buffer(.27)).difference(road)
    pave = pave.difference(hole.difference(Z)).buffer(-.12).buffer(.12); path = P['PATH'].difference(road).difference(pave).difference(hole); trail = P['TRAIL'].difference(road).difference(pave).difference(path).difference(hole); return dict(ROAD=road, PAVE=pave, PATH=path, TRAIL=trail)
def ground_polys(): return cached('ground', _merge)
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
