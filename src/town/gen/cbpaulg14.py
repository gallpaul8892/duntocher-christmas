# ================================================= kerbs round the strips down the middle of the dual carriageways (exec'd after cbpaulg13.py)
def medkerbs(s):
    KB = (.30, .295, .28)
    for k, (m, l) in enumerate(MEDIANS):
        if not m.intersects(s.box): continue
        for g in (m.geoms if hasattr(m, 'geoms') else [m]):
            if g.geom_type != 'Polygon' or g.area < 3: continue
            KB = (.070, .072, .076) if 480 < g.centroid.x < 680 and g.centroid.y > 1880 else (.30, .295, .28)
            for rg in [g.simplify(.18).exterior]:
                c = [np.array(p) for p in rg.coords]; ccw = rg.is_ccw
                for a, b in zip(c, c[1:]):
                    L = np.linalg.norm(b - a)
                    if L < .2: continue
                    u = (b - a) / L; n = np.array([-u[1], u[0]]) * (1 if ccw else -1) * .2; q = max(1, int(L / 3))
                    for i in range(q):
                        p0, p1 = a + (b - a) * i / q, a + (b - a) * (i + 1) / q; mid = (p0 + p1) / 2
                        if not s.inside(*mid): continue
                        y0, y1 = float(s.yoff(*p0)), float(s.yoff(*p1)); h = .12 * S; W = s.w; A, B, C, D = p0, p1, p1 + n, p0 + n
                        for (p, e, ya, yb) in ((A, B, y0, y1), (C, D, y1, y0)): z = [(p[0], ya - .03, p[1]), (e[0], yb - .03, e[1]), (e[0], yb + h, e[1]), (p[0], ya + h, p[1])]; W.poly('plain', z, KB, dirt=.6, dens=6, two=True)
                        z = [(A[0], y0 + h, A[1]), (B[0], y1 + h, B[1]), (C[0], y1 + h, C[1]), (D[0], y0 + h, D[1])]; f = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); W.poly('plain', z if f[1] > 0 else z[::-1], KB, dirt=.6, dens=6)
_things141 = paulthings
def paulthings(s): _things141(s); medkerbs(s)
