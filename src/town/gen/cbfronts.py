# ================================================= shops, bars and corners built from looking at photographs of them (exec'd after cbland.py)
SG3 = _json3.load(open(TMP + 'signs3.json')); _B3 = {b['id']: b for b in ()}
BLONDW, HONEY, ROUGH = (.36, .315, .235), (.50, .335, .165), (.265, .19, .135)
def sign3(c, F, n, u, v, w, h, d=.06, lit=.42):
    """a board from the third sheet, centred in the space given and as big as it can be"""
    a = SG3[n]; r = a[4]; sw = min(w, h * r); sh = sw / r; x, y = u + (w - sw) / 2, v + (h - sh) / 2; k = (lit,) * 3 if NIGHT else (0, 0, 0); F.q('sign3', x, y, x + sw, y + sh, d + .02, k, 0, uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=10)
def swan(c, F, u, v, out=.45):
    """a little lamp on a bent arm over a board"""
    W = c.w; W.cyl('trim', F.P(u, v, .02), F.P(u, v + .16, out * .8), .015 * S, .015 * S, (.04, .04, .045), 5, dens=4, occ=False); W.cyl('trim', F.P(u, v + .16, out * .8), F.P(u, v + .02, out), .02 * S, .05 * S, (.05, .05, .055), 6, dens=4, occ=False)
def awning(c, F, u0, u1, v, col, out=1.0, drop=.55):
    """a canvas blind pulled out over the pavement"""
    P = F.P; c.w.poly('trim', [P(u0, v - drop, out), P(u1, v - drop, out), P(u1, v, .02), P(u0, v, .02)], col, dirt=.3, dens=6, two=True); c.w.poly('trim', [P(u0, v - drop - .2, out), P(u1, v - drop - .2, out), P(u1, v - drop, out), P(u0, v - drop, out)], tuple(x * .85 for x in col), dirt=.3, dens=6, two=True)
    for u, s in ((u0, 1), (u1, -1)): c.w.poly('trim', [P(u, v - drop, out), P(u, v, .02), P(u, v - drop, .02)][::s], tuple(x * .8 for x in col), dirt=.3, dens=5, two=True)
def unit(c, F, u0, u1, lo, sg=None, h=2.55, fh=.85, fr=DKG, ins='inight', lit=.5, shut='', door='l', stall=.45, sc=None, lc=COOL, col=None, lamps=0, awn=None, n=None, d=.17, sh=(.40, .41, .42), dcol=None, trim=None, face=None):
    """one shop: stall riser, glass or shutters, a way in, and the board over it. door: l, r, m or '' ; shut: '', 'all', 'win', 'door'"""
    w = u1 - u0; bc = col or (tuple(SG3[sg][5]) if sg else (.10, .10, .11)); n = n or max(3, round(w / 1.35)); g = lo + .1; H1 = lo + h; dw = min(1.25, w * .3)
    if face: F.zone(u0 - .12, 0, u1 + .12, H1 + fh + .2, *face)
    F.zone(u0, lo, u1, lo + stall, 'plain', sc or tuple(.75 * x + .02 for x in (bc if max(bc) < .45 else (.12, .12, .13)))) if stall > .15 else None
    k = dict(l=[(u0, u0 + dw, 1), (u0 + dw, u1, 0)], r=[(u0, u1 - dw, 0), (u1 - dw, u1, 1)], m=[(u0, (u0 + u1 - dw) / 2, 0), ((u0 + u1 - dw) / 2, (u0 + u1 + dw) / 2, 1), ((u0 + u1 + dw) / 2, u1, 0)]).get(door, [(u0, u1, 0)])
    for a, b, isd in k:
        if isd:
            if shut in ('all', 'door'): shutterb(c, F, a + .05, g, b - a - .1, H1 - g - .03, sh)
            elif dcol: slabdoor(c, F, a + .08, g, b - a - .16, 2.12, dcol, 1, .2); F.box('trim', a + .02, b - .02, g + 2.14, H1, 0, .06, fr, .3, 'flrt', dens=6)
            else: glaze(c, F, a + .03, g, b - a - .06, H1 - g - .03, 1, ins, lit, fr, .22, door=0, lc=lc, span=3)
        elif shut in ('all', 'win'): shutterb(c, F, a + .05, lo + stall, b - a - .1, H1 - lo - stall - .03, sh)
        else: glaze(c, F, a + .03, lo + stall, b - a - .06, H1 - lo - stall - .03, max(1, round((b - a) / (w / n))), ins, lit, fr, lc=lc, span=max(1, min(3, round((b - a) / (w / n)))))
    F.box('trim', u0 - .05, u1 + .05, H1 + .05, H1 + .05 + fh, 0, d, bc, .3, 'flrtu', dens=9); trim and F.box('trim', u0 - .09, u1 + .09, H1 + .05 + fh, H1 + .13 + fh, 0, d + .08, trim, .3, 'flrtu', dens=6)
    if sg: sign3(c, F, sg, u0, H1 + .06, u1 - u0, fh - .02, d, lit * .8 if shut != 'all' else .12)
    for i in range(lamps): swan(c, F, u0 + w * (i + .5) / lamps, H1 + fh + .1)
    if awn: awning(c, F, u0, u1, H1 + .02, awn)
    F.box('trim', u1 - .34, u1 - .1, H1 + fh + .22, H1 + fh + .5, 0, .1, (.62, .60, .20) if c.r.random() < .4 else (.6, .6, .6), .3, 'flrtu', dens=5) if c.r.random() < .5 else None                                        # the alarm box
def rowof(c, F, u0, u1, lo, units, gap=.22, **kw):
    """units side by side from left to right as you face them: (share of the width, board, options); a board of '|' is a close door, None a blank bit of wall"""
    t = sum(q[0] for q in units); u = u0
    for w, sg, *o in units:
        o = dict(kw, **(o[0] if o else {})); e = u + (u1 - u0) * w / t
        if sg == '|': m = (u + e) / 2; slabdoor(c, F, m - .55, lo + .1, 1.1, o.get('dh', 2.3), o.get('dc', (.10, .055, .035)), 1, .3, 1); o.get('pc') and F.zone(u, 0, e, lo + o.get('h', 2.55) + o.get('fh', .85) + .2, 'plain', o['pc'])
        elif sg != '': unit(c, F, u + gap / 2, e - gap / 2, lo, sg if sg != '-' else None, **{k: v for k, v in o.items() if k not in ('dh', 'dc', 'pc')})
        u = e
