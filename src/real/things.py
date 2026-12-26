# ================================================= walls, rails, posts, trees
def stonewall(pts, h, wd=.42, col=(.115, .098, .072), mat='rubble2', cope=True, yf=land, dens=12, dirt=1):
    """pts in world units; h, wd in metres"""
    pts = [np.array(p, float) for p in pts]; o = 0
    for a, b in zip(pts, pts[1:]):
        d = b - a; L = np.linalg.norm(d); u = d / L; n = np.array([-u[1], u[0]]) * wd / 2 * S; ya, yb = yf(*a) - .12, yf(*b) - .12; H = h * S + .12
        for sg in (1, -1):
            p, q, e, f = (a, b, ya, yb) if sg > 0 else (b, a, yb, ya); m = n * sg; W.poly(mat, [(p[0]+m[0], e, p[1]+m[1]), (q[0]+m[0], f, q[1]+m[1]), (q[0]+m[0], f+H, q[1]+m[1]), (p[0]+m[0], e+H, p[1]+m[1])], col, None, dirt, dens=dens, off=(o, 0))
        c = .05 if cope else 0; m = n * (1 + c * 3); t = .07 if cope else 0; cc = tuple(q * 1.25 for q in col)
        P = lambda p, y, s: (p[0] + m[0] * s, y, p[1] + m[1] * s); W.poly('kerb', [P(a, ya + H + t, 1), P(b, yb + H + t, 1), P(b, yb + H + t, -1), P(a, ya + H + t, -1)], cc, None, dirt, dens=dens)
        if cope:
            for sg in (1, -1): p, q, e, f = (a, b, ya, yb) if sg > 0 else (b, a, yb, ya); W.poly('kerb', [P(p, e + H, sg), P(q, f + H, sg), P(q, f + H + t, sg), P(p, e + H + t, sg)], cc, None, dirt, dens=dens)
        for p, y, s in ((a, ya, -1), (b, yb, 1)):
            w_ = [(p[0] + n[0], y, p[1] + n[1]), (p[0] - n[0], y, p[1] - n[1]), (p[0] - n[0], y + H + t, p[1] - n[1]), (p[0] + n[0], y + H + t, p[1] + n[1])]; W.poly(mat, w_ if s > 0 else w_[::-1], col, None, dirt, dens=dens)
        o += L; solid([a + n, b + n, b - n, a - n], h)
def bar(p, q, r, col, mat='metal', seg=5, occ=True): W.cyl(mat, p, q, r * S, r * S, col, seg, occ=occ)
def guard(pts, col=GALV, h=1.0, yf=ypave, solid_=True):                   # pedestrian guard rail
    pts = [np.array(p, float) for p in pts]
    for a, b in zip(pts, pts[1:]):
        L = np.linalg.norm(b - a) / S; n = max(1, round(L / 1.95)); G = lambda t, v: (a[0] + (b[0]-a[0]) * t, yf(a[0] + (b[0]-a[0]) * t, a[1] + (b[1]-a[1]) * t) + v * S, a[1] + (b[1]-a[1]) * t)
        for i in range(n + 1): bar(G(i / n, -.05), G(i / n, h), .026, col)
        for i in range(n):
            if yf is not land: W.rails.append((G(i / n, h + .012), G((i + 1) / n, h + .012), .021, .026, .10))
            for v in (h - .02, h - .13, .14): bar(G(i / n, v), G((i + 1) / n, v), .02 if v > .9 else .014, col, seg=5)
            for k in range(1, 15): t = (i + k / 15) / n; bar(G(t, .14), G(t, h - .13), .0065, col, seg=3)
        if solid_: solid([a, b])
