# ================================================= Dumbarton Road from Yoker to Dalmuir against street pictures, 2 January (exec'd after cbpaul16.py)
B17 = {b['id']: b for b in bld.BLD}
def _ten17(ids, col, shops=0, bays=1, n=None, fr=None):
    for i in ids:
        if i in B17: B17[i]['kind'] = 'ctene'; B17[i]['tn'] = {k: v for k, v in dict(col=col, shops=shops, bays=bays, n=n, fr=fr).items() if v is not None}; B17[i]['rc'] = None
_ten17((235515087,), (.285, .235, .170), 0, 1, 4, (.055, .042, .032))                                       # the grey stone tenement at the end by the old railway bridge
_ten17((208048479, 208048487, 208048491), (.44, .195, .125), 0, 1, 4, (.055, .042, .032))                  # red sandstone by the park
_ten17((208048492, 208048494, 208048463, 208048481, 208048484, 208048478, 208048464, 208048486, 208048495), (.245, .108, .072), 1, 1, 4, (.050, .040, .032))      # the long dark red block with the Park Bar in its corner
_ten17((208048500, 208048489, 208048490, 208048493, 207951269, 207951264, 207951239, 207951231, 207951230, 207951295), (.335, .140, .088), 1, 1, 4, (.055, .042, .032))      # and the red row further on
def l_park17(c):
    """the corner of the Park Bar: an eight-sided turret on the corner from the first floor up, parapet and lead cap"""
    W = c.w; col, DR, LD = (.245, .108, .072), (.285, .135, .095), (.150, .165, .175); P_ = np.array(c.b['poly'].exterior.coords)[:-1]; p = P_[np.argmin(np.hypot(P_[:, 0] + 121, P_[:, 1] - 1359))]; cen = np.array(c.b['cen']); p = p + (cen - p) / np.linalg.norm(cen - p) * .75; y = min(q[2] for q in c.b['seg']); H = 15.6; R = 2.15 * S; lo = 1.1; g = lo + .35; fh = (14.4 - .5) / 4
    q = [p + R * np.array([math.cos(math.pi / 4 * i + .39), math.sin(math.pi / 4 * i + .39)]) for i in range(8)]
    for a, b in zip(q, q[1:] + q[:1]):
        m = (a + b) / 2; F = Frame(W, a, b, y + KH - lo * S, lo + H, 'ashlar', col, .5, 7); F = F if F.N[[0, 2]] @ (m - p) > 0 else Frame(W, b, a, y + KH - lo * S, lo + H, 'ashlar', col, .5, 7); F.lo = 0; F.holes.append((0, 0, F.W, lo + 4.0))
        out = F.N[[0, 2]] @ (p - cen) > -.3 * np.linalg.norm(p - cen)
        for j in range(1, 4):
            v = g + j * fh + .8
            if out: window(c, F, .22, v, F.W - .44, min(1.95, fh * .62), 'wins', 'live', (.05, .04, .032), DR)
            F.box('plain', 0, F.W, v - .22, v - .04, 0, .09, DR, .4, 'ftu', dens=6)
        F.finish(); F.box('plain', -.08, F.W + .08, lo + 14.4, lo + 14.8, 0, .24, DR, .4, 'flrtu', dens=6); F.box('plain', -.04, F.W + .04, lo + H - .25, lo + H, 0, .12, DR, .4, 'flrtu', dens=6); ap = np.array([p[0], y + KH + (H + .9) * S, p[1]]); z = [F.P(-.05, lo + H, .05), F.P(F.W + .05, lo + H, .05), ap]; W.poly('metal', up_(z), LD, dirt=.4, dens=6, two=True); W.poly('plain', [F.P(0, lo + 4.0, 0), F.P(F.W, lo + 4.0, 0), np.array([p[0], F.P(0, lo + 3.2, 0)[1], p[1]])], DR, dirt=.4, dens=5, two=True)
    W.cyl('trim', np.array([p[0], y + KH + (H + .8) * S, p[1]]), np.array([p[0], y + KH + (H + 2.0) * S, p[1]]), .05 * S, .03 * S, (.05, .05, .05), 6, dens=4); return c
