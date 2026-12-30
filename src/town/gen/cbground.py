# ================================================= Clydebank: what the survey and the photographs show is on the ground, and the things that stand along its streets
import cbveg as VG, plots as _PL, shapely as _sh
_FULLG = dict(HARD=HARD, PATHP=PATHP, TRAILP=TRAILP, WOOD=WOOD, PITCH=PITCH, BURNP=BURNP, PRIV=PRIV); _FB, _FG = P['BL'], NAT['green']
def localize(I, J, m=75):
    """big outlines cut down to what is near this tile; everything downstream then works on the small ones"""
    b = (X0 + I * TS - m, Z0 + J * TS - m, X0 + (I + 1) * TS + m, Z0 + (J + 1) * TS + m); f = lambda g: (lambda q: q if q.is_valid else q.buffer(0))(_sh.clip_by_rect(g, *b)); G_ = globals()
    for n, g in _FULLG.items(): v = f(g); G_[n] = v; setattr(_PL, n, v)
    v = prep(HARD); G_['HP'] = v; _PL.HP = v; P['BL'] = f(_FB); NAT['green'] = f(_FG)
_hm = {}
import cbtown
def hardfrac(g):
    """how much of a patch is paved, seen from the air"""
    if g.is_empty: return 0.
    k = VG.HXT.query(g); return sum(VG.HARDX[i].intersection(g).area for i in k) / max(g.area, 1e-6)
def isnew(b): return bool(b.get('new'))
NEWF = {'cpark': ['rail', 'lowwall', 'pal', 'none', 'none'], 'cpost': ['rail', 'pal', 'lowwall', 'none'], 'cbrown': ['rail', 'rail', 'lowwall', 'none'], 'csteel': ['rail', 'pal', 'none'], 'cnewb': ['none', 'none', 'none', 'rail'], 'cbuff': ['none', 'none', 'none', 'lowwall'], 'cred': ['none', 'rail', 'brickrail'], 'cmcg': ['lowwall', 'rail', 'lowwall'], 'cvilla': ['lowwall', 'lowwall', 'stone', 'wallhedge'], 'cstone': ['stone', 'lowwall', 'stone'], 'cbung': ['lowwall', 'lowwall', 'none', 'pal'], 'cjan': ['stone', 'lowwall', 'lowwall']}
NEWB_ = {'cnewb': 'tim', 'cbuff': 'tim', 'cred': 'tim'}
def real_edge(b, l, sty, h, street):
    """a boundary as the survey has it: a hedge where something leafy stands there, or else the fence this street goes in for"""
    if street and b['id'] in cbtown.FSTY: return cbtown.FSTY[b['id']]
    if street and cbtown.look(b).get('fence'): return cbtown.look(b)['fence']
    c = [np.array(q) for q in l.coords] if l.geom_type == 'LineString' and len(l.coords) > 1 else None
    if c is None: return sty, h
    a = np.concatenate([VG.along(p, q, .45) for p, q in zip(c, c[1:])]); hi = a > .62
    if hi.mean() > .5: return 'hedge', float(np.clip(np.median(a[hi]) * .95, .75, 2.1))
    if sty in ('hedge', 'wirehedge', 'wallhedge'): sty = 'lowwall' if street and sty == 'wallhedge' else 'rail' if street else 'tim'
    if not street and sty == 'tim' and hi.mean() < .02 and random.Random(b['id'] + int(c[0][0])).random() < .22: sty = 'none'
    return sty, h
# ---- what stands along the streets
_nd = [r for r in cbmap.RAW if r[0] == 'n']; _xy = lambda r: (wx(r[3][0][1]), wz(r[3][0][0])); _newp = lambda p: newside(*p)
STOPS = [(_xy(r), r[2]) for r in _nd if r[2].get('highway') == 'bus_stop' and _newp(_xy(r))]; CROSS = [(_xy(r), r[2].get('crossing', '')) for r in _nd if r[2].get('highway') == 'crossing' and _newp(_xy(r))]
FURN = [(_xy(r), r[2].get('amenity')) for r in _nd if r[2].get('amenity') in ('post_box', 'waste_basket', 'bench') and _newp(_xy(r))]; SIGS = [_xy(r) for r in _nd if r[2].get('highway') == 'traffic_signals' and _newp(_xy(r))]
# garden and churchyard walls that stand along the pavement in the street pictures but are missing from the map: road, from, to, which side, how high, what
RWALL = [('Duntocher Road', (-60, 690), (-300, 850), (-.45, -.9), 1.2, 'wall'), ('Duntocher Road', (178, 120), (206, 216), (-1, -.3), .95, 'wall'), ('Dumbarton Road', (-2052, -212), (-1912, -153), (.3, -.95), 1.45, 'wall'), ('Dumbarton Road', (-2125, -248), (-2058, -215), (.3, -.95), .9, 'wall'), ('Dumbarton Road', (-1764, 8), (-1738, 82), (1, -.2), 1.0, 'wall'), ('Dumbarton Road', (-1731, 152), (-1706, 236), (-1, .2), .6, 'wall'),
         ('Kilbowie Road', (500, 612), (512, 752), (1, 0), 1.1, 'rbrick'), ('Second Avenue', (-12, 1040), (112, 1092), (.3, -.95), .85, 'obrick'), ('Glasgow Road', (800, -45), (985, -45), (0, -1), .7, 'wall'), ('Dumbarton Road', (-1440, 600), (-1290, 612), (0, -1), .5, 'wall'), ('Dumbarton Road', (-1440, 600), (-1240, 600), (0, 1), .9, 'wall')]
def _rwalls():
    out = []
    for nm, a, b, v, h, kd in RWALL:
        band = LineString([a, b]).buffer(30, cap_style=2)
        for r in ROADS:
            if r['name'] != nm or not r['line'].intersects(band): continue
            for g in parts(r['line'].intersection(band)):
                if g.length < 2: continue
                p, q = np.array(g.coords[0][:2]), np.array(g.coords[-1][:2]); u = (q - p) / np.linalg.norm(q - p); n = np.array([-u[1], u[0]]); d = r['w'] + 1.95 * S + .38; o = g.simplify(.1).offset_curve(d if n @ np.array(v) > 0 else -d)
                for l in parts(o): l.length > 2 and out.append((kd, l, dict(h=h, name=nm)))
    return out
BARS = [(r[2].get('barrier'), LineString(W2(r[3])), r[2]) for r in cbmap.RAW if r[0] == 'w' and r[2].get('barrier') in ('fence', 'hedge', 'wall', 'guard_rail', 'retaining_wall', 'wire_fence') and len(r[3]) > 1]; BARS = [b for b in BARS if _newp(b[1].interpolate(.5, normalized=True).coords[0])]; BARS += _rwalls(); _BT = STRtree([b[1] for b in BARS])
PARKS = [Polygon(W2(r[3])).buffer(0) for r in cbmap.RAW if r[0] == 'w' and r[2].get('amenity') == 'parking' and len(r[3]) > 3 and r[2].get('parking') not in ('multi-storey', 'underground')]; PARKS = [q for q in PARKS if q.geom_type == 'Polygon' and q.area > 12 and newside(q.centroid.x, q.centroid.y)]; _PT = STRtree(PARKS)
PLAYG = [Polygon(W2(r[3])).buffer(0) for r in cbmap.RAW if r[0] == 'w' and r[2].get('leisure') == 'playground' and len(r[3]) > 3]; PITCHES = [(Polygon(W2(r[3])).buffer(0), r[2]) for r in cbmap.RAW if r[0] == 'w' and r[2].get('leisure') == 'pitch' and len(r[3]) > 3]
_LU = [(Polygon(W2(r[3])).buffer(0), r[2].get('landuse') or r[2].get('amenity')) for r in cbmap.RAW if r[0] == 'w' and len(r[3]) > 3 and (r[2].get('landuse') in ('industrial', 'commercial', 'retail') or r[2].get('amenity') in ('school', 'college'))]; _LUT = STRtree([q for q, _ in _LU])
def side_of(p, r=26):
    """nearest street, the way along it and the way to its kerb"""
    k = [ROADS[i] for i in _RT.query(Point(p).buffer(r)) if ROADS[i]['hw'] != 'service']
    if not k: return None
    q = min(k, key=lambda q: q['line'].distance(Point(p)) - q['w']); d = q['line'].project(Point(p)); a, u, n = off(q['line'], d); sg = 1 if (np.array(p) - a) @ n > 0 else -1; return q, d, a, u, n * sg
def stand(s, name, p, v, r=.25, k=S, A=(1, 1, 1), solid=True):
    """put a thing down facing v, if there is room"""
    if not s.inside(*p) or s.CL.hit(Point(p).buffer(r)) is not None or P['BL'].contains(Point(p)): return False
    s.w.put(name, (p[0], s.gy(*p), p[1]), np.array([v[1], -v[0]]), k, k, A, s.r.random(), n=0.); solid and s.w.solids.append([[float(p[0] + a), float(p[1] + b)] for a, b in ((-r * .6, -r * .6), (r * .6, -r * .6), (r * .6, r * .6), (-r * .6, r * .6))]); return True
