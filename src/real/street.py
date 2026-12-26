"""Dumbarton Road, Duntocher: from the Village Tavern to the Glenhead Tavern. Footprints from OpenStreetMap, fronts laid out from what street photos show."""
import os
import numpy as np, math, random, json, sys
from shapely.geometry import LineString, Polygon, Point, MultiPolygon, box as sbox
from shapely.ops import unary_union
import triangle
from geo import *; import art
SH = art.make(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tmp/sheet.png')
W = World(); R = random.Random(11); NIGHT = os.environ.get('MODE') == 'night'; W.rails, W.lamps, W.emit, W.doors, NR = [], [], [], [], random.Random(77)
# ------------------------------------------------ the line of the road
road = [(-215, 47), (-185, 46), (-160, 44.3), (-123.5, 38.9), (-81.8, 30.4), (-69, 27.4), (-41.9, 19.5), (-21.8, 12.6), (1.3, 4.1), (13.2, -.4), (28.8, -7.9), (46.6, -17.1), (61.7, -25.4), (80.7, -37.5), (90.6, -43.8), (116.7, -60), (143.3, -73.4), (167.2, -85), (190, -93.8), (212, -100)]
def chaikin(p, n=3):
    for _ in range(n): p = [p[0]] + [q for a, b in zip(p, p[1:]) for q in ((a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75))] + [p[-1]]
    return p
CL = np.array(chaikin(road)); SEG = np.linalg.norm(np.diff(CL, axis=0), axis=1); CS = np.concatenate([[0], np.cumsum(SEG)])
def at(s, t=0):
    """t is metres-free world units; + is the north side"""
    i = min(max(np.searchsorted(CS, s) - 1, 0), len(SEG) - 1); d = (CL[i+1] - CL[i]) / SEG[i]; p = CL[i] + d * (s - CS[i]); a = max(i-1, 0); b = min(i+2, len(CL)-1); e = CL[b] - CL[a]; e /= np.linalg.norm(e); return np.array([p[0] + e[1] * t, p[1] - e[0] * t])
def st(x, z):
    p = np.array([x, z]); a, b = CL[:-1], CL[1:]; d = b - a; t = np.clip(((p - a) * d).sum(1) / (d * d).sum(1), 0, 1); q = a + d * t[:, None]; D = np.linalg.norm(q - p, axis=1); i = D.argmin(); e = d[i] / SEG[i]; return CS[i] + t[i] * SEG[i], D[i] * np.sign(e[1] * (p[0] - q[i][0]) - e[0] * (p[1] - q[i][1]))
sx = lambda x: float(np.interp(x, CL[:, 0], CS))                         # distance along the road from an x position
def ang(s): a, b = at(s - .5), at(s + .5); return math.atan2(b[1] - a[1], b[0] - a[0])
HK = [(-215, -.2), (-123, .05), (-82, .3), (-42, .16), (-10, .18), (28, .22), (47, .3), (62, .5), (81, .92), (98, 1.05), (117, .7), (143, .4), (212, .6)]
KS, KY = [sx(a) for a, _ in HK], [b for _, b in HK]
from scipy.interpolate import PchipInterpolator
base = PchipInterpolator(KS, KY)
RW = 3.1                                                                  # half the carriageway: 8.7 m kerb to kerb
sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (v - a) / (b - a))))
DUNT = LineString([(61.7, -25.4), (57.2, -34.3), (47.5, -57), (35.8, -83.4), (10, -150)])
def land(x, z):
    """height of the ground before kerbs"""
    s, t = st(x, z); y = float(base(s)); 
    if t > 6.0:                                                           # the bank up to the flats and Beeches Road
        k = sm(sx(19), sx(27), s) * (sm(3.4, 8.5, DUNT.distance(Point(x, z))) if x < 62 and s < sx(66) else 0); y += k * 3.0 * sm(6.3, 14.5, t); y += (1 - k) * .012 * (t - 6) * (1 if s > sx(-5) else .3)
    if t < -5: y -= sm(5.4, 11, -t) * (.75 if sx(-15) < s < sx(112) else .25)
    return y
