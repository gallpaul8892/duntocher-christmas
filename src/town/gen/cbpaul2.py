# ================================================= The pictures of 30 December, second half: the fire station bend at Hardgate, and Kilbowie Road from the canal to Montrose Street (exec'd after cbpaul.py)
def slabroof(c, pts, H, y, mat='felt', col=(.13, .135, .14)): cap_(c, pts, y + KH + H * S, mat, col)
def bcol(c, F, u, v, w, h, col, d=.02, mat='trim', dirt=.2): F.box(mat, u, u + w, v, v + h, 0, d, col, dirt, 'flrtu', dens=6)
def liftdoor(c, F, u, w, h, col, dep=.18):
    """an up-and-over door as tall as an engine: ribbed panels and a row of small windows"""
    lo = F.lo; F.holes.append((u, 0, u + w, lo + h)); W = c.w; d = -dep; n = 8
    for i in range(n): a, b = lo + h * i / n, lo + h * (i + 1) / n; W.poly('trim', [F.P(u, a, d), F.P(u + w, a, d), F.P(u + w, b - .035, d), F.P(u, b - .035, d)], tuple(x * (1.0 - .03 * (i % 2)) for x in col), dirt=.25, dens=6); W.poly('trim', [F.P(u, b - .035, d - .015), F.P(u + w, b - .035, d - .015), F.P(u + w, b, d - .015), F.P(u, b, d - .015)], tuple(.5 * x for x in col), dens=5)
    for x, s_ in ((u, 1), (u + w, -1)): t = [F.P(x, 0, d), F.P(x, 0, 0), F.P(x, lo + h, 0), F.P(x, lo + h, d)]; W.poly('trim', t[::-1] if s_ > 0 else t, (.60, .59, .55), dirt=.4, dens=5)
    W.poly('trim', [F.P(u, lo + h, d), F.P(u, lo + h, 0), F.P(u + w, lo + h, 0), F.P(u + w, lo + h, d)][::-1], (.45, .44, .41), dens=4)
    for i in range(4): x = u + w * (i + .5) / 4 - .27; W.poly('trim', [F.P(x - .04, lo + h * .385, d + .008), F.P(x + .58, lo + h * .385, d + .008), F.P(x + .58, lo + h * .385 + .30, d + .008), F.P(x - .04, lo + h * .385 + .30, d + .008)], (.02, .021, .024), dens=6); F.q('glass', x, lo + h * .385 + .03, x + .54, lo + h * .385 + .27, d + .014, (.6, .5, .3) if NIGHT and c.r.random() < .7 else (0, 0, 0), 0, uv=[(SG['inight'][0] + .01, SG['inight'][1] + .01)] * 4, dens=6)
