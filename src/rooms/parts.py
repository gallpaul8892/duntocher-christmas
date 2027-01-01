"""Fittings and Christmas things, built from kit.py."""
from kit import *
SIDE = dict(b=lambda r: (A(0, 0, -r.d / 2), 0), f=lambda r: (A(0, 0, r.d / 2), math.pi), l=lambda r: (A(-r.w / 2, 0, 0), math.pi / 2), r=lambda r: (A(r.w / 2, 0, 0), -math.pi / 2))
WLEN = dict(b=lambda r: r.w, f=lambda r: r.w, l=lambda r: r.d, r=lambda r: r.d)
def on(r, side): p, a = SIDE[side](r); return r.at(*p, a)                      # x runs along the wall (to the right as you face it), z comes out into the room
def plane(r, mats, u0, u1, v0, v1, z=0, holes=(), chart=None, dens=1.):
    """an upright sheet with rectangular openings; mats = [(from height, paint, options)]"""
    lv = [m[0] for m in mats] + [1e9]; us = sorted({u0, u1, *[min(max(c, u0), u1) for h in holes for c in h[:2]]}); vs = sorted({v0, v1, *[min(max(c, v0), v1) for h in holes for c in h[2:4]], *[c for c in lv if v0 < c < v1]}); chart = chart or ('p', r.id, len(r.flat))
    for a, b in zip(vs, vs[1:]):
        m = (a + b) / 2; mt = [q for q in mats if q[0] <= m][-1]; run = None
        for c, d in zip(us, us[1:]):
            k = (c + d) / 2; hole = any(h[0] < k < h[1] and h[2] < m < h[3] for h in holes)
            if hole:
                if run: r.face(mt[1], [(run[0], a, z), (run[1], a, z), (run[1], b, z), (run[0], b, z)], chart, dens=dens, **(mt[2] if len(mt) > 2 else {}))
                run = None
            else: run = [run[0], d] if run else [c, d]
        if run: r.face(mt[1], [(run[0], a, z), (run[1], a, z), (run[1], b, z), (run[0], b, z)], chart, dens=dens, **(mt[2] if len(mt) > 2 else {}))
SKIRT = [(0, 0), (.022, 0), (.022, .115), (.016, .125), (.016, .140), (.006, .150), (0, .150)]
RAIL = [(0, 0), (.012, .002), (.026, .018), (.026, .030), (.034, .038), (.030, .052), (.012, .058), (0, .060)]
CORN = [(0, -.16), (.012, -.158), (.014, -.135), (.035, -.115), (.050, -.075), (.085, -.045), (.092, -.022), (.115, -.018), (.120, 0)]
COVE = [(0, -.10), (.006, -.10), (.020, -.055), (.055, -.020), (.10, -.006), (.10, 0)]
def shell(r, walls, floor, ceil, skirt='gloss', skc=(.80, .79, .75), corn='gloss', holes={}, breast=None, dado=None, rail=None, cove=CORN, fk=1., frot=0, ck=1., wd=1., skh=1.):
    """floor, ceiling, four walls with their openings, skirting and cornice"""
    w, d, h = r.w / 2, r.d / 2, r.h; r.face(floor, [(-w, 0, d), (w, 0, d), (w, 0, -d), (-w, 0, -d)], 'floor', dens=1.5, k=fk, rot=frot); r.face(ceil, [(-w, h, -d), (w, h, -d), (w, h, d), (-w, h, d)], 'ceil', dens=.55, k=ck); H = {k: list(v) for k, v in holes.items()}
    if breast: H.setdefault('b', []).append((breast['x'] - breast['w'] / 2, breast['x'] + breast['w'] / 2, 0, h))
    for sd in 'blrf':
        L = WLEN[sd](r) / 2; mats = [(0, dado[1], dado[2] if len(dado) > 2 else {}), (dado[0], *walls)] if dado else [(0, *walls)]
        with on(r, sd): plane(r, mats, -L, L, 0, h, 0, H.get(sd, []), 'wall' + sd, wd)
    # mouldings go round the room and round the chimney breast, stopping at doors
    B = breast; ring = [(-w, 0, d), (-w, 0, -d)] + ([(B['x'] - B['w'] / 2, 0, -d), (B['x'] - B['w'] / 2, 0, -d + B['p']), (B['x'] + B['w'] / 2, 0, -d + B['p']), (B['x'] + B['w'] / 2, 0, -d)] if B else []) + [(w, 0, -d), (w, 0, d)]
    if cove: r.m(corn, skc if corn == 'gloss' else (1, 1, 1)).sweep(cove, [(x, h, z) for x, y, z in ring], closed=True)
    def runs(y0, y1):                                                          # the ring, cut where something stands in the way
        out, cur = [], []; R = ring + ring[:1]
        for a, b in zip(R, R[1:]):
            a, b = A(*a), A(*b); u = nrm(b - a); L = np.linalg.norm(b - a); cuts = []
            for sd, hs in H.items():
                p, ang = SIDE[sd](r); e = rotY(ang) @ A(1, 0, 0); n = rotY(ang) @ A(0, 0, 1)
                for q in hs:
                    if B and sd == 'b' and abs(q[0] - (B['x'] - B['w'] / 2)) < 1e-6: continue
                    if q[2] < y1 and q[3] > y0 and abs((a - p) @ n) < .01 and abs((b - p) @ n) < .01: c = sorted(((p + e * v - a) @ u) for v in q[:2]); cuts.append((max(0, c[0] - q[4] if len(q) > 4 else c[0]), min(L, c[1] + q[4] if len(q) > 4 else c[1])))
            if B and abs(a[2] - (-d + B['p'])) < .01 and abs(b[2] - a[2]) < .01 and B.get('gap'): m = L / 2; cuts.append((m - B['gap'] / 2, m + B['gap'] / 2)) if y0 < B.get('gh', 1.6) else None
            t = 0; cur = cur or [a]
            for c0, c1 in sorted(cuts):
                if c0 > t + .01: cur.append(a + u * c0)
                if len(cur) > 1: out.append(cur)
                cur = [a + u * c1]; t = c1
            cur.append(b)
        if len(cur) > 1: out.append(cur)
        return [[p for i, p in enumerate(q) if i == 0 or np.linalg.norm(p - q[i - 1]) > .005] for q in out]
    if skirt: [r.m(skirt, skc).sweep([(a, b * skh) for a, b in SKIRT], q) for q in runs(0, .15 * skh) if len(q) > 1]
    if dado: [r.m(skirt or 'gloss', skc).sweep([(a, b + dado[0] - .03) for a, b in RAIL], q) for q in runs(dado[0] - .03, dado[0] + .03) if len(q) > 1]
    if rail: [r.m(skirt or 'gloss', skc).sweep([(a, b + rail) for a, b in RAIL], q) for q in runs(rail, rail + .06) if len(q) > 1]