def furniture(s):
    W = s.w; s.CL = Clash(s)
    for p, g in STOPS:
        if not s.big.contains(Point(p)): continue
        z = side_of(p)
        if z is None: continue
        r, d, a, u, n = z; q = a + n * (r['w'] + .42); v = -n
        if not s.inside(*q): s.stops.append((tuple(q), g)); continue
        stand(s, 'busflag', q, u if np.cross(np.append(u, 0), np.append(-n, 0))[2] > 0 else -u, .12); s.stops.append((tuple(q), g))
        if g.get('shelter') != 'no':
            for o, back in ((2.9, 1.05), (-2.9, 1.05), (4.4, 1.05), (2.9, 1.7)):
                c = a + n * (r['w'] + back + .05) + u * o * S; U_ = u; bx = Polygon([c + U_ * i * 1.55 + n * j for i, j in ((-1, -.42), (1, -.42), (1, .5), (-1, .5))])
                if s.CL.hit(bx) is not None or s.rp.intersects(bx) or P['BL'].intersects(bx): continue
                s.inside(*c) and (W.put('busshel', (c[0], s.gy(*c), c[1]), np.array([v[1], -v[0]]), S, S, n=0.), W.solids.append([list(map(float, c + U_ * i * 1.42 + n * j)) for i, j in ((-1, .40), (1, .40))]), NIGHT and W.pts.append((np.array([c[0], s.gy(*c) + 1.45, c[1]]), (1, .92, .78), 1.1))); break
        # the box painted on the road
        if r['hw'] != 'residential' and r['w'] > 2.2:
            e = a + n * (r['w'] - .95); YB = YEL
            for i0, i1 in ((-5.6, 5.6),): [paint(s, [e + u * i + n * -.9, e + u * (i + .12) + n * -.9, e + u * (i + .12) + n * .78, e + u * i + n * .78], YB, .4) for i in (i0, i1)]; k = 14; [paint(s, [e + u * (i0 + (i1 - i0) * i / k) - n * .96, e + u * (i0 + (i1 - i0) * (i + .72) / k) - n * .96, e + u * (i0 + (i1 - i0) * (i + .72) / k) - n * .86, e + u * (i0 + (i1 - i0) * i / k) - n * .86], YB, .4) for i in range(k)]
    for p, kd in CROSS:
        if not s.big.contains(Point(p)): continue
        z = side_of(p, 8)
        if z is None: continue
        r, d, a, u, n = z; w = r['w']
        if kd == 'zebra':
            m = max(4, int(w * 2 / .42)); [paint(s, [a + n * (-w + 2 * w * i / m) + u * j for j in (-.95, .95)] + [a + n * (-w + 2 * w * (i + 1) / m) + u * j for j in (.95, -.95)], WHT, .3) for i in range(0, m, 2)]; [stand(s, 'beacon', a + n * sg * (w + .28) + u * .95 * sg, -n * sg, .1) for sg in (1, -1)]
            if NIGHT: [W.pts.append((np.array([q[0], s.gy(*q) + 1.7, q[1]]), (1, .55, .12), .35)) for q in (a + n * (w + .28) + u * .95, a - n * (w + .28) - u * .95) if s.inside(*q)]
        elif kd == 'traffic_signals':
            for o in (-1.0, 1.0):
                m = max(6, int(w * 2 / .36)); [paint(s, [a + n * (-w + 2 * w * (i + .3) / m) + u * (o + j) for j in (-.05, .05)] + [a + n * (-w + 2 * w * (i + .62) / m) + u * (o + j) for j in (.05, -.05)], WHT, .3) for i in range(m)]
            for sg in (1, -1): q = a + n * sg * (w + .30) + u * 1.25 * (1 if np.cross(np.append(u, 0), np.append(n * sg, 0))[2] < 0 else -1); f = (a - q) @ u; stand(s, 'signal', q, -u * np.sign(f) if abs(f) > .1 else u, .13) and s.sig.append((float(q[0]), float(s.gy(*q)), float(q[1]), float((-u * np.sign(f))[0]), float((-u * np.sign(f))[1])))
    for p, kd in FURN:
        if not s.inside(*p): continue
        z = side_of(p)
        if z is None: continue
        r, d, a, u, n = z; t = max((np.array(p) - a) @ n, r['w'] + (.5 if kd != 'bench' else 1.1)); q = a + n * t; stand(s, {'post_box': 'postbox', 'waste_basket': 'litter', 'bench': 'bench'}[kd], q, -n, .22)
def _into(r, g):
    """where a road runs into a car park its way in stays clear"""
    c = np.array(r['line'].coords)[:, :2]; o = []
    for p, q in ((c[0], c[1]), (c[-1], c[-2])):
        if g.distance(Point(p)) < 1.8: u = (p - q) / max(np.linalg.norm(p - q), 1e-6); o.append(LineString([p, p + u * 8.]).buffer(max(r['w'] * .85, 1.5), cap_style=2))
    return unary_union(o) if o else Polygon()
def cbays(s):
    """car parks: bays marked out along both sides of every aisle that fits, some of them taken"""
    W = s.w
    for i in _PT.query(s.big):
        g = PARKS[i]; s.surf.append(('tar', g.difference(P['BL']), V(GCOL['tar'], random.Random(int(i))), 4)); rr = random.Random(int(g.area * 10) + int(i)); m = np.array(g.minimum_rotated_rectangle.exterior.coords)[:4]; e0, e1 = m[1] - m[0], m[2] - m[1]; u, v, L, D_ = (e0, e1, np.linalg.norm(e0), np.linalg.norm(e1)) if np.linalg.norm(e0) >= np.linalg.norm(e1) else (e1, e0, np.linalg.norm(e1), np.linalg.norm(e0)); u, v = u / L, v / D_; c = m.mean(0); bl, bw, ai = 4.7 * S, 2.45 * S, 5.6 * S; rows = []
        if D_ < bl * 1.45: rows = [(0., 1, min(bl, D_ - .1))] if D_ > 2.4 else []
        else:
            t = -D_ / 2 + .12
            while t + bl <= D_ / 2:
                rows.append((t + bl / 2, 1 if len(rows) % 2 == 0 else -1, bl)); t += bl + (ai if len(rows) % 2 else .02)
        inn = prep(g.buffer(.15)); lane = unary_union([ROADS[k]['line'].buffer(ROADS[k]['w'] * .8) for k in _RT.query(g)] + [_into(ROADS[k], g) for k in _RT.query(g.buffer(2.))] or [Polygon()]); kerbd = g.length > 0
        for t, sd, bl_ in rows:
            n = int((L - .3) / bw); full = []
            for k in range(n):
                a = -L / 2 + (L - n * bw) / 2 + k * bw; q = Polygon([c + u * x + v * y for x, y in ((a, t - bl_ / 2), (a + bw, t - bl_ / 2), (a + bw, t + bl_ / 2), (a, t + bl_ / 2))])
                if inn.contains(q.buffer(-.1)) and not lane.intersects(q.buffer(-.35)): full.append((a, q))
            for a, q in full:
                for x in (a, a + bw): paint(s, [c + u * (x + o) + v * (t + y) for o, y in ((-.035, -bl_ / 2), (.035, -bl_ / 2), (.035, bl_ / 2), (-.035, bl_ / 2))], WHT, .45)
                if rr.random() < (.42 if not NIGHT else .30) * 1.0 if 0 else rr.random() < .36 and abs(s.gy(*(c + u * (a + bw / 2) + v * (t - 1.2))) - s.gy(*(c + u * (a + bw / 2) + v * (t + 1.2)))) < .3 and abs(s.gy(*(c + u * a + v * t)) - s.gy(*(c + u * (a + bw) + v * t))) < .22: s.car(c + u * (a + bw / 2) + v * t, v * (sd if rr.random() < .7 else -sd), random.Random(int(a * 9) + int(i)))
def hardground(s):
    """yards and courts seen from the air, wherever nobody's garden is"""
    k = VG.HXT.query(s.big); 
    if not len(k): return
    lawns = unary_union([p['poly'].buffer(.05) for b, p, q in s.plots if p['poly'] is not None]) if s.plots else Polygon(); g = unary_union([VG.HARDX[i] for i in k]).intersection(s.box.buffer(12)).difference(unary_union([lawns, HARD.buffer(.02), P['BL'].buffer(.02), PITCH, FULL0.buffer(1)])); g = g.buffer(-.95).buffer(.95); more = g.buffer(.5).intersection(s.box.buffer(12)).difference(unary_union([lawns, HARD, P['BL'].buffer(.02), PITCH, FULL0.buffer(1)])).simplify(.12)      # closes the sliver along a kerb or a wall
    for q in parts(more, 'Polygon'):
        c_ = np.array(q.exterior.coords)[:, :2]; hs = hgt.hh(c_)
        if np.ptp(hs) > .32 * math.sqrt(q.area) + .5: continue                         # a bank, not a yard
        if q.area > 9: s.surf.append(('tar', q, V(GCOL['tar'], random.Random(int(q.area * 7)), .12), 6))
_WAY = [LineString(W2(p)) for t, i, g, p in cbmap.RAW if t == 'w' and len(p) > 1 and g.get('highway') in ('footway', 'path', 'cycleway', 'pedestrian', 'steps', 'bridleway') and g.get('tunnel') != 'yes' and g.get('access') not in ('private', 'no')]; _WT = STRtree(_WAY)
def wayin(l):
    """the openings a path needs where it goes through a fence, a wall or a hedge"""
    if l.is_empty: return Polygon()
    H = [q for i in _WT.query(l) for q in [_WAY[i].intersection(l)] if not q.is_empty]
    return unary_union([(g if g.geom_type == 'Point' else g.centroid).buffer(1.15) for q in H for g in getattr(q, 'geoms', [q])] or [Polygon()])