def railing(pts, h=1.15, col=(.018, .019, .02), yf=land, step=.14, plinth=None):   # black iron railings with points
    pts = [np.array(p, float) for p in pts]
    for a, b in zip(pts, pts[1:]):
        L = np.linalg.norm(b - a) / S; G = lambda t, v: (a[0] + (b[0]-a[0]) * t, yf(a[0] + (b[0]-a[0]) * t, a[1] + (b[1]-a[1]) * t) + v * S, a[1] + (b[1]-a[1]) * t); n = max(1, round(L / 2.6))
        for i in range(n + 1): bar(G(i / n, -.1), G(i / n, h + .06), .02, col)
        for i in range(n): bar(G(i / n, h - .12), G((i + 1) / n, h - .12), .014, col, seg=4); bar(G(i / n, .14), G((i + 1) / n, .14), .014, col, seg=4)
        for k in range(int(L / step)): t = (k + .5) * step / L; bar(G(t, .05), G(t, h), .008, col, seg=3)
        solid([a, b])
TR = lambda s0, s1, t, n=3.0: [at(s, t) for s in np.linspace(s0, s1, max(2, round((s1 - s0) / n) + 1))]
# south side: dark walls and railings
stonewall(TR(sx(-52.5), sx(-31.5), -4.95), 1.35); railing(TR(sx(-31.3), sx(-12.5), -5.0)); stonewall(TR(sx(-12.3), sx(6.5), -4.95), 1.25); railing(TR(sx(6.8), sx(13.5), -5.05)); stonewall(TR(sx(13.8), sx(43.2), -4.95), 1.25)
stonewall(TR(sx(52.4), sx(66.5), -4.95), .85); railing(TR(sx(75.5), sx(87), -5.1)); stonewall(TR(sx(87.2), sx(113), -5.0), 1.1); stonewall([at(sx(113), -5), (124, -48), (131, -44)], 1.1)
railing([(-85, 35.0), (-93, 36.6), (-97.5, 37.2)], .95, GALV); 
# north side: the old boundary wall by Glam Rocks, then the grass bank
e0 = np.array((17.0, -9.3)); stonewall([e0, at(sx(20.8), 6.35), at(sx(22.4), 7.6), at(sx(23.0), 12)], 1.75, .5, (.21, .165, .11), 'rubble2', False); stonewall([at(sx(33), 7.7), at(sx(38), 7.4), at(sx(42.3), 8.4)], .8, .5, (.19, .155, .11), 'rubble2', False)
railing(TR(sx(26), sx(53), 15.4), 1.0, (.12, .125, .13), step=.6); railing(TR(sx(52), sx(56.3), 6.3) + [at(sx(57), 9), at(sx(56.0), 14)], 1.0, (.03, .03, .032))
stonewall([at(sx(105), 6.1), at(sx(111.5), 6.1)], .9, .4, (.23, .18, .12), 'rubble2')
# guard rails
guard(TR(sx(-6.2), sx(-10.5), 3.45)); guard(TR(sx(-15.2), sx(-33.0), 3.45, 4)); guard(TR(sx(5.6), sx(9.2), 3.45)); guard(TR(sx(14), sx(17.5), 3.45)) if False else None
guard(TR(sx(-63.4), sx(-57.5), 3.45)); guard([at(sx(-64.2), 3.55), (-67.9, 22.0), (-69.2, 16.5)]); guard(TR(sx(-79.5), sx(-85.5), 3.45)); guard([at(sx(-62.9), -3.45), at(sx(-58.5), -3.45)]); guard([at(sx(-74.2), -3.45), at(sx(-86), -3.45)])
guard([p for p in TR(sx(80.3), sx(96.6), 3.75)], yf=ytav)
guard([at(sx(63.9), 5.0), at(sx(63.6), 6.2)], yf=ypave); 
F_ = lambda s, t, w=1, turn=0: Frame(W, at(s, t) - 0, at(s, t) + np.array([math.cos(ang(s) + turn), math.sin(ang(s) + turn)]) * w * S, 0, 1, 'trim', DK)
def lamp(s, t, arm=1.7, h=8.2):
    x, z = at(s, t); y = ypave(x, z); c = (.15, .13, .115); W.cyl('metal', (x, y - .05, z), (x, y + 1.3 * S, z), .085 * S, .085 * S, c, 9, dirt=.4); W.cyl('metal', (x, y + 1.3 * S, z), (x, y + h * S, z), .062 * S, .045 * S, c, 8, dirt=.4)
    q = at(s, t - math.copysign(arm * S, t)); d = np.array([q[0] - x, 0, q[1] - z]); top = np.array([x, y + h * S, z]); W.cyl('metal', top, top + d + np.array([0, .16, 0]), .035 * S, .03 * S, c, 6); u = nrm(d); e = top + d + np.array([0, .16, 0]); r = np.cross(u, Y)
    for y0, y1, w0 in ((-.045, .02, .115),):
        P = [e + r * w0 * a + u * b + Y * c_ for a, b, c_ in ((-1, 0, y1), (1, 0, y1), (1, .52, y1), (-1, .52, y1))]; P = P if np.cross(P[1] - P[0], P[2] - P[0])[1] > 0 else P[::-1]; W.poly('metal', P, (.2, .2, .2), None, .2); Q = [p - Y * (y1 - y0) for p in P]; W.poly('glow' if NIGHT else 'metal', Q[::-1], (1, .80, .54) if NIGHT else (.5, .5, .48), None, 0); W.lamps.append(e + u * .26 - Y * .10); W.rails.append((top + Y * .03, e + Y * .03, .024, .026, .0))
        for i in range(4): j = (i + 1) % 4; W.poly('metal', [Q[i], Q[j], P[j], P[i]], (.2, .2, .2), None, 0)
    solid([(x - .08, z - .08), (x + .08, z - .08), (x + .08, z + .08), (x - .08, z + .08)])