# ------------------------------------------------ ground plan
side = {'morrison': ([(-69, 27.4), (-72.5, 12), (-75.5, -2), (-80, -9), (-96, -22)], 2.5), 'old': ([(-69, 27.4), (-66.6, 42), (-64.1, 55.6), (-60, 78)], 2.3), 'chapel': ([(1.3, 4.1), (-2.5, -7), (-9.5, -26), (-17.5, -49.8), (-24, -68)], 2.6), 'dunt': ([(61.7, -25.4), (57.2, -34.3), (47.5, -57), (35.8, -83.4)], 2.5), 'will': ([(47.6, -17), (48.1, -1), (49.1, 15.9), (50.3, 40)], 2.1), 'beech': ([(116.7, -60), (110.8, -70.3), (104.3, -80), (97, -89)], 2.6)}
main = LineString(CL); ROAD = unary_union([main.buffer(RW, cap_style=2)] + [LineString(chaikin(p, 2)).buffer(w, cap_style=2) for p, w in side.values()]).buffer(3.2, quad_segs=10).buffer(-3.2, quad_segs=10)
strip = lambda s0, s1, t0, t1, n=1.5: Polygon([tuple(at(s, t0)) for s in np.arange(s0, s1 + .01, (s1 - s0) / max(2, round((s1 - s0) / n)))] + [tuple(at(s, t1)) for s in np.arange(s0, s1 + .01, (s1 - s0) / max(2, round((s1 - s0) / n)))][::-1])
S0, S1 = CS[0] + 1, CS[-1] - 1
PAVE = unary_union([strip(S0, S1, 0, 5.75), strip(S0, S1, 0, -4.75)] + [LineString(chaikin(p, 2)).buffer(w + 1.9, cap_style=2) for p, w in side.values()])
PAVE = unary_union([PAVE, Polygon([(-73.8, 21.9), (-75.7, 13), (-74, 9), (-60, 2.5), (-52, 6), (-41, 12), (-43, 17), (-68, 24)]),       # the wide corner by the tenement
                    Polygon([(-15, 1), (-17, -9), (-6, -13), (0, -4), (-8, 4)]), Polygon([(2, -10), (4, -4), (15.5, -9), (18, -11), (20, -10), (18, -4), (4, 1)]),
                    Polygon([(60, -33), (64, -30), (80, -40), (104, -56), (101, -60), (97.6, -54.5), (80.6, -44.2), (75.3, -40.8), (63.7, -34.2)]).buffer(.4)])
PAVE = PAVE.buffer(.8).buffer(-.8).difference(ROAD)
LAND = LineString([(-190, 45), *[tuple(p) for p in CL[12:-14]], (195, -96)]).buffer(62, cap_style=2); 
KH = .082                                                                 # kerb, 11.5 cm
def drop(x, z):                                                           # dropped kerbs at the crossings
    s, t = st(x, z); k = 1
    for q in (sx(11.5), sx(-78), sx(64)): k = min(k, sm(1.6, 3, abs(s - q)))
    return .12 + .88 * k
def camber(x, z):
    s, t = st(x, z); return .055 * (1 - min(1, abs(t) / RW) ** 2) if abs(t) < RW + 1 else 0
yroad = lambda x, z: land(x, z) + camber(x, z)
ypave = lambda x, z: land(x, z) + KH * drop(x, z) + .008 * max(0, min(3, abs(st(x, z)[1]) - RW))
def ytav(x, z):                                                           # the raised footway outside the Glenhead Tavern
    s, t = st(x, z); return ypave(x, z) + (.13 * sm(3.55, 3.6, t) if sx(80.5) < s < sx(97) else 0)
def tri_poly(poly, area, yf, mat, col, dirt=.4, occ=True):
    for g in (poly.geoms if hasattr(poly, 'geoms') else [poly]):
        if g.area < .02: continue
        g = g.simplify(.01); vs, seg, holes = [], [], []
        for k, r in enumerate([g.exterior, *g.interiors]):
            c = []
            for a, b in zip(r.coords[:-1], r.coords[1:]):
                n = max(1, int(math.hypot(b[0]-a[0], b[1]-a[1]) / 2.2)); c += [(a[0] + (b[0]-a[0]) * i / n, a[1] + (b[1]-a[1]) * i / n) for i in range(n)]
            o = len(vs); vs += c; seg += [(o + i, o + (i + 1) % len(c)) for i in range(len(c))]
            if k: holes.append(tuple(Polygon(r).representative_point().coords[0]))
        d = dict(vertices=np.array(vs), segments=np.array(seg)); 
        if holes: d['holes'] = np.array(holes)
        T = triangle.triangulate(d, f'pq20a{area}'); V, I = T['vertices'], T['triangles']; P = np.array([[x, yf(x, z), z] for x, z in V])
        N = np.zeros_like(P); f = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); fl = f[:, 1] < 0; I = np.where(fl[:, None], I[:, ::-1], I); f = np.where(fl[:, None], -f, f)
        for k in range(3): np.add.at(N, I[:, k], f)
        N /= np.linalg.norm(N, axis=1)[:, None]; W.mesh(mat).add(P, N, np.stack([P[:, 0], -P[:, 2]], 1), col, dirt, 'g', I)
        if occ: W.occ += [(P[i], N[i[0]], col) for i in I]
