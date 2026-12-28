"""Bigger fittings: kitchens, pianos, televisions, pubs, churches."""
from parts import *
def drawers(m, x0, x1, y0, y1, z, hw=None, kind='shaker', n=1, r=None):
    """a run of cupboard fronts"""
    w = (x1 - x0) / n
    for i in range(n):
        a, b = x0 + i * w + .004, x0 + (i + 1) * w - .004
        if kind == 'shaker': s = .055; m.box(a, a + s, y0, y1, z, z + .020, .002, 'flrt', grain='y'); m.box(b - s, b, y0, y1, z, z + .020, .002, 'flrt', grain='y'); m.box(a + s, b - s, y0, y0 + s, z, z + .020, .002, 'ftu'); m.box(a + s, b - s, y1 - s, y1, z, z + .020, .002, 'ftu'); m.box(a + s, b - s, y0 + s, y1 - s, z, z + .010, 0, 'f', grain='y')
        else: m.box(a, b, y0, y1, z, z + .020, .002, 'flrtu', grain='y')
        if hw: k = r.m(hw); x = (b - .035 if i % 2 == 0 else a + .035) if y1 - y0 > .3 else (a + b) / 2; k.ball((x, (y1 - .10) if y1 - y0 > .3 else (y0 + y1) / 2, z + .038), .014, 10)
def units(r, side, u, w, col=(.42, .50, .44), top='oak', sink=None, hob=None, hw='brass', tiles=None, kind='shaker', mat='eggshell', oven=False, h=.88, dep=.60, cols=None):
    n = max(1, round(w / .6))
    with on(r, side):
        with r.at(u, 0, 0):
            m = r.m(mat, col); m.box(-w / 2, w / 2, .10, h - .035, .01, dep - .02, .002, 'flr', grain='y'); r.m('gloss', (.04, .04, .04)).box(-w / 2 + .02, w / 2 - .02, 0, .10, .01, dep - .07, 0, 'f'); drawers(m, -w / 2, w / 2, h - .20, h - .04, dep - .02, hw, kind, n, r); drawers(m, -w / 2, w / 2, .11, h - .21, dep - .02, hw, kind, n, r); t = r.m(top)
            if sink is None: t.box(-w / 2 - .01, w / 2 + .01, h - .035, h, 0, dep + .02, .004)
            else:
                s0, s1 = sink - .36, sink + .36; t.box(-w / 2 - .01, s0, h - .035, h, 0, dep + .02, .004); t.box(s1, w / 2 + .01, h - .035, h, 0, dep + .02, .004); t.box(s0, s1, h - .035, h, 0, .10, .002, 'ftb'); c = r.m('china', (.80, .79, .75)); [c.box(a, b, h - .24, h - .008, e, f, .010) for a, b, e, f in ((s0, s0 + .035, .10, dep + .035), (s1 - .035, s1, .10, dep + .035), (s0, s1, .10, .135), (s0, s1, dep, dep + .035))]; c.box(s0 + .03, s1 - .03, h - .24, h - .21, .13, dep, 0, 't'); k = r.m('silver'); k.tube([(sink, h, .05), (sink, h + .24, .05)] + [(sink, h + .24 + .075 * math.sin(a), .125 - .075 * math.cos(a)) for a in np.linspace(.3, math.pi, 8)] + [(sink, h + .19, .20)], .011, 9); [k.lathe([(.016, 0), (.016, .03), (.004, .034), (.004, .06)], 9, (sink + s * .10, h, .05)) or k.tube([(sink + s * .10 - .03, h + .06, .05), (sink + s * .10 + .03, h + .06, .05)], .006, 6) for s in (-1, 1)]
            if hob is not None: r.m('blackmarble').box(hob - .29, hob + .29, h, h + .006, .06, dep - .05, .002); [r.m('iron').tube([(hob + dx + math.cos(a) * q, h + .007, dep / 2 + dz + math.sin(a) * q) for a in np.linspace(0, 6.283, 21)], .002, 4, cap=False) for dx, dz, q in ((-.14, -.12, .08), (.14, -.12, .10), (-.14, .13, .10), (.14, .13, .08))]
            if oven: a = oven; r.m('blackmarble').box(a - .28, a + .28, .14, .72, dep - .01, dep + .012, .004, 'flrt'); r.m('silver').tube([(a - .23, .66, dep + .045), (a + .23, .66, dep + .045)], .009, 8)
            if tiles: r.face(tiles, [(-w / 2, h, .008), (w / 2, h, .008), (w / 2, h + .52, .008), (-w / 2, h + .52, .008)], dens=.9)
            r.solid(-w / 2, w / 2, 0, dep, 1.0)
