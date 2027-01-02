# ================================================= what stands along Glasgow Road at Hardgate (exec'd after cbpaulg15.py)
GRL, EST = (.035, .070, .050), (.085, .060, .045)
# (from, to, side, gap behind the kerb or pavement, what, height, and a hedge behind)
HGW = [((728, -49), (766, -46), 'E', .3, 'grl', 1.05, 0), ((768, -46), (790.5, -45), 'E', .3, 'rub', 1.35, 0), ((793, -45), (803, -44), 'E', .3, 'rub', .8, 1.35), ((808, -44), (823, -43), 'E', .3, 'rub', .7, 0), ((824.5, -43), (843, -42), 'E', .3, 'rra', .4, 0), ((844, -42), (857, -41), 'E', .3, 'non', 0, 0),
       ((858.5, -41), (906, -40), 'E', .3, 'rub', .7, 0), ((907.5, -40), (921, -40), 'E', .3, 'rub', 1.45, 0), ((925, -40), (942.5, -40), 'E', .3, 'rub', 1.3, 2.0), ((949.5, -40), (973.5, -40), 'E', .3, 'rub', 1.45, 2.15), ((976, -40), (982.3, -40), 'E', .3, 'rub', .8, 1.55), ((985.6, -40), (1000, -40), 'E', .3, 'rub', .95, 1.75), ((1001, -40), (1018, -41), 'E', .3, 'rub', .8, 0),
       ((775.5, -44), (789.5, -43), 'W', 3.55, 'brk', .8, 0), ((793, -43), (832, -41), 'W', 3.55, 'hed', 1.15, 0), ((834, -41), (849.5, -41), 'W', 3.55, 'hed', 1.9, 0), ((850.5, -41), (866, -40), 'W', 3.6, 'tmd', .95, 0), ((868, -40), (913, -39), 'W', 4.3, 'est', .95, 0), ((1040, -41), (1073, -43), 'W', 3.3, 'rra', .45, 0), ((617.5, -339), (610.5, -362), 'E', 4.35, 'brk', .95, 0, 'Faifley Road'), ((607.5, -374), (604.5, -402), 'E', 4.35, 'rra', .4, 0, 'Faifley Road'), ((604.5, -402), (611.5, -416), 'E', 4.35, 'rra', .4, 0, 'Faifley Road'), ((-98, 623), (-128, 619), 'E', .3, 'rub', .75, 0, 'Parkhall Road'), ((-20, 645), (-66, 627), 'E', .3, 'non', 0, 0, 'Parkhall Road'), ((-166, 617), (-236, 613), 'E', .3, 'rra', .75, 1.5, 'Parkhall Road'), ((-206, 531), (-189, 511), 'E', .3, 'rub', .95, 2.0, 'Parkhall Road'), ((-207, 533), (-168, 490), 'W', .3, 'hed', 2.1, 0, 'Parkhall Road')]
HGL = cached('hgwalls', lambda: [(q, k, h, hh) for a, b, sd, gp, k, h, hh, *rn in HGW for q in _edge20(a, b, sd, gap=gp, road=rn[0] if rn else 'Glasgow Road')] + [([np.array(p) for p in ((771, -36.8), (765.6, -36.4), (765.0, -30), (763.8, -22))], 'hed', 1.9, 0)])
NOWL = NOWL.union(unary_union([LineString(q).buffer(2.2 if k == 'non' else 1.5) for q, k, h, hh in HGL])); NOWP = NOWP.union(unary_union([LineString(q).buffer(2.4) for q, k, h, hh in HGL]))
HGR = unary_union([r['line'] for r in ROADS if r['name'] == 'Glasgow Road' and r['line'].distance(Point(880, -40)) < 250 or r['name'] in ('Parkhall Road', 'Faifley Road')])
def _hggates():
    global OKL
    z = OKL; OKL = HGL
    try: return _okgates()
    finally: OKL = z
HGG = cached('hggates', _hggates)
def hgthings(s):
    for q, k, h, hh in HGL:
        l = LineString(q)
        if k == 'non' or not l.buffer(4).intersects(s.box): continue
        for z in (lambda g: getattr(g, 'geoms', [g]))(offroad(l).difference(unary_union([p.buffer(.62) for p in HGG] + [Point(-231.6, 612.9).buffer(2.2), Point(0, 1e5)]))):
            if z.length < .6: continue
            p = [np.array(v) for v in z.coords]
            if k == 'rub': _wal8(s, p, h, .42, 'rubble2', RUB, RUC)
            elif k == 'rra': _wal8(s, p, h, .42, 'rubble2', RUB, RUC); _pan8(s, 'rail', p, .8, 2., (.045, .046, .048), lift=h * S)
            elif k == 'brk': _wal8(s, p, h, .3, 'brick', (.245, .100, .066), (.20, .095, .070))
            elif k == 'grl': _pan8(s, 'rail', p, h, 2., GRL)
            elif k == 'tmd': _pan8(s, 'tim', p, h, 1.8, (.070, .055, .045))
            elif k == 'hed': _hed8(s, p, h, random.Random(int(p[0][0] * 7)))
            elif k == 'est':
                W = s.w; n = max(1, round(z.length / (1.9 * S))); P_ = [np.array(z.interpolate(z.length * i / n).coords[0]) for i in range(n + 1)]; Y = [float(s.yoff(*v)) for v in P_]
                for i, (v, y) in enumerate(zip(P_, Y)):
                    if not s.inside(*v): continue
                    W.cyl('trim', np.array([v[0], y - .05, v[1]]), np.array([v[0], y + h * S, v[1]]), .024 * S, .024 * S, EST, 5, dens=4)
                    if i < n: [W.cyl('trim', np.array([v[0], y + t * h * S, v[1]]), np.array([P_[i + 1][0], Y[i + 1] + t * h * S, P_[i + 1][1]]), .012 * S, .012 * S, EST, 4, dens=4) for t in (.3, .53, .76, .98)]
                W.solids.extend([[list(map(float, a)), list(map(float, b))] for a, b in zip(p, p[1:])])
            if hh: _hed8(s, [np.array(v) for v in max((z.parallel_offset(.55, e) for e in ('left', 'right')), key=lambda o: o.distance(HGR)).coords], hh, random.Random(int(p[0][0] * 7)))
HGCAR = Polygon([(843.4, -49.2), (857.5, -48.6), (857.5, -43.6), (843.4, -43.7)])      # tar up to the door of the bar
def hgpre(s):
    if HGCAR.intersects(s.big): s.clear.append(HGCAR); s.surf.append(('tar', _rest(HGCAR), (.062, .060, .058), -2))
_pre161 = paulpre
def paulpre(s): _pre161(s); hgpre(s)
_o8t16 = old8things
def old8things(s): _o8t16(s); hgthings(s)