def barriers(s):
    """walls, fences, hedges and railings on the map that no garden has already put up"""
    pl = unary_union([p['poly'].buffer(.6) for b, p, q in s.plots if p['poly'] is not None]) if s.plots else Polygon(); r = random.Random(s.I * 77 + s.J); b0 = dict(id=5); cuts = unary_union([q.buffer(.35) for b, p, ps in s.plots for q in ps if hasattr(q, 'buffer')] + [Point(z).buffer(1.9) for z in s.drv] or [Polygon()])
    for i in _BT.query(s.big):
        kd, l, tg = BARS[i]; own_ = isinstance(tg.get('h'), float); l = l.intersection(s.big).difference(unary_union([cuts if own_ else pl, s.roadb.buffer(.12), P['BL'].buffer(.15), wayin(l)])); ft = tg.get('fence_type', '')
        for g in parts(l):
            if g.length < 1.2: continue
            c = [np.array(q) for q in g.simplify(.1).coords]
            if kd == 'hedge': s.hedge(c, float(np.clip(np.median(np.concatenate([VG.along(p, q) for p, q in zip(c, c[1:])])), .8, 2.2)), r)
            elif kd in ('rbrick', 'obrick'): s.wall(c, tg['h'], .24, 'brick', (.235, .088, .056) if kd == 'rbrick' else (.33, .150, .075), (.19, .075, .05) if kd == 'rbrick' else (.05, .05, .055))
            elif kd in ('wall', 'retaining_wall'): s.wall(c, tg['h'] if isinstance(tg.get('h'), float) else 1.1, .3, 'rubble2', V((.20, .165, .12), r), (.22, .19, .15))
            elif kd == 'guard_rail': s.panels('armco', c, S / S, 3.2)
            else: s.panels('palis' if ft not in ('wood', 'railing') else 'tim' if ft == 'wood' else 'rail', c, 1.9 if ft != 'railing' else 1.1, 2.75 if ft not in ('wood', 'railing') else 2., V((.05, .12, .07) if r.random() < .4 else (.33, .335, .34), r) if ft != 'wood' else (.16, .11, .07))
    # schools and yards the map gives no fence for
    for i in _LUT.query(s.big):
        g, kd = _LU[i]
        if kd not in ('school', 'college', 'industrial') or not newside(g.centroid.x, g.centroid.y): continue
        l = g.boundary.intersection(s.big).difference(unary_union([pl, HARD.buffer(.5), P['BL'].buffer(1.2), unary_union([BARS[k][1].buffer(2.5) for k in _BT.query(s.big)] or [Polygon()]), WOOD]))
        for q in parts(l):
            if q.length > 4: s.panels('palis', [np.array(z) for z in q.simplify(.15).coords], 1.9, 2.75, (.045, .11, .065) if kd != 'industrial' else (.33, .335, .34))
def playgrounds(s):
    r = random.Random(s.I * 31 + s.J)
    for g in PLAYG:
        c = g.centroid
        if not s.inside(c.x, c.y) or not newside(c.x, c.y): continue
        s.surf.append(('tar', g, (.13, .055, .04), 3)); m = np.array(g.minimum_rotated_rectangle.exterior.coords)[:4]; u = (m[1] - m[0]) / np.linalg.norm(m[1] - m[0]); c = np.array([c.x, c.y])
        for nm, o in (('swing', (-3.2, 0)), ('slide', (2.6, .6)), ('bench', (0, 3.4))): p = c + u * o[0] + np.array([-u[1], u[0]]) * o[1]; g.buffer(.5).contains(Point(p)) and s.thing(nm, p, u)
    for g, tg in PITCHES:
        c = g.centroid
        if not newside(c.x, c.y) or not s.box.intersects(g): continue
        m = np.array(g.minimum_rotated_rectangle.exterior.coords)[:4]; e0, e1 = m[1] - m[0], m[2] - m[1]; u, v = (e0, e1) if np.linalg.norm(e0) >= np.linalg.norm(e1) else (e1, e0); L, D_ = np.linalg.norm(u), np.linalg.norm(v); u, v = u / L, v / D_; c = m.mean(0)
        if tg.get('sport', 'soccer') not in ('soccer', 'football', 'multi') or L < 30: continue
        a, b = L / 2 - 1.2, D_ / 2 - 1.2; R_ = [(-a, -b), (a, -b), (a, b), (-a, b)]; seg = lambda p, q: [paint(s, (lambda A, B: (lambda n: [A - n, B - n, B + n, A + n])(np.array([-(B - A)[1], (B - A)[0]]) / (np.linalg.norm(B - A) + 1e-9) * .05))(c + u * (p[0] + (q[0] - p[0]) * i / k) + v * (p[1] + (q[1] - p[1]) * i / k), c + u * (p[0] + (q[0] - p[0]) * (i + 1) / k) + v * (p[1] + (q[1] - p[1]) * (i + 1) / k)), WHT, .3, .03) for k in [max(1, int(math.dist(p, q) / 2.5))] for i in range(k)]
        if not NIGHT: [seg(p, q) for p, q in zip(R_, R_[1:] + R_[:1])]; seg((0, -b), (0, b)); [seg(p, q) for e in (-1, 1) for p, q in (((e * a, -9), (e * (a - 8), -9)), ((e * (a - 8), -9), (e * (a - 8), 9)), ((e * (a - 8), 9), (e * a, 9))) if b > 10]
        for e in (-1, 1): p = c + u * e * a; s.thing('goal', p, v)
GRAVE = [Polygon(W2(r[3])).buffer(0) for r in cbmap.RAW if r[0] == 'w' and len(r[3]) > 3 and (r[2].get('landuse') == 'cemetery' or r[2].get('amenity') == 'grave_yard')]
GRAVE += [Polygon(W2(r[3])).buffer(0) for r in cbmap.RAW if r[0] == 'w' and len(r[3]) > 3 and r[2].get('landuse') == 'religious' and False]
def headstone(s, p, u, n, k, h, col, r):
    """one stone standing at p, u along it, n the way it faces. k: 0 round top, 1 square, 2 shouldered, 3 cross, 4 obelisk"""
    W = s.w; y = s.gy(*p); P = lambda a, v, d: (p[0] + (u[0] * a + n[0] * d) * S, y + v * S, p[1] + (u[1] * a + n[1] * d) * S); dk = tuple(.82 * x for x in col); w = .40 if k < 3 else .30; t = .06; left = np.cross([u[0], 0, u[1]], [0, 1, 0]) @ np.array([n[0], 0, n[1]]) > 0; O = lambda q: q if left else q[::-1]
    def prism(o, t0, t1, c):
        W.poly('plain', O([P(a, v, t1) for a, v in o]), c, dirt=.55, dens=4); W.poly('plain', O([P(a, v, t0) for a, v in o])[::-1], c, dirt=.55, dens=3)
        for (a, v), (b, w_) in zip(o[1:], o[2:] + o[:1]): W.poly('plain', O([P(a, v, t1), P(a, v, t0), P(b, w_, t0), P(b, w_, t1)]), tuple(.95 * x for x in c), dirt=.4, dens=3)
    base = [(-w - .10, -.12), (w + .10, -.12), (w + .10, .16), (-w - .10, .16)]
    if k < 3: prism(base, -t - .09, t + .09, dk)
    if k == 0: prism([(-w, .16), (w, .16), (w, h - .26)] + [(w * math.cos(a), h - .26 + .26 * math.sin(a)) for a in (math.pi * .2, math.pi * .4, math.pi * .6, math.pi * .8)] + [(-w, h - .26)], -t, t, col)
    elif k == 1: prism([(-w, .16), (w, .16), (w, h), (-w, h)], -t, t, col)
    elif k == 2: prism([(-w, .16), (w, .16), (w, h - .22), (w * .62, h - .16), (w * .38, h), (-w * .38, h), (-w * .62, h - .16), (-w, h - .22)], -t, t, col)
    elif k == 3: prism(base, -.24, .24, dk); prism([(-.24, .16), (.24, .16), (.24, .42), (-.24, .42)], -.16, .16, col); prism([(-.09, .42), (.09, .42), (.07, h + .1), (.30, h + .1), (.30, h + .26), (.07, h + .26), (.07, h + .6), (-.07, h + .6), (-.07, h + .26), (-.30, h + .26), (-.30, h + .1), (-.07, h + .1)], -.06, .06, col)
    else:
        prism([(-.42, -.12), (.42, -.12), (.42, .3), (-.42, .3)], -.42, .42, dk); prism([(-.30, .3), (.30, .3), (.30, .95), (-.30, .95)], -.30, .30, col); H_ = h * 1.7
        for (a, d), (b, e) in zip(((.21, .21), (-.21, .21), (-.21, -.21), (.21, -.21)), ((-.21, .21), (-.21, -.21), (.21, -.21), (.21, .21))): f = .62; z = [P(a, .95, d), P(b, .95, e), P(b * f, H_, e * f), P(a * f, H_, d * f)]; W.poly('plain', O(z)[::-1], col, dirt=.45, dens=4); W.poly('plain', O([P(a * f, H_, d * f), P(b * f, H_, e * f), P(0, H_ + .22, 0)])[::-1], col, dens=4)
    e = w + .08 if k < 4 else .42; d = .16 if k < 4 else .42; W.solids.append([[float(q) for q in P(a, 0, b)[::2]] for a, b in ((-e, -d), (e, -d), (e, d), (-e, d))])
