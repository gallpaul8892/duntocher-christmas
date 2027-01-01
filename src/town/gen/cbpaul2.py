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
# ---------------------------------------- the Clyde Shopping Centre as it looks from Kilbowie Road
_ms = open(HERE + '/cbfronts.py').read(); _ms = _ms[_ms.index("def l_mall3(c):"):]; _ms = _ms[:_ms.index("\n@landm(")] if "\n@landm(" in _ms else _ms
_ms = _ms[:_ms.index("\n# ----")] if "\n# ----" in _ms else _ms
_ms = _ms.replace("def l_mall3(c):", "def l_mall4(c):").replace("    def west(c, F, lo, top):", "    def west(c, F, lo, top):\n        if mallwest(c, F, lo, top): return\n        return west0(c, F, lo, top)\n    def west0(c, F, lo, top):", 1)
_ms = _ms.replace("        if not outer: F.zone(0, 0, F.W, F.H, 'clad', (.52, .53, .53)); return\n", "        if not outer: F.zone(0, 0, F.W, F.H, *mallstep(F)); return\n")
_i = _ms.index("        if abs(m[0] - 562) < 14"); _ms = _ms[:_i] + "        if abs(m[0] - 562) < 14 and abs(m[2] - 1425) < 12 and nx < -.6: F.zone(0, 0, F.W, F.H, 'clad', WCL); return\n" + _ms[_ms.index("\n", _i) + 1:]
_i = _ms.index("    for a0, a1, t0, t1, al in"); _ms = _ms[:_i] + "    mallroof(c, y + KH)\n    mallfront(c, y + KH)\n"
GLG, RIBW = (.27, .40, .365), (.62, .645, .64)
def mallstep(F):
    m = F.P(F.W / 2, 0, 0); x, z = m[0], m[2]
    if x < 578 and 1470 < z < 1520: return 'brick', (.034, .030, .031)
    if x < 582 and z > 1585: return 'brick', (.285, .170, .066)
    return 'clad', (.52, .53, .53)
def opening(c, F, u, v, w, h, d=.5, col=(.012, .012, .014)):
    """a deep black doorway"""
    F.zone(u, v, u + w, v + h, 'trim', col); F.box('brick', u - .10, u, v, v + h, 0, .05, tuple(.8 * x for x in F.col), .4, 'flr', dens=5); F.box('brick', u + w, u + w + .10, v, v + h, 0, .05, tuple(.8 * x for x in F.col), .4, 'flr', dens=5); F.box('plain', u - .1, u + w + .1, v + h, v + h + .12, 0, .06, (.30, .29, .27), .4, 'flrtu', dens=5)
