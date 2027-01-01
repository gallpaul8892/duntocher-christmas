# ================================================= the rest of the town from some two hundred and forty photographs of its houses (exec'd after cbpaul4.py); colours by street are in cblooks.py
import cblooks as CL
P5, p5, PB5 = CL.P, CL.p1, CL.PB
def kind5(i, k, **cb):
    for b in bld.BLD:
        if b['id'] == i: b['kind'] = k; cb and b.update(cb=dict(b['cb'], **cb)); return b
GLS, WHH = (.16, .20, .22), P5('e6e2d8', 'dedad0', 'eceae3')
FLK.update({
 'Woodlands Court': dict(mat='brick', col=PB5('a8724f', 'a06b49'), stair=PB5('97633f'), smat='brick', balc=None, ch=0, pit=.42, cano='flat', frame=(.10, .055, .035)),
 'Durban Avenue': dict(mat='dash', col=P5('a09a8f', 'b8b3a8'), stair=P5('a09a8f'), smat='dash', balc=None, ch=0, pit=.10, cano='flat', low=('brick', PB5('7a4a38')[0], .9), wl=2.2),
 'St Stephens Court': dict(mat='brick', col=PB5('b5643f'), stair=WHH, smat='harl', proj=.35, balc=(.35, None, 'bar'), ch=0, pit=.45, cano='flat'),
 'Jean Armour Drive': dict(mat='harl', col=P5('cdb497', 'd3bd9f'), stair=P5('c0a686'), smat='harl', balc=None, ch=0, pit=.45, cano='tile'),
 'Irving Court': dict(mat='dash', col=P5('b5b2ac'), stair=P5('c5c2bb'), smat='dash', balc=(.9, P5('d8d5cd')[0], ''), ch=0, pit=.07, cano='flat', low=('brick', PB5('8a4f3c')[0], 1.3)),
 'Arran Place': dict(mat='harl', col=P5('b9a79c', 'b3a8a0'), stair=P5('a5968c'), smat='harl', balc=None, ch=0, pit=.22, cano='flat'),
 1368102769: dict(mat='harl', col=P5('ecebe5'), stair=P5('ecebe5'), smat='harl', balc=None, ch=0, pit=.62, cano='flat', n=4),
 1368177531: dict(mat='brick', col=PB5('b98a55'), stair=PB5('a67a4a'), smat='brick', proj=.5, balc=None, ch=0, pit=.52, cano='tile', low=('brick', PB5('6f5038')[0], .9), frame=(.10, .055, .035)),
 1368177530: dict(mat='brick', col=PB5('a9603f'), stair=PB5('98543a'), smat='brick', proj=.6, balc=None, ch=0, pit=.62, cano='tile', n=4),
 1368177526: dict(mat='brick', col=PB5('b99c62'), stair=[(.17, .19, .20)], smat='clad', balc=(1.05, (.085, .060, .045), 'x'), ch=0, pit=.07, cano='flat'),
 1160670926: dict(mat='brick', col=PB5('d3a367'), stair=[GLS], smat='clad', balc=None, ch=0, pit=.45, cano='flat', low=None),
 1160670927: dict(mat='brick', col=PB5('d3a367'), stair=[GLS], smat='clad', balc=None, ch=0, pit=.45, cano='flat', low=None),
 1160670930: dict(mat='brick', col=PB5('a5492f'), stair=[GLS], smat='clad', balc=None, ch=0, pit=.45, cano='flat', topc=p5('e6e1d6'), topm='harl'),
 1368102690: dict(mat='harl', col=P5('d98f8c'), stair=P5('b04a48'), smat='harl', proj=.5, balc=(.9, None, 'bar'), ch=0, pit=.07, cano='flat'),
 1368102692: dict(mat='harl', col=P5('dd9a96'), stair=P5('b04a48'), smat='harl', proj=.5, balc=(.9, None, 'bar'), ch=0, pit=.07, cano='flat'),
 1368175904: dict(mat='brick', col=PB5('b5654a'), stair=PB5('d2a27c'), smat='brick', proj=.5, balc=None, oriel='some', ch=0, pit=.55, cano='tile'),
 507651047: dict(mat='brick', col=PB5('8e4a38'), stair=P5('dcd9d1'), smat='harl', proj=.0, balc=None, ch=0, pit=.40, cano='flat', wl=1.8),
 207951296: dict(mat='brick', col=PB5('b86f42'), stair=[GLS], smat='clad', balc=(.35, None, 'bar'), ch=0, pit=.45, cano='flat', topc=p5('e9e6de'), topm='harl', n=4),
 192667454: dict(mat='brick', col=PB5('b99368'), stair=PB5('a88258'), smat='brick', proj=.5, balc=(1.1, (.085, .060, .045), 'x'), ch=0, pit=.58, cano='tile', n=3, frame=(.10, .055, .035)),
 119592651: dict(mat='harl', col=P5('b0604f'), stair=P5('b5afa4'), smat='harl', proj=.6, balc=None, ch=0, pit=.45, cano='flat', n=3, low=('harl', p5('d9cdb9'), .9), frame=(.10, .06, .045)),
 208048476: dict(mat='ashlar', col=P5('a06a50'), stair=P5('a06a50'), smat='ashlar', balc=None, ch=1, pit=.42, cano='flat', low=None, chmat='brick') })