for x, t in ((-100, 3.5), (-79, 3.6), (-57, 3.6), (-37, -3.55), (-13.5, -3.55), (19.5, 3.6), (9, -3.55), (30, -3.55), (39, 3.55), (52, -3.55), (66.5, 3.55), (75, -3.55), (99.5, 3.6), (92, -3.55), (113, -3.55), (127, 3.55), (-117, -3.55)): lamp(sx(x), t)
def signal(s, t, face):                                                   # traffic light on a pole
    x, z = at(s, t); y = ypave(x, z); W.cyl('metal', (x, y - .05, z), (x, y + 3.5 * S, z), .055 * S, .055 * S, (.10, .10, .105), 8); a = ang(s) + (math.pi / 2 if face > 0 else -math.pi / 2)
    U_ = np.array([math.cos(a), math.sin(a)]); f = Frame(W, np.array([x, z]) - U_ * .17 * S, np.array([x, z]) + U_ * .17 * S, y, 1, 'trim', DK); f.box('trim', 0, .34, 2.45, 3.45, .05, .28, (.02, .02, .022), .1); f.box('trim', -.09, .43, 2.35, 3.55, .1, .12, (.02, .02, .02), .1, 'fb', occ=False)
    W.poly('trim', [f.P(.43, 2.35, .09), f.P(-.09, 2.35, .09), f.P(-.09, 3.55, .09), f.P(.43, 3.55, .09)], (.02, .02, .02))
    for i, c in enumerate(((.02, .12, .06), (.12, .07, .01), (.14, .01, .01))):
        q = f.P(.17, 2.62 + i * .33, .285); W.poly('glow' if i == 0 else 'trim', [q + f.U * math.cos(k) * .105 * S + Y * math.sin(k) * .105 * S for k in np.linspace(0, 2 * math.pi, 15)[:-1]], (.05, .95, .42) if i == 0 else c, occ=False); f.box('trim', .05, .29, 2.73 + i * .33, 2.75 + i * .33, .28, .42, (.02, .02, .02), 0, occ=False)
    f.box('trim', .05, .29, 1.0, 1.35, .05, .15, (.45, .36, .02), .1); solid([(x - .08, z - .08), (x + .08, z - .08), (x + .08, z + .08), (x - .08, z + .08)])