def ledge(F, v, d=.22, col=None, t=.16): F.box(F.mat if F.mat in ('ashlar', 'plain') else 'plain', -.03, F.W + .03, v, v + t, 0, d, col or tuple(min(.6, x * 1.1) for x in F.col), .4, 'flrtu', dens=6)
def rect_(c, a0, a1, t0, t1, e, rise=None, along=True): z = sbox(a0, t0, a1, t1); return (z, e, dict(r=(a0, a1, t0, t1), e=e, rise=rise, along=along, flat=False, hip=0, med=e) if rise else None)
def dirF(F, v): v = np.array(v, float); return (F.N[0] * v[0] + F.N[2] * v[1]) / np.linalg.norm(v)
def bbox(c): p = (np.array(c.b['poly'].exterior.coords) - c.b['cen']); a, t = p @ c.U / S, p @ c.b['d'] / S; return a.min(), a.max(), t.min(), t.max()
# ---------------------------------------- Parkhall: the shops where Hawthorn Street meets Duntocher Road
@landm(1158268921)
def l_parkhallN(c):
    a0, a1, t0, t1 = bbox(c); f, y, lo = c.box4(a0, a1, t0 + .3, t1 - .3, 3.75, 'plain', (.47, .455, .42)); F = max(f, key=lambda q: dirF(q, c.b['d'])); B = max(f, key=lambda q: -dirF(q, c.b['d'])); L = F.W; NV, RD_ = (.012, .022, .11), (.44, .03, .04); plinth(f, lo)
    left_north = F.U[2] > 0                                                      # u runs from the north end when you face the shops from the road
    U_ = [(1.9, '|', dict(dc=(.10, .10, .11))), (4.1, 'ladb', dict(fr=UP, ins='ioff', stall=.2, fh=.75, lit=.62)), (5.0, 'rajas', dict(shut='win', sh=(.02, .035, .16), ins='icafe', dcol=(.60, .60, .58), stall=.5, fh=.75, lc=WRM)), (7.6, 'willis', dict(shut='door', sh=(.05, .05, .055), door='m', ins='iclass', lit=.35, fh=.9, stall=.25)), (10.2, 'coopk', dict(fr=(.015, .03, .13), ins='imkt', lit=.75, n=8, door='l', stall=.35, fh=.85))]
    rowof(c, F, .3, L - .9, lo, U_, h=2.45); F.box('trim', L - 11.6 + 7.9 - 7.6, L - 11.6 + 9.0 - 7.6, lo + .15, lo + 2.3, 0, .28, (.60, .16, .02), .3, 'flrt', dens=6)      # the orange dispensing machine by the chemist's door
    [window(c, B, x, lo + 1.5, 1.1, .9, 'win1', 'kit') for x in np.arange(3, B.W - 2, 5.)]; [door(c, B, x, lo + .08, .95, 2.05, (.12, .13, .15), 5, True) for x in (5.4, 15.4)]; ends = [q for q in f if q is not F and q is not B]; [window(c, q, q.W * .5, lo + 1.3, 1.2, 1., 'win2', 'kit') for q in ends]; fin(f)
    F.box('trim', -.1, L + .1, lo + 3.5, lo + 3.75, 0, .55, (.055, .06, .075), .3, 'flrtu', dens=6); l0 = roof(c, F, t1 - t0 - .6, lo + 3.75, 3.3, .55, .1, 'slate', (.155, .13, .105), hip=(4.2, 4.2), fasc=False); gutter(c, F, -.4, L + .4, l0, .56); gutter(c, B, -.4, B.W + .4, l0, .56); c.xm and lights(c, F, .2, L - .2, lo + 3.45, .58)
@landm(1357617750)
def l_parkhallS(c):
    a0, a1, t0, t1 = bbox(c); f, y, lo = c.box4(a0, a1, t0, t1, 3.7, 'brick', (.52, .40, .25)); F = max(f, key=lambda q: dirF(q, c.b['d'])); B = max(f, key=lambda q: -dirF(q, c.b['d'])); L = F.W; BG = (.115, .012, .035); plinth(f, lo, .55, (.10, .105, .115)); e_ = F.U[0] < 0                  # facing it you look south, so the left is the east end
    sp = 5.6; F.zone(0, 0, sp, lo + 3.7, 'harl', (.33, .335, .345)); O = (.62, .14, .02)
    unit(c, F, .5, sp - .4, lo, 'npark', shut='all', sh=O, stall=.9, sc=(.33, .335, .345), fh=.8, h=2.35, door='l', d=.25)
    rowof(c, F, sp + .15, L - .2, lo, [(4.3, 'ulook', dict(shut='all', sh=BG, stall=.5)), (9.2, 'lsx', dict(fr=UP, ins='imkt', lit=.8, n=6, door='m', stall=.55, sc=(.10, .105, .115))), (2.2, '-', dict(shut='all', sh=BG, col=(.44, .03, .04), stall=.5, door=''))], h=2.4, fh=.8)
    for x in (sp + 8.3, sp + 11.6): F.box('brick', x - .28, x + .28, lo, lo + 2.42, 0, .05, (.52, .40, .25), .4, 'flr', dens=7)
    [window(c, B, x, lo + 1.5, 1.1, .9, 'win1', 'kit') for x in np.arange(3, B.W - 2, 5.)]; fin(f); D_ = t1 - t0; F.box('trim', sp, L, lo + 3.45, lo + 3.7, 0, .4, (.03, .03, .033), .3, 'flrtu', dens=6); F.box('trim', -.1, sp, lo + 3.55, lo + 3.95, -.2, .35, (.05, .052, .056), .3, 'flrtu', dens=6)
    s0 = c.b['cen'] + 0; G = Frame(c.w, F.P(sp, 0, 0)[[0, 2]], F.P(L, 0, 0)[[0, 2]], F.P(0, 0, 0)[1], lo + 3.7, 'brick', (.52, .40, .25), .4, 6); G.lo = lo; roof(c, G, D_, lo + 3.7, 4.2, .4, .15, 'tile', (.135, .10, .075), hip=(3.2, 0), fasc=True)
    k = Frame(c.w, F.P(L, 0, 0)[[0, 2]], F.P(L, 0, -D_)[[0, 2]], F.P(0, 0, 0)[1], lo + 3.7, 'brick', (.52, .40, .25), .4, 6); gable(c, k, 4.2, 'brick', (.52, .40, .25)); W_ = c.w; W_.poly('felt', [F.P(0, lo + 3.72, 0), F.P(sp + .4, lo + 3.72, 0), F.P(sp + .4, lo + 3.72, -D_), F.P(0, lo + 3.72, -D_)], (.09, .09, .095), dens=4)
# ---------------------------------------- Kilbowie Road at Radnor Street
STONEW = dict(col=(.275, .235, .170))
TNU = {1385089195: [(5.4, 'vape', dict(shut='door', sh=(.03, .03, .032), ins='inight', lit=.08, stall=.3, sc=(.025, .026, .03), fr=(.03, .03, .032))), (5.1, 'adriano', dict(fr=UP, ins='icafe', lit=.72, lc=WRM, sc=(.33, .35, .38), stall=.5, door='l'))],
       1385089194: [(4.4, 'bbq', dict(fr=(.42, .03, .035), ins='icafe', lit=.66, lc=WRM, sc=(.60, .59, .56))), (4.2, 'titan', dict(ins='ibarber', lit=.45)), (4.2, 'nu', dict(ins='ibarber', lit=.5, lc=WRM))]}
def pubwall(c, F, lo, h, tile, skirt, u0=0., u1=None):
    u1 = F.W if u1 is None else u1; F.zone(u0, 0, u1, lo + .42, 'plain', skirt); F.zone(u0, lo + .42, u1, lo + h, 'tiles' if 'tiles' in MATS_ else 'brick', tile)
