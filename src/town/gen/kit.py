"""Small things that are used over and over: windows, doors, cars, lamps, bins, fences. Each is one mesh placed many times. Sizes in metres here, world units on the way out."""
import numpy as np, math, random, struct, sys
from base import S, TMP, OUT, NAT
import carshape as CS, kart
UV = kart.make() if ('art' in sys.argv or not __import__('os').path.exists(TMP + 'uv.pkl')) else __import__('pickle').load(open(TMP + 'uv.pkl', 'rb'))
if 'art' in sys.argv: __import__('pickle').dump(UV, open(TMP + 'uv.pkl', 'wb'))
PLAIN, GLASS, GLOW, TEX, SKIN, SNOW, BULB, WALL = range(8)
WH = UV['white']; WC = ((WH[0] + WH[2]) / 2, (WH[1] + WH[3]) / 2)
nrm = lambda v: np.asarray(v, float) / (np.linalg.norm(v) or 1)
class M:
    """a model under construction. tint: 0 as painted, 1 takes colour A, 2 takes colour B"""
    def __init__(s, name, stretch=False): s.name, s.st = name, stretch; s.P, s.N, s.T, s.C, s.Q, s.L, s.I = [], [], [], [], [], [], []; s.n = 0; s.occ = []; s.d = dict(part=PLAIN, rough=.6, tint=0, spec=.04, ao=1.)
    def add(s, P, N, T, col, I, sl=None, occ=False, **k):
        d = {**s.d, **k}; P = np.asarray(P, float); m = len(P); s.P.append(P); s.N.append(np.tile(N, (m, 1)) if np.ndim(N) == 1 else np.asarray(N, float)); s.T.append(np.tile(WC, (m, 1)) if T is None else np.asarray(T, float)); s.C.append(np.tile([*col, [0, .5, 1][d['tint']]], (m, 1)) if np.ndim(col) == 1 else np.column_stack([col, np.full(m, [0, .5, 1][d['tint']])]))
        s.Q.append(np.column_stack([np.full(m, d['rough']), np.full(m, d['spec']), np.full(m, d['part'] / 16), np.full(m, d['ao']) if np.ndim(d['ao']) == 0 else d['ao']])); s.L.append(np.zeros((m, 2)) if sl is None else np.asarray(sl, float)); I = np.asarray(I); s.I.append(I + s.n); s.n += m
        if occ: s.occ += [(P[t], col if np.ndim(col) == 1 else col[t[0]], None if sl is None else np.asarray(sl)[t]) for t in I]
    def quad(s, p, col, uv=None, sl=None, **k):
        p = np.asarray(p, float); n = nrm(np.cross(p[1] - p[0], p[3] - p[0])) if np.linalg.norm(np.cross(p[1] - p[0], p[3] - p[0])) > 1e-12 else nrm(np.cross(p[2] - p[1], p[3] - p[1])); s.add(p, n, uv, col, [[0, 1, 2], [0, 2, 3]], sl, **k)
    def box(s, x0, x1, y0, y1, z0, z1, col, faces='fblrtu', a=(0, 0), b=(0, 0), **k):
        """a = how the left and right edges follow the width (-.5, .5), b = how bottom and top follow the height"""
        X, Yy, Z, A, B = (x0, x1), (y0, y1), (z0, z1), a, b
        F = {'f': ((0,0,1),(1,0,1),(1,1,1),(0,1,1)), 'b': ((1,0,0),(0,0,0),(0,1,0),(1,1,0)), 'l': ((0,0,0),(0,0,1),(0,1,1),(0,1,0)), 'r': ((1,0,1),(1,0,0),(1,1,0),(1,1,1)), 't': ((0,1,1),(1,1,1),(1,1,0),(0,1,0)), 'u': ((0,0,0),(1,0,0),(1,0,1),(0,0,1))}
        NN = {'f': (0,0,1), 'b': (0,0,-1), 'l': (-1,0,0), 'r': (1,0,0), 't': (0,1,0), 'u': (0,-1,0)}
        for f in faces: p = [(X[i], Yy[j], Z[q]) for i, j, q in F[f]]; s.add(p, NN[f], None, col, [[0, 1, 2], [0, 2, 3]], [(A[i], B[j]) for i, j, q in F[f]], **k)
    def cyl(s, p, q, r0, r1, col, seg=8, cap=False, **k):
        p, q = np.asarray(p, float), np.asarray(q, float); ax = nrm(q - p); u = nrm(np.cross(ax, [0, 1, 0] if abs(ax[1]) < .9 else [1, 0, 0])); v = np.cross(ax, u); P, N, I = [], [], []
        for i in range(seg + 1): t = i / seg * 2 * math.pi; d = u * math.cos(t) + v * math.sin(t); P += [p + d * r0, q + d * r1]; N += [d, d]
        for i in range(seg): j = i * 2; I += [[j, j + 2, j + 3], [j, j + 3, j + 1]]
        P = np.array(P); f = np.cross(P[I[0][1]] - P[I[0][0]], P[I[0][2]] - P[I[0][0]]); I = I if f @ N[0] > 0 else [x[::-1] for x in I]; s.add(P, N, None, col, I, **k)
        if cap: c = [q + (u * math.cos(t) + v * math.sin(t)) * r1 for t in np.arange(seg) / seg * 2 * math.pi]; n = np.cross(c[1] - c[0], c[2] - c[0]); c = c if n @ ax > 0 else c[::-1]; s.add(c, ax, None, col, [[0, i, i + 1] for i in range(1, seg - 1)], **k)
    def lump(s, x0, x1, z0, z1, y, h, col=(.80, .82, .86), a=(0, 0), b=(0, 0), e=.35, **k):
        """a pillow of snow on a ledge"""
        w, d = (x1 - x0), (z1 - z0); R = [(0, 0), (.0, .55), (e * .5, .92), (e, 1.)]; P, N, L = [], [], []
        for o, v in R:
            q = o * min(d, .3) * .9
            for i, (cx, cz) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): P.append(((x0 + q) if cx == 0 else (x1 - q), y + h * v, (z0 + q) if cz == 0 else (z1 - q))); N.append(nrm([(-1, 1)[cx] * (1 - v * .9), .25 + v, (-1, 1)[cz] * (1 - v * .9)])); L.append((a[cx], b[0]))
        I = []
        for r in range(3):
            for i in range(4): j = (i + 1) % 4; q = r * 4; I += [[q + j, q + i, q + 4 + i], [q + j, q + 4 + i, q + 4 + j]]
        I += [[14, 13, 12], [15, 14, 12]]; s.add(P, N, [(p[0], p[2]) for p in P], col, I, L, part=SNOW, **k)
    def arr(s): return tuple(np.concatenate(q) if len(q) else np.zeros((0, 3)) for q in (s.P, s.N, s.T, s.C, s.Q, s.L, s.I))
KIT = {}
def model(name, stretch=False, lod=None):
    def deco(f): m = M(name, stretch); f(m); m.lod = lod; KIT[name] = m; return f
    return deco
