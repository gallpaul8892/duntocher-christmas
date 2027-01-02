# ================================================= Glasgow Road at Hardgate, north and south side, against street pictures, 2 January (exec'd after cbpaul24.py)
def winF(c, *a, **k):
    """a window where the wall stands back inside the building's own outline: a dormer in the roof"""
    c.open = lambda *q: True
    try: window(c, *a, **k)
    finally: del c.open
def l_bung25(mat, WL, RF, P_=None, H=2.7, sl=.36, hip=(0, 0), dorm=None, ps=(.27, .73), porch=None, chim=(), mar=None, base=(.19, .175, .155), vg=(.13, .10, .08), dr=(.10, .05, .035), rm='tile', wk='win3', ww=1.9, dh=None, dp=.5, side=None):
    """a house of one floor, with or without rooms in the roof: windows either side of the door, the roof along the street"""
    def g(c):
        W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); A = part20(c, P_) if P_ else bbox(c); D_ = A[3] - A[2]; f, _, lo = c.box4(*A, H, mat, WL, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WL; L = F.W; [q.zone(0, 0, q.W, lo + .28, 'plain', base) for q in f]; rs = D_ * sl; bk = 'kit'
        def wi(q, x, v, w, h, us='live', k=None):
            if mar: q.zone(x - w / 2 - .17, v - .17, x + w / 2 + .17, v + h + .2, 'plain', mar)
            window(c, q, x - w / 2, v, w, h, k or ('win1' if w < 1.15 else 'win2' if w < 1.7 else wk), us, UP, mar or WL); q.box('plain', x - w / 2 - .12, x + w / 2 + .12, v - .16, v - .03, 0, .08, mar or base, .3, 'flrtu', dens=6)
        [wi(F, L * p, lo + .85, min(ww, L * .26), 1.3) for p in ps]; dx = L * dp
        if porch:
            pw, pd, pk = porch; z0 = dx - pw / 2; F.box(mat, z0, z0 + pw, 0, lo + 2.35, 0, pd, WL, .4, 'lrt', dens=7); G = Frame(W, F.P(z0, 0, pd)[[0, 2]], F.P(z0 + pw, 0, pd)[[0, 2]], F.P(0, 0, 0)[1], lo + 2.35, mat, WL, .4, 7); G.lo = lo; slabdoor(c, G, pw / 2 - .5, lo + .12, 1.0, 2.05, dr, 1, .06, 1); G.finish(); gr = pw * .3; gable(c, G, gr, mat, WL); verge_(c, G, lo + 2.35, gr, pk, .12); T_ = -pd - .9
            for z in ([G.P(-.2, lo + 2.27, .2), G.P(pw / 2, lo + 2.35 + gr + .05, .2), G.P(pw / 2, lo + 2.35 + gr + .05, T_), G.P(-.2, lo + 2.27, T_)], [G.P(pw / 2, lo + 2.35 + gr + .05, .2), G.P(pw + .2, lo + 2.27, .2), G.P(pw + .2, lo + 2.27, T_), G.P(pw / 2, lo + 2.35 + gr + .05, T_)]): W.poly(rm, up_(z), RF, dirt=.45, dens=6, two=True)
        else: mar and F.zone(dx - .7, lo, dx + .7, lo + 2.4, 'plain', mar); slabdoor(c, F, dx - .5, lo + .14, 1.0, 2.08, dr, 1, .18, 1)
        [wi(B, L * p, lo + .9, 1.3, 1.2, us) for p, us in ((.2, 'kit'), (.5, 'bath'), (.8, 'bed'))]; [wi(q, q.W * p, lo + .9, 1.1, 1.25, 'bed') for q in (Rr, Lf) for p in ((.3, .7) if q.W > 6 else (.5,))]
        if dorm or dh: [wi(q, q.W / 2, lo + H + .25, 1.1, 1.15, 'bed') for q in (Rr, Lf) if not hip[0]] if 0 else None
        fin(f); roof(c, F, D_, lo + H, rs, .35, .1, rm, RF, hip=tuple(min(D_ * .45, L * .42) if h else 0 for h in hip), vcol=vg, fasc=True); gutter(c, F, 0, L, lo + H - .04, .35); gutter(c, B, 0, L, lo + H - .04, .35); [(gable(c, q, rs, *(side or (mat, WL))), verge_(c, q, lo + H, rs, vg, .12)) for q, h in ((Lf, hip[0]), (Rr, hip[1])) if not h]
        for p in (dorm[1] if dorm else ()):
            k = dorm[0]; w = 1.9 if k == 'wall' else 2.3; x = L * p; z0 = x - w / 2; d = .02 if k == 'wall' else -D_ * .15; bt = lo + H - (.1 if k == 'wall' else 2 * rs * d / D_ + .05); e = bt + (1.25 if k == 'wall' else 1.5); G = Frame(W, F.P(z0, 0, d)[[0, 2]], F.P(z0 + w, 0, d)[[0, 2]], F.P(0, 0, 0)[1], e, mat if k == 'wall' else 'plain', WL if k == 'wall' else dorm[2], .4, 7); G.lo = lo; winF(c, G, (.35 if k == 'wall' else .25), bt + (.35 if k == 'wall' else .28), w - (.7 if k == 'wall' else .5), .98, 'win2', 'bed', UP, dorm[2]); G.holes.append((0, 0, w, bt)); G.finish(); gr = w * (.45 if k == 'wall' else .3); T_ = -D_ * .5 - d; gable(c, G, gr, mat if k == 'wall' else 'tile', WL if k == 'wall' else dorm[2]); verge_(c, G, e, gr, vg, .1)
            for u in (0, w): W.poly('tile' if k != 'wall' else mat, [G.P(u, bt, 0), G.P(u, e, 0), G.P(u, e, T_), G.P(u, bt, T_)], dorm[2] if k != 'wall' else WL, dirt=.4, dens=6, two=True)
            for z in ([G.P(-.2, e - .07, .2), G.P(w / 2, e + gr + .05, .2), G.P(w / 2, e + gr + .05, T_), G.P(-.2, e - .07, T_)], [G.P(w / 2, e + gr + .05, .2), G.P(w + .2, e - .07, .2), G.P(w + .2, e - .07, T_), G.P(w / 2, e + gr + .05, T_)]): W.poly(rm, up_(z), RF, dirt=.45, dens=6, two=True)
        [chimney(c, F, L * p + (.4 if p == 0 else -.4 if p == 1 else 0), -D_ / 2, lo + H + rs - .7, 1.7, 1.2, .7, m_, k_, 3, along=False) for p, m_, k_ in chim]; return c
    return g
for _i in (1369773010, 1369773009, 1369773008, 1369773005, 1369772992, 1369773001, 1369773003, 1548624071, 1369773004): turn23(_i, (-.03, 1))
turn23(1369773013, (.04, 1)); turn23(1365741156, (-.08, 1)); turn23(1365741184, (-1, .03))
_ten17((1369773007,), (.215, .115, .082), 1, 1, 3, (.055, .042, .032)); B17[1369773007].update(cb=dict(st=3, flat=False, al=False, e=10.0, rise=1.7, hip=0., med=10.4, p90=11.4, name='', use=None)); B17[1369773007]['tn']['gab'] = ('harl', (.300, .285, .255))      # the red tenement with the bar below
GST, SLT, HRL = ((.255, .225, .185), (.088, .086, .088), (.545, .520, .460))
LANDM[1369773013] = bars23((.585, .575, .55), (.120, .095, .078), chim=('brick', (.25, .12, .08)))
LANDM[1365741156] = bars23((.575, .565, .535), (.115, .090, .074), sp_=3.0, hip=(1, 1), side=False, D_max=15)
LANDM[1369773010] = l_bung25('harl', (.50, .47, .40), (.105, .085, .070), [(802.9, -53.5), (803.1, -59.3), (794.8, -59.7), (794.4, -53.6)], sl=.48, dorm=('roof', (.27, .73), (.150, .078, .052)), chim=(), side=('harl', (.52, .50, .44)))
LANDM[1369773009] = l_bung25('rubble', GST, SLT, [(818.6, -51.9), (819.1, -60.0), (813.0, -60.4), (812.6, -52.2)], H=2.5, sl=.30, rm='slate', mar=(.33, .29, .235), ps=(.25, .75), ww=1.1, dr=(.05, .09, .06), chim=((0, 'rubble', GST),))
LANDM[1369773008] = l_bung25('harl', (.52, .49, .43), (.085, .082, .082), H=2.75, sl=.40, rm='slate', ps=(.10, .28, .72, .90), ww=1.5, chim=((.3, 'harl', (.46, .44, .39)), (1, 'harl', (.46, .44, .39))), dr=(.52, .51, .48))
LANDM[1369773003] = l_bung25('rubble', (.290, .270, .235), SLT, [(955.4, -49.8), (965.3, -50.4), (965.0, -56.2), (955.1, -55.9)], H=2.9, sl=.38, rm='slate', mar=(.42, .40, .36), ww=1.15, chim=((0, 'ashlar', (.34, .30, .245)), (1, 'ashlar', (.34, .30, .245))), dr=(.05, .05, .055))
LANDM[1548624071] = l_bung25('harl', (.60, .595, .57), (.050, .050, .052), [(979.5, -55.8), (971.3, -56.2), (971.7, -49.7), (979.7, -50.1)], H=2.9, sl=.44, rm='slate', mar=(.56, .55, .52), dorm=('wall', (.2, .8), (.60, .595, .57)), porch=(3.0, 1.3, (.05, .05, .052)), vg=(.045, .045, .048), chim=((1, 'brick', (.27, .12, .08)),), dr=(.05, .05, .055), ww=1.5)
LANDM[1369773004] = l_bung25('brick', (.345, .225, .140), (.170, .120, .085), [(983.6, -50.0), (991.5, -50.5), (991.0, -57.6), (983.3, -57.0)], sl=.30, hip=(0, 1), chim=((0, 'brick', (.27, .12, .08)),), vg=(.42, .40, .36), dr=(.11, .06, .035), ps=(.24, .76))
LANDM[1369772992] = l_bung25('brick', (.165, .115, .086), (.110, .084, .070), sl=.30, ps=(.18, .80), dp=.44, vg=(.24, .15, .09), dr=(.06, .05, .045))
LANDM[1369773001] = l_bung25('harl', (.56, .55, .52), (.110, .095, .085), [(930.4, -48.8), (939.1, -49.0), (938.8, -55.7), (930.3, -55.3)], sl=.36, chim=((1, 'harl', (.50, .49, .46)),), dr=(.05, .05, .055))
LANDM[1365741184] = l_bung25('brick', (.265, .120, .082), (.150, .105, .078), sl=.27, H=2.6, vg=(.55, .54, .51), dr=(.06, .05, .045), ps=(.2, .8))
def l_bar25(c):
    """the closed bar on the ground floor of the tenement: grey boards and shutters"""
    W = c.w; y = min(q[2] for q in c.b['seg']); a, b = np.array([844.1, -48.5]), np.array([855.6, -48.1]); u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]]); n = n if n[1] > 0 else -n; a, b = a + n * .46 * S, b + n * .46 * S - u * .4 * S; G = Frame(W, a, b, y + KH - 1.1 * S, 1.1 + 3.55, 'plain', (.085, .088, .092), .5, 7); G = G if G.N[[0, 2]] @ n > 0 else Frame(W, b, a, y + KH - 1.1 * S, 1.1 + 3.55, 'plain', (.085, .088, .092), .5, 7); G.lo = lo = 1.1; L = G.W; G.zone(0, lo + 2.75, L, lo + 3.55, 'plain', (.060, .064, .070))
    k = 4; w = (L - 2.1) / k; [shutterb(c, G, .25 + i * w + .12, lo + .5, w - .24, 2.15, (.15, .155, .16)) for i in range(k)]; shutterb(c, G, L - 1.55, lo + .08, 1.2, 2.55, (.13, .05, .04)); G.finish(); G.box('plain', -.1, L + .1, lo + 3.5, lo + 3.68, -.5, .16, (.10, .10, .105), .4, 'flrtu', dens=7); G.box('plain', 0, L, lo + 2.68, lo + 2.8, 0, .08, (.10, .10, .105), .4, 'flrtu', dens=7); W.poly('plain', [G.P(t, v, d) for t, v, d in ((0, 0, 0), (0, lo + 3.55, 0), (0, lo + 3.55, -.5), (0, 0, -.5))], (.085, .088, .092), dens=6, two=True); W.poly('plain', [G.P(t, v, d) for t, v, d in ((L, 0, 0), (L, lo + 3.55, 0), (L, lo + 3.55, -.5), (L, 0, -.5))], (.085, .088, .092), dens=6, two=True); return c
