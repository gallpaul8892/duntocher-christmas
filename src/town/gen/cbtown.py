"""What the photographs of the town centre show that the map doesn't say: which blocks are stone tenements, which have shops, which way they face. Applied to the buildings as they're loaded."""
import numpy as np, math
from shapely.geometry import Point
from shapely.strtree import STRtree
BL, PK, RD = (.44, .375, .265), (.43, .315, .225), (.36, .17, .105)
tn = lambda col=BL, shops=0, bays=0: dict(kind='ctene', tn=dict(col=col, shops=shops, bays=bays))
use = lambda u, k='cblock': dict(kind=k, use=u)
T = {235515085: tn(), 235515081: tn(), 235515086: tn(), 235515090: tn(BL, 0, 1), 235511610: tn(), 235511619: tn(), 235515082: tn(), 235511631: tn(PK, 1), 235511614: tn(PK, 1), 235511626: tn(PK, 1),
     1390458495: use('civic'), 1390458496: use('civic'),
     235515079: use('office'), 235515084: use('office'), 235515077: use('wshop', 'cretail'), 235515076: use('wshop', 'cretail'), 235511606: use('wshop', 'cretail'), 235515074: use('office'),
     235511628: use('gflats'), 235511623: use('gflats'), 235511621: use('gflats'), 235511612: use('gflats'), 1377242574: use('gflats'), 507843118: use('gflats'), 1305478287: use('qflats'), 131414198: use('office'), 508699608: use('gflats'), 1150044468: use('office')}
def patch(BLD, ROADS):
    main = [r for r in ROADS if r['hw'] in ('primary', 'secondary', 'tertiary') and not r['tun']]; MT = STRtree([r['line'] for r in main]); BT = STRtree([b['poly'] for b in BLD]); n = 0
    for i, b in enumerate(BLD):
        if not b.get('new'): continue
        t = T.get(b['id'])
        if t: b['kind'] = t['kind']; b['cb'] = dict(b['cb'], use=t.get('use', b['cb'].get('use'))); b['tn'] = t.get('tn')
        x, z = b['cen']
        if z < 945 and x > -400 or b['cb']['e'] < 6.5 and b['kind'] not in ('ctene',) or b['kind'] in ('cchurch', 'ctank', 'croof', 'ctower'): continue
        def score(d):
            f = np.array(b['cen']) + d * b['ext']; p = Point(f); k = int(MT.nearest(p)); q = main[k]['line'].interpolate(main[k]['line'].project(p)); v = np.array([q.x, q.y]) - f; L = np.linalg.norm(v)
            if L > 24 or v @ d < .6 * L: return 99.
            from shapely.geometry import LineString as LS; s = LS([f + d * .5, (q.x, q.y)]); return 99. if any(j != i and BLD[j]['poly'].intersects(s) for j in BT.query(s)) else L
        a, e = score(b['d']), score(-b['d'])
        if a > 90 and e < 90: b['d'] = -np.array(b['d']); n += 1
    return n
