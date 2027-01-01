# ================================================= what stands in the streets besides houses: car parks, stops, plates, play parks, the roundabout
_poly = lambda k, v: [Polygon(W2(rings(g)[0])).buffer(0) for t, i, tg, g in D if t == 'w' and tg.get(k) == v and len(rings(g)[0]) > 3]
_node = lambda: [(tg, (wx(g[1]), wz(g[0])) if isinstance(g[0], (int, float)) else (wx(g[0][1]), wz(g[0][0]))) for t, i, tg, g in D if t == 'n']
PARK, SCHOOL, NODES = _poly('amenity', 'parking'), _poly('amenity', 'school'), _node(); BLP = prep(P['BL'].buffer(.3)); BL5 = prep(P['BL'].buffer(.6)); BL0 = prep(P['BL']); near_ = lambda g, k=4: P['BL'].intersection(g.buffer(k)); ZN2 = prep(ZONE.buffer(2)); _pc = {}
def once(k, f):
    if k not in _pc: _pc[k] = f()
    return _pc[k]
BLEACH = _poly('leisure', 'bleachers')
RAB = [Polygon(r['line'].coords) for r in ROADS if r['loop'] and r['line'].is_ring] or [unary_union([r['line'] for r in ROADS if r['loop']]).convex_hull]
SPB = {b['kind'][3:]: b for b in bld.BLD if b['kind'].startswith('sp_') and FULL.contains(Point(*b['cen']))}
def mrr(p): q = np.array(p.minimum_rotated_rectangle.exterior.coords)[:4]; a, b = q[1] - q[0], q[2] - q[1]; (a, b) = (a, b) if np.linalg.norm(a) >= np.linalg.norm(b) else (b, a); return q.mean(0), a / np.linalg.norm(a), np.linalg.norm(a), np.linalg.norm(b)
def bframe(s, p, u, y, mat='trim', col=(.03, .03, .033), w=1.): u = np.asarray(u, float) / np.linalg.norm(u); p = np.asarray(p, float); f = Frame(s.w, p - u * w / 2 * S, p + u * w / 2 * S, y, 1, mat, col); return f
def tsheet(s, f, n, u0, v0, u1, v1, d, lit=0., both=False):
    a = SG[n]; k = (lit,) * 3 if NIGHT else (0, 0, 0); uv = [(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])]; f.q('sign', u0, v0, u1, v1, d, k, 0, uv=uv, dens=12)
    if both: s.w.poly('sign', [f.P(u1, v0, -d), f.P(u0, v0, -d), f.P(u0, v1, -d), f.P(u1, v1, -d)], k, uv=uv, dens=12)
def panel(s, p, u, n, w, v, h, col=(.03, .03, .033), legs=True, lit=0., both=True, t=.03, leg=(.10, .10, .105)):
    """a sign board on two legs; u runs to the reader's right"""
    if not s.inside(*p): return
    p0 = np.asarray(p, float); e = np.asarray(u, float) / np.linalg.norm(u); v_ = np.array([-e[1], e[0]]); CL = Clash(s); p = next((p0 + v_ * a + e * b for a, b in sorted(((a, b) for a in np.arange(-1.2, 1.21, .2) for b in (0, .6, -.6, 1.2, -1.2)), key=lambda q: abs(q[0]) + abs(q[1])) if CL.hit(LineString([p0 + v_ * a + e * (b - w * S / 2), p0 + v_ * a + e * (b + w * S / 2)]).buffer(.07)) is None and not s.rp.contains(Point(p0 + v_ * a + e * b))), None)
    if p is None or not s.inside(*p): return
    y = s.gy(*p); f = bframe(s, p, u, y, 'trim', col, w); f.box('trim', -.02, w + .02, v - .02, v + h + .02, -t, t, col, .1, 'flrtu', dens=8); s.w.poly('trim', [f.P(w + .02, v - .02, -t), f.P(-.02, v - .02, -t), f.P(-.02, v + h + .02, -t), f.P(w + .02, v + h + .02, -t)], col, dens=8); tsheet(s, f, n, 0, v, w, v + h, t + .006, lit, both)
    if legs: [s.w.cyl('metal', f.P(x, -.1, 0), f.P(x, v + h * .6, 0), .028 * S, .028 * S, leg, 6) for x in ((.12, w - .12) if w > .6 else (w / 2,))]
def obox(s, f, u0, u1, v0, v1, d0, d1, mat, col, dirt=.3, dens=6, occ=True): f.box(mat, u0, u1, v0, v1, d0, d1, col, dirt, 'flrtu', dens=dens, occ=occ); s.w.poly(mat, [f.P(u1, v0, d0), f.P(u0, v0, d0), f.P(u0, v1, d0), f.P(u1, v1, d0)], col, dirt=dirt, dens=dens, occ=occ)
def solid(s, f, u0, u1, d0, d1): s.w.solids.append([list(map(float, f.P(a, 0, b)[[0, 2]])) for a, b in ((u0, d0), (u1, d0), (u1, d1), (u0, d1))])
def carpark(s, pk, i):
    r = random.Random(i * 7 + 3); 
    if not pk.intersects(s.big): return
    pk = once(('pk', i), lambda: pk.difference(near_(pk).buffer(.6)))
    if pk.is_empty or pk.area < 12: return
    m, u, L, Wd = mrr(pk); v = np.array([-u[1], u[0]]); Wm = Wd / S; s.surf.append(('tar', pk.difference(ROADP), GCOL['tar'], 2)); ok = prep(pk.buffer(.5)); rows = []
    if not pk.intersects(s.big): return
    if Wm < 4.4: rows = [(0, 'p')]
    elif Wm < 10.5: rows = [(0, 1)]
    else: rows = [(Wd / 2 - 2.55 * S, 1), (-Wd / 2 + 2.55 * S, -1)] + ([(2.45 * S, -1), (-2.45 * S, 1)] if Wm > 27 else [])
    for off_, sd in rows:
        st_ = 5.6 * S if sd == 'p' else 2.5 * S; n = int((L - 1) / st_)
        for k in range(n + 1):
            c = m + u * (k * st_ - n * st_ / 2) + v * off_
            q = c
            if newside(*q) and (any(ROADS[z]['line'].distance(Point(q)) < ROADS[z]['w'] * .6 + .8 for z in _RT.query(Point(q).buffer(4.5))) or any(PARKS[z].buffer(.3).contains(Point(q)) for z in _PT.query(Point(q).buffer(.3)))): continue      # the new town's car parks lay out their own bays
            if sd != 'p' and ok.contains(Point(c)): e = c + u * st_ / 2; a, b = e - v * 2.3 * S, e + v * 2.3 * S; paint(s, [a - u * .035, a + u * .035, b + u * .035, b - u * .035], WHT, .4)
            q = c
            if k < n + 1 and ok.contains(Point(q)) and not BLP.contains(Point(q)) and r.random() < .40 and s.big.contains(Point(q)) and not (614 < q[0] < 641 and -58 < q[1] < -43): s.car(q, (u if sd == 'p' else v * sd) * (1 if r.random() < .7 else -1), random.Random(i * 1000 + k * 7 + int(off_ * 3)))
