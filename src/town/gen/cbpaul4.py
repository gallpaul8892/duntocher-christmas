# ================================================= upper Kilbowie Road and the streets behind it: each house as its own photograph shows it (exec'd after cbpaul3.py)
REDB, GRYB, CREM, WHTR, GREW, STNR = (.235, .060, .045), (.17, .175, .185), (.640, .560, .400), (.655, .650, .635), (.50, .53, .56), (.50, .455, .375)
def gbay(c, F, u, w, d, col, base, rc, h=2.95, bh=.75):
    """a canted bay one storey high under its own little hipped roof"""
    W = c.w; P = F.P; k = .55; lo = F.lo; pts = [P(u, 0, 0), P(u + k, 0, d), P(u + w - k, 0, d), P(u + w, 0, 0)]; y = P(0, 0, 0)[1]
    for i in range(3):
        f = Frame(W, pts[i][[0, 2]], pts[i + 1][[0, 2]], y, lo + h, F.mat, col, .4, 8); f.lo = lo; f.zone(0, 0, f.W, lo + bh, F.mat, base); m = .10 if i != 1 else .08; window(c, f, max(.121, m), lo + .95, f.W - 2 * max(.121, m), 1.5, 'win2' if i == 1 else 'win1', 'live', UP); f.finish()
    e = lo + h; top = [P(u + .55, e + .85, 0), P(u + w - .55, e + .85, 0)]; o = lambda q, z, x=0.: np.array([q[0], P(0, e - .04, 0)[1], q[2]]) + F.N * z * S + F.U * x * S; q = [o(pts[0], 0, -.18), o(pts[1], .18, -.05), o(pts[2], .18, .05), o(pts[3], 0, .18)]
    for z in ([q[1], q[2], top[1], top[0]], [q[0], q[1], top[0]], [q[2], q[3], top[1]]): W.poly('slate', z, rc, dirt=.4, dens=7)
    for a, b in zip(q, q[1:]): W.poly('trim', [a - Y * .13 * S, b - Y * .13 * S, b, a], UP, dens=6)
def rchim(c, F, u, m, yr, col, pots=4, along=False, h=1.25):
    """a harled stack through the ridge with a row of pots"""
    chimney(c, F, u, m, yr - .5, h + .5, 1.55 if pots > 2 else .95, .72, 'harl', tuple(.72 * x for x in col), pots, along=along)
def hdoor(c, F, u, v, r, canopy_=False, w=.95):
    door(c, F, u, v, w, 2.05, r.choice([(.58, .575, .56), (.20, .030, .025), (.045, .05, .06), (.10, .05, .03), (.03, .07, .05), (.58, .575, .56)]))
    if canopy_ and c.open(F, u + w / 2, v + 1): canopy(c, F, u - .35, v + 2.3, w + .7, .8, (.16, .075, .055))
def back_(c, B, lo, n, us=('kit', 'bath', 'bed')):
    [window(c, B, B.W * (i + .5) / n - .6, v, 1.2, 1.15, 'win2', us[(i + j) % 3], UP) for i in range(n) for j, v in enumerate((lo + 1.0, lo + 3.6))]; [door(c, B, B.W * (i + 1) / n - .5, lo + .12) for i in range(0, n - 1, 2)]
def paint2(c, f, lo, cols, base, H_):
    """each half in its owner's colour, a painted plinth below"""
    F, Rr, B, Lf = f
    for G in f:
        g = cols[0] if G is Lf else cols[1]
        if G in (F, B): a, b = (cols[0], cols[1]) if G is F else (cols[1], cols[0]); G.zone(0, 0, G.W / 2, H_, G.mat, a); G.zone(G.W / 2, 0, G.W, H_, G.mat, b)
        else: G.zone(0, 0, G.W, H_, G.mat, g)
        G.zone(0, 0, G.W, lo + .48, G.mat, base)