def mallwest(c, F, lo, top):
    """the back of the centre along the service road, a stretch at a time"""
    m = F.P(F.W / 2, 0, 0); x, z = m[0], m[2]; nx, nz = F.N[0], F.N[2]; L = F.W; r = random.Random(int(z)); BUF, PU, MU, BL_ = (.285, .205, .125), (.082, .046, .047), (.300, .180, .070), (.034, .030, .031)
    if x > 582: return False
    if z > 1592.5 and nx < -.6:                                                  # mustard brick over a white band
        F.zone(0, 0, L, lo + 2.9, 'brick', BUF); F.zone(0, lo + 2.9, L, lo + 3.85, 'clad', (.58, .575, .55)); F.zone(0, lo + 3.85, L, F.H, 'brick', MU); F.box('trim', 0, L, lo + 3.8, lo + 3.88, 0, .06, (.36, .35, .33), .4, 'ftu', dens=5); u = 1.2
        for w, k in ((1.2, 'o'), (3.0, 's'), (1.1, 'd'), (2.6, 's'), (1.2, 'o'), (1.1, 'd'), (2.8, 's'), (1.2, 'o'), (2.8, 's'), (1.1, 'd')):
            if u + w > L - .5: break
            opening(c, F, u, lo + .02, w, 2.45) if k == 'o' else shutterb(c, F, u, lo + .05, w, 2.6, (.05, .052, .056)) if k == 's' else door(c, F, u, lo + .06, 1.05, 2.15, (.05, .052, .056)); u += w + 1.9 + 1.2 * r.random()
        for n_, u_, v_, w_, h_ in (('pland', L * .42, 5.7, 3.0, .92), ('icel', L * .72, 4.1, 1.9, .72)): F.box('trim', u_ - .03, u_ + w_ + .03, lo + v_ - .03, lo + v_ + h_ + .03, 0, .10, tuple(SG4[n_][5]), .2, 'flrtu', dens=7); sign3(c, F, n_, u_, lo + v_, w_, h_, .105, .6)
        F.box('trim', L * .55, L * .55 + 1.5, lo + 4.1, lo + 4.8, 0, .04, (.60, .60, .58), .2, 'flrtu', dens=7); [F.box('metal', u_, u_ + .9, lo + 3.1, lo + 3.6, 0, .05, (.44, .44, .43), .4, 'flrtu', dens=5) for u_ in np.arange(3, L - 3, 7.5)]; return True
    if (1515 < z < 1594 or 1430.5 < z < 1475) and nx < -.6 or nz > .6 and 1585 < z < 1596 and x < 545:      # purple brick over buff, one tall storey
        F.zone(0, 0, L, lo + min(2.75, top - lo - .8), 'brick', BUF); F.zone(0, lo + min(2.75, top - lo - .8), L, F.H, 'brick', PU); F.box('trim', -.03, L + .03, F.H - .1, F.H + .02, 0, .07, (.42, .42, .41), .3, 'flrtu', dens=5); u = 1.5 + r.random()
        while u < L - 4:
            q = r.random(); w = 1.2 if q < .45 else 1.1 if q < .7 else 2.6
            c.open(F, u + w / 2, lo + 1, 1.) and (opening(c, F, u, lo + .02, w, 2.3) if q < .45 else door(c, F, u, lo + .06, 1.05, 2.15, r.choice([(.05, .052, .056), (.10, .11, .12)])) if q < .7 else shutterb(c, F, u, lo + .05, w, 2.4, (.05, .052, .056))); u += w + 1.6 + 3.2 * r.random()
        for u_ in np.arange(4., L - 2, 9.3): F.box('trim', u_ - .05, u_ + .05, lo + .1, F.H - .2, 0, .10, (.05, .046, .046), .4, 'flr', dens=5); F.box('metal', u_ + 2.2, u_ + 3.1, lo + 3.0, lo + 3.4, 0, .05, (.42, .42, .41), .4, 'flrtu', dens=5); NIGHT and (F.box('glow', u_ + 1.2, u_ + 1.6, lo + 2.9, lo + 3.05, 0, .16, (.6, .5, .34), 0, 'flrtu', dens=6, occ=False), c.w.pts.append((F.P(u_ + 1.4, lo + 2.7, .9), (1, .80, .52), 1.1)))
        if L > 40: W = c.w; [W.cyl('metal', F.P(a, lo + 1.2 if b < .5 else lo + 2.4, b), F.P(a, lo + 6.0, b), .035 * S, .035 * S, (.44, .45, .45), 5, dens=4) for a in (3.0, 3.7) for b in (.18, .85)]; [W.cyl('metal', F.P(3.0, lo + v, .18), F.P(3.7, lo + v, .18), .02 * S, .02 * S, (.44, .45, .45), 4, dens=3) for v in np.arange(1.3, 6, .32)]; [W.cyl('metal', F.P(a, lo + v, b), F.P(a2, lo + v, b2), .02 * S, .02 * S, (.44, .45, .45), 4, dens=3) for v in np.arange(2.5, 6.1, .7) for a, b, a2, b2 in ((3.0, .18, 3.0, .85), (3.7, .18, 3.7, .85), (3.0, .85, 3.7, .85))]
        return True
    if 1470 < z < 1520 and (nx < -.6 or abs(nz) > .6):                          # the black block
        F.zone(0, 0, L, lo + 2.7, 'brick', BUF); F.zone(0, lo + 2.7, L, lo + 3.6, 'clad', (.56, .555, .54)); F.zone(0, lo + 3.6, L, F.H, 'brick', BL_); F.box('trim', 0, L, lo + 3.56, lo + 3.64, 0, .08, (.34, .34, .33), .4, 'ftu', dens=5); F.box('trim', -.03, L + .03, F.H - .1, F.H + .02, 0, .07, (.36, .36, .36), .3, 'flrtu', dens=5)
        if L > 30:
            u = 2.0
            while u < L - 4: q = r.random(); opening(c, F, u, lo + .02, 1.3, 2.35) if q < .5 else door(c, F, u, lo + .06, 1.05, 2.15, (.05, .052, .056)); u += 3.4 + 3.2 * r.random()
            F.box('trim', L * .29, L * .29 + .13, lo + 3.6, F.H, 0, .14, (.012, .012, .013), .3, 'flr', dens=5); [F.box('trim', u_, u_ + .85, lo + 5.4, lo + 7.6, 0, .04, k, .3, 'flrtu', dens=6) for u_, k in ((L * .46, (.075, .085, .09)), (L * .46 + 1.35, (.13, .060, .038)))]; sign3(c, F, 'clydbl', L * .73, lo + 5.6, 2.4, 1.5, .10, .9); [F.box('trim', u_, u_ + .5, lo + 4.4, lo + 5.0, 0, .04, (.42, .42, .40), .2, 'flrtu', dens=6) for u_ in (L * .16, L * .58)]
        return True
    if 1370 < z < 1417 and nx < -.6:                                            # dark glass right along above a white band
        F.zone(0, 0, L, lo + 2.9, 'brick', BUF); F.zone(0, lo + 2.9, L, lo + 3.9, 'clad', (.60, .60, .59)); F.zone(0, lo + 3.9, L, F.H, 'brick', (.095, .055, .050)); n = max(4, round((L - 2) / 1.75)); glasswall(c, F, 1., lo + 5.0, L - 2, min(3.4, F.H - lo - 5.4), n, (.075, .052, .036), .5, WRM, (.030, .026, .024), (1.75,)); u = 3.
        while u < L - 4: q = r.random(); shutterb(c, F, u, lo + .05, 2.6, 2.5, (.05, .052, .056)) if q < .4 else opening(c, F, u, lo + .02, 1.3, 2.35); u += 6 + 3 * r.random()
        return True
    return False
def ridge(c, p0, p1, w, y, v0, v1, ends=(1, 1)):
    """a glass roof light with sloping sides along the top of a mall: green glass, white ribs"""
    W = c.w; p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); u = (p1 - p0) / L; n = np.array([-u[1], u[0]]); P = lambda t, o, v: (p0[0] + u[0] * t + n[0] * o * S, y + v * S, p0[1] + u[1] * t + n[1] * o * S); h = w / 2; k = max(2, int(L / (2.6 * S)))
    for sg in (1, -1):
        for i in range(k): a, b = L * i / k, L * (i + 1) / k; q = [P(a, sg * h, v0 + .5), P(b, sg * h, v0 + .5), P(b, sg * .3, v1), P(a, sg * .3, v1)]; W.poly('trim', q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1], tuple(x * (1.12 if i % 2 else .94) for x in GLG) if not NIGHT else tuple(.5 * x for x in GLG), dirt=.25, dens=4); e = [P(a, sg * h, 0), P(b, sg * h, 0), P(b, sg * h, v0 + .5), P(a, sg * h, v0 + .5)]; W.poly('clad', e if (np.cross(np.subtract(e[1], e[0]), np.subtract(e[2], e[0]))[[0, 2]] @ n) * sg > 0 else e[::-1], (.52, .53, .53), dens=3)
        for i in range(k + 1): t = L * i / k; W.cyl('trim', P(t, sg * h, v0 + .52), P(t, sg * .3, v1 + .03), .05 * S, .05 * S, RIBW, 4, dens=3)
    W.poly('trim', [P(0, -.3, v1 + .02), P(L, -.3, v1 + .02), P(L, .3, v1 + .02), P(0, .3, v1 + .02)][::1 if np.cross(np.subtract(P(L, -.3, 0), P(0, -.3, 0)), np.subtract(P(L, .3, 0), P(0, -.3, 0)))[1] > 0 else -1], RIBW, dens=3)
    for t, sg in ((0, -1), (L, 1)): q = [P(t, -h, 0), P(t, h, 0), P(t, h, v0 + .5), P(t, .3, v1), P(t, -.3, v1), P(t, -h, v0 + .5)]; nv = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); W.poly('clad', q if (nv[[0, 2]] @ u) * sg > 0 else q[::-1], (.52, .53, .53), dens=3)