for _i in (208048499, 208048498, 208048483, 208048482): FLK[_i] = dict(mat='harl', col=P5('dcdad2'), stair=PB5('9a4f38'), smat='brick', proj=.35, balc=(1.0, None, 'bar'), ch=0, pit=.10, cano='flat', n=3, low=('dash', p5('8fa0a4'), 2.9) if _i % 2 else None, frame=(.13, .14, .15)); kind5(_i, 'cmod', st=3)
for _i, _k in ((1368177530, 'cmod'), (207951296, 'cmod'), (192667454, 'cmod'), (119592651, 'cmod')): kind5(_i, _k, st=FLK[_i].get('n', 3))
# red brick and white render, two storeys, on Second Avenue below Queen Elizabeth Gardens
CL.TAB['#id'] = {1160670929: CL._h('e6e0d0', 'e3dccb', cm=None, low=('brick', PB5('cf9c62')[0], 2.75), porch=0., can=.3), 1160670928: CL._b('a5563f', porch=.1, can=.9), 1160670925: CL._b('a5563f', porch=.1, can=.9), 1197463271: {}}
TWR.update({802304567: ('harl', P5('efeee9')[0], P5('d9cfbd')[0]), 229203396: ('dash', P5('b0a494')[0], P5('9c9080')[0]), 229203398: ('dash', P5('b0a494')[0], P5('9c9080')[0])})
# ---------------------------------------- Parkhall: the hipped fours in a block, and the two rows of McKenzie Avenue and Williamson Street
PARKH = CL.names5('Birch Road, Elm Road, Ash Road, Chestnut Drive, Beech Drive, Alder Road, Cherry Crescent, Holly Street, Whin Street, Briar Drive, Broom Drive, Hawthorn Street, Rowan Drive, Sycamore Drive, Limetree Drive, Poplar Drive, Planetree Road, Hornbeam Drive, Maple Drive, Braemar Avenue, Betula Drive, Oak Road, Golf View, Parkhall Terrace, Glenhead Road, Duntocher Road, Milton Mains Road, Lilac Avenue, Laurel Avenue, Cedar Avenue, Myrtle Road, Canberra Avenue, Brisbane Street, Johnston Avenue, McDonald Crescent, Andrew Drive, Crown Avenue')
TWING = {'Holly Street', 'Briar Drive', 'Hawthorn Street', 'Duntocher Road', 'Cherry Crescent', 'Broom Drive'}
def twing(c, s_, m, f, lo, E, t1, col, base, rc, a0):
    """one of a pair of steep gables standing forward of the middle of the front"""
    w = 4.3; p, q = (a0 + m + .25, a0 + m + .25 + w) if s_ > 0 else (a0 + m - .25 - w, a0 + m - .25); y = c._y; f2, _, lo = c.box4(p, q, t1 - 3.5, t1 + .5, E, 'harl', col, dens=(7, 5, 3, 5), y=y); F = f2[0]
    for G in f2: G.zone(0, 0, G.W, lo + .48, 'harl', base)
    window(c, F, w / 2 - .95, lo + .98, 1.9, 1.45, 'win3', 'live', UP); window(c, F, w / 2 - .8, lo + 3.5, 1.6, 1.3, 'win2', 'bed', UP); fin(f2); pitched(c, f2, lo + E, w / 2 * 1.02, 'slate', rc, .16, 't', vcol=UP, fasc=False)
