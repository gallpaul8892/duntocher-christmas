"""Clydebank opens a district at a time. Each stage is an outline people may walk in; the tiles are whatever lies in or just beyond it."""
from base import *
ST = {}
ST[1] = [(-300, 44), (-330, 60), (-335, 214), (-216, 236), (-130, 246), (-160, 262), (-214, 330), (-196, 470), (-290, 556), (-312, 612), (-318, 640), (-330, 655), (-340, 672), (-318, 692), (-318, 745), (-262, 792), (-240, 800), (-222, 866), (-196, 908), (-150, 940), (-60, 948), (96, 948), (104, 905), (150, 872), (232, 868), (380, 872), (470, 886), (540, 902), (690, 902), (700, 850), (706, 800), (712, 770), (742, 742), (724, 690), (650, 640), (596, 580), (560, 560), (524, 500), (640, 520), (672, 480), (640, 428), (690, 410), (700, 330), (700, 262), (760, 262), (775, 200), (740, 110), (700, 40), (600, 20), (300, -40), (0, 0)]
ST[2] = [(30, 930), (28, 1060), (2, 1120), (-26, 1168), (-36, 1236), (4, 1330), (50, 1400), (104, 1500), (176, 1580), (236, 1640), (222, 1676), (180, 1704), (104, 1796), (226, 1930), (326, 2090), (352, 2122), (398, 2150), (412, 2196), (436, 2262), (470, 2312), (520, 2330), (590, 2290), (640, 2230), (662, 2180), (648, 2110), (676, 2050), (720, 2044), (724, 1900), (746, 1780), (754, 1712), (764, 1652), (1010, 1652), (1052, 1640), (1050, 1562), (957, 1538), (866, 1500), (826, 1466), (866, 1410), (868, 1336), (826, 1286), (722, 1240), (742, 1200), (728, 1078), (676, 1010), (700, 970), (706, 890), (540, 890), (300, 860), (100, 900)]
NOW = int(os.environ.get('STAGE', open(HERE + '/stage.txt').read().strip() if os.path.exists(HERE + '/stage.txt') else 1))
def _play():
    p = unary_union([PLAY] + [Polygon(ST[i]).buffer(0) for i in ST if i <= NOW]); core = p; W_ = [r['line'].intersection(core.buffer(17)).buffer(r['w'] + 1.95 * S * r['side'] + 1.6) for r in ROADS if r['new'] and r['name'] and not r['tun'] and r['line'].distance(core) < 8 and r['line'].intersection(core.buffer(17)).length > .55 * r['line'].length]; u = unary_union([core] + W_).buffer(2.).buffer(-2.); u = max(u.geoms, key=lambda g: g.area) if hasattr(u, 'geoms') else u; return Polygon(u.exterior).simplify(.3)
PLAYN = cached(f'play{NOW}', _play) if NOW else PLAY
_tb = lambda i, j: sbox(X0 + i * TS, Z0 + j * TS, X0 + i * TS + TS, Z0 + j * TS + TS)
OLD_T = [(i, j) for i in range(24) for j in range(10) if FULL0.intersection(_tb(i, j)).area > 60]
_q = PLAYN.buffer(44)
NEW_T = [(i, j) for i in range(-21, 27) for j in range(0, 37) if (i, j) not in set(OLD_T) and _q.intersection(_tb(i, j)).area > 60] if NOW else []
TILES = sorted(OLD_T + NEW_T)
if __name__ == '__main__': print('stage', NOW, 'old', len(OLD_T), 'new', len(NEW_T), 'play area', round(PLAYN.area), 'was', round(PLAY.area))