CRM, BKC, BKS = (.60, .565, .47), (.036, .043, .054), (.018, .021, .027)
@landm(1164570477)
def l_firest(c):
    """Clydebank fire station: a black-clad wing and tower block, cream offices with a band of dark windows above, five red doors"""
    W = c.w; y = min(q[2] for q in c.b['seg']); y = float(np.mean([hgt.h1(*p) for p in ((519.5, 326), (518.6, 336), (518.0, 346))])) + .02; lo = 1.1; r = c.r
    A, B, C_, D = (522.9, 323.4), (520.7, 347.5), (541.9, 349.6), (544.0, 326.0); H_ = 5.55; fr = walls(c, [A, B, C_, D], H_ + .30, 'harl', CRM, y, 7); F = fr[0]; L = F.W; off = 10.0; pw = .42; n = 5; w = (L - off - .9 - n * pw) / n
    # the engine bays
    for i in range(n): liftdoor(c, F, off + pw * .5 + i * (w + pw), w, 4.25, (.50, .034, .030)); NIGHT and W.pts.append((F.P(off + pw + (i + .5) * (w + pw), lo + 4.9, 1.2), (1., .86, .66), 1.0))
    [F.box('harl', off + pw * .5 + i * (w + pw) - pw + .06, off + pw * .5 + i * (w + pw) - .06, lo, lo + 5.0, 0, .10, (.66, .63, .55), .4, 'flr', dens=6) for i in range(n + 1)]; F.box('harl', off - .2, L + .03, lo + 4.55, lo + 5.05, 0, .12, (.66, .63, .55), .35, 'flrtu', dens=6)
    # offices below, dark glass and black panels above
    F.zone(0, lo + 3.55, off - .4, lo + H_ + .3, 'trim', BKC); F.box('harl', 0, off - .3, lo + 3.25, lo + 3.62, 0, .10, (.64, .61, .53), .4, 'flrtu', dens=6); glaze(c, F, .35, lo + 3.95, 6.1, 1.25, 4, 'ioff', .4, (.05, .055, .065), .08, lc=COOL, mul=.05); F.box('trim', 6.8, off - .5, lo + 3.95, lo + 5.2, 0, .03, (.055, .062, .075), .2, 'flrtu', dens=6)
    door(c, F, .55, lo + .05, 1.0, 2.15, (.05, .052, .06)); [glaze(c, F, u, lo + .95, 1.05, 1.35, 1, 'ioff', .5, (.12, .13, .15), .12, lc=COOL, mul=.06) for u in (2.7, 4.9, 7.6)]; bcol(c, F, 4.05, lo + 1.0, .62, .40, (.03, .09, .34)); bcol(c, F, 1.75, lo + 1.35, .55, .5, (.60, .62, .64)); [F.box('metal', off - .15 + (L - off - .5) * k, off + .20 + (L - off - .5) * k, lo + .5, lo + .95, .10, .24, (.45, .45, .44), .3, 'flrtu', dens=6) for k in (0, 1)]
    for G in fr[1:]:
        G.zone(0, lo + 4.3, G.W, G.H, 'trim', BKC); rows(c, G, lo, lo + 3.2, 3.2, 1.3, 1.1, 3.6, 'win2', 'live', (.12, .13, .15), 1.2)
    for G in fr: G.box('trim', -.05, G.W + .05, lo + H_ + .05, lo + H_ + .34, -.3, .16, (.045, .050, .060), .3, 'flrtu', dens=5)
    fin(fr); slabroof(c, [A, B, C_, D], H_ + .02, y)
    # the black wing pointing at the road
    P = [(518.0, 319.4), (517.6, 323.4), (523.4, 324.0), (523.8, 320.0)]; wg = walls(c, P, 6.35, 'trim', BKC, y, 7); G = wg[0]
    for q in wg[:1] + wg[3:]: seams(q, [q.W * k / max(2, round(q.W / .30)) for k in range(1, max(2, round(q.W / .30)))], [], BKS)
    sign3(c, G, 'fstn', G.W - 1.75, lo + 1.75, 1.35, .92, .03, .3); G.box('trim', G.W * .52, G.W * .52 + .32, lo + 3.4, lo + 3.62, 0, .22, (.66, .67, .66), .2, 'flrtu', dens=6); NIGHT and W.pts.append((G.P(G.W * .52, lo + 3.3, .8), COOL, 1.2))
    wg[1].zone(0, 0, wg[1].W, wg[1].H, 'harl', CRM); glaze(c, wg[1], 1.2, lo + 3.3, wg[1].W - 2.4, 1.1, 3, 'ioff', .3, (.05, .055, .065), .08, lc=COOL, mul=.06)
    for q in wg: q.box('trim', -.06, q.W + .06, lo + 6.15, lo + 6.42, -.25, .12, (.50, .51, .52), .3, 'flrtu', dens=6)
    fin(wg); slabroof(c, P, 6.2, y)
    # the taller block behind, clad in black too, with its row of small white windows
    T = [(524.2, 320.2), (523.6, 326.9), (543.0, 328.8), (543.5, 322.1)]; tb = walls(c, T, 9.75, 'trim', BKC, y, 6)
    for q in tb: k_ = max(2, round(q.W / .6)); seams(q, [q.W * k / k_ for k in range(1, k_)], [], BKS); q.box('trim', -.05, q.W + .05, lo + 9.5, lo + 9.8, -.25, .10, (.07, .076, .088), .3, 'flrtu', dens=5)
    for q in (tb[1], tb[3]): [(q.holes.append((u, lo + 6.6, u + 1.0, lo + 7.6)), glaze(c, q, u, lo + 6.6, 1.0, 1.0, 1, 'ioff', .4, UP, .06, lc=COOL, mul=.10)) for u in [2.0 + 1.75 * k for k in range(int((q.W - 3.5) / 1.75))] if q is tb[1] or not 9 < u < 14]
    [window(c, tb[3], 2 + 2.6 * k, lo + 1.0, 1.4, 1.2, 'win2', 'live', UP) for k in range(int((tb[3].W - 4) / 2.6))]; fin(tb); slabroof(c, T, 9.55, y); top = y + KH + 9.55 * S; m = np.array([526.4, 325.0]); at = lambda h, a=0, b=0: (m[0] + a * S, top + h * S, m[1] + b * S)
    W.cyl('metal', at(0), at(6.4), .05 * S, .025 * S, (.30, .31, .32), 6, dens=4); [(W.cyl('metal', at(h, -.75), at(h, .75), .016 * S, .016 * S, (.34, .35, .36), 4, dens=3, occ=False), [W.cyl('metal', at(h - .45, a), at(h + .45, a), .012 * S, .012 * S, (.34, .35, .36), 4, dens=3, occ=False) for a in (-.75, .75)]) for h in (1.6, 2.5, 3.4)]
    # the little brick chimney over the bays
    m2 = F.P(off + 1.2, 0, -4.5)[[0, 2]]; q0 = np.array([.95, .1]); G2 = Frame(W, m2 - np.array([.1, -.995]) * .7 * S * -1, m2 + np.array([.1, -.995]) * .7 * S * -1, y + KH + H_ * S, 1, 'brick', (.20, .10, .07)); G2.box('brick', 0, 1.4, 0, 1.5, -1.1, 0, (.20, .10, .07), .5, 'flrt', dens=6); W.poly('brick', [G2.P(1.4, 0, -1.1), G2.P(0, 0, -1.1), G2.P(0, 1.5, -1.1), G2.P(1.4, 1.5, -1.1)], (.20, .10, .07), dens=5); G2.box('plain', -.1, 1.5, 1.5, 1.68, -1.2, .1, (.30, .29, .27), .5, 'flrt', dens=5)
    # the last bay in the row steps out a little, with a flat canopy over the engines' door sill lights
    return c
