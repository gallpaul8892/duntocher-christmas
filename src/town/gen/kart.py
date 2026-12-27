"""One picture for every small thing: window interiors, doors, car skins, plates. RGBA; alpha means 'takes the paint colour' on cars and 'glows by itself' on windows."""
import cairocffi as cairo, numpy as np, math, random, cv2, os
from base import OUT, TMP
SZ = 2048; UV = {}
import carshape as CS
def hexc(c): c = c.lstrip('#'); return [int(c[i:i+2], 16) / 255 for i in (0, 2, 4)]
class Pic:
    def __init__(s, w, h, k=2): s.w, s.h, s.k = w, h, k; s.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * k, h * k); s.c = cairo.Context(s.s); s.c.scale(k, k); s.a = np.zeros((h, w), np.float32)
    def rgb(s): b = np.frombuffer(s.s.get_data(), np.uint8).reshape(s.h * s.k, s.w * s.k, 4)[..., :3]; return cv2.resize(b.copy(), (s.w, s.h), interpolation=cv2.INTER_AREA)
def bg(c, w, h, a, b=None):
    if b: g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *hexc(a)); g.add_color_stop_rgb(1, *hexc(b)); c.set_source(g)
    else: c.set_source_rgb(*hexc(a))
    c.rectangle(0, 0, w, h); c.fill()