signal(XC + 2.0, 3.55, 1); signal(XC - 2.0, -3.55, -1); signal(XC - 2.0, 3.55, -1); signal(XC + 2.0, -3.55, 1); signal(BJ + 6.3, 3.6, 1); signal(BJ - 6.4, -3.6, -1); signal(BJ - 5.2, 3.6, 1)
def tactile(s, t0, t1): 
    p = [at(s - 1.0, t0), at(s + 1.0, t0), at(s + 1.0, t1), at(s - 1.0, t1)]; P = np.array([(x, ypave(x, z) + .008, z) for x, z in p]); P = P if np.cross(P[1] - P[0], P[2] - P[0])[1] > 0 else P[::-1]; W.mesh('tact').add(P, Y, np.stack([P[:, 0], -P[:, 2]], 1), (.36, .20, .15), .6, 'g', [[0, 1, 2], [0, 2, 3]])
tactile(XC, 3.25, 4.4); tactile(XC, -3.25, -4.3)
def pillarbox(x, z):
    y = ypave(x, z); r = (.34, .02, .022); W.cyl('trim', (x, y, z), (x, y + .1 * S, z), .25 * S, .25 * S, (.02, .02, .02), 18); W.cyl('trim', (x, y + .1 * S, z), (x, y + 1.32 * S, z), .22 * S, .22 * S, r, 20, dirt=.1, dens=12); W.cyl('trim', (x, y + 1.32 * S, z), (x, y + 1.38 * S, z), .25 * S, .26 * S, r, 20); W.cyl('trim', (x, y + 1.38 * S, z), (x, y + 1.44 * S, z), .26 * S, .24 * S, r, 20); W.cyl('trim', (x, y + 1.44 * S, z), (x, y + 1.54 * S, z), .24 * S, .06 * S, r, 20, True)
    f = Frame(W, (x - .13 * S, z + .0), (x + .13 * S, z - .06), y, 1, 'trim', r); f.box('trim', .02, .24, 1.12, 1.17, .2, .245, (.01, .01, .01), 0, occ=False); sheet(f, 'tim', .06, .82, .2, 1.03, .238, occ=False); solid([(x - .17, z - .17), (x + .17, z - .17), (x + .17, z + .17), (x - .17, z + .17)])