def hole(u, w, v0, v1, gap=.09): return (u - w / 2, u + w / 2, v0, v1, gap)
def door(r, side, u, w=.86, h=2.04, col=(.78, .77, .73), kind=4, mat='gloss', wreath=True, frame=(.80, .79, .75), glass=False):
    with on(r, side):
        with r.at(u, 0, 0):
            g = r.m(mat if mat == 'gloss' else mat, frame if mat == 'gloss' else (1, 1, 1)); P = [(0, 0), (0, .022), (.012, .030), (.075, .030), (.085, .018), (.085, 0)]; e = .085
            for sg in (-1, 1): g.box(sg * (w / 2 + .005), sg * (w / 2 + .09), 0, h + .005, -.005, .028, .006, 'flrt', grain='y')
            g.box(-w / 2 - .09, w / 2 + .09, h + .005, h + .09, -.005, .028, .006); g.box(-w / 2 - .005, w / 2 + .005, h - .0, h + .01, -.12, 0, .001); [g.box(sg * w / 2, sg * (w / 2 + .01), 0, h, -.12, 0, .001) for sg in (-1, 1)]
            m = r.m(mat, col); st, z0, z1 = .105, -.075, -.035; lv = [0, .22, .80, .95, h - .11, h] if kind == 4 else [0, .22, h - .11, h]
            [m.box(sg * (w / 2 - st), sg * w / 2, 0, h, z0, z1, .003, 'flrt', grain='y') for sg in (-1, 1)]; [m.box(-w / 2 + st, w / 2 - st, a, b, z0, z1, .003, 'ftu') for a, b in ((lv[0], lv[1]), (lv[2], lv[3]), (lv[4], lv[5]))] if kind == 4 else [m.box(-w / 2 + st, w / 2 - st, a, b, z0, z1, .003, 'ftu') for a, b in ((lv[0], lv[1]), (lv[2], lv[3]))]
            if kind == 4: m.box(-.05, .05, .22, h - .11, z0, z1, .003, 'flr', grain='y')
            for a, b in (((lv[1], lv[2]), (lv[3], lv[4])) if kind == 4 else ((lv[1], lv[2]),)):
                for c, d in (((-w / 2 + st, -.05), (.05, w / 2 - st)) if kind == 4 else ((-w / 2 + st, w / 2 - st),)): m.box(c, d, a, b, z0 + .008, z0 + .012, 0, 'f', grain='y'); m.box(c + .035, d - .035, a + .035, b - .035, z0 + .010, z1 - .010, .012, 'flrtu', grain='y'); q = [(c, a, z1 - .004), (d, a, z1 - .004), (d, b, z1 - .004), (c, b, z1 - .004)]; m.sweep([(0, 0), (-.012, -.004), (-.018, -.016), (-.022, -.022)], q, up=(0, 0, 1), closed=True)
            b = r.m('brass'); x = w / 2 - .055; b.box(x - .022, x + .022, .93, 1.13, z1, z1 + .006, .002); b.tube([(x, 1.06, z1), (x, 1.06, z1 + .045), (x - .015, 1.06, z1 + .052), (x - .11, 1.06, z1 + .052)], .009, 8); r.solid(-w / 2, w / 2, -.12, 0, 2.2)
            if wreath: wreath_(r, 0, 1.56, z1 + .05, .24)
def wreath_(r, x, y, z, R):
    with r.at(x, y, z):
        g = r.m('fir'); q = r.r
        for i in range(34): a = i / 34 * 6.283 + q.uniform(-.08, .08); rr = R * q.uniform(.85, 1.05); c = A(math.cos(a) * rr, math.sin(a) * rr, q.uniform(-.01, .03)); t = A(-math.sin(a), math.cos(a), 0) * 1 + A(math.cos(a), math.sin(a), 0) * q.uniform(-.75, .75) + A(0, 0, q.uniform(.0, .55)); sprig(g, c, t, R * q.uniform(.62, .85), A(0, 0, 1), q)
        for i in range(9): a = i / 9 * 6.283 + .2; r.m('bauble', [(.55, .02, .03), (.65, .40, .10)][i % 2]).ball((math.cos(a) * R, math.sin(a) * R, .055), .022, 12)
        bow(r, 0, -R * .95, .075, .16, (.50, .015, .025))
def sprig(g, p, d, L, up, q, flat=True, seg=3, curl=.18, wd=.62):
    """one fir twig: a gently bent card"""
    d = nrm(d); s = np.cross(d, up); s = nrm(s) if np.linalg.norm(s) > 1e-4 else A(1, 0, 0); n = np.cross(s, d); k = q.random() < .5; u0, u1 = (.02, .48) if k else (.52, .98); P, N, U = [], [], []; W = L * wd; a = q.uniform(-.5, .5); s2 = s * math.cos(a) + n * math.sin(a)
    for i in range(seg + 1): t = i / seg; c = p + d * L * t + n * curl * L * (t * t - .2 * t); [(P.append(c + s2 * W * e), N.append(nrm(n + d * .3 + s2 * e * .5)), U.append((u0 if e < 0 else u1, 1 - (.01 + .98 * t)))) for e in (-.5, .5)]
    I = [z for i in range(seg) for z in ((2 * i, 2 * i + 1, 2 * i + 3), (2 * i, 2 * i + 3, 2 * i + 2))]; g.add(P, N, [(a, 1 - b) for a, b in U], I)
def bow(r, x, y, z, s, col, mat='satin', a=0):
    with r.at(x, y, z, a):
        g = r.m(mat, col)
        for sg in (-1, 1):
            f = lambda u, v, sg=sg: (sg * s * .5 * math.sin(u * math.pi) ** .8 * (1 - .15 * v), s * .26 * math.sin(u * 2 * math.pi) * (.6 + .4 * abs(v)) + s * .05, (v - .5) * s * .30 * (.35 + .9 * math.sin(u * math.pi)) + s * .06); g.grid(f, 14, 3, (1, .3), two=True)
            t = lambda u, v, sg=sg: (sg * (.04 + u * .42) * s + (v - .5) * s * .24 * (.4 + .6 * u), -u * s * .62, s * (.07 + .04 * math.sin(u * 5))); g.grid(t, 7, 2, (1, .3), two=True)
        g.ball((0, s * .03, s * .07), s * .085, 10, sq=(1, .8, .8))
def window(r, side, u, v, w, h, curtain=('velvet', (.32, .03, .05)), view='view0', style='sash', frame=(.80, .79, .75), pole=True, lights=True, drop=None, dep=.16):
    """call shell() with hole(u, w, v, v + h) for the same place"""
    with on(r, side):
        with r.at(u, v, 0):
            g = r.m('gloss', frame); f = .045
            for sg in (-1, 1): r.face('plaster', [(sg * w / 2, 0, -dep if sg > 0 else 0), (sg * w / 2, 0, 0 if sg > 0 else -dep), (sg * w / 2, h, 0 if sg > 0 else -dep), (sg * w / 2, h, -dep if sg > 0 else 0)], dens=.7)
            r.face('plaster', [(-w / 2, h, -dep), (w / 2, h, -dep), (w / 2, h, 0), (-w / 2, h, 0)], dens=.7); g.box(-w / 2 - .05, w / 2 + .05, -.032, .004, -dep, .085, .008)
            [g.box(sg * (w / 2 - f), sg * w / 2, 0, h, -dep, -dep + .06, .004, 'flr', grain='y') for sg in (-1, 1)]; [g.box(-w / 2 + f, w / 2 - f, a, a + f, -dep, -dep + .06, .004, 'ftu') for a in (0, h - f)]
            if style == 'sash': g.box(-w / 2 + f, w / 2 - f, h / 2 - .02, h / 2 + .02, -dep + .01, -dep + .075, .004, 'ftu'); [g.box(-.009, .009, a, b, -dep + .01, -dep + .045, .002, 'flr', grain='y') for a, b in ((f, h / 2 - .02), (h / 2 + .02, h - f))]
            elif style == 'cottage': [g.box(x - .009, x + .009, f, h - f, -dep + .01, -dep + .045, .002, 'flr', grain='y') for x in (-w / 6, w / 6)]; [g.box(-w / 2 + f, w / 2 - f, y - .009, y + .009, -dep + .01, -dep + .043, .002, 'ftu') for y in (h / 3, h * 2 / 3)]
            elif style == 'case': g.box(-.03, .03, 0, h, -dep, -dep + .065, .004, 'flr', grain='y')
            r.m('glow:' + view, (1, 1, 1)).poly([(-w / 2, 0, -dep - .001), (w / 2, 0, -dep - .001), (w / 2, h, -dep - .001), (-w / 2, h, -dep - .001)], [(.5 - .5 * min(1, w / h), 0), (.5 + .5 * min(1, w / h), 0), (.5 + .5 * min(1, w / h), min(1, h / w)), (.5 - .5 * min(1, w / h), min(1, h / w))]); r.light('t', 0, h / 2, -dep + .12, (.30, .42, .75), 1.2 * w * h, size=(w * .9, h * .9), dir=(0, 0, 1))
            if curtain:
                m = r.m(*curtain); y0 = -v + .02 if drop == 'floor' else -.22 if drop is None else drop; y1 = h + .17
                for sg in (-1, 1): curtain_(m, sg * (w / 2 + .20), .34 + w * .05, y0, y1, .115, r.r, sg)
                if pole:
                    b = r.m('brass'); L = w / 2 + .46; b.tube([(-L, h + .19, .115), (L, h + .19, .115)], .013, 10); [b.ball((sg * (L + .02), h + .19, .115), .028, 12) for sg in (-1, 1)]; [b.tube([(sg * (L - .06), h + .19, 0), (sg * (L - .06), h + .19, .115)], .008, 6) for sg in (-1, 1)]
                    for sg in (-1, 1): [b.tube([(sg * (w / 2 + .20) + (i - 3.5) * .048 + math.cos(t) * .001, h + .19 + math.cos(t) * .021, .115 + math.sin(t) * .021) for t in np.linspace(0, 6.283, 11)], .0028, 5, cap=False) for i in range(8)]
            if lights: n = int(w / .11); [r.pt(-w / 2 + .05 + (w - .1) * i / n, h - .07 - .06 * math.sin(i / n * math.pi * 3) ** 2, -dep + .10, 0, .55) for i in range(n + 1)]
