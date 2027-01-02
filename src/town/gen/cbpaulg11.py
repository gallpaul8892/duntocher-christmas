# ================================================= main roads compared with street pictures on 2 January: walls, grass strips and what stands along them (exec'd after cbpaulg10.py)
RADW = [(509.0, 794.6), (513.9, 809.4), (517.6, 821.3), (518.9, 828.6)]; RADV = [(518.9, 828.6), (519.6, 832.6), (516.6, 835.4), (500.0, 837.4), (482.6, 839.0)]
NOWL = NOWL.union(unary_union([LineString(q).buffer(1.3) for q in (RADW, RADV)]))
GRM = unary_union([m for k, (m, l) in enumerate(MEDIANS) if k != 4 and l.centroid.y > 1800] or [Polygon()])        # the grass down the middle of Glasgow Road
_pre111, _things111 = paulpre, paulthings
def paulpre(s):
    _pre111(s); GRM.intersects(s.big) and s.surf.append(('grass', GRM.buffer(-.12), (.088, .115, .038), 2))
def paulthings(s):
    _things111(s); near = lambda q, k=6: LineString(q).buffer(k).intersects(s.box); A = lambda q: [np.array(p) for p in q]
    for q in (RADW, RADV): near(q) and _wal8(s, A(q), 1.15, .34, 'brick', (.200, .085, .060), (.40, .385, .34))
