# ================================================= the ground along Glasgow Road: the car yard by the stone works, trees on the south-west verge, a bare central strip, shrubs (exec'd after cbpaulg5.py)
GYARD = Polygon([(985, 2337), (993, 2327.5), (1010, 2339), (1036, 2361), (1060, 2382.5), (1080, 2403.5), (1089, 2422), (1074, 2445), (1040, 2417), (1005, 2387), (998, 2365)]); GFL = [np.array(p, float) for p in ((991.5, 2329.8), (1003.2, 2340.4), (1014.8, 2350.8))]
GLR = [r for r in ROADS if r.get('name') == 'Glasgow Road']; GMID = unary_union([r['line'] for r in GLR]).intersection(sbox(866, 2195, 1230, 2560)); GMID = GMID.buffer(9).buffer(-7.2) if not GMID.is_empty else GMID
NOPAL = GYARD.buffer(4).union(Polygon([(722, 2098), (768, 2136), (760, 2146), (714, 2108)]))
GMED = unary_union([m for k, (m, l) in enumerate(MEDIANS) if k in (0, 1)]); GMD2 = (lambda u: u.buffer(9).buffer(-7.6))(unary_union([r['line'] for r in GLR]).intersection(sbox(640, 2000, 880, 2235)))
_pan6 = Tile.panels if 'Tile' in globals() else None
def _panels6(s, name, pts, *a, **k):
    if name == 'palis' and NOPAL.intersects(LineString([tuple(p[:2]) for p in pts])):
        for p, q in zip(pts, pts[1:]):
            if not NOPAL.contains(Point((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)): _pan6(s, name, [p, q], *a, **k)
        return
    return _pan6(s, name, pts, *a, **k)
if _pan6: Tile.panels = _panels6
_pre8, _things8 = paulpre, paulthings
def paulpre(s):
    _pre8(s)
    if GYARD.intersects(s.big): g = GYARD.difference(unary_union([P['ROAD'], P['WALK']])).difference(P['BL']); s.clear.append(GYARD); s.surf.append(('tar', g, (.158, .152, .145), -2))
    if GMID.intersects(s.big): s.clear.append(GMID)
    if GMD2.intersects(s.big):
        g = GMD2.difference(P['ROAD']).buffer(-.22)
        if g.intersects(s.big): s.surf.append(('grass', g, (.100, .118, .050), -2))
    g = GMED.intersection(sbox(876, 2212, 902, 2244))
    if g.intersects(s.big): s.surf.append(('slab', g.buffer(-.15), (.240, .220, .185), -3))
def totem(s, p, n, top, lines, col=(.030, .032, .036)):
    """a tall flat sign standing at a gate"""
    if not s.inside(*p): return
    n = np.array(n, float) / np.linalg.norm(n); u = np.array([n[1], -n[0]]); p = np.array(p, float); y = s.gy(*p); F = Frame(s.w, p - u * .7 * S, p + u * .7 * S, y - .1, 1, 'trim', col); F = F if F.N[[0, 2]] @ n > 0 else Frame(s.w, p + u * .7 * S, p - u * .7 * S, y - .1, 1, 'trim', col); F.box('trim', 0, 1.4, 0, top, -.2, .2, col, .2, 'flrtub', dens=7); F.box('trim', -.02, 1.42, top - 1.5, top - 1.47, -.21, .21, (.10, .10, .11), .2, 'flrb', dens=6)
    A = [(.7, top - 1.25), (1.0, top - .95), (1.02, top - .35), (.7, top - .25), (.38, top - .35), (.40, top - .95)]
    for d in (.205,): s.w.poly('trim', [F.P(a, b, d) for a, b in A], (.33, .025, .03), dens=7); s.w.poly('trim', [F.P(.7 + (a - .7) * .7, top - .7 + (b - top + .7) * .7, d + .004) for a, b in A], (.05, .05, .055), dens=7)
    k = type('c', (), dict(w=s.w))(); [letters(k, F, t, 'Liberation Sans', .2, top - 1.95 - i * .34, .17, .205, (.58, .58, .57), bold=1, thick=.008, maxw=1.0) for i, t in enumerate(lines)]; s.w.solids.append([[float(z[0]), float(z[2])] for z in (F.P(0, 0, -.2), F.P(1.4, 0, -.2), F.P(1.4, 0, .2), F.P(0, 0, .2))])
def paulthings(s):
    _things8(s); rr = random.Random(77); s.trees[:] = [(t[0], t[1], t[2], t[3] * .72, *t[4:]) if GMD2.buffer(.5).contains(Point(t[1], t[2])) or GMED.contains(Point(t[1], t[2])) and t[1] < 866 else t for t in s.trees if not (t[1] > 864 and GMED.buffer(.4).contains(Point(t[1], t[2])))]; BK = (.030, .031, .034)
    if GYARD.buffer(15).intersects(s.big):
        s.panels('rail', GFL, 1.9, 2.4, BK); totem(s, (1016.2, 2353.0), (.42, -.90), 5.2, ('CAR REPAIRS', 'BODYWORK', 'MOT', 'SERVICING', 'VALETING')); u = (GFL[2] - GFL[0]) / np.linalg.norm(GFL[2] - GFL[0]); n = np.array([-u[1], u[0]]); n = n if n @ np.array([-.6, .7]) > 0 else -n
        for row, (o, t0, t1) in enumerate(((2.9, 1., 31), (9.8, 2., 33), (13.3, 2., 33), (20., 6., 30))):
            t = t0
            while t < t1:
                p = GFL[0] + u * t + n * o
                if GYARD.contains(Point(*p)) and rr.random() < .86: s.car(p, n * (1 if rr.random() < .6 else -1), random.Random(int(t * 31) + row * 101))
                t += 1.98
        for q, d in (((1066, 2396), (-.72, -.69)), ((1068.5, 2398.6), (-.72, -.69)), ((1071, 2401), (.72, .69)), ((1074, 2417), (.66, -.75)), ((1071.6, 2419.4), (.66, -.75)), ((1078.6, 2413), (.66, -.75))): s.car(np.array(q), np.array(d), random.Random(int(q[0] * 7)))
        for p, k, h in (((1010.4, 2347.9), 2, 9.5), ((1001.6, 2340.2), 0, 9)): s.free_tree(p, k, h)
    for a, b, n_, o in (((757, 2126.5), (772.5, 2140), 3, 0), ((779, 2147.5), (799.5, 2165), 4, 0)):   # the verge in front of the works
        for i in range(n_): p = np.array(a, float) + (np.array(b, float) - np.array(a, float)) * i / max(1, n_ - 1); s.free_tree(tuple(p), (0, 2, 0, 1)[i % 4], rr.uniform(7, 9)); q = p + np.array([rr.uniform(-1, 1), rr.uniform(-1, 1)]) * 2; s.inside(*q) and not o and s.bush.append((i % 2, float(q[0]), float(q[1]), rr.uniform(.9, 1.5)))