@landm(1164570481)
def l_drill(c):
    """the drill tower: five storeys of red brick with an open window on each floor and a grey cap, and the store at its foot"""
    W = c.w; y = float(hgt.h1(560.6, 346.6)); lo = 1.1; BRK = (.300, .092, .060); P = [(558.9, 344.6), (558.9, 348.2), (562.4, 348.2), (562.4, 344.6)]; fr = walls(c, P, 14.2, 'brick', BRK, y, 6); r = c.r
    for i, F in enumerate(fr):
        [F.box('plain', -.03, F.W + .03, lo + v, lo + v + .22, 0, .05, (.40, .39, .37), .5, 'flrtu', dens=5) for v in (2.75, 5.55, 8.35, 11.15)]; F.box('plain', -.12, F.W + .12, lo + 13.6, lo + 14.25, -.3, .14, (.34, .34, .33), .5, 'flrtu', dens=5)
        if i in (0, 2): [(F.zone(1.2, lo + v, 3.4, lo + v + 1.9, 'plain', (.050, .052, .056)), F.box('metal', 1.2, 3.4, lo + v + .95, lo + v + 1.02, .02, .06, (.45, .10, .07), .3, 'flrtu', dens=5)) for v in (3.2, 6.0, 8.8, 11.55)]
        F.zone(1.6, 0, 2.7, lo + 2.1, 'plain', (.24, .035, .030)) if i == 0 else None
    fin(fr); slabroof(c, P, 14.0, y); W.solids.append([list(p) for p in P])
    Q = [(562.4, 345.2), (562.4, 351.4), (565.4, 351.0), (564.7, 345.0)]; g = walls(c, Q, 2.5, 'brick', (.21, .12, .085), y, 5); [q.box('trim', -.05, q.W + .05, lo + 2.3, lo + 2.55, -.2, .1, (.10, .105, .11), .3, 'flrtu', dens=5) for q in g]; fin(g); slabroof(c, Q, 2.4, y); return c