W1 = (1, 1, 1); L_, R_, C_ = (-.5, -.5), (.5, .5), (-.5, .5)
# ------------------------------------------------ windows: colour A is the frame, colour B the wall
def reveal(m, d=.10, sill=True):
    k = dict(part=WALL, tint=2, rough=.9)
    m.quad([(0, 0, -d), (0, 0, 0), (0, 0, 0), (0, 0, -d)], (.86,) * 3, sl=[(-.5, 0), (-.5, 0), (-.5, 1), (-.5, 1)], **k) if False else None
    m.add([(0, 0, -d), (0, 0, 0), (0, 0, 0), (0, 0, -d)], (1, 0, 0), None, (.9,) * 3, [[0, 3, 2], [0, 2, 1]], [(-.5, 0), (-.5, 0), (-.5, 1), (-.5, 1)], ao=np.array([.6, .95, .95, .6]), **k); m.add([(0, 0, -d), (0, 0, 0), (0, 0, 0), (0, 0, -d)], (-1, 0, 0), None, (.9,) * 3, [[0, 1, 2], [0, 2, 3]], [(.5, 0), (.5, 0), (.5, 1), (.5, 1)], ao=np.array([.6, .95, .95, .6]), **k)
    m.add([(0, 0, -d), (0, 0, -d), (0, 0, 0), (0, 0, 0)], (0, -1, 0), None, (.72,) * 3, [[0, 1, 2], [0, 2, 3]], [(-.5, 1), (.5, 1), (.5, 1), (-.5, 1)], ao=np.array([.45, .45, .8, .8]), **k)
    if sill: m.box(-.07, .07, -.075, .0, -d, .065, (.52, .50, .46), 'flrtu', L_[:1] + R_[:1], rough=.85); m.lump(-.075, .075, -d + .03, .075, 0, .055, a=C_)
def frame(m, bars, d=.10, f=.062, t=.045, bead=True):
    """bars: list of (orientation, position 0..1 across or up, thickness)"""
    k = dict(tint=1, rough=.35, spec=.045); z0, z1 = -d - .01, -d + t
    m.box(0, 0, 0, f, z0, z1, W1, 'ft', C_, **k); m.box(0, 0, -f, 0, z0, z1, W1, 'fu', C_, (1, 1), **k); m.box(0, f, f, -f, z0, z1, W1, 'fr', L_, (0, 1), **k); m.box(-f, 0, f, -f, z0, z1, W1, 'fl', R_, (0, 1), **k)
    for b in bars:
        if b[0] == 'v': e = b[1] - .5; m.box(-b[2] / 2, b[2] / 2, f, -f, z0, z1, W1, 'flr', (e, e), (0, 1), **k)
        else: x0, x1 = (b[3], b[4]) if len(b) > 3 else (0, 1); m.box(f * (x0 == 0), -f * (x1 == 1), -b[2] / 2, b[2] / 2, z0, z1, W1, 'ftu', (x0 - .5, x1 - .5), (b[1], b[1]), **k)
    g = .02; m.add([(g, g, -d), (-g, g, -d), (-g, -g, -d), (g, -g, -d)], (0, 0, 1), [(0, 0), (1, 0), (1, 1), (0, 1)], W1, [[0, 1, 2], [0, 2, 3]], [(-.5, 0), (.5, 0), (.5, 1), (-.5, 1)], part=GLASS, rough=.05)
@model('win1', True)
def f(m): reveal(m); frame(m, [('h', .70, .06)])
@model('win2', True)
def f(m): reveal(m); frame(m, [('v', .5, .075), ('h', .72, .055, 0, .5)])
@model('win3', True)
def f(m): reveal(m); frame(m, [('v', .27, .075), ('v', .73, .075), ('h', .72, .055, 0, .27), ('h', .72, .055, .73, 1)])
@model('win4', True)
def f(m): reveal(m); frame(m, [('v', .33, .075), ('v', .67, .075), ('h', .74, .055)])
@model('wins', True)
def f(m): reveal(m, .14); frame(m, [('h', .5, .055)], .14, .055)
@model('winp', True)
def f(m): reveal(m); frame(m, [])
@model('winf', True)
def f(m):                                                                   # the same from far away
    m.add([(0, 0, -.03)] * 4, (0, 0, 1), None, W1, [[0, 1, 2], [0, 2, 3]], [(-.5, 0), (.5, 0), (.5, 1), (-.5, 1)], tint=1, rough=.4); z = -.02; g = .07
    for a, b in ((-.5, 0), (0, .5)): m.add([(g if a < 0 else .035, g, z), (-g if b > 0 else -.035, g, z), (-g if b > 0 else -.035, -g, z), (g if a < 0 else .035, -g, z)], (0, 0, 1), [(a + .5, 0), (b + .5, 0), (b + .5, 1), (a + .5, 1)], W1, [[0, 1, 2], [0, 2, 3]], [(a, 0), (b, 0), (b, 1), (a, 1)], part=GLASS, rough=.05)
    m.add([(-.07, -.07, .02), (.07, -.07, .02), (.07, .03, .02), (-.07, .03, .02)], (0, .5, .85), None, (.55, .54, .52), [[0, 1, 2], [0, 2, 3]], [(-.5, 0), (.5, 0), (.5, 0), (-.5, 0)])
def door(m, step=True):
    d = .10; reveal(m, d, False); k = dict(tint=1, rough=.35); f = .06; fr = dict(rough=.35); w = (.80, .80, .78)
    m.box(0, 0, -f, 0, -d - .01, -d + .05, w, 'fu', C_, (1, 1), **fr); m.box(0, f, 0, -f, -d - .01, -d + .05, w, 'fr', L_, (0, 1), **fr); m.box(-f, 0, 0, -f, -d - .01, -d + .05, w, 'fl', R_, (0, 1), **fr)
    m.add([(f, 0, -d + .01), (-f, 0, -d + .01), (-f, -f, -d + .01), (f, -f, -d + .01)], (0, 0, 1), [(0, 0), (1, 0), (1, 1), (0, 1)], W1, [[0, 1, 2], [0, 2, 3]], [(-.5, 0), (.5, 0), (.5, 1), (-.5, 1)], part=TEX, **k)
    if step: m.box(-.12, .12, -.17, 0, -d, .32, (.40, .39, .37), 'flrt', C_, rough=.9); m.box(-.12, .12, -.34, -.17, -d, .60, (.38, .37, .35), 'flrt', C_, rough=.9); m.lump(-.12, .12, .33, .6, -.17, .05, a=C_)
@model('door', True)
def f(m): door(m)
@model('gar', True)
def f(m): door(m, False)
@model('wreath')
def f(m):
    r = random.Random(3); n = 26
    for i in range(n):
        for q in range(2): t = i / n * 6.283 + q * .1; R = .15 + r.uniform(-.02, .03); c = np.array([math.cos(t) * R, math.sin(t) * R, .03 + q * .015]); a = t + r.uniform(.6, 1.5) * (1 if q else -1); u = np.array([math.cos(a), math.sin(a), r.uniform(0, .5)]) * .075; v = np.array([-math.sin(a), math.cos(a), 0]) * .03; g = r.uniform(.7, 1.3); m.quad([c - v, c + u * .5 - v, c + u + v * .2, c + u * .5 + v * 1.4], (.035 * g, .085 * g, .03 * g), rough=.7)
    for i in range(9): t = i / 9 * 6.283; m.cyl((math.cos(t) * .15, math.sin(t) * .15, .04), (math.cos(t) * .15, math.sin(t) * .15, .075), .016, .012, (.55, .03, .03), 5, True, rough=.3)
    for s in (-1, 1): m.quad([(0, -.15, .08), (s * .09, -.11, .09), (s * .10, -.19, .09), (0, -.17, .08)][::s], (.6, .02, .03), rough=.5); m.quad([(0, -.16, .08), (s * .03, -.17, .085), (s * .07, -.31, .06), (s * .03, -.32, .06)][::s], (.55, .02, .03), rough=.5)