pillarbox(*at(sx(66.0), 4.05))
def wheelie(x, z, a, col):
    f = Frame(W, (x - .24 * S * math.cos(a), z - .24 * S * math.sin(a)), (x + .24 * S * math.cos(a), z + .24 * S * math.sin(a)), ypave(x, z), 1, 'trim', col); P = f.P; b = lambda v, k, d: [P(.24 - k, v, d), P(.24 + k, v, d)]
    lo, hi = .19, .24; q = lambda p: W.poly('trim', p, col, None, .4, dens=16)
    q([P(.24-lo, .08, .2), P(.24+lo, .08, .2), P(.24+hi, .95, .3), P(.24-hi, .95, .3)]); q([P(.24+lo, .08, .2), P(.24+lo, .08, -.2), P(.24+hi, .95, -.27), P(.24+hi, .95, .3)]); q([P(.24-lo, .08, -.2), P(.24-lo, .08, .2), P(.24-hi, .95, .3), P(.24-hi, .95, -.27)]); q([P(.24+lo, .08, -.2), P(.24-lo, .08, -.2), P(.24-hi, .95, -.27), P(.24+hi, .95, -.27)])
    f.box('trim', -.03, .51, .95, 1.0, -.3, .33, col, .3, dens=14); W.poly('trim', [P(-.02, 1.0, .32), P(.5, 1.0, .32), P(.46, 1.07, -.25), P(.02, 1.07, -.25)], col, None, .3); W.poly('trim', [P(.5, 1.0, .32), P(.5, 1.0, -.3), P(.46, 1.07, -.25)], col); W.poly('trim', [P(-.02, 1.0, -.3), P(-.02, 1.0, .32), P(.02, 1.07, -.25)], col)
    for k in (-.02, .47): W.cyl('trim', P(k, .1, -.24), P(k + .05, .1, -.24), .1 * S, .1 * S, (.02, .02, .02), 10, True)
    c = np.array([x, z]); solid([c + np.array(d) * .2 for d in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
BLU, GRY, BRN = (.018, .042, .115), (.05, .055, .06), (.075, .045, .03)
for x, t, c in ((72.0, 4.95, BLU), (73.1, 4.95, GRY), (74.0, 5.0, GRY), (-40.6, 4.9, BLU), (-39.8, 4.9, BLU), (-36.2, 5.0, GRY), (-74.6, 14.0, GRY), (-74.8, 15.2, GRY), (-74.4, 12.9, (.02, .09, .05))):
    p = at(sx(x), t) if t < 9 else np.array([x, t]); wheelie(p[0], p[1], ang(sx(x)) + (R.uniform(-.2, .2)), c)
def cabinet(x, z, a, w, h, d, col):
    f = Frame(W, (x - w / 2 * S * math.cos(a), z - w / 2 * S * math.sin(a)), (x + w / 2 * S * math.cos(a), z + w / 2 * S * math.sin(a)), ypave(x, z), 1, 'trim', col); f.box('trim', 0, w, 0, h, -d, 0, col, .6, 'flrt', dens=14); W.poly('trim', [f.P(w, 0, -d), f.P(0, 0, -d), f.P(0, h, -d), f.P(w, h, -d)], col, None, .6); f.box('trim', -.03, w + .03, h, h + .05, -d - .03, .03, col, .4, dens=12); f.box('trim', w / 2 - .01, w / 2 + .01, .1, h - .08, 0, .006, (.02, .03, .025), 0, 'f', occ=False)
    solid([f.P(0, 0, 0)[[0, 2]], f.P(w, 0, 0)[[0, 2]], f.P(w, 0, -d)[[0, 2]], f.P(0, 0, -d)[[0, 2]]])
p = at(sx(12.4), 5.0); cabinet(*p, ang(sx(12)), .75, 1.35, .4, (.10, .12, .105)); p = at(sx(53.2), 5.2); cabinet(*p, ang(sx(53)), 1.2, 1.2, .5, (.035, .05, .04)); p = at(sx(55.0), 5.0); cabinet(*p, ang(sx(55)), .62, 1.05, .55, (.03, .032, .033)); p = at(sx(-51.5), 5.3); cabinet(*p, ang(sx(-51)), .62, 1.05, .55, (.03, .032, .033))
def shelter(s):
    a = ang(s); c = at(s, 5.15); U_ = np.array([math.cos(a), math.sin(a)]); p0 = c - U_ * 1.9 * S; f = Frame(W, p0, c + U_ * 1.9 * S, ypave(*c), 1, 'trim', DK); k = (.13, .135, .14)
    for x in (0, 1.27, 2.53, 3.8): f.box('metal', x - .03, x + .03, 0, 2.3, -.03, .03, k, dens=8)
    f.box('metal', -.1, 3.9, 2.3, 2.38, -.12, 1.35, k, .3, dens=10); f.box('metal', 0, 3.8, .3, .35, -.02, .02, k, dens=6); f.box('metal', .4, 3.4, .5, .55, .1, .4, (.35, .06, .05), .2, dens=8)
    for x in range(3): f.q('clear', x * 1.27 + .03, .35, x * 1.27 + 1.24, 2.28, 0, (.55, .6, .6), .2, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], occ=False)
    for z in (0, 1): t = [f.P(3.8 * z, .35, 0), f.P(3.8 * z, .35, .8), f.P(3.8 * z, 2.28, .8), f.P(3.8 * z, 2.28, 0)]; W.poly('clear', t, (.55, .6, .6), uv=[(0, 0), (1, 0), (1, 1), (0, 1)], occ=False); f.box('metal', 3.8 * z - .03, 3.8 * z + .03, 0, 2.3, .77, .83, k, dens=6)
    solid([p0, c + U_ * 1.9 * S])
shelter(sx(51.6))
def pole(s, t, h, signname, w, hh, v, turn=0, col=GALV):
    x, z = at(s, t); y = ypave(x, z); W.cyl('metal', (x, y - .05, z), (x, y + h * S, z), .03 * S, .03 * S, col, 7); a = ang(s) + turn; U_ = np.array([math.cos(a), math.sin(a)]) * w / 2 * S
    for k in (1, -1): f = Frame(W, np.array([x, z]) - U_ * k, np.array([x, z]) + U_ * k, y, 1, 'trim', DK); sheet(f, signname, 0, v, w, v + hh, .045, occ=k > 0)
pole(sx(47.5), 3.5, 2.9, 'bus', .42, .52, 2.35, math.pi / 2); 
for x, t, n, tn in ((66.4, 5.3, 'st_dun', 0), (-13.0, -4.4, 'st_dum', math.pi), (-3.2, 5.6, 'st_cha', 0), (-66.5, 5.2, 'st_mor', 0)):
    x_, z_ = at(sx(x), t); y_ = ypave(x_, z_); a = ang(sx(x)) + tn; U_ = np.array([math.cos(a), math.sin(a)]) * .6 * S; f = Frame(W, np.array([x_, z_]) - U_, np.array([x_, z_]) + U_, y_, 1, 'trim', DK); sheet(f, n, 0, .5, 1.2, .68, .04)
    for q in (.15, 1.0): f.box('trim', q, q + .05, 0, .7, -.02, .03, DK, dens=6)
def aboard(s, t, turn=0):
    x, z = at(s, t); a = ang(s) + turn; U_ = np.array([math.cos(a), math.sin(a)]) * .3 * S; f = Frame(W, np.array([x, z]) - U_, np.array([x, z]) + U_, ypave(x, z), 1, 'trim', DK); a_ = SH['aboard']; uv = [(a_[0], a_[1]), (a_[2], a_[1]), (a_[2], a_[3]), (a_[0], a_[3])]
    W.poly('sign', [f.P(0, 0, .28), f.P(.6, 0, .28), f.P(.6, 1.0, .02), f.P(0, 1.0, .02)], (1, 1, 1), uv=uv, dens=16); W.poly('sign', [f.P(.6, 0, -.28), f.P(0, 0, -.28), f.P(0, 1.0, -.02), f.P(.6, 1.0, -.02)], (1, 1, 1), uv=uv, dens=16)
aboard(sx(-19.4), 4.5, math.pi / 2); 
p = at(sx(-14.6), 3.62)
for x, t in ((-40, 0.9), (22, -1.4), (-8, 1.2), (60, -1.2), (88, .8), (-60, -1.1)):    # iron covers in the road
    c = at(sx(x), t); W.mesh('iron').add([(c[0] + a * .3, yroad(*c) + .006, c[1] + b * .3) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))], Y, [(0, 0), (1, 0), (1, 1), (0, 1)], (.075, .07, .065), .5, 'g', [[0, 1, 2], [0, 2, 3]])