def wallcab(r, side, u, w, y=1.45, h=.70, col=(.42, .50, .44), mat='eggshell', open_=False, hw='brass', kind='shaker'):
    with on(r, side):
        with r.at(u, y, 0):
            m = r.m(mat, col)
            if not open_: m.box(-w / 2, w / 2, 0, h, .003, .30, .003, 'flrtu', grain='y'); drawers(m, -w / 2, w / 2, .005, h - .005, .30, hw, kind, max(1, round(w / .5)), r)
def shelf(r, side, u, y, w, dep=.20, mat='oak', br='iron'):
    with on(r, side):
        with r.at(u, y, 0): r.m(mat).box(-w / 2, w / 2, 0, .030, .003, dep, .005); [r.m(br).tube([(s * (w / 2 - .12), 0, dep - .03), (s * (w / 2 - .12), -.02, .02), (s * (w / 2 - .12), -.15, .006)], .006, 6) for s in (-1, 1)]
def mug(r, x, y, z, col=(.8, .79, .75), a=0): r.m('china', col).lathe([(.036, 0), (.040, .004), (.041, .092), (.037, .092), (.036, .01), (0, .008)], 16, (x, y, z)); c, s = math.cos(a), math.sin(a); r.m('china', col).tube([(x + c * (.040 + .026 * math.sin(t)), y + .046 + .030 * math.cos(t), z + s * (.040 + .026 * math.sin(t))) for t in np.linspace(.1, 3.04, 8)], .0055, 6, cap=False)
def jar(r, x, y, z, k=0, h=.15): r.m('china', [(.80, .78, .72), (.35, .42, .45), (.55, .20, .12), (.62, .50, .28)][k % 4]).lathe([(.045, 0), (.052, .01), (.052, h * .8), (.040, h * .9), (.040, h * .95), (0, h * .95)], 16, (x, y, z)); r.m('oak').lathe([(.041, h * .93), (.043, h), (.012, h * 1.03), (.012, h * 1.10), (0, h * 1.12)], 14, (x, y, z))
def bottle(r, x, y, z, k=0, h=.30, up=True):
    C = [(.035, .075, .02), (.18, .045, .008), (.62, .52, .36), (.08, .10, .10), (.30, .14, .03), (.02, .05, .025), (.45, .30, .08)]; g = r.m('bottle', C[k % 7]); s = h / .30; P = [(.034, 0), (.037, .004), (.037, .17), (.030, .20), (.013, .235), (.013, .285), (.0145, .288), (.0145, .30), (0, .30)]; g.lathe([(a * s ** .5, b * s) for a, b in P], 12, (x, y, z)); r.m('img:labels').lathe([(.0378 * s ** .5, .05 * s), (.0378 * s ** .5, .145 * s)], 12, (x, y, z), a0=-1.3, a1=1.3); u = r.m('img:labels').U; n = len(u[-1]) // 2; k2 = (k * 7) % 16; u[-1] = np.stack([np.tile(np.linspace(k2 % 8 / 8 + .004, (k2 % 8 + 1) / 8 - .004, n), 2), np.repeat([k2 // 8 / 2 + .01, (k2 // 8 + 1) / 2 - .01], n)], 1)
def tv(r, side, u, y, w=1.25, img='tv', stand=None):
    h = w * .575
    with on(r, side):
        with r.at(u, y, 0):
            r.m('plastic', (.012, .012, .013)).box(-w / 2, w / 2, 0, h, .04, .075, .006); e = .012; r.m('glow:' + img, (1, 1, 1)).poly([(-w / 2 + e, e, .0758), (w / 2 - e, e, .0758), (w / 2 - e, h - e, .0758), (-w / 2 + e, h - e, .0758)], [(0, 0), (1, 0), (1, 1), (0, 1)]); r.light('l', 0, h / 2, .16, (.42, .60, 1), 7, size=(w * .8, h * .8), dir=(0, 0, 1))
