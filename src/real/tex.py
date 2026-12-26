"""Scanned materials (all CC0, Poly Haven and ambientCG) resized, evened out and packed for the web."""
import cv2, numpy as np, os, sys
from PIL import Image
import trees
RAW = os.environ.get('RAW', os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/raw/'); OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/out/'; tot = 0
ph = lambda n: (f'{RAW}{n}/{n}_diff_2k.jpg', f'{RAW}{n}/{n}_nor_gl_2k.jpg', f'{RAW}{n}/{n}_rough_2k.jpg')
ac = lambda n: (f'{RAW}{n}/{n}_2K-JPG_Color.jpg', f'{RAW}{n}/{n}_2K-JPG_NormalGL.jpg', f'{RAW}{n}/{n}_2K-JPG_Roughness.jpg')
dec = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); enc = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.maximum(a, 1e-6) ** (1 / 2.4) - .055)
def even(l, s):                                                           # take out big light and dark areas so repeats don't show
    h, w = l.shape[:2]; k = cv2.resize(l, (64, 64), interpolation=cv2.INTER_AREA); k = cv2.GaussianBlur(np.tile(k, (3, 3, 1)), (0, 0), 7)[64:128, 64:128]; k = cv2.resize(np.tile(k, (3, 3, 1)), (w * 3, h * 3), interpolation=cv2.INTER_CUBIC)[h:2*h, w:2*w]; return l * (1 - s + s * l.mean((0, 1)) / np.maximum(k, 1e-4))
def do(name, src, size=1024, con=1, chroma=1, flat=.6, nsize=512, q=80, top=0):
    global tot; d, n, r = src; cut = lambda i: i[int(i.shape[0] * top):]; a = cut(cv2.imread(d)).astype(np.float32) / 255; a = cv2.resize(a, (size, size), interpolation=cv2.INTER_AREA); l = even(dec(a), flat); l = l / l.mean((0, 1)); y = l @ np.array([.07, .71, .22]); l = y[..., None] + (l - y[..., None]) * chroma; l = np.maximum(l, 1e-3) ** con; l /= l.mean((0, 1))
    im = (enc(np.clip(l * .22, 0, 1)) * 255 + .5).astype(np.uint8); f = OUT + f't_{name}.webp'; cv2.imwrite(f, im, [cv2.IMWRITE_WEBP_QUALITY, q]); N = cv2.resize(cut(cv2.imread(n)), (nsize, nsize), interpolation=cv2.INTER_AREA); R = cv2.resize(cut(cv2.imread(r, 0)), (nsize, nsize), interpolation=cv2.INTER_AREA); N[..., 0] = R; g = OUT + f'n_{name}.jpg'; cv2.imwrite(g, N, [cv2.IMWRITE_JPEG_QUALITY, 80, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111]); s = os.path.getsize(f), os.path.getsize(g); tot += sum(s); print(name, s[0] // 1024, s[1] // 1024, 'KB')
do('road', ph('asphalt_pit_lane'), con=.9, q=72); do('pave', ph('asphalt_02'), con=.85, q=72); do('grass', ac('Grass001'), con=.9, q=70); do('turf', ph('leafy_grass'), con=.9, q=66)
do('harl', ph('white_stucco_02'), con=1.15, chroma=.7, q=74); do('dash', ph('gravel_concrete_04'), chroma=.7, q=70); do('rubble', ph('rustic_stone_wall'), chroma=.75, con=.9); do('rubble2', ph('castle_wall_varriation'), con=.55, chroma=.8); do('brick', ph('red_bricks_04'), con=.65, chroma=.3, q=76); do('slate', ph('roof_slates_03'), con=1.0, top=.0909, flat=.8)
do('plain', ph('plastered_wall'), 512, chroma=.5); do('shut', ph('painted_metal_shutter'), 512, con=1); do('bark', ph('bark_brown_02'), 512, flat=.4)
im = trees.atlas(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tmp/leaf.png'); Image.fromarray(im[..., [2, 1, 0, 3]]).save(OUT + 'leaf.webp', 'WEBP', quality=82, exact=True, method=6); tot += os.path.getsize(OUT + 'leaf.webp'); print('leaf', os.path.getsize(OUT + 'leaf.webp') // 1024)
s = cv2.imread(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tmp/sheet.png'); cv2.imwrite(OUT + 'sheet.webp', s, [cv2.IMWRITE_WEBP_QUALITY, 86]); tot += os.path.getsize(OUT + 'sheet.webp'); print('sheet', os.path.getsize(OUT + 'sheet.webp') // 1024)
im = trees.winter_atlas(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tmp/nleaf.png'); Image.fromarray(im[..., [2, 1, 0, 3]]).save(OUT + 'nleaf.webp', 'WEBP', quality=80, exact=True, method=6); tot += os.path.getsize(OUT + 'nleaf.webp'); print('nleaf', os.path.getsize(OUT + 'nleaf.webp') // 1024)
do('snow', ph('snow_02'), chroma=.35, flat=.9, con=1.3, q=74); do('lump', ac('Snow014'), 256, flat=.9, nsize=512); os.remove(OUT + 't_lump.webp')
m = cv2.imread(RAW + 'qwantani_moon_noon_puresky/m.hdr', cv2.IMREAD_UNCHANGED).astype(np.float32); H, Wd = m.shape[:2]; i = np.unravel_index(cv2.GaussianBlur(m.max(2), (0, 0), 2).argmax(), m.shape[:2]); m = np.roll(m, Wd // 2 - i[1], 1)[:H // 2]; b = np.clip(np.sqrt(m / 4), 0, 1); b[-1] = b[-2]; cv2.imwrite(OUT + 'nsky.webp', np.clip(b * 255 + np.random.default_rng(1).random(b.shape), 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 97]); tot += os.path.getsize(OUT + 'nsky.webp'); print('nsky', os.path.getsize(OUT + 'nsky.webp') // 1024)
os.environ['OPENCV_IO_ENABLE_OPENEXR'] = '1'
import glob; sky = os.environ.get('SKY', 'kloofendal_43d_clear_puresky'); h = [f for f in glob.glob(f'{RAW}{sky}/*') if f.endswith('.hdr')]
if h:
    a = cv2.imread(h[0], cv2.IMREAD_UNCHANGED).astype(np.float32); H, W = a.shape[:2]; y = a.max(2); i = np.unravel_index(cv2.GaussianBlur(y, (0, 0), 2).argmax(), y.shape); print('sky', a.shape, 'sun at', i, 'el', 90 - i[0] / H * 180, 'mean', a[:H // 2].mean((0, 1)))
    u = np.roll(a, W // 2 - i[1], 1)[:H // 2]; b = np.clip(np.sqrt(u / 4), 0, 1); b = cv2.GaussianBlur(b, (0, 0), 1.2); b[-1] = b[-2]; cv2.imwrite(OUT + 'sky.webp', np.clip(b * 255 + np.random.default_rng(1).random(b.shape), 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 99]); tot += os.path.getsize(OUT + 'sky.webp'); print('sky', os.path.getsize(OUT + 'sky.webp') // 1024)
print('total', tot // 1024, 'KB')

os.path.exists(OUT + 'n_turf.jpg') and os.remove(OUT + 'n_turf.jpg')