def graves(s):
    """rows of headstones in the cemeteries and the old churchyard"""
    r = random.Random(s.I * 53 + s.J * 7)
    for g in GRAVE:
        c0 = g.centroid
        if not g.intersects(s.box) or not newside(c0.x, c0.y): continue
        old = g.area < 20000 and c0.x > -1500 or c0.x < -1900; m = np.array(g.minimum_rotated_rectangle.exterior.coords)[:4]; e0, e1 = m[1] - m[0], m[2] - m[1]; u = e0 if np.linalg.norm(e0) >= np.linalg.norm(e1) else e1; u = u / np.linalg.norm(u); v = np.array([-u[1], u[0]]); v = v if v[0] > 0 else -v; cen = m.mean(0)
        free = g.buffer(-1.3).intersection(s.box.buffer(-.02)).difference(unary_union([s.roadb.buffer(1.0), HARD.buffer(.9), P['BL'].buffer(.8), FULL0.buffer(.6), unary_union([l.buffer(1.1) for l in [_WAY[i] for i in _WT.query(s.box)]] or [Polygon()])]))
        if free.is_empty: continue
        pr = prep(free); x0, z0, x1, z1 = free.bounds; C = np.array([(x0, z0), (x1, z0), (x1, z1), (x0, z1)]) - cen; du, dv = (1.45 if old else 1.75) * S, (2.75 if old else 3.1) * S; a0, a1, b0, b1 = (C @ u).min(), (C @ u).max(), (C @ v).min(), (C @ v).max(); n = 0
        for j in range(math.floor(b0 / dv), math.ceil(b1 / dv) + 1):
            for i in range(math.floor(a0 / du), math.ceil(a1 / du) + 1):
                q = cen + u * i * du + v * j * dv; rr = random.Random((i * 73856093) ^ (j * 19349663) ^ int(c0.x)); f = math.sin(q[0] * .21 + 1.7) + math.sin(q[1] * .17 + .4) + math.sin((q[0] + q[1]) * .09)
                if rr.random() < (.24 if f > -.6 else .62) or not pr.contains(Point(q)): continue
                q = q + u * rr.uniform(-.12, .12) + v * rr.uniform(-.10, .10); t = rr.random(); k = 4 if t < (.045 if old else .008) else 3 if t < (.11 if old else .03) else rr.choice((0, 0, 1, 2, 2) if old else (0, 1, 2, 0)); col = V(rr.choice([(.21, .20, .18), (.27, .25, .215), (.33, .31, .27), (.18, .15, .13), (.30, .20, .165)] if old else [(.045, .047, .052), (.045, .047, .052), (.25, .25, .255), (.36, .355, .34), (.26, .155, .135)]), rr, .08); w_ = rr.uniform(-.05, .05); uu = np.array([u[0] * math.cos(w_) - u[1] * math.sin(w_), u[0] * math.sin(w_) + u[1] * math.cos(w_)]); headstone(s, q, uu, np.array([-uu[1], uu[0]]) * (1 if v @ np.array([-u[1], u[0]]) > 0 else -1), k, rr.uniform(.75, 1.35) if old else rr.uniform(.7, 1.0), col, rr); n += 1
        n and print('tile', s.I, s.J, 'headstones', n)
# yellow box junctions seen in the street pictures: middle, the way the road runs, half its length and half its width
YBOX = [((627.2, 111.), (.215, .977), 7.4, 2.85), ((532.9, 851.), (.285, .958), 7.0, 3.3)]
def yboxes(s):
    for c, u, a, b in YBOX:
        if NIGHT or not s.box.buffer(12).contains(Point(c)): continue
        c = np.array(c); u = np.array(u); v = np.array([-u[1], u[0]]); R_ = [c + u * x * a + v * y * b for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; Q = Polygon(R_); L_ = [(R_[i], R_[(i + 1) % 4]) for i in range(4)]
        for sg in (1, -1):
            for k in np.arange(-(a + b), a + b, 1.55):
                p = c + u * (k - sg * b) - v * b; q = c + u * (k + sg * b) + v * b; [L_.append((np.array(g.coords[0]), np.array(g.coords[-1]))) for g in parts(LineString([p, q]).intersection(Q)) if g.length > .3]
        for p, q in L_:
            n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p) * .07; m = max(1, int(np.linalg.norm(q - p) / 1.2)); [paint(s, [p + (q - p) * i / m - n, p + (q - p) * (i + 1) / m - n, p + (q - p) * (i + 1) / m + n, p + (q - p) * i / m + n], YEL, .45) for i in range(m)]
def medians(s):
    """young trees down the middle strips"""
    for k, (m, l) in enumerate(MEDIANS):
        if not m.intersects(s.big): continue
        r = random.Random(k * 17 + 3); d = 3.
        if k == 4:                                                             # out at Mountblow it is slabbed, with two-armed lamps along it
            s.surf.append(('slab', m, (.33, .32, .295), 2)); d = 6.
            while d < l.length - 3:
                p = l.interpolate(d); q = l.interpolate(d + .5); d += 25.; u = np.array([q.x - p.x, q.y - p.y]) / .5; v = np.array([-u[1], u[0]]); z = np.array([p.x, p.y])
                if not s.inside(*z) or not m.contains(p.buffer(.25)): continue
                h, arm = KL['lamp10d']; y = s.yoff(*z); s.w.put('lamp10d', (z[0], y, z[1]), u, S, S, n=0.); [s.w.lamps.append(np.array([z[0] + v[0] * e * (arm + .28) * S, y + (h + .16) * S - .10, z[1] + v[1] * e * (arm + .28) * S])) for e in (-1, 1)]; s.w.solids.append([[float(z[0] + a), float(z[1] + b)] for a, b in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))])
            continue
        while d < l.length - 2:
            p = l.interpolate(d); h = r.uniform(5.2, 7.8); kd = r.choice([2, 2, 3, 6]); ok_ = r.random() < .9; d += r.uniform(5.2, 6.8)
            if ok_ and s.big.contains(p) and not (DECKF and DECKF['H'].distance(p) < .9) and m.contains(p.buffer(.35)) and all(math.hypot(t[1] - p.x, t[2] - p.y) > 3.4 for t in s.trees): s.trees.append((kd, p.x, p.y, h))
SOLW = ((409.6, 1784.2), (420.6, 1793.8)); SOLAWN = Polygon([(396.6, 1777.4), (403., 1779.8), (406.4, 1783.2), (402.4, 1787.4), (399., 1785.4), (396.4, 1782.2)]).buffer(.8).buffer(-.4)
def solidarity(s):
    """Solidarity Plaza: a white wall with its name on it, a tall grey stone, and four trees on a lawn inside a low black edge"""
    W = s.w; a, b = (np.array(p) for p in SOLW); u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]]); L = np.linalg.norm(b - a) / S
    if s.inside(*((a + b) / 2)) or s.inside(*a):
        y = min(float(s.yoff(*(a + u * L * S * k))) for k in (0, .5, 1)) - .15; F = Frame(W, a, b, y, .01, 'harl', (.64, .64, .62)); F = F if F.N[0] * -.65 + F.N[2] * .76 > 0 else Frame(W, b, a, y, .01, 'harl', (.64, .64, .62))
        if s.inside(*((a + b) / 2)):
            for x0, x1, h in ((0., L * .74, 2.35), (L * .80, L, 1.9)): F.box('harl', x0, x1, 0, h, -.2, .2, (.64, .64, .62), .5, 'flrt', dens=7); F.box('harl', x0, x1, 0, h, -.21, -.2, (.6, .6, .58), .5, 'f', dens=4); W.poly('harl', [F.P(x1, 0, -.2), F.P(x0, 0, -.2), F.P(x0, h, -.2), F.P(x1, h, -.2)], (.62, .62, .60), dirt=.5, dens=5); W.solids.append([[float(v[0]), float(v[2])] for v in (F.P(x0, 0, -.2), F.P(x1, 0, -.2), F.P(x1, 0, .2), F.P(x0, 0, .2))])
            sign3(type('Q', (), dict(w=W))(), F, 'solid', .4, .55, L * .74 - .8, 1.5, .205, .4)
        if s.inside(*a): p = a - u * 1.5 * S if F.P(0, 0, 0)[0] < F.P(1, 0, 0)[0] else a - u * 1.5 * S; y1 = float(s.yoff(*p)) - .15; G = Frame(W, p - u * .5 * S, p + u * .5 * S, y1, .01, 'plain', (.17, .172, .18)); [Q_.box('plain', 0, 1., 0, 7.0, -.6, .0, (.17, .172, .18), .4, 'flrt', dens=6) for Q_ in (G, Frame(W, p + u * .5 * S, p - u * .5 * S, y1, .01, 'plain', (.17, .172, .18)))]; W.solids.append([[float(p[0] + e), float(p[1] + f)] for e, f in ((-.45, -.45), (.45, -.45), (.45, .45), (-.45, .45))])
    if s.inside(*SOLAWN.centroid.coords[0]):
        c = np.array(SOLAWN.exterior.coords); i_ = np.array(SOLAWN.buffer(-.28).exterior.coords); st = lambda q, h: (float(q[0]), float(s.yoff(*q)) + h * S, float(q[1])); BK = (.045, .047, .052)
        for p, q in zip(c, c[1:]): W.poly('plain', [st(p, -.1), st(q, -.1), st(q, .42), st(p, .42)], BK, dirt=.3, dens=7, two=True); z = [SOLAWN.buffer(-.28).exterior.interpolate(SOLAWN.buffer(-.28).exterior.project(Point(k))).coords[0] for k in (p, q)]; W.poly('plain', [st(p, .42), st(q, .42), st(z[1], .42), st(z[0], .42)], BK, dirt=.3, dens=7, two=True); W.poly('plain', [st(z[0], -.1), st(z[1], -.1), st(z[1], .42), st(z[0], .42)], BK, dirt=.3, dens=5, two=True)
        e_ = np.array(SOLAWN.simplify(.25).exterior.coords); [s.w.solids.append([[float(v[0]), float(v[1])] for v in LineString([p, q]).buffer(.10, cap_style=2).exterior.coords[:-1]]) for p, q in zip(e_, e_[1:])]; s.trees[:] = [t for t in s.trees if not SOLAWN.buffer(3).contains(Point(t[1], t[2]))]; s.trees += [(1, 398.6, 1780.4, 8.6), (1, 402.2, 1781.8, 9.4), (1, 401.2, 1785.0, 8.8), (1, 404.6, 1783.6, 8.2)]