MATS_ = set()
def tenrows(c, F, lo, top, g0, n, fh, xs, DR, FR=(.55, .54, .52), kinds=None, hood=()):
    """tall sashes over the shops. xs = (middle, how many lights)"""
    for j in range(n):
        for i, (x, k) in enumerate(xs):
            v = g0 + j * fh + .75; w = 1.0 if k == 1 else .72; tw = k * w + (k - 1) * .24
            for q in range(k): swin(c, F, x - tw / 2 + q * (w + .24), v, w, min(2.0, fh - 1.25), DR, .12, .03, 'wins', c.r.choice(['live', 'bed']), FR, sill=.05)
            if (j, k) in hood or j in hood: F.box('plain', x - tw / 2 - .3, x + tw / 2 + .3, v + min(2.0, fh - 1.25) + .22, v + min(2.0, fh - 1.25) + .36, 0, .22, DR, .4, 'flrtu', dens=6)
@landm(9100000001)
def l_cleddans(c):
    """the corner of Kilbowie Road and Radnor Street: butcher, pend and the Cleddans bar under three storeys of old blond stone"""
    ST = V((.30, .25, .175), c.r); DR = tuple(min(.6, x * 1.18) for x in ST); d = c.b['d']; a0, a1, t0, t1 = bbox(c); used = [0]; NVY = (.018, .025, .07)
    def face(c, F, lo, top, outer, main):
        if F.W < 3 or not outer: return
        fr_ = dirF(F, d); L = F.W; ledge(F, lo + 3.62, .26, DR, .2); ledge(F, top - .34, .28, DR, .3)
        if fr_ > .7:
            q = L * .40; F.zone(0, 0, q, lo + 3.6, 'plain', (.38, .385, .39)); unit(c, F, .4, q - 1.7, lo, 'butch', h=2.5, fh=.9, fr=(.42, .03, .035), ins='imkt', lit=.8, awn=(.30, .02, .035), door='r', stall=.6, sc=(.62, .61, .58)); slabdoor(c, F, q - 1.35, lo + .1, 1.05, 2.3, (.05, .055, .06), 1, .35, 1)
            pubwall(c, F, lo, 3.6, HONEY, NVY, q, L); [(swin(c, F, x, lo + 1.05, 1.25, 1.55, (.03, .03, .034), .09, .06, 'wins', 'live', (.03, .03, .034), sill=.06)) for x in (q + 1.5, q + 4.3)]; F.box('trim', q, L + .12, lo + 2.85, lo + 3.62, 0, .2, tuple(SG3['cleddans'][5]), .3, 'flrtu', dens=8); sign3(c, F, 'cleddans', q + .2, lo + 2.9, L - q - .3, .66, .2, .6); F.box('trim', q + .25, q + 1.15, lo + 1.1, lo + 2.1, 0, .05, (.02, .025, .05), .2, 'flrt', dens=6)
            tenrows(c, F, lo, top, lo + 3.55, 2, (top - lo - 3.9) / 2, [(L * .16, 3), (L * .37, 1), (L * .70, 1), (L * .88, 3)], DR, UP, hood=(0,)); pipe(c, F, .2, lo + 3.8, top - .4)
        elif dirF(F, (.0, -1.)) > .6:                                             # Radnor Street
            pubwall(c, F, lo, 3.6, HONEY, NVY); F.box('trim', -.12, L, lo + 2.85, lo + 3.62, 0, .2, tuple(SG3['cleddans'][5]), .3, 'flrtu', dens=8); left = F.U[0] > 0; near = 0 if dirF(F, (0, -1)) and np.linalg.norm(F.P(0, 0, 0)[[0, 2]] - (c.b['cen'] + d * 5)) < np.linalg.norm(F.P(L, 0, 0)[[0, 2]] - (c.b['cen'] + d * 5)) else 1
            sign3(c, F, 'cleddans', .4, lo + 2.9, L * .8, .6, .2, .5); x = .35 if near == 0 else L - 1.65; slabdoor(c, F, x, lo + .1, 1.3, 2.3, (.03, .03, .035), 2, .5, 1); [lantern(c, F, x + z, lo + 2.45) for z in (-.15, 1.45)]; [swin(c, F, z, lo + 1.05, 1.0, 1.45, (.03, .03, .034), .09, .06, 'wins', 'live', (.03, .03, .034), sill=.06) for z in ((3.0, 5.4, 7.8) if near == 0 else (1.4, 3.8, 6.2)) if z + 1.2 < L]
            tenrows(c, F, lo, top, lo + 3.55, 2, (top - lo - 3.9) / 2, [(1.3 if near == 0 else L - 1.3, 1)], DR, UP)
        else: rows(c, F, lo + 3.6, top, 3.2, 1.0, 1.7, 3.2, 'wins', 'kit', UP, .9)
    blockwork(c, dict(mat='ashlar', col=ST, face=face, par=.3, roof=lambda c, h, t, a: ('slate', (.105, .103, .108)), vc=DR), (sbox(a0, t0, a1, t1), [rect_(c, a0, a1, t0, t1, 10.9, 2.7)], []))
    F = c.box4(a0, a1, t0, t1, 11., 'ashlar', ST)[0][0]; [chimney(c, F, x, -(t1 - t0) / 2, 1.1 + 10.9 + 1.8, 2.2, 3.0, .85, 'ashlar', ST, 6, along=False) for x in ((a1 - a0) * .5,)]
@landm(1385089192)
def l_cleddansback(c):
    """the bar's long low back on Radnor Street"""
    def face(c, F, lo, top, outer, main):
        if not outer or F.W < 3: return
        if dirF(F, (0, -1)) > .5: pubwall(c, F, lo, 3.0, HONEY, (.018, .025, .07)); F.box('trim', 0, F.W, lo + 2.9, lo + 3.5, 0, .16, tuple(SG3['cleddans'][5]), .3, 'flrtu', dens=6); [swin(c, F, x, lo + 1.1, 1.0, 1.35, (.03, .03, .034), .09, .06, 'wins', 'live', (.03, .03, .034), sill=.06) for x in np.arange(1.2, F.W - 1.5, 2.9)]
        else: rows(c, F, lo, top, 3.2, 1.0, 1.0, 3.4, 'win1', 'kit', UP, 1.3); door(c, F, F.W / 2 - .5, lo + .1, 1., 2.1, (.10, .11, .12), 5, True)
    blockwork(c, dict(mat='harl', col=(.40, .39, .36), face=face, par=.4, roof=lambda c, h, t, a: ('felt', (.10, .10, .105))), (mass(c)[0], [(mass(c)[0], 4.4, None)], []))
