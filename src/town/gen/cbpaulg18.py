# ================================================= Kilbowie Road where it meets Great Western Road: guard rails round the islands (exec'd after cbpaulg17.py)
GRZ18 = Polygon([(452, 398), (540, 398), (566, 470), (566, 500), (504, 500), (486, 500), (478, 470), (452, 462)]); _pan18 = Tile.panels
def _panel18(s, name, pts, *a, **k): return _pan18(s, 'guard', pts, 1.1, 2.) if name == 'palis' and len(pts) and GRZ18.contains(Point(np.mean([p[:2] for p in pts], 0))) else _pan18(s, name, pts, *a, **k)
Tile.panels = _panel18
ISL18 = Polygon([(487.5, 451), (502, 451), (500, 466), (497.4, 487.5), (494.3, 491.0), (491.6, 487.5), (489.5, 466)]).difference(ROADP.buffer(.02)); ISL18 = max(getattr(ISL18, 'geoms', [ISL18]), key=lambda g: g.area) if not ISL18.is_empty else ISL18; GAP18 = Polygon([(480.5, 452), (487.5, 452), (489.5, 498), (484.5, 498), (481, 485)])
GAP18 = PAVEP.union(PATHP).intersection(GAP18.buffer(4)).buffer(1.1).buffer(-1.1).intersection(GAP18).difference(ROADP.buffer(.02)).difference(P['BL'])
CRT18 = [Polygon([(1109.0, -466.6), (1138.5, -467.6), (1131.4, -454.3), (1118.2, -453.3)]), Polygon([(1160.5, -474.5), (1185.5, -484.0), (1182.3, -468.8), (1170.0, -463.8)])]; CRT18 = [q.difference(ROADP.buffer(.02)).difference(PAVEP) for q in CRT18]      # cars stand in front of the two brick blocks in Faifley
NOWL = NOWL.union(unary_union(CRT18).buffer(.8)); NOWP = NOWP.union(unary_union(CRT18).buffer(1.2))
def g18pre(s):
    for g in CRT18:
        if g.intersects(s.big): s.clear.append(g); s.surf.append(('mono', _rest(g), (.235, .190, .150), -2))
    for g in (ISL18, GAP18):
        if g.intersects(s.big): s.clear.append(g); s.surf.append(('pave', _rest(g), (.190, .178, .160), -1))
_pre181 = paulpre
def paulpre(s): _pre181(s); g18pre(s)