def piano(r, side, u, col='mahog', stool=True):
    with on(r, side):
        with r.at(u, 0, 0):
            m = r.m(col); w = .74; m.box(-w, w, .10, 1.24, .02, .34, .004, 'flr', grain='y'); m.box(-w - .02, w + .02, 1.24, 1.275, .0, .37, .008); [m.box(s * w, s * (w - .04), .0, .64, .34, .62, .006, 'flrtu', grain='y') for s in (-1, 1)]; [m.box(s * w, s * (w - .055), .64, .76, .30, .66, .010) for s in (-1, 1)]; m.box(-w + .04, w - .04, .60, .655, .30, .64, .006); m.box(-w + .055, w - .055, .72, .94, .32, .345, .004, 'ft'); m.sweep([(0, 0), (.02, .01), (.03, .04)], [(-w + .1, .97, .34), (w - .1, .97, .34)]) if 0 else None; m.box(-w + .08, w - .08, .98, 1.19, .335, .352, .006); m.box(-w + .02, w - .02, .16, .56, .335, .350, .008); k0, k1 = -w + .06, w - .06; n = 52; kw = (k1 - k0) / n; W_, B_ = r.m('china', (.80, .78, .70)), r.m('gloss', (.010, .010, .011)); [W_.box(k0 + i * kw + .0007, k0 + (i + 1) * kw - .0007, .655, .678, .455, .610, .0015, 'ftlr') for i in range(n)]; [B_.box(k0 + i * kw - .006, k0 + i * kw + .006, .678, .690, .455, .552, .002, 'ftlr') for i in range(1, n) if (i + 5) % 7 not in (2, 6)]; B_.box(k0 - .01, k1 + .01, .678, .73, .43, .456, .002, 'ft'); r.m('gloss', (.80, .78, .70)).box(-.21, .21, .985, 1.235, .375, .378, 0, 'fb') if 0 else None
            with r.at(0, .955, .385): pg = r.m('img:music'); pg.poly([(-.22, 0, 0), (0, 0, .012), (0, .29, -.03), (-.22, .29, -.045)], [(0, 0), (.5, 0), (.5, 1), (0, 1)]); pg.poly([(0, 0, .012), (.22, 0, 0), (.22, .29, -.045), (0, .29, -.03)], [(.5, 0), (1, 0), (1, 1), (.5, 1)])
            [r.m('brass').box(x - .02, x + .02, .06, .075, .33, .46, .004) for x in (-.06, .06)]; r.solid(-w, w, 0, .66, 1.28)
            for s in (-1, 1): candle(r, s * .60, 1.275, .16, .16, True)
            if stool:
                with r.at(0, 0, .98): r.m('velvet', (.30, .03, .04)).box(-.26, .26, .46, .53, -.17, .17, .025); r.m(col).box(-.27, .27, .40, .465, -.18, .18, .006); [r.m(col).box(sx * .21, sx * .25, 0, .41, sz * .12, sz * .16, .006, grain='y') for sx in (-1, 1) for sz in (-1, 1)]; r.solid(-.27, .27, -.18, .18, .5)
def train(r, x, z, R=.95):
    """a track round the tree and three wee engines that the game drives"""
    n = 72; t = [i / n * 6.283 for i in range(n + 1)]; s = r.m('steel')
    for q in (R - .045, R + .045): s.tube([(x + math.cos(a) * q, .026, z + math.sin(a) * q) for a in t], .0045, 5, cap=False)
    for i in range(48):
        a = i / 48 * 6.283
        with r.at(x + math.cos(a) * R, 0, z + math.sin(a) * R, -a): r.m('oak').box(-.085, .085, 0, .020, -.016, .016, .002, 'fblrt')
    for i, (c, e) in enumerate((((.42, .02, .03), 1), ((.04, .20, .10), 0), ((.62, .36, .04), 0))):
        r.tag = f'car{i}'; m = r.m('gloss', c); k = r.m('gloss', (.02, .02, .022)); g = r.m('brass')
        if e: k.tube([(0, .105, -.03), (0, .105, .13)], .042, 14); g.tube([(0, .105, .128), (0, .105, .134)], .044, 14); m.box(-.05, .05, .045, .19, -.13, -.03, .004); k.box(-.056, .056, .19, .198, -.138, -.022, .003); k.lathe([(.012, .14), (.012, .17), (.022, .19), (.022, .197), (0, .195)], 12, (0, 0, .09)); g.lathe([(.014, .14), (.014, .155), (0, .165)], 10, (0, 0, .03)); m.box(-.048, .048, .045, .060, -.13, .14, .003)
        else: m.box(-.052, .052, .045, .115, -.12, .12, .004, 'fblrtu'); [gift(r, dx, dz, .06, .05, .06, .4 * i, i + 2 + int(dz * 20), (.7, .42, .1), .115, False) for dx, dz in ((0, -.06), (.005, .05))]
        [k.tube([(s_ * .040, .035, dz), (s_ * .052, .035, dz)], .026, 14) for s_ in (-1, 1) for dz in (-.075, .0, .075)]; r.tag = ''
    r.meta['train'] = [x, z, R]
