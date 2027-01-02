# ================================================= main roads compared with street pictures on 2 January: walls, grass strips and what stands along them (exec'd after cbpaulg10.py)
RADW = [(509.0, 794.6), (513.9, 809.4), (517.6, 821.3), (518.9, 828.6)]; RADV = [(518.9, 828.6), (519.6, 832.6), (516.6, 835.4), (500.0, 837.4), (482.6, 839.0)]
NOWL = NOWL.union(unary_union([LineString(q).buffer(1.3) for q in (RADW, RADV)]))
GRM = unary_union([m for k, (m, l) in enumerate(MEDIANS) if k != 4 and l.centroid.y > 1800] or [Polygon()])        # the grass down the middle of Glasgow Road
FOSW = [(-280.1, 60.8), (-281.4, 65.0), (-278.7, 70.4), (-262.0, 82.6), (-259.6, 87.6)]; FOSY = Polygon([(-279.9, 60.4), (-258.5, 59.6), (-262.2, 70.), (-264.5, 79.6), (-278.3, 70.0), (-281., 65.)])
WPC = Polygon([(143.6, 171.6), (154.1, 174.0), (152.7, 189.3), (165.2, 193.5), (164.1, 199.0), (184.7, 200.0), (187.8, 194.5), (193.8, 190.3), (198.0, 199.7), (205.6, 206.7), (204.2, 209.4), (184.7, 205.0), (165.2, 200.3), (129.0, 196.2), (122.8, 195.0), (115.8, 195.0), (115.8, 190.3), (136.0, 182.3)]); WPF = [(123.7, 198.2), (129.0, 199.3), (147.1, 201.7), (165.2, 204.2), (184.7, 208.1), (193.1, 209.8)]
GWL = LineString([(-340., 50.5), (-321.9, 61.5), (-291.3, 79.6), (-260.6, 99.8), (-241.1, 112.4), (-218.9, 130.5), (-202.1, 146.2)]); GWM = GWL.buffer(.95, cap_style=2)
NOWL = NOWL.union(unary_union([LineString(FOSW).buffer(1.2), LineString(WPF).buffer(.8)]))
def yardpre(s):
    for g, m, c_, o in ((FOSY.buffer(3.5).union(LineString(FOSW).buffer(7.)), 'tar', (.130, .125, .118), -2), (WPC, 'tar', (.125, .120, .112), -2)):
        if g.intersects(s.big): s.clear.append(g); s.surf.append((m, _rest(g), c_, o))
    if GWM.intersects(s.big): s.clear.append(GWM.buffer(.6)); s.surf.append(('chips', GWM, (.150, .112, .080), 3))
def yardthings(s):
    near = lambda g, k=6: g.buffer(k).intersects(s.box); A = lambda q: [np.array(p) for p in q]
    if near(LineString(FOSW)): _wal8(s, A(FOSW), .55, .3, 'plain', (.060, .060, .064), (.050, .050, .054)); s.panels('rail', A(FOSW), .95, 2., (.030, .030, .032), lift=.55 * S)
    if near(LineString(WPF)): s.panels('rail', A(WPF), .85, 2., (.10, .075, .055))
    if near(GWM):
        for o in (-.8, .8): q = GWL.parallel_offset(abs(o), 'left' if o > 0 else 'right'); s.panels('armco', A(q.coords), 1., 3.2)
    if WPC.intersects(s.box):
        WHT = (.55, .55, .52)
        for a, b, ln, n in (((131.0, 195.2), (160.5, 198.6), -3.3, 13), ((144.6, 173.0), (153.2, 175.0), 3.2, 5)):
            a, b = np.array(a), np.array(b); u = (b - a) / np.linalg.norm(b - a); v = np.array([-u[1], u[0]]); v = v if v[1] * ln > 0 else -v
            for i in range(n + 1):
                p = a + (b - a) * i / n; q = p + v * abs(ln); s.inside(*((p + q) / 2)) and paint(s, [p - u * .05, p + u * .05, q + u * .05, q - u * .05], WHT, .4)
_pre111, _things111 = paulpre, paulthings
def paulpre(s):
    _pre111(s); yardpre(s); GRM.intersects(s.big) and s.surf.append(('grass', GRM.buffer(-.12), (.088, .115, .038), 2))
def paulthings(s):
    _things111(s); yardthings(s); near = lambda q, k=6: LineString(q).buffer(k).intersects(s.box); A = lambda q: [np.array(p) for p in q]
    for q in (RADW, RADV): near(q) and _wal8(s, A(q), 1.15, .34, 'brick', (.200, .085, .060), (.40, .385, .34))