def stop(s, p, name, i):
    """bus stop: pole and flag, and a glass shelter where there is room"""
    q = Point(p); R = [r for r in ROADS if r['side'] or r['hw'] in ('primary', 'tertiary')]; rd = min(R, key=lambda r: r['line'].distance(q)); l = rd['line']; d = l.project(q); c, u, n = off(l, min(max(d, 1), l.length - 1)); sg = 1 if (np.array(p) - c) @ n > 0 else -1; n = n * sg; pv = kerbo(rd, d, sg); w = 1.95 * S
    # the pole at the kerb, the shelter behind the pavement: slide along the road to somewhere with room, never on to a drive or through a garden wall
    if not s.box.buffer(16).contains(Point(p)): return
    CL = once(('cl', s.I, s.J), lambda: Clash(s)); PL = once(('pls', s.I, s.J), lambda: STRtree([g for b, pl, q in s.plots if pl['poly'] is not None for g in (pl['poly'].geoms if hasattr(pl['poly'], 'geoms') else [pl['poly']])] or [Polygon()])); d0 = min(max(d, 1), l.length - 1); room = None; pole = None
    for k in sorted(np.arange(-14, 14.1, 1.), key=abs):
        if not 3 < d0 + k < l.length - 3: continue
        c, u, n_1 = off(l, d0 + k); n = n_1 * sg; a = c + n * (pv + .42); ga = Point(a).buffer(.25)
        if CL.hit(ga) is not None or ZN2.contains(Point(a)) or any(np.hypot(*(np.array(z) - a)) < 1.5 for z in s.drv): continue
        pole = pole or (c, u, n, a); b = c + n * (pv + w + .62) + u * 2.6; fp = LineString([b - u * 1.95 * S, b + u * 1.95 * S]).buffer(.72, cap_style=2)
        if BL0.intersects(fp) or RP.intersects(fp) or CL.hit(fp) is not None or len(PL.query(fp.buffer(-.05), predicate='intersects')): continue
        room = (c, u, n, a, b, fp); break
    if room is None and pole is None: return
    c, u, n, a = (room or pole)[:4]
    if s.inside(*a): y = s.gy(*a); s.w.cyl('metal', (a[0], y - .1, a[1]), (a[0], y + 2.75 * S, a[1]), .035 * S, .035 * S, (.25, .26, .27), 7); f = bframe(s, a + n * .20, -n, y, w=.42); [tsheet(s, f, 'busflag', 0, 2.15, .42, 2.71, .012, .02, True), s.w.solids.append([[float(a[0] + x), float(a[1] + z)] for x, z in ((-.06, -.06), (.06, -.06), (.06, .06), (-.06, .06))])]; f2 = bframe(s, a, -n, y, w=.3); tsheet(s, f2, 'timetable', 0, 1.15, .3, 1.6, .05, 0, True)
    if room is None or not s.inside(*room[4]): return
    b, fp = room[4:]
    s.surf.append(('slab', fp.buffer(.35), (.33, .32, .30), 0)); y = s.gy(*b); U_ = np.array([-n[1], n[0]]); f = bframe(s, b, U_ if np.cross([U_[0], 0, U_[1]], [0, 1, 0]) @ np.array([-n[0], 0, -n[1]]) > 0 else -U_, y, w=3.6); FR = (.045, .05, .055); W = s.w                      # f faces the road
    [W.cyl('metal', f.P(x, -.1, z), f.P(x, 2.3, z), .035 * S, .035 * S, FR, 6) for x in (.05, 1.25, 2.4, 3.55) for z in (-.65,)] ; [W.cyl('metal', f.P(x, -.1, z), f.P(x, 2.3, z), .035 * S, .035 * S, FR, 6) for x in (.05, 3.55) for z in (.45,)]; obox(s, f, -.1, 3.7, 2.3, 2.42, -.85, .75, 'trim', FR)
    for x0, x1 in ((.1, 1.2), (1.3, 2.35), (2.45, 3.5)): W.poly('clear', [f.P(x0, .25, -.65), f.P(x1, .25, -.65), f.P(x1, 2.2, -.65), f.P(x0, 2.2, -.65)], (.5, .55, .55), dens=4, occ=False)
    for x, t in ((.05, 1),): W.poly('clear', [f.P(x, .25, -.6), f.P(x, .25, .35), f.P(x, 2.2, .35), f.P(x, 2.2, -.6)], (.5, .55, .55), dens=4, occ=False)
    obox(s, f, 3.48, 3.6, .3, 2.2, -.62, .42, 'trim', FR); g = Frame(W, f.P(3.48, 0, -.55)[[0, 2]], f.P(3.48, 0, .35)[[0, 2]], y, 1, 'trim', FR); g = g if g.N @ f.U < 0 else Frame(W, f.P(3.48, 0, .35)[[0, 2]], f.P(3.48, 0, -.55)[[0, 2]], y, 1, 'trim', FR); tsheet(s, g, 'busposter', 0, .55, .9, 1.95, .015, .8); g = Frame(W, g.P(.9, 0, -.12)[[0, 2]], g.P(0, 0, -.12)[[0, 2]], y, 1, 'trim', FR); tsheet(s, g, 'busposter', 0, .55, .9, 1.95, .015, .8); obox(s, f, .5, 3.1, .45, .52, -.6, -.28, 'trim', (.30, .03, .03)); solid(s, f, 0, 3.6, -.75, -.55); solid(s, f, 3.45, 3.6, -.6, .4)
    if NIGHT: W.pts.append((f.P(1.8, 2.1, -.1), (.85, .92, 1), .9)); W.box = None; f.box('glow', 1.0, 2.6, 2.26, 2.29, -.2, -.1, (.42, .44, .46), 0, 'fu', dens=4, occ=False); W.emit.append((np.array([f.P(3.4, .55, .3), f.P(3.4, .55, -.5), f.P(3.4, 1.95, -.5), f.P(3.4, 1.95, .3)]), -f.U, (.5, .5, .45)))
    s.way(c + n * (pv + .5), b, .9)