def lightpoles(s):
    """the light columns down the middle of the road by the Town Hall: three to an island, grey below and white above"""
    W = s.w; L_ = [r for r in ROADS if r['name'] in ('Dumbarton Road', 'Glasgow Road')]; CN = (.40, .39, .365)
    for p in ((404.6, 1798.8), (420.2, 1810.4), (435.6, 1822.), (451., 1833.4)):
        P_ = Point(p); r = min(L_, key=lambda q: q['line'].distance(P_)); l = r['line']; d = l.project(P_); q = l.interpolate(d); a, b = l.interpolate(max(0, d - 1)), l.interpolate(min(l.length, d + 1)); c = np.array([q.x, q.y])
        if not s.inside(*c): continue
        u = np.array([b.x - a.x, b.y - a.y]); u /= np.linalg.norm(u); v = np.array([-u[1], u[0]]); hl, hw = 4.6 * S, .52 * S; F = Frame(W, c - u * hl + v * hw, c + u * hl + v * hw, s.yoff(*c) - .1, .01, 'plain', CN) if 0 else None
        y0 = min(float(s.yoff(*(c + u * k * hl))) for k in (-1, 0, 1)) - .12; at = lambda a_, b_, y: (*(c + u * a_ + v * b_),) and (float((c + u * a_ + v * b_)[0]), y, float((c + u * a_ + v * b_)[1])); y_ = lambda a_: float(s.yoff(*(c + u * a_)))
        for x0, x1, h in ((-hl, -hl + .8 * S, .34), (-hl + .8 * S, hl - .8 * S, .17), (hl - .8 * S, hl, .34)):
            t0, t1 = y_(x0) + h * S, y_(x1) + h * S; k = [at(x0, -hw, t0), at(x1, -hw, t1), at(x1, hw, t1), at(x0, hw, t0)]; g = [(e[0], y0, e[2]) for e in k]; mt = 'plain'
            W.poly(mt, k[::-1] if np.cross(np.subtract(k[1], k[0]), np.subtract(k[2], k[0]))[1] < 0 else k, CN if h > .2 else (.22, .185, .15), dirt=.4, dens=7); [W.poly(mt, [g[i], g[(i + 1) % 4], k[(i + 1) % 4], k[i]], CN, dirt=.6, dens=6, two=True) for i in range(4)]
        for a_ in (-2.6, 0, 2.6): z = c + u * a_ * S; b0 = y_(a_ * S) + .1; f = lambda h: (float(z[0]), b0 + h * S, float(z[1])); W.cyl('trim', f(0), f(5.0), .125 * S, .115 * S, (.085, .09, .10), 12, dens=7); W.cyl('trim', f(5.0), f(7.7), .112 * S, .10 * S, (.70, .71, .72) if not NIGHT else (.9, .92, 1.), 12, dens=7); W.cyl('trim', f(7.7), f(7.74), .10 * S, .02 * S, (.6, .6, .6), 10, dens=4); NIGHT and W.pts.append((np.array(f(6.5)), (.85, .92, 1.), .9))
        s.w.solids.append([[float(v_) for v_ in c + u * a_ + v * b_] for a_, b_ in ((-hl, -hw), (hl, -hw), (hl, hw), (-hl, hw))])
def cbstuff(s): s.stops, s.sig = [], []; s.water = waters(s); cbays(s); hallst(s); playgrounds(s); hardground(s); barriers(s); graves(s); yboxes(s); medians(s); lightpoles(s); solidarity(s); bridges(s); water(s); railway(s); platforms(s); canalside(s); erskine(s)
# ---- canal, docks and river
_WB = [(q, (lv - 57.5) * S, kd) for q, lv, kd in CWATER]; _WT = STRtree([q for q, _, _ in _WB]); RYL = (WLV - 57.5) * S
def waters(s):
    """[(what of it lies in this tile and just round it, level, kind)]"""
    o = [(_WB[i][0].intersection(s.big), _WB[i][1], _WB[i][2]) for i in _WT.query(s.big, predicate='intersects')]
    if RIVER.intersects(s.big): o.append((RIVER.intersection(s.big), RYL, 'river'))
    return [w for w in o if not w[0].is_empty and newside(*w[0].centroid.coords[0])]
def flat_tri(g, area=30):
    """an outline cut into triangles"""
    out = []
    for q in parts(g, 'Polygon'):
        q = q.simplify(.05)
        if q.area < .3 or q.geom_type != 'Polygon': continue
        V_, E_, hl = [], [], []
        for r_ in [q.exterior, *q.interiors]: k = len(V_); c = list(r_.coords)[:-1]; V_ += c; E_ += [(k + i, k + (i + 1) % len(c)) for i in range(len(c))]
        for r_ in q.interiors: hl.append(Polygon(r_).representative_point().coords[0])
        D_ = dict(vertices=np.array(V_, float), segments=np.array(E_)); hl and D_.update(holes=np.array(hl)); T = triangle.triangulate(D_, f'pqa{area}'); out.append((T['vertices'], T['triangles']))
    return out
def water(s):
    W = s.w; r = random.Random(s.I * 5 + s.J)
    for g, y, kd in s.water:
        big = kd == 'river'
        for v, t in flat_tri(g.intersection(s.box.buffer(.03, join_style=2)), 60 if big else 14):
            P3 = np.stack([v[:, 0], np.full(len(v), y), v[:, 1]], 1); f = np.cross(P3[t[:, 1]] - P3[t[:, 0]], P3[t[:, 2]] - P3[t[:, 0]])[:, 1] < 0; t = np.where(f[:, None], t[:, ::-1], t); W.mesh('river' if big else 'canal').add(P3, Y, np.stack([v[:, 0], -v[:, 1]], 1) * (.35 if big else .6), (.022, .030, .034) if big else (.030, .030, .022), 0, 'g', t)
            B3 = P3 - [0, 1.0 if big else .75, 0]; W.mesh('mud').add(B3, Y, np.stack([v[:, 0], -v[:, 1]], 1), (.045, .040, .032), .6, 'g', t)
        # the bank or quay: a wall from the land's edge down into the water, coped where it's a quay
        for l in parts(g.boundary.difference(s.big.boundary.buffer(.3)).intersection(s.box.buffer(.02))):
            c = np.array(segmentize(l, 3.).coords)[:, :2]; hi = np.array([s.yoff(*p) for p in c]); quay = big and np.median(hi) > y + 1.1 * S; mat, col = ('plain', V((.24, .235, .22), r, .1)) if quay else ('rubble2', V((.135, .115, .085), r, .15))
            for a, b, ya, yb in zip(c, c[1:], hi, hi[1:]):
                if np.linalg.norm(b - a) < .04: continue
                m = (a + b) / 2; u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]]); wet = g.contains(Point(m + n * .12)); n = n if wet else -n; ya, yb = max(ya, y + .05), max(yb, y + .05); lo_ = y - .8; q = [(a[0], lo_, a[1]), (b[0], lo_, b[1]), (b[0], yb, b[1]), (a[0], ya, a[1])]; nv = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); q = q if nv[0] * n[0] + nv[2] * n[1] > 0 else q[::-1]; W.poly(mat, q, col, None, .8, dens=3)
                if quay:
                    e = [a + n * .04, b + n * .04, b - n * .55, a - n * .55]; z = [(p[0], h + .035, p[1]) for p, h in zip(e, (ya, yb, yb, ya))]; z = z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1]; W.poly('plain', z, (.33, .32, .30), None, .5, dens=4); z = [(e[0][0], ya - .16, e[0][1]), (e[1][0], yb - .16, e[1][1]), (e[1][0], yb + .035, e[1][1]), (e[0][0], ya + .035, e[0][1])]; nv = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); z = z if nv[0] * n[0] + nv[2] * n[1] > 0 else z[::-1]; W.poly('plain', z, (.33, .32, .30), None, .5, dens=4)
            ln = LineString(c)
            if quay:
                k = len(c) // 2; e = (c[-1] - c[0]) / (np.linalg.norm(c[-1] - c[0]) + 1e-9) if len(c) < 3 else (c[k] - c[k - 1]) / (np.linalg.norm(c[k] - c[k - 1]) + 1e-9); m = (c[k] + c[k - 1]) / 2; sd = 'left' if not g.contains(Point(m + np.array([-e[1], e[0]]) * .2)) else 'right'
                for q in parts(ln.parallel_offset(.75, sd) if ln.length > 3 else LineString()): q.length > 2 and s.panels('guard', [np.array(p) for p in q.coords], 1.1, 2.)
            else: W.solids.append([list(map(float, p)) for p in ln.simplify(.2).coords])
