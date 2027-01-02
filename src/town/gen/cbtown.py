"""What the photographs of the town centre show that the map doesn't say: which blocks are stone tenements, which have shops, which way they face. Applied to the buildings as they're loaded."""
import cblooks
import numpy as np, math
from shapely.geometry import Point
from shapely.strtree import STRtree
BL, PK, RD = (.44, .375, .265), (.43, .315, .225), (.36, .17, .105)
tn = lambda col=BL, shops=0, bays=0: dict(kind='ctene', tn=dict(col=col, shops=shops, bays=bays))
use = lambda u, k='cblock': dict(kind=k, use=u)
WBL = (.33, .285, .205)
T = {1312813295: tn((.27, .115, .075), 1, 1), 1312813296: tn((.27, .115, .075), 1, 1), 1312813298: tn((.27, .115, .075), 1, 1), 235517781: dict(kind='ctene', tn=dict(col=(.40, .185, .11), shops=1, bays=0, n=3)), 207951232: dict(kind='ctene', tn=dict(col=(.475, .335, .225), shops=0, bays=0, fr=(.028, .095, .055))), 1197591361: dict(kind='cstone'), 1197591363: dict(kind='cstone'), 1355932728: dict(kind='cmcg'), 208048463: tn(RD, 1, 0), 187952710: tn((.27, .105, .072), 1, 1), 208048493: tn(RD, 1, 1), 208048490: tn(RD, 0, 1), 208048489: tn(RD, 0, 1), 208048500: tn(RD, 0, 1), 208048495: tn(RD, 0, 1), 208048486: tn(RD, 1, 1), 208048464: tn(RD, 1, 1), 208048478: tn(RD, 1, 1), 208048481: tn(RD, 0, 1), 208048494: tn(RD, 1, 1), 208048484: tn(RD, 0, 1), 1385089194: tn(WBL, 1, 1), 1385089195: tn(WBL, 1, 1), 1385089196: dict(kind='cblock', use='rflats'), 235515085: tn(), 235515081: tn(), 235515086: tn(), 235515090: tn(BL, 0, 1), 235511610: tn(), 235511619: tn(), 235515082: tn(), 235511631: tn(PK, 1), 235511614: tn(PK, 1), 235511626: tn(PK, 1),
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
ADD = {9100000001: ([(830, 1506), (825.3, 1492.7), (813.6, 1496.6), (818, 1510)], (.96, -.29), 'Kilbowie Road', 'ctene', dict(st=4, flat=False, al=True, e=10.9, rise=2.7, hip=0., med=12., name='', use=None)), 9100000011: ([(718.161, 351.42), (723.362, 359.854), (728.142, 367.163), (775.654, 367.163), (776.216, 361.541), (760.472, 360.697), (760.472, 354.231), (753.444, 353.669), (753.444, 360.135), (737.419, 360.135), (737.419, 350.014), (730.25, 350.014), (730.25, 351.42)], (0., 1.), 'Kilbowie Road', 'cblock', dict(st=1, flat=True, al=True, e=3.2, rise=0., hip=0., med=3.2, name='', use=None)), 9100000021: ([(-2559.5, -165.0), (-2555.4, -162.9), (-2543.7, -178.5), (-2547.9, -180.8)], (-.60, .80), 'Dumbarton Road', 'cretail', dict(st=1, flat=True, al=True, e=3.3, rise=0., hip=0., med=3.3, name='', use='wshop')), 9100000031: ([(531.5, 1699.5), (551.2, 1705.1), (549.3, 1711.6), (554.1, 1713.5), (554.1, 1720.4), (546.7, 1726.2), (537.0, 1722.2), (533.6, 1712.0), (528.5, 1710.6)], (.275, -.961), 'Second Avenue', 'cblock', dict(st=3, flat=True, al=True, e=10.6, rise=0., hip=0., med=10.6, name='', use=None))}      # buildings that stand there but aren't on the map: corners in metres, which way it faces
TURN = {1157306767: ((.434, -.90), 'cretail'), 1157306768: ((.464, -.886), 'cbrick'), 1157306766: ((.21, -.98), 'cbrick'), 1357880012: ((-.987, -.162), 'cstone'), 229203321: ((-.44, .90), 'cretail'), 1357880013: ((-.988, -.153), 'cstone'), 1368175903: ((.31, .951), 'cstone'), 1368175931: ((-.96, .29), 'cpark'), 1368175933: ((-.98, .21), 'cpost'), 1368175934: ((-.96, .28), 'cnewb'), 1368175924: ((-.97, .26), 'cnewb')}                                       # fronts the map's shape gets wrong
# the flats between Barclay Street and Stuart Street climb the hill in steps: one building on the map, eight on the ground (corners in world units, front, floors, height to the eaves)
SPLIT20 = {1389917116: ([(-1677.4, 232.0), (-1668.8, 231.6), (-1667.8, 234.8), (-1666.1, 235.4), (-1663.4, 233.4), (-1657.9, 240.3), (-1662.5, 245.3), (-1667, 239.6), (-1669.8, 238.4), (-1674.9, 240.1)], (-.258, -.966), 3),
           1389917115: ([(-1654.6, 272.9), (-1647.1, 268.8), (-1640.1, 266.2), (-1641.5, 261.5), (-1646.4, 255.5), (-1650.6, 258.5), (-1648.3, 261.2), (-1657.2, 264.5)], (.29, .956), 3),
           9100000101: ([(-1704.7, 239.2), (-1691.2, 235.6), (-1688.7, 243.95), (-1702.5, 247.9)], (-.258, -.966), 3), 9100000102: ([(-1691.2, 235.6), (-1677.4, 232.0), (-1674.9, 240.1), (-1688.7, 243.95)], (-.258, -.966), 3),
           9100000103: ([(-1698.4, 247.3), (-1692.2, 267.6), (-1686.7, 265.9), (-1692.9, 245.6)], (-.956, .294), 2), 9100000104: ([(-1693.7, 267.9), (-1689.8, 280.5), (-1683.6, 278.6), (-1687.5, 266.0)], (-.956, .294), 3),
           9100000105: ([(-1682.5, 281.4), (-1668.5, 277.1), (-1671.1, 268.7), (-1685.1, 273.0)], (.29, .956), 3), 9100000106: ([(-1668.5, 277.1), (-1654.6, 272.9), (-1657.2, 264.5), (-1671.1, 268.7)], (.29, .956), 3)}
def extra(BLD):
    import base; from shapely.geometry import Polygon
    for b in BLD:
        if b['id'] in TURN and not b.get('turned'): d = np.array(TURN[b['id']][0]); d = d / np.linalg.norm(d); u = np.array([-d[1], d[0]]); e = np.array(b['poly'].exterior.coords) - b['cen']; L, W = float(np.ptp(e @ u)), float(np.ptp(e @ d)); b.update(d=d, u=u, L=L, W=W, ext=W / 2, wide=L, kind=TURN[b['id']][1] if TURN[b['id']][1] != 'cbrick' else b['kind'], turned=1)
    for i, (q, d, st, k, cb) in ADD.items():
        if any(b['id'] == i for b in BLD): continue
        p = Polygon([(x * base.S, z * base.S) for x, z in q]); c = np.array(p.centroid.coords[0]); d = np.array(d) / np.linalg.norm(d); u = np.array([-d[1], d[0]]); e = np.array(p.exterior.coords) - c; L, W = np.ptp(e @ u), np.ptp(e @ d); BLD.append(dict(id=i, poly=p, cen=c, u=u, L=L, W=W, d=d, ext=W / 2, wide=L, street=st, kind=k, tag={'building': 'yes'}, fill=.95, rc=None, st=None, cb=cb, new=1)); base.P['BL'] = base.P['BL'].union(p)
    for i, (q, d, n) in SPLIT20.items():
        p = Polygon(q); c = np.array(p.centroid.coords[0]); d = np.array(d) / np.linalg.norm(d); u = np.array([-d[1], d[0]]); e = np.array(p.exterior.coords) - c; L, W = float(np.ptp(e @ u)), float(np.ptp(e @ d)); v = dict(poly=p, cen=c, u=u, L=L, W=W, d=d, ext=W / 2, wide=L, kind='cblock', rc=None, fill=.95, cb=dict(st=n, flat=False, al=True, e=8.6 if n == 3 else 5.8, rise=2.2, hip=0., med=9. if n == 3 else 6.4, name='', use='flats')); b = next((b for b in BLD if b['id'] == i), None)
        if b is not None: b.update(v)
        else: BLD.append(dict(v, id=i, street='Dumbarton Road' if i in (9100000103, 9100000104) else 'Barclay Street' if i < 9100000103 else 'Stuart Street', tag={'building': 'yes'}, st=None, new=1))
OPEN = (9100000031, 9100000021, 1157306767, 1093253436, 1093253437, 1093253433, 895577062, 1150765486, 1150765487, 1150765488, 508699608, 508699607, 139444531, 119476446, 507846620, 95792841, 507850190, 9100000011, 1164570477, 1164570479, 1164570481, 1164570515, 1157749349, 329967736, 1150044486, 1388556071, 187952710, 208048493, 208048486, 208048464, 208048478, 9100000001, 1158268921, 1357617750, 1385089192, 1222020925, 235511606, 235515077, 235515083, 235515076, 511990754, 235515084, 508162207, 208048463, 208048494, 478251215, 478251218, 235517781, 1312813295, 1312813296, 1312813298)      # doors straight on to the pavement: no garden, no fence
CLARF = (1368175931, 1368175932, 1368175933, 1368175934, 1368175935, 1368175936, 1385088837, 1368175927, 1368175926, 1368175925, 1368175924)
NODRV = (1368175903, 1357880013, 1357880012, *CLARF)                              # terraces whose front gardens have no drives
FSTY = {**{i: ('rail', .95) for i in CLARF}, 1357880013: ('redhedge', 1.3), 1357880012: ('redhedge', 1.9), 1368175903: ('bufrail', None), 208048488: ('brickrail', .9), 1368177718: ('rail', .95), 1388556070: ('rail', .95)}
_W, _CR = (.70, .695, .67), (.62, .585, .49)
LOOKS = {      # how a stretch of houses really looks, from the street pictures
 'av2': dict(mat='dash', pal=[(.335, .305, .25), (.37, .34, .28)], low=('brick', (.185, .062, .044), 2.75), fr=['UP'], rm='tile', rc=[(.15, .11, .085), (.13, .095, .075)], cm='brick', cc=(.20, .068, .046), wt=('win3', 'win3'), wf=2.0, base=(.15, .055, .04), porch=0., can=.05, fence=('none', .9)),
 'k90': dict(pal=[(.66, .65, .62), (.63, .62, .585)], mat='harl', low=('brick', (.24, .092, .062), 2.6), rc=[(.15, .10, .08), (.17, .11, .085)], fr=['BRF'], porch=.8, fence=('none', .9)),
 'mbl': dict(pal=[_CR, (.64, .61, .52)], mat='dash', rc=[(.12, .10, .085), (.15, .115, .09)], cm='brick', cc=(.14, .10, .085), wt=('win4', 'win3'), wf=2.4, fence=('rail', .95)),
 'wcr': dict(pal=[(.40, .355, .29), (.43, .385, .32), (.47, .43, .365), (.40, .225, .12)], mat='dash', rc=[(.105, .085, .065), (.12, .095, .07), (.105, .085, .065), (.27, .10, .062)], cm='dash', cc=(.33, .29, .235), wt=('win3', 'win2'), wf=1.8, base=(.10, .10, .10), porch=.0, can=.75, low=None),
 'mtN': dict(pal=[(.70, .69, .66), (.66, .65, .60), (.64, .60, .52)], mat='harl', low=('dash', (.335, .265, .185), 2.7), rm='tile', rc=[(.135, .115, .10), (.12, .105, .095)], cm='dash', cc=(.33, .28, .21), wt=('win4', 'win2'), wf=2.0, fr=['BRF'], porch=0., can=.1, fence=('brickrail', .9)),
 'mont': dict(mat='harl', pal=[(.655, .60, .475), (.68, .635, .53), (.63, .575, .46)], rm='slate', rc=[(.085, .08, .078), (.10, .09, .083)], cm='harl', cc=(.42, .36, .27), wt=('win2', 'win2'), wf=1.5, base=(.10, .085, .07), porch=0., can=.05, low=None, fence=('brickrail', .8), q=dict(flat=False, along=False, hip=0., st=2, rise=2.5, emin=4.9)),
 'kirk': dict(mat='dash', pal=[(.42, .365, .305), (.45, .395, .33), (.40, .35, .295)], rm='tile', rc=[(.17, .155, .14), (.15, .135, .12)], wt=('win4', 'win3'), wf=2.0, base=(.22, .19, .165), porch=.0, can=.35, low=None, fence=('rail', .9)),
 'haw': dict(mat='harl', pal=[(.665, .61, .455), (.665, .61, .455), (.44, .44, .43), (.66, .65, .62)], rm='slate', rc=[(.12, .115, .11), (.105, .10, .10)], cm='harl', cc=(.13, .11, .09), wt=('win3', 'win2'), wf=1.8, base=(.27, .062, .040), porch=.0, can=.1, low=None),
 'dryN': dict(one=1, col=[_W, (.60, .53, .43), (.66, .64, .59)], roofmat='tile', roofc=[(.30, .085, .05), (.26, .085, .052), (.29, .10, .06)], hip=1, bay=1, dorm=.5, low=('plain', (.35, .245, .165), .7), dash=(.33, .28, .22)),
 'dryS': dict(one=1, col=[_W, _W, (.66, .65, .62)], roofmat='tile', roofc=[(.15, .105, .08), (.10, .098, .096), (.17, .11, .085)], hip=1, bay=1, dorm=.45, low=None, dash=(.66, .655, .63)),
 'cled': dict(one=1, col=[_W, (.68, .67, .64), (.48, .315, .20)], roofmat='tile', roofc=[(.20, .145, .11), (.17, .125, .10), (.15, .115, .095)], bay=0, dorm=.12, low=None, dash=(.50, .47, .42)),
 'kilb': dict(one=1, col=[(.50, .44, .345), (.52, .47, .385)], roofmat='tile', roofc=[(.13, .098, .080)], bay=0, dorm=.0, low=('clad', (.17, .10, .065), .0), dash=(.42, .37, .30)) }
AV2 = (1368102744, 1368102745, 1368102699)
def look(b):
    """the stretch of road a house belongs to"""
    x, z = b['cen']; st = b.get('street'); d = b['d']
    if b['id'] in AV2: return LOOKS['av2']
    if st == 'Montrose Street' and 640 < x < 735 and 1236 < z < 1258 and b['kind'] == 'cpost': return LOOKS['mont']
    if st in ('Kirkoswald Drive', 'Ellisland Avenue') and b['kind'] == 'cpost': return LOOKS['kirk']
    if st == 'Hawthorn Street' and b['kind'] in ('cpark', 'cpost') and x > 300: return LOOKS['haw']
    if st == 'Second Avenue' and -20 < x < 130 and z < 1100 and d[1] > .5 and b['cb']['e'] > 6.5: return LOOKS['av2']
    if 508 < x < 625 and 575 < z < 730 and b['kind'] == 'cnewb': return LOOKS['k90']
    if st == 'Dumbarton Road' and -1120 < x < -840 and d[1] > .3 and b['kind'] in ('cpark', 'cpost', 'cbrown'): return LOOKS['mtN']
    if -1445 < x < -1290 and 545 < z < 604 and b['kind'] in ('cpost', 'cpark', 'cred', 'cbrown') and b['cb']['e'] < 7: return LOOKS['mbl']
    if 880 < x < 1400 and 1840 < z < 2330 and st not in cblooks.TAB and b['kind'] in ('cpost', 'cpark', 'cbrown') and st not in ('Glasgow Road',): return LOOKS['wcr']
    if st == 'Drumry Road' and 700 < x < 1290 and b['kind'] in ('cjan', 'cbung', 'cvilla', 'cpost', 'cpark'): return LOOKS['dryN' if d[1] > 0 else 'dryS']
    if st in ('Cleddans Crescent', 'Stewart Drive') and x > 625 and b['kind'] == 'cbung': return LOOKS['kilb' if st == 'Kilbowie Road' else 'cled']
    if st == 'Kilbowie Road' and x > 620 and 60 < z < 260 and b['kind'] == 'cbung': return LOOKS['kilb']
    return cblooks.look5(b)
DALT = ('Burns Street', 'Scott Street', 'Pattison Street', 'Dunn Street', 'Stewart Street', 'Swindon Street')      # Dalmuir's red streets, their end walls rendered
z_ = lambda b: -760 < b['cen'][0] < -420 and 800 < b['cen'][1] < 1090
def patch(BLD, ROADS):
    extra(BLD); [b.update(tn=dict(dict(col=BL, bays=0), **(b.get('tn') or {}), shops=1)) for b in BLD if b['id'] in OPEN and not T.get(b['id'])]
    main = [r for r in ROADS if r['hw'] in ('primary', 'secondary', 'tertiary') and not r['tun']]; MT = STRtree([r['line'] for r in main]); BT = STRtree([b['poly'] for b in BLD]); n = 0
    for i, b in enumerate(BLD):
        if not b.get('new'): continue
        t = T.get(b['id'])
        if t is None and (tenement(b) or b['id'] in SHOPS_): t = tn(PINK if b['cen'][0] < -430 else BL if int(b['cen'][0] + b['cen'][1]) // 160 % 2 else RD, SHOPS_.get(b['id'], 0), 1 if b['cen'][0] < -430 or int(b['cen'][0]) // 120 % 2 else 0)
        if b['id'] not in T and (b['id'] in SHOPS_ and b['id'] != 478251215 or b['street'] in DALT and b['kind'] in ('cmod', 'ctene', 'cflat') and 6.6 <= b['W'] <= 14 and b['cb']['e'] > 10 and z_(b)): t = tn((.30, .145, .098), SHOPS_.get(b['id'], 0), 1); t['tn']['gab'] = ('harl', (.50, .485, .44))
        if t and b['id'] in OPEN: t = dict(t, tn=dict(t.get('tn') or dict(col=BL, bays=0), shops=1))
        if b['id'] in AV2: b['kind'] = 'cpost'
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
