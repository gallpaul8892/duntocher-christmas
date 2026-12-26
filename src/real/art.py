"""Signs, posters and window interiors, drawn into one sheet."""
import cairocffi as cairo, numpy as np, math, random, cv2
SZ = 2048; SHEET = {}; items = []
def hexc(c): c = c.lstrip('#'); c = ''.join(q * 2 for q in c) if len(c) == 3 else c; return [int(c[i:i+2], 16) / 255 for i in (0, 2, 4)]
def item(n, w, h):
    def deco(f): items.append((n, w, h, f)); return f
    return deco
def bg(c, w, h, a, b=None):
    if b: g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *hexc(a)); g.add_color_stop_rgb(1, *hexc(b)); c.set_source(g)
    else: c.set_source_rgb(*hexc(a))
    c.rectangle(0, 0, w, h); c.fill()
def text(c, s, x, y, size, col, font='Archivo Black', maxw=None, bold=False, it=False, shadow=None, align='c'):
    c.select_font_face(font, cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    e = c.text_extents(s)
    if maxw and e[2] > maxw: size *= maxw / e[2]; c.set_font_size(size); e = c.text_extents(s)
    X = x - e[2] / 2 - e[0] if align == 'c' else x; Y = y - e[1] - e[3] / 2
    if shadow: c.set_source_rgb(*hexc(shadow)); c.move_to(X + size * .035, Y + size * .035); c.show_text(s)
    c.set_source_rgb(*hexc(col)); c.move_to(X, Y); c.show_text(s)
def edge(c, w, h, col, t): c.set_source_rgb(*hexc(col)); c.set_line_width(t); c.rectangle(t / 2, t / 2, w - t, h - t); c.stroke()
@item('spar', 520, 104)
def f(c, w, h): bg(c, w, h, '#eceae4', '#dedcd4'); c.set_source_rgb(*hexc('#cf1f2b')); c.rectangle(0, 0, 210, h); c.fill(); text(c, 'SPAR', 105, h / 2, 74, '#ffffff', 'Archivo Black', 180); text(c, 'your local shop', 365, h / 2, 34, '#2f7a45', 'Poppins', 260)
@item('post', 150, 80)
def f(c, w, h): bg(c, w, h, '#c8202c'); text(c, 'Post', 75, 25, 32, '#ffe35c', 'Gillius ADF', bold=True); text(c, 'Office', 75, 56, 32, '#ffe35c', 'Gillius ADF', bold=True)
@item('ironing', 380, 110)
def f(c, w, h): bg(c, w, h, '#43b552', '#38a347'); edge(c, w, h, '#e6f3e4', 5); text(c, 'THE IRONING STATION', w / 2, 40, 38, '#ffffff', 'Oswald SemiBold', 340); text(c, 'wash  ·  iron  ·  dry clean', w / 2, 80, 25, '#f3ffe9', 'Poppins', 300)
@item('ginger', 420, 86)
def f(c, w, h): bg(c, w, h, '#8d8f8d', '#7e807f'); text(c, 'Gingerbread', w / 2, h / 2, 58, '#f0eee6', 'Pacifico', 360)
@item('awn', 520, 36)
def f(c, w, h): bg(c, w, h, '#6f716f'); text(c, 'TEDDY BEARS   ·   CANDLES   ·   GIFTS', w / 2, h / 2, 21, '#e8e6dc', 'Poppins', 480)
@item('lilac', 380, 84)
def f(c, w, h): bg(c, w, h, '#8fa39a', '#7f9189'); text(c, 'Hair', w / 2, h / 2, 46, '#b9c6bf', 'Great Vibes', 200)
@item('dunti', 700, 76)
def f(c, w, h): bg(c, w, h, '#77746c', '#6b6961'); edge(c, w, h, '#4c4a45', 4); text(c, 'The Duntiglennan', w / 2, h / 2 + 2, 62, '#26262a', 'UnifrakturMaguntia', 640)
@item('board', 700, 380)
def f(c, w, h):
    bg(c, w, h, '#e9e4da'); c.set_source_rgb(*hexc('#8c1f2b')); c.rectangle(0, 0, w, 20); c.fill(); c.rectangle(0, h - 12, w, 12); c.fill(); c.set_source_rgb(*hexc('#b98d3e')); c.rectangle(0, 20, w, 5); c.fill()
    for i, s in enumerate(['THE', 'VILLAGE', 'TAVERN']): text(c, s, 215, [66, 135, 214][i], [48, 80, 80][i], '#bd8f3a', 'Playfair Display', 330, shadow='#6d4a18')
    c.set_source_rgb(*hexc('#9b2230')); c.move_to(50, 262); c.line_to(380, 250); c.line_to(364, 280); c.line_to(384, 306); c.line_to(50, 318); c.line_to(70, 290); c.close_path(); c.fill(); text(c, 'DUNTOCHER', 216, 284, 38, '#f1dfb0', 'Playfair Display', 250)
    for i, s in enumerate(['Beer garden', 'Big screen sport', 'Live music', 'Function room available', 'Serving the community']): text(c, s, 415, 66 + i * 47, 27, '#3b3431', 'Poppins', 270, bold=True, align='l')
@item('vtfront', 460, 70)
def f(c, w, h): bg(c, w, h, '#23252b'); text(c, 'The Village Tavern', w / 2, h / 2, 48, '#d9b566', 'Playfair Display', 420)
@item('cafe', 440, 84)
def f(c, w, h): bg(c, w, h, '#eeb02a', '#e2a01f'); text(c, 'Café & Takeaway', w / 2, h / 2, 50, '#3a1d10', 'Yanone Kaffeesatz', 380, bold=True)
@item('barber', 520, 92)
def f(c, w, h): bg(c, w, h, '#7d3566', '#6a2a57'); edge(c, w, h, '#b98aa8', 3); text(c, 'BARBERS', w / 2, h / 2, 62, '#e8c9dd', 'Playfair Display', 420)
@item('glam', 300, 92)
def f(c, w, h): bg(c, w, h, '#4a4a50', '#3f3f45'); text(c, 'Glam Rocks', w / 2, h / 2, 60, '#e6d5cf', 'Great Vibes', 260)
@item('pharm', 860, 96)
def f(c, w, h):
    bg(c, w, h, '#eceeed', '#e0e3e2'); c.set_source_rgb(*hexc('#1d9a83')); c.rectangle(28, 30, 60, 22); c.rectangle(47, 11, 22, 60); c.fill(); text(c, 'Duntocher Pharmacy', 330, h / 2, 54, '#1f7f8c', 'Fira Sans', 430, bold=True); text(c, 'prescriptions  ·  advice', 700, h / 2, 27, '#4b6a70', 'Poppins', 250)
@item('beeches', 440, 100)
def f(c, w, h): bg(c, w, h, '#2a3150', '#232a46'); text(c, 'Beeches Hair Studio', w / 2, h / 2, 52, '#dfe3ea', 'Great Vibes', 400)
@item('glen', 900, 82)
def f(c, w, h): bg(c, w, h, '#6e2230', '#5d1b28'); c.set_source_rgb(*hexc('#c79a4c')); c.set_line_width(3); c.rectangle(7, 7, w - 14, h - 14); c.stroke(); text(c, 'The Glenhead Tavern', w / 2, h / 2, 54, '#e2bd72', 'Playfair Display', 640)
@item('glenbar', 330, 72)
def f(c, w, h): bg(c, w, h, '#6e2230', '#5d1b28'); text(c, 'Bar & Lounge', w / 2, h / 2, 42, '#e2bd72', 'Playfair Display', 270)
@item('envy', 420, 72)
def f(c, w, h): bg(c, w, h, '#20222a'); text(c, 'Envy Hair & Beauty', w / 2, h / 2, 42, '#d6dbe6', 'Playfair Display', 370)
for n, s in (('st_dum', 'DUMBARTON ROAD'), ('st_cha', 'CHAPEL ROAD'), ('st_dun', 'DUNTIGLENNAN ROAD'), ('st_mor', 'MORRISON STREET')):
    @item(n, 300, 44)
    def f(c, w, h, s=s): bg(c, w, h, '#e6e6e2'); edge(c, w, h, '#33353a', 3); text(c, s, w / 2, h / 2, 26, '#24262b', 'Fira Sans', 270, bold=True)
@item('bus', 90, 110)
def f(c, w, h): bg(c, w, h, '#e8e8e4'); c.set_source_rgb(*hexc('#b3202c')); c.arc(45, 38, 27, 0, 7); c.fill(); text(c, 'BUS', 45, 38, 21, '#fff'); text(c, 'Duntiglennan Rd', 45, 88, 12, '#333', 'Fira Sans', 82)
@item('tim', 90, 130)
def f(c, w, h):
    bg(c, w, h, '#f2f1ea')
    for i in range(15): c.set_source_rgb(.3, .3, .34); c.rectangle(8, 14 + i * 7.4, 30 + 40 * random.random(), 2.4); c.fill()
@item('aboard', 120, 180)
def f(c, w, h): bg(c, w, h, '#c02734'); text(c, 'FRESH', 60, 45, 31, '#fff', maxw=94); text(c, 'ROLLS', 60, 82, 31, '#fff', maxw=94); text(c, '& COFFEE', 60, 120, 23, '#ffe18a', maxw=96); edge(c, w, h, '#eee', 5)
def blob(c, x, y, r, col, a=1): c.set_source_rgba(*hexc(col), a); c.arc(x, y, r, 0, 7); c.fill()
@item('vin1', 300, 230)
def f(c, w, h):
    rr = random.Random(3); bg(c, w, h, '#c98c4e', '#8f5427')
    for i in range(60): blob(c, rr.random() * w, h * (.35 + .75 * rr.random()), 18 + 26 * rr.random(), rr.choice(['#d9a766', '#b97836', '#e6bf85', '#a5652c']), .9)
    text(c, 'Baked today', w / 2, 40, 40, '#fff8ea', 'Pacifico', 250)
@item('vin2', 300, 230)
def f(c, w, h):
    rr = random.Random(5); bg(c, w, h, '#dfe7d2', '#7fae57')
    for i in range(46): blob(c, rr.random() * w, h * (.4 + .7 * rr.random()), 16 + 20 * rr.random(), rr.choice(['#d8452f', '#e9a52b', '#6ea83b', '#c4d14a', '#e67a2e']), .92)
    text(c, 'Fresh fruit & veg', w / 2, 40, 34, '#2c5a2a', 'Poppins', 260, bold=True)
def room(c, w, h, k):
    rr = random.Random(k); bg(c, w, h, ['#2b2a2a', '#33302b', '#26292e', '#38342f'][k % 4], '#151515')
    if k in (0, 1, 5):                                                     # net curtain
        for x in range(0, w, 4): v = .62 + .16 * math.sin(x * .21 + k) + .08 * math.sin(x * .55); c.set_source_rgba(v, v, v * .98, .82); c.rectangle(x, 0, 4, h * (1 if k != 5 else .55)); c.fill()
    if k in (2, 6):                                                        # blind part way down
        d = h * (.55 if k == 2 else .9)
        for i in range(int(d / 9)): v = .74 - .1 * (i % 2); c.set_source_rgb(v, v * .98, v * .93); c.rectangle(0, i * 9, w, 8); c.fill()
    if k in (3, 7, 1):                                                     # curtains each side
        col = [(.42, .24, .22), (.55, .5, .42), (.3, .34, .42)][k % 3]
        for s in (0, 1):
            for x in range(0, int(w * .26), 5): v = .8 + .35 * math.sin(x * .5); X = x if not s else w - x - 5; c.set_source_rgb(*[q * v for q in col]); c.rectangle(X, 0, 5, h); c.fill()
    if k == 4:
        for x in range(0, w, 14): v = .72 + .08 * ((x // 14) % 2); c.set_source_rgb(v, v, v * .97); c.rectangle(x, 0, 11, h); c.fill()   # vertical blind
for k in range(8):
    @item(f'win{k}', 128, 170)
    def f(c, w, h, k=k): room(c, w, h, k)
def shop(c, w, h, k):
    rr = random.Random(20 + k); bg(c, w, h, '#4c4a46', '#1e1c1a')
    for i in range(3): c.set_source_rgba(1, .97, .88, .85); c.rectangle(w * (.1 + .3 * i), h * .08, w * .2, h * .035); c.fill()
    for r in range(4):
        y = h * (.3 + .17 * r); c.set_source_rgb(.24, .22, .2); c.rectangle(0, y + h * .12, w, h * .02); c.fill(); x = 3
        while x < w: q = 5 + rr.random() ** 2 * 38; hh = h * (.03 + .10 * rr.random()); c.set_source_rgb(*[v * .6 for v in hexc(rr.choice(['#a8574a', '#c9a55c', '#6b8a68', '#5f7893', '#d9d2c2', '#e6e2d8', '#b98f6a', '#8a8278']))]); c.rectangle(x, y + h * .12 - hh, q, hh); c.fill(); x += q + 2 + rr.random() * 5
for k in range(4):
    @item(f'shop{k}', 300, 220)
    def f(c, w, h, k=k): shop(c, w, h, k)
@item('boards', 120, 160)
def f(c, w, h): bg(c, w, h, '#6d6354', '#5b5245'); [(c.set_source_rgb(.25, .22, .19), c.rectangle(0, y, w, 2), c.fill()) for y in (52, 106)]
@item('white', 24, 24)
def f(c, w, h): bg(c, w, h, '#ffffff')

def make(out):
    order = sorted(items, key=lambda i: -i[2]); x = y = rowh = 0; img = np.full((SZ, SZ, 3), 128, np.uint8); rng = np.random.default_rng(4); P = 8
    big = cv2.resize(rng.random((128, 128)).astype(np.float32), (SZ, SZ), interpolation=cv2.INTER_CUBIC); fine = cv2.GaussianBlur(rng.random((SZ, SZ)).astype(np.float32), (0, 0), 1.2)
    for n, w, h, fn in order:
        if x + w + 2 * P > SZ: x = 0; y += rowh; rowh = 0
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, w + 2 * P, h + 2 * P); c = cairo.Context(s); c.save(); c.translate(P, P); c.rectangle(0, 0, w, h); c.clip(); fn(c, w, h); c.restore()
        a = np.frombuffer(s.get_data(), np.uint8).reshape(h + 2 * P, -1, 4)[:, :w + 2 * P, :3].copy()
        a[P:P+h, :P] = a[P:P+h, P:P+1]; a[P:P+h, P+w:] = a[P:P+h, P+w-1:P+w]; a[:P] = a[P]; a[P+h:] = a[P+h-1]
        f = a.astype(np.float32)
        if not n.startswith(('win', 'shop', 'white')):
            g = np.linspace(0, 1, f.shape[0])[:, None, None]; m = 1 - .06 * big[y:y+f.shape[0], x:x+f.shape[1], None] - .12 * (fine[y:y+f.shape[0], x:x+f.shape[1], None] - .5) - .10 * np.maximum(0, 1 - g * 5) - .06 * g; f = f * m
        if n.startswith(('shop', 'win')): f = cv2.GaussianBlur(f, (0, 0), 2.6 if n.startswith('shop') else .6)
        img[y:y+f.shape[0], x:x+f.shape[1]] = np.clip(f, 0, 255); SHEET[n] = ((x + P) / SZ, 1 - (y + P + h) / SZ, (x + P + w) / SZ, 1 - (y + P) / SZ, w / h); x += w + 2 * P; rowh = max(rowh, h + 2 * P)
    H = (y + rowh + 63) // 64 * 64
    if H != SZ:
        img = img[:H]
        for k, v in SHEET.items(): SHEET[k] = (v[0], 1 - (1 - v[1]) * SZ / H, v[2], 1 - (1 - v[3]) * SZ / H, v[4])
    print('sheet', y + rowh, H); cv2.imwrite(out, img); return SHEET
if __name__ == '__main__': make('/tmp/sheet.png')