@landm(1164570479)
def l_fireback(c):
    """the block behind the station: black boarding above, grey block below, white windows in a row on the north side"""
    W = c.w; y = min(q[2] for q in c.b['seg']); lo = 1.1; P = [(564.1, 315.2), (548.9, 314.3), (548.3, 323.4), (563.5, 324.4)]; fr = walls(c, P, 7.35, 'trim', BKC, y, 6)
    for i, F in enumerate(fr):
        k_ = max(2, round(F.W / .5)); seams(F, [F.W * k / k_ for k in range(1, k_)], [], BKS, lo + 3.0); F.zone(0, 0, F.W, lo + 3.0, 'plain', (.33, .325, .31)); F.box('trim', -.05, F.W + .05, lo + 7.1, lo + 7.42, -.25, .10, (.07, .076, .088), .3, 'flrtu', dens=5); n = int((F.W - 1.6) / 1.55)
        for k in range(n):
            u = .9 + 1.55 * k
            if i % 2 or k in (7, 9): c.r.random() < .5 and window(c, F, u, lo + 4.4, 1.0, 1.1, 'win1', 'live', UP); continue
            glaze(c, F, u, lo + 4.5, 1.0, .95, 1, 'ioff', .4, UP, .06, lc=COOL, mul=.11); k % 2 == 0 and window(c, F, u, lo + .95, 1.2, 1.1, 'win2', 'live', UP)
    fin(fr); slabroof(c, P, 7.15, y); return c
@landm(1164570515)
def l_lockups(c):
    """five lock-ups in a row, every door its own colour"""
    W = c.w; y = min(q[2] for q in c.b['seg']); lo = 1.1; P = [(558.6, 302.2), (550.4, 302.4), (550.4, 306.0), (558.6, 305.7)]; fr = walls(c, P, 2.35, 'plain', (.30, .295, .28), y, 6); F = fr[0]; w = F.W / 5
    for i, col in enumerate(((.045, .13, .10), (.45, .45, .44), (.36, .14, .19), (.12, .115, .115), (.40, .40, .39))): u = i * w + .16; F.zone(u, 0, u + w - .32, lo + 2.05, 'trim', col); seams_ = [F.box('trim', u + (w - .32) * k / 9 - .01, u + (w - .32) * k / 9 + .01, lo, lo + 2.05, 0, .012, tuple(.6 * x for x in col), .3, 'f', dens=5) for k in range(1, 9)]; F.box('plain', i * w - .10, i * w + .10, lo, lo + 2.3, 0, .06, (.34, .33, .31), .5, 'flrt', dens=5)
    [q.box('trim', -.06, q.W + .06, lo + 2.15, lo + 2.42, -.2, .12, (.13, .13, .135), .3, 'flrtu', dens=5) for q in fr]; fin(fr); slabroof(c, P, 2.25, y); return c
