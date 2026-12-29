"""What the photographs of the town centre show that the map doesn't say: which blocks are stone tenements, which have shops, which way they face. Applied to the buildings as they're loaded."""
import numpy as np, math
from shapely.geometry import Point
from shapely.strtree import STRtree
BL, PK, RD = (.44, .375, .265), (.43, .315, .225), (.36, .17, .105)
tn = lambda col=BL, shops=0, bays=0: dict(kind='ctene', tn=dict(col=col, shops=shops, bays=bays))
use = lambda u, k='cblock': dict(kind=k, use=u)
T = {235515085: tn(), 235515081: tn(), 235515086: tn(), 235515090: tn(BL, 0, 1), 235511610: tn(), 235511619: tn(), 235515082: tn(), 235511631: tn(PK, 1), 235511614: tn(PK, 1), 235511626: tn(PK, 1),
     1390458495: use('civic'), 1390458496: use('civic'),
     1222020925: dict(kind='cretail', use='wshop', tn=dict(col=(.27, .195, .135))), 1385089192: use('wshop', 'cretail'), 647044878: use('civic'), 123757593: use('civic'), 207951283: use('office'), 235026070: use('civic'), 508162207: use('shop'), 508699607: use('civic'), 1232794123: use('work', 'cwork'),
     229203321: use('wshop', 'cretail'), 802304582: use('gflats'), 229203403: use('gflats'), 229203401: use('gflats'), 229203329: use('gflats'), 229203324: use('gflats'), 229203291: use('gflats'),
     229203293: dict(kind='cretail', use='wshop', tn=dict(col=(.42, .43, .43), mat='vclad', low=(.16, .085, .06))),
     235515079: use('office'), 235515084: use('office'), 235515077: use('wshop', 'cretail'), 235515076: use('wshop', 'cretail'), 235511606: use('wshop', 'cretail'), 235515074: use('office'),
     235511628: use('gflats'), 235511623: use('gflats'), 235511621: use('gflats'), 235511612: use('gflats'), 1377242574: use('gflats'), 507843118: use('gflats'), 1305478287: use('qflats'), 131414198: use('office'), 508699608: use('gflats'), 1150044468: use('office')}
PINK = (.375, .205, .145)
def tenement(b):
    """tall, narrow and slated: a stone tenement, whatever the map calls it"""
    q = b['cb']; x, z = b['cen']; return b['kind'] in ('cmod', 'cflat', 'ctene') and q['e'] >= 10.4 and q['rise'] >= 1.75 and 6.6 <= b['W'] <= 13.6 and b['L'] >= 7.5 and (not b.get('rc') or b['rc'][0] - b['rc'][2] < .035) and (x < -70 and z > 780 or x > 1040)
SHOPS_ = {229203393: 1, 478251215: 1, 229203389: 1}
def patch(BLD, ROADS):
    main = [r for r in ROADS if r['hw'] in ('primary', 'secondary', 'tertiary') and not r['tun']]; MT = STRtree([r['line'] for r in main]); BT = STRtree([b['poly'] for b in BLD]); n = 0
    for i, b in enumerate(BLD):
        if not b.get('new'): continue
        t = T.get(b['id'])
        if t is None and (tenement(b) or b['id'] in SHOPS_): t = tn(PINK if b['cen'][0] < -430 else BL if int(b['cen'][0] + b['cen'][1]) // 160 % 2 else RD, SHOPS_.get(b['id'], 0), 1 if b['cen'][0] < -430 or int(b['cen'][0]) // 120 % 2 else 0)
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