def curtain_(g, x, w, y0, y1, z, q, sg):
    k = q.uniform(0, 6); n = max(4, round(w / .075)); f = lambda u, v: (x + (u - .5) * w * (1 - .10 * math.sin(v * 3.14)) + .012 * math.sin(v * 9 + u * 4 + k), y0 + (y1 - y0) * v, z + (.030 + .016 * (1 - v)) * math.sin(u * n * 6.283 + .5 * math.sin(v * 4 + k)) + .008 * math.sin(u * 17 + v * 5 + k)); g.grid(f, n * 8, 10, (w * 2.2, y1 - y0), two=True)
def picture(r, side, u, v, w, h, img, frame='gilt', mount=.0):
    with on(r, side):
        with r.at(u, v, .0):
            q = [(-w / 2, -h / 2, .012), (w / 2, -h / 2, .012), (w / 2, h / 2, .012), (-w / 2, h / 2, .012)]; pr = dict(gilt=[(0, 0), (.004, .016), (.016, .024), (.030, .022), (.042, .030), (.058, .020), (.062, -.012)], wood=[(0, 0), (0, .014), (.006, .018), (.028, .018), (.032, .014), (.032, -.012)], black=[(0, 0), (0, .016), (.018, .016), (.018, -.012)])[frame]; r.m({'gilt': 'gilt', 'wood': 'walnut', 'black': 'gloss'}[frame], (.02, .02, .022) if frame == 'black' else (1, 1, 1)).sweep(pr, q, up=(0, 0, 1), closed=True); m = mount
            if m: r.m('gloss', (.74, .72, .66)).poly(q)
            r.m('img:' + img).poly([(-w / 2 + m, -h / 2 + m, .014), (w / 2 - m, -h / 2 + m, .014), (w / 2 - m, h / 2 - m, .014), (-w / 2 + m, h / 2 - m, .014)], [(0, 0), (1, 0), (1, 1), (0, 1)])
