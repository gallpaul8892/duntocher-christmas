"""Clydebank: everything the current street map holds beyond Duntocher, in the same form as the first town's map data. python3 cbmap.py draws a check sheet."""
import json, os, pickle, math, numpy as np, sys
from shapely.geometry import Polygon, LineString, Point, box as sbox, MultiPolygon
from shapely.ops import unary_union, polygonize, linemerge
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE)); CB = GAME + '/cb/'; sys.path.append(CB); S = .7114
wx = lambda lo: (lo + 4.418) * 44366. - 54.32; wz = lambda la: -190.4 - (la - 55.9262) * 79193.
W2 = lambda r: [(wx(b), wz(a)) for a, b in r]
_T = json.load(open(CB + 'tiles.json')); OLDT = {tuple(t) for t in _T['old']}; NEWT = {tuple(t) for t in _T['new']}; REGION = Polygon(_T['pol'])
RAW = json.load(open(GAME + '/osm/cb/osm.json')); BX = (-2800, -900, 2060, 3000)
def cached(name, f):
    p = CB + name + '.pkl'
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    v = f(); pickle.dump(v, open(p, 'wb')); return v
# ---- the river: everything on the water side of the high-water line
def _river():
    m = linemerge([LineString(W2(p)) for t, i, g, p in RAW if t == 'w' and g.get('natural') == 'coastline' and len(p) > 1]); g = sorted(m.geoms, key=lambda l: -l.length); q = Polygon(list(g[0].coords) + list(g[1].coords)).buffer(0)
    dock = [Polygon(W2(p)).buffer(0) for t, i, g, p in RAW if t == 'w' and g.get('waterway') == 'dock' and len(p) > 3]; return unary_union([q] + dock).buffer(0)
RIVER = cached('river', _river)
# ---- how wide each kind of road is, from its lanes
def width(g):
    """half the width between the kerbs in metres, and whether it has pavements"""
    h = g.get('highway'); n = g.get('name', ''); one = g.get('oneway') == 'yes' or g.get('junction') in ('roundabout', 'circular'); sw = g.get('sidewalk') or g.get('sidewalk:both')
    try: ln = float(g.get('lanes', ''))
    except ValueError: ln = None
    try: wd = float(g.get('width', '').replace('m', '').strip())
    except ValueError: wd = None
    if ln is None and (n in ('Great Western Road', 'Langfaulds Roundabout') and one): ln = 2.
    base = {'trunk': 3.9, 'trunk_link': 2.6, 'primary': 4.35, 'primary_link': 2.6, 'secondary': 3.8, 'tertiary': 3.7, 'tertiary_link': 2.6, 'residential': 2.9, 'unclassified': 3.2, 'service': 1.9, 'pedestrian': 2.6, 'construction': 2.6, 'living_street': 2.6}.get(h)
    if base is None: return None
    if h == 'service': base = {'parking_aisle': 2.7, 'driveway': 1.45, 'alley': 1.7, 'drive-through': 1.7}.get(g.get('service'), 2.3 if not one else 1.8)
    elif ln: base = max(base if not one and h not in ('trunk', 'primary') else 1.9, ln * (3.65 if h in ('trunk', 'trunk_link') or n == 'Great Western Road' else 3.2) / 2 + .15)
    elif one and h in ('primary', 'secondary', 'tertiary'): base = 2.6
    if h == 'pedestrian' and n in ('Sylvania Way South', 'Britannia Way', 'Carinthia Way', 'Sylvannia Way'): base = 4.2
    if wd and 2 < wd < 25: base = wd / 2
    pave = h in ('primary', 'secondary', 'tertiary', 'residential', 'living_street') or h == 'unclassified' and (g.get('lit') == 'yes' or sw in ('both', 'left', 'right'))
    if n == 'Great Western Road' or h.endswith('_link') or h == 'trunk': pave = sw in ('both', 'left', 'right')
    if sw in ('no', 'none', 'separate') and h not in ('residential',): pave = False
    if g.get('bridge') == 'yes' and h in ('primary', 'secondary', 'tertiary', 'unclassified', 'residential') and n != 'Great Western Road': pave = True
    return base, int(pave)
KEEP = ('building', 'highway', 'natural', 'landuse', 'leisure', 'amenity', 'shop', 'railway', 'waterway', 'man_made', 'barrier', 'historic', 'tourism', 'power', 'public_transport', 'office')
def ways(have, inside):
    """what the first town's data lacks. have: the ids it already holds; inside(x, z): is this spot part of the town that is finished"""
    out = []
    for t, i, g, p in RAW:
        if (t, i) in have: continue
        rs = [p] if t != 'r' else [r for m, r in p if m in ('outer', '') and len(r) > 2]
        if not rs or not rs[0]: continue
        if t == 'r' and 'building' not in g and g.get('natural') not in ('wood', 'scrub') and not g.get('landuse') and not g.get('leisure'): continue
        q = np.array([W for r in rs for W in W2(r)]); c = (q.min(0) + q.max(0)) / 2
        if q[:, 0].max() < BX[0] or q[:, 0].min() > BX[2] or q[:, 1].max() < BX[1] or q[:, 1].min() > BX[3]: continue
        if g.get('highway') and len(q) > 1: ok = np.mean([inside(*v) for v in q]) < .5
        else: ok = not inside(*c)
        if not ok: continue
        if g.get('bridge') and g.get('layer') and g.get('highway') in ('cycleway', 'footway', 'trunk') and len(q) > 1 and LineString(q).length > 500: g = {**g, 'erskine': 1}; continue
        out.append((t, i, g, [list(v) for v in rs[0]] if len(rs) == 1 else [[list(v) for v in r] for r in rs]))
    return out
