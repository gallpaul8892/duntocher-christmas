# ================================================= Duntocher Road above the railway, against street pictures, 2 January (exec'd after cbpaul20.py)
def l_semi21(WL, RF, LOWC=None):
    def g(c):
        """a pair of semis in roughcast: a bay two floors high at either end, doors at the sides, a hipped tile roof with one chimney"""
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); H = 5.5; D_ = min(t1 - t0, 9.6); t0 = t1 - D_; L = a1 - a0; BN = (.13, .10, .08); f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', WL, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WL; [q.zone(0, 0, q.W, lo + .35, 'plain', (.17, .155, .135)) for q in f]
        if LOWC: [q.zone(0, lo + .35, q.W, lo + 2.75, 'dash', LOWC) for q in f]
        for x in (L * .25, L * .75):
            w = min(2.9, L * .3); d = .6; z0 = x - w / 2; G = Frame(W, F.P(z0, 0, d)[[0, 2]], F.P(z0 + w, 0, d)[[0, 2]], F.P(0, 0, 0)[1], lo + H - .15, 'dash', WL, .4, 7); G.lo = lo; LOWC and G.zone(0, lo + .35, w, lo + 2.75, 'dash', LOWC); [window(c, G, .22, lo + v, w - .44, 1.45, 'win4' if 'win4' in MATS_ else 'win3', 'live', UP, WL) for v in (.85, 3.5)]; G.finish()
            for u, sg in ((z0, 1), (z0 + w, -1)): z = [F.P(u, 0, d), F.P(u, 0, 0), F.P(u, lo + H - .15, 0), F.P(u, lo + H - .15, d)]; W.poly('dash', z if sg > 0 else z[::-1], WL, dirt=.4, dens=6)
            W.poly('tile', up_([F.P(z0 - .12, lo + H - .18, d + .12), F.P(z0 + w + .12, lo + H - .18, d + .12), F.P(z0 + w * .8, lo + H + .45, -.3), F.P(z0 + w * .2, lo + H + .45, -.3)]), RF, dirt=.4, dens=6, two=True)
        [window(c, F, L * p - .4, lo + 3.6, .8, 1.05, 'win1', 'bath', UP) for p in (.5,)]
        for q, s_ in ((Lf, 1), (Rr, -1)): m = q.W * (.62 if s_ > 0 else .38); door(c, q, m - .48, lo + .16, .95, 2.05, r.choice([(.05, .07, .05), (.16, .03, .03), (.52, .51, .49)])); q.box('trim', m - .8, m + .8, lo + 2.4, lo + 2.5, 0, .7, BN, .3, 'flrtu', dens=6); window(c, q, m - .45, lo + 3.6, .9, 1.1, 'win1', 'stair', UP)
        [window(c, B, B.W * p - .8, lo + v, 1.6, 1.25, 'win2', us, UP) for p, us in ((.2, 'kit'), (.8, 'bed')) for v in (.95, 3.6)]; fin(f); rs = min(2.9, D_ * .31); h_ = min(D_ * .42, L * .36); roof(c, F, D_, lo + H, rs, .42, .1, 'tile', RF, hip=(h_, h_), vcol=BN, fasc=True); gutter(c, B, 0, L, lo + H - .05, .42); chimney(c, F, L / 2, -D_ / 2, lo + H + rs - .7, 1.7, 1.5, .8, 'brick', (.20, .125, .09), 4, along=False); return c
    return g
LANDM[1368103078] = l_semi21((.395, .365, .310), (.215, .100, .066)); LANDM[1368103079] = l_semi21((.285, .255, .210), (.105, .078, .064)); LANDM[1368103080] = l_semi21((.300, .268, .220), (.120, .078, .060)); LANDM[1368103064] = l_semi21((.420, .385, .325), (.225, .105, .070))
LANDM[1368103077] = l_villa((.330, .255, .170), (.400, .320, .225), (.078, .080, .088)); LANDM[1368103101] = l_villa((.345, .265, .175), (.410, .330, .230), (.070, .072, .078)); LANDM[1368103102] = l_villa((.145, .140, .130), (.280, .260, .225), (.058, .060, .066), gab=True); LANDM[1368103100] = l_villa((.300, .240, .170), (.380, .310, .225), (.068, .070, .076)); LANDM[1368103103] = l_villa((.270, .225, .170), (.350, .300, .230), (.062, .064, .070), gab=True); LANDM[1368103075] = l_villa((.235, .105, .072), (.300, .150, .105), (.066, .068, .076))
_T20[1368103076] = _h2('ece9e2', rm='slate', rc=[(.080, .082, .090)], porch=.0, can=.3)
# ---- the rows of cottages round Stevenson Street: one floor, cream roughcast, brown tiles
def st_cott21(c):
    r = c.r; BN = (.12, .09, .07)
    def face(c, F, lo, top, outer, main):
        if F.W < 2 or not outer: return
        F.zone(0, 0, F.W, lo + .3, 'plain', (.20, .18, .155)); k = max(1, round(F.W / 2.9)); sp = F.W / k
        for i in range(k):
            x = (i + .5) * sp
            if i % 4 == 1 and F.W > 9: door(c, F, x - .48, lo + .12, .95, 2.05, r.choice([(.10, .05, .03), (.03, .06, .11), (.14, .03, .03), (.03, .07, .045)])); continue
            w = 1.5 if i % 4 in (0, 2) else .9; window(c, F, x - w / 2, lo + .95, w, 1.2, 'win2' if w > 1 else 'win1', 'live', UP)
    return dict(mat='dash', col=(.455, .420, .345), face=face, par=.0, vc=BN, roof=lambda c, h, t, a: ('tile', (.150, .088, .066)))
for _i, _q in ((1368103519, ([(-350.0, 884.7), (-336.6, 853.7), (-341.6, 851.5), (-355.0, 882.5)], [(-365.9, 882.1), (-363.8, 877.2), (-356.6, 880.2), (-358.7, 885.2)])),
               (1368103520, ([(-340.3, 851.9), (-335.1, 854.2), (-335.9, 841.9), (-330.8, 844.2)], [(-331.2, 839.4), (-320.6, 844.1), (-322.8, 849.1), (-332.9, 844.6)])),
               (1159411706, ([(-310.1, 870.9), (-326.3, 910.1), (-305.9, 875.8), (-321.9, 914.7)], [(-293.9, 874.9), (-304.7, 870.5), (-295.9, 879.9), (-306.5, 875.6)], [(-326.8, 909.9), (-336.7, 905.8), (-338.7, 910.7), (-328.0, 915.1)]))): LANDM[_i] = (lambda q: lambda c: blockwork(c, st_cott21(c), regs20(c, [(z, 2.65, 2.0) for z in q])))(_q)