# ---------------------------------------------------------------- the hearth
def hearth(r, x, style='brick', w=2.5, p=.36, ow=1.42, oh=1.40, walls=None, dado=None, rail=None, mantel='oak', slab='slate', stk=4, garland=True, clock=None):
    """a chimney breast with an opening Santa can use. Returns the size shell() needs"""
    z = -r.d / 2 + p; dp = 1.0; zb = z - dp; h = r.h; a, b = -ow / 2, ow / 2; r.meta.update(fx=x, hz=z - .5)
    with r.at(x, 0, 0):
        face = dict(brick='brick', stone='stone', ingle='stone', white='whitebrick').get(style); W = [(0, face)] if style in ('stone', 'ingle') else None
        front = W or ([(0, face), (oh + .32, *walls)] if style == 'brick' else [(0, dado[1], dado[2] if len(dado) > 2 else {}), (dado[0], *walls)] if dado else [(0, *walls)]); plane(r, front, -w / 2, w / 2, 0, h, z, [(a, b, 0, oh)], 'breast'); sm = W or ([(0, dado[1], dado[2] if len(dado) > 2 else {}), (dado[0], *walls)] if dado else [(0, *walls)])
        for sg in (-1, 1):
            with r.at(sg * w / 2, 0, z - p / 2, sg * math.pi / 2): plane(r, sm, -p / 2, p / 2, 0, h, 0, (), f'br{sg}')
        FB = 'firebrick'; H2 = oh + 1.6                                        # the fire-chamber, black with soot further up
        r.face(FB, [(a, 0, zb), (b, 0, zb), (b, H2, zb), (a, H2, zb)], 'fb', dens=1.); r.face(FB, [(a, 0, z), (a, 0, zb), (a, H2, zb), (a, H2, z)], 'fl', dens=1.); r.face(FB, [(b, 0, zb), (b, 0, z), (b, H2, z), (b, H2, zb)], 'fr', dens=1.); r.face('soot', [(b, oh, z - .14), (a, oh, z - .14), (a, H2, z - .14), (b, H2, z - .14)], dens=.3); r.face(face or 'firebrick', [(a, oh, z), (a, oh, z - .14), (b, oh, z - .14), (b, oh, z)][::-1], dens=.6); r.face('soot', [(a, H2, zb), (b, H2, zb), (b, H2, z), (a, H2, z)], dens=.2); r.face('hearthstone', [(a, .012, z), (b, .012, z), (b, .012, zb), (a, .012, zb)], 'fbase', dens=1.2)
        r.m(slab).box(-w / 2 - .02 if style != 'thirties' else -.95, w / 2 + .02 if style != 'thirties' else .95, 0, .045, z - .01, z + .46, .008, 'flrt'); mz = z
        if style in ('brick', 'white'):
            m = r.m('brick' if style == 'brick' else 'whitebrick'); n = 17
            for i in range(n):                                                 # soldier bricks over the opening
                t = (i - (n - 1) / 2) * (ow + .24) / n; q = .012 * math.cos(t * 1.8); m.box(t - .041, t + .041, oh - .005 + q, oh + .215 + q, z - .10, z + .012, .006, 'flrtu', grain='y', k=1.)
        if style in ('brick', 'white'): r.m(mantel).box(-w / 2 - .06, w / 2 + .06, oh + .27, oh + .335, z - .02, z + .235, .008); [r.m(mantel).box(s * (w / 2 - .20) - .045, s * (w / 2 - .20) + .045, oh + .10, oh + .27, z - .01, z + .17, .012) for s in (-1, 1)]; my, mz, mw = oh + .335, z + .235, w / 2
        if style in ('stone', 'ingle'): r.m('beam').box(-w / 2 - .10, w / 2 + .10, oh - .02, oh + .26, z - .16, z + .16, .022); my, mz, mw = oh + .26, z + .16, w / 2
        if style == 'marble':
            m = r.m('marble'); S1 = ow / 2 + .03; T = S1 + .24
            for s in (-1, 1): m.box(s * S1, s * T, .045, .22, z - .01, z + .10, .006); m.box(s * (S1 + .015), s * (T - .015), .22, oh + .02, z - .01, z + .075, .006, grain='y'); m.box(s * (S1 + .055), s * (T - .055), .30, oh - .08, z + .06, z + .088, .010, grain='y'); m.box(s * S1, s * T, oh + .02, oh + .10, z - .01, z + .10, .006); corbel(m, s * (S1 + T) / 2, oh + .10, z, .13, .17)
            m.box(-S1 - .02, S1 + .02, oh + .02, oh + .27, z - .01, z + .055, .005); m.box(-S1 + .12, S1 - .12, oh + .07, oh + .22, z + .04, z + .068, .010); m.box(-T - .06, T + .06, oh + .27, oh + .315, z - .02, z + .235, .012); m.sweep([(0, 0), (.02, .004), (.03, .016), (.045, .020)], [(-T, oh + .25, z), (-T, oh + .25, z + .14), (T, oh + .25, z + .14), (T, oh + .25, z)][::-1]); r.face('glazed', [(-S1 - .02, 0, z + .004), (a, 0, z + .004), (a, oh + .02, z + .004), (-S1 - .02, oh + .02, z + .004)], dens=.6); my, mz, mw = oh + .315, z + .235, T
        if style == 'thirties':                                                # a stepped tile surround
            for i, (hw, ht, dz) in enumerate(((.98, oh + .16, .05), (.90, oh + .27, .10))):
                m = r.m('glazed2', (1, 1, 1)); [m.box(s * ow / 2, s * hw, .045, ht if i == 0 else oh, z - .01, z + dz, .008) for s in (-1, 1)]; m.box(-hw if i else -ow / 2, hw if i else ow / 2, oh, ht, z - .01, z + dz, .008)
            r.m('walnut').box(-1.06, 1.06, oh + .27, oh + .31, z - .01, z + .215, .010); my, mz, mw = oh + .31, z + .215, 1.0
        if style == 'timber':                                                  # painted wood with a tiled slip
            m = r.m('gloss', (.80, .79, .75)); S1 = ow / 2 + .14; T = S1 + .20; k = 7
            for s in (-1, 1):
                r.face('delft', [(s * (S1 if s < 0 else ow / 2), 0, z + .012), (s * (ow / 2 if s < 0 else S1), 0, z + .012), (s * (ow / 2 if s < 0 else S1), oh + .14, z + .012), (s * (S1 if s < 0 else ow / 2), oh + .14, z + .012)], 'slip', dens=1.)
                m.box(s * S1, s * T, .045, .24, z - .01, z + .085, .005); m.box(s * (S1 + .012), s * (T - .012), .24, oh + .12, z - .01, z + .062, .004, grain='y'); [m.box(s * (S1 + .032 + j * .035), s * (S1 + .052 + j * .035), .32, oh + .04, z + .05, z + .074, .007, grain='y') for j in range(4)]; m.box(s * (S1 - .01), s * (T + .01), oh + .12, oh + .19, z - .01, z + .095, .006)
            r.face('delft', [(-ow / 2, oh, z + .012), (ow / 2, oh, z + .012), (ow / 2, oh + .14, z + .012), (-ow / 2, oh + .14, z + .012)], 'slip', dens=1.); m.box(-T, T, oh + .19, oh + .38, z - .01, z + .07, .005); m.box(-.22, .22, oh + .22, oh + .35, z + .05, z + .088, .010); m.box(-T - .07, T + .07, oh + .38, oh + .42, z - .02, z + .22, .010); m.sweep([(0, 0), (.015, .004), (.03, .022), (.05, .026)], [(-T, oh + .355, z), (-T, oh + .355, z + .10), (T, oh + .355, z + .10), (T, oh + .355, z)][::-1]); my, mz, mw = oh + .42, z + .22, T
        if style == 'modern': m = r.m('slate'); e = .10; [m.box(s * ow / 2, s * (ow / 2 + e), .045, oh + e, z - .01, z + .02, .003, grain='y') for s in (-1, 1)]; m.box(-ow / 2, ow / 2, oh, oh + e, z - .01, z + .02, .003); r.m('oak').box(-w / 2 + .1, w / 2 - .1, oh + .24, oh + .34, z - .01, z + .20, .006); my, mz, mw = oh + .34, z + .20, w / 2 - .15
        # grate, logs, embers
        k = r.m('iron'); zc = z - .52
        [k.tube([(x_, .02, zc + dz), (x_, .13, zc + dz)], .012, 6) for x_ in (-.30, .30) for dz in (-.14, .14)]; [k.tube([(-.36, .13, zc + dz), (.36, .13, zc + dz)], .010, 6) for dz in np.linspace(-.17, .17, 6)]; [k.tube([(x_, .13, zc + .19), (x_, .30, zc + .20)], .008, 6) for x_ in np.linspace(-.36, .36, 9)]; k.tube([(-.38, .30, zc + .20), (.38, .30, zc + .20)], .013, 7); [k.tube([(s * .38, .02, zc + .24), (s * .38, .40, zc + .22)], .015, 8) or k.ball((s * .38, .43, zc + .22), .030, 12) for s in (-1, 1)]
        q = r.r
        for i, (x0, y0, dz, L, R, an) in enumerate(((0, .20, -.09, .66, .062, .06), (.03, .20, .08, .60, .058, -.10), (-.04, .31, .0, .56, .054, .22), (.10, .33, -.05, .40, .042, -.7))): d = A(math.cos(an), 0, math.sin(an)) * L / 2; c = A(x0, y0, zc + dz); n = 9; r.m('barklog').tube([c + d * t + A(0, .006 * math.sin(t * 7 + i), 0) for t in np.linspace(-1, 1, n)], [R * (1 + .07 * math.sin(j * 2.3 + i)) for j in range(n)], 12, cap=True)
        for i in range(46): a_ = q.uniform(-.32, .32); r.m('glow:ember', (1, 1, 1)).ball((a_, .15 + q.random() * .035, zc + q.uniform(-.17, .17)), q.uniform(.012, .032), 6, sq=(1, .6, 1))
        r.flames += [(*r.w2((fx, .20, zc + dz)), sz) for fx, dz, sz in ((-.17, .02, .50), (.0, -.03, .66), (.16, .03, .54), (.27, -.05, .34), (-.28, -.04, .36))]
        r.light('f', 0, .42, zc + .05, (1, .46, .15), 46, .10); r.light('f', 0, .26, zc + .30, (1, .40, .11), 18, .08); r.solid(-w / 2, a, zb, z, h); r.solid(b, w / 2, zb, z, h); r.solid(a, b, zb, z - .12, .5)
        # companion set
        with r.at(w / 2 - .16 if style != 'thirties' else .86, .045, z + .30): b_ = r.m('brass'); b_.lathe([(.09, 0), (.09, .012), (.02, .03), (.010, .05), (.010, .55), (.018, .57), (0, .60)], 16); [b_.tube([(math.cos(t) * .055, .50, math.sin(t) * .055), (math.cos(t) * .06, .09, math.sin(t) * .06)], .005, 6) for t in (.4, 2.5, 4.6)]
        r.meta.update(my=my, mz=mz, mw=mw)
        if garland: mantelgreen(r, -mw + .02, mw - .02, my, mz)
        S_ = [(.42, .012, .02), (.05, .17, .08), (.62, .58, .50), (.10, .13, .30), (.42, .012, .02), (.40, .24, .05)]; span = min(mw * 2 - .3, 1.9)
        for i in range(stk): stocking(r, (i - (stk - 1) / 2) * span / max(1, stk - 1) if stk > 1 else 0, my - .075, mz + .012, S_[i % 6], q.uniform(-.06, .06), 'knit' if i % 2 else 'felt')
        for s in (-1, 1): candle(r, s * (mw - .17), my, mz - .11, .17 + .05 * (s > 0), stick=True)
    return dict(x=x, w=w, p=p, gap=(2 * 1.06 if style == 'thirties' else 2 * (ow / 2 + .34) + .1), gh=1.7) if style not in ('stone', 'ingle') else dict(x=x, w=w, p=p, gap=w + .02, gh=h)