def barrel(c, p0, p1, w, y, v0, front=True):
    """the glass barrel over the main mall"""
    W = c.w; p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); u = (p1 - p0) / L; n = np.array([-u[1], u[0]]); r = w / 2; P = lambda t, a, k=1.: (p0[0] + u[0] * t + n[0] * math.cos(a) * r * k * S, y + (v0 + math.sin(a) * r * k) * S, p0[1] + u[1] * t + n[1] * math.cos(a) * r * k * S); A = np.linspace(0, math.pi, 11); k = max(2, int(L / (3.2 * S)))
    for i in range(k):
        a, b = L * i / k, L * (i + 1) / k
        for j, (s0, s1) in enumerate(zip(A, A[1:])): q = [P(a, s0), P(b, s0), P(b, s1), P(a, s1)]; nv = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); o = np.array([n[0] * math.cos((s0 + s1) / 2), math.sin((s0 + s1) / 2), n[1] * math.cos((s0 + s1) / 2)]); W.poly('trim', q if nv @ o > 0 else q[::-1], tuple(x * (1.15 if (i + j) % 2 else .92) * (.5 if NIGHT else 1) for x in GLG), dirt=.2, dens=4)
    for i in range(k + 1): t = L * i / k; [W.cyl('trim', P(t, s0, 1.01), P(t, s1, 1.01), (.10 if i == 0 else .06) * S, (.10 if i == 0 else .06) * S, RIBW, 5, dens=3) for s0, s1 in zip(A, A[1:])]
    [W.cyl('trim', P(0, s0, 1.01), P(L, s0, 1.01), .04 * S, .04 * S, RIBW, 4, dens=2) for s0 in A[1:-1:2]]
def mallroof(c, y):
    for p0, p1, w, v0, v1 in (((587.6, 1436.5), (575.8, 1507), 6.4, 5.0, 8.4), ((571.0, 1521.5), (557.6, 1586), 6.4, 4.4, 9.0), ((574.5, 1526.6), (633, 1536.4), 6.4, 5.6, 8.0), ((559.5, 1583.6), (577, 1586.6), 5.6, 5.0, 9.2), ((576.4, 1593), (569.4, 1629), 6.0, 5.2, 8.6)): ridge(c, p0, p1, w, y, v0, v1)
    barrel(c, (558.2, 1421.8), (650.0, 1436.6), 9.6, y, 8.4)
    for p, a, b, h, v in (((569, 1398), 3, 2, 1.3, 8.8), ((574, 1385), 4, 2.4, 1.6, 8.8), ((560, 1492), 3, 1.8, 1.4, 8.6), ((564, 1503), 2, 1.6, 1.2, 8.6), ((548, 1606), 3, 2, 1.2, 8.3), ((600, 1602), 6, 4, 2.6, 10.)): G = Frame(c.w, np.array(p) - [a / 2 * S, 0], np.array(p) + [a / 2 * S, 0], y + (v - .3) * S, 1, 'metal', (.46, .47, .47)); obox_(G, 0, a, 0, h, -b / 2, b / 2, 'metal', (.46, .47, .47))
def obox_(G, u0, u1, v0, v1, d0, d1, mat, col): G.box(mat, u0, u1, v0, v1, d0, d1, col, .4, 'flrt', dens=5); G.w.poly(mat, [G.P(u1, v0, d0), G.P(u0, v0, d0), G.P(u0, v1, d0), G.P(u1, v1, d0)], col, dens=4)
def mallfront(c, y):
    """the way in from Kilbowie Road, up at the level of the bridge: white walls, a great glass arch with the name in it, a tower to one side"""
    W = c.w; WH = (.66, .665, .66); FLR = (-41.3 * S - y) / S; a, b = np.array([558.9, 1414.8]), np.array([556.9, 1430.4]); out = np.array([-.99, -.13]); F = wf(c, a, b, out, 9.7, 'plain', WH, y - KH, 6); L = F.W; F.lo = 0; g = 1.1 + FLR; u0, w = L * .5 - 4.7, 9.4; r_ = w / 2; F.zone(0, 0, L, 1.1 + 3.6, 'plain', (.50, .505, .50))
    F.holes.append((u0 + .3, g, u0 + w - .3, 1.1 + 9.8)); F.finish(); cu = u0 + r_; vs = 1.1 + 8.4; A = np.linspace(0, math.pi, 21); arc = [(cu + math.cos(t) * (r_ - .35), vs + math.sin(t) * (r_ - .35)) for t in A]; ar2 = [(cu + math.cos(t) * (r_ + .55), vs + math.sin(t) * (r_ + .55)) for t in A]
    W.poly('trim', [F.P(p, q, -.5) for p, q in arc], (.37, .47, .44) if not NIGHT else (.10, .14, .13), dens=6)
    for (p, q), (p1, q1), (s0, t0), (s1, t1) in zip(arc, arc[1:], ar2, ar2[1:]): W.poly('plain', [F.P(p, q, .35), F.P(s0, t0, .35), F.P(s1, t1, .35), F.P(p1, q1, .35)], WH, dirt=.3, dens=6); W.poly('plain', [F.P(p, q, -.5), F.P(p, q, .35), F.P(p1, q1, .35), F.P(p1, q1, -.5)], tuple(.8 * x for x in WH), dens=5); W.poly('plain', [F.P(s0, t0, .35), F.P(s0, t0, -.6), F.P(s1, t1, -.6), F.P(s1, t1, .35)], WH, dirt=.4, dens=5)
    for t in np.linspace(.12, .88, 7): x = cu - r_ + w * t; h = math.sqrt(max(0, (r_ - .35) ** 2 - (x - cu) ** 2)); W.cyl('trim', F.P(x, vs - .2, -.45), F.P(x, vs + h, -.45), .05 * S, .05 * S, RIBW, 5, dens=4)
    for hv in (1.7, 3.4): e = math.sqrt((r_ - .35) ** 2 - hv ** 2); W.cyl('trim', F.P(cu - e, vs + hv, -.45), F.P(cu + e, vs + hv, -.45), .05 * S, .05 * S, RIBW, 5, dens=4)
    sign3(None, F, 'clydar', cu - 2.6, vs + 1.1, 5.2, 2.29, -.36, .8); glaze(c, F, u0 + .35, g + .02, w - .7, vs - .66 - g, 7, 'inight', .55, (.60, .61, .61), .35, door=3, lc=COOL, mul=.07); F.box('trim', u0 + .1, u0 + w - .1, vs - .62, vs + .05, -.3, .12, tuple(SG4['clydst'][5]), .2, 'flrtu', dens=7); sign3(None, F, 'clydst', u0 + .7, vs - .55, w - 1.4, .55, .13, .7)
    [F.box('plain', x - .45, x + .45, g - .2, vs + .3, -.2, .42, WH, .3, 'flrt', dens=6) for x in (u0 - .2, u0 + w + .2)]
    # the square tower on the north side, and lower wings
    T = [(569.3, 1415.6), (564.9, 1414.9), (564.3, 1418.9), (568.7, 1419.6)]; tw_ = walls(c, T, 12.6, 'plain', WH, y - KH, 5); [q.box('trim', -.04, q.W + .04, q.H - .12, q.H + .05, -.2, .06, (.44, .45, .45), .3, 'flrtu', dens=5) for q in tw_]; fin(tw_); slabroof(c, T, 12.5, y - KH, 'felt', (.3, .3, .3))
    NIGHT and [W.pts.append((F.P(x, g + 2.0, 1.6), (.8, .9, 1.), 2.2)) for x in (cu - 3, cu + 3)]