G_ROAD, G_PAVE, G_GRASS = (.125, .121, .115), (.165, .156, .142), (.070, .108, .028)
near = main.buffer(30)
tri_poly(ROAD, 5, yroad, 'road', G_ROAD, .6)
tav = strip(sx(80.3), sx(97.2), 3.56, 6.2, 1).buffer(.01); P2 = PAVE.difference(tav); tri_poly(P2, 5, ypave, 'pave', G_PAVE, .6); tri_poly(PAVE.intersection(tav), 2, ytav, 'pave', G_PAVE, .6)
rest = LAND.difference(ROAD).difference(PAVE); tri_poly(rest.intersection(near), 5, land, 'grass', G_GRASS, .5); tri_poly(rest.difference(near), 60, land, 'grass', G_GRASS, .5)
# kerbs: whin and concrete, laid end to end
def kerb(line, y0, y1, wd=.105, col=(.2, .195, .185), step=.65, inward=1):
    L = line.length; n = max(1, int(L / step)); rr = random.Random(int(L * 100)); pts = [line.interpolate(i * L / n) for i in range(n + 1)]
    for a, b in zip(pts, pts[1:]):
        ax, az, bx, bz = a.x, a.y, b.x, b.y; d = math.hypot(bx - ax, bz - az)
        if d < 1e-4: continue
        nx, nz = -(bz - az) / d * inward, (bx - ax) / d * inward; m = ((ax + bx) / 2, (az + bz) / 2)
        if abs(st(*m)[1]) > 26: continue
        j = rr.uniform(-.006, .006); k = rr.uniform(.8, 1.15); c = tuple(v * k for v in col); g = .005
        A = lambda x, z, y: (x, y, z); ux, uz = (bx - ax) / d * g, (bz - az) / d * g; a0, a1 = (ax + ux, az + uz), (bx - ux, bz - uz)
        q = lambda p, o: (p[0] + nx * o, p[1] + nz * o)
        top = [A(*p, y1(*p) + .006 + j) for p in (a0, a1, q(a1, wd), q(a0, wd))]; face = [A(*a0, y0(*a0) - .05), A(*a1, y0(*a1) - .05), A(*a1, y1(*a1) + .006 + j), A(*a0, y1(*a0) + .006 + j)]
        b0, b1 = q((ax, az), .006), q((bx, bz), .006); bk = [(A(*b0, y0(*b0) - .05), A(*b1, y0(*b1) - .05), A(*b1, y1(*b1) - .002), A(*b0, y1(*b0) - .002)), (A(*b0, y1(*b0) - .002), A(*b1, y1(*b1) - .002), A(*q((bx, bz), wd + .01), y1(*b1) - .002), A(*q((ax, az), wd + .01), y1(*b0) - .002))]
        for quad, up in ((top, 1), (face, 0), (bk[0], 0), (bk[1], 1)):
            if quad in bk: c = (.06, .057, .052)
            v = np.array(quad); nn = np.cross(v[1] - v[0], v[2] - v[0]); ok = nn[1] > 0 if up else nn @ np.array([-nx, 0, -nz]) > 0
            if not ok: v = v[::-1]
            o = rr.random() * 9; nv = nrm(np.cross(v[1] - v[0], v[2] - v[0])); W.mesh('kerb').add(v, nv, [[o, 0], [o + d, 0], [o + d, .12], [o, .12]] if ok else [[o, .12], [o + d, .12], [o + d, 0], [o, 0]], c, .5, 'g', [[0, 1, 2], [0, 2, 3]])
rp = PAVE.buffer(.02)
for g in (ROAD.geoms if hasattr(ROAD, 'geoms') else [ROAD]):
    for r in [g.exterior, *g.interiors]:
        ln = LineString(r.coords).intersection(rp); 
        for l in (ln.geoms if hasattr(ln, 'geoms') else [ln]):
            if l.length < .3 or l.geom_type != 'LineString': continue
            m = l.interpolate(l.length / 2); m2 = l.interpolate(l.length / 2 + .01); nx, nz = -(m2.y - m.y), (m2.x - m.x); inward = 1 if not ROAD.contains(Point(m.x + nx * 20, m.y + nz * 20)) else -1; kerb(l, yroad, ypave, inward=inward)