def corbel(m, x, y, z, w, h): m.grid(lambda u, v: (x + (u - .5) * w, y + h * v, z + .06 + .13 * (.5 - .5 * math.cos(v * math.pi)) + .012 * math.sin(v * 9)), 2, 10, (w, h)); [m.poly([(x + s * w / 2, y, z)] + [(x + s * w / 2, y + h * v, z + .06 + .13 * (.5 - .5 * math.cos(v * math.pi)) + .012 * math.sin(v * 9)) for v in np.linspace(0, 1, 8)] + [(x + s * w / 2, y + h, z)], n=(s, 0, 0)) for s in (1,)]; pts = [(x - w / 2, y, z)] + [(x - w / 2, y + h * v, z + .06 + .13 * (.5 - .5 * math.cos(v * math.pi)) + .012 * math.sin(v * 9)) for v in np.linspace(0, 1, 8)] + [(x - w / 2, y + h, z)]; m.poly(pts[::-1], n=(-1, 0, 0))
def mantelgreen(r, x0, x1, y, z, drape=.10, lights=True):
    """a swag of fir along a shelf edge, with baubles, cones of light and ribbon"""
    q = r.r; g = r.m('fir'); n = int((x1 - x0) / .045); f = lambda t: A(x0 + (x1 - x0) * t, y + .015 - drape * .35 * math.sin(t * math.pi * 3) ** 2, z - .035 + .02 * math.sin(t * 20))
    for i in range(n):
        t = (i + q.random()) / n; c = f(t); d = A(q.choice([-1, 1]) * q.uniform(.5, 1), q.uniform(-.35, .55), q.uniform(.15, .95)); sprig(g, c, d, q.uniform(.13, .21), A(0, 1, .4), q)
    for i in range(int((x1 - x0) / .16)): t = (i + .5) / int((x1 - x0) / .16); c = f(t) + A(0, q.uniform(-.045, .0), .075); r.m('bauble', [(.55, .02, .03), (.70, .42, .10), (.55, .02, .03), (.62, .62, .62)][i % 4]).ball(c, q.uniform(.018, .028), 14)
    if lights: [r.pt(*(f((i + .5) / (n * .55)) + A(q.uniform(-.02, .02), q.uniform(-.05, .05), q.uniform(.05, .10))), 0, .6) for i in range(int(n * .55))]; k = max(2, int((x1 - x0) / .7)); [r.light('t', *(f((i + .5) / k) + A(0, .02, .16)), (1, .62, .28), .55, .09) for i in range(k)]
def stocking(r, x, y, z, col, a, mat='knit'):
    """hung from its loop at (x, y, z)"""
    L = [(-.075, 0), (.075, 0), (.075, -.20), (.10, -.255), (.165, -.30), (.178, -.345), (.150, -.385), (.085, -.392), (-.01, -.372), (-.068, -.32), (-.078, -.24)]
    with r.at(x, y - .03, z + .025):
        P = np.array(L); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[P, P[:1]], axis=0), axis=1))]; t = np.linspace(0, d[-1], 41)[:-1]; Q = np.stack([np.interp(t, d, np.r_[P[:, i], P[0, i]]) for i in (0, 1)], 1); mid = np.array([[np.clip(p[0] * .25 + (.05 if p[1] < -.30 else 0), -.01, .10), np.clip(p[1], -.335, -.03)] for p in Q]); R = 5
        with r.at(0, 0, 0, 0):
            g = r.m(mat, col); i0 = len(g.P)
            for sg in (1, -1):
                V, U, I = [], [], []
                for j in range(R + 1): e = j / R; V += [(m[0] + (p[0] - m[0]) * e, m[1] + (p[1] - m[1]) * e, sg * .042 * math.sqrt(max(0, 1 - e ** 2.6))) for p, m in zip(Q, mid)]
                U = [(v[0], v[1]) for v in V]; n = len(Q); I = [z for j in range(R) for i in range(n) for z in ((j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n), (j * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n))]; V = np.array(V); N = np.zeros_like(V); fn = np.cross(V[np.array(I)[:, 1]] - V[np.array(I)[:, 0]], V[np.array(I)[:, 2]] - V[np.array(I)[:, 0]]); I = np.array(I); I = np.where(((fn[:, 2] * sg) < 0)[:, None], I[:, ::-1], I); fn = np.where(((fn[:, 2] * sg) < 0)[:, None], -fn, fn); [np.add.at(N, I[:, k], fn) for k in range(3)]; N[-n:] += A(0, 0, sg) * 0; g.add(V, nrm(N + 1e-9), U, I)
            g.move((0, 0, 0), rotZ(a), i0); c = r.m('fleece', (.86, .84, .78)); i1 = len(c.P); c.grid(lambda u, v: (.090 * math.sin(u * 6.283), .01 - .085 * v, .050 * math.cos(u * 6.283)), 18, 4, (.6, .09)); c.move((0, 0, 0), rotZ(a), i1); r.m('fleece', (.86, .84, .78)).tube([(-.06, .0, 0), (-.065, .035, -.012), (-.055, .035, -.015), (-.05, 0, 0)], .006, 5)
def candle(r, x, y, z, h=.16, stick=False, col=(.80, .74, .60), g='t', lit=True, watt=1.5):
    with r.at(x, y, z):
        y0 = 0
        if stick: r.m('brass').lathe([(.048, 0), (.050, .006), (.036, .014), (.012, .026), (.010, .07), (.018, .082), (.010, .094), (.012, .12), (.026, .132), (.027, .142), (.012, .144)], 18); y0 = .142
        r.m('wax', col).lathe([(.0105, y0), (.0108, y0 + h * .9), (.0095, y0 + h), (.004, y0 + h - .002), (0, y0 + h - .003)], 12); r.m('iron').tube([(0, y0 + h - .003, 0), (.001, y0 + h + .009, 0)], .0011, 5)
        if lit: r.flames.append((*r.w2((0, y0 + h + .004, 0)), .035)); r.light(g, 0, y0 + h + .03, 0, (1, .58, .22), watt, .02)