def rect(c, x, y, w, h, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.arc(x, y, r, 0, 6.2832); c.fill()
def poly(c, p, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def drape(c, x, w, h, col, n, r, sway=0):
    for i in range(n):
        a = x + w * i / n; v = r.uniform(.62, 1.12); q = [min(1, k * v) for k in hexc(col)]; e = [min(1, k * 1.22) for k in q]; g = cairo.LinearGradient(a, 0, a + w / n, 0); g.add_color_stop_rgb(0, *[k * .55 for k in q]); g.add_color_stop_rgb(.45, *e); g.add_color_stop_rgb(1, *[k * .6 for k in q]); c.set_source(g); s = sway * math.sin(i); c.move_to(a, 0); c.line_to(a + w / n + .6, 0); c.line_to(a + w / n + .6 + s, h); c.line_to(a + s, h); c.close_path(); c.fill()
def room(c, w, h, wall, r, lampy=True):
    bg(c, w, h, wall); g = cairo.RadialGradient(w * .5, h * .22, 4, w * .5, h * .3, w * .8); g.add_color_stop_rgba(0, 1, .95, .82, .75); g.add_color_stop_rgba(1, 0, 0, 0, .55); c.set_source(g); c.rectangle(0, 0, w, h); c.fill(); rect(c, 0, h * .10, w, 2, '#000000', .15); rect(c, w * r.uniform(.1, .5), h * .34, w * .2, h * .2, r.choice(['#3a4a5a', '#6a5038', '#28402e']), .75); rect(c, w * r.uniform(.55, .7), h * .42, w * .18, h * .5, '#3a2a1c', .8); rect(c, 0, h * .72, w, h * .28, r.choice(['#4a4038', '#38404a', '#52382e']), .85)
    if lampy: c.set_source_rgb(1, .93, .78); c.move_to(w * .42, h * .13); c.line_to(w * .58, h * .13); c.line_to(w * .63, h * .24); c.line_to(w * .37, h * .24); c.close_path(); c.fill(); rect(c, w * .497, 0, 1.5, h * .13, '#222222')
def windows():
    out = []; N = 256
    def new(): return Pic(N, N)
    r = random.Random(4)
    def net(c, a=.85, y=0): 
        for i in range(46): x = i * N / 46; v = r.uniform(.70, .92); rect(c, x, y, N / 46 + 1, N - y, (v, v, v * .985), a)
        rect(c, 0, y, N, 5, '#ffffff', .3)
    def tree(p, x, y0, hgt, lights=True):
        c = p.c; m = np.zeros((N, N), np.float32); poly(c, [(x - 3, y0), (x + 3, y0), (x + 3, y0 - 14), (x - 3, y0 - 14)], '#3a2a1c')
        for k in range(260): t = r.random() ** .8; y = y0 - 10 - t * (hgt - 14); w = (1 - t) * hgt * .30 + 2; a = x + r.uniform(-w, w); c.set_source_rgba(.05 + r.random() * .06, .16 + r.random() * .12, .07, .95); c.set_line_width(2.4); c.move_to(a, y); c.line_to(a + (a - x) * .22 + r.uniform(-3, 3), y + 7); c.stroke()
        for k in range(int(hgt * .42)): t = r.random(); y = y0 - 12 - t * (hgt - 18); w = (1 - t) * hgt * .28 + 1; a = x + r.uniform(-w, w); col = r.choice([(1, .82, .45), (1, .82, .45), (1, .3, .2), (.35, .6, 1), (.4, 1, .5)]); disc(c, a, y, 2.3, col); cv2.circle(m, (int(a), int(y)), 4, 1., -1, cv2.LINE_AA)
        disc(c, x, y0 - hgt, 5, (1, .92, .55)); cv2.circle(m, (int(x), int(y0 - hgt)), 6, 1., -1, cv2.LINE_AA); p.a = np.maximum(p.a, m)
    def arch(p, y0):
        c = p.c; m = np.zeros((N, N), np.float32); c.set_source_rgb(*hexc('#b98a52')); c.set_line_width(5); rect(c, 60, y0 - 9, 136, 9, '#a87a45')
        for i in range(7): x = 70 + i * 19.3; h = 34 + 34 * math.sin(math.pi * (i + 1) / 8); rect(c, x - 2, y0 - h, 4, h - 6, '#c9a26a'); c.set_source_rgb(1, .86, .5); c.save(); c.translate(x, y0 - h - 6); c.scale(.6, 1); c.arc(0, 0, 6.5, 0, 6.3); c.restore(); c.fill(); cv2.ellipse(m, (int(x), int(y0 - h - 6)), (6, 9), 0, 0, 360, 1., -1, cv2.LINE_AA)
        p.a = np.maximum(p.a, m)
    p = new(); room(p.c, N, N, '#8a7f70', r); net(p.c, .86); out.append(p)                                      # 0 net curtain
    p = new(); room(p.c, N, N, '#a39276', r); drape(p.c, 0, 52, N, '#8c7a66', 7, r); drape(p.c, N - 52, 52, N, '#8c7a66', 7, r); out.append(p)   # 1 open curtains
    p = new(); bg(p.c, N, N, '#b9b4a8'); [rect(p.c, i * 16 + 1, 4, 13.4, N, (.80 * v, .79 * v, .75 * v)) for i in range(16) for v in (r.uniform(.86, 1.08),)]; rect(p.c, 0, 0, N, 8, '#e6e4de'); out.append(p)                                           # 2 vertical blind
    p = new(); room(p.c, N, N, '#8f98a0', r); rect(p.c, 0, 0, N, 120, '#cfc8b8'); rect(p.c, 0, 114, N, 7, '#a89f8c'); out.append(p)                       # 3 roller blind half down
    p = new(); drape(p.c, 0, N, N, '#a9835a', 22, r); rect(p.c, 126, 0, 4, N, '#000000', .3); out.append(p)                                         # 4 closed curtains
    p = new(); room(p.c, N, N, '#7f7a70', r); [rect(p.c, 0, i * 9, N, 7, (.82, .81, .78), .94) for i in range(29)]; out.append(p)                       # 5 venetian
    p = new(); room(p.c, N, N, '#7a5f48', r, False); drape(p.c, 0, 34, N, '#6b2a2a', 5, r); drape(p.c, N - 34, 34, N, '#6b2a2a', 5, r); tree(p, 128, 250, 200); out.append(p)     # 6 Christmas tree
    p = new(); room(p.c, N, N, '#80705c', r, False); net(p.c, .55); arch(p, 252); out.append(p)                                                   # 7 candle arch
    p = new(); room(p.c, N, N, '#8c8478', r); net(p.c, .7); drape(p.c, 0, 44, N, '#5c6b78', 6, r); drape(p.c, N - 44, 44, N, '#5c6b78', 6, r); out.append(p)    # 8 net and curtains
    p = new(); room(p.c, N, N, '#b6a88c', r); drape(p.c, 0, 30, N, '#d8d0c0', 5, r); drape(p.c, N - 30, 30, N, '#d8d0c0', 5, r); out.append(p)       # 9 lamp on
    p = new(); bg(p.c, N, N, '#b9c4c6', '#a4b0b2'); [disc(p.c, r.random() * N, r.random() * N, r.uniform(3, 9), (.9, .95, .96), .12) for _ in range(500)]; out.append(p)                 # 10 frosted
    p = new(); room(p.c, N, N, '#a8a595', r); rect(p.c, 0, 0, N, 46, '#d9d6cc'); [rect(p.c, 20 + i * 38, 256 - q, 22, q, r.choice(['#c9c4b8', '#4a7a5a', '#a03a30', '#d8c060', '#5a7aa0'])) for i in range(6) for q in (r.uniform(24, 56),)]; out.append(p)   # 11 kitchen sill
    p = new(); room(p.c, N, N, '#6a5a50', r, False); drape(p.c, 0, 40, N, '#77706a', 6, r); drape(p.c, N - 40, 40, N, '#77706a', 6, r); c = p.c; c.set_line_width(2); m = np.zeros((N, N), np.float32); pts = [(128 + (62 if i % 2 == 0 else 26) * math.sin(i * math.pi / 5), 112 - (62 if i % 2 == 0 else 26) * math.cos(i * math.pi / 5)) for i in range(10)]; poly(c, pts, '#ffd890'); cv2.fillPoly(m, [np.int32(pts)], .7, cv2.LINE_AA); p.a = m; out.append(p)   # 12 paper star
    p = new(); bg(p.c, N, N, '#26282c', '#1c1e22'); drape(p.c, 0, 46, N, '#5a5450', 6, r); drape(p.c, N - 46, 46, N, '#5a5450', 6, r); out.append(p)               # 13 dark room
    p = new(); drape(p.c, 0, N, N, '#7d8792', 20, r); rect(p.c, 120, 0, 5, N, '#000000', .35); out.append(p)                                        # 14 grey curtains closed
    p = new(); room(p.c, N, N, '#8a8272', r, False); net(p.c, .45); tree(p, 70, 252, 130); drape(p.c, N - 40, 40, N, '#84765f', 6, r); out.append(p)          # 15 small tree behind net
    return out
def doors():
    out = []; r = random.Random(2); W, H = 128, 256
    def new(col='#e9e9e7'): p = Pic(W, H); bg(p.c, W, H, col); return p
    def pan(c, x, y, w, h): c.set_line_width(2); c.set_source_rgba(0, 0, 0, .28); c.rectangle(x, y, w, h); c.stroke(); c.set_source_rgba(1, 1, 1, .35); c.rectangle(x + 2, y + 2, w - 4, h - 4); c.stroke()
    def gl(c, x, y, w, h, lead=False):
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, .40, .45, .47); g.add_color_stop_rgb(1, .22, .25, .27); c.set_source(g); c.rectangle(x, y, w, h); c.fill()
        if lead: c.set_source_rgba(.75, .72, .6, .8); c.set_line_width(1.4); [(c.move_to(x + w * i / 3, y), c.line_to(x + w * i / 3, y + h), c.stroke()) for i in (1, 2)]; [(c.move_to(x, y + h * i / 5), c.line_to(x + w, y + h * i / 5), c.stroke()) for i in range(1, 5)]; disc(c, x + w / 2, y + h * .5, 7, (.6, .12, .1), .85)
    def fit(c, lx=104): rect(c, lx, 122, 7, 26, '#a8a59c'); rect(c, lx - 14, 128, 20, 5, '#c9c6bc'); rect(c, 44, 150, 40, 9, '#b5b2a8'); rect(c, 0, H - 8, W, 8, '#8a8a88')
    p = new(); c = p.c; gl(c, 18, 22, 92, 100, True); pan(c, 18, 166, 92, 66); fit(c); out.append(p)
    p = new(); c = p.c; [pan(c, x, y, 38, h) for x in (18, 72) for y, h in ((24, 60), (170, 64))]; gl(c, 18, 24, 38, 60); gl(c, 72, 24, 38, 60); fit(c); out.append(p)
    p = new(); c = p.c; [gl(c, 26, 26 + i * 42, 76, 26) for i in range(5)]; rect(c, 108, 60, 6, 120, '#c9c6bc'); rect(c, 0, H - 8, W, 8, '#8a8a88'); out.append(p)
    p = new(); c = p.c; gl(c, 14, 16, 100, 222); rect(c, 104, 122, 7, 26, '#a8a59c'); rect(c, 30, 152, 60, 9, '#b5b2a8'); out.append(p)
    p = new(); c = p.c; gl(c, 48, 20, 32, 150, True); fit(c); [pan(c, 14, 16, 100, 226)]; out.append(p)
    p = new(); c = p.c; [rect(c, i * 13 + 1, 0, 1.6, H, '#000000', .25) for i in range(10)]; gl(c, 44, 50, 40, 40, True); fit(c); out.append(p)
    p = new(); c = p.c; [pan(c, 10, 10 + i * 30.5, 108, 26) for i in range(8)]; rect(c, 56, 124, 16, 6, '#777777'); out.append(p)                       # 6 garage up and over
    p = new(); c = p.c; [rect(c, 0, i * 8, W, 1.4, '#000000', .3) for i in range(32)]; rect(c, 58, 240, 14, 5, '#666666'); out.append(p)                    # 7 roller door
    return out
def cars():
    """side, top, front and rear of each body, drawn to the same curves as the mesh"""
    return {k: CS.skins(k, Pic, cairo) for k in CS.CARS}
def make():
    im = np.zeros((SZ, SZ, 4), np.uint8); im[...] = (255, 255, 255, 0)
    def put(n, p, x, y): im[y:y + p.h, x:x + p.w, :3] = p.rgb(); im[y:y + p.h, x:x + p.w, 3] = np.clip(p.a * 255, 0, 255); UV[n] = (x / SZ, 1 - (y + p.h) / SZ, (x + p.w) / SZ, 1 - y / SZ)
    for i, p in enumerate(windows()): put(f'w{i}', p, i % 8 * 256, i // 8 * 256)
    for i, p in enumerate(doors()): put(f'd{i}', p, i * 128, 512)
    y = 768
    for k, f in cars().items():
        put(k + '_s', f['s'], 0, y); put(k + '_t', f['t'], 768, y); put(k + '_f', f['f'], 1536, y); put(k + '_r', f['r'], 1536 + 256, y); y += 288
    # odds and ends: x 1024..2048, y 512..768
    p = Pic(128, 128); c = p.c; bg(c, 128, 128, '#0d0d0e'); disc(c, 64, 64, 63, '#141416'); disc(c, 64, 64, 45, '#5c5f63'); disc(c, 64, 64, 42, '#1b1c1e')
    for i in range(5): a = i * 1.2566; c.set_source_rgb(.62, .64, .66); c.set_line_width(13); c.move_to(64, 64); c.line_to(64 + 41 * math.cos(a), 64 + 41 * math.sin(a)); c.stroke(); c.set_source_rgb(.42, .44, .46); c.set_line_width(3); c.move_to(64, 64); c.line_to(64 + 40 * math.cos(a), 64 + 40 * math.sin(a)); c.stroke()
    c.set_source_rgb(.60, .62, .64); c.set_line_width(4); c.arc(64, 64, 43, 0, 6.3); c.stroke(); disc(c, 64, 64, 9, '#77797c'); put('wheel', p, 1024, 512)
    p = Pic(128, 128); c = p.c; bg(c, 128, 128, '#0d0d0e'); disc(c, 64, 64, 63, '#141416'); disc(c, 64, 64, 44, '#8b8e92'); [disc(c, 64 + 30 * math.cos(i * .785), 64 + 30 * math.sin(i * .785), 7.5, '#26282a') for i in range(8)]; disc(c, 64, 64, 14, '#a5a8ac'); put('wheel2', p, 1152, 512)
    p = Pic(128, 256); c = p.c; c.set_operator(cairo.OPERATOR_SOURCE); c.set_source_rgba(0, 0, 0, 0); c.paint(); c.set_operator(cairo.OPERATOR_OVER); put('white', Pic1((255, 255, 255)), 1290, 516)
    # 20 sign, street furniture faces
    p = Pic(128, 128); c = p.c; bg(c, 128, 128, '#8d9092'); disc(c, 64, 64, 60, '#b81e26'); disc(c, 64, 64, 45, '#f2f2ee'); c.select_font_face('Overpass', 0, 1); c.set_font_size(62); e = c.text_extents('20'); c.set_source_rgb(.05, .05, .06); c.move_to(64 - e[2] / 2 - e[0], 64 - e[1] / 2 - e[3] * 0 ); c.show_text('20'); put('s20', p, 1408, 512)
    p = Pic(128, 128); c = p.c; bg(c, 128, 128, '#18191b'); [poly(c, [(8 + i * 42, 10), (26 + i * 42, 10), (46 + i * 42, 64), (26 + i * 42, 118), (8 + i * 42, 118), (28 + i * 42, 64)], '#f2f2ee') for i in range(3)]; put('chev', p, 1536, 512)
    cv2.imwrite(OUT + 'kit.webp', im[..., :3].copy(), [cv2.IMWRITE_WEBP_QUALITY, 88]); cv2.imwrite(OUT + 'kita.webp', im[..., 3].copy(), [cv2.IMWRITE_WEBP_QUALITY, 86]); cv2.imwrite(TMP + 'kit.png', im); return UV
class Pic1:
    w = h = 32
    def __init__(s, c): s.a = np.zeros((32, 32), np.float32); s.c_ = c
    def rgb(s): return np.tile(np.uint8(s.c_), (32, 32, 1))