def l_kile5(c):
    """the same gabled scheme along McKenzie Avenue and Williamson Street"""
    a0, a1, t0, t1 = bbox(c); L = a1 - a0; r = random.Random(c.b['id']); n = max(1, round(L / 7.9)); cw = [WHTR, WHTR, CREM, P5('d6d0c2')[0], WHTR]; u = []
    for i in range(n): u.append(('g' if (i in (0, n - 1) and (n > 2 or r.random() < .5)) else 'e' if n <= 2 else 'p', r.choice(cw), r.choice([GRYB, GRYB, REDB, WHTR])))
    KILE[c.b['id']] = dict(u=u, ch=tuple((i + .0) / n for i in range(1, n)) or (.5,), nobay=int(r.random() < .6)); return l_kile(c)
for _b in bld.BLD:
    _L, _W = _b['L'] / S, _b['W'] / S
    if not _b.get('new') or _b['id'] in LANDM: continue
    if _b['street'] in ('Mckenzie Avenue', 'Williamson Street') and _b['kind'] in ('csteel', 'cpark', 'cpost', 'cmcg') and 6.5 < _W < 11 and _b['fill'] > .8 and _L > 7: LANDM[_b['id']] = l_kile5
    elif _b['street'] in PARKH and _b['kind'] in ('cpark', 'cpost', 'cnewb', 'cred', 'cvilla') and 5.6 < _W < 12 and 13.5 < _L < 38 and _b['fill'] > .78 and _b['cb'].get('e', 5) < 7.4: LANDM[_b['id']] = l_kilw; KILW.append(_b['id'])
LANDM[1368102116] = l_kilw
# ---------------------------------------- Cambridge Avenue and Clarence Street: the red sandstone cottages with timbered dormers, as on Montrose Street
def l_camb(c):
    a0, a1, t0, t1 = bbox(c); return sandterr(c, c.pt(a0 + .2, t1 - .7), c.pt(a1 - .2, t1 - .7), max(2, round((a1 - a0) / 10.9)), (.190, .098, .072))
