# ================================================= the walls and railings along Second Avenue (exec'd after cbpaulg8.py)
_offl = lambda pts, k: [np.array(p) for p in LineString(pts).parallel_offset(abs(k), 'left' if k > 0 else 'right').coords]
SAN = [(40.5, 1054.8), (49.8, 1058.7), (62.7, 1064.3), (75.5, 1069.9), (84.5, 1073.7)]; SACH = [(-198.2, 918.2), (-191.9, 924.7), (-182.2, 934.7), (-172.4, 944.8), (-168.0, 949.4)]; SACC = [(172.0, 1111.9), (178.2, 1114.5), (191.1, 1120.1), (203.0, 1125.3)]; SAFL = [(262.0, 1160.0), (271.6, 1164.2), (284.4, 1169.8), (297.2, 1175.4), (322.9, 1186.6)]
NOWL = NOWL.union(unary_union([LineString(q).buffer(1.3) for q in (SAN, SACH, SACC, SAFL)]))
def sathings(s):
    near = lambda q, k=6: LineString(q).buffer(k).intersects(s.box); A = lambda q: [np.array(p) for p in q]
    if near(SAN): _wal8(s, A(SAN), .85, .3, 'brick', (.235, .110, .062), (.20, .10, .07))
    if near(SACH): _wal8(s, A(SACH), .6, .34, 'brick', (.155, .095, .070), (.20, .18, .16)); s.panels('rail', A(SACH), .85, 2., (.045, .046, .048), lift=.6 * S)
    if near(SACC): s.panels('rail', A(SACC), 1.15, 2., (.045, .046, .048))
    if near(SAFL): _wal8(s, A(SAFL), .75, .3, 'brick', (.270, .130, .066), (.24, .12, .07))
_things91 = paulthings
def paulthings(s): _things91(s); sathings(s)