_MO, _ME, _MS = np.array([553.36, 1474.40]), np.array([.9866, .1632]), np.array([-.1632, .9866])      # the centre's own axes: a east, b south, from the north-west corner of the black block
_MREG = [((0, 23, 0, 41.6), 8.4), ((-7, 30, -63, -44.4), 8.9), ((3.4, 14.5, -102, -58), 8.7), ((14.4, 27, -102, -90), 8.7), ((23.5, 62, -110, -90), 7.2), ((61.5, 95, -86, -45), 8.8), ((7, 24, 113, 156), 8.2), ((23.9, 37, 113, 128), 8.2), ((43.5, 99, 104, 127.6), 9.9), ((88, 112, 125, 158), 8.2), ((48, 63.5, -22, 2), 8.6), ((61, 76, -44, -8), 8.5), ((3, 25.5, -44.5, 1), 4.1), ((1, 47.5, 41.5, 121), 3.95), ((28, 53, 0, 41.6), 4.2)]
_polys = lambda g: [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty]
def mallregs(c):
    b = c.b; f = lambda p: ((np.array(p) - b['cen']) @ c.U / S, (np.array(p) - b['cen']) @ b['d'] / S); pg = Polygon([f(p) for p in b['poly'].exterior.coords]).buffer(0); left = pg; R = []
    for (a0, a1, b0, b1), h in _MREG:
        q = Polygon([f(_MO + _ME * a + _MS * e) for a, e in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]).buffer(0).intersection(left).buffer(-.05).buffer(.05); [R.append((z.simplify(.05), h, None)) for z in _polys(q) if z.area > 25]; left = left.difference(Polygon([f(_MO + _ME * a + _MS * e) for a, e in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]).buffer(0))
    [R.append((z.simplify(.05), 5.15, None)) for z in _polys(left.buffer(-.05).buffer(.05)) if z.area > 25]; return pg, R, []
def mallblock(c, style): return blockwork(c, style, mallregs(c))
_ms = _ms.replace("R = blockwork(c, dict(", "R = mallblock(c, dict(")
exec(_ms)
LANDM[897327718] = l_mall4
# ---------------------------------------- Kilbowie Road, west side: Spectrum House and its twin, the care home; Singer station; the office block; the Atlantis
def l_spectrum(c):
    """four storeys of brown brick and dark bronze glass"""
    BB, FR_, GL_ = (.290, .180, .110), (.075, .070, .066), (.034, .030, .028); i0 = c.b['id'] == 95792841; done = [0]
    def face(c, F, lo, top, outer, main):
        if not outer: F.zone(0, 0, F.W, F.H, 'brick', BB); return
        L = F.W
        if L < 16.5:                                                            # blind ends, one of them with the banner
            if i0 and not done[0] and F.N[0] > .55 and L > 9: done[0] = 1; bw = min(L - 1.6, 7.6); F.box('trim', L / 2 - bw / 2 - .05, L / 2 + bw / 2 + .05, top - 1.3 - bw * .79, top - 1.2, 0, .06, (.60, .55, .58), .2, 'flrtu', dens=7); sign3(c, F, 'spect', L / 2 - bw / 2, top - 1.25 - bw * .79, bw, bw * .79, .07, .4)
            F.box('trim', L * .5 - .06 if L < 9 else -.0, L * .5 + .06 if L < 9 else .08, lo, top, 0, .10, (.03, .03, .032), .3, 'flr', dens=5); return
        p = 2.4; fh = (top - lo) / 4; glasswall(c, F, p, lo + .5, L - 2 * p, top - lo - 1.1, max(4, round((L - 2 * p) / 1.45)), GL_, .55, WRM, FR_, [fh * k - .5 + e for k in (1, 2, 3) for e in (0, .95)])
        [F.box('trim', p, L - p, lo + fh * k, lo + fh * k + .85, -.07, .03, (.032, .030, .029), .3, 'f', dens=5) for k in (1, 2, 3)]
    blockwork(c, dict(mat='brick', col=BB, face=face, par=.5, cope=(.10, .10, .10), roof=lambda c, h, t, a: ('felt', (.13, .13, .135))))