# ---------------------------------------- the houses round the bend
GBK, DSH = (.345, .325, .285), (.43, .42, .395)
def bow(c, F, u, v, w, h, out=.42, frame=UP, sill=UP, use='inight'):
    """a shallow five-sided bow window with a white apron and a little lead roof"""
    e = w * .22; P = [(u, 0.), (u + e, out), (u + w - e, out), (u + w, 0.)]; g0 = F.P(0, 0, 0)[1]
    for (a, da), (b, db) in zip(P, P[1:]): G = Frame(c.w, F.P(a, 0, da)[[0, 2]], F.P(b, 0, db)[[0, 2]], g0, v + h + .14, 'trim', sill, .3, 8); G.lo = F.lo; G.holes.append((-.1, -.1, G.W + .1, v - .42)); glaze(c, G, .04, v, G.W - .08, h, 1 if b - a < w * .4 else 2, use, .5, frame, .06, rail=h * .70, lc=WRM, mul=.07); G.finish()
    for vv, up_ in ((v + h + .14, 1), (v - .42, 0)): q = [F.P(a, vv, d) for a, d in P]; c.w.poly('trim', q if up_ else q[::-1], tuple(.7 * x for x in sill) if not up_ else (.16, .16, .165), dirt=.4, dens=5)
    F.holes.append((u + .04, v, u + w - .04, v + h))