def l_kilw(c):
    """the white and cream roughcast scheme of the twenties on the west side: fours in a block and short terraces under hipped slate roofs, ends stepping forward, a round-headed pend through the middle of the long ones"""
    a0, a1, t0, t1 = bbox(c); L, D_ = a1 - a0, t1 - t0; r = c.r; W = c.w; lo = 1.1; E = 5.45; y = min(q[2] for q in c.b['seg']); i_ = c.b['id']; rc = tuple(c.b.get('rc') or (.075, .075, .078)); rc = tuple(max(.05, min(.30, x)) for x in rc); c.b = dict(c.b, rc=None); cs = [r.choice([WHTR, WHTR, WHTR, CREM, CREM, GREW, STNR] if c.b['street'] in ('Kilbowie Road', 'Briar Drive', 'Whin Street', 'Holly Street', 'Duntocher Road') else [WHTR, WHTR, WHTR, WHTR, CREM, CREM, (.58, .57, .54)]) for _ in range(2)]; cs = [r.choice([CREM, CREM, (.53, .48, .34), (.60, .56, .44)]) for _ in cs] if c.b['street'] in ('Johnston Avenue', 'McDonald Crescent', 'Andrew Drive', 'Canberra Avenue', 'Brisbane Street', 'Myrtle Road') and r.random() < .75 else cs; cs = cs if r.random() < .5 else [cs[0]] * 2; base = (lambda q: REDB if q < .46 else GRYB if q < .78 else tuple(.8 * v for v in cs[0]))(r.random()); c._y = y; tw = c.b['street'] in globals().get('TWING', ()) and r.random() < .42; sl = .66; c.wall = cs[0]
    def rf(f, e, D__, hip, over=.34): F, Rr, B, Lf = f; l0 = roof(c, F, D__, e, D__ / 2 * sl, over, .15, 'slate', rc, hip=hip, vcol=UP, fasc=True); [gutter(c, q, -.3, q.W + .3, l0, over) for q in (B, *([Lf] if hip[0] else []), *([Rr] if hip[1] else []))]
    if L >= 22:
        wp = 7.5 if L > 30 else 7.3; ds = .55; f, _, lo = c.box4(a0 + wp, a1 - wp, t0, t1 - ds, E, 'harl', WHTR, dens=(7, 3, 5, 3), y=y); F, Rr, B, Lf = f; paint2(c, f, lo, cs, base, lo + E); wm = F.W; g = lo + .15; me_ = c.me; c.me = c.b['poly'].buffer(-.68 * S)      # the map draws some of them without the step back
        if L > 30:                                                              # houses either side of the pend
            m = wm / 2; F.holes.append((m - .62, 0, m + .62, lo + 1.75)); F.q('plain', m - .62, 0, m + .62, lo + 1.75, -1.6, (.012, .012, .013), 0, dens=4); [W.poly('plain', z, (.16, .15, .135), dirt=.5, dens=4) for z in ([F.P(m - .62, 0, -1.6), F.P(m - .62, 0, 0), F.P(m - .62, lo + 1.75, 0), F.P(m - .62, lo + 1.75, -1.6)], [F.P(m + .62, 0, 0), F.P(m + .62, 0, -1.6), F.P(m + .62, lo + 1.75, -1.6), F.P(m + .62, lo + 1.75, 0)])]; disc2 and [W.poly('plain', [F.P(m, lo + 1.75, .012), F.P(m + .62 * math.cos(x), lo + 1.75 + .62 * math.sin(x), .012), F.P(m + .62 * math.cos(z), lo + 1.75 + .62 * math.sin(z), .012)], (.012, .012, .013), None, 0, dens=4) for x, z in zip(np.linspace(0, math.pi, 9), np.linspace(0, math.pi, 9)[1:])]
            for s_ in (-1, 1):
                X = lambda x, w=0: m + x if s_ > 0 else m - x - w
                hdoor(c, F, X(1.5, .95), g, r); window(c, F, X(3.0, 1.7), lo + .98, 1.7, 1.4, 'win3', 'live', UP); hdoor(c, F, X(wm / 2 - 1.3, .95), g, r); [window(c, F, X(x, 1.35), lo + 3.55, 1.35, 1.25, 'win2', 'bed', UP) for x in (1.3, 3.3, wm / 2 - 2.6) if x + 1.35 < wm / 2]; wm / 2 > 7.4 and window(c, F, X(wm / 2 - 3.1, 1.5), lo + .98, 1.5, 1.4, 'win2', 'live', UP)
        else:
            for s_ in (-1, 1):
                X = lambda x, w=0: wm / 2 + x if s_ > 0 else wm / 2 - x - w
                hdoor(c, F, X(.5, .95), g, r); window(c, F, X(2.1, 1.7), lo + .98, 1.7, 1.4, 'win3', 'live', UP); window(c, F, X(2.2, 1.5), lo + 3.55, 1.5, 1.25, 'win2', 'bed', UP); window(c, F, X(.45, .8), lo + 3.7, .8, 1.05, 'win1', 'bath', UP)
        back_(c, B, lo, max(3, round(wm / 3.2))); c.me = me_; fin(f); full = c.box4(a0, a1, t0, t1 - ds, E, 'harl', WHTR, dens=(2, 2, 2, 2), y=y)[0]; rf(full, lo + E, D_ - ds, ((D_ - ds) / 2,) * 2)
        for k_, (p, q) in enumerate(((a0, a0 + wp), (a1 - wp, a1))):
            col = cs[k_]; f2, _, lo = c.box4(p, q, t0, t1, E, 'harl', col, dens=(7, 6, 5, 6), y=y); c.wall = col; F2, R2, B2, L2 = f2; out = L2 if k_ == 0 else R2
            for G in f2: G.zone(0, 0, G.W, lo + .48, 'harl', base)
            for x in (.27, .74): window(c, F2, F2.W * x - .75, lo + .98, 1.5, 1.4, 'win2', 'live', UP); window(c, F2, F2.W * x - .7, lo + 3.55, 1.4, 1.25, 'win2', 'bed', UP)
            hdoor(c, out, out.W * (.42 if k_ else .5), g, r, r.random() < .4); window(c, out, out.W * .2, lo + 3.6, .8, 1.05, 'win1', 'bath', UP); window(c, out, out.W * .72, lo + 3.55, 1.2, 1.2, 'win2', 'bed', UP); window(c, out, out.W * .74, lo + 1.0, 1.1, 1.2, 'win2', 'kit', UP); back_(c, B2, lo, 2); fin(f2)
            rs = wp / 2 * sl; l0 = roof(c, L2, wp, lo + E - .015, rs, .34, .15, 'slate', rc, hip=(wp / 2, wp / 2), vcol=UP, fasc=False); gutter(c, F2, -.3, F2.W + .3, l0, .34)
        yr = lo + E + (D_ - ds) / 2 * sl; [rchim(c, full[0], u, -(D_ - ds) / 2, yr, cs[int(u > L / 2)]) for u in ((D_ / 2 + .9, L / 2 - 3.4, L / 2 + 3.4, L - D_ / 2 - .9) if L > 30 else (D_ / 2 + .7, L / 2, L - D_ / 2 - .7))]
    else:
        f, _, lo = c.box4(a0, a1, t0, t1, E, 'harl', WHTR, dens=(8, 6, 5, 6), y=y); F, Rr, B, Lf = f; g = lo + .15; paint2(c, f, lo, cs, base, lo + E); m = L / 2
        for s_ in (-1, 1):
            X = lambda x, w=0: m + x if s_ > 0 else m - x - w
            if L > 18: window(c, F, X(m * .17, 1.7), lo + .98, 1.7, 1.4, 'win3', 'live', UP); hdoor(c, F, X(m * .44, .95), g, r); window(c, F, X(m * .67, 1.5), lo + .98, 1.5, 1.4, 'win2', 'live', UP); window(c, F, X(m * .19, 1.4), lo + 3.55, 1.4, 1.25, 'win2', 'bed', UP); window(c, F, X(m * .68, 1.4), lo + 3.55, 1.4, 1.25, 'win2', 'bed', UP); G = Lf if s_ < 0 else Rr; hdoor(c, G, G.W * .46, g, r, r.random() < .4)
            else: window(c, F, X(m * .16, 1.8), lo + .98, 1.8, 1.4, 'win3', 'live', UP); hdoor(c, F, X(m * .66, .95), g, r, r.random() < .7); [window(c, F, X(m * x, w_), lo + 3.55, w_, 1.25, 'win2', 'bed', UP) for x, w_ in ((.16, 1.4), (.64, 1.2))]; G = Lf if s_ < 0 else Rr
            window(c, G, G.W * .2, lo + 3.6, .8, 1.05, 'win1', 'bath', UP); window(c, G, G.W * .7, lo + 3.55, 1.2, 1.2, 'win2', 'bed', UP)
        if tw: [twing(c, s_, m, f, lo, E, t1, cs[int(s_ > 0)], base, rc, a0) for s_ in (-1, 1)]
        back_(c, B, lo, max(3, round(L / 3.6))); fin(f); h_ = min(D_, L) / 2; rf(f, lo + E, D_, (h_ * .98, h_ * .98)); yr = lo + E + D_ / 2 * sl; [rchim(c, F, u, -D_ / 2, yr, cs[int(u > m)]) for u in ((m - 4.3, m + 4.3) if L > 18 else (m,))]
    return c