FORE = dict(pfc=(-9, 16, 0, 26, 'tar', (.105, .102, .097)), shopsS=(None, None, -2, 3.2, 'slab', (.185, .18, .17)), shopsN=(None, None, -2, 3.2, 'slab', (.185, .18, .17)), news=(None, None, -2, 6, 'slab', (.185, .18, .17)), dublet=(None, None, -2, 7, 'slab', (.185, .18, .17)), goldenhill=(None, None, -2, 5, 'tar', (.13, .126, .12)), club=(None, None, -2, 5, 'tar', (.13, .126, .12)), hotel=(None, None, -2, 5, 'tar', (.13, .126, .12)), spring=(None, None, -2, 5, 'slab', (.20, .19, .175)), stjc=(-6, 6, 0, 8, 'tar', (.13, .126, .12)))
def zebra(s, name, near, sig=False):
    L = [r for r in ROADS if r['name'] == name]; r = min(L, key=lambda r: r['line'].distance(Point(near))); l = r['line']; d = min(max(l.project(Point(near)), 3), l.length - 3); p, u, n = off(l, d); w = r['w']
    if not s.big.contains(Point(p)): return
    k = int(2 * w / .43)
    if not sig:
        for i in range(0, k, 2): t = -w + (i + .5) * 2 * w / k; e = w / k; paint(s, [p + n * (t - e) - u * 1.1, p + n * (t + e) - u * 1.1, p + n * (t + e) + u * 1.1, p + n * (t - e) + u * 1.1], WHT, .22)
    for z in (-1.45, 1.45): [paint(s, [p + n * (t - .07) + u * (z - .04), p + n * (t + .07) + u * (z - .04), p + n * (t + .07) + u * (z + .04), p + n * (t - .07) + u * (z + .04)], WHT, .3) for t in np.arange(-w + .15, w, .36)]
    for sg in (1, -1):
        q = p + n * sg * (w + .30) + u * sg * 1.35
        if s.inside(*q):
            y = s.yoff(*q); W = s.w
            if not sig:
                for i in range(7): W.cyl('trim', (q[0], y + i * .30 * S, q[1]), (q[0], y + (i + 1) * .30 * S, q[1]), .045 * S, .045 * S, (.02, .02, .02) if i % 2 else (.75, .75, .73), 8)
                W.cyl('glow', (q[0], y + 2.12 * S, q[1]), (q[0], y + 2.27 * S, q[1]), .06 * S, .15 * S, (.95, .42, .04), 10, occ=False); W.cyl('glow', (q[0], y + 2.27 * S, q[1]), (q[0], y + 2.42 * S, q[1]), .15 * S, .05 * S, (.95, .42, .04), 10, True, occ=False); NIGHT and W.pts.append((np.array([q[0], y + 2.3 * S, q[1]]), (1, .5, .10), .8))
            else: signalpole(s, q, u * sg)
            W.solids.append([[float(q[0] + x), float(q[1] + z)] for x, z in ((-.07, -.07), (.07, -.07), (.07, .07), (-.07, .07))])
def signalpole(s, q, u):
    W = s.w; y = s.yoff(*q); W.cyl('trim', (q[0], y - .1, q[1]), (q[0], y + 3.3 * S, q[1]), .055 * S, .055 * S, (.03, .03, .032), 8); n = np.array([-u[1], u[0]]); f = bframe(s, np.asarray(q) + np.asarray(u) * .10, n if np.cross([n[0], 0, n[1]], [0, 1, 0]) @ np.array([u[0], 0, u[1]]) > 0 else -n, y, w=.36); obox(s, f, 0, .36, 2.25, 3.25, -.1, .12, 'trim', (.02, .02, .022)); f.box('trim', -.08, .44, 2.17, 3.33, -.02, .0, (.02, .02, .022), 0, 'f', dens=6)
    for i, c in enumerate(((.05, .30, .08), (.35, .20, .02), (.95, .05, .03))):
        ring_ = [f.P(.18 + .095 * math.cos(t), 2.42 + i * .32 + .095 * math.sin(t), .125) for t in np.arange(12) / 12 * 6.283]; W.poly('glow' if i == 0 else 'trim', ring_, ((.10, .95, .35) if i == 0 else tuple(x * .25 for x in c)), dens=8, occ=False)
    NIGHT and W.pts.append((f.P(.18, 2.42, .3), (.2, 1, .45), .35)); f.box('trim', .06, .30, 1.0, 1.25, .0, .14, (.55, .40, .03), .1, 'flrtu', dens=6)
def goals(s, pt_):
    m, u, L, Wd = mrr(pt_); v = np.array([-u[1], u[0]])
    for sg in (1, -1):
        c = m + u * sg * (L / 2 - 2.0)
        if not s.inside(*c): continue
        y = s.yoff(*c); f = bframe(s, c, v, y, w=7.3); k = (.75, .75, .74); d = -1.9 if f.N[[0, 2]] @ (u * sg) < 0 else 1.9; W = s.w; [W.cyl('trim', f.P(x, -.1, 0), f.P(x, 2.44, 0), .06 * S, .06 * S, k, 8) for x in (0, 7.3)]; W.cyl('trim', f.P(0, 2.44, 0), f.P(7.3, 2.44, 0), .06 * S, .06 * S, k, 8); [W.cyl('trim', f.P(x, 2.44, 0), f.P(x, 1.9, d * .5), .025 * S, .025 * S, k, 5) or W.cyl('trim', f.P(x, 1.9, d * .5), f.P(x, 0, d), .025 * S, .025 * S, k, 5) for x in (0, 7.3)]; [s.w.solids.append([list(map(float, f.P(x + a, 0, b)[[0, 2]])) for a, b in ((-.08, -.08), (.08, -.08), (.08, .08), (-.08, .08))]) for x in (0, 7.3)]
def terrace(s, pg):
    m, u, L, Wd = mrr(pg); v = np.array([-u[1], u[0]]); pc = np.array(NAT['pitch'][0][0].centroid.coords[0]); v = v if (pc - m) @ v > 0 else -v
    if not s.inside(*m): return
    y = s.yoff(*m); w = np.array([v[1], -v[0]]); f = Frame(s.w, m - w * L / 2, m + w * L / 2, y, 1, 'plain', (.36, .35, .33)); n = 5; dp = Wd / S / n; Lm = L / S; [f.box('plain', 0, Lm, -.2, .42 * (i + 1), Wd / S / 2 - dp * (i + 1), Wd / S / 2 - dp * i, (.36, .35, .33), .8, 'flrt', dens=4) for i in range(n)]; f.box('dash', -.2, Lm + .2, -.2, 4.2, -Wd / S / 2 - .25, -Wd / S / 2, (.33, .32, .30), .7, 'flrt', dens=4); s.w.poly('dash', [f.P(Lm + .2, -.2, -Wd / S / 2 - .25), f.P(-.2, -.2, -Wd / S / 2 - .25), f.P(-.2, 4.2, -Wd / S / 2 - .25), f.P(Lm + .2, 4.2, -Wd / S / 2 - .25)], (.33, .32, .30), dirt=.7, dens=4); solid(s, f, -.2, Lm + .2, -Wd / S / 2 - .3, Wd / S / 2 - .1)