LANDM[1369773007] = lambda c: (_dw(c.w, c.b), l_bar25(c))[1]
# ---- the two-storey offices next to the tenement: tan brick, white windows, a white panel over the door
def l_brk25(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); BR, WT, BN = (.325, .195, .115), (.56, .55, .52), (.11, .08, .06); H = 5.5; D_ = t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', BR, dens=(8, 7, 5, 7), y=y); F, Rr, B, Lf = f; c.wall = BR; L = F.W; m = L * .46; F.zone(m - .95, lo, m + .95, lo + H - .5, 'plain', WT); slabdoor(c, F, m - .5, lo + .3, 1.0, 2.1, (.50, .50, .49), 1, .12, 1); F.box('plain', m - 1.1, m + 1.1, lo + 2.55, lo + 2.7, 0, .6, WT, .3, 'flrtu', dens=6); F.box('brick', m - .95, m + .95, 0, lo + .24, 0, 1.1, (.26, .115, .08), .5, 'flrt', dens=6)
    [window(c, F, L * p - .6, lo + v, 1.2, 1.35, 'win2', us, UP, BR) for p in (.14, .76, .93) for v, us in ((1.0, 'live'), (3.65, 'bed'))]; [window(c, q, q.W * p - .5, lo + v, 1.0, 1.25, 'win1', 'bed', UP, BR) for q in (Rr, Lf) for p in (.3, .72) for v in (1.0, 3.65)]; [window(c, B, L * p - .65, lo + v, 1.3, 1.25, 'win2', 'kit', UP, BR) for p in (.2, .5, .8) for v in (1.0, 3.65)]; fin(f); rs = D_ * .27; roof(c, F, D_, lo + H, rs, .4, .15, 'tile', (.085, .068, .058), vcol=(.60, .59, .56), fasc=True); gutter(c, F, 0, L, lo + H - .04, .4); gutter(c, B, 0, L, lo + H - .04, .4); [(gable(c, q, rs, 'brick', BR), verge_(c, q, lo + H, rs, (.60, .59, .56), .14)) for q in (Lf, Rr)]; return c
