# ================================================= shops, bars and corners built from looking at photographs of them (exec'd after cbland.py)
import json as _json3
SG3 = _json3.load(open(TMP + 'signs3.json'))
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
        elif sg == '=': [swin(c, F, (u + e) / 2 - 1.3 + z_, lo + 1.15, 1.0, 1.75, tuple(min(.6, x * 1.10) for x in F.col), .14, .02, 'wins', 'live', UP, sill=.05) for z_ in (0, 1.6)]
        elif sg != '': unit(c, F, u + gap / 2, e - gap / 2, lo, sg if sg != '-' else None, **{k: v for k, v in o.items() if k not in ('dh', 'dc', 'pc')})
        u = e
def ledge(F, v, d=.22, col=None, t=.16): F.box(F.mat if F.mat in ('ashlar', 'plain') else 'plain', -.03, F.W + .03, v, v + t, 0, d, col or tuple(min(.6, x * 1.1) for x in F.col), .4, 'flrtu', dens=6)
def rect_(c, a0, a1, t0, t1, e, rise=None, along=True): z = sbox(a0, t0, a1, t1); return (z, e, dict(r=(a0, a1, t0, t1), e=e, rise=rise, along=along, flat=False, hip=0, med=e) if rise else None)
def dirF(F, v): v = np.array(v, float); return (F.N[0] * v[0] + F.N[2] * v[1]) / np.linalg.norm(v)
def bbox(c): p = (np.array(c.b['poly'].exterior.coords) - c.b['cen']); a, t = p @ c.U / S, p @ c.b['d'] / S; return a.min(), a.max(), t.min(), t.max()
# ---------------------------------------- the Clyde Shopping Centre, each side its own way
DKB, BFB, MUS, WCL = (.050, .036, .031), (.34, .265, .175), (.305, .175, .062), (.70, .71, .71)
def leanto(c, F, u0, u1, v0, v1, out=2.6, sp=5.2):
    """a sloping glazed canopy along a wall on white posts"""
    W = c.w; P = F.P; n = max(2, round((u1 - u0) / 1.3)); GL = (.33, .36, .37); W.poly('trim', [P(u0, v0, out), P(u1, v0, out), P(u1, v1, .03), P(u0, v1, .03)], GL, dirt=.3, dens=5, two=True)
    for i in range(n + 1): u = u0 + (u1 - u0) * i / n; W.cyl('trim', P(u, v0 + .03, out), P(u, v1 + .03, .03), .035 * S, .035 * S, (.62, .63, .63), 4, dens=3)
    F.box('trim', u0, u1, v0 - .16, v0 + .04, out - .06, out + .06, (.66, .67, .67), .3, 'flrtu', dens=5); k = max(1, round((u1 - u0) / sp))
    for i in range(k + 1): u = u0 + .1 + (u1 - u0 - .2) * i / k; W.cyl('trim', P(u, .9, out - .1), P(u, v0 - .14, out - .1), .065 * S, .065 * S, (.68, .69, .69), 8, dens=5)