for _i in (95792841, 507850190): LANDM[_i] = l_spectrum
@landm(507846620)
def l_carehome(c):
    """the care home: two floors of red brick under a deep brown tiled mansard with a row of dormers"""
    BR_, TI = (.260, .098, .064), (.088, .066, .056); W = c.w; done = [0]
    def face(c, F, lo, top, outer, main):
        L = F.W; H = top - lo
        if not outer: F.zone(0, 0, L, F.H, 'tile', TI); return
        e = lo + (H * .60 if H > 6 else H * .72)
        # the tiled slope leans over the wall head
        F.zone(0, e, L, F.H, 'tile', TI); W.poly('tile', [F.P(-.25, e - .25, .62), F.P(L + .25, e - .25, .62), F.P(L, F.H - .05, .04), F.P(0, F.H - .05, .04)], TI, dirt=.5, dens=6); W.poly('trim', [F.P(-.25, e - .25, 0), F.P(-.25, e - .25, .62), F.P(L + .25, e - .25, .62), F.P(L + .25, e - .25, 0)][::-1], (.10, .09, .085), dens=5); F.box('trim', -.25, L + .25, e - .40, e - .22, .50, .64, (.10, .075, .06), .3, 'flrtu', dens=6)
        n = max(1, int((L - 1.5) / 3.3)); w = L / n
        for i in range(n):
            u = (i + .5) * w
            for v in ((.85, 3.55) if e - lo > 5.2 else (.85,)): c.open(F, u, lo + 1) and window(c, F, u - .85, lo + v, 1.7, 1.35, 'win3', 'live', UP)
            if H > 6 and F.H - e > 1.6 and i % 1 == 0:                          # dormer
                d1 = .55; F.box('tile', u - .85, u + .85, e + .35, e + 1.75, 0, d1, TI, .4, 'flrt', dens=6); F.box('trim', u - .72, u + .72, e + .55, e + 1.55, d1, d1 + .03, UP, .2, 'flrtu', dens=7); [F.box('trim', x, x + .56, e + .64, e + 1.46, d1 + .03, d1 + .035, (.03, .035, .042) if not NIGHT or c.r.random() < .5 else (.5, .4, .24), .1, 'f', dens=7) for x in (u - .63, u + .07)]
        if F.N[0] > .8 and not done[0] and L > 8: done[0] = 1; x = min(L - 9.2, L * .3) if L > 10 else .2; ww = min(8.6, L - .4); F.box('trim', x, x + ww, lo + 2.75, lo + 3.75, 0, 2.6, tuple(SG4['cctcar'][5]), .2, 'flrtu', dens=7); sign3(c, F, 'cctcar', x + .8, lo + 2.82, ww - 1.6, .86, 2.61, .8); [W.cyl('trim', F.P(q, lo - .2, 2.4), F.P(q, lo + 2.8, 2.4), .06 * S, .06 * S, (.05, .10, .30), 7, dens=4) for q in (x + .3, x + ww - .3)]; glaze(c, F, x + 1.2, lo + .05, ww - 2.4, 2.5, 5, 'inight', .8, UP, .1, door=2, lc=WRM, mul=.07)
    blockwork(c, dict(mat='brick', col=BR_, face=face, par=.1, cope=(.12, .11, .10), roof=lambda c, h, t, a: ('felt', (.13, .125, .12)))); return c