e = [tuple(at(s, 3.56)) for s in np.arange(sx(80.3), sx(97.2), .6)]; kerb(LineString(e), ypave, ytav, wd=.13, col=(.17, .155, .135), inward=-1)
GOCC = len(W.occ)
# ------------------------------------------------ paint on the road
def paint(pts, col, y=.012, wear=.4): 
    P = np.array([(x, yroad(x, z) + y, z) for x, z in pts]); n = np.cross(P[1] - P[0], P[2] - P[0]); P = P if n[1] > 0 else P[::-1]
    W.mesh('paint').add(P, Y, np.stack([P[:, 0], -P[:, 2]], 1), col, wear, 'g', [[0, i, i + 1] for i in range(1, len(P) - 1)])
WHT, YEL, RED = (.52, .52, .5), (.55, .36, .075), (.235, .085, .06)
def line(s0, s1, t, w, col, dash=None, wear=.4, t1=None):
    s = s0; t1 = t if t1 is None else t1
    while s < s1 - .01:
        e = min(s1, s + (dash[0] if dash else 1.2)); a, b = ((q - s0) / (s1 - s0) for q in (s, e)); T0, T1 = t + (t1 - t) * a, t + (t1 - t) * b
        paint([at(s, T0 - w/2), at(e, T1 - w/2), at(e, T1 + w/2), at(s, T0 + w/2)], col, wear=wear); s = e + (dash[1] if dash else 0)
XC = sx(11.5); XV = sx(-75.5); jn = {'mor': (sx(-76.5), sx(-64)), 'cha': (sx(-3.8), sx(5.2)), 'dun': (sx(57.5), sx(66)), 'bee': (sx(112), sx(121))}
js = {'old': (sx(-73), sx(-63.6)), 'wil': (sx(44), sx(51.6))}
gap = lambda s, d: any(a < s < b for a, b in d.values())
for s in np.arange(S0, S1, 4.3 * .9):                                       # centre line
    if abs(s + 1.4 - XC) < 11 or XV - 2 < s + 1.4 < XV + 13: continue
    line(s, s + 2.8, 0, .075, WHT, wear=.55)
for sg, d in ((1, jn), (-1, js)):                                          # double yellows
    for s in np.arange(sx(-120), sx(130), 1.2):
        if gap(s + .6, d) or abs(s + .6 - XC) < 10 or (sg > 0 and sx(42) < s < sx(57)): continue
        for o in (.2, .39): line(s, s + 1.2, sg * (RW - o), .062, YEL, wear=.35)
for sg in (1, -1):                                                        # zigzags and studs at the crossing by the Duntiglennan
    for e in (1, -1):
        for i in range(5):
            a = XC + e * (3.0 + i * 1.45); b = XC + e * (3.0 + (i + 1) * 1.45); k = (-1) ** i; lo, hi = min(a, b), max(a, b); t0, t1 = (sg * (RW - .35 - .15 * k), sg * (RW - .35 + .15 * k)); line(lo, hi, t0 if e > 0 else t1, .075, WHT, t1=t1 if e > 0 else t0, wear=.45)
            line(lo, hi, (.12 * k) if e > 0 else (-.12 * k), .075, WHT, t1=(-.12 * k) if e > 0 else (.12 * k), wear=.45) if sg > 0 else None
for t in np.arange(-RW + .3, RW - .2, .42):
    for q in (-1.05, 1.05): line(XC + q - .05, XC + q + .05, t, .1, WHT, wear=.3)
for e, t0, t1 in ((-2.3, -RW + .25, -.15), (2.3, .15, RW - .25)): paint([at(XC + e - .13, t0), at(XC + e + .13, t0), at(XC + e + .13, t1), at(XC + e - .13, t1)], WHT)
BJ = sx(-70.2)                                                            # yellow box at Morrison Street
for i in range(-9, 10):
    for k in (1, -1):
        p0 = np.array([i * 1.15 - 4 * k, -2.75]); p1 = np.array([i * 1.15 + 4 * k, 2.75]); ln = LineString([p0, p1]).intersection(sbox(-4.6, -2.75, 4.6, 2.75))
        if ln.is_empty or ln.length < .5 or ln.geom_type != 'LineString': continue
        (a, b), (c, d) = ln.coords; dx, dz = c - a, d - b; L = math.hypot(dx, dz); ox, oz = -dz / L * .04, dx / L * .04; paint([at(BJ + a - ox, b - oz), at(BJ + c - ox, d - oz), at(BJ + c + ox, d + oz), at(BJ + a + ox, b + oz)], YEL, wear=.5)