def pyr(c, y0, x, z, U, w, h, zb):
    """a shallow glass pyramid on white posts. y0 = the ground, zb = how high the eaves are"""
    W = c.w; U = np.array(U, float); U /= np.linalg.norm(U); V = np.array([-U[1], U[0]]); C_ = [np.array([x, z]) + (U * a + V * b) * w / 2 * S for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; at = lambda q, v: (q[0], y0 + v * S, q[1]); a = SG['inight']; uv = [(a[0], a[1]), (a[2], a[1]), ((a[0] + a[2]) / 2, a[3])]; WH = (.70, .71, .71); lit = tuple(.42 * v for v in (.75, 1, .92)) if NIGHT else (0, 0, 0)
    for i in range(4):
        p, q = C_[i], C_[(i + 1) % 4]; t = [at(p, zb), at(q, zb), at(np.array([x, z]), zb + h)]; n_ = np.cross(np.subtract(t[1], t[0]), np.subtract(t[2], t[0])); t = t if n_[1] > 0 else [t[1], t[0], t[2]]; W.poly('glass', t, lit, uv=uv, dens=4); W.poly('glass', t[::-1], tuple(.6 * v for v in lit), uv=uv, dens=3); W.cyl('trim', at(p, zb), at(np.array([x, z]), zb + h), .06 * S, .05 * S, WH, 5, dens=4)
        for k in (.25, .5, .75): m = p + (q - p) * k; r = 1 - abs(k - .5) * 2; W.cyl('trim', at(m, zb), at(m + (np.array([x, z]) - m) * r, zb + h * r), .03 * S, .03 * S, WH, 4, dens=3)
        for v0, v1 in ((zb - .7, zb - .55), (zb - .08, zb + .08)): W.cyl('trim', at(p, (v0 + v1) / 2), at(q, (v0 + v1) / 2), .07 * S, .07 * S, WH, 5, dens=4)
        W.cyl('trim', at(p, -.1), at(p, zb), .10 * S, .10 * S, WH, 10, dens=5)
def _swoop(c, F, u0, u1, v, h, mat, col, cw=5.):
    """a parapet that stands high for a stretch and then sweeps down"""
    W = c.w; pts = [(u0, h)] + [(u1 + cw * t, h * (1 - math.sin(t * math.pi / 2))) for t in np.linspace(0, 1, 9)]; P = F.P
    for (a, ha), (b, hb) in zip(pts, pts[1:]): W.poly(mat, [P(a, v, .01), P(b, v, .01), P(b, v + hb, .01), P(a, v + ha, .01)] if hb > .02 else [P(a, v, .01), P(b, v, .01), P(a, v + ha, .01)], col, dens=5); W.poly(mat, [P(b, v, -.28), P(a, v, -.28), P(a, v + ha, -.28), P(b, v + hb, -.28)] if hb > .02 else [P(b, v, -.28), P(a, v, -.28), P(a, v + ha, -.28)], col, dens=3); W.poly('trim', [P(a, v + ha, .05), P(b, v + hb, .05), P(b, v + hb, -.32), P(a, v + ha, -.32)], (.62, .62, .60), dens=4)
    W.poly(mat, [P(u0, v, -.28), P(u0, v, .01), P(u0, v + h, .01), P(u0, v + h, -.28)], col, dens=4)
@landm(897327718)
def l_mall3(c):
    """the Clyde Shopping Centre: near-black brick over a white band to the west, white cladding and a glass barrel on the canal, a canopy of shops round the car park"""
    used = set(); done = set(); y = min(q[2] for q in c.b['seg'])
    def west(c, F, lo, top):
        h = min(3.0, top - lo - 1.2); F.zone(0, 0, F.W, lo + h, 'brick', BFB); F.zone(0, lo + h + .9, F.W, F.H, 'brick', DKB); F.zone(0, lo + h, F.W, lo + h + .9, 'clad', WCL); F.box('trim', 0, F.W, lo + h, lo + h + .06, 0, .05, (.5, .5, .5), .3, 'ftu', dens=4); n = max(1, round(F.W / 5.4)); w = F.W / n
        for i in range(n):
            u = (i + .5) * w; q = c.r.random()
            if not c.open(F, u, lo + 1, 1.2): continue
            if q < .26: shutterb(c, F, u - 1.3, lo + .05, 2.6, h - .3, (.05, .052, .056))
            elif q < .66: door(c, F, u - .5, lo + .08, 1.0, 2.1, c.r.choice([(.03, .032, .036), (.16, .18, .20), (.06, .10, .16)]), 5, True)
            elif q < .8: F.box('metal', u - .5, u + .5, lo + h - .7, lo + h - .25, 0, .06, (.30, .31, .31), .4, 'flrtu', dens=6)
            if i % 2: F.box('brick', u + w / 2 - .25, u + w / 2 + .25, lo, lo + h, 0, .12, BFB, .5, 'flr', dens=5)
            NIGHT and i % 3 == 1 and (F.box('glow', u - .22, u + .22, lo + h - .2, lo + h - .08, 0, .18, (.6, .5, .34), 0, 'flrtu', dens=6, occ=False), c.w.pts.append((F.P(u, lo + h - .4, .9), (1, .80, .52), 1.1)))
        if F.W > 14: [F.box('metal', u - .05, u + .05, lo + h + .9, top, 0, .09, (.06, .06, .062), .3, 'flr', dens=5) for u in np.arange(6, F.W - 3, 17.)]
    def shops(c, F, lo, top):
        F.zone(0, 0, F.W, lo + 3.9, 'brick', BFB); F.zone(0, lo + 3.9, F.W, F.H, 'clad', WCL); n = max(1, round(F.W / 6.6)); w = F.W / n; L = F.W
        for i in range(n):
            p = F.P((i + .5) * w, 0, -4.)[[0, 2]]; nm = poi_at(*p, 8., used=used); q = c.r.random()
            if nm: used.add(nm); glaze(c, F, i * w + .35, lo + .1, w - .7, 2.75, max(4, round(w / 1.2)), 'icafe' if any(k in nm for k in ('Nando', 'McDon', 'Booffi', 'Domino', 'Subway', 'Greggs', 'Costa')) else 'imkt', .62, (.12, .125, .13), door=1, lc=COOL if c.r.random() < .4 else WRM, span=3); F.box('trim', i * w + .15, (i + 1) * w - .15, lo + 2.92, lo + 3.8, 0, .16, (.055, .058, .062), .3, 'flrtu', dens=7); name_sign(c, F, nm, (i + .5) * w, lo + 2.98, w - .8, .76, .18)
            elif q < .5: k = c.r.choice([(.40, .03, .04), (.02, .10, .22), (.03, .16, .17), (.10, .10, .11)]); glaze(c, F, i * w + .35, lo + .1, w - .7, 2.75, max(4, round(w / 1.2)), c.r.choice(['imkt', 'iclass', 'ibarber']), .5, (.5, .51, .52), door=1, lc=COOL, span=3); F.box('trim', i * w + .15, (i + 1) * w - .15, lo + 2.92, lo + 3.8, 0, .16, k, .3, 'flrtu', dens=7)
            [F.box('brick', x - .3, x + .3, lo, lo + 3.9, 0, .14, BFB, .4, 'flr', dens=6) for x in (i * w,) if 0 < x]
        if L > 6 and top - lo > 4.4: leanto(c, F, .1, L - .1, lo + 3.55, lo + 4.35)
    def south(c, F, lo, top):
        k = F.W / 141.; a, b0, b1 = 46 * k, 47 * k, 62 * k; h = top - lo; F.zone(0, 0, a, lo + 2.7, 'brick', BFB); F.zone(0, lo + 2.7, a, lo + 3.6, 'clad', WCL); F.zone(0, lo + 3.6, a, F.H, 'brick', MUS); F.zone(a, 0, F.W, lo + 2.6, 'brick', (.45, .42, .36)); F.zone(a, lo + 2.6, F.W, F.H, 'clad', WCL)
        _swoop(c, F, 0, 18 * k, F.H, 2.4, 'brick', MUS); [door(c, F, u, lo + .08, 1.5, 2.2, (.03, .032, .036), 5, True) for u in (8, 17.5)]; [(F.box('trim', u, u + 7.2, lo + .45, lo + 2.75, 0, .07, (.10, .30, .32), .2, 'flrtu', dens=7), sign3(c, F, 'mallp%d' % (i % 2), u + .1, lo + .5, 7., 2.2, .08, .3)) for i, u in enumerate((23., 31.2))]
        [F.box('trim', a, F.W, lo + v, lo + v + .035, 0, .025, (.58, .59, .59), .3, 'ftu', dens=4) for v in np.arange(3.3, h + .2, .75)]; F.lo = lo; vault(c, F, b0, b1 - b0, lo + 3.7, 24, 'Clyde Shopping Centre'); g0 = b1 + 3; glaze(c, F, g0, lo + .12, 11, 2.35, 9, 'imkt', .7, (.5, .51, .52), door=6, lc=COOL, span=3); sign3(c, F, 'dunelm', b1 + 2, lo + 3.55, 19, 1.7, .10, .5); glaze(c, F, b1 + 38, lo + .12, 9, 2.2, 7, 'imkt', .7, (.5, .51, .52), lc=COOL, span=3); [door(c, F, u, lo + .08, 1.6, 2.2, (.03, .032, .036), 5, True) for u in (b1 + 16, b1 + 49)]; [shutterb(c, F, u, lo + .05, 3.4, 2.5, (.66, .67, .67)) for u in (F.W - 9, F.W - 14)]
    def face(c, F, lo, top, outer, main):
        if F.W < 1.2: return
        if not outer: F.zone(0, 0, F.W, F.H, 'clad', (.52, .53, .53)); return
        m = F.P(F.W / 2, 0, 0); nx, nz = F.N[0], F.N[2]
        if nz > .8 and m[2] > 1622 and F.W > 60: return south(c, F, lo, top)
        if m[2] > 1590 and nx > .8: F.zone(0, 0, F.W, F.H, *(('clad', WCL) if m[2] > 1616 else ('brick', (.27, .085, .045)))); m[2] > 1616 and [shutterb(c, F, u, lo + .05, 4., 3.3, (.68, .69, .69)) for u in (4, 10, 16) if u + 4 < F.W]; m[2] <= 1616 and rows(c, F, lo, top, 3.4, 1.3, 1.2, 2.6, 'win1', 'kit', UP, 1.2, first=1); return
        if nz < -.8 and m[2] > 1586 and m[0] > 600: F.zone(0, 0, F.W, F.H, 'brick', (.27, .085, .045)); rows(c, F, lo, top, 3.3, 1.2, 1.0, 2.7, 'win1', 'kit', (.55, .54, .5), 1.3, first=1); F.W > 12 and shutterb(c, F, 5, lo + .05, 4.4, 2.9, (.05, .052, .056)); return
        if abs(m[0] - 562) < 14 and abs(m[2] - 1425) < 12 and nx < -.6 and 0 not in done and F.W > 8: done.add(0); west(c, F, lo, top); F.lo = lo; vault(c, F, max(.2, F.W / 2 - 5.75), min(11.5, F.W - .4), lo + 3.7, 20, 'Clyde Shopping Centre'); return
        if nx < -.7 and m[0] < 575: return west(c, F, lo, top)
        if m[0] > 575 and c.open(F, F.W / 2, lo + 1, 7.) and m[2] > 1470: return shops(c, F, lo, top)
        if m[0] > 575: F.zone(0, 0, F.W, lo + 3.9, 'brick', BFB); F.zone(0, lo + 3.9, F.W, F.H, 'clad', WCL); return
        west(c, F, lo, top)
    R = blockwork(c, dict(mat='brick', col=DKB, face=face, par=.7, cope=(.52, .53, .53), roof=lambda c, h, t, a: ('felt', (.13, .13, .135))))
    for a0, a1, t0, t1, al in ((-118, 150, 32, 39, 'a'), (30, 37, -58, 28, 't'), (-60, 24, -8, -1, 'a')):
        z = sbox(a0, t0, a1, t1); hh = max([h for p, h, t in R if p.intersection(z).area > 20] or [5.4]); skylight(c, a0, a1, t0, t1, y + KH + (hh + .05) * S, 2.6, al)
    U = (7., -5.); [pyr(c, y + KH, 634.5 + dx, 1544.2 + dz, U, 6.6, 2.0, 4.9) for dx, dz in ((-3.0, 2.3), (1.6, -1.0))]
# ---------------------------------------- Hardgate as it was in the summer of 2026
RNV = (.012, .020, .072)
def ribs(c, F, u0, u1, v0, v1, d, col, st=.16):
    """a deep band of ribbed metal"""
    F.box('trim', u0, u1, v0, v1, 0, d, col, .3, 'flrtu', dens=6); [F.box('trim', u0, u1, v, v + .035, d, d + .03, tuple(1.35 * x for x in col), .2, 'fu', dens=5, occ=False) for v in np.arange(v0 + .08, v1 - .04, st)]
def stripes(c, F, u0, u1, v, a=(.03, .03, .032), b=(.66, .66, .64), out=1.0, drop=.5):
    n = max(6, round((u1 - u0) / .32)); [awning(c, F, u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n, v, a if i % 2 else b, out, drop) for i in range(n)]
def s_kilbowie(c):
    """the row on Kilbowie Road: the long navy store, then the barber, the estate agent and the takeaway"""
    f, y, lo = c.box4(-22.1, 22.1, -4.7, 10.7, 4.5, 'brick', BUF); F = f[0]; L = F.W; plinth(f, lo); k = L / 44.2; H1, H2 = lo + 2.8, lo + 4.35; g = lo + .1; SR = 27.6 * k; SH = 22.4 * k; F.zone(0, 0, SR, F.H, 'plain', RNV); WP = (.55, .56, .56); F.zone(SR, 0, L, F.H, 'plain', (.40, .40, .39))
    for i, (a, b, dr) in enumerate(((.9, 5.4, 1), (6.1, 11.2, None), (11.9, 17.0, None), (17.7, 22.1, None))): glaze(c, F, a * k, g if dr else lo + .4, (b - a) * k, H1 - (g if dr else lo + .4) - .05, 3 if i else 4, 'imkt', .78, RNV, .2, door=dr, lc=COOL, span=3)
    shutterb(c, F, SH + .35, g, SR - SH - .7, H1 - g - .1, (.016, .027, .092)); ribs(c, F, -.1, SR, H1, H2, .42, (.014, .024, .085)); sign3(c, F, 'hgkey', .7 * k, H1 + .30, 5.6, .95, .46, .6); sign3(c, F, 'hgcoop', 8.6 * k, H1 + .25, 3.1, 1.02, .46, .5); sign3(c, F, 'salt', 12.3 * k, lo + 1.85, 1.3, .8, .0, .3)
    for a, b, sg, op in ((27.6, 33.2, 'kurd3', 0), (33.2, 38.2, 'mch3', 1), (38.2, 44.2, 'india3', 2)):
        a, b = a * k, b * k; F.box('trim', a + .02, b - .02, H1 + .1, H2, 0, .40, tuple(SG3[sg][5]), .2, 'flrtu', dens=8); sign3(c, F, sg, a + .05, H1 + .12, b - a - .1, H2 - H1 - .14, .40, .5)
        if op == 0: slabdoor(c, F, a + .25, g, .95, 2.1, (.42, .03, .04), 1, .2); F.zone(a + 1.3, lo, b, lo + .55, 'plain', (.50, .53, .60)); glaze(c, F, a + 1.4, lo + .55, b - a - 2.7, 1.75, 2, 'ibarber', .5, (.03, .032, .035), lc=WRM); glaze(c, F, b - 1.2, g, 1.05, 2.25, 1, 'ibarber', .5, (.03, .032, .035), door=0, lc=WRM)
        elif op == 1: F.zone(a, lo, b, lo + .5, 'plain', (.16, .22, .42)); glaze(c, F, a + .25, lo + .5, b - a - 1.5, 1.55, 3, 'iclass', .3, UP); [F.box('trim', a + .4 + i * .42, a + .72 + i * .42, lo + .75 + j * .42, lo + 1.05 + j * .42, -.1, -.05, ((.62, .64, .66), (.30, .42, .56), (.52, .50, .44))[(i + j) % 3], 0, 'f', dens=8) for i in range(int((b - a - 1.9) / .42)) for j in range(3)]; glaze(c, F, b - 1.15, g, 1.0, 2.1, 1, 'iclass', .3, UP, door=0); sign3(c, F, 'mch4', a + .2, lo + 2.08, b - a - 1.4, .66, .04, .4)
        else: F.zone(a, 0, b, lo + .75, 'plain', (.36, .02, .03)); F.box('trim', a + .1, b - .1, H1 - .78, H1 + .06, 0, .22, (.02, .021, .024), .2, 'flrtu', dens=8); sign3(c, F, 'india4', a + .15, H1 - .77, b - a - .3, .8, .22, .5); glaze(c, F, a + .35, lo + .75, b - a - 1.9, H1 - lo - 1.6, 2, 'icafe', .6, (.36, .02, .03), lc=WRM); glaze(c, F, b - 1.4, g, 1.1, H1 - g - .85, 1, 'icafe', .6, (.36, .02, .03), door=0, lc=WRM)
    F.box('slab', SR, L, lo - .1, lo + .1, 0, 1.6, (.44, .43, .41), .3, 'flrt', dens=6) if 'slab' in MATS_ else F.box('plain', SR, L, lo - .1, lo + .1, 0, 1.6, (.44, .43, .41), .3, 'flrt', dens=6); band(c, F, lo + 4.35, lo + 4.5, .3, 'plain', (.16, .16, .165)); [window(c, f[2], x, lo + 1.4, 1.3, 1.2, 'win2', 'kit') for x in np.arange(3, f[2].W - 3, 6)]; flat(c, f, lo + 4.1, .4, (.16, .16, .165)); fin(f); lights(c, F, .3, L - .3, lo + 4.5, .45); f, y, lo = c.box4(-16.9, 6.5, -10.7, -4.7, 3.1, 'brick', BUF); flat(c, f, lo + 2.8, .3); fin(f)
def s_precinct(c):
    """the shops on Glasgow Road: the brick supermarket at the east end and the low row beside it"""
    f, y, lo = c.box4(18.5, 32.5, -15.0, 11.3, 4.6, 'brick', (.52, .42, .27)); B = f[2]; plinth(f, lo, .3); L = B.W; DB = (.03, .045, .10)                                  # B looks north over the car park, u from east to west
    glaze(c, B, .8, lo + .12, 12.4, 2.9, 9, 'imkt', .85, DB, door=5, span=3); B.box('trim', .6, L - .6, lo + 3.25, lo + 4.2, 0, .18, (.80, .81, .82), .2, 'flrtu', dens=8); signfit(c, B, 'tesco', 2.2, lo + 3.3, 9.6, .86, .20, .95); signfit(c, f[1] if dirF(f[1], (-1, 0)) > dirF(f[3], (-1, 0)) else f[3], 'tesco', 1.0, lo + 3.0, 3.4, .5, .10, .6); [window(c, f[1], x, lo + 2.2, 1.6, .8, 'winp', 'kit') for x in (4, 9, 14)]; flat(c, f, lo + 4.2, .4, (.60, .60, .58)); fin(f)
    f, y, lo = c.box4(-26.8, 18.5, -14.2, -1.8, 4.15, 'dash', (.30, .29, .27), y=y); B = f[2]; plinth(f, lo); L = B.W; TQ, BL = (.10, .42, .44), (.05, .17, .48)
    rowof(c, B, .2, L - .2, lo, [(4.6, 'emp3', dict(fr=(.40, .03, .02), ins='icafe', lit=.55, lc=WRM, sc=(.40, .05, .03))), (4.6, 'fox3', dict(fr=UP, ins='imkt', lit=.62)), (5.2, 'perf3', dict(fr=TQ, ins='icafe', lit=.62, sc=TQ, lc=WRM)), (6.0, 'sams3', dict(fr=(.03, .03, .032), ins='icafe', lit=.6, fh=1.0, sc=(.03, .03, .032), lc=WRM)), (6.2, None, dict(col=(.018, .032, .07), fr=(.02, .03, .06), ins='ibake', lit=.62, n=5)), (6.2, 'pharm3', dict(shut='all', sh=(.05, .22, .50), door='')), (6.2, 'chem3', dict(fr=BL, ins='iclass', lit=.45, sc=BL)), (6.3, 'mck3', dict(shut='win', sh=(.36, .37, .39), fr=UP, ins='ibarber', lit=.2))], h=2.7, fh=.95)
    t = 45.3; w = (L - .4) / t; u = .2 + 14.4 * w; stripes(c, B, u + .15, u + 6.0 * w - .15, lo + 2.72, out=1.05); u += 6.0 * w; signfit(c, B, 'greggs', u + .4, lo + 2.8, 6.2 * w - .8, .84, .20, .6)
    band(c, B, lo + 3.95, lo + 4.75, .5, 'trim', (.045, .046, .05)); flat(c, f, lo + 3.75, .4, (.06, .06, .065)); [window(c, f[0], x, lo + 1.5, 1.2, 1.1, 'win1', 'kit') for x in np.arange(3, f[0].W - 3, 5.2)]; fin(f); lights(c, B, .3, L - .3, lo + 3.98, .53)
    f, y, lo = c.box4(-32.5, -26.8, -14.8, -6.2, 3.7, 'dash', (.10, .10, .105), y=y); unit(c, f[2], .15, f[2].W - .15, lo, 'hcafe3', h=2.4, fh=.8, ins='icafe', lit=.4, fr=(.03, .03, .032), lc=WRM); flat(c, f, lo + 3.35, .35); fin(f)
    for R, h in (((-3.8, 8.1, -1.8, 10.6), 3.6), ((-21, -9.2, -1.8, 5.7), 3.4), ((13.3, 26.0, 11.3, 18.2), 3.6)): f, y, lo = c.box4(*R, h, 'dash', (.34, .33, .31), y=y); shutterb(c, f[0], f[0].W / 2 - 1, lo + .1, 2, 2.4); flat(c, f, lo + h - .35, .35); fin(f)
def s_shopsN(c):
    if c.b['cen'][0] < 660: return s_hgpost(c)
    W = c.w; f, y, lo = c.box4(-33.5, 33.5, -17.1, -2.5, 4.0, 'dash', (.44, .43, .41)); B = f[2]; plinth(f, lo); SV = (.45, .46, .47); BK = (.03, .031, .034); L = B.W; PS = (.42, .43, .44); u0 = .4; t = 67.; k = (L - .8) / t
    parade(c, B, u0, u0 + 18 * k, lo, [('hill', (.02, .05, .14), 'ibarber', .62, SV, 0), ('dental', (.62, .66, .67), 'iclass', .10, SV, 0)], 2.7, .62, .25, ws=[7, 11])
    rowof(c, B, u0 + 18 * k, u0 + 41 * k, lo, [(11, 'hour3', dict(shut='win', sh=PS, fr=BK, n=6, door='m')), (5.4, 'hot3', dict(fr=(.55, .22, .02), ins='ibarber', lit=.7, lc=WRM, sc=BK, fh=.9, n=3)), (6.6, 'three3', dict(fr=BK, ins='icafe', lit=.62, lc=WRM, sc=(.30, .03, .03), fh=.9, n=5))], h=2.6, fh=.75); sign3(c, B, 'hotp', u0 + (18 + 23 * 11 / 23. + .35) * k + 1.35, lo + .75, 1.15, 1.7, .02, .5)
    parade(c, B, u0 + 41 * k, L - .4, lo, [('lillys', (.01, .055, .045), 'icafe', .60, SV, 0), ('cycle', (.60, .60, .57), 'inight', .05, SV, 0), ('enterprise', (.03, .16, .07), 'iclass', .30, SV, 0), (None, (.28, .30, .29), 'inight', .03, SV, 1)], 2.7, .62, .25, ws=[5, 6, 10, 5])
    ribs(c, B, -.4, L + .4, lo + 3.6, lo + 3.98, 2.5, (.40, .41, .40), .12)
    for u in np.arange(1, L, 5.6): W.cyl('metal', B.P(u, lo - .1, 2.2), B.P(u, lo + 3.64, 2.2), .05 * S, .05 * S, (.05, .05, .054), 8)
    if NIGHT: [(W.pts.append((B.P(u, lo + 3.45, 1.3), COOL, .85)), B.box('glow', u - .35, u + .35, lo + 3.555, lo + 3.59, 1.2, 1.4, (.36, .34, .30), 0, 'fu', dens=4, occ=False)) for u in np.arange(2.8, L, 5.6)]
    flat(c, f, lo + 3.98, .08, (.30, .30, .30)); [window(c, f[0], x, lo + 1.5, 1.2, 1.0, 'win1', 'kit') for x in np.arange(3, 44, 5)]; fin(f); lights(c, B, 0, L, lo + 3.62, 2.52)
    for R, h in (((-33.5, -17.8, -2.5, 12.9), 6.4), ((-33.5, -27.5, 12.9, 17.1), 3.2)): f, y, lo = c.box4(*R, h, 'dash', (.42, .41, .39)); [window(c, q, q.W * (i + .5) / 3 - .7, lo + 1.2 + j * 2.9, 1.4, 1.2, 'win2', 'kit') for q in f for i in range(3) for j in range(2 if h > 5 else 1)]; flat(c, f, lo + h - .4, .4); fin(f)
def s_peugeot(c):
    """the garage: a long low showroom, navy over glass"""
    W = c.w; f, y, lo = c.box4(-15.7, 15.7, -9.6, 9.6, 5.9, 'clad', (.62, .63, .64), dens=(9, 6, 5, 6)); F, Rr, B, Lf = f; plinth(f, lo, .3); g = lo + .12; NV = (.0110, .0187, .0545); FR = (.03, .034, .045); hg = 3.0
    glaze(c, F, .5, g, 19.8, hg, 9, 'icars', .80, FR, .22, door=6, span=5, rail=2.4); glaze(c, Lf, Lf.W - 11.4, g, 11.0, hg, 5, 'icars', .80, FR, .22, span=5, rail=2.4); glaze(c, F, 25.8, g, F.W - 26.3, hg, 3, 'icars', .6, FR, .22, span=3, rail=2.4); shutterb(c, F, 21.3, g, 3.9, hg, (.62, .63, .64), .15)
    for q in (F, Lf, Rr): q.box('trim', -.25, q.W + .25, lo + 3.25, lo + 5.95, 0, .42, NV, .15, 'flrtu', dens=6); [q.box('trim', u - .012, u + .012, lo + 3.27, lo + 5.93, .42, .432, (.03, .045, .10), 0, 'f', dens=5, occ=False) for u in np.arange(2.6, q.W, 2.6)]; q.box('trim', -.27, q.W + .27, lo + 3.25, lo + 3.31, .42, .45, (.30, .33, .42), 0, 'f', dens=5)
    sign3(c, F, 'peug3', .8, lo + 4.0, 10.4, 1.15, .43, .9); sign3(c, Lf, 'peug3', Lf.W - 10.2, lo + 4.0, 9.4, 1.05, .43, .8); [window(c, B, x, lo + 3.0, 1.8, 1.0, 'win2', 'kit') for x in np.arange(2.5, 29, 5)]; flat(c, f, lo + 5.6, .3, (.10, .10, .11)); fin(f); NIGHT and [W.pts.append((F.P(u, lo + 3.2, .6), COOL, .5)) for u in np.arange(2, 21, 3)]
SPEC.update(peugeot=s_peugeot, shopsN=s_shopsN)
def s_hotel3(c):
    """Cameron House, with the street side as it is now: pebbledash, split slate, brown shutters and copper letters"""
    W = c.w; ST, CP, RB, GW, SL, BR = (.37, .365, .345), (.60, .58, .50), (.115, .055, .045), (.46, .455, .44), (.150, .165, .205), (.085, .062, .055); y0 = None; f, y, lo = c.box4(-31.3, 28.3, -15.0, -1.3, 7.2, 'clad', CP, dens=(5, 6, 8, 5)); F, Rr, B, Lf = f                    # B is the street side; its u runs from the roundabout end eastwards
    e = B.W; g = lo + .12; B.zone(0, 0, e, lo + 2.85, 'dash', ST); B.zone(0, lo + 2.85, e - 17, lo + 3.75, 'slate', SL); B.zone(e - 17, 0, e, lo + 7.2, 'dash', GW); [q.zone(0, 0, q.W, lo + 3.75, 'dash', GW) for q in (F, Lf)]; u1 = e - 17.4; n = 8; w = u1 / n; TB = (.10, .13, .18)
    def shut(F, u, v, w_, h): shutterb(c, F, u, v, w_, h, (.115, .090, .080)); F.box('trim', u - .12, u + w_ + .12, v + h, v + h + .32, 0, .28, BR, .3, 'flrtu', dens=6)
    for a, w_ in ((3.0, 1.9), (6.2, 1.1), (15.2, 1.1), (27.6, 1.2)): shut(B, a, g, w_, 2.35)
    for a, w_ in ((9.0, 2.2), (12.2, 2.0), (17.4, 2.6)): shut(B, a, lo + 1.05, w_, 1.45)
    B.box('trim', .4, 2.6, lo + .9, lo + 2.5, 0, .06, (.62, .62, .58), .2, 'flrtu', dens=6); [B.box('trim', x, x + .55, lo + 1.0 + j * .72, lo + 1.62 + j * .72, .06, .075, (.74, .74, .72), .1, 'f', dens=7) for x in (.5, 1.15, 1.8) for j in (0, 1)]
    for a, b in ((21.4, 24.4), (29.6, 33.0), (34.2, 37.6), (39.0, 41.6)):
        if b < u1: glaze(c, B, a, lo + .75, b - a, 1.75, max(2, int((b - a) / 1.4)), 'ipub', .62, RB, lc=WRM, span=3)
    for sg, a, w_ in (('bomb3', 1.4, 5.2), ('hairb3', 8.2, 4.6)): B.box('trim', a, a + w_, lo + 2.98, lo + 3.68, 0, .12, tuple(SG3[sg][5]), .3, 'flrtu', dens=7); sign3(c, B, sg, a + .05, lo + 3.0, w_ - .1, .66, .13, .5)
    B.box('trim', 24.0, 34.0, lo + 3.0, lo + 3.64, 0, .15, (.012, .02, .016), .3, 'flrtu', dens=7); signfit(c, B, 'quoiters', 24.4, lo + 3.03, 9.2, .56, .17, .5); B.box('trim', 15.6, 21.2, lo + 3.0, lo + 3.62, 0, .12, (.02, .13, .35), .3, 'flrtu', dens=7); signfit(c, B, 'dryclean', 15.8, lo + 3.02, 5.2, .56, .14, .5)
    for i in range(n):
        u = i * w; glaze(c, B, u + .18, lo + 4.45, w * .30, 1.65, 1, 'inight', .04, RB, .08, lc=WRM, rail=1.05); glaze(c, B, u + w * .30 + .32, lo + 4.45, w * .70 - .50, 1.65, 3, 'inight' if i % 3 else 'ioff', .04 if i % 3 else .35, RB, .08, lc=WRM, span=3, rail=.6); [B.box('trim', x - .13, x + .13, lo + 3.75, lo + 6.45, 0, .13, BR if i % 3 else (.13, .062, .045), .4, 'flr', dens=6) for x in (u, u + w * .30 + .2)]
    parade(c, B, e - 16.6, e - .3, lo, [('ladbrokes', (.48, .015, .02), 'ibarber', .60, UP, 0), (None, (.17, .16, .15), 'inight', .03, UP, 1)], 2.35, .72, ws=[9, 7]); [window(c, B, e - x, lo + 4.4, 1.3, 1.2, 'win1', 'bed', RB, GW) for x in (15, 10.5, 6, 2.6)]
    [window(c, Lf, x, lo + 1.2 + j * 3.3, 1.4, 1.2, 'win2', 'bed') for x in (3, 8) for j in (0, 1)]; [window(c, F, x, lo + 1.2 + j * 3.3, 1.4, 1.2, 'win2', 'bed') for x in np.arange(20, 56, 5) for j in (0, 1)]
    for q in (B, F, Lf): q.box('trim', -.1, q.W + .1, lo + 6.45, lo + 7.35, 0, .22, (.105, .080, .068), .7, 'flrtu', dens=5)
    fin(f); flat(c, f, lo + 7.0, .25, (.12, .12, .12)); m = Rr.W / 2; O = Rr.P(m, 0, 0); k = 14; R = m
    for i in range(k):                                                      # the drum
        a, b = math.pi * i / k, math.pi * (i + 1) / k; q = lambda t: (O + Rr.U * (-math.cos(t)) * R * S + Rr.N * math.sin(t) * R * .8 * S)[[0, 2]]; h = Frame(W, q(a), q(b), y + KH - lo * S, lo + 7.2, 'clad', CP, .35, 8); h.lo = lo; h.zone(0, 0, h.W, lo + 2.85, 'dash', ST); h.zone(0, lo + 2.85, h.W, lo + 3.75, 'slate', SL); glaze(c, h, .10, lo + 4.45, h.W - .2, 1.65, 1, 'ioff' if i % 4 == 1 else 'inight', .28 if i % 4 == 1 else .04, RB, .06, lc=WRM, rail=1.05); h.box('trim', -.07, .09, lo + 3.75, lo + 6.45, 0, .11, BR, .4, 'flr', dens=7)
        h.finish(); h.box('trim', -.03, h.W + .03, lo + 6.45, lo + 7.35, 0, .22, (.105, .080, .068), .7, 'fut', dens=5); W.poly('felt', (h.P(0, lo + 7.25, 0), h.P(h.W, lo + 7.25, 0), O + np.array([0, h.P(0, lo + 7.25, 0)[1] - O[1], 0])), (.08, .08, .08), dens=4)
    CT = (.52, .475, .37); f, y, lo = c.box4(-26.7, -14.3, -1.3, 16.0, 9.6, 'dash', CT); [window(c, q, q.W * (i + .5) / k - .65, lo + 1.0 + j * 3.0, 1.3, 1.25, 'win2', 'bed') for q in f for k in (max(2, int(q.W / 3.2)),) for i in range(k) for j in range(3)]; [q.box('trim', -.1, q.W + .1, lo + 9.1, lo + 9.7, 0, .15, BR, .4, 'flrtu', dens=5) for q in f]; flat(c, f, lo + 9.2, .4, (.32, .31, .29)); fin(f)
    f, y, lo = c.box4(-14.3, -8.6, -1.3, 6.6, 14.2, 'dash', CT); [q.holes.append((q.W / 2 - .3, lo + 4 + j * 3, q.W / 2 + .3, lo + 5.6 + j * 3)) or q.q('plain', q.W / 2 - .3, lo + 4 + j * 3, q.W / 2 + .3, lo + 5.6 + j * 3, -.1, (.03, .035, .045), 0, dens=4) for q in f for j in range(2)]; [signfit(c, q, 'hotelv', q.W / 2 - 1.3, lo + 12.1, 2.6, 1.5, .08, .7) for q in f]; flat(c, f, lo + 13.9, .3, (.20, .17, .14)); fin(f); f, y, lo = c.box4(-8.6, 4.5, -1.3, 4.6, 3.4, 'dash', GW); flat(c, f, lo + 3.1, .3); fin(f); lights(c, B, 0, u1, lo + 6.45, .24)
SPEC['hotel'] = s_hotel3
# ---------------------------------------- Old Kilpatrick
OKR = (.265, .112, .076)
@landm(1093253443)
def l_okten(c):
    """the red sandstone block by the bridge: the shop, the barber and the cafe, with a slate mansard and a slim corner turret"""
    a0, a1, t0, t1 = bbox(c); W = c.w; n, fh = 3, 3.25; H_ = 9.9; ST = OKR; DR = tuple(1.12 * x for x in ST); FR = UP; f, y, lo = c.box4(a0, a1, t0, t1, H_, 'ashlar', ST, dens=(9, 5, 5, 5)); F = max(f, key=lambda q: dirF(q, (-1., .1))); B = max(f, key=lambda q: -dirF(q, (-1., .1))); L = F.W; D_ = t1 - t0; g = lo + .35; k = L / 23.; H1 = lo + 3.45
    [z.zone(0, 0, z.W, lo + H_, 'harl', (.34, .30, .25)) for z in f if z is not F]
    F.zone(0, 0, L, H1 + .1, 'plain', (.035, .036, .04)); F.zone(.1, 0, 10.2 * k, H1 + .1, 'plain', (.62, .63, .64)); F.box('trim', .1, 10.2 * k, lo + 2.6, H1, 0, .18, (.60, .62, .64), .2, 'flrtu', dens=8); sign3(c, F, 'nisa', .8, lo + 2.62, 5.4 * k, .8, .19, .6)
    glaze(c, F, 1.0, lo + .8, 1.1, 1.5, 1, 'inight', .1, UP, lc=COOL); glaze(c, F, 3.2 * k, lo + .1, 1.15, 2.4, 1, 'imkt', .7, UP, .3, door=0, lc=COOL); glaze(c, F, 4.7 * k, lo + .8, 1.0, 1.6, 1, 'imkt', .5, UP, lc=COOL); F.box('trim', 5.8 * k, 7.6 * k, lo + .85, lo + 2.45, 0, .05, (.66, .55, .56), .2, 'flrtu', dens=6); F.box('trim', 7.75 * k, 9.7 * k, lo + .85, lo + 2.45, 0, .05, (.66, .67, .66), .2, 'flrtu', dens=6); [F.box('trim', (7.95 + i * .56) * k, (8.38 + i * .56) * k, lo + 1.2, lo + 1.8, .05, .065, col, .1, 'f', dens=7) for i, col in enumerate(((.6, .32, .10), (.35, .45, .20), (.55, .12, .10)))]
    m = 11.15 * k; slabdoor(c, F, m - .55, lo + .1, 1.1, 2.3, (.03, .032, .035), 1, .5, 1); ring(c, F, m, lo + 2.45, 0, .55, .02, 'glass', (.02, .02, .02), 10, 0, math.pi); F.box('trim', m - 1.0, m + 1.0, H1 - .12, H1 + .14, 0, .30, (.05, .05, .052), .3, 'flrtu', dens=6)
    unit(c, F, 12.1 * k, 17.0 * k, lo, 'vbarb', h=2.5, fh=.8, fr=(.03, .031, .034), ins='ibarber', lit=.5, sc=(.03, .031, .034), lc=WRM, door='r'); unit(c, F, 17.2 * k, L - .15, lo, 'glenc', h=2.5, fh=.8, fr=(.03, .031, .034), ins='icafe', lit=.55, sc=(.03, .031, .034), lc=WRM, door='r'); W.cyl('trim', F.P(12.0 * k, lo + 1.5, .2), F.P(12.0 * k, lo + 2.2, .2), .06 * S, .06 * S, (.62, .5, .5), 8, dens=6)
    for x0 in (5.4 * k, 17.6 * k): tbay(c, F, x0 - 1.6, 3.2, .8, lo, g, n, fh, H_, ST, DR, FR, 1, 1)
    for x in (9.6 * k, 12.2 * k, 21.6 * k): [swin(c, F, x - .42, g + j * fh + .8, .84, 1.75, DR, .14, .02, 'wins', 'bed', FR, sill=.05) for j in (1, 2)]
    [window(c, B, B.W * x - .55, g + j * fh + .9, 1.1, 1.5, 'wins', 'kit', FR) for x in (.12, .32, .5, .68, .88) for j in range(n)]; F.box('plain', -.03, L + .03, lo + H_ - .34, lo + H_, 0, .30, DR, .4, 'flrtu', dens=7); F.box('plain', 0, L, H1 + .14, H1 + .30, 0, .10, DR, .4, 'ftu', dens=6); [pipe(c, F, x, H1, lo + H_ - .4) for x in (10.9 * k, 11.4 * k)]; fin(f)
    # the mansard
    e = lo + H_; h2 = 2.7; SL = (.060, .062, .070); s_ = .75; P = F.P; q0 = lambda u, d, v: P(u, v, -d); T4 = [q0(s_, s_, e + h2), q0(L - s_, s_, e + h2), q0(L - s_, D_ - s_, e + h2), q0(s_, D_ - s_, e + h2)]; B4 = [q0(-.1, -.15, e), q0(L + .1, -.15, e), q0(L + .1, D_ + .1, e), q0(-.1, D_ + .1, e)]
    [W.poly('slate', [B4[i], B4[(i + 1) % 4], T4[(i + 1) % 4], T4[i]], SL, dens=6) for i in range(4)]; W.poly('felt', T4, (.09, .09, .095), dens=3)
    for x, w_, nn in ((5.4 * k, 3.0, 4), (11.2 * k, 1.7, 2), (17.6 * k, 3.8, 5)):
        G = Frame(W, P(x - w_ / 2, 0, .05)[[0, 2]], P(x + w_ / 2, 0, .05)[[0, 2]], P(0, e, 0)[1], h2 - .1, 'slate', SL, .3, 7); G.lo = 0; glaze(c, G, .16, .45, w_ - .32, 1.6, nn, 'ioff', .3, UP, .06, lc=WRM, rail=None); G.finish(); [W.poly('slate', z, SL, dens=5, two=True) for z in ([P(x + sg * w_ / 2, e, .05), P(x + sg * w_ / 2, e, -.75), P(x + sg * w_ / 2, e + h2 - .1, -.75), P(x + sg * w_ / 2, e + h2 - .1, .05)] for sg in (-1, 1))]; W.poly('felt', [P(x - w_ / 2 - .1, e + h2 - .08, .18), P(x + w_ / 2 + .1, e + h2 - .08, .18), P(x + w_ / 2 + .1, e + h2 - .02, -.9), P(x - w_ / 2 - .1, e + h2 - .02, -.9)], (.10, .10, .105), dens=4); G.box('trim', -.1, w_ + .1, h2 - .22, h2 - .06, 0, .14, UP, .2, 'flrtu', dens=5)
    # the turret
    r = 1.15; o = P(.35, 0, -.35); at = lambda v: (o[0], P(0, v, 0)[1], o[2]); W.cyl('ashlar', at(H1 + .3), at(H1 + .9), .5 * S, r * S, DR, 14, dens=6); W.cyl('ashlar', at(H1 + .9), at(e + .35), r * S, r * S, ST, 16, dens=6); W.cyl('plain', at(e + .1), at(e + .4), (r + .16) * S, (r + .16) * S, DR, 16, dens=6); W.cyl('slate', at(e + .4), at(e + 2.5), (r + .14) * S, .04 * S, SL, 14, dens=6); W.cyl('metal', at(e + 2.4), at(e + 3.0), .03 * S, .02 * S, (.1, .1, .1), 5)
    for j in (1, 2):
        for sg in (0, 1):
            nn = F.N[[0, 2]] if sg == 0 else -F.U[[0, 2]]; tt = F.U[[0, 2]] if sg == 0 else F.N[[0, 2]]; q = np.array([o[0], o[2]]) + nn * (r + .02) * S; G = Frame(W, q - tt * .42 * S, q + tt * .42 * S, P(0, 0, 0)[1], .01, 'ashlar', ST); G.lo = lo; G.box('plain', -.14, .98, g + j * fh + .62, g + j * fh + 2.65, -.1, .03, DR, .3, 'flrtu', dens=7); window(c, G, 0, g + j * fh + .8, .84, 1.7, 'wins', 'live', FR) if 0 else G.q('glass', .06, g + j * fh + .84, .78, g + j * fh + 2.44, .045, (.25, .22, .16) if NIGHT and j == 1 else (0, 0, 0), 0, uv=[(SG['inight'][0], SG['inight'][1]), (SG['inight'][2], SG['inight'][1]), (SG['inight'][2], SG['inight'][3]), (SG['inight'][0], SG['inight'][3])], dens=6); [G.box('trim', a, b, v0, v1, .03, .07, UP, .1, 'flrtu', dens=6) for a, b, v0, v1 in ((0, .07, g + j * fh + .8, g + j * fh + 2.5), (.77, .84, g + j * fh + .8, g + j * fh + 2.5), (0, .84, g + j * fh + .78, g + j * fh + .86), (0, .84, g + j * fh + 2.42, g + j * fh + 2.5), (0, .84, g + j * fh + 1.6, g + j * fh + 1.67))]
def ptable(c, p, u):
    """a picnic table"""
    W = c.w; u = np.array(u, float); u /= np.linalg.norm(u); y = hgt.h1(*p) + KH; G = Frame(W, np.array(p) - u * .9 * S, np.array(p) + u * .9 * S, y, .01, 'deck' if 'deck' in MATS_ else 'plain', (.30, .22, .14)); T_ = (.33, .25, .165); G.box('plain', 0, 1.8, .70, .76, -.38, .38, T_, .3, 'flrtu', dens=6); [G.box('plain', 0, 1.8, .42, .47, d - .14, d + .14, T_, .3, 'flrtu', dens=6) for d in (-.72, .72)]; [G.box('plain', x - .04, x + .04, 0, .70, d - .05, d + .05, tuple(.8 * v for v in T_), .3, 'flr', dens=5) for x in (.25, 1.55) for d in (-.45, .45)]; [G.box('plain', x - .04, x + .04, .34, .42, -.8, .8, tuple(.8 * v for v in T_), .3, 'flrtu', dens=5) for x in (.25, 1.55)]
    W.solids.append([[float(q) for q in G.P(a, 0, d)[[0, 2]]] for a, d in ((0, -.85), (1.8, -.85), (1.8, .85), (0, .85))])
@landm(647044869)
def l_glen(c):
    """the Glen Lusset: white render, two brown gables to the road, a dark flat canopy between, tables outside"""
    a0, a1, t0, t1 = bbox(c); W = c.w; WT, BK, TB, BUFF = (.66, .655, .63), (.022, .023, .026), (.095, .065, .052), (.46, .36, .23); L = a1 - a0; D_ = t1 - t0; d_ = c.b['d']; fwd = True
    def bx(u0, u1, s0, s1, h, mat, col):                                       # u from the left as you stand on the road, s back from the front
        A = (a0 + u0, a0 + u1) if fwd else (a1 - u1, a1 - u0); return c.box4(*A, t1 - s1, t1 - s0, h, mat, col)
    f, y, lo = bx(L * .50, L, 0, D_, 3.5, 'harl', WT); F = max(f, key=lambda q: dirF(q, d_)); w = F.W; [q.zone(0, 0, q.W, lo + .35, 'plain', BUFF) for q in f]; [F.box('brick', x, x + .5, lo, lo + 3.5, 0, .06, BUFF, .4, 'flr', dens=7) for x in (0, w - .5)]
    for x in (1.7, w - 4.3): F.box('trim', x, x + 2.5, lo + 2.25, lo + 2.85, 0, .04, BK, .2, 'flrtu', dens=6); [F.box('trim', x + .1 + i * .2, x + .14 + i * .2, lo + 2.28, lo + 2.82, .04, .08, (.12, .12, .12), .2, 'fu', dens=5, occ=False) for i in range(12)]; F.box('trim', x + .25, x + 2.2, lo + .95, lo + 2.05, 0, .05, BK, .2, 'flrtu', dens=6)
    [window(c, q, q.W * x, lo + 1.0, 1.6, 1.2, 'win2', 'live') for q in f if q is not F for x in (.25, .6)]; fin(f); pitched(c, f, lo + 3.5, 3.3, 'tile', TB, .5, 't', vcol=(.05, .045, .042)); G = Frame(W, F.P(0, 0, .02)[[0, 2]], F.P(w, 0, .02)[[0, 2]], F.P(0, 0, 0)[1], .01, 'harl', WT); sign3(c, G, 'glenl', w / 2 - 3.0, lo + 3.05, 6.0, 1.75, .03, .5)
    f, y, l2 = bx(L * .10, L * .50, 3.6, D_, 3.8, 'clad', (.105, .038, .024)); F2 = max(f, key=lambda q: dirF(q, d_)); [q.zone(0, 0, q.W, l2 + 2.7, 'harl', WT) for q in f]; glaze(c, F2, F2.W - 2.6, l2 + .1, 2.2, 2.3, 2, 'ipub', .6, BK, door=0, lc=WRM); glaze(c, F2, 1.0, l2 + .9, 2.4, 1.3, 3, 'ipub', .6, BK, lc=WRM); fin(f); pitched(c, f, l2 + 3.8, 3.0, 'tile', TB, .5, 't', vcol=(.05, .045, .042))
    u0, u1 = L * .02, L * .50; Q = Frame(W, F.P(-(u1 - u0), 0, 0)[[0, 2]], F.P(0, 0, 0)[[0, 2]], F.P(0, 0, 0)[1], .01, 'harl', WT); Q.box('trim', 0, u1 - u0, lo + 2.7, lo + 3.15, -4.2, .5, BK, .3, 'flrtu', dens=5); [W.cyl('trim', Q.P(x, lo - .1, .35), Q.P(x, lo + 2.7, .35), .06 * S, .06 * S, BK, 6) for x in (.3, (u1 - u0) * .5, u1 - u0 - .3)]; [Q.box('brick', a, b, lo, lo + .85, .15, .45, BUFF, .4, 'flrtu', dens=6) for a, b in ((.3, 2.6), (u1 - u0 - 3.2, u1 - u0 - .4))]
    nx = np.array([F.N[0], F.N[2]]); ux = np.array([F.U[0], F.U[2]]); o = np.array([F.O[0], F.O[2]]); [ptable(c, o + ux * a * S + nx * b * S, ux * math.cos(q) + nx * math.sin(q)) for a, b, q in ((-7, 3.2, .3), (-4.2, 4.0, -.2), (-1.0, 3.4, .5), (-5.6, 6.2, .1), (-2.4, 6.6, -.4), (2.6, 6.0, .2))]
    # the war memorial on the lawn beside it
    m = np.array([-1744., 161.]); h0 = hgt.h1(*m) + KH; at = lambda v: (m[0], h0 + v * S, m[1]); W.cyl('rubble2', at(-.2), at(1.75), 1.75 * S, 1.0 * S, (.22, .20, .175), 4, dens=6); W.cyl('plain', at(1.75), at(2.0), .62 * S, .56 * S, (.55, .55, .53), 4, dens=6); G = Frame(W, m - nx[::-1] * [1, -1] * .5 * S, m + nx[::-1] * [1, -1] * .5 * S, h0, .01, 'plain', (.60, .60, .58)); WM = (.60, .60, .58); G.box('plain', .36, .64, 2.0, 4.1, -.10, .10, WM, .3, 'flrtub' if 0 else 'flrtu', dens=8); G.box('plain', .02, .98, 3.15, 3.42, -.09, .09, WM, .3, 'flrtu', dens=8); [W.cyl('cloth', (m[0] + nx[0] * 1.9 * S + a * .5, h0 + .12 * S, m[1] + nx[1] * 1.9 * S + a * .3), (m[0] + nx[0] * 1.75 * S + a * .5, h0 + .22 * S, m[1] + nx[1] * 1.75 * S + a * .3), .24 * S, .20 * S, (.50, .02, .03), 10, True) for a in (-1, 0, 1)]; W.solids.append([[float(m[0] + a), float(m[1] + b)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
@landm(95791648)
def l_okchurch(c):
    """the old parish church: a plain nave with tall round-headed windows and a square tower with battlements"""
    T = np.array([-1960., -195.]); W = c.w; a0, a1, t0, t1 = bbox(c); ta, tt = (T - c.b['cen']) @ c.U / S, (T - c.b['cen']) @ c.b['d'] / S; ST = (.255, .225, .178); DR = (.34, .31, .25); A0, A1 = (ta + 2.2, a1) if ta < 0 else (a0, ta - 2.2); tc = tt; h_ = min(tc - t0, t1 - tc, 5.4) if min(tc - t0, t1 - tc) > 3 else (t1 - t0) / 2; T0, T1 = max(t0, tc - 5.6), min(t1, tc + 5.6)
    f, y, lo = c.box4(A0, A1, T0, T1, 7.4, 'ashlar', ST)
    def rh(F, u, v, w, h):                                                     # a tall window with a round head
        r = w / 2; F.box('ashlar', u - r - .22, u - r, v, v + h, 0, .07, DR, .3, 'flr', dens=7); F.box('ashlar', u + r, u + r + .22, v, v + h, 0, .07, DR, .3, 'flr', dens=7); F.q('glass', u - r, v, u + r, v + h, .015, (.10, .08, .05) if NIGHT else (0, 0, 0), 0, uv=[(SG['inight'][0], SG['inight'][1])] * 4, dens=5); ring(c, F, u, v + h, 0, r, .015, 'plain', (.018, .02, .026), 10, 0, math.pi); ring(c, F, u, v + h, r, r + .22, .07, 'ashlar', DR, 12, 0, math.pi, .07); F.box('ashlar', u - r - .28, u + r + .28, v - .2, v, 0, .14, DR, .4, 'flrtu', dens=7); [F.box('trim', u + x - .025, u + x + .025, v, v + h + .3, .02, .05, (.05, .05, .055), .1, 'flr', dens=5) for x in (-r / 3, r / 3)]; [F.box('trim', u - r, u + r, v + z, v + z + .04, .02, .05, (.05, .05, .055), .1, 'ftu', dens=5) for z in np.arange(.8, h, .8)]
    long_ = sorted(f, key=lambda q: -q.W)[:2]
    for q in f: plinth([q], lo, .5, (.20, .18, .15)); q in long_ and [rh(q, q.W * (i + .5) / 5, lo + 2.0, 1.25, 3.4) for i in range(5)]; q.box('ashlar', -.1, q.W + .1, lo + 7.05, lo + 7.4, 0, .18, DR, .4, 'flrtu', dens=6)
    fin(f); pitched(c, f, lo + 7.4, 3.9, 'slate', (.085, .085, .092), .25, 's' if (A1 - A0) > (T1 - T0) else 't', vcol=DR)
    g, _, l2 = c.box4(ta - 2.35, ta + 2.35, tt - 2.35, tt + 2.35, 15.6, 'ashlar', ST, y=y); top = l2 + 15.6
    for q in g:
        [q.box('ashlar', -.08, q.W + .08, l2 + v, l2 + v + .28, 0, .14, DR, .4, 'flrtu', dens=6) for v in (5.0, 9.6, 15.0)]; q.holes.append((q.W / 2 - .5, l2 + 10.4, q.W / 2 + .5, l2 + 12.2)); q.q('plain', q.W / 2 - .5, l2 + 10.4, q.W / 2 + .5, l2 + 12.2, -.2, (.02, .02, .022), .2, dens=5); [q.box('trim', q.W / 2 - .5, q.W / 2 + .5, l2 + 10.5 + i * .28, l2 + 10.58 + i * .28, -.18, -.02, (.10, .10, .10), .2, 'fu', dens=5, occ=False) for i in range(6)]; ring(c, q, q.W / 2, l2 + 13.7, .82, 1.0, .1, 'ashlar', DR, 20, 0, 2 * math.pi, .1); disc2(c, q, 'clock', q.W / 2, l2 + 13.7, .82, .05, .4)
        m = 5; ww = q.W / (2 * m + 1); [q.box('ashlar', i * 2 * ww, (i * 2 + 1) * ww, top, top + .75, -.35, .05, ST, .4, 'flrtu', dens=6) for i in range(m + 1)]; q.box('ashlar', 0, q.W, top - .02, top + .28, -.35, .05, ST, .4, 'flrtu', dens=6); p = q.P(.2, 0, -.2); at = lambda v: (p[0], q.P(0, v, 0)[1], p[2]); W.cyl('ashlar', at(top), at(top + 1.0), .34 * S, .34 * S, DR, 6, dens=6); W.cyl('ashlar', at(top + 1.0), at(top + 2.6), .30 * S, .03 * S, DR, 6, dens=6)
    slabdoor(c, max(g, key=lambda q: dirF(q, (T - c.b['cen']))), 1.6, l2 + .12, 1.5, 2.7, (.10, .035, .02), 2, .4, 1); fin(g); W.poly('felt', [g[0].P(0, top - .1, 0), g[0].P(g[0].W, top - .1, 0), g[0].P(g[0].W, top - .1, -4.7), g[0].P(0, top - .1, -4.7)], (.12, .12, .12), dens=3)
@landm(1093253433)
def l_okshop(c): return blockwork(c, dict(mat='harl', col=(.60, .58, .53), face=lambda c, F, lo, top, outer, main: outer and F.W > 2 and rows(c, F, lo, top, 3.0, 1.4, 1.2, 3.6, 'win2', 'kit', UP, .95), par=.3, cope=(.3, .3, .3), roof=lambda c, h, t, a: ('tile', (.12, .10, .085)) if t else ('felt', (.10, .10, .105))))
# ---------------------------------------- Glasgow Road: the old red sandstone public building
@landm(895577052)
def l_sandhall(c):
    """two tall storeys of red ashlar, mullioned windows, piended slates and little gables with finials"""
    a0, a1, t0, t1 = bbox(c); RS, DR = (.275, .118, .078), (.32, .148, .10); W = c.w; L = a1 - a0; D_ = t1 - t0; H_ = 8.2
    f, y, lo = c.box4(a0 + 3.2, a1 - 3.2, t0, t1 - .4, H_, 'ashlar', RS); F = f[0]; l = F.W
    def tri(q, u, v, w, h, n):                                                 # n lights in one stone frame
        ww = (w - (n - 1) * .22) / n; q.box('ashlar', u - w / 2 - .22, u + w / 2 + .22, v + h, v + h + .26, 0, .12, DR, .4, 'flrtu', dens=7); q.box('ashlar', u - w / 2 - .26, u + w / 2 + .26, v - .2, v, 0, .15, DR, .4, 'flrtu', dens=7); [window(c, q, u - w / 2 + i * (ww + .22), v, ww, h, 'wins', 'ioff' if 0 else 'live', (.10, .105, .11)) for i in range(n)]; [q.box('ashlar', u - w / 2 + (i + 1) * (ww + .22) - .22, u - w / 2 + (i + 1) * (ww + .22), v, v + h, -.12, .07, DR, .4, 'flr', dens=7) for i in range(n - 1)]
    k = max(3, round(l / 4.6)); [tri(F, l * (i + .5) / k, lo + 1.0 + j * 3.9, 2.0, 2.2, 2) for i in range(k) for j in (0, 1) if not (j == 0 and i == k // 2)]; m = l * (k // 2 + .5) / k; F.box('ashlar', m - 1.6, m + 1.6, lo, lo + 3.9, 0, .55, RS, .4, 'flrt', dens=7); G = Frame(W, F.P(m - 1.6, 0, .55)[[0, 2]], F.P(m + 1.6, 0, .55)[[0, 2]], F.P(0, 0, 0)[1], .01, 'ashlar', RS); G.lo = lo; slabdoor(c, G, .85, lo + .15, 1.5, 2.7, (.03, .035, .06), 2, .3, 1); G.box('ashlar', -.15, 3.35, lo + 3.3, lo + 3.75, 0, .25, DR, .4, 'flrtu', dens=7)
    for q in f: q.box('ashlar', -.06, q.W + .06, lo + 4.25, lo + 4.55, 0, .14, DR, .4, 'flrtu', dens=6); q.box('ashlar', -.12, q.W + .12, lo + H_ - .4, lo + H_, 0, .30, DR, .4, 'flrtu', dens=6); plinth([q], lo, .5, (.20, .085, .05)); q is not F and [tri(q, q.W * x, lo + 1.0 + j * 3.9, 1.5, 2.1, 2) for x in ((.3, .7) if q.W > 6 else (.5,)) for j in (0, 1) if c.open(q, q.W * x, lo + 2)]
    fin(f); roof(c, F, D_ - .4, lo + H_, min(4., D_ * .36), .3, .1, 'slate', (.085, .088, .096), hip=((D_ - .4) * .45, (D_ - .4) * .45), fasc=False)
    for x in (l * .5 / k + .2, l - l * .5 / k - .2):                                                                                   # small stone gables standing through the eaves
        G = Frame(W, F.P(x - 1.7, 0, .06)[[0, 2]], F.P(x + 1.7, 0, .06)[[0, 2]], F.P(0, lo + H_ - .02, 0)[1], .9, 'ashlar', RS, .4, 7); G.finish(); gable(c, G, 1.8, 'ashlar', RS); [W.poly('ashlar', z, DR, dens=5, two=True) for z in ([G.P(-.12, .9, .06), G.P(1.7, 2.85, .06), G.P(1.7, 2.85, -.4), G.P(-.12, .9, -.4)], [G.P(1.7, 2.85, .06), G.P(3.52, .9, .06), G.P(3.52, .9, -.4), G.P(1.7, 2.85, -.4)])]; W.cyl('ashlar', G.P(1.7, 2.8, -.1), G.P(1.7, 3.35, -.1), .10 * S, .16 * S, DR, 8, dens=5); W.cyl('ashlar', G.P(1.7, 3.35, -.1), G.P(1.7, 3.75, -.1), .16 * S, .03 * S, DR, 8, dens=5)
        W.poly('slate', [G.P(-.1, .9, -.05), G.P(1.7, 2.7, -.05), G.P(1.7, 2.7, -4.2), G.P(-.1, .9, -2.2)][::-1], (.085, .088, .096), dens=4, two=True); W.poly('slate', [G.P(1.7, 2.7, -.05), G.P(3.5, .9, -.05), G.P(3.5, .9, -2.2), G.P(1.7, 2.7, -4.2)][::-1], (.085, .088, .096), dens=4, two=True)
    for A in ((a0, a0 + 3.2), (a1 - 3.2, a1)):                                          # lower wings with a flat stone porch look
        g, _, l2 = c.box4(*A, t0 + D_ * .12, t1 - D_ * .18, 4.3, 'ashlar', RS, y=y); [q.box('ashlar', -.08, q.W + .08, l2 + 3.7, l2 + 4.1, 0, .18, DR, .4, 'flrtu', dens=6) for q in g]; [tri(q, q.W / 2, l2 + 1.1, 1.1, 1.9, 1) for q in g if c.open(q, q.W / 2, l2 + 2) and q.W > 2]; flat(c, g, l2 + 4.0, .3, DR); fin(g)
# ---------------------------------------- the shops at the Kilbowie roundabout
@landm(1368102129)
def l_spark(c):
    """one long low block under a big grey roof: the SPAR, a takeaway and the Kilbowie Cafe"""
    a0, a1, t0, t1 = bbox(c); E = (1., -.05); W = c.w; g = 13.; ST = (.42, .40, .355); A = [(a0, a1, t0, t0 + g), (a0, a1, t1 - g, t1), (a0, a0 + g, t0, t1), (a1 - g, a1, t0, t1)]; R = max(A, key=lambda r: ((c.pt((r[0] + r[1]) / 2, (r[2] + r[3]) / 2) - c.b['cen']) @ np.array(E)) * (1 if max(r[1] - r[0], r[3] - r[2]) > 24 else .8))
    f, y, lo = c.box4(*R, 4.05, 'ashlar', ST, dens=(8, 8, 8, 8)); F = max(f, key=lambda q: dirF(q, E)); L = F.W; k = L / 28.; plinth(f, lo, .4, (.26, .25, .235)); D_ = f[(f.index(F) + 1) % 4].W; WP = (.60, .60, .585); F.zone(0, 0, 17.4 * k, lo + 4.05, 'plain', WP); BK = (.03, .031, .034)
    F.zone(.3, lo, 17.0 * k, lo + .55, 'plain', (.40, .40, .39)); [F.box('trim', a * k, b * k, lo + v0, lo + v1, 0, .06, col, .2, 'flrtu', dens=7) for a, b, v0, v1, col in ((.5, 1.9, .3, 1.35, (.62, .06, .07)), (.5, 1.9, 1.45, 2.5, (.66, .60, .58)), (2.2, 4.4, .35, 2.45, (.36, .52, .72)), (10.2, 11.0, .6, 2.45, (.66, .66, .64)), (11.4, 13.0, .6, 2.45, (.62, .08, .07)), (13.1, 14.8, .6, 2.45, (.46, .20, .09)), (15.3, 16.4, .6, 2.45, (.10, .10, .105)))]
    glaze(c, F, 4.7 * k, lo + .1, 2.3 * k, 2.45, 3, 'imkt', .75, (.18, .19, .20), .3, door=1, lc=COOL, span=3); glaze(c, F, 7.2 * k, lo + .6, 2.7 * k, 1.9, 2, 'imkt', .7, (.5, .51, .52), lc=COOL, span=2); F.box('trim', .2, 17.3 * k, lo + 2.6, lo + 3.6, 0, .22, (.70, .71, .705), .2, 'flrtu', dens=8); sign3(c, F, 'spar3', 5.4 * k, lo + 2.62, 10.4 * k, .94, .23, .8)
    unit(c, F, 17.8 * k, 22.4 * k, lo, 'pizza3', shut='win', sh=(.03, .031, .034), ins='icafe', h=2.45, fh=.95, fr=BK, sc=BK, door='r', lc=WRM); unit(c, F, 22.8 * k, L - .4, lo, 'kcafe3', ins='icafe', lit=.6, h=2.45, fh=.95, fr=BK, sc=(.05, .20, .10), door='l', lc=WRM); [F.box('trim', x * k, (x + .9) * k, lo + .7, lo + 2.2, .01, .03, col, .1, 'f', dens=7) for x, col in ((24.6, (.05, .26, .12)), (25.6, (.55, .06, .06)))]
    N_ = max(f, key=lambda q: dirF(q, (.1, -1.))); [window(c, N_, N_.W * x, lo + 1.0, 1.5, 1.3, 'win2', 'kit') for x in (.2, .6)]; [window(c, q, q.W * x, lo + 1.2, 1.1, 1.0, 'win1', 'kit') for q in f if q is not F and q is not N_ for x in np.arange(.12, .95, .2)]; fin(f)
    F.box('trim', -.1, L + .1, lo + 3.75, lo + 4.05, 0, .5, (.05, .05, .053), .3, 'flrtu', dens=6); roof(c, F, D_, lo + 4.05, min(5.2, D_ * .40), .5, .15, 'slate', (.135, .125, .11), hip=(D_ * .42, D_ * .42), fasc=False); p = N_.P(1.2, lo + 3.9, -.5); W.cyl('ashlar', p, (p[0], p[1] + 2.4 * S, p[2]), .55 * S, .5 * S, ST, 4, dens=5); W.cyl('ashlar', (p[0], p[1] + 2.4 * S, p[2]), (p[0], p[1] + 2.65 * S, p[2]), .62 * S, .62 * S, ST, 4, dens=5)
    Q = sbox(a0, t0, a1, t1).difference(sbox(R[0], R[2], R[1], R[3])); poly = Polygon([((q - c.b['cen']) @ c.U / S, (q - c.b['cen']) @ c.b['d'] / S) for q in np.array(c.b['poly'].exterior.coords)]); rest = poly.buffer(0).intersection(Q).buffer(-.4).buffer(.4)
    for z in getattr(rest, 'geoms', [rest]):
        if z.is_empty or z.area < 14: continue
        x0, z0, x1, z1 = z.bounds; h, _, l2 = c.box4(x0, x1, z0, z1, 3.2, 'harl', (.52, .50, .46), y=y); [shutterb(c, q, q.W / 2 - 1, l2 + .1, 2., 2.3) for q in h if q.W > 5 and c.open(q, q.W / 2, l2 + 1)][:1]; flat(c, h, l2 + 2.9, .35, (.3, .3, .29)); fin(h)
# ---------------------------------------- Whitecrook, Drumry and the boulevard
@landm(507649839)
def l_ahmad(c):
    """a flat box of painted grey-blue brick with one long red board"""
    a0, a1, t0, t1 = bbox(c); PB = (.185, .225, .285); f, y, lo = c.box4(a0, a1, t0, t1, 3.75, 'brick', PB); F = max(f, key=lambda q: dirF(q, c.b['d'])); L = F.W; k = L / 15.; CRM_ = (.60, .57, .48); RD_ = (.55, .03, .045); plinth(f, lo, .2, (.13, .15, .18))
    F.box('trim', -.05, L + .05, lo + 2.62, lo + 3.6, 0, .16, RD_, .3, 'flrtu', dens=7); sign3(c, F, 'ahmad', .1, lo + 2.64, L - .2, .94, .17, .5); [F.box('trim', a * k, b * k, lo + 2.36, lo + 2.62, 0, .26, RD_, .3, 'flrtu', dens=6) for a, b in ((5.6, 8.9), (8.9, 11.0), (11.6, 14.3))]
    glaze(c, F, 5.9 * k, lo + .75, 2.5 * k, 1.55, 2, 'imkt', .5, CRM_, lc=COOL, span=2); glaze(c, F, 9.1 * k, lo + .12, 1.7 * k, 2.2, 2, 'imkt', .6, CRM_, door=1, lc=COOL, span=2); glaze(c, F, 11.8 * k, lo + .75, 2.3 * k, 1.55, 2, 'imkt', .5, CRM_, lc=COOL, span=2); [F.box('trim', x * k, (x + .7) * k, lo + 1.0, lo + 1.9, -.09, -.06, col, .1, 'f', dens=7) for x, col in ((6.2, (.62, .50, .10)), (7.3, (.06, .12, .30)), (12.2, (.60, .58, .54)))]
    [shutterb(c, q, q.W / 2 - .7, lo + .1, 1.4, 2.1) for q in f if q is not F and q.W > 6][:1]; flat(c, f, lo + 3.45, .3, (.36, .36, .35)); fin(f); lantern(c, F, 4.4 * k, lo + 2.2)
@landm(119592638)
def l_wpharm(c):
    """the pharmacy: a gable of royal-blue brick"""
    a0, a1, t0, t1 = bbox(c); BL_ = (.020, .040, .42); f, y, lo = c.box4(a0, a1, t0, t1, 3.0, 'brick', (.30, .28, .25)); F = max(f, key=lambda q: dirF(q, c.b['d'])); L = F.W; F.zone(0, 0, L, F.H, 'brick', BL_); m = L / 2; w = min(6.6, L - 2.4); WS = (.60, .59, .55)
    [F.box('trim', a, b, lo + v0, lo + v1, 0, .16, WS, .5, 'flrtu', dens=7) for a, b, v0, v1 in ((m - w / 2 - .3, m - w / 2, 0, 2.55), (m + w / 2, m + w / 2 + .3, 0, 2.55), (m - w / 2 - .3, m + w / 2 + .3, 2.3, 2.6))]; glaze(c, F, m - w / 2, lo + .5, w - 1.35, 1.8, 2, 'iclass', .4, WS, lc=COOL, span=2); F.box('trim', m - w / 2 + .06, m + w / 2 - 1.45, lo + .5, lo + 1.72, -.10, -.06, (.68, .69, .70), .1, 'f', dens=7); glaze(c, F, m + w / 2 - 1.28, lo + .1, 1.22, 2.2, 1, 'iclass', .4, WS, door=0, lc=COOL); F.box('trim', m - w / 2 - .4, m + w / 2 + .4, lo + 2.62, lo + 3.45, .0, .22, tuple(SG3['wpharm'][5]), .2, 'flrtu', dens=8); sign3(c, F, 'wpharm', m - w / 2 - .3, lo + 2.63, w + .6, .8, .23, .6)
    fin(f); k = f.index(F); rs = min(2.4, L * .22); pitched(c, f, lo + 3.0, rs, 'tile', (.12, .10, .09), .25, 't' if k in (0, 2) else 's', vcol=(.42, .41, .39)); G = Frame(c.w, F.P(0, 0, .012)[[0, 2]], F.P(L, 0, .012)[[0, 2]], F.P(0, 0, 0)[1], lo + 3.0, 'brick', BL_, .4, 7); gable(c, G, rs, 'brick', BL_)
@landm(1042582340)
def l_scotmD(c):
    """the Scotmid on Riddell Street: roughcast, blue fascia all round, brown pantiles and a gablet over the corner porch"""
    a0, a1, t0, t1 = bbox(c); BL_ = (.012, .045, .30); GR = (.29, .275, .245); TB = (.115, .085, .060); f, y, lo = c.box4(a0, a1, t0, t1, 3.5, 'dash', GR); F = max(f, key=lambda q: dirF(q, c.b['d'])); L = F.W; D_ = t1 - t0; [q.zone(0, 0, q.W, lo + .45, 'plain', (.60, .60, .58)) for q in f]
    n = max(3, round((L - 8) / 5.5)); w = (L - 8.5) / n; [glaze(c, F, .8 + i * w, lo + .75, w - 1.0, 1.85, 3, 'imkt', .7, (.05, .055, .07), lc=COOL, span=3) for i in range(n)]; [F.box('trim', 1.1 + i * w, 1.1 + i * w + 1.3, lo + .95, lo + 2.1, -.10, -.06, ((.10, .30, .44), (.58, .12, .12), (.60, .55, .20))[i % 3], .1, 'f', dens=6) for i in range(n)]; glaze(c, F, L - 6.0, lo + .12, 3.0, 2.45, 3, 'imkt', .75, (.05, .055, .07), .2, door=1, lc=COOL, span=3)
    [q.box('trim', -.3, q.W + .3, lo + 2.75, lo + 3.5, 0, .5, BL_, .2, 'flrtu', dens=6) for q in f]; sign3(c, F, 'scotm', L * .28, lo + 2.76, 5.0, .72, .51, .6); [window(c, q, q.W * .5, lo + 1.4, 1.2, .9, 'win2', 'kit') for q in f if q is not F and q.W > 14]; fin(f); roof(c, F, D_, lo + 3.5, min(4.2, D_ * .32), .6, .3, 'tile', TB, hip=(D_ * .42, D_ * .42), fasc=False)
    P = F.P; u0, u1, o = L - 7.2, L - 1.8, 2.3; G = Frame(c.w, P(u0, 0, o)[[0, 2]], P(u1, 0, o)[[0, 2]], P(0, 0, 0)[1], lo + 3.5, 'plain', BL_, .3, 7); G.lo = lo; G.holes.append((0, 0, u1 - u0, lo + 2.75)); G.finish(); gable(c, G, 1.7, 'plain', BL_); sign3(c, G, 'scotm', .7, lo + 2.95, u1 - u0 - 1.4, .8, .02, .6); [G.box('dash', a, a + .5, 0, lo + 2.8, -.5, 0, GR, .4, 'flr', dens=6) for a in (.1, u1 - u0 - .6)]; W = c.w; zt = lo + 3.5
    for s_ in (0, 1): e0, e1 = (u0 - .3, (u0 + u1) / 2) if s_ == 0 else ((u0 + u1) / 2, u1 + .3); q = [P(e0, zt - (.1 if s_ == 0 else -1.75), o + .25), P(e1, zt + (1.75 if s_ == 0 else -.1), o + .25), P(e1, zt + (1.75 if s_ == 0 else -.1), -2.6), P(e0, zt - (.1 if s_ == 0 else -1.75), -2.6)]; W.poly('tile', q, TB, dens=5, two=True)
    W.poly('plain', [P(u0, zt - .72, o), P(u1, zt - .72, o), P(u1, zt - .72, 0), P(u0, zt - .72, 0)], (.55, .55, .54), dens=4, two=True); W.poly('plain', [P(u0, lo + .1, o), P(u1, lo + .1, o), P(u1, lo + .1, 0), P(u0, lo + .1, 0)], (.36, .35, .33), dens=5, two=True)
    Q = max([q for q in f if q is not F and q.W < 16] or [f[1]], key=lambda q: c.open(q, q.W / 2, lo + 1, 6.)); [(Q.box('trim', a, a + w_, lo, lo + 2.1, .1, .85, col, .2, 'flrtu', dens=7), [Q.box('trim', a, a + w_, lo + v, lo + v + .02, .85, .857, tuple(.6 * x for x in col), 0, 'f', dens=6, occ=False) for v in np.arange(.3, 2.0, .3)], [Q.box('trim', a + x, a + x + .02, lo + .05, lo + 2.05, .85, .857, tuple(.6 * x_ for x_ in col), 0, 'f', dens=6, occ=False) for x in np.arange(.5, w_, .5)]) for a, w_, col in ((1.2, 2.0, (.10, .32, .52)), (3.8, 1.5, (.62, .62, .60)), (5.3, .9, (.62, .42, .03)))]
@landm(1334603229)
def l_westpark(c):
    """the West Park Hotel, with the front that looks over the boulevard"""
    a0, a1, t0, t1 = bbox(c); W = c.w; L = a1 - a0; D_ = t1 - t0; PS, WT, BK, GN = (.335, .27, .215), (.66, .655, .63), (.03, .031, .034), (.10, .165, .115); d_ = c.b['d']; k = L / 46.
    f, y, lo = c.box4(a0, a0 + 10 * k, t0 + D_ * .25, t1 - 1.0, 6.6, 'rubble', PS); F = f[0]; sign3(c, F, 'wph', .8, lo + 4.4, F.W - 1.6, 1.6, .06, .6); [window(c, q, q.W * x, lo + 1.2 + j * 3, 1.5, 1.2, 'win2', 'bed') for q in f[1:] for x in (.25, .65) for j in (0, 1) if c.open(q, q.W * x, lo + 2)]; flat(c, f, lo + 6.3, .35, (.60, .60, .58)); fin(f)
    f, y, lo = c.box4(a0 + 10 * k, a0 + 20 * k, t0 + D_ * .2, t1 - 5.0, 6.0, 'harl', WT, y=y); F = f[0]; glaze(c, F, .6, lo + .1, F.W - 1.2, 2.7, 7, 'icafe', .5, BK, door=3, lc=WRM, span=3); glaze(c, F, F.W * .45, lo + 3.5, F.W * .5, 1.9, 4, 'icafe', .3, BK, lc=WRM, span=3); [F.box('harl', x, x + .22, lo + 3.2, lo + 5.6, 0, .5, WT, .3, 'flrt', dens=6) for x in np.arange(.4, F.W * .42, .8)]; F.box('trim', -.4, F.W + .4, lo + 2.95, lo + 3.3, 0, 3.2, BK, .3, 'flrtu', dens=6); sign3(c, F, 'recep', 1.0, lo + 2.95, 4.2, .34, 3.21, .6); [W.cyl('trim', F.P(x, lo - .1, 3.0), F.P(x, lo + 2.95, 3.0), .06 * S, .06 * S, WT, 7) for x in (.2, F.W - .2)]; flat(c, f, lo + 5.7, .3, (.6, .6, .58)); fin(f)
    f, y, lo = c.box4(a0 + 15.4 * k, a0 + 18.6 * k, t0 + D_ * .32, t0 + D_ * .52, 10.2, 'harl', WT, y=y); [sign3(c, q, 'hotelv3', q.W / 2 - .8, lo + 6.6, 1.6, 3.1, .05, .7) for q in f]; flat(c, f, lo + 9.9, .3, (.5, .5, .49)); fin(f)
    f, y, lo = c.box4(a0 + 20 * k, a1, t0 + D_ * .12, t1 - 6.5, 5.4, 'harl', WT, y=y); F = f[0]; w = F.W; n = max(3, round(w / 4.4)); [window(c, q, q.W * (i + .5) / m - .75, lo + .9 + j * 2.7, 1.5, 1.2, 'win2', 'bed') for q, m in ((F, n), (f[2], n), (f[1], 3)) for i in range(m) for j in (0, 1)]; fin(f); pitched(c, f, lo + 5.4, 3.0, 'slate', (.125, .12, .115), .35); [chimney(c, F, w * x, -(t1 - 6.5 - t0 - D_ * .12) / 2, lo + 8.0, 1.3, 1.2, .7, 'harl', WT, 2) for x in (.42,)]
    f, y, lo = c.box4(a0 + 19 * k, a1 - 1.5, t1 - 6.5, t1 - 2.2, 3.4, 'plain', GN, y=y); F = f[0]; w = F.W; F.zone(0, 0, w, lo + 1.0, 'brick', (.27, .10, .06)); glaze(c, F, .3, lo + 1.05, w - .6, 2.0, max(6, round(w / 1.7)), 'icafe', .6, GN, lc=WRM, span=3); [glaze(c, q, .3, lo + 1.05, q.W - .6, 2.0, 3, 'icafe', .6, GN, lc=WRM, span=3) for q in (f[1], f[3])]; fin(f); W.poly('tile', [F.P(-.5, lo + 3.25, .6), F.P(w + .5, lo + 3.25, .6), F.P(w + .5, lo + 4.75, -4.4), F.P(-.5, lo + 4.75, -4.4)], (.20, .145, .10), dens=5, two=True)
    G = Frame(W, F.P(0, 0, 2.1)[[0, 2]], F.P(w, 0, 2.1)[[0, 2]], F.P(0, 0, 0)[1], lo + 1.05, 'brick', (.27, .10, .06), .5, 7); G.lo = lo; G.finish(); W.poly('deck' if 'deck' in MATS_ else 'plain', [F.P(0, lo + 1.05, 0), F.P(w, lo + 1.05, 0), F.P(w, lo + 1.05, 2.1), F.P(0, lo + 1.05, 2.1)], (.30, .27, .22), dens=5, two=True); G.box('trim', 0, w, lo + 2.0, lo + 2.08, -.10, .0, WT, .2, 'flrtu', dens=6); [G.box('trim', x, x + .07, lo + 1.05, lo + 2.0, -.08, -.02, WT, .1, 'flr', dens=4) for x in np.arange(0, w, .30)]
    nx = np.array([F.N[0], F.N[2]]); [(lambda q: (W.cyl('trim', (q[0], hgt.h1(*q) + KH - .1, q[1]), (q[0], hgt.h1(*q) + KH + 7.6 * S, q[1]), .05 * S, .035 * S, (.6, .6, .59), 7), W.cyl('trim', (q[0], hgt.h1(*q) + KH + 7.6 * S, q[1]), (q[0], hgt.h1(*q) + KH + 7.75 * S, q[1]), .08 * S, .08 * S, (.45, .32, .08), 8)))(c.pt(a0 + x * k, t1 + 3.4)) for x in (6., 14., 21., 28.)]
# ---------------------------------------- Parkhall: the shops where Hawthorn Street meets Duntocher Road
@landm(1158268921)
def l_parkhallN(c):
    a0, a1, t0, t1 = bbox(c); f, y, lo = c.box4(a0, a1, t0 + .3, t1 - .3, 3.75, 'plain', (.47, .455, .42)); F = max(f, key=lambda q: dirF(q, c.b['d'])); B = max(f, key=lambda q: -dirF(q, c.b['d'])); L = F.W; NV, RD_ = (.012, .022, .11), (.44, .03, .04); plinth(f, lo)
    left_north = F.U[2] > 0                                                      # u runs from the north end when you face the shops from the road
    U_ = [(1.9, '|', dict(dc=(.10, .10, .11))), (4.1, 'ladb', dict(fr=UP, ins='ioff', stall=.2, fh=.75, lit=.62)), (5.0, 'rajas', dict(shut='win', sh=(.02, .035, .16), ins='icafe', dcol=(.60, .60, .58), stall=.5, fh=.75, lc=WRM)), (7.6, 'willis', dict(shut='door', sh=(.05, .05, .055), door='m', ins='iclass', lit=.35, fh=.9, stall=.25)), (10.2, 'coopk', dict(fr=(.015, .03, .13), ins='imkt', lit=.75, n=8, door='l', stall=.35, fh=.85))]
    rowof(c, F, .3, L - .9, lo, U_, h=2.45); k_ = (L - 1.2) / 28.8; F.box('trim', .3 + 18.6 * k_ - 1.5, .3 + 18.6 * k_ - .35, lo + .15, lo + 2.3, 0, .28, (.52, .13, .02), .3, 'flrt', dens=6)      # the orange dispensing machine by the chemist's door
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
        elif outer and hi and e_ > .7 and (((np.array(F.P(L / 2, 0, 0))[[0, 2]] - c.b['cen']) @ np.array([.99, -.16])) / S > bbox(c)[3] - 2.5 if abs(c.b['d'][0]) > .7 else L > 5): rows(c, F, lo + 1.2, top, 2.85, 1.5, 1.4, 3.6, 'win2', 'live', UP, .95)
        elif outer and hi and e_ > .7:                                              # the stair in the corner
            glaze(c, F, L / 2 - .9, lo + 2.7, 1.8, top - lo - 3.6, 2, 'inight', .25, (.36, .37, .36), rail=1.6, lc=WRM); slabdoor(c, F, L / 2 - .6, lo + .1, 1.2, 2.2, (.05, .055, .06), 1, .4, 1) if L > 2.2 else None
        elif outer and hi: rows(c, F, lo + 1.2, top, 2.85, 1.2, 1.4, 3.6, 'win2', 'kit', UP, .95)
        elif outer and top - lo > 2.6 and L > 4:
            F.zone(0, 0, L, lo + top, 'plain', (.55, .555, .55)); F.box('vclad', -.05, L + .05, top - .75, top + .1, 0, .22, (.03, .055, .17), .3, 'flrtu', dens=5); q = max(1, round(L / 6.5)); w = L / q
            for i in range(q): done[1] += 1; unit(c, F, i * w + .4, (i + 1) * w - .4, lo, 'whill', h=2.4, fh=.7, fr=(.02, .035, .15), ins='ioff', lit=.6, door='m' if i == 0 else '', stall=.55, sc=(.02, .035, .15))
    blockwork(c, dict(mat='harl', col=CO, face=face, par=.35, cope=(.20, .15, .11), roof=lambda c, h, t, a: ('felt', (.10, .10, .105))))
# ---------------------------------------- Clydebank Cross and the foot of Kilbowie Road
SAGE = (.300, .305, .225)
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
    m1 = L - w0; F.zone(0, 0, m1, lo + 3.0, 'brick', PKB); F.zone(0, lo + 3.0, m1, lo + 5.0, 'plain', tuple(SG3['atlan'][5])); F.box('brick', m1 - .1, m1 + .55, lo, lo + 7.1, 0, .16, BRP, .3, 'flr', dens=6); F.zone(m1 + .55, 0, L, lo + 7.1, 'ashlar', (.44, .43, .385))
    slabdoor(c, F, 1.6, g, 1.3, 2.4, DK, 1, .6, 1); glaze(c, F, m1 * .52, lo + .95, m1 * .42, 1.75, 4, 'ipub', .62, DK, lc=WRM, rail=.75); F.box('trim', m1 * .52, m1 * .94, lo + 2.42, lo + 2.7, 0, .06, (.30, .02, .03), .3, 'flrtu', dens=6); sign3(c, F, 'atlanw', m1 * .56, lo + 1.0, m1 * .34, .6, -.06, .3)
    glaze(c, F, .35, lo + 5.15, m1 - .7, 1.75, 11, 'inight', .22, DK, rail=.3, lc=(.6, .75, 1.)); [F.box('trim', x - .24, x + .24, lo + 5.5, lo + 6.7, -.09, -.075, (.42, .47, .56), 0, 'f', dens=7) for x in np.linspace(1.2, m1 - 1.2, 6)]; [F.box('trim', x - .13, x + .13, lo + 5.75, lo + 6.45, -.075, -.07, (.10, .20, .50), 0, 'f', dens=7) for x in np.linspace(1.2, m1 - 1.2, 6)]
    a_ = SG3['marb']; F.q('sign3', 0, lo + 3.0, m1 - .1, lo + 5.0, .015, (.02,) * 3 if NIGHT else (0, 0, 0), 0, uv=[(a_[0], a_[1]), (a_[2], a_[1]), (a_[2], a_[3]), (a_[0], a_[3])], dens=8); sign3(c, F, 'atlan', .5, lo + 3.45, m1 - 1.0, .95, .05, .7); [swan(c, F, x, lo + 4.55) for x in np.linspace(1, m1 - 1, 5)]; W = c.w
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
            names = (['', '-', 'mackb', 'usave'] if sw else ['usave', 'whill', 'whill', 'curry']); names = names[-q:] if sw else names[:q]
            for i in range(q):
                nm = names[i % len(names)]
                if nm == '': shutterb(c, F, i * w + .6, lo + .1, w - 1.2, 2.4, (.30, .31, .32)); continue
                if nm == 'curry': unit(c, F, i * w + .45, (i + 1) * w - .45, lo, None, h=2.35, fh=.8, ins='icafe', lit=.62, lc=WRM, fr=(.03, .05, .22), stall=.5, door='l'); board8(c, F, i * w + .45, (i + 1) * w - .45, lo + 2.5, lo + 3.32, (.018, .050, .30), (('Curry House', 'Liberation Serif', .42, .36, .50, (.62, .60, .58), dict(it=1, max=.6)), ('Indian takeaway', 'Liberation Sans', .42, .10, .16, (.62, .55, .12), dict(max=.5, thick=.012))), .34); continue
                unit(c, F, i * w + .45, (i + 1) * w - .45, lo, None if nm == '-' else nm, h=2.35, fh=.8, ins={'mackb': 'ipub', 'whill': 'ioff'}.get(nm, 'imkt'), lit=.62, lc=WRM if nm == 'mackb' else COOL, fr={'whill': (.02, .035, .15), 'usave': (.03, .03, .033)}.get(nm, (.45, .43, .36)), sc=(.50, .47, .38) if nm == 'mackb' else None, stall=.8 if nm == 'mackb' else .4, door='m' if nm == 'mackb' else 'l', shut='all' if nm == '-' else '')
        else: [door(c, F, x, lo + .1, 1.0, 2.1, (.12, .12, .13), 5, True) for x in np.arange(2, L - 2, 7.)]
        c.w.poly('tile', [P(-.35, lo + 3.95, .75), P(L + .35, lo + 3.95, .75), P(L + .05, top + .35, -.05), P(-.05, top + .35, -.05)], TL, dirt=.45, dens=6); F.box('vclad', -.4, L + .4, lo + 3.4, lo + 3.98, 0, .8, RBB, .3, 'flrtu', dens=5)
    pg, R, pl = mass(c); blockwork(c, dict(mat='brick', col=RB, face=face, par=.2, cope=(.12, .09, .07), roof=lambda c, h, t, a: ('felt', (.10, .10, .105))), (pg, [(pg, 6.2, None)], []))
# ---------------------------------------- shops under tenements, and the two shed-shops by the Dal Mor
HORSE = dict(ins='ipub', lit=.6, lc=WRM, fr=(.12, .06, .03), sc=(.03, .028, .026), stall=.75, n=7)
TNU[478251215] = [(5., 'dcafe', dict(ins='icafe', lc=WRM)), (4.6, 'fleur', dict(ins='ibake', fr=(.05, .12, .09))), (4.6, 'pbarb', dict(ins='ibarber', fr=UP)), (9.5, 'horseb', dict(HORSE, door='l', dcol=(.02, .11, .06)))]
_BW = (.075, .045, .032)
TNU[187952710] = [(5.6, 'rolln', dict(shut='all', ins='icafe', fr=(.03, .03, .033))), (4., 'titant', dict(shut='all', ins='iclass', col=(.09, .095, .105))), (4., 'titanp', dict(shut='all', ins='iclass', col=(.44, .45, .46))), (4.4, 'boops', dict(shut='all', sh=(.06, .14, .05), sc=(.03, .08, .03), ins='ibarber', fr=(.03, .07, .03))), (4.4, 'smhair', dict(shut='win', sh=(.05, .055, .06), ins='ibarber', fr=(.03, .03, .033))), (8., 'sweett', dict(shut='win', sh=(.52, .52, .51), sc=(.62, .62, .61), fr=(.62, .62, .61), ins='ibake', door='m', face=('plain', (.62, .62, .61))))]
TNU[208048493] = [(5.0, 'canton', dict(shut='all', sh=(.03, .03, .033), fr=(.4, .06, .05), ins='icafe')), (5.4, 'littleo', dict(ins='icafe', lit=.55, lc=WRM, fr=(.03, .031, .034), sc=(.03, .031, .034), door='m'))]
TNU[208048486] = [(9.4, 'empor', dict(ins='ibarber', lit=.5, lc=WRM, fr=(.022, .025, .045), sc=(.018, .021, .04), door='r', n=6))]
TNU[208048464] = [(4.2, '-', dict(ins='ioff', lit=.2, col=(.05, .05, .055), fr=_BW)), (4.2, 'roma', dict(shut='win', sh=(.30, .31, .32), ins='icafe', fr=(.02, .05, .24), sc=(.02, .05, .24), door='l'))]
TNU[208048478] = [(4.6, '-', dict(shut='all', col=(.30, .29, .27))), (4.6, '-', dict(ins='iclass', lit=.3, col=(.10, .22, .20), fr=(.06, .14, .13), sc=(.06, .14, .13)))]
TNU[208048463] = [(8.4, 'parkb', dict(ins='ipub', lit=.6, lc=WRM, fr=(.035, .036, .04), sc=(.02, .025, .05), stall=.9, door='m', awn=(.32, .02, .03), n=6))]
TNU[208048494] = [(10., 'parkb', dict(ins='ipub', lit=.55, lc=WRM, fr=(.035, .036, .04), sc=(.62, .62, .60), stall=1.1, door='', n=5, face=('plain', (.62, .62, .60)))), (3.4, '-', dict(shut='all', col=(.36, .40, .42)))]
TNU[235511631] = [(5.2, 'foodh', dict(ins='icafe', lc=WRM, fr=UP)), (5.6, 'support', dict(ins='iclass', fr=(.05, .16, .42))), (5.6, 'support', dict(shut='win', sh=(.05, .16, .42), ins='iclass')), (4.6, '-', dict(shut='all', col=(.30, .31, .32))), (5.6, 'clydeb', dict(ins='ibarber', lit=.6)), (4.4, '-', dict(shut='all', col=(.52, .51, .48), sh=(.46, .46, .45))), (5.8, 'lavisa', dict(ins='ibarber', fr=(.05, .05, .055), lit=.5, sc=(.05, .05, .055))), (5.2, 'n24', dict(shut='win', sh=(.12, .34, .62), dcol=(.10, .30, .58), sc=(.12, .34, .62), ins='iclass')), (4.6, 'tattoo', dict(ins='ibarber', lit=.4))]
TNU[235511614] = [(5.8, 'alexb', dict(ins='ipub', lit=.6, lc=WRM, fr=(.14, .02, .03), stall=.95, door='m')), (4.6, 'hollyw', dict(ins='ibarber', fr=UP)), (4.8, 'ballan', dict(ins='ibarber', fr=UP)), (5.6, 'glori', dict(shut='win', sh=(.22, .20, .20), ins='ibarber'))]
TNU[235511626] = [(6., '-', dict(ins='inight', lit=.15, col=(.40, .39, .43), fr=(.50, .49, .52), sc=(.40, .39, .43))), (8.6, 'clydel', dict(ins='ioff', lit=.55, stall=.25, n=6, door='r', sc=(.30, .03, .04))), (4.6, 'foodh', dict(ins='icafe', lc=WRM, fr=UP)), (5.2, 'charity', dict(ins='imkt', fr=UP))]
TNU[229203393] = [(9.0, 'mountb', dict(ins='ipub', lit=.62, lc=WRM, fr=(.03, .031, .035), sc=(.58, .57, .53), stall=.85, door='m', n=6)), (4.4, 'clydeb', dict(shut='win', ins='ibarber'))]
TSIDE = {478251215: ((.89, .46), [(9., 'horseb', dict(HORSE, door=''))]), 208048494: ((.61, -.79), [(6., 'parkb', dict(ins='ipub', lit=.6, lc=WRM, fr=(.035, .036, .04), sc=(.02, .025, .05), stall=.9, door='l', awn=(.32, .02, .03)))]), 229203393: ((-.84, -.54), [(8., 'mountb', dict(ins='ipub', lit=.6, lc=WRM, fr=(.03, .031, .035), sc=(.58, .57, .53), stall=.85, door=''))])}
def tside(c, F, lo, fh, n, H_, DR, FR, U_):
    """the end of a tenement that turns a corner: dressed stone, sashes, and the pub carrying on round"""
    h = min(2.7, fh - .6); L = F.W; rowof(c, F, .3, min(L - .3, sum(z[0] for z in U_) + .6), lo, U_, gap=.3, h=h, fh=.85); F.box('plain', -.02, L + .02, lo + h + .98, lo + h + 1.14, 0, .28, DR, .5, 'ftu', dens=6); F.box('plain', -.03, L + .03, lo + H_ - .34, lo + H_, 0, .24, DR, .4, 'flrtu', dens=7); g = lo + .35; k = max(1, round(L / 3.2))
    for i in range(k):
        for j in range(1, n): swin(c, F, (i + .5) * L / k - .5, g + j * fh + .8, 1.0, min(1.95, fh * .62), DR, .14, .02, 'wins', 'live', FR, sill=.05)
def tshops3(c, F, lo, fh, w, k, DR, U_):
    """a named row under a tenement: the same shops as the photographs show, in the same order"""
    h = min(2.7, fh - .6); q = []
    for i in range(k): q += [(i * w + .25, i * w + w / 2 - 1.1), (i * w + w / 2 + 1.1, (i + 1) * w - .25)]
    n = len(U_); tot = sum(z[0] for z in U_); room = [b - a for a, b in q]; T_ = sum(room); U_ = list(U_); out = [[] for _ in q]; cap = list(room); j = 0
    for z in U_:                                                                   # fill the bays between the close doors from left to right
        while j < len(q) - 1 and out[j] and sum(v[0] for v in out[j]) + z[0] * .72 > room[j]: j += 1
        out[j].append(z)
    for (a, b), L_ in zip(q, out):
        if L_ and all(z[1] == '=' for z in L_): rowof(c, F, a, b, lo, L_, gap=.3); continue
        if L_: rowof(c, F, a, b, lo, L_, gap=.3, h=h, fh=.85)
        else: unit(c, F, a + .1, b - .1, lo, None, h=h, fh=.85, shut='all', col=c.r.choice([(.30, .31, .32), (.05, .055, .07), (.40, .38, .33)]))
        [F.box('ashlar', x - .16, x + .16, lo - .2, lo + h + 1.0, 0, .14, DR, .5, 'flr', dens=6) for x in (a - .1, b + .1)]
    F.box('plain', 0, F.W, lo + h + .98, lo + h + 1.14, 0, .28 if all(any(z[1] != '=' for z in L_) for L_ in out if L_) else .12, DR, .5, 'ftu', dens=6)
@landm(235511633)
def l_lucky(c):
    """the Lucky Break: a two-storey front of cream glazed tile, with brick behind"""
    FA, BK = (.50, .435, .30), (.27, .115, .06); done = [0]
    def face(c, F, lo, top, outer, main):
        L = F.W
        if not outer or L < 2: return
        fr_ = dirF(F, (.67, -.74))
        if fr_ > .8 and L > 9 and not done[0]:
            done[0] = 1; F.zone(0, 0, L, F.H, 'slabw' if 'slabw' in MATS_ else 'ashlar', FA); F.zone(0, 0, L, lo + 3.0, 'clad', (.075, .045, .035)); slabdoor(c, F, L / 2 - .8, lo + .1, 1.6, 2.3, (.36, .36, .34), 2, .3, 1); F.box('trim', .1, L - .1, lo + 3.05, lo + 4.05, 0, .2, tuple(SG3['lucky'][5]), .3, 'flrtu', dens=8); sign3(c, F, 'lucky', .2, lo + 3.08, L - .4, .95, .2, .5)
            for x in (L * .16, L * .42, L * .58, L * .84): swin(c, F, x - .6, lo + 4.7, 1.2, 1.9, tuple(v * 1.12 for v in FA), .16, .06, 'win2', 'kit', UP, sill=.06)
            [F.box('plain', L * a - .35, L * a + .35, lo + 6.75, lo + 7.35, 0, .16, tuple(v * 1.1 for v in FA), .4, 'flrtu', dens=7) for a in (.16, .5, .84)]; [F.box('ashlar', L * a, L * b, top + .3, top + h, -.3, .06, FA, .5, 'flrt', dens=6) for a, b, h in ((0, .24, .9), (.24, .62, .55), (.62, 1., .8))]
        else: rows(c, F, lo, top, 3.6, 1.4, 1.5, 4.4, 'win2', 'kit', UP, 1.1)
    blockwork(c, dict(mat='brick', col=BK, face=face, par=.4, cope=(.30, .27, .21), roof=lambda c, h, t, a: ('slate', SLT) if t else ('felt', (.10, .10, .105))))
@landm(118577063)
def l_lovat(c):
    """the Lovat in Yoker: one storey, black from end to end, gold letters set wide apart"""
    a0, a1, t0, t1 = bbox(c); BK = (.016, .017, .019); f, y, lo = c.box4(a0, a1, t0, t1, 3.9, 'harl', (.20, .20, .205)); F = max(f, key=lambda q: dirF(q, (-1., .0)) if q.W > 10 else -9); L = F.W; F.zone(0, 0, L, lo + 3.9, 'clad', BK); k = max(3, round(L / 3.6)); w = L / k
    for i in range(k): (slabdoor(c, F, (i + .5) * w - .7, lo + .1, 1.4, 2.3, BK, 2, .4, 1) if i == k // 2 else shutterb(c, F, (i + .5) * w - 1.2, lo + .8, 2.4, 1.6, (.05, .052, .056)))
    F.box('trim', 0, L, lo + 2.75, lo + 3.75, 0, .16, BK, .2, 'flrtu', dens=8); sign3(c, F, 'lovat', L / 2 - 5.5, lo + 2.8, 11., .9, .16, .7); [swan(c, F, x, lo + 3.8) for x in np.linspace(L * .2, L * .8, 4)]; [lantern(c, F, (k // 2 + .5) * w + z, lo + 2.2) for z in (-1.1, 1.1)]
    for q in f:
        if q is not F: rows(c, q, lo, lo + 3.6, 3.2, 1.1, 1.0, 4., 'win1', 'kit', UP, 1.4)
    fin(f); flat(c, f, lo + 3.65, .35, BK); c.xm and lights(c, F, .1, L - .1, lo + 3.7, .2)
STN_ = dict(ins='ipub', lit=.6, lc=WRM, fr=(.03, .08, .25), sc=(.30, .025, .035), stall=.85)
TNU[1312813298] = [(4.8, 'station', dict(STN_, door='l', dcol=(.30, .025, .035)))]
TSIDE[1312813298] = ((-.8, -.6), [(7.6, 'station', dict(STN_, door=''))])
@landm(1093253436)
def l_okpub(c):
    """the white pub in the middle of Old Kilpatrick"""
    a0, a1, t0, t1 = bbox(c); WT, CH = (.66, .655, .63), (.045, .062, .085); f, y, lo = c.box4(a0, a1, t0, t1, 3.3, 'harl', WT); F = max(f, key=lambda q: dirF(q, (-.35, .94))); L = F.W; [q.zone(0, 0, q.W, lo + .7, 'plain', CH) for q in f]; m = L / 2; slabdoor(c, F, m - .7, lo + .1, 1.4, 2.25, CH, 2, .3, 1); [glaze(c, F, x, lo + .85, 2.2, 1.5, 3, 'ipub', .6, CH, lc=WRM, rail=1.) for x in (.7, L - 2.9)]; F.box('trim', m - 2.4, m + 2.4, lo + 2.55, lo + 3.35, 0, .14, tuple(SG3['okpub'][5]), .3, 'flrtu', dens=7); sign3(c, F, 'okpub', m - 2.2, lo + 2.57, 4.4, .78, .14, .5)
    for q in f:
        if q is not F: rows(c, q, lo, lo + 3.2, 3.1, 1.3, 1.2, 3.3, 'win2', 'live', CH, 1.0)
    fin(f); k = f.index(F); rs = min(3.2, L * .36); pitched(c, f, lo + 3.3, rs, 'tile', (.085, .070, .062), .5, 't' if k in (0, 2) else 's', vcol=CH); ring(c, F, m, lo + 3.9, 0, .62, .05, 'trim', CH); ring(c, F, m, lo + 3.9, .44, .52, .07, 'trim', (.62, .60, .52)); c.xm and lights(c, F, .1, L - .1, lo + 3.2, .3)
@landm(1093253437)
def l_okhall(c):
    """the white hall next to it: a wide hipped roof with a stone gable over a red door"""
    a0, a1, t0, t1 = bbox(c); WT, ST = (.67, .66, .63), (.40, .36, .28); f, y, lo = c.box4(a0, a1, t0, t1, 3.6, 'harl', WT); F = max(f, key=lambda q: dirF(q, (-.45, .89))); L = F.W; [q.zone(0, 0, q.W, lo + .5, 'plain', (.24, .235, .22)) for q in f]; m = L / 2
    for q in f: rows(c, q, lo, lo + 3.4, 3.3, 1.6, 1.4, 3.6, 'win2', 'kit', UP, 1.0, skip=(lambda i, j, k, n: abs((i + .5) / k - .5) < .16) if q is F else None)
    fin(f); D_ = f[(f.index(F) + 1) % 4].W; roof(c, F, D_, lo + 3.6, min(5., D_ * .30), .5, .1, 'tile', (.105, .080, .062), hip=(D_ * .45, D_ * .45), fasc=True); P = F.P; W = c.w
    G = Frame(W, P(m - 2.6, 0, .5)[[0, 2]], P(m + 2.6, 0, .5)[[0, 2]], P(0, 0, 0)[1], lo + 4.2, 'harl', WT, .4, 8); G.lo = lo; slabdoor(c, G, 1.75, lo + .1, 1.7, 2.6, (.36, .03, .03), 2, .3, 1); G.box('ashlar', 1.35, 1.75, lo, lo + 3.0, 0, .12, ST, .4, 'flrt', dens=7); G.box('ashlar', 3.45, 3.85, lo, lo + 3.0, 0, .12, ST, .4, 'flrt', dens=7); G.box('ashlar', 1.35, 3.85, lo + 2.75, lo + 3.25, 0, .16, ST, .4, 'flrtu', dens=7); G.finish(); gable(c, G, 2.6, 'harl', WT)
    [W.poly('harl', z, WT, dens=5) for z in ([P(m - 2.6, 0, -2.), P(m - 2.6, 0, .5), P(m - 2.6, lo + 4.2, .5), P(m - 2.6, lo + 4.2, -2.)], [P(m + 2.6, 0, .5), P(m + 2.6, 0, -2.), P(m + 2.6, lo + 4.2, -2.), P(m + 2.6, lo + 4.2, .5)])]; roof(c, Frame(W, P(m - 2.6, 0, .5)[[0, 2]], P(m - 2.6, 0, -5.)[[0, 2]], P(0, 0, 0)[1], .01, 'harl', WT) if 0 else _side(c, P, m, lo), 5.2, lo + 4.2, 2.6, .25, .15, 'tile', (.105, .080, .062), fasc=False); ring(c, G, 2.6, lo + 4.9, 0, .42, .04, 'trim', (.05, .06, .08)); ring(c, G, 2.6, lo + 4.9, .42, .60, .08, 'plain', ST)
def _side(c, P, m, lo): F = Frame(c.w, P(m - 2.6, 0, -5.)[[0, 2]], P(m - 2.6, 0, .5)[[0, 2]], P(0, 0, 0)[1], .01, 'harl', (.6, .6, .6)); F.lo = lo; return F
STY['rflats'] = lambda c: sty_gflats(c, (.37, .155, .105))
# ---------------------------------------- Faifley: the co-op's row, the paper shop and the store by the cherry trees
def s_coopF(c):
    a0, a1, t0, t1 = bbox(c); GH = (.33, .30, .255); f, y, lo = c.box4(a0, a1, t0, t1, 3.6, 'dash', GH); F = max(f, key=lambda q: dirF(q, (-.16, -1.))); B = max(f, key=lambda q: -dirF(q, (-.16, -1.))); L = F.W; NV = (.015, .025, .12); plinth(f, lo); F.zone(0, 0, L, lo + 3.6, 'plain', (.42, .42, .41))
    rowof(c, F, .4, L - 1.3, lo, [(5.0, 'munch', dict(fr=(.42, .03, .035), ins='icafe', lit=.62, lc=WRM, sc=(.44, .03, .04), stall=.5, fh=.85)), (3.0, '-', dict(shut='all', col=(.03, .03, .034), door='', fh=.85)), (16.5, 'coopf', dict(fr=NV, sc=NV, ins='imkt', lit=.8, n=9, door='m', stall=.5, fh=.85))], h=2.45)
    F.box('trim', L - 7.6, L - 3.2, lo + .5, lo + 2.45, -.05, .06, NV, .3, 'flrtu', dens=6); F.box('trim', L - 6.6, L - 5.2, lo + .95, lo + 2.1, .06, .10, (.60, .61, .62), .3, 'flrtu', dens=7)      # shuttered bay with a notice board
    for q in f:
        if q is F: continue
        if dirF(q, (-1, .16)) > .7: door(c, q, q.W * .72, lo + .5, 1.1, 2.1, (.03, .07, .30), 5, True); q.box('trim', q.W * .72 - .2, q.W * .72 + 1.3, lo + 2.75, lo + 3.0, 0, .3, (.5, .51, .52), .3, 'flrtu', dens=5); sign3(c, q, 'coopf', .4, lo + 2.7, 4.2, .5, .06, .3); [pipe(c, q, x, lo, lo + 3.4, (.6, .6, .6)) for x in (q.W * .3, q.W * .9)]
        else: rows(c, q, lo, lo + 3.4, 3.2, 1.1, .9, 4.6, 'win1', 'kit', UP, 1.5)
    fin(f); D_ = t1 - t0 if abs(np.dot(F.N[[0, 2]], c.b['d'])) > .7 else a1 - a0; F.box('trim', -.1, L + .1, lo + 3.42, lo + 3.62, 0, .5, (.05, .055, .07), .3, 'flrtu', dens=5); l0 = roof(c, F, D_, lo + 3.6, 3.7, .5, .1, 'slate', (.135, .115, .09), hip=(D_ * .5, D_ * .5), fasc=True); gutter(c, B, -.4, L + .4, l0, .5); c.xm and lights(c, F, .1, L - .1, lo + 3.4, .52)
def s_newsF(c):
    a0, a1, t0, t1 = bbox(c); f, y, lo = c.box4(a0, a1, t0, t1, 3.5, 'harl', (.42, .40, .36)); F = max(f, key=lambda q: dirF(q, (0., -1.))); L = F.W; R_ = (.42, .03, .035); plinth(f, lo); F.zone(0, 0, L, lo + 3.5, 'plain', R_); unit(c, F, .2, L - .2, lo, 'fnews', h=2.45, fh=.95, fr=R_, sc=R_, ins='imkt', lit=.75, door='r', stall=.5, n=5)
    [window(c, q, q.W / 2, lo + 1.5, 1.0, .8, 'win1', 'kit') for q in f if q is not F]; fin(f); flat(c, f, lo + 3.3, .3, (.12, .02, .025)); F.box('trim', -2.6, -.4, lo - .1, lo + 2.2, .2, 1.1, (.02, .13, .42), .3, 'flrtu', dens=7); [F.box('trim', -2.6 + i * .55, -2.59 + i * .55, lo, lo + 2.15, 1.1, 1.11, (.01, .06, .22), .2, 'f', dens=5) for i in range(5)]; c.xm and lights(c, F, .1, L - .1, lo + 3.55, .2)
def s_usaveF(c):
    a0, a1, t0, t1 = bbox(c); GH = (.46, .455, .43); f, y, lo = c.box4(a0, a1, t0, t1, 3.6, 'harl', GH); F = max(f, key=lambda q: dirF(q, (.5, -.86))); L = F.W; R_ = (.42, .03, .035); plinth(f, lo); unit(c, F, .25, L - .25, lo, 'usavef', h=2.35, fh=.85, fr=R_, sc=R_, ins='imkt', lit=.7, door='m', stall=.6, shut='')
    [F.box('trim', a, b, lo + .1, lo + 2.3, 0, .05, R_, .3, 'flrt', dens=6) for a, b in ((.05, .3), (L - .3, L - .05))]; fin(f); k = f.index(F); pitched(c, f, lo + 3.6, 2.9, 'slate', (.30, .29, .26), .2, 't' if k in (0, 2) else 's'); F.box('trim', L / 2 - 1.6, L / 2 + 1.6, lo + 4.2, lo + 4.26, 0, .05, (.3, .3, .3), .3, 'flrtu', dens=5); c.xm and lights(c, F, .2, L - .2, lo + 3.5, .22)
_coop0, _news0 = SPEC['coop'], SPEC['news']
SPEC['coop'] = lambda c: (s_coopF if c.b['id'] == 509060693 else _coop0)(c); SPEC['news'] = lambda c: {1156108724: s_newsF, 1387541888: s_usaveF}.get(c.b['id'], _news0)(c)

# ---------------------------------------- Whitecrook and Yoker
@landm(1200330579)
def l_dayt(c):
    """the Day-Today on Montrose Street: a small roughcast box under a low hipped roof, one black board right across"""
    a0, a1, t0, t1 = bbox(c); BK = (.03, .031, .034); f, y, lo = c.box4(a0, a1, t0, t1, 3.1, 'dash', (.50, .46, .40)); F = max(f, key=lambda q: dirF(q, c.b['d'])); L = F.W; k = L / 14.
    F.box('trim', .5 * k, L - .4 * k, lo + 2.2, lo + 3.05, 0, .14, BK, .2, 'flrtu', dens=7); sign3(c, F, 'dayt3', .6 * k, lo + 2.22, L - 1.1 * k, .82, .15, .55); F.zone(.6 * k, lo, L - .5 * k, lo + .55, 'plain', BK)
    glaze(c, F, .7 * k, lo + .55, 4.3 * k, 1.6, 3, 'imkt', .55, BK, lc=COOL, span=3); [F.box('trim', (.8 + i * 1.35) * k, (2.05 + i * 1.35) * k, lo + .62, lo + 2.05, -.10, -.06, q, .1, 'f', dens=7) for i, q in enumerate(((.05, .22, .12), (.40, .24, .30), (.24, .25, .11)))]; F.box('trim', 5.1 * k, 6.2 * k, lo + .55, lo + 2.1, 0, .10, (.05, .05, .055), .1, 'flrt', dens=7); F.box('trim', 5.3 * k, 6.0 * k, lo + 1.15, lo + 1.5, .10, .115, (.50, .55, .60), 0, 'f', dens=8); F.zone(6.2 * k, lo, 7.6 * k, lo + 2.2, 'dash', (.50, .46, .40))
    glaze(c, F, 7.7 * k, lo + .1, 1.1 * k, 2.05, 1, 'imkt', .65, BK, door=0, lc=COOL); glaze(c, F, 9.0 * k, lo + .55, 4.3 * k, 1.6, 3, 'imkt', .55, BK, lc=COOL, span=3); F.box('trim', 9.1 * k, 13.0 * k, lo + .75, lo + 1.75, -.10, -.06, (.52, .53, .55), .1, 'f', dens=7)
    [F.box('plain', a * k, b * k, lo - .1, lo + .48, 1.15, 1.42, (.64, .64, .63), .5, 'flrtub', dens=6) for a, b in ((1.4, 7.2), (9.0, 13.6))]; [c.w.solids.append([[float(v[0]), float(v[2])] for v in (F.P(a * k, 0, 1.1), F.P(b * k, 0, 1.1), F.P(b * k, 0, 1.46), F.P(a * k, 0, 1.46))]) for a, b in ((1.4, 7.2), (9.0, 13.6))]
    [q.box('trim', -.3, q.W + .3, lo + 2.95, lo + 3.1, .0, .42, (.05, .045, .042), .2, 'flrtu', dens=5) for q in f]; fin(f); roof(c, F, t1 - t0, lo + 3.1, 2.1, .45, .4, 'tile', (.125, .075, .050), hip=((t1 - t0) * .5, (t1 - t0) * .5), fasc=False); lantern(c, F, .25, lo + 2.3)
@landm(118704661)
def l_farmf(c):
    """Farmfoods at the Yoker end of Glasgow Road: red brick with dark bands and piers, a deep grey fascia and a tall slatted corner for the sign"""
    a0, a1, t0, t1 = bbox(c); GY = (.055, .058, .064); BR, DB = (.33, .115, .062), (.055, .052, .055); H_ = 5.2; f, y, lo = c.box4(a0, a1, t0, t1, H_, 'brick', BR); W = c.w; h = 3.2
    N = max(f, key=lambda q: dirF(q, (-1., -.75))); G_ = max(f, key=lambda q: dirF(q, (-.75, 1.)))                                                             # the car park side and the Glasgow Road side
    for q in f:
        q.zone(0, 0, q.W, lo + .7, 'brick', DB); q.zone(0, lo + 1.15, q.W, lo + 1.42, 'brick', DB); q.zone(0, lo + 2.45, q.W, lo + 2.72, 'brick', DB); n = max(2, round(q.W / 5.2))
        [q.box('brick', a, a + .75, 0, lo + h, 0, .34, BR, .5, 'flr', dens=7) for a in [max(0, min(q.W - .75, q.W * i / n - .37)) for i in range(n + 1)] if not (q is N and q.W * .22 < a < q.W * .62)]; q.box('clad', -.7, q.W + .7, lo + h, lo + H_ + .1, 0, .7, GY, .3, 'flrtu', dens=5)
    x0, w = N.W * .24, N.W * .36; glaze(c, N, x0, lo + .1, w, 2.75, 6, 'imkt', .8, (.05, .053, .058), .2, door=2, lc=COOL, span=3); N.box('trim', x0 - .3, x0 + w + .3, lo + 2.86, lo + 3.2, 0, 1.6, GY, .2, 'flrtu', dens=6)
    e = lambda q, u: (q.P(u, 0, 0)[0], q.P(u, 0, 0)[2])
    for q, o in ((G_, N), (N, G_)):                                                          # the raised corner where the two sides meet
        at0 = math.dist(e(q, 0), e(o, 0)) < 2. or math.dist(e(q, 0), e(o, o.W)) < 2.; L = 11.5 if q is G_ else 7.; u0, u1 = (-.8, L) if at0 else (q.W - L, q.W + .8); q.box('clad', u0, u1, lo + h - .05, lo + 7.4, -3., .85, GY, .3, 'flrtu', dens=5); k = (u0 + 3.3, u1 - .4) if at0 else (u0 + .4, u1 - 3.3); s0 = (u0 + .2, k[0] - .2) if at0 else (k[1] + .2, u1 - .2)
        [q.box('trim', a, a + .11, lo + h + .1, lo + 7.3, .85, .98, (.56, .50, .36), .1, 'flrt', dens=6) for a in np.arange(s0[0], s0[1], .30)]; sign3(c, q, 'farmf', k[0], lo + h + .9, k[1] - k[0], 2.1, .88, .75)
    [shutterb(c, q, q.W * .6, lo + .1, 2.6, 2.7, (.05, .052, .058)) for q in f if q is not N and q is not G_][:1]; fin(f); flat(c, f, lo + H_, .15, GY)
@landm(401027701)
def l_c81(c):
    """Centre 81: pale buff brick with black shutters, a sloping grey metal eave, and the white hall roof behind"""
    a0, a1, t0, t1 = bbox(c); BF, GM = (.46, .31, .20), (.25, .255, .255); d_ = c.b['d']; D_ = t1 - t0; L = a1 - a0; BK = (.035, .033, .032); W = c.w
    f, y, lo = c.box4(a0, a1, t0 + .1, t1 - D_ * .26, 6.8, 'harl', (.60, .60, .59)); [q.zone(0, 0, q.W, lo + 3.6, 'brick', BF) for q in f]; F2 = max(f, key=lambda q: dirF(q, d_)); [F2.box('brick', a - .35, a + .35, lo + 2, lo + 6.9, 0, .22, BF, .3, 'flr', dens=6) for a in np.linspace(.4, L - .4, 5)]; sign3(c, F2, 'c81', L * .78, lo + 4.7, 3.6, 1.7, .05, .5); [q.box('trim', -.5, q.W + .5, lo + 6.7, lo + 7.2, 0, .5, (.66, .66, .65), .2, 'flrtu', dens=5) for q in f]; fin(f); pitched(c, f, lo + 7.0, 1.9, 'clad', (.50, .51, .51), .5)
    f, y, lo = c.box4(a0 + .2, a1 - .2, t1 - D_ * .25, t1, 3.5, 'brick', BF, y=y); F = max(f, key=lambda q: dirF(q, d_)); F = f[0] if dirF(f[0], d_) > .9 else F; L = F.W; k = L / 32.
    [shutterb(c, F, x * k, lo + v, w * k, h, BK) for x, v, w, h in ((3, 1.0, 1.5, 1.4), (5.3, 1.0, 1.4, 1.4), (7.6, 1.0, 1.4, 1.4), (10.4, .2, .8, 2.2), (19.6, .5, 4., 2.), (24., 1.2, 2.2, 1.2), (28.4, 1.2, .9, 1.2))]; glaze(c, F, 16.0 * k, lo + .1, 2.3 * k, 2.35, 2, 'iclass', .5, BK, door=1, lc=WRM, span=2); F.box('brick', 13.6 * k, 23.8 * k, lo + 3.2, lo + 4.3, -.3, .10, BF, .4, 'flrtu', dens=6); sign3(c, F, 'c81', 15.9 * k, lo + 2.75, 2.4 * k, 1.3, .13, .6); [F.box('trim', x * k, (x + .3) * k, lo + 2.1, lo + 2.8, .1, .35, BK, .1, 'flrtu', dens=6) for x in (15.2, 18.8)]
    for u0, u1 in ((-.5, 13.5 * k), (23.9 * k, L + .5)): F.box('trim', u0, u1, lo + 2.85, lo + 3.55, 0, .75, GM, .2, 'flrtu', dens=6)
    fin(f); flat(c, f, lo + 3.5, .12, GM)
@landm(508699607)
def l_dougl(c):
    """the Douglas Hotel: a two-storey corner house of cream-painted stone with a copper-brown hood over the door"""
    a0, a1, t0, t1 = bbox(c); CR = (.52, .445, .295); DR = (.48, .405, .265); f, y, lo = c.box4(a0, a1, t0, t1, 7.4, 'harl', CR); F = max(f, key=lambda q: dirF(q, c.b['d'])); L = F.W; W = c.w; k = L / 14.
    for u in (1.6, 9.4): window(c, F, u * k, lo + .95, 1.7, 1.95, 'win2', 'live'); F.box('plain', u * k - .2, u * k + 1.9, lo + 3.45, lo + 3.72, 0, .24, DR, .3, 'flrtu', dens=7); F.box('plain', u * k - .1, u * k + 1.8, lo + .78, lo + .95, 0, .12, DR, .3, 'flrtu', dens=7)
    for u in (1.7, 5.9, 9.5, 11.9): window(c, F, u * k + .6, lo + 4.5, 1.05, 1.75, 'win2', 'bed'); F.box('plain', u * k - .1, u * k + 1.35, lo + 4.28, lo + 4.46, 0, .16, DR, .3, 'flrtu', dens=7)
    [q.box('plain', -.01, q.W + .01, lo + v, lo + v + .03, 0, .018, tuple(.8 * x for x in CR), .5, 'f', dens=5) for q in f for v in (.45, .85, 1.25, 1.65, 2.05, 2.45, 2.85) if q is F and 0]
    m = 7.0 * k; [F.box('plain', a, a + .42, lo, lo + 3.0, 0, .24, CR, .4, 'flr', dens=7) for a in (m - 1.25, m + .83)]; slabdoor(c, F, m - .55, lo + .15, 1.1, 2.2, (.16, .050, .018), 1, .3); F.box('trim', m - .8, m + .8, lo + 2.36, lo + 2.95, 0, .05, (.10, .035, .016), .2, 'flrt', dens=6); F.box('stone', m - .8, m + .8, 0, lo + .15, 0, .5, (.10, .10, .10), .4, 'flrt', dens=6); sign3(c, F, 'dougl', m - 1.24, lo + 1.35, .40, .40, .25, .3)
    P = F.P; HB = (.15, .062, .040); W.poly('trim', [P(m - 1.9, lo + 3.2, 1.25), P(m + 1.9, lo + 3.2, 1.25), P(m + 1.9, lo + 3.75, .02), P(m - 1.9, lo + 3.75, .02)], HB, dirt=.4, dens=6, two=True); F.box('trim', m - 1.9, m + 1.9, lo + 2.98, lo + 3.2, 0, 1.25, HB, .3, 'flrtu', dens=6); [W.poly('trim', [P(u, lo + 3.2, 1.25), P(u, lo + 3.75, .02), P(u, lo + 3.2, .02)], HB, dens=5, two=True) for u in (m - 1.9, m + 1.9)]
    [window(c, q, q.W * x, lo + v, 1.05, 1.7, 'win2', 'bed') for q in f if q is not F for x in (.25, .7) for v in (1.0, 4.5) if c.open(q, q.W * x, lo + 1.5, 2.)]; [q.box('plain', -.15, q.W + .15, lo + 7.1, lo + 7.4, 0, .26, DR, .3, 'flrtu', dens=5) for q in f]; fin(f); roof(c, F, t1 - t0, lo + 7.4, 2.7, .3, .3, 'slate', (.105, .105, .11), hip=((t1 - t0) * .4, (t1 - t0) * .4), fasc=False)