def l_kile(c):
    """the east side at Williamson Street: cream semis and a terrace with steep gables to the road, canted bays and red or grey painted plinths. KILE gives each half from the left, seen from the road: g a gable, e plain eaves with a bay, p plain"""
    o = KILE[c.b['id']]; o.get('face') and reface(c, o['face']); a0, a1, t0, t1 = bbox(c); L, D_ = a1 - a0, t1 - t0; r = c.r; W = c.w; E = 5.4; y = min(q[2] for q in c.b['seg']); rc = o.get('rc') or tuple(max(.06, min(.14, x)) for x in (c.b.get('rc') or (.08, .08, .08))); c.b = dict(c.b, rc=None); n = len(o['u']); w = L / n; sl = .72; F0 = None
    for i, (k, col, base) in enumerate(o['u']):
        f, _, lo = c.box4(a0 + i * w, a0 + (i + 1) * w, t0, t1, E, 'harl', col, dens=(8, 6, 5, 6), y=y); F, Rr, B, Lf = f; c.wall = col; c.splits.append((a0 + i * w, a0 + (i + 1) * w)); g = lo + .15; outer = Lf if i == 0 else Rr if i == n - 1 else None; X = lambda u, ww=0: u if i < n / 2 else w - u - ww      # u from the outer end of the row
        for G in f: G.zone(0, 0, G.W, lo + .62, 'harl', base)
        if k in 'ge':
            b0 = w * (.34 if k == 'g' else .52); bw = 2.7
            if o.get('nobay') and k == 'g': window(c, F, X(b0, 2.0), lo + .95, 2.0, 1.45, 'win3', 'live', UP)
            else: gbay(c, F, X(b0, bw), bw, .75, col, base, (.085, .075, .068))
            window(c, F, X(b0 + .5, 1.7), lo + 3.5, 1.7, 1.3, 'win3' if k == 'g' else 'win2', 'bed', UP); window(c, F, X(.75, 1.3), lo + .98, 1.3, 1.35, 'win2', 'live', UP); k == 'g' and window(c, F, X(.8, 1.1), lo + 3.55, 1.1, 1.2, 'win2', 'bed', UP)
        else: window(c, F, X(w * .16, 1.9), lo + .95, 1.9, 1.45, 'win3', 'live', UP); u = X(w * .60, 1.0); hdoor(c, F, u, g, r); [F.box('plain', u + a, u + b, v0, v1, 0, .14, (.40, .43, .47), .4, 'flrtu', dens=6) for a, b, v0, v1 in ((-.28, 0, g - .1, g + 2.15), (1., 1.28, g - .1, g + 2.15), (-.28, 1.28, g + 2.15, g + 2.5))]; [window(c, F, X(w * x, 1.35), lo + 3.55, 1.35, 1.25, 'win2', 'bed', UP) for x in (.18, .62)]
        if outer is not None: hdoor(c, outer, outer.W * (.5 if i == 0 else .40), g, r); window(c, outer, outer.W * .22, lo + 3.55, .9, 1.1, 'win1', 'bath', UP); window(c, outer, outer.W * .68, lo + 3.55, .9, 1.1, 'win1', 'bed', UP)
        back_(c, B, lo, 2); fin(f)
        if outer is not None: gable(c, outer, D_ / 2 * sl)
        if n == 1: gable(c, Rr, D_ / 2 * sl)                                   # a house on its own has two ends
        if k == 'g':                                                            # the gable itself, standing a hand's breadth forward
            ga, gb = sorted((X(w * .24), X(w * .99))); gw = gb - ga; rs = gw / 2 * 1.02; G = Frame(W, F.P(ga, 0, .03)[[0, 2]], F.P(gb, 0, .03)[[0, 2]], F.P(0, 0, 0)[1], lo + E, 'harl', col, .4, 7); G.lo = lo; W.poly('harl', [G.P(0, lo + E - .3, 0), G.P(gw, lo + E - .3, 0), G.P(gw, lo + E, 0), G.P(gw / 2, lo + E + rs, 0), G.P(0, lo + E, 0)], col, None, .4, dens=7); back = rs / sl + .3; ym = lo + E
            for s_ in (0, 1): u0 = 0 - .16 if s_ == 0 else gw + .16; z = [G.P(u0, ym - .16 * 1.02, .12), G.P(gw / 2, ym + rs, .12), G.P(gw / 2, ym + rs, -back), G.P(u0, ym - .16 * 1.02, .02 - .1)]; nv = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); W.poly('slate', z if nv[1] > 0 else z[::-1], rc, dirt=.5, dens=6); q = [G.P(u0, ym - .16 * 1.02 - .15, .13), G.P(gw / 2, ym + rs - .15, .13), G.P(gw / 2, ym + rs + .02, .13), G.P(u0, ym - .16 * 1.02 + .02, .13)]; W.poly('trim', q, UP, dirt=.2, dens=5, two=True)
        k != 'g' and pipe(c, F, X(.15), lo, lo + E - .1)
    full = c.box4(a0, a1, t0, t1, E, 'harl', CREM, dens=(2, 2, 2, 2), y=y)[0]; l0 = roof(c, full[0], D_, lo + E, D_ / 2 * sl, .30, .14, 'slate', rc, vcol=UP, fasc=True); gutter(c, full[2], 0, L, l0, .30); yr = lo + E + D_ / 2 * sl
    for u in o['ch']: rchim(c, full[0], L * u if 0 < u < 1 else (.5 if u <= 0 else L - .5), -D_ / 2, yr, o['u'][min(n - 1, int(u * n * .999))][1], 3)
    return c
KILE = {1368102459: dict(u=[('g', WHTR, GRYB), ('p', WHTR, GRYB), ('p', WHTR, GRYB), ('g', CREM, GRYB)], ch=(.25, .5, .75), nobay=0), 1368102461: dict(u=[('e', CREM, REDB), ('e', CREM, REDB)], ch=(.5,)), 1368102460: dict(u=[('e', CREM, REDB), ('g', CREM, REDB)], ch=(.5,), nobay=1), 1368102471: dict(u=[('e', CREM, (.20, .085, .06)), ('e', CREM, (.20, .085, .06))], ch=(0., .5), face=(.2, .98)), 1385087945: dict(u=[('g', STNR, STNR)], ch=(1.,)), 1385087946: dict(u=[('e', STNR, STNR)], ch=(0.,))}
for _i in KILE: LANDM[_i] = l_kile
KILW = [b['id'] for b in bld.BLD if b['kind'] in ('cpark', 'cjan') and (1368102095 <= b['id'] <= 1368102144 or 1368102428 <= b['id'] <= 1368102446) and 7.4 < b['W'] / S < 12.5 and b['L'] / S > 11.5 and b['poly'].area / (b['L'] * b['W']) > .80]
for _i in KILW: LANDM[_i] = l_kilw