def l_kbsemi(c):
    """a pair of semis on the Kilbowie Road bend: roughcast or brick, gabled roof along the street, each half as its owner left it"""
    W = c.w; r = c.r; o = KBS[c.b['id']]; reface(c, o['d']); a0, a1, t0, t1 = bbox(c); a0, a1, t0, t1 = o.get('box', (a0, a1, t0, t1)); y = min(q[2] for q in c.b['seg']); H_ = o.get('h', 5.2); L = a1 - a0; hv = L / len(o['halves']); lo = 1.1
    for i, hf in enumerate(o['halves']):
        x0, x1 = a0 + i * hv, a0 + (i + 1) * hv; mat, col, sty, rc = hf[:4]; f, _, lo = c.box4(x0, x1, t0, t1, H_, mat, col, dens=(9, 6, 6, 6), y=y); F, Rr, B, Lf = f; w = F.W; c.splits.append((x0, x1)); fl = i % 2 == 1; X = lambda u, ww: w - u - ww if fl else u; g = lo + .10; c.wall = col
        if sty == 'panel':                                                      # a tall white panel, window over window, and a flat-roofed door
            u = X(w - 2.75, 2.0); F.zone(u - .1, g + .5, u + 2.1, g + 5.0, 'trim', hf[4] if len(hf) > 4 else UP); window(c, F, u, g + .75, 2.0, 1.35, 'win3', 'live'); window(c, F, u, g + 3.35, 2.0, 1.25, 'win3', 'bed'); door(c, F, X(.75, .95), g, wall=col, col=r.choice([(.62, .62, .60), (.05, .055, .07)])); window(c, F, X(.75, 1.05), g + 3.4, 1.05, 1.15, 'win2', 'bed'); q = sorted((X(.45, 0), X(2.15, 0))); F.box('trim', q[0], q[1], g + 2.35, g + 2.62, 0, .85, (.24, .24, .245) if i else (.20, .07, .05), .3, 'flrtu', dens=6)
        elif sty == 'bow':
            bow(c, F, X(w - 3.55, 2.9), g + .80, 2.9, 1.35); bow(c, F, X(w - 3.4, 2.6), g + 3.45, 2.6, 1.2); door(c, F, X(.75, .95), g, wall=col, col=(.05, .055, .07)); window(c, F, X(2.05, .55), g + 1.1, .55, .95, 'win1', 'bath'); F.box('trim', *sorted((X(.45, 0), X(1.95, 0))), g + 2.32, g + 2.50, 0, .55, UP, .3, 'flrtu', dens=6)
        elif sty == 'clad':                                                     # blue-grey boards and a porch with a tiled lean-to roof
            [F.box('trim', 0, w, lo + v, lo + v + .015, 0, .014, tuple(.6 * x for x in col), .3, 'f', dens=5) for v in np.arange(.2, H_, .22)]; window(c, F, X(w - 2.9, 2.4), g + .85, 2.4, 1.35, 'win3', 'live'); window(c, F, X(w - 2.8, 2.2), g + 3.45, 2.2, 1.25, 'win3', 'bed'); porch(c, F, X(1.75, 0), g, 2.6, 1.4, 'trim', col, rc, False)
        else:                                                                    # plain roughcast with a brick base and a lean-to over the door
            F.zone(0, 0, w, lo + 1.0, 'brick', (.19, .085, .055)) if sty == 'brick' else None; window(c, F, X(w - 2.9, 2.2), g + .85, 2.2, 1.35, 'win3', 'live', (.12, .05, .035) if i else UP); window(c, F, X(w - 2.8, 2.0), g + 3.45, 2.0, 1.25, 'win3', 'bed', (.12, .05, .035) if i else UP); porch(c, F, X(1.45, 0), g, 2.1, 1.1, mat, col, rc, False); window(c, F, X(.9, .9), g + 3.55, .9, 1.0, 'win1', 'bath')
        for G, on in ((Lf, i == 0), (Rr, i == len(o['halves']) - 1)): on and [window(c, G, G.W * t - .3, g + v, .6, .9, 'win1', 'bath') for t, v in ((.32, 3.7), (.58, .9))]
        [window(c, B, w * t - .6, g + v, 1.3, 1.2, 'win2', 'kit') for t in (.3, .72) for v in (.85, 3.4)]; fin(f); [gable(c, q, o.get('rise', 2.7), 'dash' if sty in ('bow', 'clad', 'rough', 'brick') else mat, col if sty != 'clad' else DSH) for q, on in ((Lf, i == 0), (Rr, i == len(o['halves']) - 1)) if on]; roof(c, F, Rr.W, lo + H_, o.get('rise', 2.7), .32, .14 if len(o['halves']) == 1 else .02, 'tile', rc, vcol=UP); gutter(c, B, 0, w, lo + H_ - .1, .32)
    if len(o['halves']) > 1: chimney(c, F, 0, -Rr.W / 2, lo + H_ + o.get('rise', 2.7) - .35, 1.15, 1.2, .62, 'dash', (.30, .28, .25), 3)
    if o.get('solar'): D_ = Rr.W; sl = o.get('rise', 2.7) / (D_ / 2); p0 = lambda u, t: F.P(u, lo + H_ + t * sl + .09, -t); [W.poly('glass', [p0(u, .7), p0(u + .98, .7), p0(u + .98, 2.4), p0(u, 2.4)], (0, 0, 0), uv=[(0, 0), (.02, 0), (.02, .02), (0, .02)], dens=4) for u in (F.W * .12 + k * 1.03 for k in range(3))]
    return c
BRT_, DGT = (.115, .090, .070), (.085, .088, .092)
KBS = {1164570513: dict(d=(-.906, -.424), rise=3.0, halves=[('brick', GBK, 'panel', BRT_), ('brick', GBK, 'panel', DGT)]), 1164570514: dict(d=(-.04, -.999), rise=3.0, halves=[('brick', GBK, 'panel', BRT_, (.03, .032, .036)), ('brick', GBK, 'panel', BRT_)]),
       1164570511: dict(d=(-.163, -.987), rise=2.5, solar=1, halves=[('harl', (.66, .65, .62), 'bow', BRT_), ('trim', (.20, .225, .265), 'clad', BRT_)][::-1]), 1164570509: dict(d=(-.196, -.981), rise=2.7, halves=[('dash', DSH, 'rough', BRT_), ('harl', (.60, .585, .54), 'brick', BRT_)]), 1164570507: dict(d=(-.155, -.988), rise=2.7, halves=[('dash', (.45, .42, .38), 'brick', BRT_), ('dash', DSH, 'rough', BRT_)])}