LANDM[208048494] = lambda c: (_dw(c.w, c.b), l_park17(c))[1]
# ---- flats of the 1980s and 90s in two bricks under dark hipped roofs
def st_brick17(up, low, band, rc, base=3.0, fr=(.075, .050, .036), fh=2.75, big=.45, door_=(.10, .05, .035), cope=(.10, .085, .075)):
    def st(c):
        r = c.r
        def face(c, F, lo, top, outer, main):
            if F.W < 1.6: return
            n = max(1, int((top - lo + .3) / fh)); f_ = (top - lo - .1) / n if n else fh
            if outer and low is not None: F.zone(0, 0, F.W, lo + base, 'brick', low); F.zone(0, lo + base, F.W, lo + base + .22, 'brick', band)
            [F.zone(0, lo + j * f_ + .02, F.W, lo + j * f_ + .17, 'brick', band) for j in range(2 if low is not None else 1, n)]; k = max(1, round(F.W / 2.9)); sp = F.W / k; f1 = outer and fronts(c, F) > .6 and F.W > 7; nd = max(1, round(F.W / 16)) if f1 else 0; dx = [int((i + .5) * k / nd) for i in range(nd)]
            for i in range(k):
                x = (i + .5) * sp; w = 1.75 if (i * 7 + int(F.W)) % 3 else 1.0
                for j in range(n):
                    if i in dx and j == 0: door(c, F, x - .5, lo + .12, 1.0, 2.1, door_, 4, True, None, True); F.box('trim', x - 1.0, x + 1.0, lo + 2.35, lo + 2.55, 0, .9, cope, .3, 'flrtu', dens=6); continue
                    w_ = .9 if i in dx else w; window(c, F, x - w_ / 2, lo + j * f_ + .85, w_, 1.35, 'win2' if w_ > 1.2 else 'win1', r.choice(['live', 'bed', 'kit']), fr)
            F.box('trim', -.35, F.W + .35, top - .02, top + .20, 0, .42, (.055, .045, .038), .3, 'flrtub', dens=5) if outer else None
        return dict(mat='brick', col=V(up, r, .03), face=face, par=.0, cope=cope, vc=(.055, .045, .038), roof=lambda c, h, t, a: ('tile', rc) if t else ('felt', (.09, .09, .095)))
    return st
DALB = st_brick17((.40, .285, .150), (.250, .085, .055), (.235, .080, .052), (.060, .050, .044))
for _i in (229203403, 229203401, 229203324, 229203329, 229203291): LANDM[_i] = lambda c: blockwork(c, DALB(c))
YKR = st_brick17((.245, .125, .088), None, (.36, .235, .135), (.060, .052, .048))
for _i in (1312813325, 1312813326, 1312813327, 1312813328, 1312813329, 1312813330, 1312813331, 1312813332, 1312813333, 1311615498, 1311615499, 1311615500):
    if _i in B17: B17[_i]['kind'] = 'cblock'; LANDM[_i] = lambda c: blockwork(c, YKR(c))