# ---------------------------------------------------------------- the tree and what goes under it
def tree(r, x, z, h=2.2, R=.80, pot='bucket', cols=((.55, .015, .025), (.72, .44, .10), (.62, .62, .62)), warm=True, star=True):
    q = random.Random(int(abs(x * 100) + abs(z * 37)) + 5)
    with r.at(x, 0, z):
        b0 = .34; r.m('barklog').tube([(0, .05, 0), (0, h * .5, 0), (0, h * .96, 0)], [.045, .028, .006], 9); g = r.m('fir')
        if pot == 'bucket': r.m('zinc').lathe([(.155, .0), (.150, .01), (.165, .14), (.182, .27), (.190, .272), (.190, .284), (.178, .284), (.165, .22), (0, .22)], 28); [r.m('zinc').tube([(math.cos(a) * r_, y_, math.sin(a) * r_) for a in np.linspace(0, 6.283, 29)], .005, 6, cap=False) for r_, y_ in ((.163, .09), (.175, .19))]; r.m('soil').lathe([(.168, .235), (.10, .25), (0, .252)], 18)
        elif pot == 'skirt': r.m('felt', (.40, .012, .02)).grid(lambda u, v: ((.06 + v * .56) * math.sin(u * 6.283), .20 * (1 - v) ** 1.6 + .012 + .012 * math.sin(u * 60) * v, (.06 + v * .56) * math.cos(u * 6.283)), 90, 7, (3.6, .6), flip=True)
        else: r.m('terracotta').lathe([(.13, 0), (.17, .22), (.185, .225), (.185, .28), (.165, .28), (.16, .22), (0, .22)], 26)
        lev = 15; tips = []
        for i in range(lev):
            t = i / (lev - 1); y = b0 + (h * .93 - b0) * t ** .92; Lb = (R * (1 - t) ** .88 + .10) * (1 if i else .92); n = int(11 - 6 * t); a0 = i * 2.4
            for j in range(n):
                a = a0 + j / n * 6.283 + q.uniform(-.18, .18); L = Lb * q.uniform(.86, 1.10); d = A(math.cos(a), -.16 + .55 * t, math.sin(a)); p = A(0, y + q.uniform(-.035, .035), 0); d = nrm(d); tw = 1 if j % 2 else -1; s = nrm(np.cross(d, [0, 1, 0]))
                sprig(g, p + d * L * .10, d, L * .92, A(0, 1, 0), q, seg=4, curl=.20, wd=.70)
                if L > .22: [sprig(g, p + d * L * f, nrm(d + s * e * .85 + A(0, .10, 0)), L * lk, A(0, 1, 0) + s * e * .3, q, seg=2, curl=.14, wd=.72) for f, e, lk in ((.32, tw, .50), (.50, -tw, .40))]
                tips.append((p + d * L * .97 + A(0, .16 * L * .92, 0), a, t, L))
        for j in range(5): a = j * 1.257; sprig(g, A(0, h * .90, 0), A(math.cos(a) * .35, 1, math.sin(a) * .35), .17, A(math.cos(a), 0, math.sin(a)), q, seg=2)
        for i, (p, a, t, L) in enumerate(tips):                                # ornaments hang just inside the tips
            if q.random() < .62: s = q.uniform(.024, .038) * (1.1 - .35 * t); c = p * A(q.uniform(.86, .98), 1, 0) + A(0, 0, 0); c = A(p[0] * .95, p[1] - .035 - s, p[2] * .95); k = i % len(cols); r.m('bauble' if i % 3 else 'baublematt', cols[k]).ball(c, s, 14); r.m('gilt').lathe([(.006, s - .002), (.006, s + .008), (0, s + .009)], 7, c)
        nL = int(150 * h / 2.2)
        for i in range(nL): t = (i + .5) / nL; t = 1 - (1 - t) ** .62; a = t * 6.283 * 9.5; y = b0 + (h * .95 - b0) * t; e = (R * (1 - t) ** .9 + .07) * q.uniform(.80, 1.02); r.pt(math.cos(a) * e, y + .03, math.sin(a) * e, 0 if warm else 1 + i % 5, .85)
        for t, n in ((.12, 4), (.38, 3), (.64, 2), (.88, 1)):
            for j in range(n): a = j / n * 6.283 + t * 5; e = (R * (1 - t) ** .9) * .98 + .05; r.light('t', math.cos(a) * e, b0 + (h * .95 - b0) * t, math.sin(a) * e, (1, .62, .28), 1.45, .13)
        if star: st_ = r.m('gilt'); O = [((.105 if k % 2 == 0 else .044) * math.sin(k * math.pi / 5), (.105 if k % 2 == 0 else .044) * math.cos(k * math.pi / 5)) for k in range(10)]; [st_.poly([(0, h + .03, s * .026), (O[k][0], h + .03 + O[k][1], 0), (O[(k + 1) % 10][0], h + .03 + O[(k + 1) % 10][1], 0)][::-s]) for k in range(10) for s in (1, -1)]; r.pt(0, h + .03, .05, 0, 2.6)
        r.solid(-.42, .42, -.42, .42, h)
PAPERS = 8
def gift(r, x, z, w, h, d, a=0, k=0, rib=(.55, .02, .03), y=0, bw=True):
    with r.at(x, y, z, a):
        g = r.m('img:paper%d' % (k % PAPERS)); g.box(-w / 2, w / 2, 0, h, -d / 2, d / 2, .004, 'fblrt', k=2.2); e = .0025; b = min(.022, w * .07); q = r.m('satin', rib); q.box(-b, b, 0, h + e, -d / 2 - e, d / 2 + e, .001, 'fbt'); q.box(-w / 2 - e, w / 2 + e, 0, h + e * 1.4, -b, b, .001, 'lrt')
        if bw:
            for i in range(9): t = i / 9 * 6.283; ll = min(w, d) * .24; c, s = math.cos(t), math.sin(t); q.grid(lambda u, v, c=c, s=s: ((c * math.sin(u * 3.14) * ll - s * (v - .5) * b * 1.6), h + e + .5 * ll * math.sin(u * 3.14) ** 2 * (.7 + .3 * (i % 2)) + .004 + u * .012, (s * math.sin(u * 3.14) * ll * (1 if u < .5 else .82) + c * (v - .5) * b * 1.6)), 8, 1, (.2, .03), two=True)
def pile(r, x, z):
    """what Santa leaves: six parcels, each one able to pop in by itself"""
    r.meta.update(gx=x, gz=z); C = [(.55, .02, .03), (.70, .42, .10), (.70, .68, .62), (.05, .20, .10), (.55, .02, .03), (.08, .12, .30)]
    for i, (a, b, w, h, d, ry) in enumerate(((0, 0, .52, .34, .42, .2), (.54, .16, .32, .46, .30, -.3), (-.46, .22, .42, .20, .34, .5), (.16, .46, .36, .16, .28, -.15), (.03, 0, .32, .24, .27, .7), (-.34, -.24, .28, .52, .26, .1))):
        r.tag = f'gift{i}'; gift(r, x + a, z + b, w, h, d, ry, i + r.r.randrange(8), C[i], .34 if i == 4 else 0); r.tag = ''
def under(r, x, z, n=4, seed=1):
    """parcels that are there all along"""
    q = random.Random(seed); C = [(.55, .02, .03), (.70, .42, .10), (.70, .68, .62), (.05, .20, .10)]
    for i in range(n): a = i / n * 4.6 + .7; e = q.uniform(.50, .72); w, h, d = q.uniform(.20, .42), q.uniform(.08, .26), q.uniform(.16, .32); gift(r, x + math.cos(a) * e, z + math.sin(a) * e, w, h, d, q.uniform(0, 3), q.randrange(8), C[q.randrange(4)])
def snack(r, x, z, y=.62, table='side_table_tall_01'):
    r.meta.update(sx=x, sz=z)
    if table: r.prop(table, x, z, .4, k=.82)
    r.tag = 'snack'
    with r.at(x, y, z):
        r.m('china', (.82, .81, .78)).lathe([(0, .006), (.060, .006), (.088, .016), (.092, .019), (.090, .015), (.055, .0), (0, 0)][::-1], 26); m = r.m('pastry')
        for dx, dz, dy in ((-.030, .012, 0), (.036, -.012, 0)): m.lathe([(.026, .008), (.034, .028), (.037, .030), (.032, .034), (.012, .038), (0, .039)], 16, (dx, dy, dz)); [m.box(dx - .003, dx + .003, .036, .040, dz - .014, dz + .014, .001)]
        with r.at(.02, 0, .11, .5): c = r.m('carrot'); c.tube([(-.085, .014, 0), (-.04, .013, .002), (.03, .015, 0), (.075, .016, 0)], [.002, .008, .014, .010], 9); [r.m('leaf').tube([(.075, .016, 0), (.10 + i * .006, .022 + .012 * (i % 3), (i - 2) * .010)], .002, 5) for i in range(5)]
        r.m('milk').lathe([(0, .004), (.025, .004), (.029, .085), (0, .085)], 16, (.10, 0, -.06)); r.m('glass').lathe([(0, 0), (.027, 0), (.0285, .05), (.033, .125), (.0318, .125), (.027, .05), (.0255, .005)], 18, (.10, 0, -.06))
    r.tag = ''