# ---- the railway: ballast, sleepers, rails, wires, and a fence each side
PLATS = [(Polygon(W2(r[3])).buffer(0) if len(r[3]) > 3 and r[3][0] == r[3][-1] else LineString(W2(r[3])).buffer(1.6, cap_style=2), r[2]) for r in cbmap.RAW if r[0] == 'w' and (r[2].get('railway') == 'platform' or r[2].get('public_transport') == 'platform' and r[2].get('train') == 'yes') and len(r[3]) > 1]; PLATS = [q for q in PLATS if q[0].area > 20]; _PLT = STRtree([q for q, _ in PLATS]) if PLATS else None
_RLT = STRtree([r['line'] for r in RAIL])
def railh(l, d, br=None): p = l.interpolate(d); return (deckline(br, d) if br is not None else hgt.h1(p.x, p.y) + .10)
def railway(s):
    W = s.w; near = [RAIL[i] for i in _RLT.query(s.big, predicate='intersects') if not RAIL[i]['tun']]
    if not near: return
    BD = {b['id']: b for b in SP.BRIDGES}; r = random.Random(s.I * 9 + s.J); ST2 = (.23, .16, .115); g_ = .7175 * S
    for t in near:
        l = t['line']; b = BD.get(t['id']) if t['br'] else None
        if t['br'] and b is None: continue
        dd, yy = zip(*deck_of(b)) if b else (None, None); g0_ = (b.get('grown') or [0.])[0] if b else 0.; H_ = (lambda d, g0_=g0_, dd=dd, yy=yy: float(np.interp(d + g0_, dd, yy)) + .02) if b else (lambda d, l=l: rail_y(*l.interpolate(d).coords[0][:2]))
        n = max(1, int(l.length / 1.6)); D_ = np.linspace(0, l.length, n + 1); sec = []
        for d in D_: p, u, nn = off(l, d); sec.append((p, u, nn, H_(d)))
        for (p0, u0, n0, y0), (p1, u1, n1, y1) in zip(sec, sec[1:]):
            if not s.inside(*((p0 + p1) / 2)): continue
            for sg in (1, -1):                                                  # two rails: running face, top and back
                o0, o1 = p0 + n0 * g_ * sg, p1 + n1 * g_ * sg; h = .165 * S + .06; w = .036 * S
                for (a, c, za, zc), nm in (((-w, w, h, h), 'steel'), ((w, w, 0, h), 'rust'), ((-w, -w, h, 0), 'rust')):
                    q = [(o0[0] + n0[0] * a, y0 + za, o0[1] + n0[1] * a), (o1[0] + n1[0] * a, y1 + za, o1[1] + n1[1] * a), (o1[0] + n1[0] * c, y1 + zc, o1[1] + n1[1] * c), (o0[0] + n0[0] * c, y0 + zc, o0[1] + n0[1] * c)]; nv = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); want = np.array([0, 1, 0]) if nm == 'steel' else np.array([n0[0], 0, n0[1]]) * (1 if a > 0 else -1); q = q if nv @ want > 0 else q[::-1]; W.poly('trim', q, (.42, .43, .45) if nm == 'steel' else (.15, .085, .05), None, .2, dens=2, occ=False)
        for d in np.arange(.4, l.length, .92):                                   # concrete sleepers, a little wider apart than life
            p, u, nn = off(l, d)
            if not s.inside(*p): continue
            y = H_(d) + .055; e = [p + nn * a * 1.25 * S + u * c * .13 * S for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; q = [(k[0], y, k[1]) for k in e]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1]; W.poly('plain', q, V((.30, .29, .265), r, .12), None, .5, dens=2, occ=False)
        # overhead line: a mast every 45 m on the outside, and the wire
        if t['tag'].get('electrified', 'contact_line') in ('contact_line', 'yes') and not t['br']:
            y_ = lambda d, h: H_(d) + h * S; tw = [o for o in near if o is not t and o['line'].distance(l.interpolate(.5, normalized=True)) < 5.5]
            OV = [q for q in (SP.BRIDGES[i] for i in BRT.query(l)) if q['k'] != 'rail' and q['l'].crosses(l)]; ovh = unary_union([q['l'].buffer(q['half'] + .6, cap_style=2) for q in OV]) if OV else None      # the wires dip to pass under a bridge
            def lid_(p, h):
                y = 1e9
                for q in OV:
                    k = q['l'].distance(Point(p)) - q['half']
                    if k < 15: dd_, yy_ = zip(*deck_of(q)); y = min(y, float(np.interp(q['l'].project(Point(p)), dd_, yy_)) - (.28 if q['k'] == 'foot' else .9) * S - (.10 if h > 5 else .30) + max(0, k - .4) * .30)
                return y
            for d in np.arange(9., l.length - 2, 32.):
                p, u, nn = off(l, d); sd = 1
                if ovh and ovh.distance(Point(p)) < 1.5: continue
                if tw: k = min(tw, key=lambda o: o['line'].distance(Point(p))); z = k['line'].interpolate(k['line'].project(Point(p))); sd = -1 if (np.array([z.x, z.y]) - p) @ nn > 0 else 1
                a = p + nn * sd * 2.35
                if s.inside(*a) and not HP.contains(Point(a)) and not P['BL'].contains(Point(a)):
                    g0 = s.yoff(*a) - .2; top = y_(d, 6.6); W.cyl('trim', (a[0], g0, a[1]), (a[0], top, a[1]), .10 * S, .085 * S, (.33, .34, .35), 6, dens=2); e = p + nn * sd * -.12; W.cyl('trim', (a[0], y_(d, 5.9), a[1]), (e[0], y_(d, 6.15), e[1]), .035 * S, .03 * S, (.33, .34, .35), 5, dens=2); W.cyl('trim', (a[0], y_(d, 5.0), a[1]), (e[0], y_(d, 4.78), e[1]), .03 * S, .025 * S, (.33, .34, .35), 5, dens=2); W.solids.append([[float(a[0] + i), float(a[1] + j)] for i, j in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))])
            for h, w in ((4.75, .012), (6.1, .014)):
                for d in [d for a in np.arange(0, l.length, 8.) for d in ([a] if not ovh or ovh.distance(l.interpolate(min(a + 4, l.length))) > 15 else np.arange(a, min(a + 8, l.length), 1.))]:
                    e = min(l.length, d + (8. if d % 8 < 1e-6 and (not ovh or ovh.distance(l.interpolate(min(d + 4, l.length))) > 15) else 1.)); p0, _, _ = off(l, d); p1, _, _ = off(l, e); sag = (lambda q: -.55 * math.sin(((q - 9.) % 32.) / 32. * math.pi)) if h > 5 else (lambda q: 0.)
                    if s.inside(*((p0 + p1) / 2)): W.cyl('trim', (p0[0], min(y_(d, h + sag(d)), lid_(p0, h)), p0[1]), (p1[0], min(y_(e, h + sag(e)), lid_(p1, h)), p1[1]), w, w, (.10, .09, .085), 3, dens=1, occ=False)
    # fence, where nothing crosses
    bd = RAILP.intersection(s.big.buffer(6)).buffer(1.7).boundary.intersection(s.big).difference(unary_union([HARD.buffer(.6), unary_union([PLATS[i][0].buffer(3.) for i in _PLT.query(s.big)] or [Polygon()]) if _PLT else Polygon(), P['BL'].buffer(.6), unary_union([b['l'].buffer(b['half'] + 1.2) for b in (SP.BRIDGES[i] for i in BRT.query(s.big))] or [Polygon()])] + [g.buffer(.5) for g, _, _ in s.water] + [t['line'].intersection(s.big.buffer(8)).buffer(2.3, cap_style=2) for t in near])) if not RAILP.is_empty else Polygon()
    bd = bd.difference(wayin(bd))
    for q in parts(bd):
        if q.length > 2.5: s.panels('palis', [np.array(z) for z in q.simplify(.3).coords], 1.8, 2.75, (.33, .335, .34))
def platforms(s):
    if not _PLT: return
    W = s.w
    for i in _PLT.query(s.big):
        g, tg = PLATS[i]
        for q in parts(g.buffer(0), 'Polygon'):
            c0 = q.centroid; k = min(RAIL, key=lambda r: r['line'].distance(c0)); y = float(np.median([hgt.h1(*k['line'].interpolate(k['line'].project(Point(p))).coords[0][:2]) for p in list(q.exterior.coords)[::3]])) + .95 * S; f = q.intersection(s.box)
            for v, t in flat_tri(f, 12): P3 = np.stack([v[:, 0], np.full(len(v), y), v[:, 1]], 1); fl = np.cross(P3[t[:, 1]] - P3[t[:, 0]], P3[t[:, 2]] - P3[t[:, 0]])[:, 1] < 0; t = np.where(fl[:, None], t[:, ::-1], t); W.mesh('pave2').add(P3, Y, np.stack([v[:, 0], -v[:, 1]], 1), (.17, .165, .155), .5, 'g', t)
            c = list(q.exterior.coords); ccw = q.exterior.is_ccw
            for a, b in zip(c, c[1:]):
                a, b = np.array(a), np.array(b); L = np.linalg.norm(b - a)
                if L < .1: continue
                u = (b - a) / L; n = np.array([u[1], -u[0]]) * (1 if ccw else -1); m_ = max(1, int(L / 6)); tr = k['line'].distance(Point((a + b) / 2)) < 2.4 and L > 6
                for j in range(m_):
                    p, e = a + (b - a) * j / m_, a + (b - a) * (j + 1) / m_
                    if not s.inside(*((p + e) / 2)): continue
                    hang = hgt.h1(*((p + e) / 2 + n * .4)) < y - 2.6 or hgt.h1(*((p + e) / 2 - n * .4)) < y - 2.6; dp_ = .38 if hang else 1.4; z = [(p[0], y - dp_ * S, p[1]), (e[0], y - dp_ * S, e[1]), (e[0], y, e[1]), (p[0], y, p[1])]; nv = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); z = z if nv[0] * n[0] + nv[2] * n[1] > 0 else z[::-1]; W.poly('plain' if hang else 'brick', z, (.12, .12, .125) if hang else (.23, .15, .11), None, .7, dens=4)
                    if tr:
                        for o, w, col in ((.06, .30, (.44, .43, .40)), (.95, .10, (.55, .36, .075))): z = [(x[0], y + .012, x[1]) for x in (p - n * o * S, e - n * o * S, e - n * (o + w) * S, p - n * (o + w) * S)]; z = z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1]; W.poly('paint', z, col, None, .3, dens=2)
            for v, t in flat_tri(f, 40):                                       # what you see from the street where it's carried over
                P3 = np.stack([v[:, 0], np.full(len(v), y - .38 * S), v[:, 1]], 1); hg = np.array([hgt.h1(*q_) < y - 2.6 for q_ in v[t].mean(1)]); t = t[hg]
                if len(t): fl = np.cross(P3[t[:, 1]] - P3[t[:, 0]], P3[t[:, 2]] - P3[t[:, 0]])[:, 1] > 0; t = np.where(fl[:, None], t[:, ::-1], t); W.mesh('plain').add(P3, -Y, np.stack([v[:, 0], v[:, 1]], 1), (.10, .10, .105), .4, 'g', t)
            W.decks.append(([list(map(float, p)) for p in q.simplify(.2).exterior.coords[:-1]], float(y)))
            stationfit(s, q, k['line'], y)