# ---- the new flats at Hawick Court: buff and grey brick, a row of gables along the street, tall dark windows with brown panels
def l_hawk(c):
    pg, R, pl = mass(c); W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); lo = 1.1; H = 11.3; BU, GR, PN, SL, FR_ = (.385, .305, .205), (.46, .425, .365), (.085, .050, .040), (.095, .092, .092), (.050, .050, .054); c.b = dict(c.b, rc=None); pg = pg.simplify(.4)
    for p, q in edges(pg):
        Ln = math.hypot(q[0] - p[0], q[1] - p[1])
        if Ln < .6: continue
        a, e = c.pt(*p), c.pt(*q); mid = (a + e) / 2; F = Frame(W, a, e, y + KH - lo * S, H + lo, 'brick', BU, .4, 7); t = mid + F.N[[0, 2]] * .3; u_ = (t - c.b['cen']) @ c.U / S, (t - c.b['cen']) @ np.array(c.b['d']) / S
        if pg.contains(Point(*u_)): F = Frame(W, e, a, y + KH - lo * S, H + lo, 'brick', BU, .4, 7)
        F.lo = lo; n = max(1, round(F.W / 7.4)) if F.W > 5 else 0; gw = F.W / n if n else F.W; F.zone(0, 0, F.W, lo + .3, 'plain', (.24, .23, .21))
        for i in range(n):
            x0 = i * gw; m = x0 + gw / 2; cl = GR if i % 2 else BU; i % 2 and F.zone(x0, lo + .3, x0 + gw, lo + H, 'brick', GR)
            for j in range(4):
                v = lo + .35 + j * 2.75
                for pz, w in ((.26, 1.25), (.70, .8)):
                    x = x0 + gw * pz; F.zone(x - w / 2 - .5, v, x - w / 2, v + 2.15, 'clad', PN) if pz < .5 else None
                    if i % 3 == 0 and pz < .5: glaze(c, F, x - w / 2, v, w, 2.15, 2, 'inight', .15, FR_, .06, lc=WRM); [F.box('trim', x - w / 2 - .1, x + w / 2 + .1, v + h, v + h + .05, .10, .15, (.03, .03, .03), .2, 'flrtub', dens=6) for h in (.05, 1.05)]; [F.box('trim', x - w / 2 - .08 + k * .12, x - w / 2 - .06 + k * .12, v + .05, v + 1.05, .11, .13, (.03, .03, .03), .2, 'flr', dens=5, occ=False) for k in range(int((w + .2) / .12))]
                    else: window(c, F, x - w / 2, v + .55, w, 1.6, 'win2' if w > 1 else 'win1', r.choice(['live', 'bed', 'kit']), FR_, cl)
            pk = lo + H + min(2.6, gw * .36); W.poly('brick', [F.P(x0, lo + H, 0), F.P(x0 + gw, lo + H, 0), F.P(m, pk, 0)], cl, dirt=.35, dens=7); dd = -6.2; W.poly('brick', [F.P(x0, lo + H, dd), F.P(x0 + gw, lo + H, dd), F.P(m, pk, dd)], cl, dirt=.35, dens=4, two=True)
            for s_ in (-1, 1): e_ = m + s_ * (gw / 2 + .05); z = [F.P(e_, lo + H - .02, .14), F.P(e_, lo + H - .02, dd), F.P(m, pk + .06, dd), F.P(m, pk + .06, .14)]; W.poly('slate', up_(z), SL, dirt=.4, dens=6, two=True); W.poly('trim', [F.P(e_, lo + H - .02, .15), F.P(m, pk + .06, .15), F.P(m, pk - .14, .15), F.P(e_, lo + H - .22, .15)], (.06, .06, .06), dens=5, two=True)
        F.finish()
    roofpoly(c, pg, y + KH + (H - .05) * S, 'felt', (.10, .10, .105)); return c
for _i in (1305478279, 1305478280, 1305478283, 1305478284): LANDM[_i] = l_hawk
# ---- the clinic and the offices opposite the canal
def st_clinic(c):
    WT, BR = (.50, .49, .455), (.215, .085, .055)
    def face(c, F, lo, top, outer, main):
        if not outer or F.W < 1.5: return
        F.zone(0, lo + .95, F.W, top + .6, 'harl', WT); k = max(1, int(F.W / 2.7)); sp = F.W / k
        for i in range(k): window(c, F, (i + .5) * sp - .65, lo + 1.0, 1.3, 1.15, 'win2', 'kit', (.20, .13, .07))
        F.box('trim', -.3, F.W + .3, top - .05, top + .22, 0, .45, (.085, .070, .058), .4, 'flrtub', dens=5)
        if fronts(c, F) > .5 and F.W > 10: door(c, F, F.W * .5 - .6, lo + .1, 1.2, 2.1, (.03, .05, .12), 4, True, None, True)
    return dict(mat='brick', col=BR, face=face, par=.05, cope=(.30, .30, .29), vc=(.085, .070, .058), roof=lambda c, h, t, a: ('metal', (.42, .43, .43)))
