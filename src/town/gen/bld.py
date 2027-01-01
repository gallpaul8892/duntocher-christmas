"""What each building is: its rectangle, which way it faces, and the kind of house, from the map and from street photos."""
from base import *
import random
NAMED = [r for r in ROADS if r['name'] and r['name'] != 'Great Western Road' and r['side']]; NT = STRtree([r['line'] for r in NAMED])
ALLR = [r for r in ROADS if r['name'] != 'Great Western Road']; AT_ = STRtree([r['line'] for r in ALLR]); NAMED0, ALLR0 = [r for r in NAMED if not r['new']], [r for r in ALLR if not r['new']]; NT0, AT0 = STRtree([r['line'] for r in NAMED0]), STRtree([r['line'] for r in ALLR0])
SPECIAL = dict(stmary=(13, -106), stmaryhall=(-6, -80), stmaryps=(-53, -85), priest=(-3, -111), stand=(15, -127), hip=(-10, -61), west=(-103.5, 54.5), carleithps=(-508, -28), library=(58.8, -74.5), glenhead=(54, -90), trinity=(220, -18), sports=(205, -47), goldenhill=(526, -90), esso=(427, -121), spring=(403, -121), exchange=(367, -143), hotel=(667, -78), pfc=(782, -378), dublet=(650, -308), edin=(893, -571), nursery=(879, -522), stjps=(1334, -328), stjc=(1338, -463), lifestyle=(1388, -381), coop=(1232, -482), peugeot=(619, 16), vets=(690, -44), ten11=(513, -80.4), ten9=(524.8, -79), tyres=(376.6, -106.5))
def kind_of(n, L, Wd, a, x, z, tg):
    if a < 27 or Wd < 3.6: return 'shed'
    flat = L >= 25 and Wd >= 9.2
    if tg.get('building') in ('garage',): return 'shed'
    if n in ('Beeches Road', 'Beeches Avenue', 'Beeches Terrace', 'Carleith Avenue', 'Carleith Terrace', 'Stark Avenue', 'Dalgleish Avenue', 'Bissett Crescent', 'Dunn Street', 'Auchentoshan Avenue', 'Morrison Street'):
        if n == 'Beeches Road' and x < -330: return 'semi70'
        if n == 'Beeches Road' and x > 60: return 'brick90'
        return 'c30'
    if n in ('Craigielea Road', 'Redmoss Road', 'Hillend Crescent'): return 'flats3' if flat or (L >= 22 and Wd >= 9.5) else 'terr60' if L > 9 or Wd > 6 else 'semi70'
    if n in ('Blantyre Crescent', 'Russell Road', 'Davidson Quadrant', 'Fynloch Place', 'Cunningham Drive'): return 'semi70'
    if n in ('Farm Road', 'Mirren Drive', 'Glenhead Crescent', 'Craighirst Drive', 'Heather Avenue', 'Birny Hill Court', 'Breval Crescent', 'Hillcrest Avenue'):
        if flat and z > -262: return 'flats3'
        return 'bung60' if (L > 11.5 and Wd > 7.8 and random.Random(int(x) // 60 * 7 + int(z) // 50).random() < .45) else 'semi70'
    if n in ('Braehead Avenue', 'Braehead Crescent', 'Braehead Road'): return 'bung60' if L > 9.5 else 'semi70'
    if n in ('Greenside Road', 'Duncombe Avenue', 'Westburn Crescent', 'Roman Hill Road', 'Dunellan Drive', 'Croftpark Road'): return 'bung60' if L > 10.4 else 'semi70'
    if n in ('Burnside Crescent', 'Cochno Gardens', 'Cochno Brae', 'Hogan Court', 'Antonine Gardens', 'Spinners Lane', 'Spinners Court', 'Craigs Avenue', 'Milldam Road', 'Fairways View', 'Colbreggan Gardens', 'St Helena Crescent', 'Foxknowe Gardens', 'Auchinleck Road', 'Auchinleck Terrace', 'Doublet Court', 'Wishart Avenue', 'Knowes View'):
        return 'brick90'
    if n in ('Fullers Gate',): return 'turn' if L > 24 else 'brick90'
    if n in ('Jamieson Court', 'Orbiston Drive', 'Colbreggan Court', 'Veitches Court', 'Goldenhill Court'): return 'turn' if L > 15 else 'brick90'
    if n in ('Thomson Place', 'Cameron Square', 'Cochno Road', 'Roman Road', 'Roman Court', 'Hillside Park', 'Glasgow Road', 'Hardgate Roundabout'): return 'villa'
    if n in ('Dumbarton Road', 'Duntiglennan Road', 'Chapel Road', 'Antonine Gate'): return 'old' if x < 160 else 'villa'
    if n == 'Faifley Road':
        if z < -455 and 860 < x < 1200 and L > 22: return 'turn'
        if flat: return 'white90' if x < 960 else 'bryson'
        return 'terr60' if L > 11 else 'brick90'
    if n in ('Lawmuir Crescent', 'Whitehill Crescent'): return 'turq' if flat else 'terr60'
    if n in ('Craigpark Street',): return 'craigpark' if flat else 'terr60'
    if n in ('Swallow Road', 'Craigbanzo Street', 'Craighaw Street', 'Field Road', 'Burnbrae Street', 'Craigton Street', 'Douglas Muir Road', 'Orbiston Place'): return ('old4' if (int(x) // 90 + int(z) // 90) % 2 else 'bryson') if flat else 'terr60'
    if x > 540 and z < -120: return ('bryson' if flat else 'terr60') if a > 40 else 'terr60'
    return 'villa' if z > -150 else 'semi70'
# what the photographs show round the foot of Dalgleish Avenue, where the street's name alone gave the wrong house
OVR = {1375781762: 'sp_dalshop', 1235140938: 'sp_agcorner', 1235140939: 'agflat', 1235140936: 'agrow', 1235140937: 'agrow', 1235140940: 'agrow', 1235140941: 'agrow', 1235140942: 'agrow', 1235140943: 'bung60', 1235140944: 'bung60', 1375781757: 'lowrow', 1375781758: 'lowrow', 1375781759: 'lowrow', 1375781760: 'lowrow', 1375781761: 'lowrow',
    1375781755: 'mrow', 1375781756: 'mrow', 1235141006: 'dterr', 1235141007: 'dterr', 1235141008: 'dterr', 1383834381: 'mrow', 1383834382: 'mrow', 1383834383: 'mrow', 1383834384: 'mrow', 1383834389: 'mrow', 1383834370: 'mrow', 1383834371: 'mrow', 1383834387: 'bung60', 1383834388: 'shed'}
FACE = {1375781757: (.3, .95), 1375781758: (.3, .95), 1375781759: (.3, .95), 1375781760: (.3, .95), 1235140939: (.04, 1.)}
CBKIND = {}
def _build():
    import cbbld; from shapely.prepared import prep as _prep0; _pf = _prep0(FULL); _in = lambda c: _pf.contains(c)
    out = []; zone = ZONE.buffer(-1); strip = pickle.load(open(TMP + 'strip_d.pkl', 'rb')); sb = unary_union([Polygon(b[0]).buffer(0) for b in strip['boxes'] if b[1] == 9 and len(b[0]) > 2])
    for t, i, tg, g in D:
        if 'building' not in tg or i in gmap.GONE: continue
        p = Polygon(W2(max(rings(g), key=len))).buffer(0)
        if p.is_empty or p.area < 3: continue
        if p.geom_type != 'Polygon': p = max(p.geoms, key=lambda q: q.area)
        c = p.centroid
        nw = not 9000000 <= i < 9500000 and ((t, i) not in OLDID or newside(c.x, c.y))
        if nw and not _in(c): continue
        if not nw and (c.x > 1660 or c.x < -700 or c.y > 200 or c.y < -860): continue
        if p.intersection(sb).area > .12 * p.area: continue                # the old street already has it
        m = p.minimum_rotated_rectangle; q = np.array(m.exterior.coords)[:4]; e0, e1 = q[1] - q[0], q[2] - q[1]
        if np.linalg.norm(e0) < np.linalg.norm(e1): u, L, Wd = e1 / np.linalg.norm(e1), np.linalg.norm(e1), np.linalg.norm(e0)
        else: u, L, Wd = e0 / np.linalg.norm(e0), np.linalg.norm(e0), np.linalg.norm(e1)
        cen = q.mean(0); v = np.array([-u[1], u[0]]); near, any_ = (NAMED[NT.nearest(c)], ALLR[AT_.nearest(c)]) if nw else (NAMED0[NT0.nearest(c)], ALLR0[AT0.nearest(c)])
        # the front is the side whose street is closest and can be seen
        best = None
        for d, ext, wide in ((v, Wd / 2, L), (-v, Wd / 2, L), (u, L / 2, Wd), (-u, L / 2, Wd)):
            f = cen + d * ext; r = min((r for r in (near, any_)), key=lambda r: r['line'].distance(Point(f)) + (0 if r['side'] else 6)); np_ = r['line'].interpolate(r['line'].project(Point(f))); k = np.array([np_.x, np_.y]) - f; dist = np.linalg.norm(k); fac = (k @ d) / (dist + 1e-6); cost = dist * (2.2 - fac) + (0 if wide >= .8 * L else 7 if L / Wd < 1.7 else 40)
            if best is None or cost < best[0]: best = (cost, d, ext, wide, r['name'] or near['name'])
        _, d, ext, wide, _n = best; n = near['name']; a = p.area / S / S
        if nw:
            k, q_, rc_ = cbbld.info(i, tg, p, n, L / S, Wd / S, a); k = tg.get('gk') or CBKIND.get(i, k)
            if k in ('shed',) and abs(d @ v) > .5 and L > 1.2 * Wd: r_ = min((near, any_), key=lambda r: r['line'].distance(c)); z_ = r_['line'].interpolate(r_['line'].project(c)); d = u if u @ np.array([z_.x - c.x, z_.y - c.y]) > 0 else -u; ext, wide = L / 2, Wd
            out.append(dict(id=i, poly=p, cen=cen, u=u, L=L, W=Wd, d=d, ext=ext, wide=wide, street=n, kind=k, tag=tg, fill=p.area / m.area, rc=rc_, st=None, cb=q_, new=1)); continue
        k = kind_of(n, L / S, Wd / S, a, c.x, c.y, tg)
        if p.contains(Point(29, -68)): k = 'sp_hip'
        if p.contains(Point(1, -28)): k = 'villa'
        for s, (x, z) in SPECIAL.items():
            if p.buffer(1).contains(Point(x, z)) or (s in () and c.distance(Point(x, z)) < 6): k = 'sp_' + s
        if tg.get('building') in ('retail',) or (590 < c.x < 735 and -100 < c.y < -55 and a > 90): k = k if k.startswith('sp_') else 'sp_shopsN'
        if 612 < c.x < 685 and -45 < c.y < 6 and a > 60 and not k.startswith('sp_'): k = 'sp_shopsS'
        if (abs(c.x + 3) < 4 and abs(c.y + 174) < 4): k = 'sp_club'
        if tg.get('shop') == 'convenience' and not k.startswith('sp_'): k = 'sp_news'
        if c.distance(Point(643, -307)) < 4: k = 'sp_dublet'
        if c.distance(Point(479.1, -117.6)) < 5: k = 'sp_hghall'
        for x, z, kk in ((427.5, -85, 'hpL'), (437.1, -82.6, 'hpP'), (446.9, -79.7, 'hpT'), (463.7, -76.2, 'hpT'), (477.6, -74.7, 'hpL'), (492.5, -71.6, 'hpL'), (354.3, -112, 'tyres')):      # Hillside Park and the units by the burn
            if c.distance(Point(x, z)) < 2.5: k = 'sp_' + kk
        if tg.get('name') == "St Joseph's Church Hall": k = 'sp_hall'
        if tg.get('name') == 'Duntocher Trinity Parish Church': k = 'sp_trinity'
        if tg.get('building') in ('school', 'church', 'sports_centre', 'industrial', 'roof') and not k.startswith('sp_'): k = 'sp_' + tg['building']
        if i in gmap.KIND: k = gmap.KIND[i]
        if tg.get('gk'): k = tg['gk']
        if i in OVR: k = OVR[i]
        if i in FACE: d = v if v @ np.array(FACE[i]) > 0 else -v; ext, wide = Wd / 2, L
        if tg.get('face'): w_ = np.array(tg['face']); d = max((v, -v, u, -u), key=lambda q: q @ w_); ext, wide = (Wd / 2, L) if abs(d @ v) > .5 else (L / 2, Wd)
        elif i >= 9100000 and k == 'shed' and L / S < 9 and abs(d @ v) > .5 and L > 1.2 * Wd: r = min((near, any_), key=lambda r: r['line'].distance(c)); q_ = r['line'].interpolate(r['line'].project(c)); d = u if u @ np.array([q_.x - c.x, q_.y - c.y]) > 0 else -u; ext, wide = L / 2, Wd      # a garage opens at its end
        out.append(dict(id=i, poly=p, cen=cen, u=u, L=L, W=Wd, d=d, ext=ext, wide=wide, street=n, kind=k, tag=tg, fill=p.area / m.area, rc=gmap.ROOF.get(i), st=gmap.STOREYS.get(i)))
    return out
def _build_():
    """what already stands in the first town stays exactly as it was built"""
    o = _build(); q = {(b['id'], round(b['cen'][0], 1), round(b['cen'][1], 1)): b for b in pickle.load(open(os.path.join(ROOT, 'tmp_old', 'bld.pkl'), 'rb'))}
    for b in o:
        k = q.get((b['id'], round(b['cen'][0], 1), round(b['cen'][1], 1)))
        if k and not b.get('new'): b.update({z: k[z] for z in ('d', 'ext', 'wide', 'street', 'kind', 'u', 'L', 'W', 'cen')})
    return o
BLD = cached('bld', _build_)
import duntlook; duntlook.assign(BLD, S)
import cbtown; TURNED = cbtown.patch(BLD, ROADS)
ASKEW = {}
def _square(keep=()):
    """stepped and crossed plans: the smallest box round them can lie at a slant to their walls. Turn the front to the nearest wall direction"""
    for b in BLD:
        if b['fill'] > .93 or b['poly'].area < 40 or b['id'] in keep or b['kind'].startswith('sp_'): continue
        e = np.diff(np.array(b['poly'].exterior.coords), axis=0); l = np.hypot(*e.T); z = (l ** 2 * np.exp(4j * np.arctan2(e[:, 1], e[:, 0]))).sum(); d = b['d']
        if abs(z) < .93 * (l ** 2).sum(): continue
        x = (math.atan2(d[1], d[0]) - np.angle(z) / 4 + math.pi / 4) % (math.pi / 2) - math.pi / 4
        if abs(x) < math.radians(4): continue
        c, s_ = math.cos(-x), math.sin(-x); tn = lambda v: np.array([v[0] * c - v[1] * s_, v[0] * s_ + v[1] * c]); b['d'], b['u'] = tn(b['d']), tn(b['u']); p = np.array(b['poly'].exterior.coords); u = b['u']; v = np.array([-u[1], u[0]]); a, t = p @ u, p @ v; b['L'], b['W'] = np.ptp(a), np.ptp(t); b['cen'] = u * (a.min() + a.max()) / 2 + v * (t.min() + t.max()) / 2; along = abs(b['d'] @ u) > .7; b['ext'], b['wide'] = (b['L'] / 2, b['W']) if along else (b['W'] / 2, b['L']); b['fill'] = b['poly'].area / (b['L'] * b['W']); ASKEW[b['id']] = math.degrees(x)
_square((1699204, 507846620, 1334603229))
if __name__ == '__main__':
    from collections import Counter
    inn = [b for b in BLD if FULL.contains(Point(*b['cen']))]; print(len(BLD), len(inn)); print(Counter(b['kind'] for b in inn).most_common())
    for b in inn:
        if b['kind'].startswith('sp_') or b['poly'].area / S / S > 700: print(b['kind'], b['street'], 'c', b['cen'].round(), 'LW %.0f %.0f' % (b['L'] / S, b['W'] / S), 'n', len(b['poly'].exterior.coords) - 1, b['tag'].get('name', ''), b['tag']['building'])