for _i in KBS: LANDM[_i] = l_kbsemi
@landm(1164570512)
def l_kbgable(c):
    """the detached one with its gable to the road: grey roughcast above, red brick below, a big window beside the porch"""
    W = c.w; reface(c, (-.031, -1.)); a0, a1, t0, t1 = bbox(c); y = min(q[2] for q in c.b['seg']); f, y, lo = c.box4(a0, a1, t0, t1, 5.3, 'dash', DSH, dens=(9, 6, 6, 6), y=y); F, Rr, B, Lf = f; w = F.W; g = lo + .1
    [q.zone(0, 0, q.W, lo + 2.55, 'brick', (.235, .105, .070)) for q in f]; window(c, F, w - 3.35, g + .7, 2.9, 1.55, 'win3', 'live'); window(c, F, w / 2 - 1.15, g + 3.35, 2.6, 1.35, 'win3', 'bed'); window(c, F, .55, g + 1.1, .75, 1.05, 'win1', 'bath'); door(c, F, 1.95, g, .95, 2.08, (.10, .07, .05)); F.box('trim', 1.6, 3.3, g + 2.35, g + 2.5, 0, .6, (.17, .16, .155), .3, 'flrtu', dens=6)
    [window(c, B, w * t - .6, g + v, 1.3, 1.2, 'win2', 'kit') for t in (.3, .72) for v in (.85, 3.4)]; [window(c, q, q.W * .5, g + 3.5, .8, 1.0, 'win1', 'bath') for q in (Rr, Lf)]; fin(f); pitched(c, f, lo + 5.3, 2.15, 'tile', BRT_, .3, 't', vcol=(.40, .40, .36), fasc=True); return c