def st_office17(c):
    BF, TM, NV, PK_ = (.400, .320, .215), (.215, .088, .045), (.030, .040, .070), (.50, .255, .215)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.5: return
        t3 = max(lo + 3, top - 3.1)
        if outer and fronts(c, F) < -.5 and F.W > 14: F.zone(F.W * .62, 0, F.W * .80, top + .5, 'harl', PK_)
        F.zone(0, t3, F.W, top + .5, 'wood' if 'wood' in MATS_ else 'clad', TM); [F.zone(0, v, F.W, v + .12, 'plain', (.33, .26, .175)) for v in (lo + 3.0, t3 - .14)]; k = max(1, int(F.W / 2.9)); sp = F.W / k; n = max(1, round((top - lo) / 3.15))
        for i in range(k):
            for j in range(n): w = 2.0 if (i + j) % 4 == 0 else 1.0; window(c, F, (i + .5) * sp - w / 2, lo + .9 + j * 3.15, w, 1.75, 'win2' if w > 1.2 else 'win1', 'kit', NV)
        F.box('trim', -.8, F.W + .8, top + .02, top + .30, 0, .95, (.34, .345, .32), .4, 'flrtub', dens=5)
    return dict(mat='pblock', col=BF, face=face, par=.0, cope=(.34, .345, .32), vc=(.34, .345, .32), roof=lambda c, h, t, a: ('metal', (.27, .28, .27)))
LANDM[478251197] = lambda c: blockwork(c, st_clinic(c)); LANDM[478251195] = lambda c: blockwork(c, st_office17(c))
# ---- Trafalgar Court: cream roughcast, tan brick bays in pairs, a pinkish-brown top floor
def l_traf(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); CR, PB_, BK_, RF, DR, FR_ = (.56, .505, .405), (.36, .225, .145), (.42, .285, .165), (.085, .062, .050), (.20, .115, .070), (.060, .042, .034); H = 11.0; L, D_ = a1 - a0, t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', CR, dens=(7, 5, 6, 5), y=y); F, Rr, B, Lf = f; c.wall = CR; g = lo + .2; fh = 2.72
    for q in f: q.zone(0, lo + 8.35, q.W, lo + H, 'harl', PB_); q.zone(0, 0, q.W, lo + .5, 'brick', BK_)
    n = max(2, round(L / 11.2)); w = L / n
    for i in range(n):
        u = i * w; [tbay(c, F, u + x - 1.3, 2.6, .8, lo, g, 4, fh, H, BK_, DR, FR_, 1, 0) for x in (1.75, w - 1.75)]
        for j in range(4): [window(c, F, u + w * p - .6, g + j * fh + .85, 1.2, 1.3, 'win2', us, FR_) for p, us in ((.40, 'live'), (.60, 'bed')) if not (j == 0 and p == .40 and i % 2 == 0)]
        if i % 2 == 0: x = u + w * .40; door(c, F, x - .55, lo + .15, 1.1, 2.1, (.25, .03, .03), 4, True, None, True); W.poly('tile', up_([F.P(x - 1.3, lo + 2.45, 1.0), F.P(x + 1.3, lo + 2.45, 1.0), F.P(x + .4, lo + 3.1, 0), F.P(x - .4, lo + 3.1, 0)]), (.25, .07, .05), dirt=.4, dens=6, two=True)
        [window(c, B, B.W - (u + w * p) - .6, g + j * fh + .85, 1.2, 1.3, 'win2', 'kit', FR_) for p in (.2, .5, .8) for j in range(4)]; pipe(c, F, u + .1, lo, lo + H - .3)
    fin(f); roof(c, F, D_, lo + H, D_ * .30, .4, .1, 'tile', RF, hip=(D_ * .45, D_ * .45), vcol=DR, fasc=True); gutter(c, B, 0, L, lo + H - .05, .4); return c
LANDM[208048473] = l_traf
for _i in (229203389,): B17[_i]['kind'] = 'cblock'; B17[_i].pop('tn', None); LANDM[_i] = lambda c: blockwork(c, DALB(c)); cbtown.SHOPS_.pop(_i, None)
cbtown.cblooks.TAB['North Bank Place'] = cbtown.cblooks._h('e9e6dd', 'dcd6c8', 'e4dfd2', rm='tile', rc=[(.155, .082, .052), (.135, .075, .050)], cm=None, base=(.20, .075, .05), porch=.0, can=.5)
