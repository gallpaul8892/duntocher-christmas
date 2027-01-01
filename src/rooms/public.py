"""Pubs and churches, from the same bag of parts as the houses."""
from furn import *
import os
import rooms as R_
room = R_.room; QZ, KZ = ('img:quizsign2', 'img:karasign2') if PLAIN else ('img:quizsign', 'img:karasign')
# ---------------------------------------------------------------- pub fittings
def pint(r, x, y, z, k=0, full=1.):
    h = .150; r.m('glass').lathe([(0, 0), (.029, 0), (.033, .03), (.037, .10), (.041, .125), (.040, h), (.038, h), (.036, .10), (.028, .008), (0, .008)], 18, (x, y, z))
    t = .012 + .112 * full; w = .030 + .007 * full; C = [(.42, .16, .015), (.62, .34, .05), (.045, .016, .008), (.50, .09, .02)][k % 4]; r.m('wine', C).lathe([(0, .010), (.028, .010), (.032, .03), (w, t), (0, t)], 16, (x, y, z)); r.m('wax', (.82, .74, .56) if k % 4 != 3 else (.78, .52, .38)).lathe([(w, t), (w + .001, t + .014), (w - .004, t + .017), (0, t + .017)], 16, (x, y, z))
def mat_(r, x, y, z, a=0): 
    with r.at(x, y, z, a): r.m('card', [(.55, .03, .03), (.05, .16, .30), (.10, .22, .08)][int(abs(x * 31 + z * 17)) % 3]).box(-.045, .045, 0, .0025, -.045, .045, .0008, 'fblrt'); r.m('card', (.80, .76, .62)).box(-.028, .028, .0025, .003, -.028, .028, 0, 't')
def pubtable(r, x, z, R=.40, h=.74, top='mahog', n=3, seats='wooden_stool_01', sk=1.06, a0=0., drinks=2, cen='candle'):
    with r.at(x, 0, z):
        r.m(top).lathe([(0, h - .035), (R - .02, h - .035), (R, h - .025), (R, h - .008), (R - .008, h), (0, h)], 40); r.m('brass').lathe([(R + .001, h - .026), (R + .003, h - .016), (R + .001, h - .008)], 40)
        k = r.m('iron'); k.lathe([(.05, .10), (.032, .14), (.026, .30), (.040, .36), (.026, .42), (.026, h - .10), (.10, h - .035)], 18)
        for i in range(3): a = i * 2.094 + .5; c, s = math.cos(a), math.sin(a); k.tube([(c * .03, .20, s * .03), (c * .12, .17, s * .12), (c * .22, .07, s * .22), (c * .29, .025, s * .29), (c * .31, .03, s * .31)], [.018, .018, .016, .015, .018], 8, flat=.7)
        r.solid(-R * .85, R * .85, -R * .85, R * .85, h)
        for i in range(drinks): a = a0 + .4 + i * 2.3; e = R * .58; mat_(r, math.cos(a) * e, h, math.sin(a) * e, a); pint(r, math.cos(a) * e, h + .003, math.sin(a) * e, i + int(abs(x) * 3), .95 - .35 * (i % 3))
        if cen == 'candle': candle(r, .03, h, -.02, .12, stick=True, watt=1.2)
        for i in range(n): a = a0 + i * 6.283 / n; seats and r.prop(seats, math.cos(a) * (R + .32), math.sin(a) * (R + .32), a, k=sk, solid=True)
def bench(r, side, u, w, col=(.30, .02, .03), mat='leather', h=1.12, dep=.52, panel='panel2'):
    """a fixed seat along a wall, buttoned"""
    with on(r, side):
        with r.at(u, 0, 0):
            p = r.m('mahog'); p.box(-w / 2, w / 2, 0, .36, .02, dep - .04, .004, 'flr'); p.box(-w / 2 - .03, w / 2 + .03, h, h + .05, 0, .11, .010); [p.box(s * w / 2, s * (w / 2 + .045), 0, h + .02, 0, dep + .01, .012) for s in (-1, 1)]; c = r.m(mat, col); n = max(2, round(w / .24))
            c.grid(lambda a, b: (-w / 2 + .003 + a * (w - .006), .36 + .11 * min(1, math.sin(min(b * 1.25, 1) * math.pi * .5) ** .5) if b < .8 else .47 - (b - .8) * .02, dep - b * (dep - .08)), max(4, int(w / .15)), 8, (w, dep))
            def bk(a, b): 
                f, g = a * n, b * 3; bx = abs(math.sin(math.pi * (f + .5 * (int(g) % 2)))); q = .018 * (abs(math.sin(math.pi * f)) * abs(math.sin(math.pi * g))) ** .5; return (-w / 2 + .003 + a * (w - .006), .45 + b * (h - .45), .10 + .03 * math.sin(b * 3.14) + q)
            c.grid(bk, n * 6, 18, (w, h - .45)); b_ = r.m('brass'); [b_.ball((-w / 2 + (i / n) * w, .45 + j / 3 * (h - .45), .112 + .03 * math.sin(j / 3 * 3.14)), .008, 7) for i in range(1, n) for j in (1, 2)]; r.solid(-w / 2 - .04, w / 2 + .04, 0, dep, .5); r.solid(-w / 2 - .04, w / 2 + .04, 0, .12, h)
