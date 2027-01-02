# ================================================= Faifley Road against street pictures, 2 January: the long grey block with glazed decks (exec'd after cbpaul17.py)
def l_fdeck(c):
    """four floors of pale grey-pink roughcast, 135 metres long: glazed decks in red and ochre hung on the third floor, doors at the pavement, two glass stair towers"""
    W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WL, RD, OC, GN, DK, RF, FR_ = (.455, .415, .385), (.170, .032, .030), (.46, .285, .085), (.40, .42, .40), (.050, .045, .042), (.105, .080, .066), (.065, .050, .042); c.wall = WL; H = 10.7; fh = 2.65
    for a0, a1, tf, n in ((-65.5, -36.4, 4.2, 2), (-31.3, 30.4, 4.5, 4), (35.2, 67.6, 2.0, 2)):
        f, _, lo = c.box4(a0, a1, -6.5, tf, H, 'dash', WL, dens=(7, 5, 6, 5), y=y); F, Rr, B, Lf = f; L = F.W; g = lo + .15; m = L / n; [q.zone(0, 0, q.W, lo + .35, 'plain', (.17, .165, .16)) for q in f]
        for i in range(n):
            u = i * m; w = 11.4; x0 = u + (m - w) / 2; x1 = x0 + w; pn = OC if (i + int(a0)) % 3 == 1 else GN; v0, v1 = lo + 2 * fh + .25, lo + 3 * fh - .05; d = .95
            for p in (.10, .24, .38, .52, .66, .80, .93):                       # the ground floor: doors and small windows
                x = u + m * p
                if p in (.24, .80): door(c, F, x - .5, g, 1.0, 2.1, r.choice([(.10, .055, .035), (.035, .035, .04), (.05, .07, .10)]), 4, True, None, True); F.box('trim', x - .75, x + .75, g + 2.3, g + 2.42, 0, .5, (.30, .29, .28), .3, 'flrtu', dens=6)
                else: window(c, F, x - .6, g + .9, 1.2, 1.1, 'win2', r.choice(['kit', 'live']), FR_ if p != .52 else UP)
            for p in (.16, .36, .60, .84): x = u + m * p; window(c, F, x - 1.05, lo + fh + .95, 2.1, 1.15, 'win3', r.choice(['bed', 'live']), FR_)
            for p in (.20, .42, .64, .86): x = u + m * p; window(c, F, x - 1.05, lo + 3 * fh + .8, 2.1, 1.2, 'win3', r.choice(['bed', 'bed', 'live']), FR_)
            x = u + .9; i and window(c, F, u - .55, v0 + .75, 1.1, 1.1, 'win2', 'bath', FR_)
            # the deck: floor, red posts and rails, coloured panels below, glass above, a little roof
            F.box('trim', x0, x1, v0 - .22, v0, 0, d, RD, .3, 'flrtub', dens=7); F.box('trim', x0 - .15, x1 + .15, v1, v1 + .12, 0, d + .15, DK, .4, 'flrb', dens=6); W.poly('slate', up_([F.P(x0 - .15, v1 + .10, d + .18), F.P(x1 + .15, v1 + .10, d + .18), F.P(x1 + .15, v1 + .48, 0), F.P(x0 - .15, v1 + .48, 0)]), (.085, .085, .088), dirt=.4, dens=6, two=True); [W.poly('slate', [F.P(x, v1 + .1, d + .18), F.P(x, v1 + .1, 0), F.P(x, v1 + .48, 0)], (.085, .085, .088), dens=5, two=True) for x in (x0 - .15, x1 + .15)]
            k = 11; cw = w / k; G = Frame(W, F.P(x0, 0, d)[[0, 2]], F.P(x1, 0, d)[[0, 2]], F.P(0, 0, 0)[1], .01, 'trim', RD); mid = (v0 + v1) / 2 - .1
            for j in range(k):
                G.box('trim', j * cw + .06, (j + 1) * cw - .06, v0 + .08, mid - .05, -.05, -.02, pn, .3, 'f', dens=7)
                window(c, G, j * cw + .05, mid + .03, cw - .10, v1 - mid - .08, 'win1', 'live', RD) if 0 else glaze(c, G, j * cw + .05, mid + .03, cw - .10, v1 - mid - .08, 1, 'inight', .12, RD, .05, lc=WRM)
            for j in range(k + 1): G.box('trim', j * cw - .06, j * cw + .06, v0, v1, -.06, .03, RD, .3, 'flr', dens=7)
            for h in (v0, mid - .06, v1 - .07): G.box('trim', 0, w, h, h + .08, -.05, .03, RD, .3, 'ftu', dens=7)
            for x, s_ in ((x0, -1), (x1, 1)): z = [F.P(x, v0, 0), F.P(x, v0, d), F.P(x, mid, d), F.P(x, mid, 0)]; W.poly('trim', z, pn, dens=6, two=True); z = [F.P(x, mid, 0), F.P(x, mid, d), F.P(x, v1, d), F.P(x, v1, 0)]; W.poly('glass', z, (.10, .12, .13), dens=6, two=True)
            pipe(c, F, u + .18, lo, lo + H - .2)
        [window(c, B, u_, lo + .95 + fh * j, 1.6, 1.15, 'win2', r.choice(['kit', 'bath', 'bed']), FR_) for u_ in np.arange(1.2, B.W - 2, 3.4) for j in range(4)]; fin(f); D_ = tf + 6.5; roof(c, F, D_, lo + H, 2.1, .35, .1, 'tile', RF, vcol=(.50, .49, .47), fasc=True); [gable(c, q, 2.1, 'dash', WL) for q in (Rr, Lf)]; gutter(c, B, 0, L, lo + H - .05, .35)
        [chimney(c, F, x, -D_ / 2, lo + H + 1.5, 1.5, 1.6, .8, 'dash', WL, 4, along=False) for x in np.arange(m, L - 1, m)]
    for a0, a1 in ((-36.6, -31.1), (30.2, 35.4)):
        f, _, lo = c.box4(a0, a1, -6.4, 6.6, H + 1.4, 'dash', WL, dens=(7, 5, 4, 5), y=y); F = f[0]; w = F.W; door(c, F, w / 2 - .6, lo + .1, 1.2, 2.2, (.17, .03, .03), 4, True, None, True); F.zone(w * .2, lo + 2.6, w * .8, lo + H + .5, 'plain', (.52, .51, .49)); [glaze(c, F, w * .2 + .1, lo + 2.75 + j * fh, w * .6 - .2, 2.1, 3, 'inight', .15, (.50, .50, .49), .06, lc=WRM) for j in range(3)]; fin(f); flat(c, f, lo + H + 1.3, .1, (.30, .29, .27))
    return c
