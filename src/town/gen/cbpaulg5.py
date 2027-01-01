# ================================================= Dalmuir Square: red and buff block paving, lawns under trees behind hoops, the red steel shelter with its clock (exec'd after cbpaulg4.py)
ovs = lambda *q: [(-640 + .0929 * a, 915 + .0928 * b) for a, b in q]
DSQ = Polygon([(-577.8, 944.2), (-587.3, 959.2), (-595.2, 954.5), (-598.8, 961.7), (-577.5, 982.6), (-555.7, 1004), (-546.3, 992.7), (-546.3, 988.3), (-540.7, 978.3), (-534.5, 976.3), (-535.3, 969.3), (-541.8, 965.6), (-544.3, 969.4), (-552.5, 964.4), (-553.5, 966.5), (-576.5, 952.3), (-572.8, 946.6)]).buffer(0)
DLAWN = [Polygon(ovs((505, 455), (590, 440), (700, 395), (872, 512), (835, 590), (750, 560), (640, 500), (560, 470))).buffer(-.2), Polygon(ovs((500, 480), (560, 490), (640, 525), (745, 585), (825, 618), (782, 668), (700, 640), (600, 580), (520, 530))).buffer(-.2)]; DPL = Polygon(ovs((885, 640), (945, 650), (935, 722), (885, 715)))
DCL = np.array([-567.15, 982.0]); DLEG = [np.array(p) for p in ((-570.1, 983.0), (-565.9, 976.6), (-565.3, 986.6))]; DKR = (.24, .105, .078); DKB = (.30, .235, .175); RDS = (.46, .030, .026)
def dalpre(s):
    cut = lambda g: g.buffer(0).difference(unary_union([P['ROAD'], P['WALK']])).difference(P['BL']); s.clear.append(DSQ.buffer(-.1)); s.surf.append(('slab', cut(DSQ), (.285, .215, .165), -.6))
    [s.surf.append(('grass', cut(g), (.088, .125, .040), -2)) for g in DLAWN]; s.surf.append(('bed' if 0 else 'grass', cut(DPL), (.050, .080, .028), -3)); c = np.array(DPL.centroid.coords[0]); q = lambda r: Polygon([tuple(c + np.array([.86, .51]) * a * r + np.array([-.51, .86]) * b * r) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for r0, r1, col in ((9.6, 10.5, DKR), (7.0, 7.9, DKR), (4.4, 5.3, DKR)): s.surf.append(('mono', cut(q(r1).difference(q(r0))).intersection(DSQ.buffer(-.3)), col, -1.5))
    u = np.array([-.716, -.698]); n = np.array([-.698, .716]); a = np.array([-556.5, 1001.2])                    # darker bands of blocks across the pavement side
    for k in range(9): p = a + u * (4.2 + k * 5.2); s.surf.append(('mono', cut(LineString([tuple(p - n * 1.5), tuple(p - n * 5.5)]).buffer(.45, cap_style=2)).intersection(DSQ), DKR, -1.2))
def tube(s, pts, r, col, k=8):
    for a, b in zip(pts, pts[1:]): s.w.cyl('trim', tuple(a), tuple(b), r, r, col, k, dens=5)
def arch8(s, p, q, y, h, r, rise=None):
    """a hoop of round tube between two feet"""
    p, q = np.array(p), np.array(q); rise = rise or np.linalg.norm(q - p) / 2; m = (p + q) / 2; d = (q - p) / 2; pts = [(p[0], y - .1, p[1]), (p[0], y + h - rise, p[1])] + [(m[0] - d[0] * math.cos(t), y + h - rise + rise * math.sin(t), m[1] - d[1] * math.cos(t)) for t in np.linspace(.2, math.pi - .2, 8)] + [(q[0], y + h - rise, q[1]), (q[0], y - .1, q[1])]; tube(s, pts, r, RDS)
def shelter(s):
    """three red tubes bent over to hold a dark ribbed roof, a clock in a hoop on top, low hoops and concrete seats inside"""
    if not s.inside(*DCL): return
    W = s.w; y = float(np.mean([s.gy(*p) for p in DLEG])); R = .125 * S; top = np.array([DCL[0], y + 5.35 * S, DCL[1]]); yc = lambda p, v: np.array([p[0], y + v * S, p[1]]); RF = (.055, .062, .068); E = []
    for p in DLEG:
        d = DCL - p; f = lambda t: p + d * t; pts = [yc(p, -.15), yc(p, 3.3), yc(f(.02), 3.75), yc(f(.07), 4.02), yc(f(.15), 4.2), yc(f(.5), 4.75), yc(f(1), 5.35)]; tube(s, pts, R, RDS, 10); E.append(p + d * .06); W.solids.append([[float(p[0] + a), float(p[1] + b)] for a, b in ((-.16, -.16), (.16, -.16), (.16, .16), (-.16, .16))])
    for i in range(3):                                                         # the roof, one ribbed slope to each side
        a, b = E[i], E[(i + 1) % 3]; A, B = yc(a, 3.55), yc(b, 3.55); T = yc(DCL, 4.85); z = [A, B, T]; nz = np.cross(z[1] - z[0], z[2] - z[0]); W.poly('metal', z if nz[1] > 0 else z[::-1], RF, dirt=.3, dens=7); W.poly('metal', (z[::-1] if nz[1] > 0 else z), (.16, .045, .035), dirt=.3, dens=5); m = (A + B) / 2; n_ = 15
        for k in range(1, n_): t = k / n_; e0 = A + (B - A) * t; f_ = 1 - abs(t - .5) * 2; e1 = e0 + (T - m) * f_; e1 = e1 if f_ < 1 else T; W.cyl('metal', tuple(e0 + Y * .02), tuple(e1 + Y * .02), .028 * S, .028 * S, tuple(1.3 * v for v in RF), 4, dens=3)
        W.cyl('trim', tuple(A - Y * .03), tuple(B - Y * .03), .07 * S, .07 * S, RDS, 7, dens=4); u = (b - a) / np.linalg.norm(b - a); w = np.linalg.norm(b - a) / S
        nn = np.array([u[1], -u[0]]); nn = nn if nn @ (m[[0, 2]] - DCL) > 0 else -nn
        if nn @ np.array([-.70, .71]) > .5:                                    # the name, along the side to the road
            F = Frame(W, a + nn * .1, b + nn * .1, y, .01, 'trim', (.5, .5, .5)); F = F if F.N[[0, 2]] @ nn > 0 else Frame(W, b + nn * .1, a + nn * .1, y, .01, 'trim', (.5, .5, .5)); g = glyphs('DALMUIR SQUARE', 'Liberation Sans', 100, 0, 0); gx0, _, gx1, _ = g.bounds; k = min(.95, w * .74 / (gx1 - gx0)); letters(None if 0 else type('c', (), dict(w=W))(), F, 'DALMUIR SQUARE', 'Liberation Sans', w / 2 - (gx1 - gx0) * k / 2, 3.78, k, 0, (.42, .44, .45), thick=.05)
    c = top; u0 = np.array([.70, -.71]); v0 = np.array([.71, .70])
    for d in (u0, v0): arch8(s, DCL - d * .62 * S, DCL + d * .62 * S, c[1] - .25 * S, 2.2 * S, .085 * S, .62 * S)
    a_ = .44 * S; y0, y1 = c[1] + .45 * S, c[1] + 1.33 * S
    for d, e in ((u0, v0), (-u0, v0), (v0, u0), (-v0, u0)): p, q = DCL + d * a_ - e * a_, DCL + d * a_ + e * a_; F = Frame(W, p, q, y0, 1, 'trim', (.60, .60, .57)); F = F if F.N[[0, 2]] @ d > 0 else Frame(W, q, p, y0, 1, 'trim', (.60, .60, .57)); F.box('trim', 0, .88, 0, .88, -.05, 0, (.03, .03, .033), .2, 'flrtub', dens=6); DK_ = (.03, .03, .033); ring(type('c', (), dict(w=W))(), F, .44, .44, 0, .36, .012, 'trim', (.62, .62, .60), 20); F.box('trim', .425, .455, .44, .72, .016, .024, DK_, 0, 'f', dens=6); F.box('trim', .44, .64, .425, .455, .016, .024, DK_, 0, 'f', dens=6); [F.box('trim', .44 + .31 * math.sin(t) - .012, .44 + .31 * math.sin(t) + .012, .44 + .31 * math.cos(t) - .03, .44 + .31 * math.cos(t) + .03, .016, .022, DK_, 0, 'f', dens=5) for t in np.linspace(0, 2 * math.pi, 13)[:-1]]
    for i in range(3):                                                         # inside: a low hoop and a run of seating toward each leg
        d = (DLEG[i] - DCL) / np.linalg.norm(DLEG[i] - DCL); n = np.array([-d[1], d[0]]); p = DCL + d * 2.5 * S; arch8(s, p - n * .75 * S, p + n * .75 * S, y, 2.55 * S, .075 * S, .75 * S); q = DCL - d * 2.3 * S; F = Frame(W, q - n * 1.6 * S, q + n * 1.6 * S, y, .01, 'plain', (.36, .35, .33)); [F.box('plain', a, b, 0, v, -.55, 0, (.36, .35, .33), .6, 'flrtb', dens=6) for a, b, v in ((0, 3.2, .46), (1.2, 2.0, .72))]; W.solids.append([[float(z[0]), float(z[2])] for z in (F.P(0, 0, 0), F.P(3.2, 0, 0), F.P(3.2, 0, -.55), F.P(0, 0, -.55))])
def dalthings(s):
    rr = random.Random(17); shelter(s)
    for g in DLAWN: c = list(g.simplify(.3).exterior.coords); [s.panels('hoop' if 'hoop' in globals().get('PARTS_', ()) else 'guard', [np.array(p), np.array(q)], .48, 2., (.20, .21, .22)) for p, q in zip(c, c[1:])] if 0 else [lowrail(s, np.array(p), np.array(q)) for p, q in zip(c, c[1:])]
    for a, b, h in ((560, 455, 8.5), (640, 440, 9), (720, 430, 8.6), (790, 480, 8.2), (600, 540, 8.8), (680, 590, 9.2), (545, 500, 8), (745, 620, 7.8), (775, 530, 8.8)): p = ovs((a, b))[0]; s.free_tree(tuple(p), (0, 1, 0, 2)[int(a) % 4], h)
    for a, b, h in ((950, 620, 5.2), (1000, 690, 5.6), (1000, 600, 4.8), (1060, 640, 5.5), (850, 800, 5.2), (905, 850, 5.0)): p = ovs((a, b))[0]; s.free_tree(tuple(p), 6, h)
    c = np.array(DPL.centroid.coords[0]); W = s.w
    for i in range(26): p = c + np.array([rr.uniform(-2.4, 2.4), rr.uniform(-3.2, 3.2)]); DPL.contains(Point(p)) and s.inside(*p) and s.bush.append((i % 2, float(p[0]), float(p[1]), rr.uniform(.45, .8)))
    p = c + np.array([2.6, .3])
    if s.inside(*p): y = s.gy(*p); W.cyl('plain', (p[0], y - .05, p[1]), (p[0], y + 1.1 * S, p[1]), 1.1 * S, 1.0 * S, (.44, .43, .41), 4, dens=5, cap=True); W.solids.append([[float(p[0] + a), float(p[1] + b)] for a, b in ((-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7))])
    for a, b in ((838, 655), (905, 745), (1005, 745), (735, 700)): p = np.array(ovs((a, b))[0]); s.inside(*p) and s.w.put('bench', (p[0], s.gy(*p), p[1]), np.array([.86, .51]), S, S, n=0.)
    # the rail at the kerb, broken for the crossing and the bus shelter, and the one across the road by the flats
    r = next(q for q in ROADS if q['id'] == 199915173); sd = 1 if off(r['line'], 180)[2] @ np.array([.7, -.7]) > 0 else -1
    for d0, d1, sg in ((119, 152, sd), (160, 200, sd), (86, 109, sd), (214, 240, sd)): s.panels('guard', [okp(r, d, sg * (kerbo(r, d, sg) / S + .32))[0] for d in np.linspace(d0, d1, max(2, int((d1 - d0) / 6) + 1))], 1.1, 2.)
def lowrail(s, a, b):
    """one knee-high tube on short posts"""
    L = np.linalg.norm(b - a)
    if L < .4: return
    n = max(1, round(L / 2.0)); C = (.19, .20, .21)
    for i in range(n):
        p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; m = (p + q) / 2
        if s.inside(*m): yp, yq = s.gy(*p), s.gy(*q); s.w.cyl('metal', (p[0], yp + .47 * S, p[1]), (q[0], yq + .47 * S, q[1]), .035 * S, .035 * S, C, 6, dens=3); s.w.cyl('metal', (p[0], yp - .03, p[1]), (p[0], yp + .47 * S, p[1]), .03 * S, .03 * S, C, 5, dens=3)
_pg5 = playgrounds
def playgrounds(s):
    """the play park on the corner is grass and trees with a few things to climb on, not a red yard"""
    global PLAYG; k = PLAYG; PLAYG = [g for g in k if g.centroid.distance(Point(-543.5, 1002)) > 6]; _pg5(s); PLAYG = k
DPK = Polygon([(-546.1, 992.7), (-553.7, 1001.9), (-541.1, 1013.4), (-527.3, 1026.2), (-518.4, 1009.2), (-533.1, 1000.4)])
def dalpark(s):
    rr = random.Random(23); c = list(DPK.buffer(-.7).exterior.coords)
    for p, q in zip(c, c[1:]):
        p, q = np.array(p), np.array(q); L = np.linalg.norm(q - p); L > 1.5 and s.hedge([p, q], 1.25, rr)
    for x, z, h in ((-547, 999, 7), (-541, 1007, 7.6), (-534, 1013, 8.2), (-527, 1019, 8), (-523, 1010, 7.4), (-530, 1004, 6.8), (-538, 1000, 6.4), (-531, 1011, 7)): s.free_tree((x, z), (6, 0, 6, 2)[int(-x) % 4], h)
    for nm, p in (('swing', (-541.5, 1002.5)), ('slide', (-536.0, 1006.0))): s.inside(*p) and s.thing(nm, np.array(p), np.array([.86, .51]))
_pre5, _things5 = paulpre, paulthings
def paulpre(s): _pre5(s); DSQ.intersects(s.big) and dalpre(s); DPK.intersects(s.big) and s.surf.append(('grass', DPK.difference(unary_union([P['ROAD'], P['WALK']])), (.082, .115, .038), -1))
def paulthings(s): _things5(s); DSQ.buffer(20).intersects(s.big) and dalthings(s); DPK.intersects(s.big) and dalpark(s)

DWST = Polygon([(-540, 1041), (-506, 1069), (-514, 1074), (-530, 1078), (-545, 1052)])
def dalwaste(s):
    """the overgrown plot across from the shops: an iron fence on a low kerb, a hedge gone wild, birches and one tall conifer"""
    r = next(q for q in ROADS if q['id'] == 199915173); sd = 1 if off(r['line'], 105)[2] @ np.array([-.6, .8]) > 0 else -1; rr = random.Random(31); ds = np.linspace(70, 120, 9); K = lambda d, o: okp(r, d, sd * (kerbo(r, d, sd) / S + o))[0]; BK = (.045, .046, .048)
    s.panels('rail', [K(d, 3.3) for d in ds], 1.15, 2., BK); s.hedge([K(107, 4.3), K(120, 4.3)], 1.5, rr)
    for d, o, k, h in ((72, 7, 6, 7), (75, 10, 2, 8.5), (78, 6.5, 6, 7.5), (81, 9, 2, 9), (84, 7, 6, 8), (88, 6, 6, 6.5), (91, 8.5, 2, 9), (95, 6.2, 5, 9.5), (99, 8, 6, 8), (102, 11, 2, 9), (105, 7, 6, 7.4), (108, 10, 2, 8.5), (111, 7.5, 6, 8.2), (114, 11, 6, 9), (117, 7.5, 2, 7.8), (97, 14, 2, 9), (104, 16, 6, 8), (110, 17, 2, 9), (90, 14, 6, 8)): s.free_tree(tuple(K(d, o)), k, h)
    for i in range(62): p = K(rr.uniform(71, 120), 4.6 + 13 * rr.random() ** 1.6); s.inside(*p) and s.bush.append((i % 2, float(p[0]), float(p[1]), rr.uniform(.9, 1.7)))
    p, u, n = okp(r, 108, sd * (kerbo(r, 108, sd) / S + 2.9)); q = Frame(s.w, p - u * .4, p + u * .4, s.gy(*p), .01, 'trim', (.33, .35, .34)) if s.inside(*p) else None
    if q: q.box('trim', 0, 1.1, 0, 1.25, -.2, .2, (.33, .35, .34), .5, 'fblrt', dens=7); q.box('trim', -.03, 1.13, 1.25, 1.3, -.24, .24, (.36, .38, .37), .3, 'fblrt', dens=6); s.w.solids.append([[float(z[0]), float(z[2])] for z in (q.P(0, 0, -.2), q.P(1.1, 0, -.2), q.P(1.1, 0, .2), q.P(0, 0, .2))])
_things6 = paulthings
def paulthings(s): _things6(s); DWST.buffer(12).intersects(s.big) and dalwaste(s)

def thicket(s, g, seed, gap=3.6, h=(7, 10.5), kinds=(0, 2, 6, 2, 0), low=.5, clear=None):
    """a self-sown wood: trees at least a few metres apart with scrub between them, kept off anything built"""
    if not g.intersects(s.big): return
    rr = random.Random(seed); x0, z0, x1, z1 = g.bounds; got = []
    for i in range(int(g.area * 1.2)):
        p = np.array([rr.uniform(x0, x1), rr.uniform(z0, z1)]); k, hh, b = rr.choice(kinds), rr.uniform(*h), rr.random()
        if not g.contains(Point(*p)) or any(abs(p - q).max() < gap * S and np.linalg.norm(p - q) < gap * S for q in got): continue
        got.append(p); s.free_tree(tuple(p), k, hh)
        for j in range(3):
            e = p + np.array([rr.uniform(-1.8, 1.8), rr.uniform(-1.8, 1.8)])
            if b < low + .3 and g.contains(Point(*e)) and s.inside(*e): s.bush.append((j % 2, float(e[0]), float(e[1]), rr.uniform(.9, 1.6)))
WOODS8 = ((Polygon([(-538.4, 1047), (-523, 1060), (-516.5, 1074.7), (-521.7, 1100), (-541, 1103), (-551, 1091.5)]), 41), (Polygon([(-684.7, 1044), (-640, 1059.5), (-604, 1074.5), (-561, 1091), (-563, 1096), (-606, 1081), (-642, 1066), (-685, 1050)]), 42), (Polygon([(338, 1214), (347, 1205), (371, 1213), (376, 1222.5), (360, 1226)]), 43), (Polygon([(381, 1230), (397, 1228), (404, 1228), (433.5, 1235.6), (433, 1241), (410, 1239), (391, 1234)]), 44))
MPARK = Polygon([(407, 1218), (433.5, 1223.6), (432.8, 1232.9), (407, 1226.3)])
_pre7, _things7 = paulpre, paulthings
def paulpre(s):
    _pre7(s)
    if MPARK.intersects(s.big): s.surf.append(('tar', MPARK.buffer(0).difference(unary_union([P['ROAD'], P['WALK']])), (.125, .125, .13), -2)); s.surf.append(('grass', Polygon([(394.6, 1214.5), (406.6, 1217.8), (406.6, 1224), (395, 1219)]).difference(unary_union([P['ROAD'], P['WALK']])), (.090, .130, .042), -1))
def paulthings(s):
    _things7(s); [thicket(s, g, sd) for g, sd in WOODS8]
    if MPARK.buffer(20).intersects(s.big):
        BK = (.045, .046, .048); s.panels('rail', [np.array(p) for p in ((382.6, 1210.1), (391.8, 1212.75))], 1.05, 2., BK); s.panels('rail', [np.array(p) for p in ((392.3, 1212.9), (407, 1216.9))], 1.05, 2., BK); s.panels('pal' if 0 else 'rail', [np.array(p) for p in ((407, 1217.2), (433.2, 1222.9))], 1.3, 2., (.30, .31, .32))