for t in (-2.75, 2.75): line(BJ - 4.6, BJ + 4.6, t, .08, YEL, wear=.45)
for q in (-4.6, 4.6): paint([at(BJ + q - .04, -2.75), at(BJ + q + .04, -2.75), at(BJ + q + .04, 2.75), at(BJ + q - .04, 2.75)], YEL)
for e, t0, t1 in ((-5.9, -RW + .2, -.1), (5.9, .1, RW - .2)): paint([at(BJ + e - .12, t0), at(BJ + e + .12, t0), at(BJ + e + .12, t1), at(BJ + e - .12, t1)], WHT)
def lay(s0, s1, t0, t1, col, wear=.3, y=.004):
    n = max(1, round((s1 - s0) / 1.5)); q = np.linspace(s0, s1, n + 1)
    for a, b in zip(q, q[1:]):
        for c, d in zip(np.linspace(t0, t1, 4), np.linspace(t0, t1, 4)[1:]):
            P = np.array([(x, yroad(x, z) + y, z) for x, z in (at(a, c), at(b, c), at(b, d), at(a, d))]); W.mesh('buff').add(P, Y, np.stack([P[:, 0], -P[:, 2]], 1), col, wear, 'g', [[0, 1, 2], [0, 2, 3]])
BUFF = (.255, .215, .155)
lay(XC + 2.2, XC + 24, -RW + .02, -.02, BUFF); lay(XC - 25, XC - 2.2, .02, RW - .02, BUFF); lay(sx(-65), sx(-56.5), -RW + .02, -.02, BUFF); lay(sx(-97), sx(-77), .02, RW - .02, BUFF); lay(BJ - 4.6, BJ + 4.6, -.6, RW - .1, (.2, .175, .135), .8)
for a, b, c, d, k in ((-52, -44, 1.2, 1.75, .075), (-34, -30.5, -2.2, -.7, .085), (24, 33, -1.0, -.45, .07), (66, 76, .9, 1.35, .075), (84, 87, -2.6, -.9, .08), (94, 104, 1.7, 2.3, .07), (-112, -100, -1.6, -1.1, .075), (34.5, 37, .4, 2.0, .082)): lay(sx(a), sx(b), c, d, (k, k * .97, k * .93), 0)   # trench repairs
B0, B1 = sx(43.5), sx(55)                                                  # the bus stop
lay(B0 - .1, B1 + .1, 1.22, 1.62, RED); lay(B0 - .15, B0 + .25, 1.6, RW - .05, RED); lay(B1 - .25, B1 + .15, 1.6, RW - .05, RED); line(B0, B1, 1.42, .12, YEL, (1.0, .45), wear=.35); line(B0, B1, RW - .16, .07, YEL, wear=.3)
for q in (B0, B1): paint([at(q - .05, 1.42), at(q + .05, 1.42), at(q + .05, RW - .1), at(q - .05, RW - .1)], YEL)
def letters(txt, s0, t0, h, w):                                           # BUS STOP, read by drivers heading east
    seg = {'B': [(0,0,0,1),(0,1,.7,1),(.7,1,.7,.5),(0,.5,.8,.5),(.8,.5,.8,0),(0,0,.8,0)], 'U': [(0,1,0,0),(0,0,.8,0),(.8,0,.8,1)], 'S': [(0,0,.8,0),(.8,0,.8,.5),(.8,.5,0,.5),(0,.5,0,1),(0,1,.8,1)], 'T': [(0,1,.8,1),(.4,0,.4,1)], 'O': [(0,0,.8,0),(.8,0,.8,1),(.8,1,0,1),(0,1,0,0)], 'P': [(0,0,0,1),(0,1,.8,1),(.8,1,.8,.5),(.8,.5,0,.5)]}
    for i, ch in enumerate(txt):
        for a, b, c, d in seg.get(ch, []):
            p, q = np.array([b * h, -(i + a) * w]), np.array([d * h, -(i + c) * w]); D = q - p; L = np.linalg.norm(D); D /= L; o = np.array([-D[1], D[0]]) * (.05 if abs(D[1]) < .5 else .11); p = p - D * .05; q = q + D * .05
            f = lambda v: at(s0 + v[0], t0 + v[1]); paint([f(p - o), f(q - o), f(q + o), f(p + o)], YEL, wear=.35)