def playpark(s, pg, i):
    m = np.array(pg.representative_point().coords[0]); r = random.Random(i); g = pg.buffer(-1.2)
    if g.is_empty or pg.area < 30: return
    s.surf.append(('tar', Point(m).buffer(min(9, math.sqrt(pg.area) * .42)).intersection(g), (.17, .06, .045), 2))
    if not s.inside(*m): return
    W = s.w; u = np.array([1., 0]); y = s.yoff(*m); RD, YL, BL_ = (.42, .03, .03), (.60, .38, .03), (.03, .12, .40); f = bframe(s, m + [0, -4.0], u, s.yoff(m[0], m[1] - 4.0), w=5.2); cy = lambda a, b, r0, c: W.cyl('trim', a, b, r0 * S, r0 * S, c, 7)
    [cy(f.P(x, -.1, z), f.P(x, 2.5, 0), .045, BL_) for x in (0, 2.6, 5.2) for z in (-.9, .9)]; cy(f.P(0, 2.5, 0), f.P(5.2, 2.5, 0), .045, BL_)
    for x in (.75, 1.85, 3.35, 4.45): [cy(f.P(x + e, 2.5, 0), f.P(x + e, .55, .05), .010, (.35, .35, .36)) for e in (-.22, .22)]; obox(s, f, x - .24, x + .24, .5, .55, -.05, .17, 'trim', (.02, .02, .022))
    f = bframe(s, m + [2.5, 2.2], u, s.yoff(m[0] + 2.5, m[1] + 2.2), w=1.4); [cy(f.P(x, -.1, z), f.P(x, 2.9, z), .05, RD) for x in (0, 1.4) for z in (0, -1.4)]; obox(s, f, 0, 1.4, 1.45, 1.55, -1.4, 0, 'trim', (.12, .12, .13)); [W.poly('trim', t, YL, dens=5, two=True) for t in ([f.P(-.2, 2.85, .2), f.P(1.6, 2.85, .2), f.P(.7, 3.7, -.7)], [f.P(1.6, 2.85, .2), f.P(1.6, 2.85, -1.6), f.P(.7, 3.7, -.7)], [f.P(1.6, 2.85, -1.6), f.P(-.2, 2.85, -1.6), f.P(.7, 3.7, -.7)], [f.P(-.2, 2.85, -1.6), f.P(-.2, 2.85, .2), f.P(.7, 3.7, -.7)])]
    W.poly('metal', [f.P(.45, .35, 3.0), f.P(.95, .35, 3.0), f.P(.95, 1.55, 0), f.P(.45, 1.55, 0)], (.45, .46, .47), dens=6, two=True); [W.poly('trim', [f.P(x, .30, 3.0), f.P(x, 1.5, 0), f.P(x, 1.75, 0), f.P(x, .55, 3.0)], RD, dens=5, two=True) for x in (.43, .97)]; [cy(f.P(x, 0, -1.9), f.P(x, 1.55, -1.42), .03, BL_) for x in (.4, 1.0)]; [cy(f.P(.4, .3 + i * .3, -1.9 + (.3 + i * .3) * .31), f.P(1.0, .3 + i * .3, -1.9 + (.3 + i * .3) * .31), .02, BL_) for i in range(4)]; solid(s, f, -.1, 1.5, -1.5, .1)
    q = m + [-3.5, 2.5]; yy = s.yoff(*q); W.cyl('trim', (q[0], yy + .16, q[1]), (q[0], yy + .21, q[1]), 1.0 * S, 1.0 * S, YL, 16, True); W.cyl('metal', (q[0], yy, q[1]), (q[0], yy + .8 * S, q[1]), .05 * S, .05 * S, (.4, .4, .41), 8); [W.cyl('metal', (q[0], yy + .8 * S, q[1]), (q[0] + math.cos(t) * .85 * S, yy + .22, q[1] + math.sin(t) * .85 * S), .022 * S, .022 * S, (.4, .4, .41), 6) for t in np.arange(4) * math.pi / 2]
    a = np.array(pg.simplify(.3).exterior.coords); g2 = LineString(a).difference(HARD.buffer(1.0)) if 0 else LineString(a); [s.panels('rail', [np.array(q) for q in l.coords], 1.05, 2.) for l in parts(once(('pl', i), lambda: g2.difference(ROADP.intersection(g2.buffer(5)).buffer(.6)).difference(near_(g2).buffer(.4)).difference(PATHP.intersection(g2.buffer(5)).buffer(.9)).difference(TRAILP.intersection(g2.buffer(5)).buffer(.8)))) if l.length > 1]
def tree_star(s, p, h, r):
    """the big tree: lights in spirals and a star on top"""
    s.xtree(p, h, r); y = s.yoff(*p); H_ = h * S; W = s.w
    if NIGHT and s.inside(*p):
        for i in range(260): t = i / 260; a = t * 6.283 * 9; q = (1 - t) * H_ * .27 + .03; W.bulbs.append((p[0] + math.cos(a) * q, y + (.10 + t * .86) * H_, p[1] + math.sin(a) * q, 0, 1.25, r.random()))
        for i in range(30): a = i / 30 * 6.283; q = .55 * (1 if i % 6 == 0 else .72 if i % 3 == 0 else .55); W.bulbs.append((p[0] + math.cos(a + .3) * q, y + H_ * 1.02 + math.sin(a + .3) * q, p[1], 0, 1.5, 0.))
        W.pts.append((np.array([p[0], y + H_ * .45, p[1]]), (1, .72, .38), 3.2)); W.pts.append((np.array([p[0], y + 1.2, p[1] + 1.8]), (1, .72, .38), 1.4))