@landm(1222020925)
def l_wellblock(c):
    """three storeys of brown roughcast over shops, with the bookmaker's low corner in front"""
    CO = V(ROUGH, c.r); PS = (.42, .425, .42); NV = (.015, .025, .12); done = [0, 0]
    def face(c, F, lo, top, outer, main):
        L = F.W; e_ = dirF(F, (.99, -.16)); hi = top - lo > 6.5
        if L < 1.5: return
        if outer and e_ > .7 and hi and L > 14 and not done[0]:
            done[0] = 1; F.zone(0, 0, L, lo + 3.75, 'plain', PS); s_ = F.U[2] < 0                      # u from the south end (left as you face it)
            rowof(c, F, .4, L - .5, lo, [(6.0, 'well', dict(fr=UP, ins='iclass', lit=.6, door='m', stall=.3, sc=PS)), (7.6, 'bankb', dict(shut='win', sh=(.24, .245, .25), ins='icafe', lit=.5, door='r', lc=WRM)), (15.5, 'coopk2', dict(fr=NV, ins='imkt', lit=.8, n=11, door='l', stall=.5, sc=NV))], gap=.5, h=2.55, fh=.85); F.box('plain', -.02, L + .02, lo + 3.72, lo + 3.95, 0, .16, PS, .5, 'flrtu', dens=5)
            k = max(3, round(L / 3.7)); [window(c, F, (i + .5) * L / k - .85, lo + 4.55 + j * 2.85, 1.7, 1.45, 'win2', c.r.choice(['live', 'bed', 'kit']), UP) for i in range(k) for j in range(max(1, int((top - lo - 4.2) / 2.85)))]
        elif outer and hi and e_ > .7:                                              # the stair in the corner
            glaze(c, F, L / 2 - .9, lo + 2.7, 1.8, top - lo - 3.6, 2, 'inight', .25, (.36, .37, .36), rail=1.6, lc=WRM); slabdoor(c, F, L / 2 - .6, lo + .1, 1.2, 2.2, (.05, .055, .06), 1, .4, 1) if L > 2.2 else None
        elif outer and hi: rows(c, F, lo + 1.2, top, 2.85, 1.2, 1.4, 3.6, 'win2', 'kit', UP, .95)
        elif outer and top - lo > 2.6 and L > 4:
            F.zone(0, 0, L, lo + top, 'plain', (.55, .555, .55)); F.box('vclad', -.05, L + .05, top - .75, top + .1, 0, .22, (.03, .055, .17), .3, 'flrtu', dens=5); q = max(1, round(L / 6.5)); w = L / q
            for i in range(q): done[1] += 1; unit(c, F, i * w + .4, (i + 1) * w - .4, lo, 'whill', h=2.4, fh=.7, fr=(.02, .035, .15), ins='ioff', lit=.6, door='m' if i == 0 else '', stall=.55, sc=(.02, .035, .15))
    blockwork(c, dict(mat='harl', col=CO, face=face, par=.35, cope=(.20, .15, .11), roof=lambda c, h, t, a: ('felt', (.10, .10, .105))))
# ---------------------------------------- Clydebank Cross and the foot of Kilbowie Road
SAGE = (.265, .285, .185)
@landm(235511606)
def l_chandlers(c):
    """Chandlers: low sage-green ranges under dark pantiles, three dormers to Kilbowie Road and two gables to the square"""
    a0, a1, t0, t1 = bbox(c); PT = (.060, .050, .046); G_ = V(SAGE, c.r, .02); PA_ = (.50, .47, .40); wst = [-1., -.16]; pg = mass(c)[0]
    U_, d = c.U, c.b['d']; w_a = np.dot(U_, wst) > .7 or np.dot(U_, wst) < -.7                       # does the long axis run across Kilbowie Road?
    # three ranges laid out from the footprint: the road wing at the west, the hipped middle, the gabled hall at the east
    P0 = np.array(c.b['poly'].exterior.coords); E, N = np.array([.988, .16]), np.array([.16, -.988]); q = (P0 - c.b['cen']); x0, x1, y0, y1 = (q @ E).min() / S, (q @ E).max() / S, (q @ N).min() / S, (q @ N).max() / S; lvl = min(z[2] for z in c.b['seg']); W = c.w
    def rng_(xa, xb, ya, yb, e, rise, along, hip=(0, 0)):
        p = [c.b['cen'] + (E * x + N * y) * S for x, y in ((xa, yb), (xa, ya), (xb, ya), (xb, yb))]; lo = 1.1; f = []
        for i in range(4): F = Frame(W, p[i], p[(i + 1) % 4], lvl + KH - lo * S, e + lo, 'harl', G_, .4, (8, 8, 6, 6)[i]); F.lo = lo; f.append(F)
        return f, lo                                                              # west, south, east, north
    H_ = y1 - y0; wX = x0 + (x1 - x0) * .42
    f, lo = rng_(x0, wX, y0 + H_ * .18, y1, 3.0, 3.4, 'n'); Wf, Sf, Ef, Nf = f; plinth(f, lo, .18, (.12, .125, .11)); L = Wf.W
    for x in np.linspace(1.6, L - 2.6, max(3, int(L / 3.1))): swin(c, Wf, x, lo + 1.0, 1.0, 1.35, G_, .05, .03, 'win3', 'live', UP, sill=.06, mat='harl')
    roof(c, Wf, Sf.W, lo + 3.0, 3.5, .35, .12, 'tile', PT, fasc=True, vcol=(.05, .05, .05)); [gable(c, z, 3.5, 'harl', G_) for z in (Sf, Nf)]
    for x in np.linspace(L * .2, L * .8, 3): dormer(c, Wf, x, lo + 3.0, 3.5, Sf.W, PT, 1.5)
    sign3(c, Sf, 'chand', Sf.W / 2 - 1.1, lo + 3.25, 2.2, 1.4, .05, .35); fin(f); chimney(c, Wf, L * .55, -Sf.W / 2, lo + 5.6, 1.5, 1.0, .6, 'harl', PA_, 2)
    f, lo = rng_(wX, x0 + (x1 - x0) * .66, y0, y1 - H_ * .25, 2.9, 2.6, 'e'); Wm, Sm, Em, Nm = f; plinth(f, lo, .18, (.12, .125, .11)); fin(f); roof(c, Sm, Wm.W, lo + 2.9, 2.5, .3, .1, 'tile', PT, hip=(2.4, 2.4), fasc=True)
    f, lo = rng_(x0 + (x1 - x0) * .66, x1, y0 + H_ * .06, y1, 3.3, 3.3, 'n'); We, Se, Ee, Ne = f; plinth(f, lo, .18, (.12, .125, .11)); [gable(c, z, 3.6, 'harl', G_) for z in (Se, Ne)]; sign3(c, Se, 'chand', Se.W / 2 - 1.4, lo + 3.1, 2.8, 1.8, .05, .45); glaze(c, Se, .7, lo + .15, 2.2, 2.3, 2, 'ipub', .6, (.03, .03, .033), door=0, lc=WRM); glaze(c, Se, Se.W - 3.0, lo + .15, 2.2, 2.3, 2, 'ipub', .6, (.03, .03, .033), lc=WRM); [window(c, Ee, x, lo + 1.0, 1.1, 1.2, 'win3', 'live', UP) for x in np.arange(1.5, Ee.W - 1.5, 3.2)]; fin(f); roof(c, We, Se.W, lo + 3.3, 3.6, .3, .12, 'tile', PT, fasc=True, vcol=(.05, .05, .05))
    # pale stone porches with arched openings
    for F, x in ((Wf, L * .06 + .2), (Sf, .5), (Sm, Sm.W * .35)):
        if x + 2.4 > F.W: x = max(.1, F.W - 2.5)
        F.box('plain', x, x + 2.2, lo - .2, lo + 2.75, 0, 1.0, PA_, .4, 'flrt', dens=7); slabdoor_ = F.box('trim', x + .45, x + 1.75, lo, lo + 2.2, 1.0, 1.015, (.025, .025, .028), .1, 'f', dens=6); [F.box('plain', x + 1.1 + math.cos(a) * .72 - .1, x + 1.1 + math.cos(a) * .72 + .1, lo + 2.0 + math.sin(a) * .5 - .08, lo + 2.0 + math.sin(a) * .5 + .1, 1.0, 1.06, tuple(v * 1.12 for v in PA_), .3, 'flrt', dens=6, occ=False) for a in np.linspace(0, math.pi, 9)]
    c.xm and [lights(c, F, .1, F.W - .1, lo + 2.95, .36) for F in (Wf, Sf)]