@landm(139444531)
def l_singer(c):
    """Singer station, up on the road bridge: one low storey under a heavy flat roof, ribbed grey boards above ribbon windows and pebbledash, a snack bar at the left, the way through to the platforms at the right"""
    W = c.w; lo = 1.1; import cbdeck, cbspan; y = float(np.mean([h for t, h in cbdeck.deck_of(next(q for q in cbspan.BRIDGES if q['id'] == 97696462))][:3])) + .03; GR, PEB, BRK = (.44, .445, .44), (.30, .27, .225), (.265, .085, .055); A, B = np.array([558.25, 1310.0]), np.array([556.15, 1319.4]); out = np.array([.975, .222]); D_ = 5.6; H_ = 4.1; F = wf(c, A, B, out, H_, 'clad', GR, y, 7); L = F.W; flip = F.P(0, 0, 0)[2] < 1313; X = lambda u, w=0: u if not flip else L - u - w      # u from the left as you face it (south end)
    p, q = F.P(0, 0, 0)[[0, 2]], F.P(L, 0, 0)[[0, 2]]; bk = [q - out * D_ * S, p - out * D_ * S]; R = wf(c, q, bk[0], F.U[[0, 2]], H_, 'brick', BRK, y, 6); B_ = wf(c, bk[0], bk[1], -out, H_, 'clad', GR, y, 6); Lf = wf(c, bk[1], p, -F.U[[0, 2]], H_, 'brick', BRK, y, 6)
    # below the floor: brick down to the railway
    for a, b, o in ((p, q, out), (q, bk[0], F.U[[0, 2]]), (bk[0], bk[1], -out), (bk[1], p, -F.U[[0, 2]])): G = wf(c, a, b, o, 5.9, 'brick', (.17, .085, .062), y - 6.0 * S, 4); G.finish()
    [F.box('trim', u - .012, u + .012, lo + 2.55, lo + H_, 0, .02, (.33, .335, .33), .3, 'f', dens=5) for u in np.arange(.2, L, .22)]; F.box('brick', X(0, .7), X(0, .7) + .7, 0, lo + H_, 0, .30, BRK, .4, 'flrt', dens=7); F.box('brick', X(L - .7, .7), X(L - .7, .7) + .7, 0, lo + H_, 0, .30, BRK, .4, 'flrt', dens=7)
    u = X(.8, 2.5); F.zone(u, 0, u + 2.5, lo + 2.9, 'trim', (.045, .026, .020)); glaze(c, F, u + .12, lo + .95, 2.26, 1.35, 3, 'icafe', .9, (.03, .03, .032), .08, lc=WRM, mul=.05); F.box('trim', u, u + 2.5, lo + 2.35, lo + 2.75, 0, .05, (.012, .013, .014), .2, 'flrtu', dens=7); sign3(c, F, 'hatch', u + .3, lo + 2.36, 1.9, .40, .055, .7)
    n = 13
    for i in range(n): a, b = u - .1 + 2.7 * i / n, u - .1 + 2.7 * (i + 1) / n; k = (.60, .60, .58) if i % 2 else (.022, .022, .024); W.poly('cloth', [F.P(a, lo + 2.75, 1.15), F.P(b, lo + 2.75, 1.15), F.P(b, lo + 3.45, .05), F.P(a, lo + 3.45, .05)], k, dens=7, two=True); W.poly('cloth', [F.P(a, lo + 2.55, 1.16), F.P(b, lo + 2.55, 1.16), F.P(b, lo + 2.75, 1.15), F.P(a, lo + 2.75, 1.15)], k, dens=7, two=True)
    u = X(3.5, 5.2); F.zone(u, 0, u + 5.2, lo + 1.15, 'dash', PEB); glaze(c, F, u + .1, lo + 1.15, 5.0, 1.3, 5, 'ioff', .5, UP, .06, lc=COOL, mul=.045); F.box('trim', u + 1.7, u + 3.7, lo + 1.0, lo + 2.45, .02, .10, (.40, .42, .46), .2, 'flrtu', dens=7); [F.box('trim', u + 1.8 + .95 * i, u + 2.65 + .95 * i, lo + 1.1, lo + 2.35, .10, .11, k, .1, 'f', dens=8) for i, k in enumerate(((.58, .58, .56), (.40, .52, .60)))]; s_ = u + 1.3; F.box('trim', s_, s_ + 2.6, lo + 2.95, lo + 3.45, 0, .06, tuple(SG4['singb'][5]), .2, 'flrtu', dens=7); sign3(c, F, 'singb', s_, lo + 2.95, 2.6, .5, .065, .7)
    u = X(L - 4.95, 4.1); F.zone(u, 0, u + 4.1, lo + 2.5, 'trim', (.055, .060, .065)); F.box('trim', u - .05, u + 4.15, lo + 2.45, lo + 3.05, 0, .22, tuple(SG4['singr'][5]), .2, 'flrtu', dens=7); sign3(c, F, 'singr', u + .1, lo + 2.45, 3.9, .60, .23, .8); glaze(c, F, u + 1.9, lo + .4, 2.1, 2.0, 2, 'ioff', .6, (.40, .41, .42), .30, lc=COOL, mul=.06); [F.box('trim', x, x + .06, lo + .1, lo + 1.05, -.1, -.04, (.04, .09, .28), .2, 'flr', dens=5) for x in np.arange(u + .15, u + 1.9, .35)]; F.box('trim', u + .1, u + 1.9, lo + 1.02, lo + 1.08, -.1, -.04, (.04, .09, .28), .2, 'flrtu', dens=5)
    fin((F, R, B_, Lf)); e = .85
    G = Frame(W, F.P(-e, 0, 0)[[0, 2]], F.P(L + e, 0, 0)[[0, 2]], F.P(0, 0, 0)[1], .01, 'trim', (.045, .042, .038)); obox_(G, 0, G.W, lo + H_, lo + H_ + .55, -D_ - .6, 1.5, 'trim', (.050, .047, .042)); W.poly('trim', [G.P(0, lo + H_, 1.5), G.P(0, lo + H_, -D_ - .6), G.P(G.W, lo + H_, -D_ - .6), G.P(G.W, lo + H_, 1.5)], (.42, .42, .41), dens=5); NIGHT and [W.pts.append((F.P(x, lo + 3.2, 1.0), (1, .93, .8), 1.3)) for x in (2., L * .5, L - 3.)]
    # the platform in front at the level of the pavement, brick piers and blue rails either side of the steps
    pg = [F.P(-1.6, 0, 0), F.P(L + 1.6, 0, 0), F.P(L + 1.6, 0, 6.4), F.P(-1.6, 0, 6.4)]; v = [(q_[0], y + KH - .02, q_[2]) for q_ in pg]; W.poly('slab', v if np.cross(np.subtract(v[1], v[0]), np.subtract(v[2], v[0]))[1] > 0 else v[::-1], (.17, .165, .155), dens=5); F.box('plain', -1.6, L + 1.6, lo - 1.0, lo - .03, 0, 6.4, (.30, .29, .27), .5, 'flru', dens=3)
    for a, b in ((-1.5, .2), (X(3.4, 4.3), X(3.4, 4.3) + 4.3), (L - .2, L + 1.5)): a, b = min(a, b), max(a, b); obox_(F, a, b, lo - .1, lo + 1.05, 2.3, 2.65, 'brick', BRK); obox_(F, a - .04, b + .04, lo + 1.05, lo + 1.15, 2.26, 2.69, 'plain', (.20, .19, .175)); W.solids.append([list(map(float, F.P(a_, 0, d_)[[0, 2]])) for a_, d_ in ((a, 2.3), (b, 2.3), (b, 2.65), (a, 2.65))])
    for x in (X(1.0), X(3.3), X(L - 5.0), X(L - 1.1)): W.cyl('trim', F.P(x, lo - .1, 2.7), F.P(x, lo + 1.0, 2.7), .03 * S, .03 * S, (.04, .09, .30), 6, dens=4); W.cyl('trim', F.P(x, lo - .1, 1.5), F.P(x, lo + 1.0, 1.5), .03 * S, .03 * S, (.04, .09, .30), 6, dens=4); W.cyl('trim', F.P(x, lo + 1.0, 1.4), F.P(x, lo + .95, 2.8), .03 * S, .03 * S, (.04, .09, .30), 6, dens=4)
    n_ = F.P(X(L + 1.0), 0, 2.0); P_ = lambda v: (n_[0], n_[1] + v * S, n_[2]); W.cyl('metal', P_(lo - .2), P_(lo + 5.4), .07 * S, .06 * S, (.30, .31, .32), 7, dens=4); o3 = np.array([out[1], -out[0]])
    for sg in (1, -1): d3 = o3 * sg; c_ = np.array([n_[0], n_[2]]) + d3 * .08; e3 = np.array([d3[1], -d3[0]]); G = Frame(W, c_ - e3 * .55 * S, c_ + e3 * .55 * S, n_[1], .01, 'trim', (.6, .6, .6)); G = G if G.N[[0, 2]] @ d3 > 0 else Frame(W, c_ + e3 * .55 * S, c_ - e3 * .55 * S, n_[1], .01, 'trim', (.6, .6, .6)); G.box('trim', 0, 1.1, lo + 4.2, lo + 5.35, -.04, .02, (.30, .31, .32), .2, 'flrtu', dens=6); sign3(None, G, 'nrsing', 0, lo + 4.2, 1.1, 1.15, .025, .6)
    c.doors.append((F.P(X(L - 4.4), 0, 0)[[0, 2]], F.N[[0, 2]].copy(), True)); return c
