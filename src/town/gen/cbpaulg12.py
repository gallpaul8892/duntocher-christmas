# ================================================= Glasgow Road and Dumbarton Road, what stands along them (exec'd after cbpaulg11.py)
# the old railway's lattice bridge over Dumbarton Road, now with nothing running on it
def latbridge(s):
    A, B = np.array([204.6, 1639.2]), np.array([239.9, 1643.6]); c = (A + B) / 2
    if not s.inside(*c): return
    W = s.w; L = np.linalg.norm(B - A); u = (B - A) / L; n = np.array([-u[1], u[0]]); H = 1.7; yr = min(float(hgt.h1(*(A + u * t))) for t in np.linspace(4, L - 4, 9)); y = yr + 5.15 * S; CR, DK, ST = (.44, .415, .355), (.060, .055, .050), (.170, .135, .100); at = lambda t, v, h: (lambda q: np.array([q[0], y + h * S, q[1]]))(A + u * t + n * v)
    W.poly('trim', [at(0, -H, 0), at(L, -H, 0), at(L, H, 0), at(0, H, 0)], DK, dens=3, two=True); W.poly('chips', [at(0, -H, .14), at(0, H, .14), at(L, H, .14), at(L, -H, .14)], (.14, .125, .11), dens=3, two=True)
    for v in (-H, H):
        G = Frame(W, at(0, v, 0)[[0, 2]], at(L, v, 0)[[0, 2]], y, 1, 'trim', CR, .5, 6); w = G.W; m = round(w / 2.0); g = w / m
        for h0, h1, d in ((-.25, .22, .12), (1.75, 1.98, .10)): G.box('trim', 0, w, h0, h1, -d, d, CR, .5, 'ftu', dens=6); W.poly('trim', [G.P(w, h0, -d), G.P(0, h0, -d), G.P(0, h1, -d), G.P(w, h1, -d)], CR, dens=5)
        for j in range(m + 1): x = j * g; G.box('trim', x - .05, x + .05, .2, 1.76, -.06, .06, CR, .5, 'flr', dens=5); W.poly('trim', [G.P(x + .05, .2, -.06), G.P(x - .05, .2, -.06), G.P(x - .05, 1.76, -.06), G.P(x + .05, 1.76, -.06)], CR, dens=4)
        for j in range(m):
            for a, b in ((j, j + 1), (j + 1, j)): W.poly('trim', [G.P(a * g - .05, .2, 0), G.P(a * g + .05, .2, 0), G.P(b * g + .05, 1.76, 0), G.P(b * g - .05, 1.76, 0)], CR, dens=5, two=True)
    for t0, t1 in ((-1.2, 1.6), (L - 1.6, L + 1.2)): q = [A + u * t + n * v for t, v in ((t0, -H - .4), (t1, -H - .4), (t1, H + .4), (t0, H + .4))]; slab_(s, q, min(float(s.yoff(*p)) for p in q) - .3, y - .02, ST, 'rubble2', .8); W.solids.append([list(map(float, p)) for p in q])
# the factory wall at North Bank Place: white panels and red brick behind rusty red posts
BKW = [(903.0, 2221.0), (924.0, 2239.5), (946.0, 2259.5), (968.0, 2279.0), (980.5, 2290.0)]
NOWL = NOWL.union(LineString(BKW).buffer(1.5))
def bankwall(s):
    P_ = [np.array(p) for p in BKW]; W = s.w; RS = (.165, .050, .034); k = 0
    for a, b in zip(P_, P_[1:]):
        L = np.linalg.norm(b - a); u = (b - a) / L; n = np.array([u[1], -u[0]]); n = n if n @ np.array([-.66, .75]) > 0 else -n; m = max(1, round(L / 4.3))
        for i in range(m):
            p, q = a + u * L * i / m, a + u * L * (i + 1) / m; k += 1; c = (p + q) / 2
            if not s.inside(*c): continue
            y0 = min(float(s.yoff(*p)), float(s.yoff(*q))) - .2; rd = k % 5 == 2; t = n * .11; slab_(s, [p - t, q - t, q + t, p + t], y0, y0 + .2 + .55 * S, (.20, .070, .048), 'brick'); slab_(s, [p - t, q - t, q + t, p + t], y0 + .2 + .55 * S, y0 + .2 + 3.0 * S, (.255, .090, .055) if rd else (.53, .52, .49), 'brick' if rd else 'harl'); slab_(s, [p - t * 1.4, q - t * 1.4, q + t * 1.4, p + t * 1.4], y0 + .2 + 3.0 * S, y0 + .2 + 3.14 * S, (.30, .29, .27)); W.solids.append([list(map(float, p)), list(map(float, q))])
            if rd or k % 5 == 3: z = p + n * .25; slab_(s, [z + u * x + n * w for x, w in ((-.10, -.10), (.10, -.10), (.10, .10), (-.10, .10))], y0, y0 + .2 + 3.7 * S, RS, 'trim')
_pre121, _things121 = paulpre, paulthings
def paulthings(s):
    _things121(s); near = lambda g, k=6: g.buffer(k).intersects(s.box); near(LineString([(204.6, 1639.2), (239.9, 1643.6)])) and latbridge(s); near(LineString(BKW)) and bankwall(s)