def bar(r, x0, x1, gap=1.55, wood='mahog', hue=(1, 1, 1), sign=None, lit=(1, .70, .38), top='mahog', dep=.58, till=.72, stools=5, H=1.08, seed=3, tall=2.35):
    """a counter with its back-fitting against the far wall. x0, x1 along the room"""
    z0 = -r.d / 2; q = random.Random(seed); w = x1 - x0; cx = (x0 + x1) / 2
    with r.at(cx, 0, z0):
        m = r.m(wood, hue); n = max(2, round(w / 1.15)); bw = w / n
        m.box(-w / 2, w / 2, 0, .92, .01, .40, .004, 'flr'); drawers(m, -w / 2, w / 2, .08, .86, .40, 'brass', 'shaker', n * 2, r); m.box(-w / 2 - .03, w / 2 + .03, .92, .96, 0, .45, .008)
        r.m('silver').poly([(-w / 2, .98, .022), (w / 2, .98, .022), (w / 2, tall - .12, .022), (-w / 2, tall - .12, .022)]); m.box(-w / 2, w / 2, .955, .985, .02, .04, .002)
        for i in range(n + 1): X = -w / 2 + i * bw; m.box(X - .045, X + .045, .96, tall - .10, .01, .23, .006, 'flr', grain='y'); m.box(X - .06, X + .06, tall - .20, tall - .10, .01, .26, .010); m.box(X - .055, X + .055, .96, 1.02, .01, .25, .006)
        m.box(-w / 2 - .06, w / 2 + .06, tall - .10, tall - .02, .0, .28, .006); m.sweep([(0, 0), (.02, .005), (.03, .03), (.06, .05), (.07, .075), (.085, .08), (.085, .10), (0, .10)], [(-w / 2 - .06, tall - .03, 0), (-w / 2 - .06, tall - .03, .28), (w / 2 + .06, tall - .03, .28), (w / 2 + .06, tall - .03, 0)][::-1])
        ys = [1.34, 1.70] if tall < 2.5 else [1.36, 1.72, 2.08]
        for i in range(n):
            a, b = -w / 2 + i * bw + .05, -w / 2 + (i + 1) * bw - .05
            for y in ys: r.m('glass').box(a, b, y, y + .012, .03, .20, .001); r.m('brass').tube([(a, y + .045, .195), (b, y + .045, .195)], .004, 6)
            for j, y in enumerate([.965] + [v + .012 for v in ys]):
                X = a + .06
                while X < b - .05:
                    if j == 0 and abs(X + cx - (x0 + w * till)) < .30: X += .1; continue
                    if (j + i) % 4 == 3 and j: glass(r, X, y, .12, .16); X += .085; continue
                    bottle(r, X, y, .12 + q.uniform(-.02, .02), q.randrange(16), q.uniform(.25, .315)); X += q.uniform(.086, .12)
            r.light('l', (a + b) / 2, tall - .16, .15, lit, 7, .05, size=(bw * .7, .05), dir=(0, -1, .05)); r.m('glow:bulb', (.9, .62, .34)).box(a + .1, b - .1, tall - .112, tall - .104, .12, .15, 0, 'u')
        r.prop('CashRegister_01', -w / 2 + w * till, .24, 0, .96, k=.85, solid=False)
        # the counter
        zc = .45 + gap; m.box(-w / 2, w / 2, .10, H - .06, zc, zc + dep - .10, .004, 'fblr', grain='x'); r.m('gloss', (.03, .025, .02)).box(-w / 2 + .03, w / 2 - .03, 0, .10, zc + .03, zc + dep - .16, 0, 'fblr'); np_ = max(3, round(w / .62)); pw = w / np_
        for i in range(np_): a = -w / 2 + i * pw; f = zc + dep - .10; m.box(a + .05, a + pw - .05, .26, .30, f, f + .022, .004, 'flrtu'); m.box(a + .05, a + pw - .05, H - .22, H - .18, f, f + .022, .004, 'flrtu'); [m.box(b, b + .04, .26, H - .18, f, f + .022, .004, 'flrtu', grain='y') for b in (a + .05, a + pw - .09)]; m.box(a + .12, a + pw - .12, .33, H - .25, f, f + .014, .010, 'flrtu', grain='y')
        m.box(-w / 2 - .01, w / 2 + .01, .10, .20, zc + dep - .11, zc + dep - .07, .006, 'flrt'); m.sweep([(0, 0), (.02, 0), (.045, .03), (.055, .06), (0, .06)], [(-w / 2, H - .12, zc + dep - .10), (w / 2, H - .12, zc + dep - .10)]); t = r.m(top, hue if top == wood else (1, 1, 1)); t.box(-w / 2 - .04, w / 2 + .04, H - .06, H, zc - .04, zc + dep, .018)
        b_ = r.m('brass'); b_.tube([(-w / 2 + .04, .17, zc + dep + .06), (w / 2 - .04, .17, zc + dep + .06)], .024, 12); [b_.tube([(-w / 2 + .3 + i * (w - .6) / max(1, np_ // 2), .17, zc + dep + .06), (-w / 2 + .3 + i * (w - .6) / max(1, np_ // 2), .17, zc + dep - .08)], .014, 8) for i in range(np_ // 2 + 1)]
        r.solid(-w / 2, w / 2, 0, .45, 2.2); r.solid(-w / 2 - .02, w / 2 + .02, zc - .02, zc + dep, H)
        # pumps, a font, towels, glasses, green stuff
        for j in range(3): X = -w * .16 + j * .17; m.box(X - .035, X + .035, H, H + .10, zc + .16, zc + .24, .006); b_.lathe([(.022, H + .10), (.012, H + .13)], 12, (X, 0, zc + .20)); r.m('gloss', (.02, .02, .02)).lathe([(.012, H + .13), (.018, H + .22), (.022, H + .34), (.016, H + .42), (.008, H + .44), (0, H + .445)], 14, (X, 0, zc + .20)); r.m('card', [(.55, .03, .03), (.04, .14, .26), (.62, .42, .06)][j]).lathe([(0, 0), (.036, 0), (.036, .006), (0, .006)], 20) if 0 else r.m('card', [(.55, .03, .03), (.04, .14, .26), (.62, .42, .06)][j]).box(X - .038, X + .038, H + .015, H + .10, zc + .24, zc + .247, .004)
        X = w * .17; b_.tube([(X - .20, H, zc + .22), (X - .20, H + .30, zc + .22)], .022, 12); b_.tube([(X + .20, H, zc + .22), (X + .20, H + .30, zc + .22)], .022, 12); b_.tube([(X - .30, H + .31, zc + .22), (X + .30, H + .31, zc + .22)], .034, 14)
        for j in range(4): Y = X - .24 + j * .16; b_.tube([(Y, H + .29, zc + .20), (Y, H + .26, zc + .12), (Y, H + .20, zc + .11)], .009, 8); r.m('gloss', (.02, .02, .02)).tube([(Y, H + .33, zc + .20), (Y, H + .42, zc + .17)], [.010, .014], 8); r.m('card', [(.62, .42, .06), (.55, .03, .03), (.03, .03, .03), (.05, .24, .12)][j]).ball((Y, H + .31, zc + .262), .034, 14, sq=(1, 1, .28))
        for X, c in ((-w * .36, (.05, .14, .30)), (w * .02, (.42, .03, .04)), (w * .37, (.05, .20, .10))): r.m('knit', c).box(X - .24, X + .24, H, H + .008, zc + .25, zc + .50, .003, 'fblrt')
        for i in range(5): X = q.uniform(-w * .45, w * .45); pint(r, X, H + (.008 if any(abs(X - e) < .24 for e in (-w * .36, w * .02, w * .37)) else 0), zc + .34 + q.uniform(-.04, .05), i, q.uniform(.4, 1))
        mantelgreen(r, -w / 2 + .05, w / 2 - .05, H - .015, zc + dep + .02, .16); mantelgreen(r, -w / 2, w / 2, tall + .06, .36, .08)
        if sign: r.m('img:' + sign).poly([(-.75, tall + .10, .30), (.75, tall + .10, .30), (.75, tall + .42, .30), (-.75, tall + .42, .30)]) if r.h > tall + .5 else None
        for i in range(stools): X = -w / 2 + .45 + i * (w - .9) / max(1, stools - 1); r.prop('bar_chair_round_01', X, zc + dep + .42, .3 * i, k=1.0)
        for i in range(max(2, round(w / 1.6))): nL = max(2, round(w / 1.6)); X = -w / 2 + (i + .5) * w / nL; pendant(r, X, zc + .28, 1.86, 24, kind='brass')
    return z0 + .45 + gap / 2                                                    # where the staff stand
def dartboard(r, side, u):
    with on(r, side):
        with r.at(u, 1.73, 0):
            g = r.m('gloss', (.025, .022, .02)); g.box(-.36, .36, -.36, .36, .0, .035, .006, 'flrtu'); r.prop('dartboard', 0, .05, 0, -.23 * 1.0, k=1.0, solid=False); [g.box(s * .36, s * .70, -.36, .36, .0, .022, .004, 'flrtu') for s in (-1, 1)]; [r.m('card', (.02, .02, .02)).box(s * .40, s * .66, -.32, .32, .022, .026, .001, 'f') for s in (-1, 1)]
            c = r.m('card', (.70, .68, .62)); [c.box(s * .53 + dx - .035 * (1 + i % 2), s * .53 + dx + .035 * (1 + i % 2), .24 - i * .07, .247 - i * .07, .026, .0275, 0, 'f') for s in (-1, 1) for dx in (-.07, .07) for i in range(7)]; r.m('brass').tube([(-.2, .44, .02), (-.2, .46, .26), (.2, .46, .26), (.2, .44, .02)], .008, 8); r.light('l', 0, .43, .24, (1, .82, .58), 13, .03, spot=2.2, dir=(0, -.86, -.5)); r.m('zinc').box(-.18, .18, .445, .465, .22, .29, .006)
        with r.at(u, 0, 2.30): r.m('card', (.8, .78, .70)).box(-.36, .36, .004, .007, -.02, .02, 0, 't')
def pooltable(r, x, z, a=0, w=1.95, d=1.05):
    with r.at(x, 0, z, a):
        m = r.m('mahog'); h = .80; f = r.m('felt', (.012, .16, .060)); m.box(-w / 2 - .10, w / 2 + .10, h - .20, h - .03, -d / 2 - .10, d / 2 + .10, .012); [m.box(-w / 2 - .11, w / 2 + .11, h - .03, h + .035, s * (d / 2 + .02), s * (d / 2 + .12), .014) for s in (-1, 1)]; [m.box(s * (w / 2 + .02), s * (w / 2 + .12), h - .03, h + .035, -d / 2 - .02, d / 2 + .02, .014) for s in (-1, 1)]
        f.box(-w / 2, w / 2, h - .02, h, -d / 2, d / 2, 0, 't'); [f.box(e * .05 if e > 0 else -.05, e * (w / 2 - .06), h, h + .028, s * (d / 2 - .035), s * (d / 2 + .02), .010, 'fblrt') for s in (-1, 1) for e in (-1, 1)]; [f.box(s * (w / 2 - .035), s * (w / 2 + .02), h, h + .028, -d / 2 + .06, d / 2 - .06, .010, 'fblrt') for s in (-1, 1)]
        for sx in (-1, 0, 1):
            for sz in (-1, 1): r.m('soot').lathe([(0, h + .002), (.045, h + .002)][::-1], 18, (sx * (w / 2 - .012), 0, sz * (d / 2 - (.010 if sx else -.008)))); r.m('brass').tube([(sx * (w / 2 + .005) + math.cos(t) * .058, h + .036, sz * (d / 2 + .008) + math.sin(t) * .058) for t in np.linspace(0, 6.283, 19)], .006, 6, cap=False)
        [m.lathe([(.05, 0), (.065, .03), (.045, .08), (.06, .28), (.085, .42), (.055, .50), (.085, .56), (.085, h - .18)], 18, (sx * (w / 2 - .12), 0, sz * (d / 2 - .08))) for sx in (-1, 1) for sz in (-1, 1)]
        q = random.Random(4); B = [(.75, .72, .62), (.60, .02, .02), (.70, .45, .03), (.60, .02, .02), (.70, .45, .03), (.02, .02, .02), (.70, .45, .03), (.60, .02, .02)]; P = [(-.52, .06), (.42, 0), (.10, -.28), (.62, .30), (.30, .22), (.48, -.07), (-.15, .34), (.75, -.25)]; [r.m('china', c).ball((X, h + .026, Z), .026, 16) for c, (X, Z) in zip(B, P)]
        d_ = nrm(A(1, .02, -.25)); r.m('pine').tube([A(-.60, h + .055, .10) - d_ * L for L in (.02, 1.35)], [.006, .014], 9); r.solid(-w / 2 - .12, w / 2 + .12, -d / 2 - .12, d / 2 + .12, h)
        # the long lamp over it
        g = r.m('enamel', (.02, .10, .05)); w_ = r.m('enamel', (.8, .78, .7))
        for s in (-1, 1): P = [(-.62, 1.66, s * .19), (.62, 1.66, s * .19), (.56, 1.82, s * .05), (-.56, 1.82, s * .05)]; g.poly(P if s > 0 else P[::-1]); w_.poly(P[::-1] if s > 0 else P); Q = [(s * .62, 1.66, .19), (s * .62, 1.66, -.19), (s * .56, 1.82, -.05), (s * .56, 1.82, .05)]; g.poly(Q if s > 0 else Q[::-1]); w_.poly(Q[::-1] if s > 0 else Q)
        g.box(-.56, .56, 1.815, 1.835, -.05, .05, .004); [r.m('brass').tube([(a_, 1.66, b_), (c_, 1.66, d_)], .006, 6) for a_, b_, c_, d_ in ((-.62, -.19, .62, -.19), (-.62, .19, .62, .19), (-.62, -.19, -.62, .19), (.62, -.19, .62, .19))]
        [r.m('brass').tube([(s * .45, 1.80, 0), (s * .45, r.h, 0)], .005, 6) for s in (-1, 1)]; [r.m('glow:bulb', (1, .84, .58)).ball((X, 1.72, 0), .034, 12) for X in (-.4, 0, .4)]; [r.light('l', X, 1.67, 0, (1, .80, .54), 20, .05, spot=2.5, dir=(0, -1, 0)) for X in (-.4, 0, .4)]
def poster(r, side, u, v, w, h, img): picture(r, side, u, v, w, h, img, 'black', 0)
def speaker(r, x, z, a=0, y=0, h=1.05):
    with r.at(x, y, z, a):
        g = r.m('plastic', (.02, .02, .022)); g.box(-.22, .22, 0, h, -.18, .18, .012); c = r.m('rubber', (.035, .035, .035)); r.solid(-.22, .22, -.18, .18, y + h, -y)
        for Y, R in ((.34, .17), (.76, .10)): i0 = len(c.P); c.lathe([(0, -.035), (R * .28, -.03), (R * .34, -.045), (R * .80, .002), (R * .92, .012), (R, .004)][::-1], 26); c.move((0, Y, .184), rotX(math.pi / 2), i0)
def rotX(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def mic(r, x, y, z): k = r.m('iron'); k.lathe([(.14, 0), (.14, .015), (.03, .03), (.011, .05), (.010, 1.42)], 18, (x, y, z)); k.tube([(x, y + 1.42, z), (x + .02, y + 1.50, z + .05)], .009, 8); r.m('silver').ball((x + .025, y + 1.53, z + .07), .030, 14, sq=(1, 1.15, 1))
def stage(r, x0, x1, z0, z1, h=.26, col=(.34, .015, .03)):
    """a low platform with a curtain behind"""
    r.m('stagefl').box(x0, x1, h - .03, h, z0, z1, .004, 'ft'); r.m('panel2').box(x0, x1, 0, h - .03, z0, z1 - .02, .002, 'flr'); r.m('brass').box(x0, x1, h - .008, h + .004, z1 - .03, z1 + .004, .002, 'ft'); r.solid(x0, x1, z0, z1, h); w = x1 - x0; g = r.m('velvet', col); n = int(w / .16); ht = r.h - .22
    g.grid(lambda u, v: (x0 + u * w, h + .01 + v * (ht - h), z0 + .14 + .055 * math.sin(u * n * 6.283 + .6 * math.sin(v * 3)) + .02 * math.sin(u * 23)), n * 8, 8, (w * 2, ht)); nn = int(w / .30); g.grid(lambda u, v: (x0 + u * w, ht + .02 - v * (.24 + .06 * abs(math.sin(u * nn * 3.1416))), z0 + .24 + .03 * math.sin(u * n * 6.283)), n * 8, 4, (w * 2, .3), flip=True); r.m('gilt').tube([(x0 + t * w, ht + .02 - (.24 + .06 * abs(math.sin(t * nn * 3.1416))), z0 + .245 + .03 * math.sin(t * n * 6.283)) for t in np.linspace(0, 1, n * 6)], .010, 5, cap=False)
def bunting(r, a, b, n=26, sag=.12):
    a, b = A(*a), A(*b); f = lambda t: a + (b - a) * t - A(0, 4 * sag * t * (1 - t), 0); [r.pt(*f((i + .5) / n), 1 + i % 5, .95) for i in range(n)]; r.m('iron').tube([f(t) + A(0, .012, 0) for t in np.linspace(0, 1, 15)], .0025, 4, cap=False)
def robed(r, x, y, z, h, col, a=0, hood=None, skin=(.55, .34, .22), wood=False):
    """a small carved figure in a robe"""
    m = 'wax' if not wood else 'pine'
    with r.at(x, y, z, a, h):
        g = r.m(m, col); g.grid(lambda u, v: ((lambda R, w: (R * math.sin(u * 6.283) * (1 + w), v * .80, R * .82 * math.cos(u * 6.283) * (1 + w)))(.17 - .045 * v - .05 * v ** 4, .055 * math.sin(u * 6.283 * 9) * (1 - v) ** .7)), 54, 10, (1, .8), flip=False); g.ball((0, .77, 0), .125, 16, sq=(1, .55, .8)); r.m(m, skin).ball((0, .90, .012), .072, 14, sq=(.92, 1.1, 1)); c = r.m(m, hood or col); c.ball((0, .915, -.014), .086, 16, sq=(1, 1.08, .95)) if hood is not None else r.m(m, (.10, .06, .03)).ball((0, .925, -.012), .078, 14); [g.tube([(s * .12, .72, .01), (s * .135, .58, .06), (s * .04, .55, .13)], [.042, .038, .030], 9) for s in (-1, 1)]; r.m(m, skin).ball((0, .555, .145), .034, 10)
# ---------------------------------------------------------------- the pubs
B_ = (1, 1, 1)
@room
def rtavern():
    """the Village Tavern"""
    r = Room('rtavern', 'The Village Tavern', 10.0, 7.8, 2.72, 21); wp = ('limewash', {'tint': (1.0, .93, .78)}); x = -3.05; dd = (1.12, 'panel2')
    B = hearth(r, x, 'brick', w=2.5, walls=wp, dado=dd, stk=5); H = dict(r=[hole(-.9, 1.2, .95, 2.15), hole(1.6, 1.2, .95, 2.15)], f=[hole(0, 1.0, 0, 2.1), hole(3.1, 1.2, .95, 2.15), hole(-3.1, 1.2, .95, 2.15)])
    shell(r, wp, 'boards', 'limewash', holes=H, breast=B, dado=dd, skirt='mahog', cove=None); door(r, 'f', 0, 1.0, 2.1, col=(.16, .015, .02), frame=(.16, .015, .02)); beams(r, 5, .19, .20); [window(r, s, u, .95, 1.2, 1.2, ('velvet', (.24, .015, .025)), v, 'cottage', frame=(.10, .055, .03)) for s, u, v in (('r', -.9, 'view0'), ('r', 1.6, 'view1'), ('f', 3.1, 'view2'), ('f', -3.1, 'view3'))]
    zs = bar(r, -.95, 4.35, stools=5, tall=2.22); bench(r, 'l', .1, 4.2); bench(r, 'f', -3.2, 2.6)
    for tx, tz, n, a in ((-3.95, -.35, 2, -.5), (-3.95, 1.45, 2, -.4), (3.2, 2.65, 2, -2.2)): pubtable(r, tx, tz, n=n, a0=a, drinks=3)
    pubtable(r, -1.1, 1.35, .42, n=4, a0=.4, drinks=3); r.prop('wine_barrel_01', 4.35, .45, .4, k=.95); candle(r, 4.35, r_h('wine_barrel_01', .95), .45, .14, stick=True); pint(r, 4.18, r_h('wine_barrel_01', .95), .58, 2)
    tree(r, 4.15, 3.05, 2.25, .72, 'bucket'); under(r, 4.15, 3.05, 4, 3); poster(r, 'l', -2.9, 1.72, .52, .72, 'po_music'); poster(r, 'f', -1.35, 1.70, .46, .64, 'po_bingo'); picture(r, 'l', .1, 1.68, .9, .62, 'pic1', 'wood', .06); picture(r, 'l', 1.55, 1.68, .55, .42, 'pic3', 'wood', .05); picture(r, 'l', -1.3, 1.68, .55, .42, 'pic0', 'wood', .05); r.prop('wooden_lantern_01', -4.55, -3.45, .5, 0, k=1.2); r.light('l', -4.45, .36, -3.2, (1, .60, .28), 6, .04)
    for lx, lz in ((-3.4, .7), (-.6, 1.6), (2.7, 1.9)): pendant(r, lx, lz, 1.92, 34, kind='shade')
    bunting(r, (-4.9, 2.42, 3.8), (4.9, 2.42, 3.8), 44, .10); bunting(r, (-4.95, 2.42, -3.4), (-4.95, 2.42, 3.8), 34, .10)
    r.meta['folk'] = [['Agnes', 1.2, zs, 0, '', 0], ['The fiddler', -1.35, -1.85, .5, '', 0], ['Hughie', -4.62, .55, 1.3, 'sit', .47], ['Shona', 3.45, 1.95, -2.4, '', 0]]; r.meta['act'] = [['warm', x, -1.75, 1.5]]; r.meta['spawn'] = [0, 2.75, math.pi]; r.meta['gift'] = [-1.55, -2.55, 0]; return r
@room
def rdunti():
    """the Duntiglennan"""
    r = Room('rdunti', 'The Duntiglennan', 11.6, 8.4, 2.95, 22); wp = ('img:wp_blue',); N = (.035, .060, .115); dd = (1.10, 'eggshell', {'tint': N}); H = dict(r=[hole(.9, 1.5, .85, 2.25)], f=[hole(-.4, 1.0, 0, 2.1), hole(3.4, 1.5, .85, 2.25), hole(-3.7, 1.5, .85, 2.25)])
    shell(r, wp, 'carpetblue', 'plaster', holes=H, dado=dd, skc=N, cove=CORN, corn='gloss'); door(r, 'f', -.4, 1.0, 2.1, col=N, frame=N, kind=2); [window(r, s, u, .85, 1.5, 1.4, ('velvet', (.035, .055, .12)), v, 'sash') for s, u, v in (('r', .9, 'view1'), ('f', 3.4, 'view0'), ('f', -3.7, 'view3'))]
    zs = bar(r, -5.0, .55, wood='mahog', stools=5, tall=2.42, seed=8); pooltable(r, -3.35, 1.55, .06)
    # quiz corner
    stage(r, 1.75, 5.75, -4.15, -1.95, .22, (.05, .07, .16)); r.m(QZ).box(2.85, 4.65, 1.48, 2.32, -3.86, -3.83, .003, 'f', k=1); quad(r, QZ, 2.85, 4.65, 1.48, 2.32, -3.825); frame_(r, 2.85, 4.65, 1.48, 2.32, -3.825); speaker(r, 2.15, -3.45, .35, .22); speaker(r, 5.35, -3.45, -.35, .22); mic(r, 3.35, .22, -2.35); table(r, 4.55, -2.65, 1.0, .55, .75 + .22, 'mahog', 'turned'); r.prop('binder_notebook', 4.45, -2.65, .2, .97, k=.7, solid=False); pint(r, 4.85, .97, -2.55, 1); r.light('l', 2.6, 2.75, -1.3, (1, .72, .40), 60, .05, spot=1.1, dir=(.30, -.6, -.55)); r.light('l', 4.9, 2.75, -1.3, (.55, .66, 1), 46, .05, spot=1.1, dir=(-.30, -.6, -.55)); bunting(r, (1.8, 2.60, -2.0), (5.7, 2.60, -2.0), 30, .16)
    bench(r, 'r', -.0 + 2.55, 2.4, (.035, .06, .15)); bench(r, 'f', -3.6, 2.6, (.035, .06, .15)); pubtable(r, 4.55, 2.55, n=2, a0=2.0, drinks=3); pubtable(r, 2.25, .75, n=3, a0=.6, drinks=3); pubtable(r, 3.3, 3.05, n=1, a0=-1.8, drinks=2); tree(r, .95 + .5, 3.35, 2.45, .72, 'bucket', ((.05, .08, .22), (.62, .62, .62), (.72, .44, .10))); under(r, 1.45, 3.35, 3, 6)
    dartless = 0; poster(r, 'l', -2.6, 1.75, .56, .78, 'po_quiz'); poster(r, 'l', 3.1 - .0, 1.75, .5, .7, 'po_pie'); picture(r, 'l', .2, 1.72, 1.2, .82, 'pic2', 'black', .07); tv(r, 'l', -1.35 + .0, 1.55, 1.0, 'tv2') if 0 else None
    r.m('mahog').box(-5.78, -5.72, .9, 1.02, .55, 1.15, .005); [r.m('pine').tube([(-5.68, .06, z_), (-5.70, 1.45, z_)], [.014, .006], 8) for z_ in (.65, .78, .91, 1.04)]
    for lx, lz in ((2.3, .8), (4.2, 1.7), (-.6, 2.4)): pendant(r, lx, lz, 2.02, 36, kind='shade')
    r.meta['folk'] = [['Quizmaster Joe', 3.75, -2.55, .0, '', 0, .22], ['Morag', -1.4, zs, 0, '', 0], ['Kenny', -1.75, 1.75, -1.6, '', 0], ['Nan', 5.45, 2.75, -1.5, 'sit', .47]]; r.meta['act'] = []; r.meta['spawn'] = [.4, 3.1, math.pi]; return r
def quad(r, mat, x0, x1, y0, y1, z): r.m(mat).poly([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 0), (1, 0), (1, 1), (0, 1)])
def frame_(r, x0, x1, y0, y1, z): r.m('gilt').sweep([(0, -.01), (.004, .016), (.016, .024), (.030, .022), (.042, .030), (.05, -.01)], [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], up=(0, 0, 1), closed=True)
def r_h(n, k): return float(np.load(f'/tmp/rooms/props/{n}.npz')['P'][:, 1].max()) * k if os.path.exists(f'/tmp/rooms/props/{n}.npz') else .9
@room
def rgoldenhill():
    """the Goldenhill Bar"""
    r = Room('rgoldenhill', 'The Goldenhill Bar', 11.8, 8.4, 2.95, 23); wp = ('img:wp_gold2',); N = (.13, .018, .030); dd = (1.12, 'eggshell', {'tint': N}); H = dict(r=[hole(1.9, 1.4, .9, 2.2)], f=[hole(.6, 1.0, 0, 2.1), hole(3.9, 1.4, .9, 2.2), hole(-3.3, 1.4, .9, 2.2)])
    shell(r, wp, 'carpetred', 'plaster', holes=H, dado=dd, skc=N); door(r, 'f', .6, 1.0, 2.1, col=N, frame=N, kind=2); [window(r, s, u, .9, 1.4, 1.3, ('velvet', (.26, .015, .03)), v, 'sash') for s, u, v in (('r', 1.9, 'view3'), ('f', 3.9, 'view1'), ('f', -3.3, 'view0'))]
    zs = bar(r, -.15, 5.05, wood='mahog', stools=5, tall=2.42, seed=11); stage(r, -5.85, -1.05, -4.15, -1.65, .28); quad(r, KZ, -4.75, -2.15, 1.72, 2.40, -3.80); frame_(r, -4.75, -2.15, 1.72, 2.40, -3.80); mic(r, -2.75, .28, -2.05); speaker(r, -5.45, -3.35, .4, .28); speaker(r, -1.45, -3.35, -.4, .28); r.prop('television_02', -4.6, -2.25, 2.7, .28, k=1.0, solid=False)
    r.m('silver').ball((-3.4, 2.52, -1.35), .17, 26); r.m('iron').tube([(-3.4, 2.69, -1.35), (-3.4, r.h, -1.35)], .004, 5); g = r.m('gloss', (.05, .05, .05)); [g.tube([(-3.4 + .171 * math.sin(p) * math.cos(t), 2.52 + .171 * math.cos(p), -1.35 + .171 * math.sin(p) * math.sin(t)) for t in np.linspace(0, 6.283, 33)], .0011, 3, cap=False) for p in np.linspace(.25, 2.9, 12)]; [g.tube([(-3.4 + .171 * math.sin(p) * math.cos(t), 2.52 + .171 * math.cos(p), -1.35 + .171 * math.sin(p) * math.sin(t)) for p in np.linspace(.2, 2.95, 14)], .0011, 3, cap=False) for t in np.linspace(0, 6.283, 25)[:-1]]
    r.light('l', -5.0, 2.75, -.9, (1, .18, .55), 80, .05, spot=1.1, dir=(.35, -.6, -.6)); r.light('l', -1.9, 2.75, -.9, (.25, .42, 1), 80, .05, spot=1.1, dir=(-.35, -.6, -.6)); r.light('l', -3.4, 2.75, -.7, (1, .78, .45), 60, .05, spot=.9, dir=(0, -.7, -.6)); bunting(r, (-5.8, 2.66, -1.7), (-1.1, 2.66, -1.7), 36, .16); q = random.Random(2); [r.pt(q.uniform(-5.7, -.6), q.choice((.02, 2.9, q.uniform(.4, 2.6))), q.uniform(-3.7, 1.8), q.choice((0, 3, 5)), .55) for _ in range(60)]
    dartboard(r, 'l', -1.0); bench(r, 'l', -3.0, 1.6, (.24, .015, .025)) ; bench(r, 'f', -3.4 + .0, 2.8, (.24, .015, .025)); pubtable(r, 3.4, 2.70, n=2, a0=-2.4, drinks=3); pubtable(r, 1.55, 1.15, n=3, a0=.9, drinks=3); pubtable(r, 4.55, .75, n=3, a0=.3, drinks=2); pubtable(r, -3.6, 2.95 - .1, n=2, a0=-2.2, drinks=2); tree(r, 5.0, 3.30, 2.45, .74, 'bucket'); under(r, 5.0, 3.30, 4, 8)
    poster(r, 'r', -.2, 1.76, .5, .7, 'po_pie'); poster(r, 'f', -1.55, 1.72, .5, .7, 'po_kara'); picture(r, 'l', -3.0, 1.75, .8, .56, 'pic4', 'wood', .06); poster(r, 'l', 1.0, 1.75, .5, .7, 'po_bingo')
    for lx, lz in ((1.6, 1.2), (4.4, .9), (3.3, 2.7), (-3.3, 2.7)): pendant(r, lx, lz, 2.02, 32, kind='shade')
    r.meta['folk'] = [['Linda', 2.2, zs, 0, '', 0], ['Big Davie', -3.65, -2.35, .3, '', 0, .28], ['Isa', -4.1 + .5, 3.65, math.pi, 'sit', .47], ['Tam the Bam', -4.2, 1.75, -1.9, '', 0]]; r.meta['act'] = [['karaoke', -2.9, -1.35, 1.6], ['darts', -3.9, .95, 1.3]]; r.meta['spawn'] = [-.6, 3.1, math.pi]; r.meta['board'] = [-5.83, 1.73, 1.0]; return r
@room
def rglenhead():
    """the Glenhead Tavern"""
    r = Room('rglenhead', 'The Glenhead Tavern', 9.6, 7.6, 2.75, 24); wp = ('img:wp_green',); G_ = (.030, .075, .045); dd = (1.30, 'panel'); x = 2.75
    B = hearth(r, x, 'stone', w=2.4, walls=wp, dado=dd, stk=4, slab='slate'); H = dict(l=[hole(-1.6, 1.3, .95, 2.15)], f=[hole(1.2, 1.0, 0, 2.1), hole(-2.4, 1.3, .95, 2.15)])
    shell(r, wp, 'darkboards', 'limewash', holes=H, breast=B, dado=dd, skirt='mahog', cove=None); door(r, 'f', 1.2, 1.0, 2.1, col=G_, frame=G_); beams(r, 4, .18, .18); [window(r, s, u, .95, 1.3, 1.2, ('wool', (.10, .16, .09)), v, 'cottage', frame=(.10, .055, .03)) for s, u, v in (('l', -1.6, 'view2'), ('f', -2.4, 'view1'))]
    zs = bar(r, -4.4, .75, wood='walnut', top='mahog', stools=5, tall=2.25, seed=17); piano(r, 'r', .85, 'mahog'); bench(r, 'f', -2.7, 2.6, (.05, .11, .06)); bench(r, 'l', -2.3 + .0, 1.8, (.05, .11, .06)) if 0 else None
    pubtable(r, 2.85, 2.75, n=2, a0=-2.2, drinks=3); pubtable(r, .55, 1.0, .42, n=4, a0=.2, drinks=3); pubtable(r, -3.0, 1.55, n=3, a0=1., drinks=2); r.prop('ArmChair_01', 3.65, -1.55, -.9, k=1.0); r.prop('wine_barrel_01', -4.2, 3.2, .3, k=.95); r.prop('wine_barrel_01', -4.25, 2.35, 1.3, k=.95); tree(r, 4.05, 2.95 + .1, 2.2, .66, 'terra') if 0 else tree(r, -1.95 - .0, 3.05, 2.2, .64, 'bucket'); under(r, -1.95, 3.05, 3, 9); r.prop('vintage_grandfather_clock_01', 4.35, 3.45, -2.4, k=1.0)
    picture(r, 'r', 2.4, 1.85, .9, .62, 'pic4', 'gilt'); picture(r, 'r', -.9, 1.95, 1.0, .72, 'pic2', 'gilt'); poster(r, 'l', .3, 1.80, .5, .7, 'po_music'); picture(r, 'l', 1.6 - .2, 1.85, .7, .5, 'pic0', 'wood', .05)
    for lx, lz in ((-2.8, 1.5), (.6, 1.1), (2.8, 2.1)): pendant(r, lx, lz, 1.95, 32, kind='shade')
    bunting(r, (-4.7, 2.45, 3.7), (4.7, 2.45, 3.7), 40, .10)
    r.meta['folk'] = [['Wilma', -1.6, zs, 0, '', 0], ['Old Shuggie', 3.6, -1.45, -.9, 'sit', .45], ['Denise', .35, 2.05, 2.9, '', 0], ['Craig', -3.35, 2.45, 2.6, '', 0]]; r.meta['act'] = [['piano', 3.35, -.85, 1.6]]; r.meta['spawn'] = [-1.2, 2.75, math.pi]; return r
# ---------------------------------------------------------------- churches
def nave(id, name, w, d, he, hr, seed, wall, floor, ceil, wins, winspec, truss='beam', n_truss=5, dado=None, doorw=1.5, doorcol=(.12, .06, .03), frame=None, kerb='sandst', holes_b=(), far=5.2, door_h=2.5):
    """four walls under a pitched roof. wins = z of the windows down each side; winspec = (sill, width, height, head)"""
    r = Room(id, name, w, d, hr, seed); W, D = w / 2, d / 2; r.meta['far'] = far; sill, ww, wh, head = winspec
    r.face(floor, [(-W, 0, D), (W, 0, D), (W, 0, -D), (-W, 0, -D)], 'floor', dens=.9); mats = [(0, dado[1], dado[2] if len(dado) > 2 else {}), (dado[0], *wall)] if dado else [(0, *wall)]
    for sd, sg in (('l', -1), ('r', 1)):
        with on(r, sd): plane(r, mats, -D, D, 0, he, 0, [hole(z * (1 if sd == 'r' else -1), ww, sill, sill + wh) for z in wins], 'wall' + sd, .62)
    hb = list(holes_b); L = [(0, 0)]
    with on(r, 'b'): plane(r, mats, -W, W, 0, he, 0, hb, 'wallb', .62); r.face(wall[0], [(-W, he, 0), (W, he, 0), (0, hr, 0)], 'wallb', dens=.62, **(wall[1] if len(wall) > 1 else {}))
    with on(r, 'f'): plane(r, mats, -W, W, 0, he, 0, [hole(0, doorw, 0, door_h)], 'wallf', .62); r.face(wall[0], [(-W, he, 0), (W, he, 0), (0, hr, 0)], 'wallf', dens=.62, **(wall[1] if len(wall) > 1 else {}))
    r.face(ceil[0], [(-W, he, D), (-W, he, -D), (0, hr, -D), (0, hr, D)], 'roofl', dens=.42, rot=1, **(ceil[1] if len(ceil) > 1 else {})); r.face(ceil[0], [(W, he, -D), (W, he, D), (0, hr, D), (0, hr, -D)], 'roofr', dens=.42, rot=1, **(ceil[1] if len(ceil) > 1 else {}))
    k = r.m(truss); an = math.atan2(hr - he, W); Ls = math.hypot(W, hr - he)
    for i in range(n_truss):
        z = -D + d * (i + .5) / n_truss
        for sg in (-1, 1):
            with r.at(0, 0, z): i0 = len(k.P); k.box(0, Ls, -.24, -.02, -.09, .09, .014, 'fbu', grain='x'); k.move((0, 0, 0), rotZ(-an), i0); k.move((0, hr, 0), None, i0); (sg < 0) and k.move((0, 0, 0), rotY(math.pi), i0)
            r.m(kerb).box(sg * W, sg * (W - .20), he - .62, he - .10, z - .12, z + .12, .03, 'flrtu')
        yt = he + (hr - he) * .22; xt = W * .78; k.box(-xt, xt, yt - .13, yt + .05, z - .07, z + .07, .012, 'fbtu'); k.box(-.08, .08, yt + .05, hr - .10, z - .07, z + .07, .012, 'fblr', grain='y')
        for sg in (-1, 1): k.tube([(sg * .06, yt + .10, z), (sg * W * .42, he + (hr - he) * .54, z)], .055, 6)
    for f in (.33, .66):
        for sg in (-1, 1): x = sg * W * (1 - f); y = he + (hr - he) * f; k.box(x - .06, x + .06, y - .17, y - .03, -D, D, .01, 'lru', grain='z')
    # skirting of stone, and the windows
    for sd in 'lr':
        for i, z in enumerate(wins): glassw(r, sd, z * (1 if sd == 'r' else -1), sill, ww, wh, head, (i + (sd == 'r') * 2) % 4, kerb)
    F = frame or doorcol
    with on(r, 'f'):                                                           # double doors
        m = r.m('pewdark'); hw = doorw / 2; [m.box(s * .012, s * (hw - .02), .01, door_h - .02, -.10, -.045, .004, 'flrt', grain='y') for s in (-1, 1)]; [m.box(s * (.10 + j * .30 * hw), s * (.10 + j * .30 * hw + .24 * hw), a, b, -.05, -.030, .010, 'flrtu', grain='y') for s in (-1, 1) for j in range(3) for a, b in ((.22, 1.05), (1.25, door_h - .22))]; b_ = r.m('brass'); [b_.tube([(s * .07, .95, -.045), (s * .07, .97, -.005), (s * .07, 1.27, -.005), (s * .07, 1.29, -.045)], .011, 8) for s in (-1, 1)]
        st = r.m(kerb); [st.box(s * hw, s * (hw + .20), 0, door_h, -.12, .05, .012, 'flr', grain='y') for s in (-1, 1)]; st.box(-hw - .20, hw + .20, door_h, door_h + .24, -.12, .05, .012); r.solid(-hw, hw, -.12, 0, 2.4); wreath_(r, -hw / 2, 1.62, .02, .22); wreath_(r, hw / 2, 1.62, .02, .22)
    return r
def headline(w, h, head, n=9):
    """the outline of a window's top half, left to right, from the springing up and over"""
    if head == 'flat': return [(-w / 2, h), (w / 2, h)], h
    if head == 'round': y = h - w / 2; return [(-w / 2 * math.cos(t), y + w / 2 * math.sin(t)) for t in np.linspace(0, math.pi, n * 2 - 1)], y
    y = h - w * .92; a1 = math.acos(.5 / 1.0 * 1.0) if 0 else None; R = w * 1.096; cx = R - w / 2; t1 = math.acos(cx / R); L = [(cx - R * math.cos(t), y + R * math.sin(t)) for t in np.linspace(0, t1, n)]; return L + [(-x_, y_) for x_, y_ in L[-2::-1]], y
def glassw(r, side, u, v, w, h, head, k, kerb='sandst', dep=.24, trim=True, img=None):
    with on(r, side):
        with r.at(u, v, 0):
            top, ys = headline(w, h, head); g = r.m('plaster'); st = r.m(kerb); out = [(-w / 2, 0), *([(-w / 2, ys)] if head == 'flat' else []), *top, *([(w / 2, ys)] if head == 'flat' else []), (w / 2, 0)]; out = [p for i, p in enumerate(out) if i == 0 or p != out[i - 1]]
            for (a, b), (c, d) in zip(out, out[1:]): nn = nrm(A(-(d - b), (c - a), 0)) * -1; mid = A((a + c) / 2, (b + d) / 2 - h / 2, 0); nn = nn if nn @ mid < 0 else -nn; P = [(a, b, 0), (c, d, 0), (c, d, -dep), (a, b, -dep)]; P = P if np.cross(np.subtract(P[1], P[0]), np.subtract(P[2], P[0])) @ nn > 0 else P[::-1]; st.poly(P, n=nn)
            st.box(-w / 2 - .06, w / 2 + .06, -.06, .008, -dep, .07, .010)
            if head != 'flat':                                                 # the corners above the curve
                n = len(top) // 2
                for sg in (0, 1): c = (-w / 2 if sg == 0 else w / 2, h); T = top[:n + 1] if sg == 0 else top[n:]; [g.poly([(c[0], c[1], .0008), (a, b, .0008), (e, f, .0008)] if sg == 0 else [(c[0], c[1], .0008), (a, b, .0008), (e, f, .0008)], n=(0, 0, 1)) for (a, b), (e, f) in zip(T, T[1:])]
            if trim: q = [(-w / 2, 0, 0), *([(-w / 2, ys, 0)] if head != 'flat' else []), *[(a, b, 0) for a, b in top[1:-1]], *([(w / 2, ys, 0)] if head != 'flat' else []), (w / 2, 0, 0)] if head != 'flat' else [(-w / 2, 0, 0), (-w / 2, h, 0), (w / 2, h, 0), (w / 2, 0, 0)]; st.sweep([(-.13, -.005), (-.13, .035), (-.03, .045), (.0, .02), (.0, -.005)], q, up=(0, 0, 1), flip=True)
            gl = r.m('glow:' + (img or f'viewg{k}'), (1, 1, 1)); C = [(-w / 2, 0), *[(a, b) for a, b in top], (w / 2, 0)]; gl.poly([(a, b, -dep + .01) for a, b in C][::-1], [(a / w + .5, b / h) for a, b in C][::-1], n=(0, 0, 1)); r.light('t', 0, h * .5, -dep + .10, (.52, .60, .82), .9 * w * h, size=(w * .9, h * .85), dir=(0, 0, 1)); ir = r.m('iron'); [ir.box(-w / 2, w / 2, y - .012, y + .012, -dep + .012, -dep + .03, 0, 'ftu') for y in np.arange(h / 4, h - .1, h / 4)]
            r.m('gloss', (.05, .05, .05)) if 0 else None
def pews(r, z0, z1, aisle=.80, side=.55, pitch=.95, mat='pewoak', green=True, book=True):
    green = green and not PLAIN
    w = r.w / 2 - aisle - side; n = int((z1 - z0) / pitch); m = r.m(mat); q = random.Random(7)
    for i in range(n):
        z = z1 - i * pitch
        for s in (-1, 1):
            with r.at(s * (aisle + w / 2), 0, z):
                m.box(-w / 2, w / 2, .42, .455, -.40, -.02, .006); m.box(-w / 2, w / 2, .47, .88, .0, .025, .003, 'fb', grain='x'); m.box(-w / 2, w / 2, .88, .925, -.02, .065, .010, 'fbt'); m.box(-w / 2, w / 2, .66, .685, .025, .17, .004, 'ftu'); m.box(-w / 2, w / 2, .12, .155, .12, .30, .006, 'fbtu')
                for e in (-1, 1): X = e * (w / 2); m.box(X - .025, X + .025, 0, .62, -.42, .10, .012, 'fblrt', grain='y'); m.box(X - .025, X + .025, .62, .96, -.09, .09, .014, 'fblrt', grain='y')
                r.solid(-w / 2 - .02, w / 2 + .02, -.42, .10, .95)
                if book: [r.m('card', [(.30, .02, .03), (.03, .06, .16)][q.randrange(2)]).box(X, X + .13, .685, .71 + .02 * q.random(), .04, .14, .003, 'fblrt') for X in np.arange(-w / 2 + .2, w / 2 - .2, .55) if q.random() < .55]
                if green and i % 2 == 0: r.g_ = 0; bow(r, -s * (w / 2 + .035), .84, .0, .20, (.50, .015, .025), a=-s * math.pi / 2); gg = r.m('fir'); [sprig(gg, A(-s * (w / 2 + .03), .86 - .02 * j, .0), A(-s * .25, -1, (j - 2) * .28), .20, A(-s, 0, 0), q) for j in range(5)]
def runner(r, z0, z1, w=1.15, col='carpetred', y=.008): r.face(col, [(-w / 2, y, z1), (w / 2, y, z1), (w / 2, y, z0), (-w / 2, y, z0)], 'runner', dens=.9)
def steps(r, z, n=3, rise=.15, going=.42, mat='marble', back=None, w=None, top=None):
    """the raised end; returns its height"""
    b = -r.d / 2; W = (w or r.w) / 2
    for i in range(n): f = z - i * going; e = z - (i + 1) * going if i < n - 1 else b; r.m(mat).box(-W, W, i * rise if i == 0 else i * rise, (i + 1) * rise, e if i < n - 1 else f - going, f, .008, 'ft'); r.solid(-W, W, b, f, (i + 1) * rise)
    Y = n * rise; f = z - (n - 1) * going - going; r.face(top or mat, [(-W, Y, f), (W, Y, f), (W, Y, b), (-W, Y, b)], 'chancel', dens=.9); return Y
def altar(r, z, y, w=2.3, mat='marble', cloth=True, cs=3, purple=False):
    with r.at(0, y, z):
        m = r.m(mat); m.box(-w / 2, w / 2, .88, .98, -.42, .42, .010); m.box(-w / 2 + .12, w / 2 - .12, 0, .10, -.34, .34, .010); [m.box(s * (w / 2 - .20), s * (w / 2 - .52), .10, .88, -.30, .30, .012, 'fblr', grain='y') for s in (-1, 1)]; m.box(-w / 2 + .55, w / 2 - .55, .16, .82, -.05, .05, .006, 'fb'); g = r.m('gilt'); [g.box(*z_, .05, .062, .004, 'flrtu') for z_ in ((-.035, .035, .28, .74), (-.16, .16, .54, .61))]; r.solid(-w / 2, w / 2, -.42, .42, y + 1.0, -y)
        if cloth: c = r.m('linen', (.86, .85, .80)); c.box(-w / 2 - .02, w / 2 + .02, .98, .988, -.44, .44, .002, 't'); c.grid(lambda u, v: (-w / 2 - .02 + u * (w + .04), .988 - v * .26, .448 + .010 * math.sin(u * 40) * v), 60, 3, (w, .3), flip=True); [c.grid(lambda u, v, s=s: (s * (w / 2 + .025 + .010 * math.sin(u * 20) * v), .988 - v * .52, -.44 + u * .89), 24, 5, (.9, .6), flip=s > 0) for s in (-1, 1)]; g.box(-w / 2 - .02, w / 2 + .02, .735, .755, .452, .458, 0, 'f')
        for s in (-1, 1):
            for j in range(cs): candle(r, s * (w / 2 - .22 - j * .20), .988, -.12, .30 - .06 * j, stick=True, watt=2.6)
        r.m('pages').box(-.20, .20, .99, 1.02, .02, .30, .004, 'fblrt'); r.m('img:music') if 0 else None
def cross(r, x, y, z, h=2.2, mat='pewdark', t=.12): m = r.m(mat); m.box(x - t / 2, x + t / 2, y, y + h, z, z + t * .7, .010, 'flrtu', grain='y'); m.box(x - h * .30, x - t / 2, y + h * .66, y + h * .66 + t, z, z + t * .7, .010, 'fltu'); m.box(x + t / 2, x + h * .30, y + h * .66, y + h * .66 + t, z, z + t * .7, .010, 'frtu')
def flowerpot(r, x, y, z, k=1.):
    q = r.r
    with r.at(x, y, z, q.random() * 6, k):
        r.m('gilt').lathe([(.07, 0), (.095, .15), (.10, .155), (.09, .155), (.07, .13), (0, .13)], 20)
        for i in range(13): a = i * 2.4; e = .04 + .012 * i; c = A(math.cos(a) * e, .20 + .16 * (1 - i / 15), math.sin(a) * e); [leaf_(r.m('leaf', (.55, .012, .02) if i % 5 else (.05, .16, .04)), c, nrm(A(math.cos(b), .35 * q.uniform(-1, 1) + .10, math.sin(b))), .085) for b in np.arange(6) * 1.047 + q.random()]; r.m('gilt').ball(c + A(0, .012, 0), .012, 6)
        for i in range(9): a = i * .7; leaf_(r.m('leaf', (.04, .13, .03)), A(math.cos(a) * .05, .17, math.sin(a) * .05), nrm(A(math.cos(a), .05, math.sin(a))), .16)
def leaf_(g, c, d, L):
    s = nrm(np.cross(d, [0, 1, 0])) * L * .26; t = c + d * L + A(0, -L * .22, 0); m = c + d * L * .5 + A(0, L * .05, 0); n = nrm(np.cross(s, d)); n = n if n[1] > 0 else -n
    for sg in (1, -1): P = [c, m + s, t, m - s]; g.add(P, n * sg, [(0, 0), (.5, .2), (1, 0), (.5, -.2)], [[0, 1, 2], [0, 2, 3]] if (np.cross(P[1] - P[0], P[2] - P[0]) @ (n * sg)) > 0 else [[0, 2, 1], [0, 3, 2]])
def globe(r, x, z, y, w=70, R=.17):
    r.m('brass').tube([(x, y + R, z), (x, min(r.h, y + 6), z)], .008, 6); r.m('brass').lathe([(.03, y + R + .10), (.07, y + R + .02), (.07, y + R - .02)][::-1], 16, (x, 0, z)); r.m('glow:bulb', (.34, .27, .18)).ball((x, y, z), R, 22); r.light('l', x, y, z, (1, .74, .46), w, R)
def ringlight(r, x, z, y, w=80, R=.55, n=8):
    g = r.m('brass'); g.tube([(x + math.cos(t) * R, y, z + math.sin(t) * R) for t in np.linspace(0, 6.283, 41)], .022, 8, cap=False); [g.tube([(x + math.cos(t) * R, y, z + math.sin(t) * R), (x, y + .75, z)], .006, 5) for t in np.arange(4) * 1.571]; g.tube([(x, y + .75, z), (x, min(r.h, y + 7), z)], .009, 6)
    for i in range(n): t = i / n * 6.283 + .2; c = (x + math.cos(t) * R, y, z + math.sin(t) * R); r.m('wax', (.8, .74, .6)).lathe([(.018, .02), (.018, .13), (0, .13)], 10, c); r.m('brass').lathe([(.012, 0), (.034, .018), (.034, .026), (0, .026)], 12, c); r.m('glow:bulb', (1, .74, .42)).ball((c[0], c[1] + .165, c[2]), .022, 10, sq=(1, 1.7, 1))
    [r.light('l', x + math.cos(t) * R, y + .17, z + math.sin(t) * R, (1, .70, .40), w / 4, .10) for t in np.arange(4) * 1.571 + .5]
def votives(r, x, z, a=0):
    """rows of wee candles in glasses"""
    with r.at(x, 0, z, a):
        k = r.m('iron'); [k.tube([(sx * .62, 0, .30 - 0), (sx * .62, .72, .30), (sx * .62, 1.12, -.18), (sx * .62, 0, -.18)], .014, 7) for sx in (-1, 1)]; q = random.Random(5)
        for j in range(4):
            y, zz = .74 + j * .12, .26 - j * .13; k.box(-.64, .64, y - .012, y, zz - .055, zz + .055, .003)
            for i in range(9):
                X = -.56 + i * .14; lit = (i * 5 + j * 3) % 7 not in (1, 4); col = (.55, .03, .02) if (i + j) % 3 else (.62, .50, .34); r.m('wine', col).lathe([(0, 0), (.026, 0), (.031, .055), (.029, .055), (.025, .008), (0, .008)], 12, (X, y, zz)); r.m('wax').lathe([(.024, .008), (.027, .036), (0, .036)], 10, (X, y, zz))
                if lit: r.flames.append((*r.w2((X, y + .040, zz)), .030))
                else: r.meta.setdefault('cups', []).append([round(float(v), 3) for v in r.w2((X, y + .02, zz))])
        [r.light('t', X, 1.12, .16, (1, .52, .20), 6, .16) for X in (-.35, .35)]; k.box(-.10, .10, .50, .66, .30, .42, .004); r.solid(-.68, .68, -.25, .36, 1.0)
def crib(r, x, y, z, a=0, k=1.):
    """the stable, made by the children"""
    with r.at(x, y, z, a, k):
        w = r.m('pine', (.62, .50, .38)); [w.box(-1.1 + i * .22, -1.1 + (i + 1) * .22 - .006, 0, 1.22 + .30 * (1 - abs(i - 4.5) / 5), -.62, -.59, .004, 'flrt', grain='y') for i in range(10)]; [w.box(s * 1.10, s * 1.04, 0, 1.18, zz - .035, zz + .035, .006, 'fblr', grain='y') for s in (-1, 1) for zz in (-.55, .52)]; [w.box(s * 1.10, s * 1.07, yy, yy + .16, -.55, .52, .004, 'lrtu', grain='z') for s in (-1, 1) for yy in (.1, .34)]; an = .32
        for s in (-1, 1): i0 = len(w.P); [w.box(0, 1.34, -.02, .012, -.70 + j * .23, -.70 + (j + 1) * .23 - .006, .003, grain='x') for j in range(6)]; w.move((0, 0, 0), rotZ(-an), i0); w.move((0, 1.62, 0), None, i0); (s < 0) and w.move((0, 0, 0), rotY(math.pi), i0)
        h = r.m('shag', (.72, .52, .20)); h.box(-1.02, 1.02, 0, .05, -.58, .62, .02, 'flrt'); q = random.Random(6); [r.m('pine', (.95, .72, .34)).tube([A(X, .055, Z), A(X, .06, Z) + A(math.cos(t), .12, math.sin(t)) * .12], .0028, 3, cap=False) for X, Z, t in ((q.uniform(-.98, .98), q.uniform(-.5, .66), q.uniform(0, 6.3)) for _ in range(170))]
        w.box(-.22, .22, .16, .30, .02, .28, .008); [w.tube([(sx * .20, .05, .15 - s * .13), (sx * .20, .30, .15 + s * .13)], .014, 6) for sx in (-1, 1) for s in (-1, 1)]; h.ball((0, .30, .15), .20, 14, sq=(1, .35, .58)); r.m('linen', (.86, .84, .78)).ball((-.02, .355, .15), .12, 14, sq=(1, .42, .5)); r.m('wax', (.62, .40, .28)).ball((.11, .375, .15), .042, 12)
        W_ = (.55, .36, .24); robed(r, -.42, .05, .02, .62, (.05, .13, .42), .9, (.62, .66, .74), W_); robed(r, .42, .05, -.02, .74, (.24, .13, .06), -.9, (.42, .30, .16), W_); robed(r, -.80, .05, .38, .72, (.30, .30, .26), 1.3, (.55, .45, .30), W_); robed(r, .78, .05, .42, .74, (.36, .02, .20), -1.2, None, (.28, .16, .10)); robed(r, 1.18, .0, .82, .76, (.05, .22, .14), -1.5, None, W_); robed(r, .72, .0, .98, .74, (.62, .40, .06), -1.9, None, (.40, .25, .16)); g = r.m('gilt')
        for X, Z, Y in ((.78, .42, .74), (1.18, .82, .76), (.72, .98, .74)): g.lathe([(.060 * .74, 0), (.066 * .74, .05), (.060 * .74, .05), (.054 * .74, .004)], 12, (X, Y * .965 + (.05 if Z < .5 else 0), Z))
        s_ = r.m('fleece', (.82, .78, .68)); [(s_.ball((X, .17, Z), .125, 14, sq=(1.35, 1, .85)), r.m('rubber', (.05, .04, .035)).ball((X + sg * .17, .24, Z + .03), .052, 10, sq=(1.2, 1, .8)), [r.m('rubber', (.05, .04, .035)).tube([(X + dx, .10, Z + dz), (X + dx, .0, Z + dz)], .013, 6) for dx in (-.09, .09) for dz in (-.05, .05)]) for X, Z, sg in ((-.62, .92, 1), (-1.05, .72, 1))]
        r.light('t', 0, 1.18, .12, (1, .66, .30), 9, .08); r.m('glow:bulb', (1, .7, .35)).ball((0, 1.24, .05), .03, 10); gg = r.m('gilt'); O = [((.15 if j % 2 == 0 else .055) * math.sin(j * math.pi / 8), (.15 if j % 2 == 0 else .055) * math.cos(j * math.pi / 8)) for j in range(16)]; [gg.poly([(0, 1.84, .72), (O[(j + 1) % 16][0], 1.84 + O[(j + 1) % 16][1], .70), (O[j][0], 1.84 + O[j][1], .70)], None) for j in range(16)]; r.pt(0, 1.84, .76, 0, 2.4); r.solid(-1.1, 1.1, -.62, .55, y + 1.4, -y)
if PLAIN: crib = lambda *a, **k: None
def lectern(r, x, y, z, a=0, eagle=False):
    with r.at(x, y, z, a): m = r.m('pewoak'); m.box(-.24, .24, 0, .06, -.20, .20, .010); m.box(-.05, .05, .06, 1.02, -.05, .05, .010, 'fblr', grain='y'); i0 = len(m.P); m.box(-.27, .27, -.018, .018, -.20, .20, .006); m.move((0, 1.12, 0), rotX(.42), i0); p = r.m('pages'); i0 = len(p.P); p.box(-.20, .20, .018, .045, -.14, .14, .003, 'fblrt'); p.move((0, 1.12, 0), rotX(.42), i0); r.solid(-.25, .25, -.2, .2, y + 1.1, -y)
def organ(r, x, y, z, w=3.0, a=0, h=3.6):
    """a wee pipe organ"""
    with r.at(x, y, z, a):
        m = r.m('pewdark'); m.box(-w / 2, w / 2, 0, 1.05, 0, .62, .010, 'flrt', grain='y'); [m.box(-w / 2 + .06 + i * (w - .12) / 5, -w / 2 + (i + 1) * (w - .12) / 5, .14, .92, .62, .636, .010, 'flrtu', grain='y') for i in range(5)]; m.box(-.78, .78, .70, .80, .62, .92, .008); r.m('pages', (1.2, 1.2, 1.15)).box(-.62, .62, .80, .815, .72, .90, .001, 'ft'); [r.m('gloss', (.015, .015, .015)).box(-.60 + i * .024, -.60 + i * .024 + .012, .815, .826, .72, .82, .001, 'flrt') for i in range(50) if i % 7 not in (2, 6)]
        T = 5; tw = w / T; s = r.m('silver', (.80, .79, .74))
        for t in range(T):
            cx = -w / 2 + (t + .5) * tw; H_ = h * (.74 if t % 2 else 1.) * (1 if t == 2 else .90); [m.box(cx + e * tw / 2 - .035, cx + e * tw / 2 + .035, 1.05, h * .98 if t in (1, 2, 3) else H_, .06, .40, .008, 'flr', grain='y') for e in (-1, 1)]; m.box(cx - tw / 2, cx + tw / 2, H_ - .02, H_ + .10, .02, .46, .012); n = 5 + 2 * (t % 2); m.box(cx - tw / 2 + .03, cx + tw / 2 - .03, 1.05, H_, .03, .05, 0, 'f', grain='y')
            for i in range(n):
                e = abs(i - (n - 1) / 2) / ((n - 1) / 2); X = cx + (i - (n - 1) / 2) * (tw - .10) / n; R = (tw - .12) / n / 2; L = (H_ - 1.25) * (1 - .26 * e if t % 2 == 0 else .72 + .24 * e); s.lathe([(.012, 1.06), (R, 1.30), (R, 1.12 + L), (R * .9, 1.12 + L), (0, 1.12 + L - .05)], 14, (X, 0, .24 + .05 * (1 - e))); r.m('soot').box(X - R * .55, X + R * .55, 1.36, 1.36 + R * .8, .24 + .05 * (1 - e) + R * .82, .24 + .05 * (1 - e) + R * 1.0, 0, 'f')
        m.box(-.62, .62, .46, .51, 1.05, 1.36, .010); [m.box(e * .56, e * .50, 0, .46, 1.08, 1.33, .006, 'fblr', grain='y') for e in (-1, 1)]; r.solid(-w / 2, w / 2, 0, .9, y + h, -y)
def pulpit(r, x, y, z, a=0, mat='pewdark'):
    with r.at(x, y, z, a):
        m = r.m(mat); n = 6; R = .58; O = [(R * math.cos(t + .52), R * math.sin(t + .52)) for t in np.arange(n) * 6.283 / n]
        for i in range(n):
            (a0, b0), (a1, b1) = O[i], O[(i + 1) % n]; mx, mz = (a0 + a1) / 2, (b0 + b1) / 2; an = math.atan2(mx, mz); L = math.hypot(a1 - a0, b1 - b0)
            if mz < -.45: continue
            with r.at(mx, .85, mz, an): m.box(-L / 2, L / 2, 0, 1.02, -.03, 0, .003, 'fbt', grain='y'); [m.box(*q_, 0, .022, .005, 'flrtu', grain='y') for q_ in ((-L / 2, -L / 2 + .07, 0, 1.02), (L / 2 - .07, L / 2, 0, 1.02))]; [m.box(-L / 2 + .07, L / 2 - .07, u, v, 0, .022, .005, 'ftu') for u, v in ((0, .10), (.90, 1.02))]; m.box(-L / 2 - .03, L / 2 + .03, 1.02, 1.07, -.06, .09, .010)
        m.lathe([(.20, 0), (.22, .05), (.12, .12), (.11, .60), (.30, .82), (.56, .86)], 24); r.m('velvet', (.32, .02, .03)).box(-.24, .24, 1.93, 1.965, .34, .62, .010); r.solid(-.55, .55, -.5, .5, y + 1.9, -y)
def statue(r, x, y, z, a=0, h=1.35, col=(.08, .20, .52)): r.m('marble').box(x - .24, x + .24, y, y + .95, z - .20, z + .20, .015); robed(r, x, y + .95, z, h * .85, (.78, .77, .72), a, col, (.60, .42, .32)); [candle(r, x + s * .33, y, z + .05, .30, col=(.8, .76, .66), stick=True) for s in (-1, 1)] if 0 else None; r.solid(x - .24, x + .24, z - .2, z + .2, 2)
def beads(r, wall_z, x0, x1, y): pass
C_ = [['Choir', 0, 0, 0, '', 0, 0]]
def choir(r, x, z, y, a=-.75, n=5): return [['Choir', x + i * .62, z - (i % 2) * .55, a, '', 0, y] for i in range(n)]
@room
def rchurch():
    """St Mary's"""
    r = nave('rchurch', 'St Mary’s RC Church', 9.8, 17.4, 4.7, 7.5, 31, ('plaster', {'tint': (1.0, .95, .84)}), 'chapelfl', ('ply', {'tint': (.62, .46, .32)}), [-4.6, -1.7, 1.2, 4.1], (1.5, 1.0, 2.75, 'round'), dado=(1.15, 'churchbrick'), kerb='sandst', n_truss=5); b = -r.d / 2
    Y = steps(r, -4.3, 3, .15, .42, 'marble'); runner(r, -4.3, 7.9); runner(r, b + 2.2, -5.62, 1.15, y=Y + .008); [r.m('carpetred').box(-.575, .575, (i + 1) * .15, (i + 1) * .15 + .006, -4.3 - (i + 1) * .42, -4.3 - i * .42 + .004, .001, 'ft') for i in range(3)]; pews(r, -3.0, 5.7)
    # the arch round the sanctuary wall, the cross, the tabernacle
    st = r.m('sandst'); P = [(-2.3, Y, b)] + [(-2.3 * math.cos(t), Y + 3.4 + 2.3 * math.sin(t), b) for t in np.linspace(0, math.pi, 23)] + [(2.3, Y, b)]; st.sweep([(-.34, 0), (-.34, .10), (-.06, .16), (0, .10), (0, 0)], P, up=(0, 0, 1), flip=True); g = r.m('churchbrick'); [g.poly([(0, Y + 2, b + .012), (a[0], a[1], b + .012), (c[0], c[1], b + .012)][::-1], n=(0, 0, 1)) for a, c in zip(P, P[1:] + P[:1])]; cross(r, 0, Y + 2.05, b + .03, 2.7, t=.17)
    m = r.m('marble'); m.box(-.55, .55, Y, Y + 1.0, b + .02, b + .62, .012); g = r.m('gilt'); g.box(-.26, .26, Y + 1.0, Y + 1.58, b + .10, b + .52, .012); g.lathe([(.30, 0), (.27, .05), (.10, .20), (0, .22)], 24, (0, Y + 1.58, b + .31)); [g.box(s * .02, s * .22, Y + 1.06, Y + 1.50, b + .52, b + .54, .010, 'flrtu') for s in (-1, 1)]; r.solid(-.55, .55, b, b + .62, 2.2)
    altar(r, -6.55, Y); [candle(r, s * 1.62, Y, -6.45, 1.0, col=(.8, .76, .64), watt=3) or r.m('brass').lathe([(.13, 0), (.13, .02), (.03, .05), (.022, .9), (.05, .96), (0, .96)], 16, (s * 1.62, Y, -6.45)) for s in ()]; flowerpot(r, -1.55, Y, -6.0, 1.7); flowerpot(r, 1.55, Y, -6.0, 1.7); [flowerpot(r, x_, Y + 1.0 * 0, b + .55, 1.5) for x_ in (-1.0, 1.0)]; lectern(r, -2.55, Y, -5.85, .25)
    r.m('brass').tube([(1.35, Y + 3.0, b + .75), (1.35, r.h - 1.4, b + .75)], .005, 5); r.m('wine', (.6, .03, .02)).lathe([(0, 0), (.05, .02), (.075, .12), (.06, .20), (.055, .20), (.07, .12), (0, .03)], 16, (1.35, Y + 2.62, b + .75)); r.flames.append((1.35, Y + 2.70, b + .75, .06)); r.light('t', 1.35, Y + 2.75, b + .75, (1, .30, .12), 3, .05); statue(r, -3.75, Y, b + .75, .3); flowerpot(r, -3.35, Y, b + 1.0, 1.4)
    crib(r, -3.45, 0, -2.0 - 1.35, .62, .92) if 0 else crib(r, -3.25, Y, -6.35, .55, .86); tree(r, 3.75, -7.35 + .2, 3.7, 1.02, 'skirt') if 0 else None
    with r.at(0, Y, 0): tree(r, 3.65, -7.45, 3.6, 1.0, 'skirt'); under(r, 3.65, -7.45, 3, 12)
    votives(r, -4.15, 6.75, math.pi / 2); st.lathe([(.30, 0), (.32, .06), (.16, .16), (.14, .62), (.36, .84), (.38, .98), (.33, .98), (.28, .88), (0, .84)], 26, (3.9, 0, 7.2)); r.m('ice', (.06, .10, .12)).lathe([(.32, .93), (0, .93)], 24, (3.9, 0, 7.2)); r.solid(3.55, 4.25, 6.85, 7.55, .98); quad(r, 'img:hymns', -4.05, -3.55, 2.0, 2.75, -9) if 0 else picture(r, 'r', -3.15, 2.3, .52, .78, 'hymns', 'wood')
    for z in (4.9, 1.0, -2.6): [globe(r, s * 2.4, z, 3.65, 120) for s in (-1, 1)]
    r.light('l', 0, 5.4, -4.9, (1, .76, .50), 260, .08, spot=1.25, dir=(0, -.62, -.70)); r.light('l', 2.6, 5.2, -4.6, (1, .76, .50), 120, .08, spot=1.0, dir=(.25, -.75, -.5)); r.light('l', 0, 3.9, 7.6, (1, .72, .44), 60, .1)
    bunting(r, (-4.8, 4.5, -4.2), (4.8, 4.5, -4.2), 0) if 0 else None; r.meta['folk'] = choir(r, 1.75, -5.95, Y) + [['Bernadette', -1.75, 7.0, 2.4, '', 0]]; r.meta['act'] = [['candle', -3.3, 6.75, 1.4]]; r.meta['spawn'] = [0, 7.6, math.pi]; r.meta['gift'] = [2.15, -7.55, Y]; r.meta['want'] = .26; r.meta['eye'] = (0, 2.2, 1.0); return r
@room
def rjoseph():
    """St Joseph's, Faifley"""
    r = nave('rjoseph', 'St Joseph’s RC Church', 12.4, 13.6, 3.5, 5.6, 32, ('whitebrick', {'tint': (1.0, .96, .88)}), 'parquet', ('ply', {'tint': (.80, .62, .44)}), [-3.6, -1.2, 1.2, 3.6], (.70, .62, 2.35, 'flat'), truss='pewoak', kerb='pewoak', n_truss=4, doorw=1.6); b = -r.d / 2
    Y = steps(r, -3.1, 2, .16, .5, 'pewoak'); pews(r, -1.9, 4.2, 1.0, .75, 1.0); runner(r, -3.1, 6.1, 1.5, 'carpetblue'); altar(r, -4.75, Y, 2.5); m = r.m('slatwood'); [m.box(x_ - .11, x_ + .11, Y, 4.6, b, b + .05 + .03 * (i % 2), .008, 'flrt', grain='y') for i, x_ in enumerate(np.arange(-2.53, 2.6, .23))]; cross(r, 0, Y + 1.55, b + .09, 2.4, 'gilt', .10)
    lectern(r, -2.45, Y, -4.3, .3); [flowerpot(r, x_, Y, -4.3, 1.5) for x_ in (-1.6, 1.6)]; crib(r, -4.35, Y, -5.0, .55, .85); r.at
    with r.at(0, Y, 0): tree(r, 4.55, -5.6, 2.9, .90, 'bucket'); under(r, 4.55, -5.6, 3, 13)
    g = r.m('gilt'); m = r.m('pewoak'); m.box(2.35, 2.95, Y, Y + 1.0, b + .1, b + .6, .01); g.box(2.44, 2.86, Y + 1.0, Y + 1.45, b + .16, b + .54, .012); r.solid(2.35, 2.95, b, b + .6, 1.6); statue(r, -5.35, Y, b + .8, .5, 1.25, (.22, .12, .06)); votives(r, 5.35, 4.9, -math.pi / 2); picture(r, 'l', 2.4 * 0 + .0, 2.0, .52, .78, 'hymns', 'wood')
    st = r.m('sandst'); st.lathe([(.28, 0), (.30, .05), (.20, .10), (.20, .80), (.36, .86), (.36, .96), (.31, .96), (.26, .88), (0, .86)], 24, (-4.9, 0, 5.3)); r.solid(-5.25, -4.55, 4.95, 5.65, .96)
    for z in (4.0, .6, -2.4): [globe(r, s * 2.9, z, 2.95, 95, .20) for s in (-1, 1)]
    r.light('l', 0, 4.6, -3.4, (1, .78, .54), 200, .08, spot=1.3, dir=(0, -.6, -.7)); r.meta['folk'] = [['Father Mick', .9, 1.0 - 1.9, .2, '', 0, 0], ['Rosa', -1.55, 5.4, 2.4, '', 0], ['Wee Anthony', -3.2, -2.35, -2.6, '', 0]]; r.meta['act'] = [['candle', 4.5, 4.9, 1.4]]; r.meta['spawn'] = [0, 5.75, math.pi]; r.meta['want'] = .27; r.meta['eye'] = (0, 2.0, .8); return r
@room
def rkirk():
    """Faifley Parish Church"""
    r = nave('rkirk', 'Faifley Parish Church', 11.6, 13.8, 3.9, 6.6, 33, ('plaster', {'tint': (.96, .96, .94)}), 'oakfloor', ('pine', {'tint': (.78, .62, .46)}), [-3.4, 0, 3.4], (.9, 1.35, 2.35, 'flat'), truss='pewoak', kerb='pewoak', n_truss=4, doorw=1.6); b = -r.d / 2
    Y = steps(r, -3.3, 2, .16, .5, 'pewoak'); pews(r, -2.1, 4.3, .95, .7, .98); runner(r, -3.3, 6.2, 1.4, 'carpetblue'); g = r.m('churchbrick'); r.face('churchbrick', [(-2.6, Y, b + .06), (2.6, Y, b + .06), (2.6, 5.0, b + .06), (-2.6, 5.0, b + .06)], 'reredos', dens=.7); [r.m('churchbrick').box(s * 2.6, s * 2.58, Y, 5.0, b, b + .06, 0, 'r' if s > 0 else 'l') for s in (-1, 1)]; cross(r, 0, Y + 1.5, b + .08, 2.8, 'pewoak', .18)
    table(r, 0, -4.75, 2.1, .8, .92 + Y, 'pewoak', 'square', t=.06); c = r.m('linen', (.86, .85, .80)); c.box(-.45, .45, Y + .92, Y + .926, -5.16, -4.34, .001, 'fblrt'); [candle(r, x_, Y + .926, -4.75, .24, stick=True, watt=2.4) for x_ in (-.75, -.55, .55, .75)]; r.m('pages').box(-.2, .2, Y + .926, Y + .96, -4.78, -4.5, .004, 'fblrt'); pulpit(r, -2.75, Y, -4.75, .25, 'pewoak'); organ(r, 4.1, Y, -6.6, 2.6, -.0, 3.0); st = r.m('sandst'); st.lathe([(.26, 0), (.28, .06), (.13, .14), (.12, .60), (.33, .84), (.35, .96), (.30, .96), (.25, .87), (0, .84)], 24, (2.1, Y, -4.1)); r.solid(1.75, 2.45, -4.45, -3.75, Y + .96)
    [flowerpot(r, x_, Y, -4.05, 1.5) for x_ in (-1.35, 1.35)]; tree(r, -4.65, -2.0, 3.0, .85, 'bucket') if 0 else None
    with r.at(0, Y, 0): tree(r, -4.65, -5.6, 3.0, .92, 'bucket'); under(r, -4.65, -5.6, 3, 14)
    quad(r, 'img:banner', 2.55 + .35, 3.55 + .35, 1.35 + Y, 3.35 + Y, b + .02) if 0 else [picture(r, s, u, 2.35, .85, 1.7, 'banner', 'wood') for s, u in (('l', 1.7), ('r', 1.7))]; picture(r, 'r', -1.7, 2.1, .52, .78, 'hymns', 'wood')
    for z in (4.0, .6, -2.4): [globe(r, s * 2.7, z, 3.2, 100, .19) for s in (-1, 1)]
    r.light('l', 0, 5.0, -3.6, (1, .80, .56), 210, .08, spot=1.3, dir=(0, -.6, -.7)); r.meta['folk'] = [['The minister', 1.05, -1.55 - 1.2, .2, '', 0, 0], ['Netta', 1.5, 5.6, -2.5, '', 0], ['The organist', 4.1, -5.15, math.pi, '', 0, Y]]; r.meta['act'] = [['organ', 3.3, -4.6, 1.5]]; r.meta['spawn'] = [0, 5.85, math.pi]; r.meta['want'] = .27; r.meta['eye'] = (0, 2.1, .8); return r
@room
def rtrinity():
    """Duntocher Trinity Parish Church"""
    r = nave('rtrinity', 'Duntocher Trinity Church', 9.8, 16.4, 4.4, 7.8, 34, ('limewash', {'tint': (1.0, .96, .86)}), 'darkboards', ('darkwood', {'tint': (1.9, 1.75, 1.6)}), [-4.2, -1.4, 1.4, 4.2], (1.35, 1.05, 2.8, 'point'), dado=(1.25, 'panel'), kerb='sandst', n_truss=5); b = -r.d / 2
    Y = steps(r, -4.2, 3, .15, .40, 'sandst', top='flags'); runner(r, -4.2, 7.4); pews(r, -3.0, 5.4, mat='pewdark'); organ(r, 0, Y, b + .02, 3.6, 0, 4.4); table(r, 0, -5.95, 2.0, .75, .92 + Y, 'pewdark', 'turned', t=.05); c = r.m('velvet', (.30, .02, .035)); c.box(-.5, .5, Y + .92, Y + .928, -6.34, -5.56, .001, 'fblrt'); c.box(-.5, .5, Y + .55, Y + .925, -5.565, -5.555, 0, 'f'); g = r.m('gilt'); cross(r, 0, Y + .928, -5.98, .55, 'gilt', .05); [candle(r, x_, Y + .92, -5.95, .26, stick=True, watt=2.6) for x_ in (-.78, .78)]; pulpit(r, -3.05, Y, -5.65, .35, 'pewdark'); lectern(r, 2.45, Y, -5.6, -.25)
    st = r.m('sandst'); st.lathe([(.30, 0), (.32, .08), (.15, .16), (.14, .60), (.36, .84), (.38, .99), (.32, .99), (.27, .88), (0, .85)], 8, (3.2, Y, -5.2), smooth=False); r.solid(2.85, 3.55, -5.55, -4.85, Y + 1.0); [flowerpot(r, x_, Y, -5.35, 1.5) for x_ in (-1.35, 1.35)]
    with r.at(0, Y, 0): tree(r, 3.7, -7.05, 3.5, .95, 'skirt'); under(r, 3.7, -7.05, 3, 15)
    [picture(r, s, u, 2.6, .85, 1.7, 'banner', 'wood') for s, u in (('l', 2.8),)]; picture(r, 'r', -2.8, 2.35, .52, .78, 'hymns', 'wood')
    for z in (4.3, .2, -3.4): ringlight(r, 0, z, 3.75, 210)
    r.light('l', 0, 5.2, -4.4, (1, .76, .50), 230, .08, spot=1.25, dir=(0, -.62, -.7)); r.meta['folk'] = [['The minister', -1.3, -3.55, .3, '', 0, 0], ['Ina', 1.55, 6.7, -2.4, '', 0], ['Murdo', -1.9, 1.98 + 0, 3.14, 'sit', .47]]; r.meta['act'] = [['organ', .0, -6.6, 1.5]]; r.meta['spawn'] = [0, 7.05, math.pi]; r.meta['want'] = .24; r.meta['eye'] = (0, 2.2, .8); return r