def stall(s, p, n, k):
    """a wooden Christmas market stall, n = the way it faces; k 0 hot chocolate, 1 tablet and toffee"""
    if not s.inside(*p): return
    n = np.asarray(n, float) / np.linalg.norm(n); u = np.array([n[1], -n[0]]); y = s.yoff(*p); W = s.w; w = 2.7; f = bframe(s, p, u, y - .02, 'clad', (.20, .115, .06), w); f = f if f.N[[0, 2]] @ n > 0 else bframe(s, p, -u, y - .02, 'clad', (.20, .115, .06), w); WD, DK_ = (.23, .13, .07), (.13, .075, .042); D_ = 1.65; C1 = (.36, .02, .03) if not k else (.03, .10, .26); C2 = (.66, .64, .58)
    [obox(s, f, x, x + .09, -.1, 2.35 if z > -.5 else 2.05, z, z + .09, 'trim', DK_) for x in (0, w - .09) for z in (-.09, -D_)]
    obox(s, f, .05, w - .05, 0, .92, -.12, -.05, 'clad', WD); obox(s, f, -.06, w + .06, .92, .985, -.52, .10, 'trim', (.27, .16, .085))
    for x in (.02, w - .07): obox(s, f, x, x + .05, 0, 1.0, -D_, -.1, 'clad', WD)
    obox(s, f, .04, w - .04, 0, 2.05, -D_ + .02, -D_ + .07, 'clad', WD); obox(s, f, .2, w - .2, 1.42, 1.46, -D_ + .07, -D_ + .33, 'trim', DK_)
    m = 9                                                                    # striped cloth roof with a scalloped edge
    for i in range(m):
        a, b = -.18 + (w + .36) * i / m, -.18 + (w + .36) * (i + 1) / m; c = C1 if i % 2 == 0 else C2; W.poly('trim', [f.P(a, 2.36, .38), f.P(b, 2.36, .38), f.P(b, 2.72, -.72), f.P(a, 2.72, -.72)], c, dirt=.2, dens=8); W.poly('trim', [f.P(b, 2.10, -D_ - .16), f.P(a, 2.10, -D_ - .16), f.P(a, 2.72, -.72), f.P(b, 2.72, -.72)], c, dirt=.2, dens=6); W.poly('trim', [f.P(a, 2.36, .38), f.P(a + .04, 2.17, .39), f.P((a + b) / 2, 2.12, .39), f.P(b - .04, 2.17, .39), f.P(b, 2.36, .38)], c, dens=8, two=True)
    for x, sg in ((-.18, -1), (w + .18, 1)): t = [f.P(x, 2.36, .38), f.P(x, 2.72, -.72), f.P(x, 2.10, -D_ - .16)]; W.poly('trim', t if sg > 0 else t[::-1], C1, dens=5, two=True)
    r = random.Random(k + 5)
    if not k:
        W.cyl('metal', f.P(.55, .985, -.32), f.P(.55, 1.42, -.32), .17 * S, .17 * S, (.55, .33, .20), 14); W.cyl('metal', f.P(.55, 1.42, -.32), f.P(.55, 1.50, -.32), .18 * S, .05 * S, (.55, .33, .20), 14, True)
        for i in range(12): x, z = 1.0 + (i % 6) * .16, -.10 - (i // 6) * .15; W.cyl('trim', f.P(x, .985, z), f.P(x, 1.085, z), .035 * S, .045 * S, C2 if i % 3 else C1, 9, True)
        for i in range(8): x = .4 + i * .24; W.cyl('trim', f.P(x, 1.46, -D_ + .2), f.P(x, 1.46 + r.uniform(.12, .24), -D_ + .2), .05 * S, .05 * S, r.choice([(.30, .16, .08), (.50, .42, .30), C1, (.12, .20, .10)]), 9, True)
    else:
        for i in range(18): x, z = .35 + (i % 9) * .235, -.06 - (i // 9) * .2; obox(s, f, x, x + .17, .985, .985 + r.choice([.05, .09, .12]), z - .13, z, 'trim', r.choice([(.55, .36, .17), (.62, .46, .26), (.24, .10, .04), (.50, .28, .10)]), 0, 9)
        for i in range(8): x = .4 + i * .24; W.cyl('trim', f.P(x, 1.46, -D_ + .2), f.P(x, 1.46 + .20, -D_ + .2), .06 * S, .06 * S, r.choice([(.62, .30, .06), (.50, .06, .05), (.10, .30, .12), (.62, .50, .20)]), 10, True)
    W.solids.append([list(map(float, f.P(a, 0, b)[[0, 2]])) for a, b in ((0, .1), (w, .1), (w, -.5), (0, -.5))]); [solid(s, f, x, x + .06, -D_, -.4) for x in (0, w - .06)]; solid(s, f, 0, w, -D_ - .05, -D_ + .05)
    if NIGHT:
        W.pts.append((f.P(w / 2, 2.0, -.55), (1, .70, .38), 1.5)); W.pts.append((f.P(w / 2, 1.9, .75), (1, .70, .38), .8))
        for i in range(24): x = -.15 + (w + .3) * i / 23; q = f.P(x, 2.08 - .05 * abs(math.sin(i * .9)), .43); W.bulbs.append((q[0], q[1], q[2], [2, 0, 3, 5][i % 4] if k else 0, 1.15, r.random()))
def motif(s, q, y, v, k):
    """rope-light figure hung on a lamp post, seen along the street"""
    if not NIGHT: return
    c = np.asarray(q, float) + v * .62; pts = []; R = .56
    line = lambda a, b, n: [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    if k == 0: st_ = [(R * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5), R * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5)) for i in range(11)]; pts = [(p, 0) for a, b in zip(st_, st_[1:]) for p in line(a, b, 5)]
    elif k == 1:
        for i in range(6): a = i * math.pi / 3 + math.pi / 6; d = np.array([math.cos(a), math.sin(a)]); e = np.array([-d[1], d[0]]); pts += [(p, 1) for p in line((0, 0), d * R, 8)] + [(p, 1) for z in (.55, .8) for g in (1, -1) for p in line(d * R * z, d * R * (z + .22) + e * g * R * .22, 3)]
    else: o = [(-.50, -.42), (-.34, -.28), (-.30, .10), (-.16, .36), (0, .44), (.16, .36), (.30, .10), (.34, -.28), (.50, -.42), (-.50, -.42)]; pts = [(p, 0) for a, b in zip(o, o[1:]) for p in line(a, b, max(3, int(np.hypot(b[0] - a[0], b[1] - a[1]) / .075)))] + [((.07 * math.cos(t), -.52 + .07 * math.sin(t)), 4) for t in np.arange(6) * 1.047]
    [s.w.bulbs.append((c[0] + v[0] * a, y + 4.45 * S + b, c[1] + v[1] * a, st_, 1.05, .1)) for (a, b), st_ in pts]; s.w.pts.append((np.array([c[0], y + 4.45 * S, c[1]]), (1, .74, .42) if k != 1 else (.6, .76, 1), .55))
MAIN = ('Faifley Road', 'Glasgow Road', 'Dumbarton Road', 'Kilbowie Road')
def plates(s):
    seen = getattr(plates, 'seen', None)
    for i in _RT.query(s.box.buffer(6)):
        r = ROADS[i]
        if not r['name'] or ('st:' + r['name']) not in SG or r['hw'] == 'service': continue
        l = r['line']; L = l.length
        for d0, qw, qh, lp in JN[i]:
            for sd in (1, -1):
                d = qw + 1.95 * S + 1.0; d = min(d, L * .45); a = d if d0 == 0 else L - d; p, u, n = off(l, a); inw = u if d0 == 0 else -u; q = p + n * sd * (r['w'] + 1.95 * S - .12)
                if not s.inside(*q) or ZN2.contains(Point(q)) or s.rp.contains(Point(q)) or BL5.contains(Point(q)): continue
                h = random.Random(f"{r['name']}{int(q[0])}{int(q[1])}")
                if h.random() < .12: continue
                f = -inw * .75 + n * sd * -.66; f /= np.linalg.norm(f); right = np.array([-f[1], f[0]]); right = right if np.cross([right[0], 0, right[1]], [0, 1, 0]) @ np.array([f[0], 0, f[1]]) > 0 else -right; panel(s, q, right, 'st:' + r['name'], 1.12, .42, .185, (.55, .55, .54), True, .02, True, .016); break
def totem3(s, e, U, dn, name, w, h, col, dep=.42):
    """a tall sign slab standing on the ground, lettered on both faces"""
    import json as js; a = js.load(open(TMP + 'signs3.json'))[name]; W = s.W if hasattr(s, 'W') else s.w; y = s.gy(*e) - .12; U = np.array(U, float); N = np.array([dn[0], dn[1]], float); P = lambda u, v, d: (e[0] + (U[0] * u + N[0] * d) * S, y + v * S, e[1] + (U[1] * u + N[1] * d) * S); k = (.55,) * 3 if NIGHT else (0, 0, 0)
    for sg in (1, -1):
        q = [(-w / 2, .1), (w / 2, .1), (w / 2, h), (-w / 2, h)]; up = np.cross([U[0], 0, U[1]], [0, 1, 0]) @ np.array([N[0], 0, N[1]]) * sg > 0; q = q if up else [(-u, v) for u, v in q]; d = sg * dep / 2; W.poly('trim', [P(u, v, d) for u, v in q], col, dirt=.3, dens=5); W.poly('sign3', [P(u * .98, v if v < 1 else v - .05, d + sg * .012) for u, v in ((q[0][0], .1), (q[1][0], .1), (q[2][0], h), (q[3][0], h))], k, uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=9)
        z = [P(sg * w / 2, .1, dep / 2), P(sg * w / 2, .1, -dep / 2), P(sg * w / 2, h, -dep / 2), P(sg * w / 2, h, dep / 2)]; W.poly('trim', z, col, dens=4, two=True)
    W.poly('trim', [P(-w / 2, h, -dep / 2), P(w / 2, h, -dep / 2), P(w / 2, h, dep / 2), P(-w / 2, h, dep / 2)], col, dens=4, two=True); W.solids.append([[float(x) for x in P(u, 0, d)[::2]] for u, d in ((-w / 2, -dep / 2), (w / 2, -dep / 2), (w / 2, dep / 2), (-w / 2, dep / 2))])
def feather(s, q, U, k):
    """a feather flag on a bent pole"""
    W = s.W if hasattr(s, 'W') else s.w; y = s.gy(*q); P = lambda u, v: (q[0] + U[0] * u * S, y + v * S, q[1] + U[1] * u * S); col = ((.62, .47, .03), (.014, .022, .07))[k]; L = [(0, .9), (0, 3.0), (.05, 3.6), (.22, 4.0), (.5, 4.2)]; R = [(.62, 1.05), (.70, 3.0), (.72, 3.5), (.66, 3.95), (.5, 4.2)]
    W.cyl('metal', P(0, -.05), P(0, 3.0), .02 * S, .016 * S, (.5, .5, .51), 5, dens=4)
    for a, b, c_, d in zip(L, L[1:], R, R[1:]): W.poly('cloth', [P(*a), P(*c_), P(*d), P(*b)] if b != d else [P(*a), P(*c_), P(*b)], col, dens=6, two=True)
    W.poly('cloth', [P(.16, 1.5), P(.5, 1.5), P(.54, 2.9), P(.16, 2.9)], tuple(min(.7, 2.2 * v + .03) for v in col) if k else (.014, .022, .07), dens=5, two=True) if 0 else None
def special_ground(s):
    W = s.w; near = lambda p, k=0: s.box.buffer(k).contains(Point(p))
    for i, pk in enumerate(PARK): pk.intersects(s.big) and FULL.intersects(pk) and carpark(s, pk, i)
    k = 0
    for tg, p in NODES:
        if not FULL.contains(Point(p)): continue
        k += 1
        if tg.get('highway') == 'bus_stop' and near(p, 9): stop(s, p, tg.get('name', ''), k)
        if not near(p): continue
        y = s.gy(*p)
        if tg.get('amenity') == 'post_box' and not s.zone: W.cyl('trim', (p[0], y - .05, p[1]), (p[0], y + .12, p[1]), .25 * S, .25 * S, (.02, .02, .02), 14); W.cyl('trim', (p[0], y + .12, p[1]), (p[0], y + 1.38 * S, p[1]), .225 * S, .225 * S, (.42, .012, .016), 14, True); W.cyl('trim', (p[0], y + 1.38 * S, p[1]), (p[0], y + 1.46 * S, p[1]), .26 * S, .26 * S, (.42, .012, .016), 14, True); W.poly('trim', [(p[0] + math.cos(t) * .25 * S, y + 1.47 * S, p[1] - math.sin(t) * .25 * S) for t in np.arange(8) / 8 * 6.283], (.42, .012, .016), dens=8); W.solids.append([[p[0] + a, p[1] + b] for a, b in ((-.17, -.17), (.17, -.17), (.17, .17), (-.17, .17))])
        if tg.get('amenity') == 'bench': f = bframe(s, p, (1, 0), y, w=1.6); [obox(s, f, x, x + .08, 0, .45, -.4, 0, 'trim', (.03, .03, .03)) for x in (.1, 1.42)]; [obox(s, f, 0, 1.6, .44, .48, -.1 - i * .13, -.0 - i * .13, 'trim', (.22, .13, .07), dens=5) for i in range(3)]; [obox(s, f, 0, 1.6, .60 + i * .15, .70 + i * .15, -.46, -.42, 'trim', (.22, .13, .07), dens=5) for i in range(2)]; solid(s, f, 0, 1.6, -.5, 0)
        if tg.get('name') == 'War Memorial':
            f = bframe(s, p, (1, 0), y, 'dash', (.42, .41, .39), 2.4); G = (.42, .41, .39)
            for a, h0, h1 in ((0, -.2, .25), (.35, .25, .5), (.65, .5, 1.4)): obox(s, f, a, 2.4 - a, h0, h1, -2.4 + a + 1.2, 1.2 - a, 'dash', G, dens=7)
            for g in range(4): a = g * math.pi / 2; c, z = math.cos(a), math.sin(a); R_ = lambda x, h, w: (p[0] + (x * c - w * z) * S, y + h * S, p[1] + (x * z + w * c) * S); W.poly('dash', [R_(-.36, 1.4, .36), R_(.36, 1.4, .36), R_(.22, 5.2, .22), R_(-.22, 5.2, .22)], G, dirt=.4, dens=7); W.poly('dash', [R_(-.22, 5.2, .22), R_(.22, 5.2, .22), R_(0, 5.7, 0)], G, dens=6)
            solid(s, f, 0, 2.4, -1.2, 1.2); [W.put('wreath', f.P(1.2 + x, .55, 1.0), f.U[[0, 2]], S * 1.1, S * 1.1) for x in (-.5, .5)]
    for i, (pg, sp) in enumerate(NAT['pitch']): sp == 'soccer' and pg.intersects(s.box) and goals(s, pg)
    chapel(s); glasgow(s); dalgleish(s); town(s)
    for i, pg in enumerate(NAT['play']): pg.intersects(s.big) and FULL.contains(pg.centroid) and playpark(s, pg, i)
    for nm, p in (('Faifley Road', (886, -446)), ('Faifley Road', (1325, -424)), ('Faifley Road', (745, -414)), ('Craigielea Road', (-20, -285))): zebra(s, nm, p)
    zebra(s, 'Glasgow Road', (661, -57), True); zebra(s, 'Dumbarton Road', (300, -124), True)
    if near((905, -668)):                                                  # the cup and ring stone, on its knoll in the park
        for a, b_, k, h in ((0, 0, 3.4, .8), (2.4, 1.2, 1.9, .5), (-2.2, 1.6, 1.6, .45), (1.2, -2.0, 1.4, .4)): W.put('rock', (905 + a, hgt.h1(905 + a, -668 + b_) - .12, -668 + b_), (math.cos(a), math.sin(a)), k, k, (.20, .19, .175), .5, n=0.)
        W.solids.append([[902.8, -669.6], [907.6, -669.6], [907.6, -665.6], [902.8, -665.6]])
    # Hardgate roundabout
    for rb in RAB[:1]:
        c = np.array(rb.centroid.coords[0]); R = math.sqrt(rb.area / math.pi) - 2.9
        if s.big.contains(Point(c)) or near(c, 12):
            near(c) and tree_star(s, tuple(c + [.6, .3]), 9.5, random.Random(5)); r = random.Random(8)
            for i in range(26): a = r.random() * 6.283; q = R * (.35 + .5 * r.random()); e = c + [math.cos(a) * q, math.sin(a) * q]; near(e) and np.hypot(*(e - c)) > 3.2 and s.bush.append((r.randrange(2), *e, r.uniform(.5, 1.2)))
            for a in (.2, 1.75, 3.3, 4.85): e = c + np.array([math.cos(a), math.sin(a)]) * (R - .5); n = np.array([math.cos(a), math.sin(a)]); t = np.array([n[1], -n[0]]); t = t if np.cross([t[0], 0, t[1]], [0, 1, 0]) @ np.array([n[0], 0, n[1]]) > 0 else -t; [panel(s, e + t * k * 1.5 * S, t, 'chevb', 1.4, .55, .42, both=False) for k in (-.5, .5)]
    for nm, p in (('Glasgow Road', (655, -58)), ('Kilbowie Road', (604, 22)), ('Dumbarton Road', (560, -88)), ('Cochno Road', (606, -150))):
        L = [r for r in ROADS if r['name'] == nm and r['line'].distance(Point(p)) < 9]
        if not L: continue
        r = min(L, key=lambda r: r['line'].distance(Point(p))); l = r['line']; q, u, n = off(l, l.project(Point(p))); tc = np.array(RAB[0].centroid.coords[0]) - q; u = u if u @ tc > 0 else -u; left = np.array([u[1], -u[0]]); e = q + left * (r['w'] + 1.95 * S + .35); f = -u; t = np.array([f[1], -f[0]]); t = t if np.cross([t[0], 0, t[1]], [0, 1, 0]) @ np.array([f[0], 0, f[1]]) > 0 else -t
        if not BL5.contains(Point(e)) and not s.rp.contains(Point(e)): panel(s, e, t, 'dirs', 2.5, 1.5, 1.45, (.35, .355, .36), both=False, lit=.03)
    # the garage: cars for sale in the snow, and the sign by the road
    b = SPB.get('peugeot')
    if b is not None and near(b['cen'], 34):
        U = np.array([b['d'][1], -b['d'][0]]); T_ = lambda a, t: b['cen'] + U * a * S + b['d'] * t * S; r = random.Random(21); ap = Polygon([T_(-20, -12), T_(20, -12), T_(20, 24), T_(-20, 24)]).buffer(0); ap = once('peug', lambda: ap.difference(near_(ap).buffer(.1)).difference(ROADP).difference(PAVEP)); s.surf.append(('tar', ap, (.12, .118, .115), 2)); hp = prep(ap)
        for t, dr, a0, a1 in ((20.0, 1, -17, 17), (14.6, 1, -13, 4)):
            for a in np.arange(a0, a1, 2.75): q = T_(a, t); hp.contains(Point(q).buffer(.9)) and r.random() < .92 and s.car(q, b['d'] * dr, random.Random(int(a * 10 + t * 1000)))
        for t in np.arange(-8, 9, 2.9): q = T_(-18.2, t); hp.contains(Point(q).buffer(.9)) and s.car(q, -U, random.Random(int(t * 10 + 5000)))
        q = T_(12.5, 24.5); e = min((T_(a, t) for a in (-19, 19) for t in (22.5, 23.5)), key=lambda q: PAVEP.distance(Point(q)) if not ROADP.buffer(.5).contains(Point(q)) else 99); near(e) and totem3(s, e, U, b['d'], 'peugv', 1.7, 5.3, (.012, .018, .048)); [feather(s, T_(a, 22.6), U, k) for a, k in ((-15, 0), (-9, 1), (-3, 0), (3, 1), (9, 0)) if near(T_(a, 22.6)) and hp.contains(Point(T_(a, 22.6)))]
        NIGHT and [W.lamps.append(np.array([*(T_(a, 17.3)[:1]), s.gy(*T_(a, 17.3)) + 5.4 * S, T_(a, 17.3)[1]])) for a in (-9, 6) if near(T_(a, 17.3))]; [(lambda q: near(q) and (W.cyl('metal', (q[0], s.gy(*q) - .1, q[1]), (q[0], s.gy(*q) + 5.6 * S, q[1]), .07 * S, .045 * S, (.27, .275, .28), 8), W.cyl('glow', (q[0], s.gy(*q) + 5.5 * S, q[1]), (q[0], s.gy(*q) + 5.6 * S, q[1]), .22 * S, .22 * S, (.95, .82, .62), 10, True, occ=False), W.solids.append([[float(q[0] + x), float(q[1] + z)] for x, z in ((-.07, -.07), (.07, -.07), (.07, .07), (-.07, .07))])))(T_(a, 17.3)) for a in (-9, 6)]
    b = SPB.get('esso')
    if b is not None and near(b['cen'], 26):
        U = np.array([b['d'][1], -b['d'][0]]); T_ = lambda a, t: b['cen'] + U * a * S + b['d'] * t * S; ap = Polygon([T_(-19, -19), T_(19, -19), T_(19, 14), T_(-19, 14)]).buffer(0); ap = once('esso', lambda: ap.difference(ROADP).difference(PAVEP).difference(near_(ap).difference(b['poly'].buffer(.3)))); s.surf.append(('tar', ap, (.13, .128, .124), 2)); q = T_(-16.2, -16.8); e = U if np.cross([U[0], 0, U[1]], [0, 1, 0]) @ np.array([1, 0, 0]) > 0 else -U; near(q) and not s.rp.contains(Point(q)) and panel(s, q, b['d'] if np.cross([b['d'][0], 0, b['d'][1]], [0, 1, 0]) @ np.array([1., 0, 0]) > 0 else -b['d'], 'price', 1.75, .25, 3.85, (.02, .03, .07), False, .9, True, .12)
        for a, t, k in ((-4.5, -9.4, 3), (4.4, -3.3, 9)): s.car(T_(a, t), U, random.Random(k))
    for k, nm, a, t in (('stjc', 'bstj', -3.5, 11.5),):
        b = SPB.get(k)
        if b is not None: U = np.array([b['d'][1], -b['d'][0]]); q = b['cen'] + U * a * S + b['d'] * t * S; not s.rp.contains(Point(q)) and not BL0.contains(Point(q)) and panel(s, q, U, nm, 1.5, .8, 1.15, (.10, .055, .03), True, .28, True, .05, (.10, .055, .03))
    # hard standing in front of the shops, pubs and the church
    for ib, b in enumerate(bld.BLD):
        q = FORE.get(b['kind'][3:]) if b['kind'].startswith('sp_') else None
        if q is None or not near(b['cen'], 45): continue
        U = np.array([b['d'][1], -b['d'][0]]); T_ = lambda a, t: b['cen'] + U * a * S + b['d'] * t * S; v = np.array(b['poly'].exterior.coords) - b['cen']; am, tm = (v @ U / S), (v @ b['d'] / S).max(); a0, a1, t0, t1, mat, col = q; a0, a1 = (am.min() - .3 if a0 is None else a0), (am.max() + .3 if a1 is None else a1); t1 = tm + t1 if t1 < 12 else t1
        ap = Polygon([T_(a0, t0), T_(a1, t0), T_(a1, t1), T_(a0, t1)]).buffer(0); ap = once(('fore', ib), lambda: ap.difference(ROADP).difference(PAVEP).difference(PATHP).difference(near_(ap))); s.surf.append((mat, ap, col, 1.5))
        if b['kind'][3:] in ('shopsS', 'shopsN'): rnd = once(('yard', ib), lambda: b['poly'].buffer(4.4, join_style=2).intersection(FULL).difference(ROADP).difference(PAVEP).difference(PATHP).difference(near_(b['poly'], 6))); s.surf.append(('tar', rnd, (.12, .117, .112), 1.2))
        if b['kind'] == 'sp_pfc':
            l = once('pfcr', lambda: ap.exterior.intersection(PAVEP.buffer(.35)).difference(Point(T_(1.5, 26)).buffer(4.2)) if ap.geom_type == 'Polygon' else unary_union([g.exterior for g in ap.geoms]).intersection(PAVEP.buffer(.35)).difference(Point(T_(1.5, 26)).buffer(4.2)))
            [s.panels('rail', [np.array(z) for z in g.coords], 1.15, 2.) for g in parts(l) if g.length > 1.5]
            for a, t, k in ((5.5, 13.5, 4), (3.0, 21.5, 11)): z = T_(a, t); ap.contains(Point(z).buffer(.8)) and s.car(z, b['d'], random.Random(k))
        elif b['kind'][3:] in ('shopsS', 'shopsN', 'news', 'dublet'):
            for k in range(3): z = T_(a0 + (a1 - a0) * (.2 + .3 * k), tm + 2.6); near(z) and ap.contains(Point(z).buffer(.3)) and (W.put('bollard', (z[0], s.gy(*z), z[1]), U, S, S, n=0.), W.solids.append([[float(z[0] + x), float(z[1] + y_)] for x, y_ in ((-.06, -.06), (.06, -.06), (.06, .06), (-.06, .06))]))
    # rail between the precinct's car park and the road
    for pk in PARK:
        c = pk.centroid
        if 634 < c.x < 662 and -56 < c.y < -40:
            a = np.array(pk.exterior.coords)
            for p, q in zip(a, a[1:]):
                m = (p + q) / 2; l = LineString([p, q])
                if np.linalg.norm(q - p) > 3 and m[1] < c.y - 1.5: [s.panels('guard', [np.array(z) for z in g.coords], 1.0, 2.) for g in parts(l.parallel_offset(.35, 'left' if not pk.contains(Point(m + np.array([p[1] - q[1], q[0] - p[0]]) / np.linalg.norm(q - p) * .3)) else 'right').difference(once('rg', lambda: ROADP.intersection(sbox(600, -90, 720, 0)).buffer(.2).union(sbox(606, -62, 641, -42)))))]
    for ip, pg in enumerate(SCHOOL):
        if pg.contains(Point(-60, -70)): continue                                 # St Mary's has its own (chapel)
        if pg.intersects(s.big) and FULL.intersects(pg):
            l = once(('sc', ip), lambda: (lambda e, z: e.difference(ROADP.intersection(z).buffer(.4)).difference(PATHP.intersection(z).buffer(1.2)).difference(P['BL'].intersection(z).buffer(.5)))(pg.simplify(.3).exterior, pg.exterior.buffer(4)))
            [s.panels('rail', [np.array(q) for q in g.coords], 1.8, 2.4) for g in parts(l) if g.length > 1.2]
    for p, h in (((62.5, -86.5), 5.5), ((1346, -441), 5.), ((755, -398), 5.), ((640.5, -57.8), 4.2)): 
        if near(p) and not s.rp.contains(Point(p)) and not BL5.contains(Point(p)): tree_star(s, p, h, random.Random(int(p[0])))
    if near((620.4, -51.8)): tree_star(s, (620.4, -51.8), 5.4, random.Random(12)); NIGHT and s.w.solids.append([[620.4 + a, -51.8 + b] for a, b in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))])      # the village tree, with a stall or two
    if NIGHT: stall(s, (628.6, -53.2), (0, 1), 0); stall(s, (634.6, -53.3), (0, 1), 1)
    plates(s)
    r = random.Random(s.I * 31 + s.J)                                       # green cabinets at the back of the pavement
    for i in _RT.query(s.box):
        q = ROADS[i]; rr = random.Random(q['id'] * 5)
        if q['side'] and q['line'].length > 45 and rr.random() < .30: p, u, n = off(q['line'], q['line'].length * rr.uniform(.3, .7)); sd = rr.choice([1, -1]); e = p + n * sd * (q['w'] + 1.95 * S - .22); s.inside(*e) and not s.rp.contains(Point(e)) and not ZN2.contains(Point(e)) and not BL0.contains(Point(e)) and not any(np.hypot(*(np.array(z) - e)) < 1.6 for z in s.drv) and (W.put('cab', (e[0], s.yoff(*e), e[1]), u * sd if np.cross([u[0], 0, u[1]], [0, 1, 0]) @ np.array([-n[0] * sd, 0, -n[1] * sd]) > 0 else -u, S, S, n=0.), W.solids.append([[float(e[0] + a), float(e[1] + b)] for a, b in ((-.25, -.18), (.25, -.18), (.25, .18), (-.25, .18))]))

exec(open(HERE + '/chapel_g.py').read())
exec(open(HERE + '/glasgow_g.py').read())
exec(open(HERE + '/dalgleish_g.py').read())
exec(open(HERE + '/town_g.py').read())