# ---------------------------------------------------------------- furniture the models don't cover
def rug(r, x, z, w, d, img, a=0, fringe=True, th=.012, k=None):
    with r.at(x, 0, z, a):
        r.face('img:' + img if k is None else img, [(-w / 2, th, d / 2), (w / 2, th, d / 2), (w / 2, th, -d / 2), (-w / 2, th, -d / 2)], uv=[(0, 0), (1, 0), (1, 1), (0, 1)] if k is None else None, k=1 if k is None else k, dens=1.3); g = r.m('wool', (.42, .36, .27)); g.box(-w / 2, w / 2, 0, th, -d / 2, d / 2, .003, 'fblr')
        if fringe: q = r.r; [g.tube([(s * w / 2, th * .6, z_), (s * (w / 2 + .055), .004, z_ + q.uniform(-.008, .008))], .0032, 4, cap=False) for s in (-1, 1) for z_ in np.arange(-d / 2 + .01, d / 2, .022)]
def books(r, side, u, w, h, dep=.30, mat='walnut', y0=0, shelf=.34, fill=.95, z=0, top=True, seed=4):
    """bookcase against a wall, packed by hand"""
    q = random.Random(seed)
    with on(r, side):
        with r.at(u, y0, z):
            m = r.m(mat); t = .024; [m.box(s * w / 2, s * (w / 2 - t), 0, h, .004, dep, .003, 'flrt', grain='y') for s in (-1, 1)]; m.box(-w / 2 + t, w / 2 - t, .0, h, .004, .012, 0, 'f', grain='y'); m.box(-w / 2 + t, w / 2 - t, 0, .09, .01, dep - .012, .003, 'ft'); top and m.box(-w / 2 - .025, w / 2 + .025, h, h + .032, 0, dep + .022, .008); n = max(1, round((h - .09) / shelf)); sh = (h - .09) / n; r.solid(-w / 2, w / 2, 0, dep, h)
            for j in range(n):
                y = .09 + j * sh; m.box(-w / 2 + t, w / 2 - t, y - .022 if j else y - .012, y, .01, dep - .008, .002, 'ftu'); x = -w / 2 + t + .008; end = w / 2 - t - .012
                while x < end - .03:
                    if q.random() > fill: x += q.uniform(.05, .16); continue
                    bw, bh, bd = q.uniform(.018, .048), min(sh - .05, q.uniform(.19, .285)), q.uniform(.15, .21)
                    if x + bw > end: break
                    book(r, x + bw / 2, y, dep - .035 - bd / 2, bw, bh, bd, q.randrange(48), q); x += bw + .0012
