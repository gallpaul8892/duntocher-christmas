"""What everything is painted with. src = a CC0 material (Poly Haven, ambientCG) or a function here that draws one."""
import numpy as np, cv2, math, random, os, cairocffi as cairo
RT, OUT = '/tmp/rt/', '/tmp/rooms/tex/'; os.makedirs(OUT, exist_ok=True)
def T(src, size, rough=1., gray=0, tint=(1, 1, 1), res=1024, bump=1., gam=1., metal=0, **k): return dict(src=src, size=size, rough=rough, gray=gray, tint=tint, res=res, bump=bump, gam=gam, metal=metal, **k)
def F(rough=.5, col=(1, 1, 1), metal=0., **k): return dict(flat=1, size=1, rough=rough, col=col, metal=metal, **k)
MATS = dict(
    # floors
    parquet=T('herringbone_parquet', 1.7, .62, tint=(.80, .70, .60)), boards=T('old_wooden_floor_01', 1.9, .75, tint=(.74, .64, .54)), darkboards=T('plank_flooring_04', 1.9, .7, tint=(1.5, 1.35, 1.2)), oakfloor=T('WoodFloor051', 1.9, .8, tint=(.95, .88, .80)), flags=T('large_grey_tiles', 1.9, .85, tint=(.78, .74, .68)), quarry=T('terracotta_floor_tiles', 1.5, .75, tint=(1.5, 1.25, 1.1)), victile=T('patterned_terracotta_tiling', 1.3, .7), slatefl=T('stone_tiles_02', 2.0, .8, tint=(.6, .6, .62)), sandst=T('Plaster003', 1.6, 1, gray=.80, gam=.8, tint=(.60, .47, .33)), chapelfl=T('interior_tiles', 2.0, .6, tint=(.85, .78, .70)),
    carpetred=T('Carpet012', .8, 1, gray=.62, tint=(.30, .035, .04), res=512), carpetblue=T('Carpet012', .8, 1, gray=.62, tint=(.10, .13, .24), res=512), carpetbeige=T('Carpet016', .8, 1, tint=(.88, .84, .78), res=512), carpetgreen=T('Carpet012', .8, 1, gray=.62, tint=(.07, .13, .08), res=512), carpetbrown=T('Carpet012', .8, 1, gray=.62, tint=(.24, .12, .05), res=512), stagefl=T('black_painted_planks', 1.8, .7, tint=(1.6, 1.5, 1.4)),
    # walls
    plaster=T('Plaster001', 2.2, 1, gray=.80, gam=.35, tint=(.93, .91, .86), res=512), limewash=T('white_plaster_02', 2.4, 1.5, gray=.80, gam=.45, tint=(.92, .89, .82), res=1024), stone=T('rustic_stone_wall', 2.3, .95, tint=(1.05, 1.0, .95)), rubble=T('old_stone_wall', 2.6, .95), brick=T('red_brick_03', 1.25, .95, tint=(1.1, .95, .88)), churchbrick=T('red_brick_03', 1.25, .95, tint=(1.05, .84, .72)), whitebrick=T('whitewashed_brick', 1.6, .95, tint=(1.15, 1.12, 1.08)), firebrick=T('brick_wall_10', 1.4, 1, tint=(.62, .56, .52), res=512), panel=T('wooden_panels', 1.6, .6, tint=(.85, .75, .68)), panel2=T('dark_paneled_wood', 1.5, .6, tint=(1.5, 1.4, 1.3)), slatwood=T('wood_plank_wall', 1.4, .75, tint=(1.3, 1.1, .95), res=512),
    # wood
    oak=T('oak_veneer_01', 1.2, .8, tint=(.86, .76, .64)), walnut=T('walnut_veneer', 1.1, .7, tint=(.52, .40, .31)), mahog=T('wood_table_001', 1.0, .55, tint=(1.3, 1.0, .85)), pewoak=T('oak_veneer_01', 1.2, .7, tint=(.62, .47, .33)), pewdark=T('wood_table_001', 1.0, .6, tint=(1.0, .78, .66)), pine=T('wood_cabinet_worn_long', 1.4, .8, tint=(1, .95, .9)), beam=T('dark_wood', 1.5, 1, tint=(.42, .42, .42)), darkwood=T('dark_wood', 1.4, .6, tint=(.36, .30, .28)), barklog=T('pine_bark', .45, 1, tint=(.62, .58, .55), res=512), ply=T('kitchen_wood', 1.0, .8, res=512),
    # stone, tile and metal
    slate=T('Marble016', 1.6, 1.4, tint=(.75, .75, .78), res=512), hearthstone=T('slate_floor_02', 1.6, .9, gray=.45, tint=(.42, .40, .39), res=512), marble=T('Marble012', 1.1, .5, tint=(1.0, .99, .97), res=1024), blackmarble=T('Marble006', 1.2, .4, res=512), soot=F(1, (.012, .011, .010)), delft=T('Tiles101', .60, .35), whitetile=T('Tiles107', 1.5, .3, res=512), brass=F(.26, (.56, .37, .12), 1), gilt=F(.36, (.66, .44, .13), 1), iron=F(.55, (.030, .029, .028), .3), silver=F(.22, (.72, .71, .68), 1), zinc=F(.42, (.46, .47, .48), 1), steel=F(.32, (.50, .50, .50), 1), copper=F(.28, (.70, .30, .16), 1),
    glazed=T('gen:tile', .30, .16, tint=(.045, .13, .075), res=256), glazed2=T('gen:tile2', .60, .22, tint=(.58, .45, .30), res=256), metrotile=T('gen:metro', .60, .15, tint=(.80, .79, .74), res=256),
    # cloth
    knit=T('Fabric077', .22, 1, gray=.78, res=512), felt=T('scuba_suede', .5, 1, gray=.80, res=512), fleece=T('curly_teddy_natural', .30, 1, gray=.86, res=512), satin=T('crepe_satin', .5, .42, gray=.82, res=256), velvet=T('velour_velvet', .5, .85, gray=.80, res=512, sheen=1), linen=T('rough_linen', .35, 1, gray=.82, res=512), wool=T('poly_wool_herringbone', .4, 1, gray=.80, res=512), tartan=T('gen:tartan', .36, 1, res=512), gingham=T('gingham_check', .5, 1, res=512), boucle=T('wool_boucle', .4, 1, gray=.85, res=512), cord=T('ribbed_corduroy', .3, 1, gray=.8, res=512), leather=T('Leather027', .5, .8, gray=.8, res=512), fur=T('curly_teddy_natural', .14, 1, gray=.8, res=256, bump=.7), shag=T('curly_teddy_natural', .55, 1, gray=.86, res=512, bump=1.4), quilt=T('waffle_pique_cotton', .5, 1, gray=.85, res=512),
    # plain
    gloss=F(.42), eggshell=F(.62), china=F(.14), enamel=F(.18), wax=F(.45), pastry=F(.75, (.62, .33, .12)), carrot=F(.55, (.80, .22, .025)), leaf=F(.7, (.06, .20, .035)), milk=F(.3, (.86, .84, .79)), soil=F(1, (.05, .035, .025)), terracotta=F(.9, (.46, .17, .08)), pages=F(.95, (.66, .59, .44)), card=F(.8), rubber=F(.4), plastic=F(.4), bauble=F(.10, (1, 1, 1), 1), baublematt=F(.52, (1, 1, 1), .75), shade=F(1, glow=1), ice=F(.1),
    bottle=F(.07), glass=F(.04, glass=1), wine=F(.06), fir=dict(src='fir', size=1, rough=.62, alpha=1, res=1024, bump=0, metal=0), screen=F(.08))