letters('BUS', B0 + 2.2, RW - .42, 1.9, .40); letters('STOP', B0 + 5.6, RW - .38, 1.9, .31)
# ------------------------------------------------ colours
CR, WH, GY = (.52, .475, .36), (.66, .65, .61), (.21, .205, .2); DK = (.035, .037, .042); SLATE = (.1, .1, .108); STN = (.30, .235, .155); TRIM = (.46, .40, .29); UPVC = (.72, .72, .71); GUT = (.03, .03, .033); RBR = (.3, .125, .075); GALV = (.3, .31, .315)
WARM = [(1, .60, .26), (1, .68, .34), (1, .52, .20), (1, .76, .46), (.95, .84, .66)]
def lit(n):                                                               # what glows behind this glass on Christmas Eve
    if n == 'shop0' or n.startswith('vin'): k, c = .85, (1, .90, .72)
    elif n == 'win5': k, c = .62, (1, .56, .22)
    elif n == 'shop1': k, c = (.42, (1, .74, .42)) if NR.random() < .75 else (.06, (.5, .7, 1))
    elif n.startswith('shop'): k, c = (.36, (1, .72, .40)) if NR.random() < .5 else (.05, (.6, .7, 1))
    elif n.startswith('win'): k, c = (NR.uniform(.22, .55), NR.choice(WARM)) if NR.random() < .46 else (0, WARM[0])
    else: return (0, 0, 0)
    return tuple(k * v for v in c)
SIGNLIT = dict(spar=.85, post=.5, glen=.42, glenbar=.35, dunti=.42, vtfront=.45, board=.40, pharm=.10, cafe=.12)
def sheet(F, n, u0, v0, u1, v1, d, mat='sign', occ=True):
    a = SH[n]; c = lit(n) if mat == 'glass' else (SIGNLIT.get(n, 0),) * 3
    if mat == 'glass' and sum(c) > .1: P = [F.P(u0, v0, d + .02), F.P(u1, v0, d + .02), F.P(u1, v1, d + .02), F.P(u0, v1, d + .02)]; W.emit.append((np.array(P), F.N, c))
    F.q(mat, u0, v0, u1, v1, d, c, 0, uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=16, occ=occ)
def window(F, u, v, w, h, kind='tilt', sur=None, sill=True, inside=None, frame=UPVC, dep=.13):
    F.hole(u, v, u + w, v + h, dep, sur or None); d = -dep; f = .055; k = inside if inside is not None else R.randrange(8)
    par = W.patch(F.P(u, v, d + .05), F.U * w * S, Y * h * S, 14)
    bar = lambda a, b, c, e, q=.05: F.box('trim', a, b, c, e, d - .02, d + q, frame, .15, 'flrtu', par=par, occ=False)
    bar(u, u + w, v, v + f); bar(u, u + w, v + h - f, v + h); bar(u, u + f, v + f, v + h - f); bar(u + w - f, u + w, v + f, v + h - f)
    if kind == 'tilt': bar(u + f, u + w - f, v + h * .66, v + h * .66 + .05, .055)
    if kind in ('two', 'three'):
        for i in range(1, 2 if kind == 'two' else 3): x = u + w * i / (2 if kind == 'two' else 3); bar(x - .03, x + .03, v + f, v + h - f, .055)
    if kind == 'sash': bar(u + f, u + w - f, v + h * .5 - .025, v + h * .5 + .025, .055)
    sheet(F, f'win{k}', u + f, v + f, u + w - f, v + h - f, d, 'glass')
    if sill: F.box('trim', u - .06, u + w + .06, v - .1, v, -.02, .07, TRIM if sur is None else sur, .5, dens=10)
def surround(F, u, v, w, h, col, m=.16, d=.025, mat='harl'):
    for a, b, c, e in ((u - m, u, v - .1, v + h + m), (u + w, u + w + m, v - .1, v + h + m), (u, u + w, v + h, v + h + m)): F.box(mat, a, b, c, e, 0, d, col, .4, dens=14, occ=False)
def door(F, u, v, w, h, col, glass=0, dep=.22, frame=UPVC):
    W.doors.append(F.P(u + w / 2, 0, .5)[[0, 2]]); F.hole(u, v, u + w, v + h, dep); par = W.patch(F.P(u, v, -dep + .06), F.U * w * S, Y * h * S, 14); b = lambda a, c, e, g, q, k: F.box('trim', a, c, e, g, -dep - .02, -dep + q, k, .15, par=par, occ=False)
    b(u, u + .06, v, v + h, .07, frame); b(u + w - .06, u + w, v, v + h, .07, frame); b(u, u + w, v + h - .06, v + h, .07, frame); F.q('trim', u + .06, v, u + w - .06, v + h - .06, -dep + .03, col, .2, patch=par)
    if glass: sheet(F, 'win0' if glass == 1 else 'shop1', u + .16, v + (h * .45 if glass == 1 else .3), u + w - .16, v + h - .2, -dep + .034, 'glass')
    else:
        for e, g in ((.15, .42), (.5, .9)): 
            for a, c in ((.14, .47), (.53, .86)): F.box('trim', u + w * a, u + w * c, v + h * e, v + h * g, -dep + .03, -dep + .045, tuple(q * 1.05 for q in col), .1, par=par, occ=False)
    F.box('trim', u + w - .16, u + w - .13, v + 1.0, v + 1.14, -dep + .03, -dep + .09, (.5, .48, .42), 0, par=par, occ=False)