LANDM[1387541885] = l_fdeck
for _b in bld.BLD:
    if _b['id'] == 1387541885: _b['kind'] = 'cblock'
# ---- blocks of flats and a terrace in Faifley and Duntocher given their own colours
def _fl18(ids_, **k):
    for i in ids_: LANDM[i] = whole_(lambda c, a0, a1, t0, t1, m, k=k: flats(c, a0, a1, t0, t1, m, **{q: (V(v, c.r, .03) if q in ('col', 'stair', 'topc') else v) for q, v in k.items()}))
_fl18((1213046958, 1213046959), n=4, col=(.43, .355, .255), stair=(.34, .050, .042), smat='plain', proj=.12, topc=(.185, .118, .082), roofc=(.12, .085, .066), pitch=.34, ch=0, cano='tile', doorc=(.30, .035, .03), base=(.20, .17, .14))
_fl18((1388054729,), n=4, col=(.300, .232, .182), stair=(.47, .445, .40), proj=.0, sw=6.4, roofc=(.12, .085, .066), chcol=(.17, .11, .085), ch=2, doorc=(.05, .055, .07), low=('brick', (.25, .09, .06), .6))
_fl18((1235564623,), n=3, col=(.43, .41, .375), stair=(.45, .43, .395), proj=.25, balc=(1.05, None, 'bar'), roofc=(.13, .09, .07), chcol=(.40, .385, .36), ch=2, doorc=(.05, .07, .12))
LANDM[1387401664] = whole_(lambda c, a0, a1, t0, t1, m: two_storey(c, a0, a1, t0, t1, m, mat='harl', col=V((.60, .585, .545), c.r, .03), unit=6.3, eaves=5.3, pitch=.55, roofmat='tile', roofc=V((.090, .075, .066), c.r, .08), chim='party', chmat='harl', chcol=(.52, .50, .46), wfront=1.8, wtype=('win3', 'win2'), porchp=.5, canopyp=.5))