srgb = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.maximum(a, 1e-6) ** (1 / 2.4) - .055); lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
def fit(a, r): return cv2.resize(a, (r, r), interpolation=cv2.INTER_AREA) if a.shape[0] != r else a
def noise(n, k, seed=0): r = np.random.default_rng(seed); a = r.random((k, k)).astype(np.float32); a = np.tile(a, (3, 3)); a = cv2.resize(a, (3 * n, 3 * n), interpolation=cv2.INTER_CUBIC); return a[n:2 * n, n:2 * n]
def fbm(n, seed=0, o=(4, 8, 16, 32, 64)): return sum(noise(n, k, seed + i) / 1.8 ** i for i, k in enumerate(o)) / sum(1 / 1.8 ** i for i in range(len(o)))
def hnorm(h, s): dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * s; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * s; n = np.dstack([-dx, dy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2)[..., None]; return n * .5 + .5
def surf(w, h): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)
def arr(s): a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_width(), 4)[..., 2::-1]; return a.astype(np.float32) / 255   # rgb, screen values
def tile(kind):
    """returns linear albedo (mean ~.8), normal, rough"""
    n = 256; h = np.ones((n, n), np.float32); g = np.zeros((n, n), np.float32); tone = np.ones((n, n), np.float32)
    nx, ny, off = dict(tile=(2, 2, 0), tile2=(4, 4, 0), metro=(2, 4, .5))[kind]; r = np.random.default_rng(3); w = n / nx; hh = n / ny; gr = 1.6
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    row = (y // hh).astype(int); xs = (x + (row % 2) * off * w) % n; col = (xs // w).astype(int); fx, fy = xs % w, y % hh; d = np.minimum(np.minimum(fx, w - fx), np.minimum(fy, hh - fy)); g = np.clip((gr - d) / 1.2 + .5, 0, 1); T_ = r.uniform(.86, 1.08, (ny, nx)); tone = T_[row % ny, col % nx]; m = fbm(n, 5); a = tone * (.86 + .3 * m if kind != 'tile2' else .55 + .9 * m); edge = np.clip((d - gr) / 7, 0, 1); a *= .72 + .28 * edge ** .5; h = np.clip(d / 6, 0, 1) ** .5 + .02 * m; al = np.repeat((a * .82)[..., None], 3, 2); al = al * (1 - g[..., None]) + .55 * g[..., None]; return al, hnorm(h, 3.), np.clip(.9 * g + 1 * (1 - g), 0, 1), g
def tartan():
    n = 512; s = np.linspace(0, 1, n, endpoint=False); c = np.zeros((n, 3), np.float32); base = np.array([.28, .012, .018]); c[:] = base
    for a, b, k in ((.10, .30, (.012, .035, .06)), (.30, .335, (.55, .40, .05)), (.40, .60, (.012, .06, .03)), (.66, .68, (.65, .62, .55)), (.80, .90, (.012, .035, .06))): c[(s >= a) & (s < b)] = k
    y, x = np.mgrid[0:n, 0:n]; tw = ((x + y) // 4) % 2; o = np.where(tw[..., None] == 0, c[x], c[y]); return cv2.GaussianBlur(o.astype(np.float32), (0, 0), .7), hnorm((((x + y) % 8) / 8.).astype(np.float32), 1.2)
def load(p, res):
    a = cv2.imread(p, cv2.IMREAD_COLOR); assert a is not None, p
    return fit(a, res)[..., ::-1].astype(np.float32) / 255
def find(n, t):
    for p in (f'{RT}{n}_{t}.jpg', f'{RT}{n}_{t}.png'):
        if os.path.exists(p) and os.path.getsize(p): return p
def make(name):
    """(linear albedo HxWx3, alpha or None, normal rgb, rough)"""
    m = MATS[name]; r = m.get('res', 1024)
    if m.get('flat'): return np.full((4, 4, 3), m['col'], np.float32), None, np.full((4, 4, 3), (.5, .5, 1), np.float32), np.full((4, 4), m['rough'], np.float32)
    s = m['src']; al = None
    if s == 'fir': a = cv2.imread('/tmp/rooms/fir.png', -1); a = cv2.resize(a, (r, r // 2), interpolation=cv2.INTER_AREA); return np.clip(lin(a[..., 2::-1].astype(np.float32) / 255) * np.array([2.3, 2.1, 2.0], np.float32), 0, 1), a[..., 3].astype(np.float32) / 255, np.full((4, 4, 3), (.5, .5, 1), np.float32), np.full((4, 4), m['rough'], np.float32)
    if s == 'gen:tartan': a, nn = tartan(); return a, None, nn, np.ones(a.shape[:2], np.float32)
    if s.startswith('gen:'):
        a, nn, ro, g = tile(s[4:]); a = a * (1 - g[..., None]) * np.array(m['tint']) / .8 + g[..., None] * .5; return a.astype(np.float32), None, nn.astype(np.float32), np.clip(m['rough'] * (1 - g) + .85 * g, 0, 1).astype(np.float32)
    a = lin(load(find(s, 'c'), r)); nn = load(find(s, 'n'), r) if find(s, 'n') else np.full((r, r, 3), (.5, .5, 1), np.float32); ro = load(find(s, 'r'), r) if find(s, 'r') else np.full((r, r, 3), .8, np.float32); ro = ro[..., 1]
    if m['gray']: g = a @ np.array([.3, .55, .15], np.float32); g = g / g.mean(); a = np.repeat((np.clip(g, 0, 2.2) ** m['gam'] * m['gray'])[..., None], 3, 2)
    a = a * np.array(m['tint'], np.float32); v = (nn * 2 - 1) * np.array([m['bump'], m['bump'], 1], np.float32); v /= np.linalg.norm(v, axis=2)[..., None]; return np.clip(a, 0, 1).astype(np.float32), None, (v * .5 + .5).astype(np.float32), np.clip(ro * m['rough'], .03, 1)
# ---------------------------------------------------------------- pictures: wallpapers, wrapping paper, rugs, book spines
IMG = {}
def img(name, w, h, rough=.9, size=None): 
    def d(f): IMG[name] = dict(f=f, w=w, h=h, rough=rough, size=size); return f
    return d
def rgb(c, *k): c.set_source_rgb(*c_(k[0])) if len(k) == 1 else c.set_source_rgb(*k)
def c_(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def wrap(c, W, H, f):
    """draw it so that it repeats"""
    for dx in (-W, 0, W):
        for dy in (-H, 0, H): c.save(); c.translate(dx, dy); f(c); c.restore()
def leafy(c, x, y, a, L, w): c.save(); c.translate(x, y); c.rotate(a); c.move_to(0, 0); c.curve_to(L * .3, -w, L * .8, -w * .7, L, 0); c.curve_to(L * .8, w * .7, L * .3, w, 0, 0); c.fill(); c.restore()
def wallpaper(name, bg, draw, w=.53, asp=1.2, res=512):
    @img(name, res, int(res * asp), .85, w)
    def f(c, W, H): rgb(c, bg); c.paint(); draw(c, W, H)
def damask(col, col2):
    def f(c, W, H):
        def m(c):
            for cx, cy in ((W / 4, H / 4), (W * 3 / 4, H * 3 / 4)):
                for s in (-1, 1):
                    c.save(); c.translate(cx, cy); c.scale(s, 1); rgb(c, col); k = W / 512 * 1.62
                    for i in range(5): leafy(c, 4 * k, (-96 + i * 40) * k, -1.15 + i * .28, (72 - abs(i - 2) * 12) * k, 15 * k); leafy(c, 26 * k, (-70 + i * 34) * k, -.55 + i * .3, 48 * k, 9 * k)
                    c.set_line_width(4 * k); c.move_to(0, 118 * k); c.curve_to(74 * k, 96 * k, 98 * k, 20 * k, 62 * k, -34 * k); c.curve_to(48 * k, -58 * k, 18 * k, -78 * k, 0, -132 * k); c.stroke(); rgb(c, col2)
                    for i in range(6): c.arc((10 + i * 13) * k, (100 - i * i * 4.6) * k, 5.5 * k, 0, 6.3); c.fill()
                    c.restore()
                rgb(c, col); c.save(); c.translate(cx, cy - 10 * W / 512); c.scale(1, 1.5); c.arc(0, 0, 21 * W / 512, 0, 6.3); c.fill(); c.restore()
        wrap(c, W, H, m)
    return f
def floral(cols, leaf, seed=2, n=15):
    def f(c, W, H):
        r = random.Random(seed); P = []
        while len(P) < n:
            p = (r.random() * W, r.random() * H)
            if all(min(abs(p[0] - q[0]), W - abs(p[0] - q[0])) ** 2 + min(abs(p[1] - q[1]), H - abs(p[1] - q[1])) ** 2 > (W * .17) ** 2 for q in P) or r.random() < .002: P.append(p)
        def m(c):
            q = random.Random(seed + 1)
            for x, y in P:
                s = W * q.uniform(.045, .075); a0 = q.random() * 6
                for i in range(5): rgb(c, leaf[i % len(leaf)]); leafy(c, x, y, a0 + i * 1.3 + q.uniform(-.3, .3), s * q.uniform(1.6, 2.3), s * .36)
                k = q.choice(cols)
                for ring, nr, sc in ((1., 7, .62), (.62, 6, .5), (.3, 4, .36)):
                    for i in range(nr): t = a0 + i / nr * 6.283 + ring; v = q.uniform(.86, 1.10) * (1.08 - .22 * (1 - ring)); c.set_source_rgb(*[min(1, z * v) for z in c_(k)]); c.arc(x + math.cos(t) * s * ring * .62, y + math.sin(t) * s * ring * .62, s * sc * .62, 0, 6.3); c.fill()
                for i in range(3): t = a0 + 1 + i * 2.1; rgb(c, q.choice(cols)); X, Y = x + math.cos(t) * s * 2.2, y + math.sin(t) * s * 2.2; c.arc(X, Y, s * .26, 0, 6.3); c.fill()
        wrap(c, W, H, m)
    return f
def stripes(cols):
    def f(c, W, H):
        for a, b, k in cols: rgb(c, k); c.rectangle(a * W, 0, (b - a) * W, H); c.fill()
    return f
def seventies(c, W, H):
    def m(c):
        for x, y in ((0, 0), (W / 2, H / 2)):
            for r, k in ((.36, '#8a3d10'), (.29, '#d9822b'), (.21, '#f0c36a'), (.13, '#8a3d10'), (.06, '#f3dfae')): rgb(c, k); c.save(); c.translate(x, y); c.scale(1, H / W); c.arc(0, 0, r * W, 0, 6.3); c.fill(); c.restore()
    wrap(c, W, H, m)
wallpaper('wp_floral', '#e9dfc6', floral(['#cf9f98', '#c48a88', '#dcbf9c', '#e8d6c6'], ['#a3ad88', '#b5bc9a', '#97a57e'])); wallpaper('wp_damask', '#6e1f26', damask('#8f3a3c', '#a65a4c')); wallpaper('wp_sage', '#b9c2a6', damask('#a9b395', '#cfd4bd')); wallpaper('wp_blue', '#c9d4db', stripes([(0, .12, '#b4c3ce'), (.25, .27, '#a7b8c4'), (.5, .62, '#b4c3ce'), (.75, .77, '#a7b8c4')]), .42); wallpaper('wp_gold', '#d8bd84', damask('#c9a866', '#e6d2a2')); wallpaper('wp_70s', '#c96f22', seventies, .60, 1.1547); wallpaper('wp_bed', '#dfe3e6', floral(['#8fa2bd', '#a9b7cb', '#c9b7bf', '#e9e6e0'], ['#9aab9a', '#b3c0ae'], 7, 13)); wallpaper('wp_green', '#24382c', damask('#2e4636', '#3b5542')); wallpaper('wp_pub', '#5a1a1c', damask('#742a28', '#8f4630'), .60); wallpaper('wp_pub2', '#2d4034', damask('#3a5042', '#5a6a4c'), .60)
def star(c, x, y, R, r, n, a=0): [((c.line_to if i else c.move_to)(x + math.sin(a + i * math.pi / n) * (R if i % 2 == 0 else r), y - math.cos(a + i * math.pi / n) * (R if i % 2 == 0 else r))) for i in range(2 * n)]; c.close_path(); c.fill()
def flake(c, x, y, R):
    for i in range(6):
        a = i * math.pi / 3; e = (math.cos(a), math.sin(a)); c.move_to(x, y); c.line_to(x + e[0] * R, y + e[1] * R)
        for t in (.45, .72):
            for s in (-1, 1): b = a + s * .8; c.move_to(x + e[0] * R * t, y + e[1] * R * t); c.line_to(x + e[0] * R * t + math.cos(b) * R * .28, y + e[1] * R * t + math.sin(b) * R * .28)
    c.stroke()
def paper(i, bg, f): 
    @img(f'paper{i}', 256, 256, .42, 1 / 2.2 * 2.2)
    def g(c, W, H): rgb(c, bg); c.paint(); f(c, W, H)
GR = lambda W, n: [((i + .5 * (j % 2)) * W / n, j * W / n) for i in range(-1, n + 1) for j in range(-1, n + 1)]
def p0(c, W, H): rgb(c, '#e8c46a'); [star(c, x, y, W * .045, W * .019, 5) for x, y in GR(W, 6)]
def p1(c, W, H): rgb(c, '#f2efe6'); c.set_line_width(2.4); [flake(c, x, y, W * .065) for x, y in GR(W, 4)]
def p2(c, W, H): [(rgb(c, '#b01c26' if i % 2 else '#f1ede2'), c.move_to((i - 8) * W / 8, 0), c.line_to((i - 7) * W / 8, 0), c.line_to((i + 1) * W / 8, H), c.line_to(i * W / 8, H), c.fill()) for i in range(0, 17)]
def p3(c, W, H): [(rgb(c, '#2f6b3c'), c.move_to(x, y - W * .075), c.line_to(x + W * .045, y + W * .045), c.line_to(x - W * .045, y + W * .045), c.fill(), rgb(c, '#b01c26'), c.arc(x, y - W * .08, W * .012, 0, 6.3), c.fill()) for x, y in GR(W, 4)]
def p4(c, W, H):
    for a, b, k in ((.05, .20, '#123322'), (.27, .30, '#d8b04a'), (.42, .60, '#123322'), (.80, .84, '#e9e2cf')): c.set_source_rgba(*c_(k), .8); c.rectangle(a * W, 0, (b - a) * W, H); c.fill(); c.rectangle(0, a * H, W, (b - a) * H); c.fill()
def p5(c, W, H): rgb(c, '#f3efe4'); [(c.arc(x, y, W * .020, 0, 6.3), c.fill()) for x, y in GR(W, 8)]
def p6(c, W, H): [(rgb(c, '#3a7a48'), leafy(c, x, y, .5, W * .10, W * .026), leafy(c, x, y, 2.6, W * .10, W * .026), rgb(c, '#b01c26'), [(c.arc(x + dx * W, y + .01 * W + dy * W, W * .014, 0, 6.3), c.fill()) for dx, dy in ((0, 0), (.022, .012), (-.018, .018))]) for x, y in GR(W, 4)]
def p7(c, W, H): rgb(c, '#8a5a2c'); c.set_line_width(1.2); c.set_source_rgba(.42, .26, .12, .25); [(c.move_to(0, y), c.line_to(W, y), c.stroke()) for y in range(0, 256, 5)]
for i, (b, f) in enumerate((('#a81a24', p0), ('#1f3f73', p1), ('#f1ede2', p2), ('#efe9da', p3), ('#8f1720', p4), ('#1f5a37', p5), ('#efe6d0', p6), ('#b58a58', p7))): paper(i, b, f)
def rugp(bg, bd, m1, m2, cr):
    def f(c, W, H):
        rgb(c, bd); c.paint(); rgb(c, cr); c.rectangle(W * .035, W * .035, W * .93, H - W * .07); c.fill(); rgb(c, bd); c.rectangle(W * .045, W * .045, W * .91, H - W * .09); c.fill(); r = random.Random(5)
        def mot(x, y, s, a): rgb(c, a); star(c, x, y, s, s * .55, 8); rgb(c, cr); star(c, x, y, s * .62, s * .34, 8, .39); rgb(c, bg); c.arc(x, y, s * .22, 0, 6.3); c.fill()
        n = 14; [mot(W * .09 + (W * .82) * i / (n - 1), y, W * .030, m1 if i % 2 else m2) for i in range(n) for y in (W * .085, H - W * .085)]; k = max(5, int(n * H / W)); [mot(x, W * .085 + (H - W * .17) * j / (k - 1), W * .030, m1 if j % 2 else m2) for j in range(1, k - 1) for x in (W * .09, W * .91)]
        rgb(c, cr); c.rectangle(W * .13, W * .13, W * .74, H - W * .26); c.fill(); rgb(c, bg); c.rectangle(W * .14, W * .14, W * .72, H - W * .28); c.fill(); c.save(); c.rectangle(W * .14, W * .14, W * .72, H - W * .28); c.clip()
        for i in range(9):
            for j in range(int(9 * H / W) + 1): x, y = W * .14 + (i + .5 * (j % 2)) * W * .09, W * .14 + j * W * .085; rgb(c, [m1, m2, cr][(i + j) % 3]); star(c, x, y, W * .017, W * .007, 4, .4); leafy(c, x + W * .02, y, .6, W * .03, W * .005); leafy(c, x - W * .02, y, 2.5, W * .03, W * .005)
        for s_, k in ((1., bd), (.94, cr), (.90, m1), (.70, cr), (.66, bg), (.46, m2), (.30, cr), (.24, bd)):
            c.save(); c.translate(W / 2, H / 2); c.scale(1, min(1.5, H / W) * .95); rgb(c, k); star(c, 0, 0, W * .27 * s_, W * .205 * s_, 12); c.restore()
        for sx in (0, 1):
            for sy in (0, 1): c.save(); c.translate(W * (.14 + .72 * sx), W * .14 + (H - W * .28) * sy); rgb(c, bd); star(c, 0, 0, W * .15, W * .115, 12); rgb(c, m1); star(c, 0, 0, W * .11, W * .08, 12); rgb(c, cr); star(c, 0, 0, W * .055, W * .035, 12); c.restore()
        c.restore()
    return f
def weave(a, seed=1): h, w = a.shape[:2]; r = np.random.default_rng(seed); n = r.normal(0, 1, (h, w)).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), .8) * .10 + cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 9) * .55; y = np.arange(h)[:, None]; band = cv2.GaussianBlur(r.normal(0, 1, (h, 1)).astype(np.float32), (1, 5), 1.2) * .05; return np.clip(a * (1 + (n + band)[..., None] + .05 * ((y % 3) == 0)[..., None]), 0, 1)
for n, a in dict(rug_red=('#6e1a1c', '#1d2438', '#b98a4a', '#3f5a63', '#d9c6a0'), rug_blue=('#24344f', '#5a1a1c', '#b3925c', '#7f94a0', '#d6c9ab'), rug_cream=('#c9b996', '#5a3a2a', '#8a3a2c', '#4a6258', '#e2d8bf')).items(): IMG[n] = dict(f=rugp(*a), w=768, h=1152, rough=1, size=None, post=weave)
def rug70(c, W, H):
    C = ['#5a2c12', '#c9661c', '#e6a94a', '#f0dcb0', '#8a3d10']; rgb(c, C[0]); c.paint()
    for i in range(9):
        m = W * .05 * (i + .6); w, h, r = W - 2 * m, H - 2 * m, W * .24 * (1 - i / 12); c.new_path(); [c.arc(X, Y, r, a, a + math.pi / 2) for X, Y, a in ((m + w - r, m + r, -math.pi / 2), (m + w - r, m + h - r, 0), (m + r, m + h - r, math.pi / 2), (m + r, m + r, math.pi))]; c.close_path(); rgb(c, C[(i + 1) % 5]); c.fill()
IMG['rug_70s'] = dict(f=rug70, w=768, h=768, rough=1, size=None, post=weave)
@img('spines', 1024, 768, .6)
def spines(c, W, H):
    r = random.Random(9); C = ['#4a1216', '#152a40', '#1d3324', '#4d3118', '#6e5526', '#29262a', '#8a8068', '#42203a']
    for i in range(48):
        x, y = (i % 16) * 64, (2 - i // 16) * 256; b = C[i % 8]; rgb(c, b); c.rectangle(x, y, 64, 256); c.fill(); g = ['#c9a24a', '#d8c27a', '#b8b0a0'][i % 3]; rgb(c, g); s = i % 5
        for t in ((.06, .075, .92, .935) if s < 3 else (.10, .22, .78, .90)): c.rectangle(x, y + 256 * t, 64, 2.4); c.fill()
        if s in (0, 2, 4): c.rectangle(x + 9, y + 256 * .20, 46, 44); c.set_source_rgba(.05, .03, .03, .55); c.fill(); rgb(c, g)
        yy = y + 256 * .20 + 9
        for j in range(3): w = r.uniform(18, 38); c.rectangle(x + 32 - w / 2, yy + j * 11, w, 4.2); c.fill()
        w = r.uniform(16, 30); c.rectangle(x + 32 - w / 2, y + 256 * .70, w, 3.6); c.fill()
        if s == 1: star(c, x + 32, y + 256 * .5, 12, 5, 6)
        if s == 3: [(c.rectangle(x, y + 256 * t, 64, 5), c.fill()) for t in (.35, .5, .65)]
@img('labels', 1024, 512, .7)
def labels(c, W, H):
    r = random.Random(4); C = [('#e9e0c8', '#5a1a1c'), ('#1c1a1a', '#d8b45a'), ('#d8c9a0', '#22402c'), ('#7a1a22', '#ecd9a8'), ('#f0ece0', '#1d3358'), ('#b98a3a', '#241810'), ('#22402c', '#e6d6a8'), ('#e6e2d6', '#a02a20')]
    for i in range(16):
        x, y = i % 8 * 128, i // 8 * 256; a, b = C[(i * 3) % 8]; rgb(c, a); c.rectangle(x, y, 128, 256); c.fill(); rgb(c, b); c.set_line_width(3); c.rectangle(x + 8, y + 10, 112, 236); c.stroke(); c.rectangle(x + 18, y + 96, 92, 40); c.fill()
        [(c.rectangle(x + 64 - w / 2, y + yy, w, 5), c.fill()) for yy, w in ((160, 70), (174, 50), (188, 62), (214, 40))]; star(c, x + 64, y + 56, 24, 11, 5 + i % 4); rgb(c, a); c.rectangle(x + 30, y + 111, 68, 8); c.fill()
@img('music', 512, 340, .9)
def music(c, W, H):
    rgb(c, '#efe8d4'); c.paint(); r = random.Random(3); c.set_line_width(1)
    for p in (0, 1):
        for j in range(5):
            y0 = 34 + j * 58; x0 = 20 + p * 256; rgb(c, '#2a2622'); [(c.move_to(x0, y0 + k * 6), c.line_to(x0 + 216, y0 + k * 6), c.stroke()) for k in range(5)]
            for i in range(15): x = x0 + 14 + i * 13.6; y = y0 + r.randrange(0, 9) * 3; c.save(); c.translate(x, y); c.rotate(-.3); c.scale(1, .72); c.arc(0, 0, 3.6, 0, 6.3); c.fill(); c.restore(); c.move_to(x + 3, y); c.line_to(x + 3, y - 18); c.stroke()
# ---------------------------------------------------------------- pub walls and church glass
FT = ('Grenze Gotisch ExtraBold', 'Figtree Light ExtraBold')
def txt(c, t, x, y, s, col, f=0, w=None):
    c.select_font_face(FT[f]); c.set_font_size(s); e = c.text_extents(t)
    if w and e[2] > w: s *= w / e[2]; c.set_font_size(s); e = c.text_extents(t)
    rgb(c, col); c.move_to(x - e[2] / 2 - e[0], y); c.show_text(t)
def posterimg(name, bg, fg, ac, lines, foot):
    @img(name, 384, 538, .7)
    def f(c, W, H):
        rgb(c, bg); c.paint(); rgb(c, ac); c.set_line_width(5); c.rectangle(14, 14, W - 28, H - 28); c.stroke(); c.set_line_width(1.5); c.rectangle(23, 23, W - 46, H - 46); c.stroke(); star(c, W / 2, 84, 40, 17, 8); [star(c, W / 2 + dx, 84, 15, 6, 5) for dx in (-92, 92)]
        n = len(lines); [txt(c, t, W / 2, 200 + i * (250 / n) + 20, 210 / n + 22, fg, 0, W * .80) for i, t in enumerate(lines)]; rgb(c, ac); c.rectangle(60, H - 104, W - 120, 3); c.fill(); txt(c, foot, W / 2, H - 58, 27, fg, 1, W * .78)
posterimg('po_music', '#7a1420', '#ffe9b8', '#e0a94a', ['Live music', 'Christmas', 'Eve'], 'From eight till the bells'); posterimg('po_bingo', '#17466b', '#ffffff', '#f0c44c', ['Bingo', 'night'], 'Thursdays, eyes down 7.30'); posterimg('po_quiz', '#174a38', '#ffe9b8', '#e0a94a', ['Quiz', 'night'], 'Prizes. Mostly parcels.'); posterimg('po_pie', '#efe3c6', '#6a1a1c', '#a8622a', ['Steak pie', 'and a pint'], 'Served till nine'); posterimg('po_kara', '#1c1a3a', '#ffd76a', '#d94a8a', ['Karaoke', 'tonight'], 'Every daft song welcome')
posterimg('po_live', '#7a1420', '#ffe9b8', '#e0a94a', ['Live music', 'every', 'Saturday'], 'From eight till late')
@img('quizsign', 768, 358, .6)
def quizsign(c, W, H, T_='Christmas Quiz'):
    rgb(c, '#15223f'); c.paint(); rgb(c, '#d9ad4e'); c.set_line_width(4); c.rectangle(18, 18, W - 36, H - 36); c.stroke(); txt(c, T_, W / 2, 172, 132, '#ffdd8c', 0, W * .86); txt(c, 'How well do you know Duntocher?', W / 2, 252, 40, '#ffffff', 1, W * .8); [star(c, x, 300, 13, 6, 5) for x in (W / 2 - 60, W / 2, W / 2 + 60)]
@img('karasign', 1024, 268, .5)
def karasign(c, W, H, T_='Christmas Karaoke'):
    rgb(c, '#14122a'); c.paint(); r = random.Random(3); [(c.set_source_rgba(1, r.uniform(.4, .9), r.uniform(.5, 1), r.uniform(.2, .8)), c.arc(r.random() * W, r.random() * H, r.uniform(1, 3.4), 0, 6.3), c.fill()) for _ in range(160)]; rgb(c, '#e0569a'); c.set_line_width(5); c.rectangle(14, 14, W - 28, H - 28); c.stroke(); txt(c, T_, W / 2, 150, 138, '#ffd76a', 0, W * .86); txt(c, 'The Goldenhill Bar', W / 2, 214, 40, '#ffffff', 1)
img('quizsign2', 768, 358, .6)(lambda c, W, H: quizsign(c, W, H, 'Dunti Quiz Night')); img('karasign2', 1024, 268, .5)(lambda c, W, H: karasign(c, W, H, 'Karaoke Night'))
@img('hymns', 256, 384, .8)
def hymns(c, W, H): rgb(c, '#3a2413'); c.paint(); txt(c, 'Hymns', W / 2, 66, 62, '#e8d9b0'); [(rgb(c, '#efe6cc'), c.rectangle(58, 92 + i * 68, 140, 54), c.fill(), txt(c, n, W / 2, 135 + i * 68, 48, '#1a1512', 1)) for i, n in enumerate(('136', '147', '159', '182'))]
@img('banner', 384, 768, 1.)
def banner(c, W, H): rgb(c, '#6e1522'); c.paint(); rgb(c, '#d9ad4e'); c.set_line_width(8); c.rectangle(20, 20, W - 40, H - 40); c.stroke(); star(c, W / 2, 190, 96, 30, 8); [txt(c, t, W / 2, 420 + i * 92, 92, '#f3dfae', 0, W * .78) for i, t in enumerate(('Peace', 'on', 'earth'))]
@img('banner2', 384, 768, 1.)
def banner2(c, W, H): rgb(c, '#1d3f6e'); c.paint(); rgb(c, '#d9ad4e'); c.set_line_width(8); c.rectangle(20, 20, W - 40, H - 40); c.stroke(); star(c, W / 2, 190, 96, 30, 8); [txt(c, t, W / 2, 420 + i * 92, 92, '#f3dfae', 0, W * .78) for i, t in enumerate(('Faith', 'Hope', 'Love'))]
wallpaper('wp_gold2', '#b8924e', damask('#a57e3e', '#caa766')); wallpaper('wp_red', '#5a1a1e', damask('#6d2628', '#7e3a34'))
def leadglass(name, W, H, motif, pal, seed):
    """a leaded window with the street behind it"""
    r = random.Random(seed); s, c = surf(W, H); q = W / 4.0
    def lum(k, v): return tuple(min(1, z * v) for z in c_(k))
    for j in range(-1, int(H / q) + 2):
        for i in range(-1, 6):
            for d in (0, 1): x, y = i * q + d * q / 2, j * q * 1.3 + d * q * .65; c.move_to(x, y - q * .65); c.line_to(x + q / 2, y); c.line_to(x, y + q * .65); c.line_to(x - q / 2, y); c.close_path(); c.set_source_rgb(*lum(r.choice(pal[:4]), r.uniform(.55, 1.05))); c.fill_preserve(); c.set_source_rgb(.015, .015, .018); c.set_line_width(W * .012); c.stroke()
    b = W * .13
    for k in range(int(H / b / 1.4) + 1):
        for x in (0, W - b): c.rectangle(x, k * b * 1.4, b, b * 1.4); c.set_source_rgb(*lum(pal[4 + k % 3], r.uniform(.7, 1.1))); c.fill_preserve(); c.set_source_rgb(.015, .015, .018); c.set_line_width(W * .014); c.stroke()
    n = max(1, round(H / W / 1.5))
    for m in range(n):
        cy = H * (m + .5) / n; R = W * .33; c.arc(W / 2, cy, R * 1.12, 0, 6.3); c.set_source_rgb(*lum(pal[5], .8)); c.fill_preserve(); c.set_source_rgb(.015, .015, .018); c.set_line_width(W * .016); c.stroke(); c.arc(W / 2, cy, R * .92, 0, 6.3); c.set_source_rgb(*lum(pal[4], .75)); c.fill_preserve(); c.set_source_rgb(.015, .015, .018); c.stroke(); mo = motif[m % len(motif)]
        for i in range(12): a = i * math.pi / 6; c.move_to(W / 2 + math.cos(a) * R * .92, cy + math.sin(a) * R * .92); c.line_to(W / 2 + math.cos(a) * R * 1.12, cy + math.sin(a) * R * 1.12); c.stroke()
        c.set_source_rgb(*lum('#fff0c0', 1.)); X = W / 2
        if mo == 'star': star(c, X, cy, R * .82, R * .30, 8)
        if mo == 'cross': [(c.rectangle(*z), c.fill()) for z in ((X - R * .11, cy - R * .72, R * .22, R * 1.44), (X - R * .46, cy - R * .36, R * .92, R * .22))]
        if mo == 'dove': c.move_to(X - R * .7, cy - R * .05); c.curve_to(X - R * .3, cy - R * .2, X - R * .2, cy - R * .7, X + R * .1, cy - R * .72); c.curve_to(X, cy - R * .4, X + R * .1, cy - R * .25, X + R * .3, cy - R * .22); c.curve_to(X + R * .5, cy - R * .38, X + R * .7, cy - R * .2, X + R * .72, cy - R * .08); c.curve_to(X + R * .5, cy, X + R * .4, cy + R * .3, X, cy + R * .3); c.line_to(X - R * .55, cy + R * .55); c.line_to(X - R * .30, cy + R * .1); c.close_path(); c.fill()
        if mo == 'cup': c.arc(X, cy - R * .25, R * .42, 0, math.pi); c.fill(); c.rectangle(X - R * .06, cy + R * .1, R * .12, R * .35); c.fill(); c.rectangle(X - R * .3, cy + R * .44, R * .6, R * .10); c.fill(); c.arc(X, cy - R * .52, R * .19, 0, 6.3); c.fill()
        if mo == 'fish': c.set_line_width(R * .10); c.set_source_rgb(*lum('#fff0c0', 1.)); [(c.move_to(X - R * .7, cy), c.curve_to(X - R * .2, cy - s_ * R * .5, X + R * .3, cy - s_ * R * .4, X + R * .68, cy + s_ * R * .3), c.stroke()) for s_ in (-1, 1)]
    a = arr(s); y, x = np.mgrid[0:H, 0:W].astype(np.float32); g = (fbm(256, seed + 5)); g = cv2.resize(g, (W, H)); a = a * (.42 + .62 * (1 - y / H)[..., None] * .4 + .5 * g[..., None]); a[..., 2] *= 1.06; cv2.imwrite(f'/home/claude/game/rooms/tex/{name}.png', np.clip(a * 255, 0, 255).astype(np.uint8)[..., ::-1])
G1 = ['#d8cf9a', '#c9d2b0', '#b9cbd0', '#e0c98a', '#28509c', '#a3202c', '#2c7a4a']; G2 = ['#9cb6d0', '#b8c8d8', '#cfd8c8', '#8aa4c4', '#a3202c', '#d8902a', '#28509c']; G3 = ['#e2c88c', '#d8b070', '#e8d8a8', '#c99a5a', '#2c7a4a', '#28509c', '#a3202c']; G4 = ['#c8b0d0', '#d8c8dc', '#b8a8cc', '#e0d0c0', '#5a2a86', '#c8842a', '#28509c']
if not all(os.path.exists(f'/home/claude/game/rooms/tex/viewg{i}.png') for i in range(6)):
    leadglass('viewg0', 256, 896, ['star', 'cross', 'dove'], G1, 1); leadglass('viewg1', 256, 896, ['dove', 'cup', 'star'], G2, 2); leadglass('viewg2', 256, 896, ['cup', 'star', 'fish'], G3, 3); leadglass('viewg3', 256, 896, ['fish', 'dove', 'cross'], G4, 4); leadglass('viewg4', 512, 512, ['star'], G2, 5); leadglass('viewg5', 256, 512, ['cross', 'star'], G3, 6)
def image(name):
    """linear rgb of a drawn or saved picture"""
    p = f'/home/claude/game/rooms/tex/{name}.png'
    if name not in IMG and os.path.exists(p): return lin(cv2.imread(p)[..., ::-1].astype(np.float32) / 255), .75
    d = IMG[name]; s, c = surf(d['w'], d['h']); d['f'](c, d['w'], d['h']); a = arr(s); a = d['post'](a) if d.get('post') else a; return lin(a).astype(np.float32), d['rough']
def scale(mat):
    """how many times it repeats to the metre, across and up"""
    if mat.startswith('img:') and mat[4:] in IMG and IMG[mat[4:]].get('size'): d = IMG[mat[4:]]; return 1 / d['size'], 1 / (d['size'] * d['h'] / d['w'])
    if mat.startswith(('img:', 'glow:')): return 1., 1.
    s = MATS[mat]['size']; return 1 / s, 1 / s
if __name__ == '__main__':
    import sys; n = list(IMG); o = []
    for k in n: a = srgb(image(k)[0]); a = cv2.resize(a.astype(np.float32), (240, int(240 * a.shape[0] / a.shape[1]))); b = np.zeros((360, 240, 3), np.float32); b[:min(360, a.shape[0])] = a[:360]; o.append(b)
    R = [np.concatenate(o[i:i + 9] + [np.zeros((360, 240, 3))] * (9 - len(o[i:i + 9])), 1) for i in range(0, len(o), 9)]; cv2.imwrite('/tmp/imgs.jpg', np.concatenate(R, 0)[..., ::-1] * 255); print(n)