# ------------------------------------------------ trees: kind, x, z, height in metres
TREES = []
def tree(k, x, z, h, y=None): TREES.append((k, x, land(x, z) if y is None else y, z, h * S, R.uniform(.92, 1.08)))
for x, t, h, k in ((-27, -8.6, 11.5, 0), (-21.0, -7.2, 12, 1), (-15.5, -8.4, 10, 2), (-34, -9.5, 7, 2), (-8, -7.6, 7.5, 3), (-2, -8.2, 8, 2), (4, -9, 9, 0), (17.5, -7.4, 12.5, 1), (22.5, -8.6, 13, 0), (27.5, -7.2, 11.5, 2), (32.5, -8.4, 13, 1), (38, -7.6, 12, 0), (43, -9, 10, 2),
                    (54, -8.5, 13, 0), (59.5, -7.6, 11.5, 1), (79, -8.4, 11.5, 2), (84, -7.8, 13, 0), (89.5, -9, 12, 1), (95, -7.6, 13, 2), (100, -9.2, 11, 0), (105.5, -8, 12.5, 1), (111, -9.5, 12, 2), (118, -10, 11, 0), (126, -12, 12, 1), (135, -11, 12, 2), (146, -10, 11, 0), (158, -9, 12, 1), (170, -9, 12, 2), (183, -8, 13, 0), (197, 8, 12, 1), (190, -10, 12, 2), (205, 0, 14, 1),
                    (41, 17, 8.5, 3), (24.5, 16.5, 8, 2), (104, 13, 8, 2), (127, 9, 7, 3), (148, 10, 9, 0), (158, 13, 10, 1), (176, 9, 11, 0),
                    (-93, 6.5, 6, 3), (-100, 9, 9, 0), (-108, 8.2, 11, 1), (-117, 9.5, 11, 2), (-127, 8, 12, 0), (-137, 7.6, 12, 1), (-150, 8, 12, 2), (-163, 7, 13, 0), (-178, 6.5, 13, 1), (-104, -8.6, 9, 2), (-113, -9, 11, 0), (-124, -8.2, 12, 1), (-136, -8, 12, 2), (-150, -8.4, 13, 0), (-165, -7.6, 13, 1), (-182, -7, 13, 2), (-200, 0, 14, 0), (-196, 7, 12, 2), (-206, -6, 13, 1)):
    p = at(sx(x), t); tree(k, p[0], p[1], h)