@landm(235515077)
def l_blair(c):
    """Blair and Bryden's: two white storeys, charcoal bands, a fawn roof"""
    CH = (.055, .06, .068); WT = (.70, .70, .685); done = [0]
    def face(c, F, lo, top, outer, main):
        if not outer or F.W < 2: return
        L = F.W; F.zone(0, 0, L, lo + .95, 'plain', CH); F.box('trim', 0, L, lo + 3.55, lo + 3.75, 0, .08, CH, .3, 'ftu', dens=5); F.box('trim', -.1, L + .1, top - .3, top + .05, 0, .3, CH, .3, 'flrtu', dens=5); k = max(1, round(L / 3.3)); w = L / k; m = dirF(F, (.99, .15)) > .7 and L > 9
        for i in range(k):
            x = (i + .5) * w; window(c, F, x - .85, lo + 4.2, 1.7, 1.5, 'win2', 'kit', (.55, .53, .47))
            if m and i == 0: slabdoor(c, F, x - .75, lo + .1, 1.5, 2.3, (.03, .032, .035), 2, .4, 1)
            else: window(c, F, x - .75, lo + 1.15, 1.5, 1.75, 'win2', 'kit', (.55, .53, .47)); F.box('trim', x - .95, x + .95, lo + .92, lo + 1.12, 0, .14, CH, .3, 'flrtu', dens=5)
        if m and not done[0]: done[0] = 1; F.box('trim', L * .2, min(L - .4, L * .2 + 10.6), lo + 3.0, lo + 3.9, 0, .12, tuple(SG3['blair'][5]), .2, 'flrtu', dens=7); sign3(c, F, 'blair', L * .2, lo + 3.02, min(L * .8 - .4, 10.6), .86, .12, .4)
    blockwork(c, dict(mat='harl', col=WT, face=face, par=.3, cope=CH, roof=lambda c, h, t, a: ('tile', (.30, .27, .17)) if t else ('metal', (.34, .31, .22))))
@landm(235515083)
def l_danceoff(c):
    """the white gabled hall next door"""
    a0, a1, t0, t1 = bbox(c); CH = (.055, .06, .068); f, y, lo = c.box4(a0, a1, t0, t1, 3.6, 'brick', (.68, .68, .665)); F = max(f, key=lambda q: dirF(q, (.99, .15))); al = 't'; sign3(c, F, 'dance', F.W / 2 - 1.9, lo + 3.15, 3.8, .95, .06, .4); F.box('trim', F.W / 2 - 1.95, F.W / 2 + 1.95, lo + 3.12, lo + 4.13, 0, .05, (.04, .045, .05), .3, 'flrtu', dens=6)
    [window(c, F, x, lo + 1.0, 1.0, 1.7, 'win1', 'kit', CH) for x in (.8, 2.2)]; slabdoor(c, F, F.W - 2.3, lo + .1, 1.4, 2.4, (.22, .23, .24), 2, .3, 1); F.box('trim', F.W / 2 - .3, F.W / 2 + .7, lo + .9, lo + 2.6, 0, .05, (.03, .03, .035), .2, 'flrt', dens=6); fin(f); d_ = f.index(F); al = 't' if d_ in (0, 2) else 's'; pitched(c, f, lo + 3.6, 2.9, 'slate', SLT, .15, al, vcol=CH, fasc=False); chimney(c, F, F.W / 2, -.4, lo + 5.6, 1.6, .9, .6, 'brick', (.68, .68, .665), 1)