@landm(119476446)
def l_office4(c):
    """the four-storey offices at the corner of Montrose Street: red-brown brick, white courses at every floor, long rows of square windows in pale frames"""
    BR_ = (.205, .092, .064); WHC = (.56, .55, .51); FRM = (.50, .49, .455); dn = [0]
    def face(c, F, lo, top, outer, main):
        L = F.W; F.zone(0, 0, L, F.H, 'brick', BR_)
        if not outer: return
        fh = (top - lo) / 4; [F.box('plain', -.02, L + .02, lo + fh * k - .02, lo + fh * k + .22, 0, .05, WHC, .5, 'flrtu', dens=5) for k in (1, 2, 3)]; F.box('plain', -.03, L + .03, F.H - .42, F.H - .1, 0, .07, WHC, .5, 'flrtu', dens=5)
        n = max(2, int((L - 1.6) / 2.55)); w = (L - 1.0) / n
        for k in range(4):
            for i in range(n):
                u = .5 + (i + .5) * w; v = lo + fh * k + (1.0 if k else 1.05)
                if not c.open(F, u, v): continue
                if k == 0 and L > 40 and i in (2, 3): continue
                h = 1.55 if k else 1.45; W_ = 1.38 if k else w - .15; [F.box('trim', a_, b_, c_, d_, 0, .10, FRM, .3, 'flrtu', dens=6) for a_, b_, c_, d_ in ((u - W_ / 2 - .13, u - W_ / 2, v - .13, v + h + .13), (u + W_ / 2, u + W_ / 2 + .13, v - .13, v + h + .13), (u - W_ / 2, u + W_ / 2, v - .13, v), (u - W_ / 2, u + W_ / 2, v + h, v + h + .13))] if k else None; glaze(c, F, u - W_ / 2, v, W_, h, 1 if k else 2, 'ioff', .45 if c.r.random() < .5 else .12, UP if k else (.10, .12, .12), .10 if k else .05, lc=COOL, mul=.05); k and c.r.random() < .8 and F.box('trim', u - W_ / 2 + .06, u + W_ / 2 - .06, v + h * c.r.choice([.1, .35, .55]), v + h - .06, -.085, -.07, (.50, .505, .48), .2, 'f', dens=6)
        if L > 40 and not dn[0] and F.N[0] > .8: dn[0] = 1; W = c.w; u = L - 9.5 if F.P(0, 0, 0)[2] < 1270 else 5.0; obox_(F, u, u + 4.6, lo, lo + 3.7, 0, 1.4, 'rubble2', (.050, .048, .046)); F.box('trim', u + 1.2, u + 3.4, lo + .1, lo + 2.6, 1.4, 1.42, (.02, .022, .022), .2, 'flrtu', dens=6); c.doors.append((F.P(u + 2.3, 0, 1.4)[[0, 2]], F.N[[0, 2]].copy(), True)); NIGHT and W.pts.append((F.P(u + 2.3, lo + 2.8, 2.2), WRM, 1.4))
    blockwork(c, dict(mat='brick', col=BR_, face=face, par=.35, cope=(.16, .13, .11), roof=lambda c, h, t, a: ('felt', (.14, .14, .145)))); return c