for x, z, h, k in ((-70, -14, 9, 0), (-84, -14, 11, 1), (-46, -10, 9, 2), (-34, -16, 11, 0), (-24, -14, 10, 1), (10, -20, 9, 2), (17, -42, 11, 1), (30, -46, 11, 0), (56, -48, 10, 2), (90, -72, 11, 1), (78, -66, 10, 0), (-30, 72, 12, 1), (-12, 70, 12, 0), (8, 66, 12, 2), (26, 62, 12, 1), (40, 52, 11, 0), (60, 14, 11, 1), (66, 28, 12, 0), (84, 8, 12, 2), (100, 4, 12, 1), (112, -20, 13, 0), (126, -36, 12, 2), (60, 48, 12, 1), (-60, 90, 12, 0), (-104, 66, 12, 1), (-124, 62, 11, 0),
                      (74, 96, 13, 0), (92, 92, 12, 2), (108, 86, 13, 1), (126, 72, 13, 0), (140, 58, 14, 2), (134, 40, 13, 1), (138, 20, 13, 0), (146, 2, 12, 2), (-44, 94, 13, 2), (-14, 90, 13, 0), (14, 88, 12, 1), (36, 86, 13, 0), (54, 78, 12, 2), (-160, 72, 13, 0), (-146, 80, 13, 2), (-176, 30, 13, 1), (-186, 62, 13, 2),
                      (-40, -36, 13, 1), (-56, -34, 12, 0), (-74, -40, 13, 2), (-96, -36, 13, 1), (-118, -30, 13, 0), (-138, -20, 13, 2), (-156, -8, 13, 1), (20, -76, 13, 0), (4, -64, 13, 2), (44, -98, 13, 1), (74, -96, 13, 0), (120, -108, 13, 2), (140, -118, 13, 1), (170, -120, 13, 0), (200, -122, 13, 2)): tree(k, x, z, h)
BUSH = []
def bush(x, z, r, k=0): BUSH.append((k, x, land(x, z) - .05, z, r, R.uniform(0, 6.28)))
for s in np.arange(sx(-11), sx(6), 1.5): p = at(s, -6.4 - R.random() * 1.2); bush(*p, R.uniform(1.0, 1.7), 1)
for s in np.arange(sx(14.5), sx(43), 1.6): p = at(s, -6.5 - R.random() * 1.4); bush(*p, R.uniform(.9, 1.6), R.randrange(2))
for s in np.arange(sx(88), sx(116), 1.5): p = at(s, -6.4 - R.random() * 1.6); bush(*p, R.uniform(1.0, 1.9), R.randrange(2))
for s in np.arange(sx(53), sx(66), 1.7): p = at(s, -6.3 - R.random()); bush(*p, R.uniform(.7, 1.2), 1)
for s in np.arange(sx(-52), sx(-33), 2.1): p = at(s, -6.0); bush(*p, R.uniform(.6, 1.0), 1)
for x, z, r in ((-89, 34.6, .8), (-92, 35.4, 1.0), (-86.5, 34.2, .6), (22, -20, 1.3), (47, -33, 1.2), (44, -32, 1.4)): bush(x, z, r, 1)