# ------------------------------------------------ roofs and walls
@model('dish')
def f(m):
    m.cyl((0, 0, 0), (.05, .02, .30), .018, .018, (.22, .22, .23), 6); c = np.array([.05, .06, .38]); n = nrm([.45, .30, .8]); u = nrm(np.cross([0, 1, 0], n)); v = np.cross(n, u); R = [c + (u * math.cos(t) + v * math.sin(t)) * .30 for t in np.arange(16) / 16 * 6.283]; P = R + [c - n * .05]; I = [[i, (i + 1) % 16, 16] for i in range(16)]; m.add(P, n, None, (.13, .13, .14), I); m.add(P, -n, None, (.10, .10, .11), [x[::-1] for x in I]); m.cyl(c - v * .3, c + n * .28 - v * .05, .010, .010, (.2, .2, .2), 4); m.cyl(c + n * .28 - v * .05, c + n * .20 - v * .03, .035, .03, (.6, .6, .6), 6, True)
@model('aerial')
def f(m):
    g = (.42, .43, .44); m.cyl((0, 0, 0), (0, 1.7, 0), .018, .015, g, 5); m.cyl((-.55, 1.62, 0), (.55, 1.68, 0), .010, .010, g, 4)
    for i in range(11): x = -.5 + i * .1; w = .09 + .012 * i; m.cyl((x, 1.625 + x * .054, -w), (x, 1.625 + x * .054, w), .005, .005, g, 3)
    m.box(.44, .46, 1.52, 1.82, -.16, .16, g)
@model('pot')
def f(m): c = (.36, .185, .11); m.cyl((0, 0, 0), (0, .42, 0), .125, .10, c, 10, rough=.85); m.cyl((0, .42, 0), (0, .48, 0), .13, .13, tuple(v * .8 for v in c), 10, True, rough=.85); m.cyl((0, .481, 0), (0, .482, 0), .085, .08, (.01, .01, .01), 8, True)
@model('cowl')
def f(m): c = (.45, .44, .40); m.cyl((0, 0, 0), (0, .55, 0), .10, .10, c, 10, rough=.7); m.cyl((0, .60, 0), (0, .72, 0), .17, .03, (.30, .30, .30), 10, True); m.cyl((0, .55, 0), (0, .60, 0), .05, .05, (.05, .05, .05), 6)
@model('metre')
def f(m): m.box(-.22, .22, 0, .60, 0, .14, (.62, .62, .60), 'flrtu', rough=.5); m.box(-.18, .18, .04, .56, .14, .145, (.55, .55, .54), 'f', rough=.4); m.lump(-.22, .22, 0, .14, .60, .05)
@model('light')
def f(m): m.box(-.05, .05, -.08, .04, 0, .05, (.03, .03, .03)); m.cyl((0, -.06, .12), (0, .14, .12), .055, .07, (1, .86, .62), 8, True, part=GLOW); m.cyl((0, .14, .12), (0, .22, .12), .09, .01, (.03, .03, .03), 8, True)
# ------------------------------------------------ street things
STEEL = (.27, .275, .28)
def lamp(m, h, arm, base=.075, top=.042, seg=9, led=True):
    m.cyl((0, -.15, 0), (0, 1.15, 0), base, base, STEEL, seg, rough=.5, spec=.12); m.cyl((0, 1.15, 0), (0, h, 0), base * .72, top, STEEL, seg, rough=.5, spec=.12); m.box(-.035, .035, .35, .95, base - .012, base + .004, (.20, .205, .21), 'flr')
    if arm: m.cyl((0, h, 0), (0, h + .16, arm), top, .028, STEEL, 6, rough=.45, spec=.3)
    y, z = h + (.16 if arm else 0), arm; k = (.17, .175, .18); w, l = .12, .52
    P = [(-w, y - .05, z - .05), (w, y - .05, z - .05), (w * .8, y - .05, z + l), (-w * .8, y - .05, z + l)]; Q = [(-w * .8, y + .06, z - .02), (w * .8, y + .06, z - .02), (w * .5, y + .02, z + l - .04), (-w * .5, y + .02, z + l - .04)]; m.quad(Q[::-1], k)
    for i in range(4): j = (i + 1) % 4; m.quad([P[j], P[i], Q[i], Q[j]], k)
    m.quad(P, k); m.quad([(-w * .72, y - .055, z + .06), (w * .72, y - .055, z + .06), (w * .6, y - .055, z + l - .05), (-w * .6, y - .055, z + l - .05)], (1, .80, .54), part=GLOW); m.lump(-w * .8, w * .8, z - .02, z + l - .04, y + .05, .06)
LAMPH = {'lamp8': (8.0, 1.0), 'lamp6': (5.8, .45)}
@model('lamp8')
def f(m): lamp(m, *LAMPH['lamp8'], .09, .05)
@model('lamp6')
def f(m): lamp(m, *LAMPH['lamp6'])
@model('bin')
def f(m):
    k = dict(tint=1, rough=.55); a, b = (.20, .24), (.24, .30); y1 = .93; p = lambda x, y, z: (x, y, z); lo = [(-a[0], .07, -.20), (a[0], .07, -.20), (a[0], .07, .22), (-a[0], .07, .22)]; hi = [(-b[0], y1, -.28), (b[0], y1, -.28), (b[0], y1, .30), (-b[0], y1, .30)]
    for i in range(4): j = (i + 1) % 4; m.quad([lo[j], lo[i], hi[i], hi[j]], W1, **k)
    m.box(-.26, .26, y1, y1 + .045, -.32, .33, W1, **k); m.quad([(-.24, y1 + .045, .32), (.24, y1 + .045, .32), (.21, y1 + .10, -.26), (-.21, y1 + .10, -.26)], W1, **k); [m.cyl((x - .03 * np.sign(x), .10, -.24), (x + .03 * np.sign(x), .10, -.24), .10, .10, (.03, .03, .03), 10, True) for x in (-.2, .2)]; m.cyl((-.2, y1 + .03, -.36), (.2, y1 + .03, -.36), .018, .018, W1, 6, **k); m.lump(-.25, .25, -.30, .33, y1 + .05, .11)
@model('cab')
def f(m): g = (.045, .075, .055); m.box(-.40, .40, 0, 1.18, -.20, .20, g, 'fblr', rough=.5); m.box(-.43, .43, 1.18, 1.24, -.23, .23, g, rough=.5); m.box(-.44, .44, -.05, .05, -.24, .24, (.35, .35, .34)); m.box(-.005, .005, .1, 1.12, .20, .206, (.01, .02, .015), 'f'); m.box(.10, .13, .6, .72, .20, .225, (.3, .3, .3)); m.lump(-.43, .43, -.23, .23, 1.24, .10)
@model('sign20')
def f(m): u = UV['s20']; m.cyl((0, -.05, 0), (0, 2.75, 0), .030, .030, STEEL, 7, rough=.45, spec=.3); y = 2.42; m.quad([(-.24, y - .24, .035), (.24, y - .24, .035), (.24, y + .24, .035), (-.24, y + .24, .035)], W1, [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])], part=TEX, rough=.4); m.quad([(.24, y - .24, .03), (-.24, y - .24, .03), (-.24, y + .24, .03), (.24, y + .24, .03)], (.3, .3, .31))
@model('bollard')
def f(m): m.cyl((0, -.05, 0), (0, .95, 0), .06, .06, (.03, .03, .032), 9, rough=.5); m.cyl((0, .95, 0), (0, 1.02, 0), .075, .03, (.03, .03, .032), 9, True); m.cyl((0, .80, 0), (0, .88, 0), .062, .062, (.7, .7, .68), 9); m.lump(-.05, .05, -.05, .05, 1.0, .06)
@model('guard', True)
def f(m):                                                                   # galvanised pedestrian rail, one 2 m bay
    g = (.33, .335, .34); k = dict(rough=.4, spec=.3)
    for e in (-.5,): m.box(-.025, .025, -.05, 1.02, -.025, .025, g, 'fblrt', (e, e), **k)
    for y, t in ((.97, .02), (.85, .013), (.14, .015)): m.box(0, 0, y - t, y + t, -t, t, g, 'fbtu', C_, **k)
    for i in range(14): e = (i + 1) / 15 - .5; m.box(-.006, .006, .14, .85, -.006, .006, g, 'fblr', (e, e), **k)
    m.lump(0, 0, -.020, .020, .985, .024, a=C_)