STN_ = {'Singer': (500, 1290), 'Clydebank': (565, 1843), 'Dalmuir': (-440, 935), 'Drumry': (1384, 1520), 'Yoker': (1310, 2445), 'Kilpatrick': (-1595, -20)}
def stationfit(s, q, line, y):
    """lamps, name boards, a shelter and benches along a platform"""
    W = s.w; c0 = q.centroid; nm = min(STN_, key=lambda n: math.dist(STN_[n], (c0.x, c0.y)))
    if math.dist(STN_[nm], (c0.x, c0.y)) > 160 or q.area < 90: return
    # the platform's own middle line, followed by walking its track
    a, e = sorted((line.project(Point(p)) for p in q.exterior.coords))[::len(q.exterior.coords) - 1]; n = max(2, int((e - a) / 9.5)); 
    for i in range(n):
        d = a + (e - a) * (i + .5) / n; p, u, nn = off(line, d); sd = 1 if q.distance(Point(p + nn * 2.2)) < q.distance(Point(p - nn * 2.2)) else -1; v = nn * sd; w = next((o for o in np.arange(6.5, 1.2, -.15) if q.contains(Point(p + v * o))), None)
        if w is None or w < 1.9: continue
        b = p + v * (w - .32); f = -v; U_ = np.array([f[1], -f[0]])
        if not s.inside(*b): continue
        if i % 2 == 0: h, arm = KL['lamp6']; W.put('lamp6', (b[0], y, b[1]), U_, S, S, n=0.); W.lamps.append(np.array([b[0] + f[0] * (arm + .28) * S, y + (h + .16) * S - .10, b[1] + f[1] * (arm + .28) * S])); W.solids.append([[float(b[0] + i_), float(b[1] + j_)] for i_, j_ in ((-.09, -.09), (.09, -.09), (.09, .09), (-.09, .09))])
        elif i % 4 == 1:
            F = Frame(W, b - U_ * 1.05 * S, b + U_ * 1.05 * S, y, .01, 'trim', (.70, .72, .74)); [W.cyl('trim', F.P(x, 0, 0), F.P(x, 2.55, 0), .05 * S, .05 * S, (.20, .21, .30), 6, dens=5) for x in (.08, 2.02)]
            for z_ in (F, Frame(W, b + U_ * 1.05 * S, b - U_ * 1.05 * S, y, .01, 'trim', (.70, .72, .74))): z_.box('trim', 0, 2.1, 1.75, 2.38, 0, .04, (.70, .72, .74), .2, 'flrtu', dens=6); 'stn:' + nm in SG2 and signfit2(None, z_, 'stn:' + nm, .06, 1.86, 1.98, .40, .045, .25)
        elif i == n // 2 or i == n // 2 + 1: g_ = p + v * (w - .75); W.put('busshel', (g_[0], y, g_[1]), U_, S, S, n=0.); NIGHT and W.pts.append((np.array([g_[0], y + 1.45, g_[1]]), (1, .92, .78), 1.0)); W.solids.append([list(map(float, g_ + U_ * i_ * 1.42 + -f * j_)) for i_, j_ in ((-1, .40), (1, .40))])
        else: W.put('bench', (b[0] + f[0] * .3, y, b[1] + f[1] * .3), U_, S, S, n=0.)

# ---- the canal at the shopping centre: the swept canopy over its bridge, the bandstand, and the chip boat
def _up(q): return q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1]
def canalside(s):
    W = s.w; r = random.Random(7)
    for rd in ROADS:                                                       # the bar railing along Kilbowie Road, above the shopping centre's yard
        if rd['name'] != 'Kilbowie Road' or not rd['new'] or not rd['line'].intersects(s.big): continue
        c = np.array(rd['line'].coords)[:, :2]; c = c if c[-1][1] > c[0][1] else c[::-1]; l = LineString(c).intersection(sbox(500, 1392, 600, 1640))
        for q in parts(l):
            if q.length < 4: continue
            o = q.parallel_offset(rd['w'] + 1.95 * S + .22, 'left'); o = o.difference(unary_union([sbox(500, 1422, 620, 1449), P['BL'].buffer(1.)] + [z['line'].buffer(z['w'] + 2.6) for z in ROADS if z is not rd and z['name'] != 'Kilbowie Road' and z['line'].distance(q) < 8] + [h_.buffer(l_ + .5) if not isinstance(h_, (int, float, str)) else Point(0, 0) for h_, l_ in []]))
            for e in parts(o.intersection(s.box.buffer(1.))): e.length > 2 and s.panels('guard', [np.array(p) for p in e.simplify(.05).coords], 1.1, 2.)
    b = next((b for b in SP.BRIDGES if b['id'] == 118929627), None)
    if b is not None and s.inside(*b['l'].interpolate(.5, normalized=True).coords[0]):
        l = b['l']; c = np.array(l.interpolate(.5, normalized=True).coords[0]); u = np.subtract(l.coords[-1], l.coords[0]); u /= np.linalg.norm(u); n = np.array([-u[1], u[0]]); y = (b['h'][1] - 57.5) * S; P_ = lambda a, h, o: (c[0] + (u[0] * a + n[0] * o) * S, y + h * S, c[1] + (u[1] * a + n[1] * o) * S); DK, WH = (.06, .065, .075), (.70, .71, .72); C_ = lambda a, e, r0, r1, col=DK, k=8: W.cyl('trim', P_(*a), P_(*e), r0 * S, r1 * S, col, k, dirt=.3, dens=4)
        top = (0, 10.6, 0)
        for sa in (-1, 1):
            for so in (-1, 1): C_((sa * 5.6, 0, so * 2.9), (sa * .35, 6.4, so * .25), .26, .22); 
            N = 9; wing = [(sa * (1.0 + 16.5 * i / N), 4.7 + 1.55 * (i / N) ** 1.5, 2.6 - .9 * i / N) for i in range(N + 1)]
            for (a0, h0, w0), (a1, h1, w1) in zip(wing, wing[1:]):
                q = [P_(a0, h0, -w0), P_(a1, h1, -w1), P_(a1, h1, w1), P_(a0, h0, w0)]; W.poly('trim', _up(q), WH, None, .3, dens=4); W.poly('trim', _up(q)[::-1], (.62, .63, .64), None, .2, dens=4)
                for so in (-1, 1): C_((a0, h0 - .06, so * w0), (a1, h1 - .06, so * w1), .13, .13, DK, 6)
                C_((a0, h0 - .12, -w0), (a0, h0 - .12, w0), .07, .07, DK, 5)
            for i in (4, 9): a, h, w = wing[i]; [C_(top, (a, h, so * w), .028, .028, (.30, .31, .32), 4) for so in (-1, 1)]
        for so in (-1, 1): C_((0, 6.3, so * .25), top, .20, .10)
        NIGHT and [W.pts.append((np.array(P_(a, 4.3, 0)), (.80, .92, 1.), 1.3)) for a in (-11, -4, 4, 11)]
    # the chip boat: a broad steel barge in the basin
    bp = np.array([707., 1692.]); g = next((g for g, yy, kd in s.water if kd != 'river' and g.distance(Point(bp)) < 9), None)
    if g is not None and s.inside(*bp):
        yy = next(yy for g_, yy, kd in s.water if g_ is g); L_ = g.boundary; k = g.buffer(-2.9); k = max(parts(k, 'Polygon'), key=lambda z: -z.distance(Point(bp)), default=None)
        if k is not None:
            z = nearest(k, bp); e0 = L_.project(Point(z)); a, e = L_.interpolate(max(0, e0 - 5)), L_.interpolate(e0 + 5); u = np.array([e.x - a.x, e.y - a.y]); u /= np.linalg.norm(u); z = np.array(z); H_, BL, WH = 17., (.025, .06, .15), (.66, .665, .66); w = 2.5; n = np.array([-u[1], u[0]]); P_ = lambda a, h, o: (z[0] + (u[0] * a + n[0] * o) * S, yy + h * S, z[1] + (u[1] * a + n[1] * o) * S)
            hull = [(-H_ / 2, -w * .82), (H_ / 2 - 2.6, -w), (H_ / 2 - .6, -w * .55), (H_ / 2, 0), (H_ / 2 - .6, w * .55), (H_ / 2 - 2.6, w), (-H_ / 2, w * .82)]; m_ = len(hull)
            for i in range(m_):
                (a0, o0), (a1, o1) = hull[i], hull[(i + 1) % m_]; q = [P_(a0, -.5, o0 * .9), P_(a1, -.5, o1 * .9), P_(a1, .95, o1), P_(a0, .95, o0)]; nv = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); md = np.array([(a0 + a1) / 2, (o0 + o1) / 2]); ov = u * md[0] + n * md[1]; q = q if nv[0] * ov[0] + nv[2] * ov[1] > 0 else q[::-1]; W.poly('trim', q, BL, None, .5, dens=6); W.cyl('trim', P_(a0, .97, o0), P_(a1, .97, o1), .06 * S, .06 * S, (.60, .12, .08), 5, dens=5)
            W.poly('plain', _up([P_(a, .9, o) for a, o in hull]), (.28, .24, .19), None, .5, dens=5); a0, a1, w2 = -H_ / 2 + 1.2, H_ / 2 - 3.6, w - .55; cor = [np.array(P_(a, 0, o))[[0, 2]] for a, o in ((a0, -w2), (a1, -w2), (a1, w2), (a0, w2))]; ar = sum(cor[i][0] * cor[(i + 1) % 4][1] - cor[(i + 1) % 4][0] * cor[i][1] for i in range(4)); cor = cor if ar < 0 else cor[::-1]; ctx = type('C', (), {})(); ctx.w = W; ctx.r = r; ctx.rn = r; ctx.doors = []
            for i in range(4):
                F = Frame(W, cor[i], cor[(i + 1) % 4], yy + .9 * S, 2.7, 'trim', WH, .3, 7); F.lo = 0; F.box('trim', 0, F.W, 2.35, 2.62, 0, .05, (.60, .08, .06), .3, 'ftu', dens=6)
                if F.W > 6: [glaze(ctx, F, x, .85, 1.7, 1.15, 2, 'icafe', .7, (.05, .06, .12), lc=WRM) for x in np.arange(.8, F.W - 2.4, 2.4) if abs(x + .85 - F.W / 2) > 2.6]; F.box('trim', F.W / 2 - 2.5, F.W / 2 + 2.5, .75, 1.75, 0, .05, (.025, .06, .15), .2, 'flrtu', dens=6); signfit2(None, F, 'McMonagles Fish & Chips', F.W / 2 - 2.4, .8, 4.8, .9, .055, .75); lights(ctx, F, .1, F.W - .1, 2.72, .05)
                F.finish()
            W.poly('trim', _up([(p[0], yy + 3.6 * S, p[1]) for p in cor]), (.50, .51, .52), None, .4, dens=5); W.cyl('trim', P_(a1 - 1, 3.55, 0), P_(a1 - 1, 5.6, 0), .24 * S, .22 * S, (.60, .08, .06), 10, dens=6); NIGHT and W.pts.append((np.array(P_(0, 3.2, w + 1.2)), (1, .78, .48), 1.5))