@landm(235515076)
def l_caledonia(c):
    """the orange-brick office on the corner of the Cross, with its big tiled mansard"""
    a0, a1, t0, t1 = bbox(c); OB, BT = (.46, .235, .115), (.085, .062, .052); DK = (.04, .042, .047); f, y, lo = c.box4(a0 + .3, a1 - .3, t0 + .3, t1 - .3, 4.0, 'brick', OB); plinth(f, lo, .3, (.22, .11, .06))
    for F in f:
        L = F.W; s = max(dirF(F, (.99, .15)), dirF(F, (-.1, 1.)))
        if s > .8: k = max(3, round(L / 1.9)); [glaze(c, F, (i + .5) * L / k - .55, lo + .75, 1.1, 2.0, 2, 'ioff', .4, DK) for i in range(k) if i != k // 2]; slabdoor(c, F, (k // 2 + .5) * L / k - .6, lo + .1, 1.2, 2.3, DK, 1, .4, 1); F.box('trim', L * .15, L * .85, lo + 3.0, lo + 3.75, 0, .14, tuple(SG3['caled'][5]), .3, 'flrtu', dens=7); sign3(c, F, 'caled', L * .15, lo + 3.0, L * .7, .74, .14, .4)
        else: rows(c, F, lo, lo + 3.9, 3.3, 1.2, 1.2, 2.9, 'win2', 'kit', (.10, .06, .04))
        F.box('trim', -.4, L + .4, lo + 3.8, lo + 4.05, 0, .45, (.09, .06, .045), .3, 'flrtu', dens=5); k = max(2, round(L / 4)); 
        P = F.P; c.w.poly('tile', [P(-.45, lo + 4.0, .45), P(L + .45, lo + 4.0, .45), P(L - .9, lo + 7.0, -.9), P(.9, lo + 7.0, -.9)], BT, dirt=.4, dens=6)
        for i in range(k): x = (i + .5) * L / k; c.w.poly('trim', [P(x - .75, lo + 4.75, .09), P(x + .75, lo + 4.75, .09), P(x + .75, lo + 6.1, -.51), P(x - .75, lo + 6.1, -.51)], UP, dirt=.2, dens=6); c.w.poly('trim', [P(x - .62, lo + 4.88, .06), P(x + .62, lo + 4.88, .06), P(x + .62, lo + 5.97, -.42), P(x - .62, lo + 5.97, -.42)], (.05, .065, .085), dirt=.1, dens=6)
    fin(f); F = f[0]; D_ = f[1].W; G = Frame(c.w, F.P(.9, 0, -.9)[[0, 2]], F.P(F.W - .9, 0, -.9)[[0, 2]], F.P(0, 0, 0)[1], lo + 7.0, 'tile', BT, .4, 5); G.lo = lo; roof(c, G, D_ - 1.8, lo + 7.0, 2.2, .1, .1, 'tile', BT, hip=(min(F.W, D_) * .42,) * 2, fasc=False)
def l_brickcorner(c):
    """the buff-brown brick block between the station and Chalmers Street: a bar, a pizza shop and the Candy Box on the corner"""
    BB, OR = (.355, .245, .145), (.50, .285, .16); st = [0]; names = ['jbrowns', 'dojo', 'boss']; DK = (.05, .045, .04)
    def face(c, F, lo, top, outer, main):
        L = F.W
        if not outer or L < 1.6: return
        for v in (top - 1.0, top - 2.1): F.zone(0, v, L, v + .28, 'brick', OR)
        [F.box('brick', a, b, lo, top + .3, 0, .035, OR, .3, 'flr', dens=6) for a, b in ((0, .4), (L - .4, L))]; w_ = dirF(F, (-1, -.16)); n_ = dirF(F, (.32, -.95)); e_ = dirF(F, (1, .1))
        k = max(1, round(L / 3.2)); up = [(i + .5) * L / k for i in range(k)]
        if max(w_, n_, e_) > .55: [(F.box('brick', x - .75, x + .75, lo + 4.05, lo + 4.25, 0, .06, OR, .3, 'flrtu', dens=6), F.box('brick', x - .75, x + .75, lo + 5.75, lo + 5.95, 0, .06, OR, .3, 'flrtu', dens=6), window(c, F, x - .6, lo + 4.3, 1.2, 1.4, 'win2', 'kit', DK)) for x in up]
        if L < 4: return
        if n_ > .55 and L > 8: u = 0; rowof(c, F, .5, L - .5, lo, [(6, 'jbrowns', dict(shut='', ins='ipub', lit=.5, lc=WRM, fr=(.05, .04, .03), door='m', stall=.9, sc=BB)), (3.6, 'dojo', dict(shut='all', door='', stall=.1)), (5.6, 'boss', dict(shut='win', sh=(.06, .075, .085), door='', stall=.75, sc=BB)), (6, 'jbrowns', dict(shut='win', sh=(.06, .075, .085), door='r', stall=.9, sc=BB, ins='ipub'))][:max(2, round(L / 6))], gap=.6, h=2.55, fh=.85)
        elif w_ > .55: rowof(c, F, .5, L - .5, lo, [(5.6, 'boss', dict(shut='win', sh=(.06, .075, .085), door='', stall=.75, sc=BB)), (3.6, 'dojo', dict(shut='all', door='', stall=.1))][:max(1, round(L / 5))], gap=.6, h=2.55, fh=.85)
        elif e_ > .4 or dirF(F, (.5, .86)) > .6: unit(c, F, .6, min(L - .6, 6.4), lo, 'candy', h=2.35, fh=.95, ins='imkt', lit=.7, fr=(.10, .06, .04), door='r', stall=.55, sc=BB); F.box('trim', .6, min(L - .6, 6.4), lo + 2.05, lo + 2.36, 0, .2, (.13, .09, .06), .3, 'flrtu', dens=6)
    blockwork(c, dict(mat='brick', col=V(BB, c.r, .02), face=face, par=.5, cope=(.42, .40, .36), roof=lambda c, h, t, a: ('felt', (.10, .10, .105))))
LANDM[511990754] = l_brickcorner
@landm(235515084)
def l_sixty(c):
    """Sixty Ate: orange-red brick under a wide dark hipped roof, with a clock on the cut corner"""
    a0, a1, t0, t1 = bbox(c); OB, BT = (.42, .185, .095), (.070, .058, .055); DK = (.035, .037, .042); f, y, lo = c.box4(a0 + .5, a1 - .5, t0 + .5, t1 - .5, 6.5, 'brick', OB); plinth(f, lo, .35, (.16, .08, .05)); r = c.r
    for F in f:
        L = F.W; s = max(dirF(F, (.62, -.78)), dirF(F, (.78, .62)))
        F.box('brick', -.03, L + .03, lo + 3.35, lo + 3.55, 0, .06, (.32, .13, .07), .3, 'flrtu', dens=6); k = max(2, round(L / 5.2)); w = L / k
        for i in range(k):
            x = (i + .5) * w; [glaze(c, F, x - 1.35 + j * .95, lo + 4.2, .72, 1.45, 1, 'ioff', .3, DK) for j in range(3)]
            if s > .7: glaze(c, F, x - 1.75, lo + .5 if i != k // 2 else lo + .12, 3.5, 2.35 if i != k // 2 else 2.73, 4, 'ipub', .55, DK, door=1 if i == k // 2 else None, lc=WRM, span=2)
            else: window(c, F, x - .6, lo + 1.2, 1.2, 1.2, 'win1', 'kit', DK)
    M = sorted(f, key=lambda F: -max(dirF(F, (.62, -.78)), dirF(F, (.78, .62))))[:2]
    for F in M: L = F.W; sign3(c, F, 'sixty', L / 2 - 2.4, lo + 2.98, 4.8, .72, .12, .6); F.box('trim', L / 2 - 2.5, L / 2 + 2.5, lo + 2.95, lo + 3.73, 0, .11, (.02, .022, .026), .3, 'flrtu', dens=7)
    fin(f); F, G = f[0], f[1]; roof(c, F, G.W, lo + 6.5, 3.6, 1.0, .1, 'tile', BT, hip=(G.W * .5, G.W * .5) if F.W > G.W else (F.W * .5,) * 2, fasc=True); F.box('trim', -.95, F.W + .95, lo + 6.32, lo + 6.5, -.2, .95, (.05, .04, .035), .3, 'flrtu', dens=4)
    F = M[0]; x = .9 if np.linalg.norm(F.P(0, 0, 0)[[0, 2]] - np.array([385., 1774.])) < np.linalg.norm(F.P(F.W, 0, 0)[[0, 2]] - np.array([385., 1774.])) else F.W - 3.1; F.box('brick', x, x + 2.2, lo + 5.6, lo + 8.1, -.5, .12, OB, .3, 'flrtu', dens=6); F.box('trim', x - .15, x + 2.35, lo + 8.1, lo + 8.25, -.6, .25, (.06, .05, .045), .3, 'flrtu', dens=5); disc2(c, F, 'clock', x + 1.1, lo + 7.0, .72, .15, .5)
@landm(508162207)
def l_atlantis(c):
    """The Atlantis, a bar of the sixties: marble, stained glass and a roof slab that sticks out over the pavement"""
    PKB, BRP, DK = (.47, .355, .32), (.155, .125, .10), (.03, .031, .035); a0, a1, t0, t1 = bbox(c); d = (-.98, -.18); f, y, lo = c.box4(a0, a1, t0, t1, 7.1, 'harl', (.36, .35, .33)); F = max(f, key=lambda q: dirF(q, d)); L = F.W; g = lo + .1; n_ = F.U[2] > 0; w0 = L * .30
    # facing it (looking east) the north end is on the left: the bar, then a stone slab wall and an old glazed front
    m1 = L - w0; F.zone(0, 0, m1, lo + 3.0, 'brick', PKB); F.zone(0, lo + 3.0, m1, lo + 5.0, 'marble' if 'marble' in MATS_ else 'ashlar', (.215, .165, .14)); F.box('brick', m1 - .1, m1 + .55, lo, lo + 7.1, 0, .16, BRP, .3, 'flr', dens=6); F.zone(m1 + .55, 0, L, lo + 7.1, 'ashlar', (.44, .43, .385))
    slabdoor(c, F, 1.6, g, 1.3, 2.4, DK, 1, .6, 1); glaze(c, F, m1 * .52, lo + .95, m1 * .42, 1.75, 4, 'ipub', .62, DK, lc=WRM, rail=.75); F.box('trim', m1 * .52, m1 * .94, lo + 2.42, lo + 2.7, 0, .06, (.30, .02, .03), .3, 'flrtu', dens=6); sign3(c, F, 'atlanw', m1 * .56, lo + 1.0, m1 * .34, .6, -.06, .3)
    glaze(c, F, .35, lo + 5.15, m1 - .7, 1.75, 11, 'inight', .22, DK, rail=.3, lc=(.6, .75, 1.)); [F.box('trim', x - .24, x + .24, lo + 5.5, lo + 6.7, -.09, -.075, (.42, .47, .56), 0, 'f', dens=7) for x in np.linspace(1.2, m1 - 1.2, 6)]; [F.box('trim', x - .13, x + .13, lo + 5.75, lo + 6.45, -.075, -.07, (.10, .20, .50), 0, 'f', dens=7) for x in np.linspace(1.2, m1 - 1.2, 6)]
    sign3(c, F, 'atlan', .5, lo + 3.45, m1 - 1.0, .95, .05, .7); [swan(c, F, x, lo + 4.55) for x in np.linspace(1, m1 - 1, 5)]; W = c.w
    glaze(c, F, m1 + 2.0, lo + .4, L - m1 - 2.3, 2.6, 3, 'inight', .06, (.10, .035, .022), door=1); F.box('trim', m1 + 2.0, L - .3, lo + 3.1, lo + 6.3, 0, .08, (.10, .105, .115), .3, 'flrtu', dens=6); F.box('trim', m1 + 2.0, L - .3, lo + 4.6, lo + 4.9, .08, .12, (.16, .10, .06), .3, 'flrtu', dens=6)
    F.box('trim', -.3, L + .05, lo + 7.1, lo + 7.5, -.4, 1.7, (.27, .28, .26), .5, 'flrt', dens=5); F.box('trim', -.28, L, lo + 7.06, lo + 7.1, -.4, 1.68, (.045, .042, .040), .2, 'u', dens=5); NIGHT and [W.pts.append((F.P(x, lo + 6.95, 1.0), WRM, .8)) for x in (2., m1 - 2.)]
    for q in f:
        if q is not F: rows(c, q, lo, lo + 7.1, 3.4, 1.3, 1.1, 3.6, 'win2', 'kit', (.10, .105, .11), 1.2)
    fin(f); [W.poly('felt', [F.P(0, lo + 7.5, .5), F.P(L, lo + 7.5, .5), F.P(L, lo + 7.5, -f[1].W), F.P(0, lo + 7.5, -f[1].W)], (.10, .10, .105), dens=4)]
    for x in np.arange(.6, m1 - .2, .16): W.cyl('metal', F.P(x, lo - .1, 1.5), F.P(x, lo + .95, 1.5), .012 * S, .012 * S, (.02, .02, .022), 4, dens=3, occ=False)
    [F.box('metal', .5, m1 - .2, lo + v, lo + v + .04, 1.48, 1.52, (.02, .02, .022), .1, 'flrtu', dens=4, occ=False) for v in (.12, .93)]
# ---------------------------------------- Dumbarton Road, Dalmuir
@landm(208048488)
def l_dalmor(c):
    """the Dal Mor: black timber and tile, gold letters, a stag"""
    a0, a1, t0, t1 = bbox(c); BK, CRM = (.022, .023, .026), (.50, .435, .28); d = c.b['d'] if dirF.__name__ else 0; f, y, lo = c.box4(a0, a1, t0, t1, 3.3, 'harl', (.12, .12, .125)); F = max(f, key=lambda q: max(dirF(q, (.62, .78)), -9) if 0 else dirF(q, np.array([-.62, .78]))); L = F.W; g = lo + .1; F.zone(0, 0, L, lo + 3.3, 'clad', BK); F.zone(0, 0, L, lo + .55, 'brick', (.03, .03, .034))
    x = [0, L * .05, L * .33, L * .50, L * .66, L * .80, L * .99]
    def win(a, b):
        k = max(2, round((b - a) / 1.15)); w = (b - a) / k
        for i in range(k): glaze(c, F, a + i * w + .08, lo + .85, w - .16, 1.75, 2, 'ipub', .62, BK, rail=1.0, lc=WRM); F.box('trim', a + i * w + .08, a + (i + 1) * w - .08, lo + 2.42, lo + 2.6, -.1, .03, BK, .2, 'fu', dens=6); F.box('trim', a + i * w + .1, a + (i + 1) * w - .1, lo + .88, lo + 1.4, -.11, -.09, (.62, .62, .60), .1, 'f', dens=6)
    win(x[1], x[2]); win(x[4] - .3, x[5]); F.zone(x[2] + .1, lo + .55, x[3] - 1.3, lo + 2.95, 'plain', CRM); F.zone(x[5] + .1, lo + .55, x[6], lo + 2.95, 'plain', CRM); sign3(c, F, 'dallive', x[2] + .15, lo + .7, x[3] - x[2] - 1.6, 2.1, .02, .2); sign3(c, F, 'dalpizza', x[5] + .2, lo + .7, x[6] - x[5] - .3, 2.1, .02, .2)
    m = (x[3] + x[4]) / 2 - .6; F.box('trim', m - 1.15, m + 1.15, lo - .1, lo + 2.3, 0, 1.1, BK, .2, 'flr', dens=6); F.box('trim', m - .5, m + .5, lo, lo + 2.1, 1.1, 1.11, (.05, .05, .055), .1, 'f', dens=6); P = F.P; W = c.w; [W.poly('tile', q, (.05, .05, .055), dirt=.3, dens=6, two=True) for q in ([P(m - 1.45, lo + 2.2, 0), P(m - 1.45, lo + 2.2, 1.4), P(m, lo + 3.1, 1.4), P(m, lo + 3.1, 0)][::-1], [P(m, lo + 3.1, 0), P(m, lo + 3.1, 1.4), P(m + 1.45, lo + 2.2, 1.4), P(m + 1.45, lo + 2.2, 0)][::-1])]; W.poly('trim', [P(m - 1.35, lo + 2.25, 1.12), P(m + 1.35, lo + 2.25, 1.12), P(m, lo + 3.05, 1.12)], BK, dens=6, two=True); lantern(c, F, m - .9, lo + 2.5)
    for q in f:
        if q is not F: rows(c, q, lo, lo + 3.2, 3.0, 1.1, 1.0, 3.6, 'win2', 'kit', UP, 1.2)
    fin(f); W.poly('tile', [P(-.15, lo + 3.2, .35), P(L + .15, lo + 3.2, .35), P(L + .15, lo + 4.95, -.35), P(-.15, lo + 4.95, -.35)], (.045, .046, .052), dirt=.35, dens=7); [W.poly('tile', q, (.045, .046, .052), dirt=.3, dens=5, two=True) for q in ([P(-.15, lo + 3.2, .35), P(-.15, lo + 4.95, -.35), P(-.15, lo + 3.2, -.35)], [P(L + .15, lo + 3.2, .35), P(L + .15, lo + 4.95, -.35), P(L + .15, lo + 3.2, -.35)])]; F.box('trim', -.2, L + .2, lo + 3.05, lo + 3.22, 0, .4, BK, .3, 'flrtu', dens=6)
    F.box('trim', L * .5 - 4.8, L * .5 + 4.8, lo + 3.55, lo + 4.5, -.2, .32, BK, .2, 'flrtu', dens=7); sign3(c, F, 'dalmor', L * .5 - 4.7, lo + 3.6, 9.4, .85, .32, .75); F.box('metal', L * .5 - 3, L * .5 + 3, lo + 4.75, lo + 4.8, .5, .55, (.62, .63, .64), .1, 'flrtu', dens=4)
    W.poly('felt', [P(0, lo + 4.7, -.35), P(L, lo + 4.7, -.35), P(L, lo + 4.7, -f[1].W), P(0, lo + 4.7, -f[1].W)], (.10, .10, .105), dens=4); B = max(f, key=lambda q: -dirF(q, F.N[[0, 2]]))
    for q in f:
        if q is not F: q.box('harl', 0, q.W, lo + 3.3, lo + 4.8, -.25, 0, (.12, .12, .125), .3, 'flrt', dens=4)
    c.xm and lights(c, F, 0, L, lo + 3.1, .42)
@landm(478251218)
def l_dalmuirshops(c):
    """the seventies shops at Swindon Street: red brick piers under a deep sloping brown fascia"""
    RB, TL, RBB = (.33, .125, .075), (.115, .085, .062), (.085, .062, .048); done = [0]
    def face(c, F, lo, top, outer, main):
        L = F.W
        if not outer or L < 2: return
        F.zone(0, 0, L, lo + 3.4, 'brick', RB); P = F.P; s = max(dirF(F, (-.89, -.45)), dirF(F, (-.46, .89))); q = max(1, round(L / 6.6)); w = L / q
        if s > .7 and L > 5:
            sw = dirF(F, (-.89, -.45)) > .7
            names = (['', '-', 'mackb', 'usave'] if sw else ['usave', 'whill', 'whill', 'mstop']); names = names[-q:] if sw else names[:q]
            for i in range(q):
                nm = names[i % len(names)]
                if nm == '': shutterb(c, F, i * w + .6, lo + .1, w - 1.2, 2.4, (.30, .31, .32)); continue
                unit(c, F, i * w + .45, (i + 1) * w - .45, lo, None if nm == '-' else nm, h=2.35, fh=.8, ins={'mackb': 'ipub', 'whill': 'ioff'}.get(nm, 'imkt'), lit=.62, lc=WRM if nm == 'mackb' else COOL, fr={'whill': (.02, .035, .15), 'usave': (.03, .03, .033)}.get(nm, (.45, .43, .36)), sc=(.50, .47, .38) if nm == 'mackb' else None, stall=.8 if nm == 'mackb' else .4, door='m' if nm == 'mackb' else 'l', shut='all' if nm == '-' else '')
        else: [door(c, F, x, lo + .1, 1.0, 2.1, (.12, .12, .13), 5, True) for x in np.arange(2, L - 2, 7.)]
        c.w.poly('tile', [P(-.35, lo + 3.95, .75), P(L + .35, lo + 3.95, .75), P(L + .05, top + .35, -.05), P(-.05, top + .35, -.05)], TL, dirt=.45, dens=6); F.box('vclad', -.4, L + .4, lo + 3.4, lo + 3.98, 0, .8, RBB, .3, 'flrtu', dens=5)
    pg, R, pl = mass(c); blockwork(c, dict(mat='brick', col=RB, face=face, par=.2, cope=(.12, .09, .07), roof=lambda c, h, t, a: ('felt', (.10, .10, .105))), (pg, [(pg, 6.2, None)], []))
# ---------------------------------------- shops under tenements, and the two shed-shops by the Dal Mor
TNU[478251215] = [(9.5, 'horseb', dict(ins='ipub', lit=.6, lc=WRM, fr=(.12, .06, .03), sc=(.03, .028, .026), stall=.75, door='r', dcol=(.02, .11, .06), n=7)), (4.6, 'pbarb', dict(ins='ibarber', fr=UP)), (4.6, 'fleur', dict(ins='ibake', fr=(.05, .12, .09))), (5., 'dcafe', dict(ins='icafe', lc=WRM))]
TNU[208048463] = [(8.4, 'parkb', dict(ins='ipub', lit=.6, lc=WRM, fr=(.035, .036, .04), sc=(.02, .025, .05), stall=.9, door='m', awn=(.32, .02, .03), n=6))]
TNU[208048494] = [(10., 'parkb', dict(ins='ipub', lit=.55, lc=WRM, fr=(.035, .036, .04), sc=(.62, .62, .60), stall=1.1, door='', n=5, face=('plain', (.62, .62, .60)))), (3.4, '-', dict(shut='all', col=(.36, .40, .42)))]
TNU[235511631] = [(5.2, 'foodh', dict(ins='icafe', lc=WRM, fr=UP)), (5.6, 'support', dict(ins='iclass', fr=(.05, .16, .42))), (5.6, 'support', dict(shut='win', sh=(.05, .16, .42), ins='iclass')), (4.6, '-', dict(shut='all', col=(.30, .31, .32))), (5.6, 'clydeb', dict(ins='ibarber', lit=.6)), (4.4, '-', dict(shut='all', col=(.52, .51, .48), sh=(.46, .46, .45))), (5.8, 'lavisa', dict(ins='ibarber', fr=(.05, .05, .055), lit=.5, sc=(.05, .05, .055))), (5.2, 'n24', dict(shut='win', sh=(.12, .34, .62), dcol=(.10, .30, .58), sc=(.12, .34, .62), ins='iclass')), (4.6, 'tattoo', dict(ins='ibarber', lit=.4))]
TNU[235511614] = [(5.8, 'alexb', dict(ins='ipub', lit=.6, lc=WRM, fr=(.14, .02, .03), stall=.95, door='m')), (4.6, 'hollyw', dict(ins='ibarber', fr=UP)), (4.8, 'ballan', dict(ins='ibarber', fr=UP)), (5.6, 'glori', dict(shut='win', sh=(.22, .20, .20), ins='ibarber'))]
TNU[235511626] = [(6., '-', dict(ins='inight', lit=.15, col=(.40, .39, .43), fr=(.50, .49, .52), sc=(.40, .39, .43))), (8.6, 'clydel', dict(ins='ioff', lit=.55, stall=.25, n=6, door='r', sc=(.30, .03, .04))), (4.6, 'foodh', dict(ins='icafe', lc=WRM, fr=UP)), (5.2, 'charity', dict(ins='imkt', fr=UP))]
TNU[229203393] = [(9.0, 'mountb', dict(ins='ipub', lit=.62, lc=WRM, fr=(.03, .031, .035), sc=(.58, .57, .53), stall=.85, door='m', n=6)), (4.4, 'clydeb', dict(shut='win', ins='ibarber'))]
def tshops3(c, F, lo, fh, w, k, DR, U_):
    """a named row under a tenement: the same shops as the photographs show, in the same order"""
    h = min(2.7, fh - .6); q = []
    for i in range(k): q += [(i * w + .25, i * w + w / 2 - 1.1), (i * w + w / 2 + 1.1, (i + 1) * w - .25)]
    n = len(U_); tot = sum(z[0] for z in U_); room = [b - a for a, b in q]; T_ = sum(room); U_ = list(U_); out = [[] for _ in q]; cap = list(room); j = 0
    for z in U_:                                                                   # fill the bays between the close doors from left to right
        while j < len(q) - 1 and out[j] and sum(v[0] for v in out[j]) + z[0] * .72 > room[j]: j += 1
        out[j].append(z)
    for (a, b), L_ in zip(q, out):
        if L_: rowof(c, F, a, b, lo, L_, gap=.3, h=h, fh=.85)
        else: unit(c, F, a + .1, b - .1, lo, None, h=h, fh=.85, shut='all', col=c.r.choice([(.30, .31, .32), (.05, .055, .07), (.40, .38, .33)]))
        [F.box('ashlar', x - .16, x + .16, lo - .2, lo + h + 1.0, 0, .14, DR, .5, 'flr', dens=6) for x in (a - .1, b + .1)]
    F.box('plain', 0, F.W, lo + h + .98, lo + h + 1.14, 0, .28, DR, .5, 'ftu', dens=6)