# ---------------------------------------- the funeral director's opposite: long, low and white under one deep fascia, dug into the bank
@landm(9100000011)
def l_harvey(c):
    W = c.w; r = c.r; y = float(np.mean([hgt.h1(*p) for p in ((520, 264), (532, 264.5), (545, 264))])) - KH + .04; lo = 1.1; WHT_ = (.60, .60, .585); RDS = tuple(SG4['harv'][5])
    M = [(514.6, 256.0), (518.0, 261.2), (551.8, 261.2), (552.2, 257.2), (541.0, 256.6), (541.0, 252.0), (536.0, 251.6), (536.0, 256.2), (524.6, 256.2), (524.6, 249.0), (519.4, 249.0), (519.2, 254.8)]; H_ = 3.15; fr = walls(c, M, H_, 'harl', WHT_, y, 6); F = fr[1]; L = F.W
    # the front: a blank white end, two garage doors, then glass and panels set back under the canopy
    F.zone(0, 0, 2.6, H_ + lo, 'harl', WHT_); window(c, F, .8, lo + 1.75, .8, .55, 'win1', 'bath', UP); door(c, fr[0], fr[0].W * .5, lo + .05, 1.0, 2.1, (.42, .43, .44))
    for u in (3.0, 6.3): F.holes.append((u, lo + .02, u + 2.9, lo + 2.3)); [W.poly('trim', [F.P(u, lo + .02 + .19 * k, -.14), F.P(u + 2.9, lo + .02 + .19 * k, -.14), F.P(u + 2.9, lo + .19 * (k + 1), -.12), F.P(u, lo + .19 * (k + 1), -.12)], (.40, .41, .42), dirt=.4, dens=6) for k in range(12)]; [W.poly('trim', [F.P(x, lo, -.14), F.P(x, lo, 0), F.P(x, lo + 2.3, 0), F.P(x, lo + 2.3, -.14)], (.5, .5, .49), dens=4, two=True) for x in (u, u + 2.9)]
    x = 10.2; plan = [('w', 3.2), ('p', 1.4), ('g', 4.4), ('p', 1.2), ('g', 3.4), ('d', 2.2), ('p', 2.0), ('g', 4.6), ('p', 1.2), ('g', 3.8), ('d', 1.6)]
    for k, wd in plan:
        if k == 'g': glaze(c, F, x + .1, lo + .35, wd - .2, 1.95, max(2, round(wd / 1.1)), 'inight', .7, UP, .16, lc=WRM, mul=.07)
        elif k == 'w': [glaze(c, F, x + .2 + i * 1.5, lo + 1.0, 1.2, 1.1, 1, 'inight', .4, UP, .12, lc=WRM, mul=.08) for i in range(2)]
        elif k == 'd': glaze(c, F, x + .1, lo + .04, wd - .2, 2.26, 2, 'inight', .8, UP, .16, door=0, lc=WRM, mul=.08); lantern(c, F, x - .25, lo + 1.7); lantern(c, F, x + wd + .25, lo + 1.7); c.doors.append((F.P(x + wd / 2, 0, 0)[[0, 2]], F.N[[0, 2]].copy(), True))
        else: F.zone(x, lo, x + wd, lo + 2.35, 'plain', (.50, .47, .40))
        x += wd
    F.box('trim', 2.5, x + .3, lo + 2.36, lo + 3.28, 0, 1.35, (.62, .625, .62), .35, 'flrtu', dens=7); F.box('metal', 2.4, x + .4, lo + 3.28, lo + 3.36, -.4, 1.42, (.30, .31, .32), .4, 'flrt', dens=5)
    for n_, u, w_, h_ in (('harvh', 8.0, 2.4, .78), ('harvs', 19.4, 2.5, .78), ('harv', 22.4, 5.0, .80), ('harvs', 28.4, 2.5, .78), ('harvh', x - 2.4, 2.1, .70)): F.box('trim', u - .03, u + w_ + .03, lo + 2.42, lo + 2.42 + h_, 1.35, 1.40, RDS, .2, 'flrtu', dens=7); sign3(c, F, n_, u, lo + 2.42 + (h_ - w_ * .84 / 5.2 if n_ == 'harv' else 0), w_, h_, 1.41, .5)
    [W.cyl('trim', F.P(u, lo - .2, 1.15), F.P(u, lo + 2.4, 1.15), .05 * S, .05 * S, (.10, .10, .105), 6, dens=4) for u in (13.0, 17.8, 25.0, 30.6, 36.0)]
    # the white screen wall at the uphill end, with its iron gate
    F.zone(x + .4, 0, L, H_ + lo, 'harl', (.52, .52, .50)); F.box('trim', x + 1.4, x + 2.5, lo + .1, lo + 2.1, 0, .03, (.03, .031, .034), .2, 'flrtu', dens=6)
    for G in fr:
        if G is None or G is F: continue
        G.box('trim', -.05, G.W + .05, lo + H_ - .3, lo + H_ + .04, -.2, .06, (.42, .43, .43), .4, 'flrtu', dens=5)
    fin([q for q in fr if q]); slabroof(c, M, H_ - .02, y, col=(.22, .225, .23))
    K = [(510.9, 250.0), (514.6, 256.0), (519.2, 256.0), (519.5, 250.0)]; kb = walls(c, K, 4.7, 'harl', (.55, .55, .535), y, 6); [(q.box('trim', -.06, q.W + .06, lo + 4.45, lo + 4.78, -.2, .12, (.36, .37, .37), .4, 'flrtu', dens=5), q.W > 5 and window(c, q, q.W * .5, lo + 2.9, 1.3, .6, 'win2', 'bath', UP)) for q in kb]; fin(kb); slabroof(c, K, 4.5, y, col=(.22, .225, .23)); NIGHT and [W.pts.append((F.P(u, lo + 2.2, .7), (1, .82, .58), .9)) for u in (14, 20, 24.5, 30, 35)]
    return c
