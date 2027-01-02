# ================================================= Kilbowie Road where it meets Great Western Road: guard rails round the islands (exec'd after cbpaulg17.py)
GRZ18 = Polygon([(452, 398), (540, 398), (566, 470), (566, 500), (504, 500), (486, 500), (478, 470), (452, 462)]); _pan18 = Tile.panels
def _panel18(s, name, pts, *a, **k): return _pan18(s, 'guard', pts, 1.1, 2.) if name == 'palis' and len(pts) and GRZ18.contains(Point(np.mean([p[:2] for p in pts], 0))) else _pan18(s, name, pts, *a, **k)
Tile.panels = _panel18
_g18 = sbox(470, 440, 515, 505); _r18 = ROADP.intersection(_g18).buffer(.02); ISL18 = Polygon([(487.5, 451), (502, 451), (500, 466), (497.4, 487.5), (494.3, 491.0), (491.6, 487.5), (489.5, 466)]).difference(_r18); ISL18 = max(getattr(ISL18, 'geoms', [ISL18]), key=lambda g: g.area) if not ISL18.is_empty else ISL18; GAP18 = Polygon([(480.5, 452), (487.5, 452), (489.5, 498), (484.5, 498), (481, 485)])
GAP18 = PAVEP.intersection(GAP18.buffer(4)).union(PATHP.intersection(GAP18.buffer(4))).buffer(1.1).buffer(-1.1).intersection(GAP18).difference(_r18).difference(P['BL'])
CRT18 = [Polygon([(1109.0, -466.6), (1138.5, -467.6), (1131.4, -454.3), (1118.2, -453.3)]), Polygon([(1160.5, -474.5), (1185.5, -484.0), (1182.3, -468.8), (1170.0, -463.8)])]; CRT18 = [q.difference(ROADP.intersection(q.buffer(2)).buffer(.02)).difference(PAVEP) for q in CRT18]      # cars stand in front of the two brick blocks in Faifley
NOWL = NOWL.union(unary_union(CRT18).buffer(.8)); NOWP = NOWP.union(unary_union(CRT18).buffer(1.2))
def g18pre(s):
    for g in CRT18:
        if g.intersects(s.big): s.clear.append(g); s.surf.append(('mono', _rest(g), (.235, .190, .150), -2))
    for g in (ISL18, GAP18):
        if g.intersects(s.big): s.clear.append(g); s.surf.append(('pave', _rest(g), (.190, .178, .160), -1))
_pre181 = paulpre
def paulpre(s): _pre181(s); g18pre(s)
# ---- young birches on the bank below Broom Drive, grown since the survey was flown
BIR18 = []
_rb = random.Random(18); _bx = sbox(262, 676, 418, 726); _no = unary_union([ROADP.intersection(_bx).buffer(4.5), PATHP.intersection(_bx).buffer(1.2), P['BL'].intersection(_bx).buffer(5)])
for _ in range(400):
    if len(BIR18) >= 34: break
    _p = (_rb.uniform(272, 408), _rb.uniform(686, 716))
    if not _no.contains(Point(_p)) and all(math.hypot(_p[0] - a, _p[1] - b) > 3.2 for a, b, _h in BIR18): BIR18.append((*_p, _rb.uniform(4., 7.)))
def _trees18(s):
    for i, (x, z, h) in enumerate(BIR18):
        if s.inside(x, z) and all(math.hypot(t[1] - x, t[2] - z) > 2. for t in s.trees): s.trees.append((3 if i % 3 else 6, x, z, h))
_pre182 = paulpre
def paulpre(s): _pre182(s); _trees18(s)
# ---- Livingstone Street: grass and a row of big trees between its two halves
_lv = [LineString(np.array(r['line'].coords)[:, :2]) for r in ROADS if r['name'] == 'Livingstone Street']; _lw = unary_union([l.buffer(2.06) for l in _lv]); LVM = []
for _x in np.arange(792., 1330., 2.):
    _c = LineString([(_x, 1600), (_x, 1680)]); _z = sorted(p.y for l in _lv for p in (lambda q: getattr(q, 'geoms', [q]))(l.intersection(_c)) if not p.is_empty and p.geom_type == 'Point')
    if len(_z) == 2 and 5.2 < _z[1] - _z[0] < 15: LVM.append(sbox(_x - .02, _z[0], _x + 2.02, _z[1]))
LVM = unary_union(LVM).difference(ROADP.intersection(sbox(780, 1590, 1340, 1690)).buffer(.02)) if LVM else Polygon(); LVM = LVM.buffer(-.15).buffer(.15)
LVT = []
for _x in [812.] + list(np.arange(955., 1070., 10.5)) + [1092., 1112., 1150., 1190.]:
    _q = LVM.intersection(LineString([(_x, 1600), (_x, 1680)]))
    if not _q.is_empty and _q.length > 1.0: LVT.append((_x, _q.centroid.y, 9.5 + (_x * 7 % 4)))
def g18lv(s):
    if LVM.intersects(s.big): s.surf.append(('grass', LVM, (.088, .115, .038), -3))
    for x, z, h_ in LVT:
        if s.inside(x, z): s.trees = [t for t in s.trees if math.hypot(t[1] - x, t[2] - z) > 4.]; s.trees.append((1 if int(x) % 2 else 0, float(x), float(z), h_)); s.clear.append(Point(x, z).buffer(.5))
_pre183 = paulpre
def paulpre(s): _pre183(s); g18lv(s)