@model('rail', True)
def f(m):                                                                   # black vertical-bar railing, 2 m bay
    g = (.020, .021, .022); k = dict(rough=.45, spec=.06, tint=0); m.box(-.025, .025, -.1, 0, -.025, .025, g, 'fblrt', (-.5, -.5), (0, 1), **k)
    for e in (.13, -.12): m.box(0, 0, e - .012 if e > 0 else e - .012, e + .012, -.018, .018, g, 'fbtu', C_, (0, 0) if e > 0 else (1, 1), **k)
    for i in range(15): e = (i + .5) / 15 - .5 + .001; m.box(-.0075, .0075, .06, -.02, -.0075, .0075, g, 'fblr', (e, e), (0, 1), **k)
    m.lump(0, 0, -.013, .013, -.110, .020, a=C_, b=(1, 1))
@model('tim', True)
def f(m):                                                                   # close-boarded timber fence, 1.8 m bay; colour A is the stain
    k = dict(tint=1, rough=.85); r = random.Random(5); n = 14
    for i in range(n): e0, e1 = i / n - .5, (i + 1) / n - .5; v = r.uniform(.72, 1.12); z = .012 * (i % 2); m.box(.004, -.004, .04, r.uniform(-.015, .015), -.01 + z, .01 + z, (v, v * .98, v * .96), 'fbt', (e0, e1), (0, 1), **k)
    for y in (.3, -.28): m.box(0, 0, y - .04, y + .04, -.05, -.008, (.8, .8, .8), 'fbtu', C_, (0, 0) if y > 0 else (1, 1), **k)
    m.box(-.05, .05, -.1, .05, -.06, .04, (.75, .75, .75), 'fblrt', (-.5, -.5), (0, 1), **k); m.lump(0, 0, -.046, .030, -.002, .034, a=C_, b=(1, 1))
@model('pal', True)
def f(m):                                                                   # low picket / ranch fence
    k = dict(tint=1, rough=.8); m.box(-.04, .04, -.1, .04, -.045, .045, W1, 'fblrt', (-.5, -.5), (0, 1), **k)
    for y in (.25, .8): m.box(0, 0, -.045, .045, -.012, .012, W1, 'fbtu', C_, (y, y), **k)
    for i in range(13): e = (i + .5) / 13 - .5; m.box(-.035, .035, .06, .02, .012, .03, W1, 'fblrt', (e, e), (0, 1), **k)
    m.lump(0, 0, .010, .032, .02, .020, a=C_, b=(1, 1))
@model('gate', True)
def f(m):
    g = (.022, .023, .025); k = dict(rough=.45, spec=.06)
    for e in (-.5, .5): m.box(-.02, .02, .06, 0, -.02, .02, g, 'fblr', (e, e), (0, 1), **k)
    for y in (.10, .95): m.box(0, 0, -.015, .015, -.015, .015, g, 'fbtu', C_, (y, y), **k)
    for i in range(8): e = (i + 1) / 9 - .5; m.box(-.007, .007, .1, -.05, -.007, .007, g, 'fblr', (e, e), (0, 1), **k)
    m.lump(0, 0, -.013, .013, -.036, .020, a=C_, b=(1, 1))
