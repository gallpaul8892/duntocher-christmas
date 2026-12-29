"""town.json: what the game needs to know about the finished town: every front door, the pavements people stroll along, and where walking is allowed."""
from tile import *
from shapely.ops import linemerge
import json as _json
def doors():
    out = []
    for i, b in enumerate(bld.BLD):
        if not FULL.contains(Point(*b['cen'])) or b['kind'] in ('shed', 'lockup', 'barn', 'pavil', 'flathall', 'longhall') or not PLAY.buffer(14).contains(Point(*b['cen'])): continue
        try: h = dwelling(TW(0), b)
        except Exception as e: print('door', i, b['kind'], e); continue
        for p, n, step in h.doors:
            if not step and not b['kind'].startswith('sp_'): continue
            q = p + n * .62 * S; out.append((float(q[0]), float(q[1]), math.atan2(n[0], n[1]), b['kind'], b['street']))
    st_ = pickle.load(open(TMP + 'strip_d.pkl', 'rb'))
    for p in st_["doors"]: out.append((float(p[0]), float(p[1]), (lambda q: math.atan2(q.x - p[0], q.y - p[1]))(min((r["line"] for r in ROADS if r["name"] == "Dumbarton Road"), key=lambda l: l.distance(Point(p))).interpolate(min((r["line"] for r in ROADS if r["name"] == "Dumbarton Road"), key=lambda l: l.distance(Point(p))).project(Point(p)))), 'strip', 'Dumbarton Road'))
    return out

_sol = {}; RB = ROADP.buffer(.25); RBp = prep(RB); BLt = STRtree([b['poly'] for b in bld.BLD] + [g for g in (P['BL'].geoms if hasattr(P['BL'], 'geoms') else [P['BL']])]); PLp = prep(PLAY)
def bdist(p): i = BLt.nearest(p); return BLt.geometries[i].distance(p)
def solids(I, J):
    if (I, J) not in _sol:
        f = TMP + f'g_{I}_{J}_n.pkl'; o = []
        if os.path.exists(f):
            for p in pickle.load(open(f, 'rb'))['solids']: g = (Polygon(p) if len(p) > 3 else LineString(p)); o.append((g if g.is_valid else g.buffer(0)).buffer(.02))
        _sol[I, J] = unary_union(o) if o else Polygon()
    return _sol[I, J]