_atl0 = LANDM[508162207]
@landm(508162207)
def l_atlantis2(c):
    """The Atlantis: marble, stained glass, a stone-faced bay with a tall window and timber doors, and a blank grey gable with a hoarding to the south"""
    W = c.w; r = c.r; lo = 1.1; y = float(hgt.h1(582.2, 1266.0)); PKB, BRP, DK, HAR = (.47, .355, .32), (.105, .092, .076), (.03, .031, .035), (.335, .335, .315); P = [(585.97, 1258.67), (583.57, 1271.98), (594.84, 1273.96), (597.19, 1260.73)]; H1, H2, H3 = 8.4, 9.6, 6.6; u_ = np.array([.985, .175]); a, b = np.array(P[1]), np.array(P[0]); q = lambda t: (a + u_ * t * S, b + u_ * t * S)
    # front block, a taller one behind it, a lower one at the back
    F = wf(c, a, b, (-.984, -.177), 7.3, 'harl', HAR, y, 7); L = F.W; flip = F.P(0, 0, 0)[2] > 1265; X = lambda u, w=0: u if not flip else L - u - w      # u from the north end, on the left as you face it
    m1 = L - 7.0; g = lo + .1; u = X(0, m1); F.zone(u, 0, u + m1, lo + 3.0, 'brick', PKB); a_ = SG3['marb']; [F.q('sign3', u + m1 * k / 3, lo + z0, u + m1 * (k + 1) / 3, lo + z1, .015, (.02,) * 3 if NIGHT else (0, 0, 0), 0, uv=[(a_[0], a_[1]), (a_[2], a_[1]), (a_[2], a_[3]), (a_[0], a_[3])], dens=8) for k in range(3) for z0, z1 in ((2.95, 5.0),)]
    sign3(c, F, 'atlan', X(.6, m1 - 1.2), lo + 3.5, m1 - 1.2, .95, .05, .7); slabdoor(c, F, X(1.6, 1.3), g, 1.3, 2.4, DK, 1, .6, 1); w0 = m1 * .42; x = X(m1 * .52, w0); [F.q('sign3', x - .2, lo + z0, x + w0 + .2, lo + z1, .016, (.02,) * 3 if NIGHT else (0, 0, 0), 0, uv=[(a_[0], a_[1]), (a_[2], a_[1]), (a_[2], a_[3]), (a_[0], a_[3])], dens=8) for z0, z1 in ((.15, .92),)]; glaze(c, F, x, lo + .95, w0, 1.75, 4, 'ipub', .62, DK, lc=WRM, rail=.75); F.box('trim', x, x + w0, lo + 2.42, lo + 2.7, 0, .06, (.30, .02, .03), .3, 'flrtu', dens=6); sign3(c, F, 'atlanw', x + w0 * .1, lo + 1.0, w0 * .8, .6, -.06, .3)
    glaze(c, F, X(.35, m1 - .7), lo + 5.15, m1 - .7, 1.75, 11, 'inight', .22, DK, rail=.3, lc=(.6, .75, 1.)); [(F.box('trim', x_ - .24, x_ + .24, lo + 5.5, lo + 6.7, -.09, -.075, (.42, .47, .56), 0, 'f', dens=7), F.box('trim', x_ - .13, x_ + .13, lo + 5.75, lo + 6.45, -.075, -.07, (.10, .20, .50), 0, 'f', dens=7)) for x_ in np.linspace(X(1.2), X(m1 - 1.2), 6)]; [swan(c, F, x_, lo + 4.7) for x_ in np.linspace(X(1), X(m1 - 1), 5)]
    for e in (m1, L - .8): F.box('brick', X(e, .8), X(e, .8) + .8, lo - .5, lo + 7.3, 0, .30, BRP, .4, 'flrt', dens=7)
    s0 = X(m1 + .8, 2.5); F.zone(s0, 0, s0 + 2.5, lo + 7.3, 'plain', (.40, .39, .355)); [F.box('trim', s0, s0 + 2.5, lo + .45 * k - .008, lo + .45 * k + .008, 0, .006, (.20, .195, .18), .3, 'f', dens=5) for k in range(1, 17)]; [F.box('trim', s0 + 1.25 + (.31 if k % 2 else -.31) - .006, s0 + 1.25 + (.31 if k % 2 else -.31) + .006, lo + .45 * k, lo + .45 * (k + 1), 0, .006, (.20, .195, .18), .3, 'f', dens=5) for k in range(16)]
    t0 = X(m1 + 3.35, 2.75); glaze(c, F, t0, lo + .1, 2.7, 2.35, 4, 'ioff', .15, (.13, .045, .028), .5, door=1, lc=WRM, mul=.07); F.zone(t0, lo + 2.45, t0 + 2.75, lo + 2.6, 'trim', (.10, .07, .05)); glaze(c, F, t0, lo + 2.6, 2.7, 1.2, 2, 'inight', .15, (.10, .095, .09), .4, lc=WRM, mul=.05); F.box('trim', t0 - .05, t0 + 2.8, lo + 3.85, lo + 4.2, -.1, .06, (.17, .12, .08), .4, 'flrtu', dens=6); glaze(c, F, t0, lo + 4.25, 2.7, 2.9, 1, 'inight', .15, (.10, .095, .09), .4, rail=.75, lc=(.7, .8, 1.), mul=.05); [(F.box('trim', x_, x_ + .7, lo + 5.35, lo + 6.6, -.38, -.36, (.42, .47, .56), 0, 'f', dens=7), F.box('trim', x_ + .1, x_ + .6, lo + 5.5, lo + 6.45, -.36, -.355, (.24, .33, .56), 0, 'f', dens=7)) for x_ in (t0 + .35, t0 + 1.6)]
    F.finish(); rf0, rf1 = X(-.3, m1 + .3), 0; G = F; e0 = X(-.3, m1 + .6); obox_(F, e0, e0 + m1 + .6, lo + 7.3, lo + 7.75, -4.5, 1.7, 'trim', (.075, .070, .062)); W.poly('trim', [F.P(e0, lo + 7.29, 1.7), F.P(e0, lo + 7.29, 0), F.P(e0 + m1 + .6, lo + 7.29, 0), F.P(e0 + m1 + .6, lo + 7.29, 1.7)], (.045, .042, .040), dens=5)
    for t0_, t1_, h in ((0, 6.5, H1), (6.5, 11.0, H2), (11.0, 16.0, H3)):
        a0, b0 = q(t0_); a1, b1 = q(t1_); S_ = wf(c, b0, b1, (.177, -.984), h, 'harl', HAR, y, 6) if b0[1] < a0[1] else wf(c, b0, b1, (-.177, .984), h, 'harl', HAR, y, 6); so = b0 if b0[1] > a0[1] else a0; se = b1 if b0[1] > a0[1] else a1; no = a0 if b0[1] > a0[1] else b0; ne = a1 if b0[1] > a0[1] else b1
        SW_ = wf(c, so, se, (-.177, .984), h, 'harl', HAR, y, 6); NW_ = wf(c, no, ne, (.177, -.984), h, 'harl', (.38, .375, .35), y, 6); BK = wf(c, se, ne, (.984, .177), h, 'harl', HAR, y, 5); FR2 = wf(c, so, no, (-.984, -.177), h, 'harl', HAR, y, 5); FR2.holes.append((-.1, -.1, FR2.W + .1, lo + (7.3 if t0_ == 0 else [H1, H2][t0_ > 7]))) if t0_ == 0 or t0_ > 7 else FR2.holes.append((-.1, -.1, FR2.W + .1, lo + H1))
        for z in (SW_, NW_, BK, FR2): z.box('trim', -.05, z.W + .05, z.H - .02, z.H + .10, -.3, .06, (.42, .43, .42), .4, 'flrtu', dens=5)
        if t0_ == 0: z = SW_; k_ = z.P(0, 0, 0)[0] < z.P(1, 0, 0)[0]; F.w and [z.box('trim', .4, z.W - .2, lo + v, lo + v + .10, 0, .10, (.50, .52, .50), .4, 'flrtu', dens=5) for v in (5.2, 7.5)]; sign3(c, z, 'atlgab', 1.3, lo + 5.6, 3.0, 1.7, .02, .25)
        t0_ == 11.0 and rows(c, BK, lo, lo + h, 3.3, 1.2, 1.1, 3.4, 'win2', 'kit', (.10, .105, .11), 1.2); rows(c, NW_, lo, lo + h, 3.4, 1.2, 1.1, 3.6, 'win2', 'kit', (.10, .105, .11), 1.2); fin((SW_, NW_, BK, FR2)); slabroof(c, [so, se, ne, no], h - .3, y)
    HB = wf(c, np.array(P[1]) + u_ * .9 * S, np.array(P[1]) + u_ * 7.9 * S, (-.177, .984), 5., 'trim', (.5, .5, .5), y, 6) if P[1][1] > P[0][1] else None
    if HB: W.poly; HB.holes.append((-1, -1, 99, 99)); HB.box('trim', .3, 6.7, lo + 1.7, lo + 5.0, .06, .22, (.40, .41, .42), .3, 'flrtu', dens=6); sign3(c, HB, 'hoard2', .42, lo + 1.82, 6.12, 3.06, .23, .6)
    for x_ in np.arange(X(.6) if not flip else L - m1 + .2, (X(m1 - .2) if not flip else L - .6), .16): W.cyl('metal', F.P(x_, lo - .1, 1.5), F.P(x_, lo + .95, 1.5), .012 * S, .012 * S, (.02, .02, .022), 4, dens=3, occ=False)
    NIGHT and [W.pts.append((F.P(x_, lo + 6.95, 1.0), WRM, .8)) for x_ in (X(2.), X(m1 - 2.))]; W.solids.append([list(map(float, p)) for p in P]); return c