def beams(r, n, w=.17, h=.17, mat='beam', y=None, ax='z', purlin=True):
    y = r.h if y is None else y
    for i in range(n): x = -r.w / 2 + r.w * (i + .5) / n; r.m(mat).box(x - w / 2, x + w / 2, y - h, y + .01, -r.d / 2, r.d / 2, .016, 'lru', grain='z')
def hang(r, x, y, z, mat='copper', R=.12, h=.10):
    r.m(mat).lathe([(0, 0), (R * .95, 0), (R, .012), (R, h), (R * .97, h), (R * .95, .014), (0, .008)], 22, (x, y - h - .03, z)); r.m('iron').tube([(x + R, y - .04, z), (x + R + .17, y - .02, z)], .006, 6)
def table(r, x, z, w, d, h=.75, mat='pine', leg='square', a=0, t=.035):
    with r.at(x, 0, z, a):
        m = r.m(mat); m.box(-w / 2, w / 2, h - t, h, -d / 2, d / 2, .007); m.box(-w / 2 + .10, w / 2 - .10, h - t - .10, h - t, -d / 2 + .07, -d / 2 + .092, .002); m.box(-w / 2 + .10, w / 2 - .10, h - t - .10, h - t, d / 2 - .092, d / 2 - .07, .002); [m.box(s * (w / 2 - .10), s * (w / 2 - .122), h - t - .10, h - t, -d / 2 + .08, d / 2 - .08, .002, grain='z') for s in (-1, 1)]; r.solid(-w / 2, w / 2, -d / 2, d / 2, h)
        for sx in (-1, 1):
            for sz in (-1, 1):
                X, Z = sx * (w / 2 - .10), sz * (d / 2 - .09)
                if leg == 'square': m.box(X - .035, X + .035, 0, h - t, Z - .035, Z + .035, .006, grain='y')
                else: m.lathe([(.022, 0), (.030, .03), (.022, .06), (.034, .16), (.040, .30), (.030, .44), (.040, .47), (.040, h - t)], 14, (X, 0, Z))
def dinner(r, x, z, w, d, y, seats, a=0):
    """laid for Christmas"""
    q = r.r
    with r.at(x, y, z, a):
        r.m('linen', (.74, .72, .66)).box(-w / 2 - .0, w / 2 + .0, 0, .004, -d / 2 - .0, d / 2 + .0, .002, 'fblrt'); m = r.m('linen', (.74, .72, .66)); [m.grid(lambda u, v, s=s: ((u - .5) * w, .003 - .20 * v, s * (d / 2 + .004 + .012 * v * math.sin(u * 40) ** 2)), 60, 4, (w, .2), flip=s > 0) for s in (-1, 1)]; [m.grid(lambda u, v, s=s: (s * (w / 2 + .004 + .012 * v * math.sin(u * 26) ** 2), .003 - .20 * v, (u - .5) * d), 40, 4, (d, .2), flip=s < 0) for s in (-1, 1)]; r.m('velvet', (.34, .02, .035)).box(-w / 2, w / 2, .004, .007, -.16, .16, .001, 'ft')
        for i, (px, pz, pa) in enumerate(seats):
            with r.at(px, .005, pz, pa): plate(r, 0, 0, 0, .135, (.80, .79, .75)); plate(r, 0, .018, 0, .098, (.80, .79, .75)); r.m('gilt').tube([(math.cos(t) * .133, .0245, math.sin(t) * .133) for t in np.linspace(0, 6.283, 31)], .0016, 4, cap=False); cutlery(r, 0, 0, 0); glass(r, .19, 0, -.15, .19, (.12, .006, .012) if i % 2 else (.62, .50, .22)); cracker(r, 0, .040, -.005, .15, i % 7)
        mantelgreen(r, -w * .34, w * .34, .006, .055, drape=0)
        for s in (-1, 0, 1): candle(r, s * w * .20, .007, 0, .24, True)