def shutter(F, u, v, w, h, col=(.3, .31, .32), dep=.1): F.hole(u, v, u + w, v + h, dep); F.q('shut', u, v, u + w, v + h, -dep, col, .7); F.box('trim', u, u + w, v + h - .28, v + h, -dep, .02, tuple(c * .85 for c in col), .5, dens=12)
def shopwin(F, u, v, w, h, n=2, ins='shop0', frame=DK, dep=.12, vinyl=None):
    F.hole(u, v, u + w, v + h, dep); d = -dep; par = W.patch(F.P(u, v, d + .06), F.U * w * S, Y * h * S, 14); b = lambda a, c, e, g: F.box('trim', a, c, e, g, d - .02, d + .06, frame, .2, par=par, occ=False)
    b(u, u + w, v, v + .07); b(u, u + w, v + h - .07, v + h)
    for i in range(n + 1): x = u + (w - .06) * i / n; b(x, x + .06, v, v + h)
    for i in range(n):
        a, c = u + (w - .06) * i / n + .06, u + (w - .06) * (i + 1) / n; k = vinyl[i % len(vinyl)] if vinyl else None; sheet(F, k or ins, a, v + .07, c, v + h - .07, d, 'glass')
def fascia(F, u, v, w, h, sign, col, d=.14, pad=.0, cornice=True):
    F.box('trim', u, u + w, v, v + h, 0, d, col, .4, dens=16)
    if cornice: F.box('trim', u - .04, u + w + .04, v + h, v + h + .07, 0, d + .1, tuple(c * .8 for c in col), .5, dens=12)
    if sign:
        r = SH[sign][4]; sw = min(w - .1, (h - 2 * pad) * r); sh = sw / r; x = u + (w - sw) / 2; y = v + (h - sh) / 2; sheet(F, sign, x, y, x + sw, y + sh, d + .012)
def awning(F, u, v, w, drop_, out, col, sign=None, strip_=.2):
    P = F.P; W.poly('cloth', [P(u, v - drop_, out), P(u + w, v - drop_, out), P(u + w, v, .02), P(u, v, .02)], col, None, .3, dens=14, two=True)
    for x, n in ((u, 1), (u + w, 0)):
        t = [P(x, v, .02), P(x, v - drop_, out), P(x, v - drop_, .02)]; W.poly('cloth', t if n else t[::-1], col, None, .3, dens=10, two=True)
    F.box('cloth', u, u + w, v - drop_ - strip_, v - drop_, out - .01, out, col, .3, 'fb', dens=14)
    if sign: a = SH[sign]; hh = strip_ * .9; ww = min(w * .95, hh * a[4]); x = u + (w - ww) / 2; sheet(F, sign, x, v - drop_ - strip_ + .01, x + ww, v - drop_ - strip_ + .01 + hh, out + .006, occ=False)
def pipe(F, u, v0, v1, d=.09, r=.045, col=GUT): W.cyl('trim', F.P(u, v0, d), F.P(u, v1, d), r * S, r * S, col, 6, dirt=.4); [F.box('trim', u - .07, u + .07, v - .02, v + .02, 0, d + .05, col, .3, dens=5, occ=False) for v in np.arange(v0 + .8, v1, 1.9)]
def gutter(F, u0, u1, v, d=.28): F.box('trim', u0, u1, v - .02, v + .1, d - .1, d + .03, GUT, .3, dens=8); F.box('trim', u0, u1, v - .16, v - .02, .0, d - .1, (.09, .085, .08), .3, 'fu', dens=8)
def chimney(p, y0, h, along, l=1.5, w=.75, col=CR, mat='harl', pots=4):
    """p = world xz, along = unit vector of its length"""
    a = np.array([along[0], along[1]]); c = np.array(p); F0 = Frame(W, c - a * l / 2 * S + np.array([-a[1], a[0]]) * w / 2 * S, c + a * l / 2 * S + np.array([-a[1], a[0]]) * w / 2 * S, y0, h, mat, col, .8, 10); n = -w
    F0.box(mat, 0, l, 0, h, n, 0, col, .8, 'flr', dens=10); W.poly(mat, [F0.P(l, 0, n), F0.P(0, 0, n), F0.P(0, h, n), F0.P(l, h, n)], col, None, .8, dens=10)
    F0.box(mat, -.07, l + .07, h, h + .14, n - .07, .07, tuple(q * .7 for q in col), .8, 'flrtu', dens=8); W.poly(mat, [F0.P(l + .07, h, n - .07), F0.P(-.07, h, n - .07), F0.P(-.07, h + .14, n - .07), F0.P(l + .07, h + .14, n - .07)], tuple(q * .7 for q in col), None, .8, dens=8)
    for i in range(pots): u = l * (i + .5) / pots; W.cyl('trim', F0.P(u, h + .14, n / 2), F0.P(u, h + .62, n / 2), .13 * S, .105 * S, [(.36, .19, .11), (.42, .33, .2), (.3, .16, .1)][i % 3], 7, dirt=.5); W.cyl('trim', F0.P(u, h + .62, n / 2), F0.P(u, h + .68, n / 2), .13 * S, .13 * S, (.12, .1, .09), 7, True)
