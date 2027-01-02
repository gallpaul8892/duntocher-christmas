# ================================================= Faifley Road: the railing and the wide pavement before the long block (exec'd after cbpaulg12.py)
_FD18 = next(b for b in bld.BLD if b['id'] == 1387541885) if 'bld' in globals() else None
def _fp18(a, t):
    b = _FD18; d = np.array(b['d']); U = np.array([d[1], -d[0]]); return np.array(b['cen']) + U * a * S + d * t * S
FAR = [[tuple(_fp18(a, t)) for a, t in q] for q in (((-65.5, 7.4), (-38.0, 7.4)), ((-29.6, 7.6), (28.8, 7.6)), ((36.8, 5.2), (67.0, 5.2)))] if _FD18 else []
FAP = Polygon([tuple(_fp18(a, t)) for a, t in ((-67.5, 3.9), (-36.7, 3.9), (-36.7, 6.5), (-31, 6.5), (-31, 4.3), (30.1, 4.3), (30.1, 6.5), (35.5, 6.5), (35.5, 1.8), (67.6, 1.8), (67.6, 9.4), (-67.5, 9.4))]) if _FD18 else Polygon()
_o8p, _o8t = old8pre, old8things
def old8pre(s):                                                                  # both old and new tiles come through here
    _o8p(s)
    if FAP.intersects(s.big): s.clear.append(FAP); s.surf.append(('pave', _rest(FAP), (.20, .19, .175), -2))
def old8things(s):
    _o8t(s)
    for q in FAR: LineString(q).buffer(4).intersects(s.box) and s.panels('rail', [np.array(p) for p in q], 1.0, 2., (.030, .030, .032))