LANDM[1369773005] = l_brk25
# ---- the cream roughcast council houses on the south side, slates, a gable in the middle of the long block
CRM25 = (.475, .440, .370)
for _a, _b in ((1365741157, 1365741158), (1365741140, 1365741141)):
    for _i, _h in ((_a, (1, 0)), (_b, (0, 1))): turn23(_i, (.09, -1)); LANDM[_i] = bars23(CRM25, (.100, .098, .100), hip=_h, mat='dash', chim=('dash', (.33, .30, .25)))
turn23(1365741161, (.06, -1)); _col25 = bars23(CRM25, (.100, .098, .100), ([(804.9, -25.0), (805.1, -32.2), (815.8, -31.5), (815.4, -25.6)], [(821.3, -27.2), (821.4, -31.0), (832.8, -30.7), (832.4, -23.3)], [(815.3, -26.2), (815.6, -30.6), (821.6, -30.4), (821.2, -26.4)]), mat='dash', chim=('dash', (.33, .30, .25)))
def l_col25(c):
    _col25(c); W = c.w; y = min(q[2] for q in c.b['seg']); WL, SL = CRM25, (.100, .098, .100)
    for x, z in ((810.4, -32.1), (826.9, -31.0)):
        u = c.U; d = c.b['d']; p = np.array([x, z]) + d * .55 * S; a, b = p - u * 2.5 * S, p + u * 2.5 * S; G = Frame(W, a, b, y + KH - 1.1 * S, 1.1 + 5.6, 'dash', WL, .4, 7); G = G if G.N[[0, 2]] @ d > 0 else Frame(W, b, a, y + KH - 1.1 * S, 1.1 + 5.6, 'dash', WL, .4, 7); lo = 1.1; G.lo = lo; e = lo + 5.6; G.zone(0, 0, 5, lo + .35, 'plain', (.20, .185, .165)); [window(c, G, 1.75, lo + v, 1.5, 1.3, 'win2', us, UP, WL) for v, us in ((.95, 'live'), (3.7, 'bed'))]; G.finish(); gable(c, G, 2.3, 'dash', WL); verge_(c, G, e, 2.3, (.16, .15, .14), .12)
        [W.poly('dash', [G.P(t, 0, 0), G.P(t, e, 0), G.P(t, e, -.9), G.P(t, 0, -.9)], WL, dirt=.4, dens=6, two=True) for t in (0, 5)]
        for z_ in ([G.P(-.2, e - .09, .2), G.P(2.5, e + 2.35, .2), G.P(2.5, e + 2.35, -4.4), G.P(-.2, e - .09, -4.4)], [G.P(2.5, e + 2.35, .2), G.P(5.2, e - .09, .2), G.P(5.2, e - .09, -4.4), G.P(2.5, e + 2.35, -4.4)]): W.poly('slate', up_(z_), SL, dirt=.45, dens=6, two=True)
    return c
LANDM[1365741161] = l_col25