def dish(F, u, v, r=.32): W.cyl('trim', F.P(u, v, .05), F.P(u + .05, v + .02, .35), .02, .02, (.2, .2, .2), 5, occ=False); c = F.P(u + .05, v + .06, .42); n = nrm(F.N * .8 + np.array([.5, .25, .2])); a = nrm(np.cross(n, Y)); b = np.cross(n, a); P = [c + (a * math.cos(t) + b * math.sin(t) * .95) * r * S - n * .0 for t in np.linspace(0, 2 * math.pi, 15)[:-1]]; P = P if np.cross(P[1] - P[0], P[2] - P[0]) @ n > 0 else P[::-1]; W.poly('trim', P, (.13, .13, .135), None, .2, dens=20, two=True)
def roof(F, depth, ev, rise, over=.25, mat='slate', col=SLATE, gl=0, gr=0, back=True, hip=False, u0=0, u1=None):
    """pitched roof over the frame: ridge halfway back"""
    u1 = F.W if u1 is None else u1; a, b = u0 - gl, u1 + gr; e = ev; m = -depth / 2; P = F.P; sl = rise / (depth / 2); lo = e - over * sl; k = depth / 2 * .95 if hip else 0
    q = lambda pts: W.poly(mat, pts, col, None, .5, dens=9)
    q([P(a, lo, over), P(b, lo, over), P(b - k, e + rise, m), P(a + k, e + rise, m)])
    if back: q([P(b, lo, -depth - over), P(a, lo, -depth - over), P(a + k, e + rise, m), P(b - k, e + rise, m)])
    if hip: q([P(b, lo, over), P(b, lo, -depth - over), P(b - k, e + rise, m)]); q([P(a, lo, -depth - over), P(a, lo, over), P(a + k, e + rise, m)])
    F.box('trim', a + k, b - k, e + rise - .05, e + rise + .06, m - .1, m + .1, tuple(c * .8 for c in col), .4, dens=6)
    for x in ((a, b) if not hip else ()):                                   # verge boards
        s = 1 if x == b else -1; d = .05
        for z0, z1 in ((over, m), (m, -depth - over)):
            v0, v1 = (lo, e + rise) if z0 == over else (e + rise, lo); t = [P(x, v0 - .14, z0), P(x, v1 - .14, z1), P(x, v1 + .02, z1), P(x, v0 + .02, z0)]; W.poly('trim', t if s > 0 else t[::-1], (.05, .05, .05), None, .4, dens=6)
def gable(F, rise, col=None, mat=None): 
    """triangle on top of a side wall"""
    W.poly(mat or F.mat, [F.P(0, F.H, 0), F.P(F.W, F.H, 0), F.P(F.W / 2, F.H + rise, 0)], col or F.col, None, F.dirt, dens=12, off=F.off)
def solid(poly, h=1): W.boxes.append([[[round(float(a), 2), round(float(b), 2)] for a, b in poly], h])
def block(front0, front1, depth, y=None):
    """four frames round a rectangle whose front runs front0 -> front1 seen from the street; depth in metres"""
    a, b = np.array(front0, float), np.array(front1, float); u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]]); c, d = b - n * depth * S, a - n * depth * S
    y = min(land(*p) for p in (a, b, c, d)) if y is None else y; solid([a, b, c, d], 9); return a, b, c, d, y, u, n
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/houses.py').read())
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/things.py').read())
if NIGHT: exec(open(os.path.dirname(os.path.abspath(__file__)) + '/winter.py').read())