SPN = 48
def book(r, x, y, z, w, h, d, k, q):
    c = [(.20, .025, .03), (.03, .06, .13), (.035, .10, .06), (.16, .075, .03), (.26, .17, .06), (.05, .045, .05), (.30, .27, .20), (.11, .03, .09)][k % 8]; b = r.m('leather', c); b.box(x - w / 2, x + w / 2, y, y + h, z - d / 2, z + d / 2, .003, 'lr', grain='y'); r.m('pages').box(x - w / 2 + .002, x + w / 2 - .002, y + .003, y + h - .003, z - d / 2 + .002, z + d / 2 - .004, 0, 'tb'); u0 = (k % 16) / 16; v0 = (k // 16) / 3; g = r.m('img:spines'); u1, v1 = u0 + 1 / 16, v0 + 1 / 3; f = z + d / 2
    g.add([(x - w / 2, y, f), (x - w / 4, y, f + .004), (x + w / 4, y, f + .004), (x + w / 2, y, f), (x - w / 2, y + h, f), (x - w / 4, y + h, f + .004), (x + w / 4, y + h, f + .004), (x + w / 2, y + h, f)], [(-.6, 0, .8), (-.2, 0, .98), (.2, 0, .98), (.6, 0, .8)] * 2, [(u0 + (u1 - u0) * t, v) for v in (v0 + .002, v1 - .002) for t in (.02, .25, .75, .98)], [z_ for i in range(3) for z_ in ((i, i + 1, i + 5), (i, i + 5, i + 4))])
def lampshade(r, y, r0, r1, h, col=(1, .80, .55), w=38, g='l', spread=True):
    """fabric shade round a bulb; the light gets out above and below, and a little through the cloth"""
    s = r.m('shade', col); s.lathe([(r0, y), (r1, y + h)], 28); s.lathe([(r1 - .003, y + h), (r0 - .003, y)], 28); [r.m('gilt').tube([(math.cos(a) * q, y_, math.sin(a) * q) for a in np.linspace(0, 6.283, 29)], .0035, 5, cap=False) for q, y_ in ((r0, y), (r1, y + h))]; r.light(g, 0, y + h * .45, 0, (1, .66, .36), w, .045); r.m('glow:bulb', (1, .78, .50)).ball((0, y + h * .42, 0), .028, 12)
def floorlamp(r, x, z, h=1.62, col=(1, .80, .55), w=44, metal='brass'):
    with r.at(x, 0, z): r.m(metal).lathe([(.15, 0), (.15, .012), (.12, .026), (.03, .042), (.014, .07), (.012, h - .32), (.020, h - .31), (.012, h - .28), (.008, h - .08)], 22); lampshade(r, h - .30, .24, .13, .27, col, w); r.solid(-.12, .12, -.12, .12, 1.6)
def tablelamp(r, x, y, z, base='china', bc=(.10, .22, .24), h=.52, w=30, col=(1, .80, .55)):
    with r.at(x, y, z): r.m(base, bc).lathe([(.065, 0), (.070, .01), (.055, .025), (.085, .09), (.092, .15), (.070, .21), (.030, .245), (.022, .27)], 24); r.m('brass').lathe([(.024, .268), (.010, .28), (.010, h - .10)], 12); lampshade(r, h - .23, .17, .10, .20, col, w)
def pendant(r, x, z, y, w=60, col=(1, .84, .62), kind='shade'):
    with r.at(x, 0, z):
        r.m('iron').tube([(0, r.h, 0), (0, y + .22, 0)], .003, 5); r.m('china', (.8, .79, .75)).lathe([(.05, r.h), (.048, r.h - .02), (.01, r.h - .035)][::-1], 16)
        if kind == 'shade': lampshade(r, y, .23, .15, .22, col, w)
        else: r.m(kind, (.035, .035, .038) if kind == 'enamel' else (1, 1, 1)).lathe([(.02, y + .24), (.045, y + .22), (.06, y + .15), (.19, y + .02), (.20, y)][::-1], 28); r.m('enamel', (.75, .73, .68)).lathe([(.198, y), (.187, y + .02), (.058, y + .145), (0, y + .15)][::-1], 28) if False else r.m('enamel', (.75, .73, .68)).lathe([(0, y + .15), (.058, y + .145), (.187, y + .02), (.198, y)], 28); r.m('glow:bulb', (1, .80, .52)).ball((0, y + .055, 0), .032, 12); r.light('l', 0, y + .03, 0, (1, .68, .38), w, .04)
def plate(r, x, y, z, R=.13, col=(.82, .81, .78), mat='china'): r.m(mat, col).lathe([(0, .010), (R * .62, .010), (R * .70, .016), (R * .97, .024), (R, .024), (R * .97, .019), (R * .66, .002), (0, .0)][::-1], 26, (x, y, z))
def glass(r, x, y, z, h=.19, wine=None):
    s = h / .19; r.m('glass').lathe([(.032 * s, 0), (.031 * s, .003), (.005, .008), (.0045, .08 * s), (.020 * s, .092 * s), (.036 * s, .13 * s), (.030 * s, .19 * s), (.029 * s, .19 * s), (.034 * s, .13 * s), (.0, .094 * s)], 18, (x, y, z)); wine and r.m('wine', wine).lathe([(0, .096 * s), (.022 * s, .102 * s), (.0335 * s, .13 * s), (.0325 * s, .145 * s), (0, .145 * s)], 16, (x, y, z))
def cracker(r, x, y, z, a, col): 
    with r.at(x, y, z, a): r.m('img:paper%d' % col).tube([(-.13, .020, 0), (-.085, .020, 0), (-.070, .020, 0), (-.055, .020, 0), (.055, .020, 0), (.070, .020, 0), (.085, .020, 0), (.13, .020, 0)], [.019, .017, .007, .020, .020, .007, .017, .019], 12, k=3); [r.m('gilt').tube([(s * .076, .020, 0), (s * .064, .020, 0)], .010, 8) for s in (-1, 1)]
def cutlery(r, x, y, z, a=0):
    m = r.m('silver'); m.box(x - .17, x - .160, y, y + .003, z - .10, z + .09, .001); m.box(x - .178, x - .152, y, y + .003, z - .10, z - .055, .002); m.box(x + .155, x + .168, y, y + .003, z - .10, z + .09, .001)
def paperchain(r, a, b, sag=.32, cols=((.55, .02, .03), (.05, .20, .09), (.72, .46, .10), (.70, .68, .62))):
    a, b = A(*a), A(*b); L = np.linalg.norm(b - a) * 1.08; n = int(L / .085); f = lambda t: a + (b - a) * t - A(0, sag * 4 * t * (1 - t), 0)
    for i in range(n):
        c, d = f((i + .5) / n), nrm(f((i + .6) / n) - f((i + .4) / n)); s = nrm(np.cross(d, [0, 1, 0])); u = np.cross(s, d); e1, e2 = (s, u) if i % 2 else (u, s); ro = .060; r.m('card', cols[i % len(cols)]).grid(lambda p, v, c=c, d=d, e1=e1, e2=e2: c + d * math.cos(p * 6.283) * ro + e1 * math.sin(p * 6.283) * ro * .85 + e2 * (v - .5) * .026, 10, 1, (.3, .03), two=True)
def cat(r, x, y, z, a, col=(.52, .24, .08), c2=(.72, .62, .48)):
    """curled up asleep"""
    with r.at(x, y, z, a):
        g = r.m('fur', col); w = r.m('fur', c2); g.grid(lambda u, v: ((lambda t, rr: (math.sin(t) * (.105 + rr * math.cos(v * 6.283)), .062 + rr * .95 * math.sin(v * 6.283) * (1 if math.sin(v * 6.283) > 0 else .9), math.cos(t) * (.105 + rr * math.cos(v * 6.283)) * .9))(.4 + u * 5.0, .072 * (1 - .75 * max(0, u - .62) / .38 - .35 * max(0, .16 - u) / .16))), 34, 14, (.6, .4), flip=True); g.ball((.02, .055, .01), .075, 18, sq=(1, .8, 1)); g.ball((.075, .080, .115), .050, 18, sq=(1.02, .88, 1)); w.ball((.093, .066, .152), .022, 12, sq=(1.2, .75, 1)); r.m('rubber', (.25, .06, .06)).ball((.099, .075, .172), .0055, 8)
        for s in (-1, 1): g.lathe([(.017, 0), (.010, .020), (0, .036)], 7, (.075 + s * .028, .112, .108)); r.m('rubber', (.03, .02, .02)).tube([(.080 + s * .012 + .012, .086, .158 - abs(s) * .002), (.080 + s * .030 + .006, .085, .150)], .0016, 4)
def curtainrod(*a): pass
# ---------------------------------------------------------------- the same rooms the rest of the year: PLAIN=1 python3 bake.py ...
import os
PLAIN = bool(os.environ.get('PLAIN'))
if PLAIN:
    _nope = lambda *a, **k: None
    under = mantelgreen = stocking = wreath_ = paperchain = cracker = _nope
    def leafy(r, n, h, seed, L=.27, W=.105, col=(.050, .155, .040)):
        """big glossy leaves up three stems"""
        q = random.Random(seed); g = r.m('leaf', col); st = r.m('beam')
        for s in range(3):
            a = s * 2.09 + q.random(); top = A(math.cos(a) * .13, h * (1 - .13 * s), math.sin(a) * .13); b = A(math.cos(a) * .03, .30, math.sin(a) * .03); st.tube([b, (b + top) / 2 + A(.02, 0, .01), top], [.014, .011, .007], 6)
            for i in range(n):
                t = .18 + .82 * (i + .5) / n; p = b + (top - b) * t; d = a + i * 2.4 + q.uniform(-.3, .3); e = .15 + .75 * t + q.uniform(-.15, .2); ll = L * q.uniform(.8, 1.15) * (1.1 - .35 * t); dr = A(math.cos(d) * math.cos(e), math.sin(e), math.sin(d) * math.cos(e)); sd = A(-math.sin(d), 0, math.cos(d)); up = np.cross(sd, dr); up = up if up[1] > 0 else -up
                g.grid(lambda u, v, p=p, dr=dr, sd=sd, up=up, ll=ll: p + dr * (u * ll) - A(0, 1, 0) * (.55 * ll * u * u * .6) + sd * ((v - .5) * W * math.sin(min(1, u * 1.02 + .02) * math.pi) ** .62) + up * (.016 * abs(v - .5) * 2), 9, 4, (.3, .1), two=True)
    def tree(r, x, z, h=2.2, R=.80, pot='bucket', cols=(), warm=True, star=True):
        """where the tree goes in December there's a big plant, or a stand of flowers in a church"""
        with r.at(x, 0, z):
            if h > 2.8:
                r.m('pewoak').lathe([(.20, 0), (.20, .05), (.07, .10), (.055, .55), (.07, 1.0), (.17, 1.04), (.17, 1.09)], 24); r.m('china', (.72, .70, .64)).lathe([(.09, 1.09), (.13, 1.16), (.14, 1.28), (.10, 1.36)], 24); q = random.Random(int(abs(x) * 10)); g = r.m('leaf', (.055, .17, .045))
                for i in range(110):
                    a, e = q.random() * 6.283, q.uniform(-.25, 1.45); L = q.uniform(.26, .50) * (1.25 if e > .9 else 1); d = A(math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)); p = A(0, 1.34, 0); t = p + d * L; g.tube([p, t], .004, 4, cap=False)
                    if i % 3: r.m('wax', [(.82, .80, .74), (.80, .62, .16), (.78, .78, .80), (.70, .34, .40)][i % 4]).ball(t, q.uniform(.026, .045), 10, sq=(1, .7, 1))
                    else: sd = nrm(np.cross(d, [0, 1, .01])); g.grid(lambda u, v, t=t, d=d, sd=sd: t + d * (u * .17) + sd * ((v - .5) * .06 * math.sin(min(1, u + .04) * math.pi)), 6, 3, (.2, .06), two=True)
                r.solid(-.2, .2, -.2, .2, 1.6); return
            r.m('terracotta', (1, 1, 1)).lathe([(.15, 0), (.165, .02), (.205, .27), (.225, .27), (.225, .33), (.20, .33), (.19, .29), (0, .29)], 30) if 'terracotta' in MATS_ else r.m('china', (.45, .20, .11)).lathe([(.15, 0), (.165, .02), (.205, .27), (.225, .27), (.225, .33), (.20, .33), (.19, .29), (0, .29)], 30)
            leafy(r, 11, min(1.75, h * .78), int(abs(x * 31 + z * 17))); r.solid(-.25, .25, -.25, .25, 1.4)
    MATS_ = ()
    def pile(r, x, z): r.meta.update(gx=x, gz=z)
    def snack(r, x, z, y=.62, table='side_table_tall_01'):
        r.meta.update(sx=x, sz=z)
        if table: r.prop(table, x, z, .4, k=.82)
        r.prop('ceramic_vase_02', x, z, .5, y, k=.62, solid=False)
    _pic0 = picture
    def picture(r, side, u, v, w, h, img, frame='gilt', mount=.0): return _pic0(r, side, u, v, w, h, {'po_music': 'po_live', 'banner': 'banner2'}.get(img, img), frame, mount)