for _i in (1357880014, 1357880001, 1157749514): LANDM[_i] = l_camb
# ---------------------------------------- Barns Street: cream terraces with two-storey bays standing up through a slated mansard
def l_barns(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; L = a1 - a0; n = round(L / 5.6); w = L / n; rc = (.075, .075, .082); c.b = dict(c.b, rc=None); D_ = t1 - t0
    for i in range(n):
        col = r.choice([P5('e6dcb8')[0], P5('e6dcb8')[0], P5('efece2')[0], P5('dfd0a6')[0]]); f, y, lo = c.box4(a0 + i * w, a0 + (i + 1) * w, t0, t1, 5.7, 'harl', col, dens=(8, 5, 5, 5)); F, Rr, B, Lf = f; c.wall = col; c.splits.append((a0 + i * w, a0 + (i + 1) * w)); fl = i % 2; X = lambda u, ww=0: w - u - ww if fl else u; g = lo + .22
        for G in f: G.zone(0, 0, G.W, lo + .3, 'harl', (.16, .15, .13))
        bx, bw, bd = X(.45, 2.7), 2.7, .85; door(c, F, X(3.9, 1.0), g, 1.0, 2.15, r.choice([(.30, .03, .03), (.05, .055, .06), (.60, .59, .56), (.04, .09, .06)])); F.box('plain', X(3.75, 1.3), X(3.75, 1.3) + 1.3, g + 2.4, g + 2.58, 0, .25, tuple(.9 * v for v in col), .4, 'flrtu', dens=6)
        z = [F.P(0, lo + 3.05, .30), F.P(w, lo + 3.05, .30), F.P(w, lo + 5.78, .04), F.P(0, lo + 5.78, .04)]; W.poly('slate', z, rc, dirt=.4, dens=7); F.box('trim', 0, w, lo + 2.93, lo + 3.05, 0, .36, UP, .3, 'flrtu', dens=6); pts = [F.P(bx, 0, 0), F.P(bx + .75, 0, bd), F.P(bx + bw - .75, 0, bd), F.P(bx + bw, 0, 0)]; fin(f)
        for k in range(3):
            z = Frame(W, pts[k][[0, 2]], pts[k + 1][[0, 2]], F.P(0, 0, 0)[1], lo + 5.6, 'harl', col, .4, 8); z.lo = lo; z.zone(0, 0, z.W, lo + .3, 'harl', (.16, .15, .13)); m = .12
            for v, h in ((lo + .85, 1.75), (lo + 3.55, 1.65)): window(c, z, max(.121, m), v, z.W - 2 * max(.121, m), h, 'wins', 'live', UP)
            z.finish(); z.box('plain', -.04, z.W + .04, lo + 5.5, lo + 5.66, 0, .14, UP, .3, 'flrtu', dens=6)
        ap = F.P(bx + bw / 2, lo + 7.0, -.15); o = lambda q, e, x=0.: np.array([q[0], F.P(0, lo + 5.64, 0)[1], q[2]]) + F.N * e * S + F.U * x * S; q = [o(pts[0], -.9, -.15), o(pts[1], .18), o(pts[2], .18), o(pts[3], -.9, .15)]; [W.poly('slate', [a, b, ap], rc, dirt=.4, dens=7, two=True) for a, b in zip(q, q[1:])]
        for s_, e in ((-1, bx), (1, bx + bw)): t = [F.P(e, lo + 3.05, 0), F.P(e, lo + 5.6, 0), F.P(e, lo + 5.6, -1.0)]
        back_(c, B, lo, 2)
        if i in (0, n - 1): [gable(c, G, 2.3) for G in ((Lf,) if i == 0 else (Rr,))]
    full = c.box4(a0, a1, t0, t1, 5.7, 'harl', CREM, dens=(2, 2, 2, 2))[0]; l0 = roof(c, full[0], D_, lo + 5.7, 2.3, .06, .10, 'slate', rc, vcol=UP, fasc=False); gutter(c, full[2], 0, L, l0, .1); [rchim(c, full[0], w * i, -D_ / 2, lo + 5.7 + 2.3, P5('c9a877')[0], 4) for i in range(1, n, 2)]; return c
LANDM[508423295] = l_barns
def l_taylor(c):
    a0, a1, t0, t1 = bbox(c); L = a1 - a0; n = round(L / 7.2); r = random.Random(3); KILE[c.b['id']] = dict(u=[('g', r.choice([WHTR, WHTR, CREM]), GRYB) for _ in range(n)], ch=tuple(i / n for i in range(1, n)), nobay=0, rc=(.075, .075, .08)); return l_kile(c)
LANDM[508423288] = l_taylor
# ---------------------------------------- Radnor Park: Crown Avenue and Cornock Street, pale roughcast blocks under tall roofs with long box dormers
def l_radnor(c):
    y = min(q[2] for q in c.b['seg']); r = c.r; W = c.w; lo = 1.1; col = P5('cfc8b5', 'c9c2ae', 'd3ccba')[c.b['id'] % 3]; rc = (.055, .055, .060); c.b = dict(c.b, rc=None); E = 9.0
    for i, (a0, a1, t0, t1) in enumerate(sorted(c.R, key=lambda q: -(q[1] - q[0]) * (q[3] - q[2]))[:3]):
        if (a1 - a0) * (t1 - t0) < 40: lean(c, a0, a1, t0, t1); continue
        al = (a1 - a0) >= (t1 - t0); sp = min(a1 - a0, t1 - t0); f, _, lo = c.box4(a0, a1, t0, t1, E, 'harl', col, dens=(6, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = col; rs = sp / 2 * .95
        for G in f:
            G.zone(0, 0, G.W, lo + .35, 'plain', (.14, .13, .12)); end = (G in (Rr, Lf)) == al; n = max(1, round(G.W / (3.0 if not end else 3.6)))
            for k in range(n):
                x = G.W * (k + .5) / n
                for s_ in range(3 + (1 if end and k == n // 2 else 0)): v = lo + .95 + 2.72 * s_; c.open(G, x, v + .5, .6) and v + 1.3 < G.H + (rs if end else 0) - .2 and window(c, G, x - .62, v, 1.24, 1.2, 'win2', r.choice(['live', 'bed', 'kit']), UP)
            if not end and G.W > 9 and c.open(G, G.W / 2, 1.5): door(c, G, G.W / 2 - .55, lo + .12, 1.1, 2.1, r.choice([(.20, .03, .03), (.04, .07, .14)]), light=False); G.box('plain', G.W / 2 - 1.2, G.W / 2 + 1.2, lo + 2.35, lo + 2.5, 0, .9, (.40, .39, .36), .4, 'flrtu', dens=6)
            not end and pipe_(c, G, .3, lo, lo + E - .1)
        fin(f); pitched(c, f, lo + E, rs, 'tile', rc, .30, 's' if al else 't', vcol=UP, fasc=True)
        for G in ((F, B) if al else (Lf, Rr)):                                   # the box dormer along the slope
            if G.W < 9: continue
            d0, d1, sl = G.W * .22, G.W * .78, .95; dd = -1.15; v0 = lo + E + 1.15 * sl; D9 = Frame(W, G.P(d0, 0, dd)[[0, 2]], G.P(d1, 0, dd)[[0, 2]], G.P(0, 0, 0)[1], v0 + 1.75, 'trim', P5('c5c2ba')[0], .4, 6); D9.lo = lo; D9.holes.append((-.1, -.1, D9.W + .1, v0 - .1)); k = max(2, round(D9.W / 2.2)); keep = c.me; c.me = Polygon(); [window(c, D9, D9.W * (j + .5) / k - .8, v0 + .35, 1.6, 1.1, 'win2', 'bed', UP) for j in range(k)]; c.me = keep; D9.finish(); bk = -1.75 / sl
            for e, s_ in ((0, -1), (D9.W, 1)): t = [D9.P(e, v0 - .1, 0), D9.P(e, v0 + 1.75, 0), D9.P(e, v0 + 1.75, bk)]; W.poly('trim', t if s_ > 0 else t[::-1], P5('c5c2ba')[0], dirt=.4, dens=5, two=True)
            z = [D9.P(-.15, v0 + 1.75, .2), D9.P(D9.W + .15, v0 + 1.75, .2), D9.P(D9.W + .15, v0 + 1.85, bk - .15), D9.P(-.15, v0 + 1.85, bk - .15)]; W.poly('felt', z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1], (.10, .10, .105), dens=4); D9.box('trim', -.16, D9.W + .16, v0 + 1.6, v0 + 1.78, 0, .2, UP, .3, 'flrtu', dens=5)
    return c
for _i in (1368177513, 1368177514, 1368177515, 1368175938, 1368175939, 1368175941, 1368175942, 1368175943, 1385089197): LANDM[_i] = l_radnor