def nearest(g, p):
    from shapely.ops import nearest_points as _np2
    a = _np2(g, Point(p))[0]; return a.x, a.y

# ---- lit paths and the pedestrian streets in the centre
LITP = [(LineString(W2(p)), g.get('highway')) for t, i, g, p in cbmap.RAW if t == 'w' and len(p) > 1 and g.get('highway') in ('footway', 'path', 'cycleway', 'pedestrian', 'service', 'steps') and (g.get('lit') == 'yes' or g['highway'] == 'pedestrian') and g.get('tunnel') != 'yes' and g.get('bridge') != 'yes' and g.get('footway') not in ('crossing',)]
_LPT = STRtree([l for l, _ in LITP])
CPKS = [Polygon(W2(p)).buffer(0) for t, i, g, p in cbmap.RAW if t == 'w' and len(p) > 3 and g.get('amenity') == 'parking' and g.get('parking') not in ('multi-storey', 'underground', 'street_side', 'lane')]; CPKS = [q for q in CPKS if q.area > 900]; _CKT = STRtree(CPKS)
def parklamps(s):
    """tall twin-headed masts over the big car parks"""
    W = s.w; CL = s.CL; put = [np.array([l[0], l[2]]) for l in W.lamps]
    for k in sorted(int(i) for i in _CKT.query(s.big, predicate='intersects')):
        g = CPKS[k]; x0, z0, x1, z1 = g.bounds; nx, nz = max(1, round((x1 - x0) / 30)), max(1, round((z1 - z0) / 30))
        for i in range(nx):
            for j in range(nz):
                c = np.array([x0 + (x1 - x0) * (i + .5) / nx, z0 + (z1 - z0) * (j + .5) / nz])
                if not g.contains(Point(c)): continue
                for a in range(60):
                    q = c + np.array([math.cos(a * 2.4), math.sin(a * 2.4)]) * .9 * math.sqrt(a); pt = Point(q)
                    if a == 0 and not s.inside(*q): break
                    if s.inside(*q) and newside(*q) and not s.rp.intersects(pt.buffer(.3)) and P['BL'].distance(pt) > 2 and CL.hit(pt.buffer(.22)) is None and not any(np.hypot(*(z - q)) < 15 for z in put):
                        h, arm = KL['lamp10d']; u = np.array([1., 0.]); y = s.yoff(*q); W.put('lamp10d', (q[0], y, q[1]), u, S, S, n=0.); [W.lamps.append(np.array([q[0], y + (h + .16) * S - .10, q[1] + e * (arm + .28) * S])) for e in (1, -1)]; W.solids.append([[float(q[0] + a_), float(q[1] + b_)] for a_, b_ in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))]); put.append(q); break
def pathlamps(s):
    parklamps(s)
    W = s.w; r = random.Random(s.I * 31 + s.J * 7); CL = s.CL; put = [np.array([l[0], l[2]]) for l in W.lamps]
    for k in sorted(int(i) for i in _LPT.query(s.big, predicate='intersects')):
        l, hw = LITP[k]; w = {'pedestrian': 2.4, 'service': 1.7}.get(hw, 1.05); step = 19. if hw == 'pedestrian' else 24.; d = 5. + (k * 7 % 11) * .7; sd = 1 if k % 2 else -1
        while d < l.length - 1.5:
            p, u, n = off(l, d); done = 0
            for e in (sd, -sd):
                q = p + n * e * (w + .35)
                if not s.inside(*q): continue
                if not newside(*q) or P['BL'].distance(Point(q)) < .5 or s.rp.contains(Point(q)) or any(np.hypot(*(z - q)) < 11 for z in put) or CL.hit(Point(q).buffer(.14)) is not None or any(g.distance(Point(q)) < .8 for g, _, _ in s.water) or RAILP.distance(Point(q)) < 1.5: continue
                v = -n * e; U_ = np.array([v[1], -v[0]]); y = s.yoff(*q); h, arm = KL['lamp6']; W.put('lamp6', (q[0], y, q[1]), U_, S, S, n=0.); W.lamps.append(np.array([q[0] + v[0] * (arm + .28) * S, y + (h + .16) * S - .10, q[1] + v[1] * (arm + .28) * S])); W.solids.append([[float(q[0] + a), float(q[1] + b)] for a, b in ((-.08, -.08), (.08, -.08), (.08, .08), (-.08, .08))]); put.append(q); done = 1; break
            sd = -sd; d += step if done else 4.

# ---- paving: stone slabs at the town cross, the square by the canal, and the ground in front of shops
SLABC = (.335, .285, .225)
CROSS_ = LineString([(331, 1724), (382, 1764), (474, 1858), (600, 1954), (700, 2042)]).buffer(21, cap_style=2).union(LineString([(476, 1868), (492, 1794)]).buffer(16, cap_style=2))
PLAZA = [(Polygon([(393.5, 1774.6), (404, 1778), (409.5, 1781.2), (427, 1796.6), (427, 1803), (421.5, 1807), (402, 1791), (393.5, 1784)]).difference(Polygon([(396.6, 1777.4), (403., 1779.8), (406.4, 1783.2), (402.4, 1787.4), (399., 1785.4), (396.4, 1782.2)]).buffer(.35)), (.335, .285, .225)), (Polygon([(566, 1657.5), (606, 1664.5), (600, 1704), (590, 1716), (562, 1700), (540, 1668), (545, 1655)]), (.30, .285, .255)), (Polygon([(571, 1630), (617, 1639), (641, 1641), (638.5, 1658), (607, 1652), (572, 1643)]), (.33, .305, .265))]
def _aprons():
    o = []
    for b in bld.BLD:
        if not b.get('new'): continue
        u = b['cb'].get('use'); a = b['poly'].area / S / S; t = b.get('tn') or {}
        if t.get('shops') or u == 'wshop': o.append((b['poly'].buffer(6.5), 'slab' if CROSS_.distance(b['poly']) < 6 else 'pave', SLABC if CROSS_.distance(b['poly']) < 6 else GCOL['pave']))
        elif b['id'] in (1093253443, 401027701, 1200330579, 229203385): o.append((b['poly'].buffer(5.5), 'mono' if b['id'] == 401027701 else 'pave', (.22, .105, .08) if b['id'] == 401027701 else GCOL['pave']))
        elif b['id'] in (897327718, 118929633): o.append((b['poly'].buffer(8.), 'tar', GCOL['tar']))
        elif b['kind'] == 'cretail': o.append((b['poly'].buffer(4. if a > 900 else 5.), 'pave', GCOL['pave']))
        elif b['id'] in PUBS: o.append((b['poly'].buffer(3.5), 'pave', GCOL['pave']))
    return o
APR = _aprons(); _APT = STRtree([q[0] for q in APR])
_HB = next((b['poly'] for b in bld.BLD if b['id'] == 235515072), None); _HL = unary_union([r['line'] for r in ROADS if r['name'] == 'Hall Street' and _HB is not None and r['line'].distance(_HB) < 20] or [Polygon()])
HALLP = _HL.buffer(13.).intersection(_HB.buffer(12.5)).difference(unary_union([P['BL'], ROADP])).buffer(-.02) if _HB is not None else Polygon(); HALLR = ROADP.intersection(_HL.buffer(4.)).intersection(_HB.buffer(17.)) if _HB is not None else Polygon()
CROSSP = unary_union([b['poly'].buffer(6.8 if b['id'] == 235515075 else 5.) for b in bld.BLD if b['id'] in (235515075, 235515084, 235515079)] or [Polygon()]).difference(unary_union([P['BL'], ROADP, HALLP.buffer(.02)]))
JUNCP = LineString([(381, 1778), (396, 1789.6)]).buffer(10., cap_style=2).intersection(ROADP)
HALLK = _HL.buffer(13.).intersection(_HB.buffer(15.)) if _HB is not None else Polygon()
def hallst(s):
    """Hall Street beside the Town Hall: flags to the walls, no trees"""
    for z, k in ((HALLP, (.285, .245, .195)), (CROSSP, SLABC)):
        g = z.intersection(s.box.buffer(12)); g.is_empty or s.surf.append(('slab', g, k, 5))
def paving(s, cl):
    """[(before the roads)], [(after the footpaths)] as (surface, outline, colour)"""
    if not s.big.intersects(NEWR): return [], [], []
    a = [('slab', cl(g), c) for g, c in PLAZA if g.intersects(s.big)] + ([('mono', cl(HALLR), (.265, .225, .185))] if HALLR.intersects(s.big) else []) + ([('mono', cl(JUNCP.difference(HALLR)), (.285, .215, .165))] if JUNCP.intersects(s.big) else []); m = [('slab', cl(s.pavb.intersection(CROSS_)), SLABC)] if CROSS_.intersects(s.big) else []; HALLP.intersects(s.big) and m.append(('slab', cl(s.pavb.intersection(HALLK)), (.285, .245, .195)))
    return a, m, [(APR[i][1], cl(APR[i][0]).difference(RAILP.intersection(s.big).buffer(1.3)), APR[i][2]) for i in sorted(int(k) for k in _APT.query(s.big))]