def clear(x, z, r=.5, road=False):
    p = Point(x, z)
    if not PLp.contains(p.buffer(.5)) or (not road and RBp.contains(p)) or bdist(p) < r + .1: return False
    I, J = int((x - X0) // TS), int((z - Z0) // TS); return all(solids(I + a, J + b).distance(p) > r for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) == (0, 0) or sbox(X0 + (I + a) * TS, Z0 + (J + b) * TS, X0 + (I + a + 1) * TS, Z0 + (J + b + 1) * TS).distance(p) < 2)
def snap(x, z, r=.5, road=False, far=26):
    for d in np.arange(0, far, .5):
        for a in np.arange(0, 6.283, 6.283 / max(1, int(d * 5))):
            q = x + math.cos(a) * d, z + math.sin(a) * d
            if clear(*q, r, road): return q
    raise SystemExit(f'nowhere near {x} {z}')
# where the story's people, places and presents are in the finished town: x, z, facing (0 south, pi/2 east, pi north)
PTS = {}
exec(open(HERE + '/spots.py').read())
def walks():
    """the middle of each pavement, joined up along a street"""
    out = []; W_ = {}; PLin = PLAY.buffer(-1.5)
    for r in ROADS:
        if r['side'] and r['name'] and not r['loop']: W_.setdefault(r['name'], []).append(r)
    for n, L in W_.items():
        g = linemerge([r['line'] for r in L]) if len(L) > 1 else L[0]['line']
        for l in (g.geoms if hasattr(g, 'geoms') else [g]):
            for sd in (1, -1):
                o = l.parallel_offset(L[0]['w'] + 1.95 * S * .55, 'left' if sd > 0 else 'right'); bx = sbox(*o.bounds).buffer(2); o = o.intersection(PLin); o = o.difference(unary_union([g.buffer(.2) for g in (lambda q: q.geoms if hasattr(q, 'geoms') else [q])(ROADP.intersection(bx))])).difference(unary_union([BLt.geometries[i] for i in BLt.query(bx)]).buffer(.5))
                for q in (o.geoms if hasattr(o, 'geoms') else [o]):
                    if q.geom_type != 'LineString' or q.length < 34: continue
                    hit = unary_union([solids(i, j) for i, j in {(int((x - X0) // TS), int((z - Z0) // TS)) for x, z in q.segmentize(20).coords}]); q = q.difference(hit.buffer(.45)); q = max(q.geoms, key=lambda v: v.length) if hasattr(q, 'geoms') else q
                    if q.length > 34: out.append((n, [[round(a, 1), round(b, 1)] for a, b in q.simplify(.15).coords], q.length))
    return out
def mapimg():
    """the map: drawn from the same footprints the town is built from"""
    import cairocffi as C
    X, Z, W_, H_ = MAPR; k = 2.; sf = C.ImageSurface(C.FORMAT_RGB24, int(W_ * k), int(H_ * k)); c = C.Context(sf); c.scale(k, k); c.translate(-X, -Z); col = lambda h: c.set_source_rgb(*(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    def poly(g, h):
        for q in (g.geoms if hasattr(g, 'geoms') else [g]):
            if q.geom_type != 'Polygon' or q.is_empty: continue
            for r in [q.exterior, *q.interiors]: c.move_to(*r.coords[0]); [c.line_to(*p) for p in r.coords[1:]]; c.close_path()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); col(h); c.fill()
    bx = sbox(X, Z, X + W_, Z + H_); cl = lambda g: g.intersection(bx); col('#e6ecfc'); c.paint(); poly(cl(NAT['green']), '#d5e6df'); poly(cl(NAT['wood']), '#bcd6cb'); poly(cl(unary_union([p for p, s in NAT['pitch']])), '#c3e0d0')
    for q, w, b, n in hgt.BURNS: c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; col('#86a6ea'); c.set_line_width(4.5); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    poly(cl(unary_union([PAVEP, PATHP])), '#c3c9e4'); poly(cl(TRAILP), '#c9bfae'); poly(cl(ROADP), '#ffffff')
    for r in ROADS:
        if r['hw'] in ('primary', 'secondary', 'tertiary') and r['line'].intersects(bx): c.move_to(*r['line'].coords[0]); [c.line_to(*p) for p in r['line'].coords[1:]]; col('#ffd98a'); c.set_line_width(r['w'] * 2 - .6); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
    poly(cl(unary_union([b['poly'] for b in bld.BLD if not b['kind'].startswith('sp_')])), '#b3a4c4'); poly(cl(unary_union([b['poly'] for b in bld.BLD if b['kind'].startswith('sp_')] + [P['BL'].intersection(ZONE)])), '#8d1737')
    poly(bx.buffer(5).difference(PLAY.buffer(3)), '#e6ecfc') if 0 else None; m = bx.buffer(5).difference(PLAY)                                   # what lies outside is paler
    for q in (m.geoms if hasattr(m, 'geoms') else [m]):
        for r in [q.exterior, *q.interiors]: c.move_to(*r.coords[0]); [c.line_to(*p) for p in r.coords[1:]]; c.close_path()
    c.set_source_rgba(.90, .925, .985, .62); c.fill(); c.select_font_face('Figtree', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD); used = []; names = {}
    for r in ROADS:
        if r['name'] and r['name'] != 'Great Western Road': names.setdefault(r['name'], []).append(r['line'])
    for n, L in sorted(names.items(), key=lambda q: -sum(l.length for l in q[1])):
        g = linemerge(L) if len(L) > 1 else L[0]; l = max(g.geoms, key=lambda v: v.length) if hasattr(g, 'geoms') else g; l = l.intersection(PLAY.buffer(4)); l = max(l.geoms, key=lambda v: v.length) if hasattr(l, 'geoms') else l
        big = n in ('Dumbarton Road', 'Glasgow Road', 'Faifley Road', 'Kilbowie Road'); fs = 8.5 if big else 6.2; c.set_font_size(fs); w = c.text_extents(n)[2]
        if l.is_empty or l.length < 16: continue
        for f in ([.2, .5, .8] if big and l.length > 500 else [.5, .38, .62, .25, .75]):
            d = l.length * f; a, e = l.interpolate(max(0, d - w / 2)), l.interpolate(min(l.length, d + w / 2)); t = math.atan2(e.y - a.y, e.x - a.x); t = t if abs(t) <= math.pi / 2 else t - math.copysign(math.pi, t); m = Point((a.x + e.x) / 2, (a.y + e.y) / 2); bb = LineString([(m.x - math.cos(t) * w / 2, m.y - math.sin(t) * w / 2), (m.x + math.cos(t) * w / 2, m.y + math.sin(t) * w / 2)]).buffer(fs * .5)
            if any(bb.intersects(u) for u in used): continue
            used.append(bb); c.save(); c.translate(m.x, m.y); c.rotate(t); c.move_to(-w / 2, fs * .34); c.text_path(n); c.set_source_rgba(1, 1, 1, .92); c.set_line_width(2.4); c.stroke_preserve(); col('#4b5590'); c.fill(); c.restore()
            if not (big and l.length > 500): break
    sf.write_to_png('/tmp/map.png'); im = cv2.imread('/tmp/map.png'); cv2.imwrite(OUT + 'map.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 80]); print('map', im.shape, os.path.getsize(OUT + 'map.webp') // 1024, 'KB')
MAPR = [-680, -775, 2250, 850]
if __name__ == '__main__':
    if 'doors' in sys.argv or not os.path.exists(TMP + 'doors.pkl'): pickle.dump(doors(), open(TMP + 'doors.pkl', 'wb'))
    D_ = pickle.load(open(TMP + 'doors.pkl', 'rb')); 'map' in sys.argv and mapimg(); KN = [k for k, _, _ in ROOMS]; out = []; seen = set()
    for x, z, a, k, st_ in D_:
        i = next((j for j, (n, kk, near) in enumerate(ROOMS) if k == kk and (near is None or any(math.dist((x, z), q) < 1.2 for q in near))), None)
        if i is None and (k in ('strip',) or (k.startswith('sp_') and k not in ('sp_ten11', 'sp_ten9', 'sp_hpT', 'sp_hpL', 'sp_hpP', 'sp_agcorner'))): continue                         # shops and schools are shut
        if not PLAY.buffer(.5).contains(Point(x, z)): continue
        q = round(x * 5), round(z * 5), (i + 1) if i is not None else 0
        if q in seen: continue
        seen.add(q); out += [round(x * 10), round(z * 10), round((a if a is not None else 0) * 100), q[2]]
    wk = walks(); print(len(out) // 4, 'doors open', len(wk), 'walks', round(sum(w[2] for w in wk)), 'units')
    J_ = dict(play=[[round(a, 1), round(b, 1)] for a, b in PLAY.exterior.coords[:-1]], rooms=KN, doors=out, pts=PTS, walk=[[n, [v for p in q for v in p]] for n, q, _ in wk], map=MAPR); s = _json.dumps(J_, separators=(',', ':')); open(OUT + 'town.json', 'w').write(s); print('town.json', len(s) // 1024, 'KB', {k: [round(v, 1) for v in q] for k, q in PTS.items() if not isinstance(q[0], list)})