@model('pole')
def f(m): m.cyl((0, -.1, 0), (0, 7.8, 0), .13, .10, (.105, .082, .062), 9, rough=.9); m.box(-.05, .05, 7.2, 7.5, .1, .2, (.2, .2, .2)); m.cyl((0, 7.55, 0), (0, 7.62, 0), .16, .16, (.25, .25, .25), 10, True)
@model('snowman')
def f(m):
    def ball(c, r, sq=.92, n=14):
        P, N, I = [], [], []
        for j in range(n // 2 + 1):
            for i in range(n + 1): a, b = i / n * 6.2832, j / (n // 2) * math.pi; d = np.array([math.sin(b) * math.cos(a), math.cos(b) * sq, math.sin(b) * math.sin(a)]); k = 1 + .025 * math.sin(a * 3 + b * 4 + r * 9); P.append(np.array(c) + d * r * k); N.append(nrm([d[0], d[1] / sq, d[2]]))
        for j in range(n // 2):
            for i in range(n): q = j * (n + 1) + i; I += [[q, q + 1, q + n + 2], [q, q + n + 2, q + n + 1]]
        m.add(P, N, [(p[0], p[1] + p[2]) for p in P], (.80, .82, .86), I, part=SNOW)
    ball((0, .34, 0), .42); ball((0, .88, .01), .30); ball((.01, 1.27, .02), .20); K = (.015, .015, .016)
    for x, y, z in ((-.07, 1.33, .195), (.085, 1.33, .19), (0, .98, .30), (.005, .86, .315), (0, .74, .30)): m.cyl((x, y, z - .02), (x, y, z + .02), .022, .016, K, 6, True)
    m.cyl((.01, 1.27, .20), (.025, 1.25, .40), .026, .004, (.55, .16, .015), 7, rough=.6); [m.cyl((s * .26, .95, .02), (s * .70, 1.16 + .06 * s, .10), .014, .007, (.06, .04, .025), 5) for s in (-1, 1)]; [m.cyl((s * .55, 1.09 + .045 * s, .075), (s * .66, 1.24, .02), .007, .004, (.06, .04, .025), 4) for s in (-1, 1)]
    for i in range(16): a, b = i / 16 * 6.2832, (i + 1) / 16 * 6.2832; p = lambda t, r, y: (math.cos(t) * r, y, .02 + math.sin(t) * r); m.quad([p(a, .205, 1.075), p(b, .205, 1.075), p(b, .185, 1.155), p(a, .185, 1.155)][::-1], W1, tint=1, rough=.9)
    m.quad([(.08, .74, .30), (.17, .76, .27), (.16, 1.10, .17), (.07, 1.10, .20)], W1, tint=1, rough=.9); m.cyl((.01, 1.42, .02), (.01, 1.44, .02), .25, .25, K, 14, True, rough=.8); m.cyl((.01, 1.44, .02), (.015, 1.66, .02), .155, .16, K, 14, True, rough=.8); m.lump(-.12, .14, -.10, .14, 1.66, .035)
@model('dryer')
def f(m): g = (.40, .41, .42); m.cyl((0, -.05, 0), (0, 2.2, 0), .03, .03, g, 7); m.cyl((-.35, 2.15, 0), (.35, 2.15, 0), .018, .018, g, 5)
@model('shed')
def f(m):
    k = dict(tint=1, rough=.85); w, d, h, t = 1.05, .8, 1.85, 2.25
    for i in range(12): y0, y1 = h * i / 12, h * (i + 1) / 12; [m.quad([p0, p1, p2, p3], (.95 - .1 * (i % 2),) * 3, **k) for p0, p1, p2, p3 in (((-w, y0, d + .01), (w, y0, d + .01), (w, y1, d - .005), (-w, y1, d - .005)), ((w, y0, d), (w, y0, -d), (w - .01, y1, -d), (w - .01, y1, d)), ((-w, y0, -d), (-w, y0, d), (-w + .01, y1, d), (-w + .01, y1, -d)), ((w, y0, -d), (-w, y0, -d), (-w, y1, -d), (w, y1, -d)))]
    for z in (d, -d): p = [(-w, h, z), (w, h, z), (0, t, z)]; m.add(p if z > 0 else p[::-1], (0, 0, np.sign(z)), None, (.9,) * 3, [[0, 1, 2]], **k)
    g = (.10, .10, .10)
    for s in (-1, 1): q = [(s * (w + .1), h - .05, d + .1), (s * (w + .1), h - .05, -d - .1), (0, t + .02, -d - .1), (0, t + .02, d + .1)]; m.quad(q if s > 0 else q[::-1], g, rough=.95); q = [(a, b + .07, c) for a, b, c in q]; m.quad(q if s > 0 else q[::-1], (.8, .82, .86), [(a, c) for a, b, c in (q if s > 0 else q[::-1])], part=SNOW)
    m.box(-.35, .35, .05, 1.7, d + .012, d + .04, (.8, .8, .8), 'flrt', **k); m.box(.2, .26, .85, .95, d + .04, d + .06, (.2, .2, .2)); m.quad([(-w * .92, 1.0, d + .02), (-.45, 1.0, d + .02), (-.45, 1.5, d + .02), (-w * .92, 1.5, d + .02)], (.05, .06, .07), rough=.1, spec=.05)
# ------------------------------------------------ added for Clydebank: taller lamps, bus stops, signals, barriers, street furniture
LAMPH.update(lamp10=(10., 1.5), lamp10d=(10., 1.6))
@model('lamp10')
def f(m): lamp(m, *LAMPH['lamp10'], .11, .055)
@model('lamp10d')
def f(m):
    h, arm = LAMPH['lamp10d']; lamp(m, h, arm, .13, .06); k = (.17, .175, .18); y = h + .16; w, l = .12, .52; m.cyl((0, h, 0), (0, y, -arm), .06, .028, STEEL, 6, rough=.45, spec=.3); m.box(-w, w, y - .05, y + .05, -arm - l, -arm + .05, k, 'fblrt'); m.quad([(w * .72, y - .055, -arm - .06), (-w * .72, y - .055, -arm - .06), (-w * .6, y - .055, -arm - l + .05), (w * .6, y - .055, -arm - l + .05)], (1, .80, .54), part=GLOW); m.lump(-w, w, -arm - l, -arm + .04, y + .05, .06)
@model('busflag')
def f(m):
    g = (.34, .345, .35); m.cyl((0, -.05, 0), (0, 2.75, 0), .038, .038, g, 8, rough=.45, spec=.2); m.box(.03, .50, 2.18, 2.72, -.018, .018, (.02, .20, .22), 'fblrtu', rough=.4)
    for z in (.0195, -.0195):
        q = [(.07, 2.50, z), (.46, 2.50, z), (.46, 2.68, z), (.07, 2.68, z)]; m.quad(q if z > 0 else q[::-1], (.66, .68, .66), rough=.4); q = [(.12, 2.54, z * 1.1), (.41, 2.54, z * 1.1), (.41, 2.64, z * 1.1), (.12, 2.64, z * 1.1)]; m.quad(q if z > 0 else q[::-1], (.02, .20, .22), rough=.4); q = [(.07, 2.24, z), (.34, 2.24, z), (.34, 2.30, z), (.07, 2.30, z)]; m.quad(q if z > 0 else q[::-1], (.62, .62, .58), rough=.4); q = [(.07, 2.36, z), (.42, 2.36, z), (.42, 2.42, z), (.07, 2.42, z)]; m.quad(q if z > 0 else q[::-1], (.62, .62, .58), rough=.4)
    m.box(-.17, .17, 1.15, 1.72, .035, .07, (.05, .055, .06), rough=.4); m.quad([(-.145, 1.18, .072), (.145, 1.18, .072), (.145, 1.69, .072), (-.145, 1.69, .072)], (.60, .61, .60), rough=.12, spec=.05); [m.box(-.12, .12, y, y + .012, .0725, .0735, (.12, .13, .15), 'f') for y in np.arange(1.24, 1.64, .045)]; m.lump(.03, .50, -.018, .018, 2.72, .03)
@model('busshel')
def f(m):                                                                   # a three-bay shelter, open to the front; the back stands at z = -.62
    g = (.055, .06, .065); k = dict(rough=.4, spec=.12); L, d = 1.95, .62
    for x in (-L, -L / 3, L / 3, L): m.box(x - .035, x + .035, 0, 2.28, -d - .03, -d + .04, g, 'fblr', **k)
    for x in (-L, L): m.box(x - .03, x + .03, 0, 2.28, .10, .16, g, 'fblr', **k); [m.box(x - .015, x + .015, y, y + .045, -d, .12, g, 'lrtu', **k) for y in (.28, 2.1)]
    [m.box(-L, L, y, y + .045, -d - .012, -d + .012, g, 'fbtu', **k) for y in (.28, 1.55, 2.1)]; P = [(-L - .12, 2.28), (L + .12, 2.28)]
    m.quad([(-L - .12, 2.26, .62), (L + .12, 2.26, .62), (L + .12, 2.42, -d - .1), (-L - .12, 2.42, -d - .1)], (.16, .17, .18), rough=.35); m.quad([(-L - .12, 2.24, -d - .1), (L + .12, 2.24, -d - .1), (L + .12, 2.18, .62), (-L - .12, 2.18, .62)], (.30, .31, .32)); m.box(-L - .12, L + .12, 2.14, 2.28, .60, .64, (.09, .10, .11), 'fblrtu', **k); m.box(-.9, .9, 2.20, 2.215, -.15, -.05, (1, .93, .80), 'u', part=GLOW)
    m.box(-L * .92, L * .30, .52, .57, -d + .06, -d + .34, (.25, .26, .27), rough=.4, spec=.2); [m.box(x - .02, x + .02, 0, .52, -d + .16, -d + .22, g, 'fblr', **k) for x in (-L * .8, -.25)]; m.box(L * .38, L * .95, .55, 2.0, -d + .012, -d + .05, (.05, .055, .06), **k); m.quad([(L * .41, .62, -d + .053), (L * .92, .62, -d + .053), (L * .92, 1.93, -d + .053), (L * .41, 1.93, -d + .053)], (.42, .46, .50), part=GLOW, rough=.1)
    for z, y in ((0, 0),): m.add([(-L - .10, 2.30, .58), (L + .10, 2.30, .58), (L + .10, 2.50, -d - .06), (-L - .10, 2.50, -d - .06)], (0, 1, 0), [(-2, 0), (2, 0), (2, 1.2), (-2, 1.2)], (.80, .82, .86), [[0, 1, 2], [0, 2, 3]], part=SNOW)
@model('signal')
def f(m):                                                                   # traffic lights; the lamps themselves are lit by the game
    g = (.33, .335, .34); b = (.018, .019, .02); m.cyl((0, -.05, 0), (0, 3.05, 0), .055, .055, g, 9, rough=.5, spec=.12); m.box(-.14, .14, 2.28, 3.16, .05, .24, b, rough=.5); m.box(-.24, .24, 2.18, 3.26, .035, .05, b, rough=.6); [m.box(-.235, .235, y, y + .03, .050, .052, (.6, .6, .58), 'f') for y in (2.19, 3.22)]
    for y in (2.45, 2.72, 2.99): m.cyl((0, y, .22), (0, y, .245), .10, .10, (.03, .03, .03), 12, True); m.cyl((0, y + .035, .24), (0, y + .045, .38), .118, .10, b, 10)
    m.box(-.075, .075, .95, 1.22, .05, .12, (.55, .42, .03), rough=.5); m.box(-.04, .04, 1.13, 1.19, .12, .123, (.7, .7, .7), 'f'); m.lump(-.14, .14, .05, .24, 3.16, .06)
@model('beacon')
def f(m):
    for i in range(7): m.cyl((0, i * .32 - .02, 0), (0, i * .32 + .32, 0), .05, .05, (.62, .62, .60) if i % 2 else (.02, .02, .02), 10, rough=.5)
    P, N, I = [], [], []; n = 10
    for j in range(6):
        for i in range(n + 1): a, q = i / n * 6.2832, j / 5 * math.pi; d = (math.sin(q) * math.cos(a), math.cos(q), math.sin(q) * math.sin(a)); P.append((d[0] * .15, 2.36 + d[1] * .15, d[2] * .15)); N.append(d)
    for j in range(5):
        for i in range(n): q = j * (n + 1) + i; I += [[q, q + 1, q + n + 2], [q, q + n + 2, q + n + 1]]
    m.add(P, N, None, (1, .50, .08), I, part=GLOW)
@model('armco', True)
def f(m):                                                                   # steel crash barrier, 3.2 m bay
    g = (.36, .365, .37); k = dict(rough=.45, spec=.2); m.box(-.05, .05, -.1, .62, -.10, -.02, (.3, .305, .31), 'fblrt', (0, 0), **k)
    for (y0, z0), (y1, z1) in zip([(.42, .0), (.47, .045), (.53, .045), (.565, .005), (.60, .045), (.66, .045), (.71, .0)], [(.47, .045), (.53, .045), (.565, .005), (.60, .045), (.66, .045), (.71, .0)]): m.add([(0, y0, z0), (0, y0, z0), (0, y1, z1), (0, y1, z1)], nrm((0, z0 - z1, y1 - y0)), None, g, [[0, 1, 2], [0, 2, 3]], [(-.5, 0), (.5, 0), (.5, 0), (-.5, 0)], **k); m.add([(0, y0, z0 - .006), (0, y1, z1 - .006), (0, y1, z1 - .006), (0, y0, z0 - .006)], nrm((0, z1 - z0, y0 - y1)), None, g, [[0, 1, 2], [0, 2, 3]], [(-.5, 0), (-.5, 0), (.5, 0), (.5, 0)], **k)
    m.lump(0, 0, -.004, .046, .70, .026, a=C_)
@model('palis', True)
def f(m):                                                                   # steel palisade round schools and yards, 2.75 m bay; colour A is the paint
    k = dict(tint=1, rough=.5, spec=.08); m.box(-.05, .05, -.1, -.12, -.09, -.02, W1, 'fblrt', (-.5, -.5), (0, 1), **k)
    for y in (.28, -.38): m.box(0, 0, y - .025, y + .025, -.02, .005, W1, 'fbtu', C_, (0, 0) if y > 0 else (1, 1), **k)
    for i in range(15): e = (i + .5) / 15 - .5; m.add([(-.034, .05, .02), (.034, .05, .02), (.034, -.09, .02), (0, .0, .02), (-.034, -.09, .02)], (0, 0, 1), None, W1, [[0, 1, 2], [0, 2, 3], [0, 3, 4]], [(e, 0), (e, 0), (e, 1), (e, 1), (e, 1)], **k); m.add([(-.034, .05, .014), (-.034, -.09, .014), (0, .0, .014), (.034, -.09, .014), (.034, .05, .014)], (0, 0, -1), None, W1, [[0, 1, 2], [0, 2, 3], [0, 3, 4]], [(e, 0), (e, 1), (e, 1), (e, 1), (e, 0)], **k)
@model('postbox')
def f(m): c = (.42, .012, .015); m.cyl((0, -.02, 0), (0, .20, 0), .245, .245, (.02, .02, .02), 18, rough=.4); m.cyl((0, .20, 0), (0, 1.38, 0), .225, .225, c, 18, rough=.28, spec=.06); m.cyl((0, 1.38, 0), (0, 1.44, 0), .265, .265, c, 18, rough=.28, spec=.06); m.cyl((0, 1.44, 0), (0, 1.56, 0), .265, .10, c, 18, True, rough=.28, spec=.06); m.box(-.11, .11, 1.20, 1.225, .20, .232, (.01, .01, .01), 'f'); m.box(-.075, .075, .92, 1.10, .20, .229, (.60, .60, .56), 'f'); m.box(-.13, .13, .38, 1.16, .19, .2265, c, 'flrt', rough=.28); m.lump(-.17, .17, -.17, .17, 1.54, .07)
@model('bench')
def f(m):
    w = (.17, .095, .05); g = (.03, .031, .033)
    for x in (-.72, .72): m.box(x - .03, x + .03, 0, .43, -.22, .22, g, 'fblr'); m.box(x - .03, x + .03, .40, .86, -.27, -.22, g, 'fblrt')
    for z in (-.18, -.05, .08, .2): m.box(-.9, .9, .43, .47, z - .05, z + .05, w, rough=.8)
    for y in (.56, .70, .83): m.box(-.9, .9, y - .045, y + .045, -.22, -.18, w, rough=.8)
    m.lump(-.9, .9, -.2, .24, .47, .07); m.lump(-.9, .9, -.23, -.17, .875, .04)
@model('litter')
def f(m): g = (.03, .034, .036); m.cyl((0, 0, 0), (0, .98, 0), .24, .26, g, 14, rough=.5); m.cyl((0, .98, 0), (0, 1.12, 0), .28, .12, g, 14, True, rough=.5); m.box(-.15, .15, .74, .90, .22, .264, (.01, .01, .01), 'f'); m.box(-.24, .24, .60, .63, .20, .262, (.5, .42, .06), 'f'); m.lump(-.16, .16, -.16, .16, 1.10, .07)
@model('goal')
def f(m): g = (.62, .62, .60); [m.cyl((x, -.05, 0), (x, 2.44, 0), .05, .05, g, 8, rough=.4) for x in (-3.0, 3.0)]; m.cyl((-3.05, 2.42, 0), (3.05, 2.42, 0), .05, .05, g, 8, rough=.4); m.lump(-3.0, 3.0, -.04, .04, 2.46, .04)
@model('swing')
def f(m):
    c = (.30, .04, .04); g = (.25, .255, .26)
    for x in (-1.6, 1.6): [m.cyl((x, 0, z), (x, 2.2, 0), .04, .04, c, 7, rough=.4) for z in (-.8, .8)]
    m.cyl((-1.7, 2.2, 0), (1.7, 2.2, 0), .045, .045, c, 7, rough=.4)
    for x in (-.8, .8): [m.cyl((x + e, .52, 0), (x + e, 2.2, 0), .008, .008, g, 4) for e in (-.2, .2)]; m.box(x - .22, x + .22, .48, .52, -.09, .09, (.02, .02, .02)); m.lump(x - .22, x + .22, -.09, .09, .52, .05)
    m.lump(-1.7, 1.7, -.035, .035, 2.235, .04)
@model('slide')
def f(m):
    y = (.55, .38, .03); b = (.03, .10, .30); g = (.28, .285, .29)
    for x in (-.45, .45): [m.cyl((x, 0, z), (x, 2.5, z), .045, .045, b, 7, rough=.4) for z in (-1.4, -.5)]
    m.box(-.5, .5, 1.28, 1.36, -1.45, -.45, (.2, .2, .2)); m.quad([(-.24, .30, 1.9), (.24, .30, 1.9), (.24, 1.36, -.45), (-.24, 1.36, -.45)], (.45, .455, .46), rough=.25, spec=.3); [m.quad([(x, .30, 1.9), (x, .48, 1.9), (x, 1.56, -.45), (x, 1.36, -.45)][::k], y, rough=.35) for x in (-.25, .25) for k in (1, -1)]; m.cyl((-.2, 0, 1.85), (-.2, .3, 1.85), .025, .025, g, 6); m.cyl((.2, 0, 1.85), (.2, .3, 1.85), .025, .025, g, 6); [m.cyl((-.4, h, -1.45 - (1.3 - h) * .3), (.4, h, -1.45 - (1.3 - h) * .3), .02, .02, g, 5) for h in (.3, .6, .9, 1.2)]
    q = [(-.62, 2.42, -1.6), (-.62, 2.42, -.3), (0, 2.85, -.3), (0, 2.85, -1.6)]; m.quad(q, (.35, .04, .04)); m.quad(q[::-1], (.25, .03, .03)); q = [(.62, 2.42, -.3), (.62, 2.42, -1.6), (0, 2.85, -1.6), (0, 2.85, -.3)]; m.quad(q, (.35, .04, .04)); m.quad(q[::-1], (.25, .03, .03)); q = [(a, h + .05, c) for a, h, c in [(-.62, 2.42, -1.6), (-.62, 2.42, -.3), (0, 2.85, -.3), (0, 2.85, -1.6)]]; m.quad(q, (.8, .82, .86), [(a, c) for a, h, c in q], part=SNOW); q = [(a, h + .05, c) for a, h, c in [(.62, 2.42, -.3), (.62, 2.42, -1.6), (0, 2.85, -1.6), (0, 2.85, -.3)]]; m.quad(q, (.8, .82, .86), [(a, c) for a, h, c in q], part=SNOW)
# ------------------------------------------------ cars
def car(name, ns, nr_, lod=False):
    c, b, r, half, low = CS.curves(name); L, W = c['L'], c['W']; m = M('car_' + name + ('_l' if lod else '')); us, ut, uf, ur = (UV[name + q] for q in ('_s', '_t', '_f', '_r'))
    X = np.unique(np.concatenate([np.linspace(0, L, ns), [.03, .08, L - .03, L - .10]] + ([[a + d for a in c['ax'] for d in np.linspace(-c['r'] - .06, c['r'] + .06, 9)]] if not lod else []) + [[q[0] for q in c['roof']]])); X = X[np.concatenate([[True], np.diff(X) > .012])]
    def ring(x):
        w, y0, yb, yr = half(x), low(x), float(b(x)), float(r(x)); g = max(0, yr - yb); rel = min(1, g / .4); q = [(y0, w * .985), (y0 + (yb - y0) * .30, w * 1.0), (y0 + (yb - y0) * .62, w * 1.0), (yb - .06, w * .985), (yb + .01, w * (.955 - .02 * (1 - rel)))]
        if g > .02: t = .175 * rel; q += [(yb + g * .55, w * (.95 - t * .55)), (yr - .07 * rel - .01, w * (.945 - t)), (yr - .018, w * (.86 - t)), (yr, w * .45), (yr + .004, 0)]
        else: q += [(yb + .012, w * .90), (yb + .02, w * .82), (yb + .026, w * .70), (yb + .036, w * .38), (yb + .04, 0)]
        return q
    A = np.array([[(x - L / 2, y, z) for y, z in ring(x)] for x in X]); n, k = A.shape[:2]; full = np.concatenate([A, (A * [1, 1, -1])[:, ::-1][:, 1:]], 1); K = full.shape[1]      # x forward, z right
    P = full.reshape(-1, 3); I = []
    for i in range(n - 1):
        for j in range(K - 1): a = i * K + j; I += [[a, a + K, a + K + 1], [a, a + K + 1, a + 1]]
    I = np.array(I); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); 
    if (fn[:, 1] * (P[I[:, 0], 1] > 1.2)).sum() < 0: I = I[:, ::-1]; fn = -fn
    N = np.zeros_like(P); [np.add.at(N, I[:, q], fn) for q in range(3)]; N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; k0 = dict(part=SKIN, tint=1, rough=.28, spec=.05)
    V = lambda u, a, b_: (u[0] + (u[2] - u[0]) * np.clip(a, .004, .996), u[1] + (u[3] - u[1]) * np.clip(b_, .004, .996)); side = np.abs(fn[:, 2]) / (np.linalg.norm(fn, axis=1) + 1e-9); fx = fn[:, 0] / (np.linalg.norm(fn, axis=1) + 1e-9); fy = fn[:, 1] / (np.linalg.norm(fn, axis=1) + 1e-9); cx = P[I].mean(1)
    front = (fx > .60) & (cx[:, 0] > L / 2 - .5); rear = (fx < -.60) & (cx[:, 0] < -L / 2 + .6); sd = ~front & ~rear & (side > .52); tp = ~front & ~rear & ~sd
    for sel, u, fu in ((sd, us, lambda p: ((p[:, 0] + L / 2) / L, p[:, 1] / CS.YT)), (tp, ut, lambda p: ((p[:, 0] + L / 2) / L, .5 - p[:, 2] / W)), (front, uf, lambda p: (.5 + p[:, 2] / W * -1, p[:, 1] / CS.YT)), (rear, ur, lambda p: (.5 + p[:, 2] / W, p[:, 1] / CS.YT))):
        t = I[sel]; 
        if not len(t): continue
        q, inv = np.unique(t, return_inverse=True); p = P[q]; a, b_ = fu(p); T = np.stack(V(u, a, b_), 1); m.add(p, N[q], T, W1, inv.reshape(-1, 3), **k0)
    for s in (0, -1):                                                       # the ends
        q = full[s]; c0 = q.mean(0); u, sg = (ur, 1) if s == 0 else (uf, -1); p = np.vstack([q, c0]); T = np.stack(V(u, .5 + sg * p[:, 2] / W, p[:, 1] / CS.YT), 1); t = [[i, (i + 1) % K, K] for i in range(K)]; f = np.cross(p[t[2][1]] - p[t[2][0]], p[t[2][2]] - p[t[2][0]]); t = t if f[0] * (-1 if s == 0 else 1) > 0 else [x[::-1] for x in t]; m.add(p, (-1 if s == 0 else 1, .0, 0), T, W1, t, **k0)
    m.quad([(-L / 2 + .2, .24, W / 2 - .15), (-L / 2 + .2, .24, -W / 2 + .15), (L / 2 - .25, .24, -W / 2 + .15), (L / 2 - .25, .24, W / 2 - .15)], (.012, .012, .012))
    for s_ in (-1, 1): zz = s_ * (W / 2 - .27); q = [(-L / 2 + .12, .22, zz), (L / 2 - .16, .22, zz), (L / 2 - .16, .80, zz), (-L / 2 + .12, .80, zz)]; m.quad(q if s_ > 0 else q[::-1], (.014, .014, .015), rough=1., spec=0)
    for a_ in c['ax']:                                                      # wheel wells closed over the tyre
        for sg_ in (-1, 1): x_ = a_ + sg_ * (c['r'] + .05); xx = x_ - L / 2; zw = half(x_) * .93; yl = low(x_) + .02; q = [(xx, yl, zw), (xx, yl, -zw), (xx, .60, -zw), (xx, .60, zw)]; m.quad(q if sg_ < 0 else q[::-1], (.012, .012, .013), rough=1., spec=0)
    for a in c['ax']:
        for s in (-1, 1):
            z = s * (W / 2 - .035); w = UV['wheel2' if name == 'van' else 'wheel']; R = c['r']; sg = 8 if lod else 18; o = np.array([a - L / 2, R - .01, z]); Ri = R if lod else R * .935; ring_ = [o + [math.cos(t) * Ri, math.sin(t) * Ri, 0] for t in np.arange(sg) / sg * 6.2832]; T = [((w[0] + w[2]) / 2 + math.cos(t) * .49 * Ri / R * (w[2] - w[0]), (w[1] + w[3]) / 2 + math.sin(t) * .49 * Ri / R * (w[3] - w[1])) for t in np.arange(sg) / sg * 6.2832]; t = [[0, i, i + 1] for i in range(1, sg - 1)]; m.add(ring_, (0, 0, s), T, W1, t if s > 0 else [x[::-1] for x in t], part=TEX, rough=.45, spec=.10)
            if not lod: m.cyl(o - [0, 0, s * .20], o - [0, 0, s * .028], R, R, (.026, .026, .028), 20, rough=.9); m.cyl(o - [0, 0, s * .028], o, R, Ri, (.030, .030, .032), 20, rough=.8)
    if not lod:
        for s in (-1, 1):
            p = c['pil'][2] + .30; x = p - L / 2; y = float(b(p)) + .06; z = s * W / 2 * .95; m.box(x - .02, x + .03, y + .0, y + .03, min(z - s * .03, z + s * .07), max(z - s * .03, z + s * .07), (.03, .03, .032))
            z0, z1 = z + s * .055, z + s * .205; A8 = [(x - .035, y - .01, z0), (x + .055, y + .005, z0), (x + .050, y + .085, z0), (x - .035, y + .10, z0), (x - .035, y + .01, z1), (x + .025, y + .02, z1), (x + .020, y + .075, z1), (x - .035, y + .085, z1)]
            for f_ in ((1, 5, 6, 2), (3, 2, 6, 7), (0, 4, 5, 1), (4, 7, 6, 5), (0, 1, 2, 3)): pp = [A8[i] for i in f_]; nn_ = np.cross(np.subtract(pp[1], pp[0]), np.subtract(pp[2], pp[0])); cc = np.mean(pp, 0) - np.mean(A8, 0); m.quad(pp if nn_ @ cc > 0 else pp[::-1], W1, tint=1, rough=.3)
            m.lump(x - .035, x + .05, min(z0, z1), max(z0, z1), y + .085, .05)
            m.quad([(x - .037, y + .0, z0), (x - .037, y + .012, z1), (x - .037, y + .082, z1), (x - .037, y + .095, z0)][::(1 if s > 0 else -1)], (.05, .06, .075), rough=.05, spec=.06)
    # what fell on it: a soft blanket over roof, bonnet and glass
    B = full[:, 4:K - 4].copy(); nB = N.reshape(n, K, 3)[:, 4:K - 4]; kk = B.shape[1]; hf = kk // 2; ed = np.minimum(np.arange(kk), np.arange(kk)[::-1])
    gg = np.array([max(0., float(r(x)) - float(b(x))) for x in X]); rel = np.clip(gg / .40, 0, 1); rel = (rel * rel * (3 - 2 * rel))[:, None]; fa = np.array([-.25, .30, .75, 1, 1, 1])[np.minimum(ed, 5)][None]; fb = np.array([-.4, -.4, -.35, .72, 1, 1])[np.minimum(ed, 5)][None]; f_ = fa * (1 - rel) + fb * rel
    xf = np.linspace(0, L, 90); yc = np.array([float(r(x)) for x in xf]); ny = 1 / np.sqrt(1 + np.gradient(yc, xf) ** 2); ny = np.convolve(np.pad(ny, 2, 'edge'), [.1, .24, .32, .24, .1], 'valid'); ny = np.interp(X, xf, ny); gx_ = np.clip((ny - .56) / .22, 0, 1); gx_ = gx_ * gx_ * (3 - 2 * gx_); xe = np.minimum(X - X[0], X[-1] - X); en = np.clip((xe - .10) / .22, 0, 1) ** .6
    th = .115 * np.where(f_ > 0, f_ * (gx_ * en)[:, None] - .10 * (1 - (gx_ * en)[:, None]), f_); th *= 1 + .16 * np.sin(X * 3.1 + 1)[:, None] * np.cos(B[..., 2] * 2.6) + .07 * np.sin(X * 11.)[:, None] * np.sin(B[..., 2] * 9.); Q = B + np.array([0, 1, 0]) * th[..., None]; Q = Q + nB * (np.maximum(th, 0) * .16 + np.minimum(th, 0) * .5)[..., None]; q = Q.reshape(-1, 3); t = []
    for i in range(n - 1):
        for j in range(kk - 1):
            a = i * kk + j
            if max(th[i, j], th[i + 1, j], th[i, j + 1], th[i + 1, j + 1]) < .004: continue
            t += [[a, a + kk, a + kk + 1], [a, a + kk + 1, a + 1]]
    t = np.array(t); f = np.cross(q[t[:, 1]] - q[t[:, 0]], q[t[:, 2]] - q[t[:, 0]]); fl = f[:, 1] < 0; t = np.where(fl[:, None], t[:, ::-1], t); f = np.where(fl[:, None], -f, f); nn = np.zeros_like(q); [np.add.at(nn, t[:, z], f) for z in range(3)]; nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9; m.add(q, nn, q[:, [0, 2]], (.80, .82, .86), t, part=SNOW)
    KIT[m.name] = m; m.lod = None; m.size = (L, W)
for q in CS.CARS: car(q, 34, 0); car(q, 11, 0, True)
def occluder(name):
    """few triangles that stand in for a model when light is worked out"""
    m = KIT[name]
    if name.startswith('car_') and not name.endswith('_l'): m = KIT[name + '_l']
    P, N, T, C, Q, L, I = m.arr(); part = np.round(Q[:, 2] * 16); ok = part[I[:, 0]] != SNOW; I = I[ok]; return P[I], L[I], np.clip(C[I[:, 0], :3], .02, .8)
def write(path):
    """header, then vertices: half-float free, 28 bytes each"""
    import json, gzip; buf = bytearray(); H = {}
    for n, m in KIT.items():
        P, N, T, C, Q, L, I = m.arr(); k = len(P); v = np.zeros(k, dtype=[('p', '<f4', 3), ('n', 'i1', 4), ('t', '<u2', 2), ('c', 'u1', 4), ('q', 'u1', 4), ('l', '<f4', 2)]); v['p'] = P * S; v['n'][:, :3] = np.round(N * 127); part = np.round(Q[:, 2] * 16).astype(int); tt = T.copy(); sn = part == SNOW; tt[sn] = np.clip(tt[sn] / 16 + .5, 0, 1); v['t'] = np.round(np.clip(tt, 0, 1) * 65535); v['c'] = np.round(np.sqrt(np.clip(C, 0, 1)) * 255); v['c'][:, 3] = np.round(C[:, 3] * 255); v['q'] = np.round(np.clip(Q, 0, 1) * 255); v['q'][:, 2] = part; v['l'] = L
        while len(buf) % 4: buf.append(0)
        a = len(buf); buf += v.tobytes(); b = len(buf); buf += I.astype('<u2').tobytes(); H[n] = [a, k, b, int(I.size), int(m.st)]
    h = json.dumps(dict(m=H, uv={k: [round(float(q), 6) for q in v] for k, v in UV.items()}), separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); z = gzip.compress(np.uint32([len(h)]).tobytes() + h + bytes(buf), 9); open(path, 'wb').write(z); return len(z)
if __name__ == '__main__':
    print('KB', write(OUT + 'kit.bin') // 1024, {n: len(m.arr()[6]) for n, m in KIT.items()})
