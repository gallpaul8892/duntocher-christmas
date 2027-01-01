# ================================================= the houses of Duntocher, Hardgate and Faifley as their pictures show them (exec'd in homes.py; looks come from duntlook.py)
import duntlook; from cblooks import P as _P7, PB as _PB7
_c7 = lambda r, k, j=.03: V(_P7(r.choice(duntlook.WALL[k]))[0], r, j)
LOWB = ['b98562', 'c29a74', 'a8745a', 'c8a47c', 'b47c60']; CHM7 = ['a39a8a', '948b7d', 'b0a898']; ROOF7 = ['6e6155', '5f574e', '7a6252', '6a5f56', '574f48']
def k_est(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; t, k, l1 = b['dl'][0], b['dl'][1], b['dl'][2] == '1'; L, D_ = a1 - a0, t1 - t0; c.b = b = dict(b, rc=b.get('rc') if t in 'TV' else None); pr = random.Random(b['street'] + str(int(b['cen'][0]) // 40)); lowc = V(_PB7(pr.choice(LOWB))[0], r, .05); rc = V(_P7(pr.choice(ROOF7))[0], r, .06); brick = k == 'r'; col = V(_PB7(r.choice(duntlook.WALL['r']))[0], r, .05) if brick else _c7(r, k); mat = 'brick' if brick else 'dash'; fr = UP if r.random() < .88 else BRF; par = c.party(a0, a1, t0, t1)
    if t == 'G' and (L > 10.4 or par): t = 'S'
    if t == 'C' and D_ < 5.5: t = 'S'
    if t == 'B': return one_storey(c, a0, a1, t0, t1, m, mat=mat, col=col, roofmat='tile', roofc=rc, hip=False, pitch=.50, dorm=0, low=('brick', lowc, .9) if l1 and not brick else None, chcol=lowc if r.random() < .5 else None)
    if t == 'C': return k_chal(c, a0, a1, t0, t1, m, mat, col, lowc if l1 else None, rc, fr)
    if t == 'G': return two_storey(c, a0, a1, t0, t1, m, mat=mat, col=col, unit=L, eaves=4.95, pitch=.60, roofc=rc, chmat='harl', chcol=V(_P7(r.choice(CHM7))[0], r), chim=None if r.random() < .6 else 'one', wfront=2.4, wtype=('win4', 'win3'), low=('brick', lowc, 2.55) if l1 and not brick and r.random() < .7 else ('brick', lowc, .7) if not brick else None, porchp=.22, canopyp=.45, gab=True, frame=fr, panels=None if brick or not l1 or r.random() < .6 else lowc)
    if t == 'S': return two_storey(c, a0, a1, t0, t1, m, mat=mat, col=col, unit=6.3 if L > 10.5 else L, eaves=4.95, pitch=.54, roofc=rc, chmat='harl', chcol=V(_P7(r.choice(CHM7))[0], r), chim='party' if L > 10.5 else None, wfront=2.5, wtype=('win4', 'win3'), low=('brick', lowc, 2.55) if l1 and not brick and r.random() < .55 else ('brick', lowc, .6) if l1 and not brick else None, porchp=.22, canopyp=.35, gab=False, frame=fr, panels=lowc if l1 and not brick else None)
    if t == 'T': return two_storey(c, a0, a1, t0, t1, m, mat=mat, col=col, unit=6.2 if L > 8 else max(5, L), eaves=5.05, pitch=.60, roofc=V(_P7(pr.choice(['6e6155', '7a5a48', '5f574e', '8a5a46']))[0], r, .08), chmat=pr.choice(['brick', 'harl']), chcol=lowc, wfront=2.0, porchp=.16, canopyp=.5, wtype=('win4', 'win3'), low=('brick', lowc, .55) if l1 else None, frame=fr)
    if t == 'N': return two_storey(c, a0, a1, t0, t1, m, mat='harl', col=V(_P7(r.choice(['eceae4', 'f0eee9', 'e8e4da']))[0], r, .02), unit=L if L < 11 else L / 2, eaves=5.1, pitch=.86, roofmat='slate', roofc=V(_P7(pr.choice(['5b5e63', '63605c', '7a4f44']))[0], r, .05), chim=None, wfront=1.7, wtype=('win3', 'win2'), low=None, porchp=.10, canopyp=.95, gab=None, frame=UP, base=(.30, .30, .29))
    c.b = dict(b, v7=col); return k_c30(c, a0, a1, t0, t1, m)
def k_chal(c, a0, a1, t0, t1, m, mat, col, low, rc, frame):
    """two rooms up in a tall tiled roof, lit by one long tile-hung box right across the front and another across the back"""
    W = c.w; r = c.r; L, D_ = a1 - a0, t1 - t0; E = 2.72; f, y, lo = c.box4(a0, a1, t0, t1, E, mat, col); F, Rr, B, Lf = f; c.wall = col; n = split(L, 6.2) if L > 9.6 else 1; w = L / n; g = lo + .14; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(n)]; rs = min(4.9, D_ / 2 * 1.10); sl = rs / (D_ / 2); e = lo + E; GC, GM = (col, mat)
    if low is not None:
        if r.random() < .75: F.zone(0, 0, L, lo + E, 'brick', low)
        if r.random() < .35: [q.zone(0, 0, q.W, lo + E, 'brick', low) for q in (Rr, Lf, B)]
    for q in f: q.zone(0, 0, q.W, lo + .18, 'plain', (.2, .19, .18))
    hc = V(_P7(random.Random(c.b['street'] + str(int(c.b['cen'][1]) // 30)).choice(['5f5046', '6a584c', '58524b', '76564a', '4e4945']))[0], r, .05)
    for i in range(n):
        u = i * w; flip = i % 2 == 1 if n > 1 else c.b['id'] % 2; X = lambda x, ww: u + (w - x - ww if flip else x); pf = m and r.random() < .22 and w > 5 and porch(c, F, X(.55, .95) + .48, g, 1.9, 1.2, 'brick', low or BRND, rc, r.random() < .5)
        if not pf: door(c, F, X(.55, .95), g, step=True) and F.holes.append((X(1.56, .35), g + .1, X(1.56, .35) + .35, g + 2.05)) or 1; F.q('glass', X(1.56, .35), g + .1, X(1.56, .35) + .35, g + 2.05, -.05, (0, 0, 0), 0, uv=[(.5, .5)] * 4, dens=5) if not pf and F.holes and F.holes[-1][1] == g + .1 else None
        wl = min(2.6, w * .42); window(c, F, X(w - wl - .55, wl), g + .72, wl, 1.38, 'win4', 'live', frame, low or col); v = lambda x, ww: L - (u + x + ww); door(c, B, v(.6, .9), g, .9, light=False); window(c, B, v(1.9, 1.2), g + .95, 1.2, 1.1, 'win2', 'kit', frame); window(c, B, v(w - 2.4, 1.8), g + .75, 1.8, 1.3, 'win3', 'live', frame)
    ends = [c.open(q, q.W / 2, 2) for q in (Lf, Rr)]
    for q, z in ((Lf, ends[0]), (Rr, ends[1])):
        if z: window(c, q, q.W * .30, g + .95, .8, 1.05, 'win1', 'kit', frame); gwin(c, q, q.W * .5, e + .35, frame) if r.random() < .6 else None; r.random() < .6 and c.w.put('metre', q.P(q.W * .85, lo + .55, 0), q.U[[0, 2]], S, S)
    for q in f: q.finish()
    [gable(c, q, rs, GM, GC) for q in (Lf, Rr)]; l0 = roof(c, F, D_, e, rs, .36, .10, 'tile', rc); gutter(c, B, -.1, L + .1, l0, .36); P = F.P
    for G in (F, B):                                                            # the long boxes
        d0, d1 = (.35 if ends[0 if G is F else 1] else .0), L - (.35 if ends[1 if G is F else 0] else .0); v0 = e + .42; v1 = e + 2.62; zf = -.42 / sl + .12; zb = -(v1 - e) / sl; Q = G.P; K = Frame(W, Q(d0, 0, zf)[[0, 2]], Q(d1, 0, zf)[[0, 2]], Q(0, 0, 0)[1], v1, 'tile', hc, .4, 8); K.lo = lo; K.holes.append((-.1, -.1, K.W + .1, v0)); keep = c.me, c.nb; c.me = Polygon(); c.nb = Polygon(); nn = max(1, round(K.W / w)); ww = K.W / nn
        for i in range(nn): [window(c, K, i * ww + ww * x - q_ / 2, v0 + .42, q_, 1.22, 'win3' if q_ > 1.5 else 'win2', 'bed', frame) for x, q_ in ((.28, min(1.7, ww * .32)), (.74, min(1.4, ww * .28)))]
        c.me, c.nb = keep; K.finish()
        for x, s_ in ((0, -1), (K.W, 1)):
            if (x == 0 and d0 == 0) or (x > 0 and d1 == L): continue
            t_ = [K.P(x, v0 - .05, 0), K.P(x, v1, 0), K.P(x, v1, zb - zf)]; W.poly('tile', t_ if s_ > 0 else t_[::-1], hc, dirt=.4, dens=6, two=True)
        o = .14; x0, x1 = (-o if d0 else 0), K.W + (o if d1 < L else 0); up = lambda z: z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1]; W.poly('felt', up([K.P(x0, v1 + .05, .16), K.P(x1, v1 + .05, .16), K.P(x1, v1 + .16, zb - zf - .1), K.P(x0, v1 + .16, zb - zf - .1)]), (.085, .085, .09), dens=5); K.box('trim', x0, x1, v1 - .20, v1 + .08, 0, .16, UP, .3, 'flrtu', dens=6)
    if (n > 1 or c.party(a0, a1, t0, t1)) and r.random() < .9: chimney(c, F, L / 2 if n > 1 else (0.3 if not ends[0] else L - .3), -D_ / 2, e + rs - .55, 1.15, 1.2, .6, 'harl', V(_P7(r.choice(CHM7))[0], r), 2, along=False)
    r.random() < .5 and c.w.put('aerial', F.P(r.uniform(.3, .7) * L, e + rs, -D_ / 2), F.U[[0, 2]], S, S); pipe(c, F, .2, lo, e - .2); c.xm and c.rn.random() < .72 and c.open(F, L / 2, 3) and eaves_lights(c, F, .1, L - .1, l0, .36); return f, lo, e, rs
