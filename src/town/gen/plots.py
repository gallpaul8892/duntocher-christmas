"""Gardens: where each one runs, its path and drive, what stands round it, and what is in it."""
from homes import *
from shapely import contains_xy, segmentize, set_precision
G = ground_polys(); ROADP, PAVEP, PATHP, TRAILP = (G[k] for k in ('ROAD', 'PAVE', 'PATH', 'TRAIL')); HARD = cached('hard2', lambda: (lambda h: h.union(unary_union([DECKF['P'], DECKF['H']])) if DECKF else h)(cached('hard', lambda: unary_union([ROADP, PAVEP, PATHP])).difference(MEDP)))
HARD = HARD.union(unary_union([KADD, WIDW]).difference(P['BL']))
PAVEP = PAVEP.difference(unary_union([m.buffer(-.30) for k, (m, l) in enumerate(MEDIANS) if k != 4] or [Polygon()]))      # grass, not slabs, down the middle of the dual carriageways
from shapely.prepared import prep
HP, RP = prep(HARD), prep(ROADP); BURNP = unary_union([LineString(q).buffer(b * .75 + 2.4) for q, w, b, n in hgt.BURNS]) if hgt.BURNS else Polygon()
WOOD = NAT['wood'].buffer(0); PITCH = unary_union([p for p, s in NAT['pitch']] + NAT['play']).buffer(0)
FLAT = ('flats3', 'bryson', 'turq', 'old4', 'craigpark', 'turn', 'white90', 'agflat', 'cflat', 'cmod', 'ctene')
HOUSEK = ('c30', 'terr60', 'semi70', 'brick90', 'bung60', 'villa', 'old', 'agrow', 'lowrow', 'mrow', 'dterr', 'cpark', 'cpost', 'cbrown', 'csteel', 'cnewb', 'cbuff', 'cred', 'cmcg', 'cvilla', 'cstone', 'cbung', 'cjan')
_near = lambda g, r: [bld.BLD[i] for i in BT.query(g.buffer(r))]
SCHP = Polygon([(-76.9, -132.5), (-72.0, -119.5), (-84.7, -114.8), (-86.1, -117.6), (-96.9, -117.8), (-88.7, -97.0), (-86.4, -83.0), (-92.0, -82.9), (-98.2, -67.3), (-98.5, -51.4), (-89.0, -43.4), (-84.8, -44.2), (-63.2, -49.3), (-56.3, -28.6), (-20.2, -44.8), (-48.8, -130.9)])
CHUP = Polygon([(-41, -131), (-6, -124.5), (21, -118), (24, -108), (31, -86), (15, -78), (-3, -70), (-6, -68.5), (-14, -48), (-25, -78)])
AGG = Polygon([(-219.8, 19.4), (-205.3, 17.6), (-195, 16.6), (-183, 15.2), (-181.5, 25.4), (-179.6, 27), (-179.4, 14.8), (-184, 13.6), (-190, 13.2), (-197, 12.3), (-201.6, 8.8), (-203.9, 5.6), (-207.5, 1.2), (-210, -.6), (-216, 3), (-221, 9.8)])      # round the flats at Antonine Gate
SHG = Polygon([shq(*p) for p in ((-9.5, 3.2), (15.2, 6.2), (15.3, -14), (12.6, -12.6), (-7.5, -12.6), (-10.5, -6))])      # and the corner shop
COURTS = unary_union([Polygon(q).buffer(.25) for q in gmap.BAYS] + [Polygon(q) for _, _, q in gmap.YARD if _ != 'chips'] + [Polygon(gmap.MUGA).buffer(.6), Polygon(gmap.TOTS).buffer(.4)])      # parking bays and yards: nobody's garden
PRIV = unary_union([SCHP, CHUP, AGG, SHG, CARP, COURTS]).buffer(.15)                                   # the school's and the church's own ground
NOKERB = sbox(-221.2, 18.4, -219.6, 31.4).union(Polygon([(-41.5, -79), (-34, -77), (-30, -76.5), (-21.6, -53.4), (-22.0, -46.6), (-45, -43), (-56, -44), (-48, -56)]))
def half(p, n, far=60):
    """everything on the near side of the line through p with outward normal n"""
    t = np.array([-n[1], n[0]]); a, b = p + t * far, p - t * far; return Polygon([a, b, b - n * far, a - n * far])
def plot_of(b):
    d = b['d']; U = np.array([d[1], -d[0]]); q = np.array(b['poly'].exterior.coords)[:-1] - b['cen']; s, t = q @ U, q @ d; s0, s1, t0, t1 = s.min(), s.max(), t.min(), t.max(); f = b['kind'] in FLAT; m, fr, bk = (3.4, 13, 10.5) if not f else (3., 12, 11); P_ = lambda a, c: b['cen'] + U * a + d * c
    pg = Polygon([P_(s0 - m, t0 - bk), P_(s1 + m, t0 - bk), P_(s1 + m, t1 + fr), P_(s0 - m, t1 + fr)])
    for o in _near(pg, 0):
        if o is b or o['kind'] == 'shed': continue
        a, c = nearest_points(b['poly'], o['poly']); a, c = np.array(a.coords[0]), np.array(c.coords[0]); g = np.linalg.norm(c - a)
        if g > .22: n = (c - a) / g; p = (a + c) / 2
        else: k = (np.array(o['poly'].centroid.coords[0]) - b['cen']); e = k @ U; h = k @ d; n, p = (U * np.sign(e), a) if abs(e) * (t1 - t0) > abs(h) * (s1 - s0) else (d * np.sign(h), a)
        pg = pg.intersection(half(p, n))
    pg = pg.difference(HARD).difference(b['poly'].buffer(.02)).difference(BURNP).difference(PITCH)
    for g in (TRAILP, PRIV): pg = pg.difference(g)
    if not pg.is_empty and WOOD.intersects(pg): pg = pg.difference(WOOD.buffer(-1.0))
    gs = [g for g in (pg.geoms if hasattr(pg, 'geoms') else [pg]) if g.geom_type == 'Polygon' and g.area > 1.2 and g.distance(b['poly']) < .3]
    return dict(U=U, d=d, s=(s0, s1), t=(t0, t1), poly=unary_union(gs) if gs else None, P=P_)
def strip_(pl, s0, s1, t0, t1): return Polygon([pl['P'](s0, t0), pl['P'](s1, t0), pl['P'](s1, t1), pl['P'](s0, t1)])
