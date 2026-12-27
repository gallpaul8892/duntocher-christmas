"""Four everyday car bodies: the curves they are built from and the skins drawn on them. Metres; x runs back (0) to front (L)."""
import numpy as np, math
from scipy.interpolate import PchipInterpolator as PI
#           length width  wheelbase rear axle, wheel radius; body line (bonnet/boot top), roof line
CARS = {
 'hatch': dict(L=4.05, W=1.74, ax=(.72, 3.24), r=.31, sill=.27, body=[(0, .80), (.06, .96), (.5, 1.0), (2.6, .97), (2.95, .945), (3.6, .84), (3.92, .70), (4.05, .52)], roof=[(0, .80), (.03, .92), (.10, 1.06), (.36, 1.38), (.75, 1.465), (1.7, 1.49), (2.15, 1.45), (2.95, .96), (3.6, .84), (3.92, .70), (4.05, .52)], cab=(.12, 2.93), pil=(.62, 1.50, 2.36)),
 'saloon': dict(L=4.55, W=1.80, ax=(.92, 3.66), r=.33, sill=.27, body=[(0, .84), (.06, .98), (.55, 1.02), (1.0, 1.0), (2.9, .97), (3.25, .94), (4.05, .83), (4.40, .70), (4.55, .54)], roof=[(0, .84), (.06, .98), (.62, 1.03), (1.35, 1.36), (1.8, 1.425), (2.3, 1.425), (2.6, 1.38), (3.28, .945), (4.05, .83), (4.40, .70), (4.55, .54)], cab=(.66, 3.26), pil=(1.28, 1.98, 2.78)),
 'suv': dict(L=4.40, W=1.84, ax=(.80, 3.46), r=.36, sill=.34, body=[(0, .92), (.05, 1.08), (.5, 1.12), (2.8, 1.09), (3.15, 1.06), (3.9, .98), (4.25, .82), (4.40, .62)], roof=[(0, .92), (.03, 1.04), (.10, 1.18), (.30, 1.53), (.7, 1.62), (1.9, 1.645), (2.35, 1.60), (3.16, 1.075), (3.9, .98), (4.25, .82), (4.40, .62)], cab=(.12, 3.13), pil=(.80, 1.70, 2.58)),
 'van': dict(L=4.75, W=1.90, ax=(.95, 3.95), r=.34, sill=.30, body=[(0, 1.02), (.03, 1.1), (.5, 1.12), (3.4, 1.10), (3.8, 1.05), (4.3, .95), (4.62, .78), (4.75, .55)], roof=[(0, 1.02), (.02, 1.4), (.05, 1.80), (.16, 1.90), (2.9, 1.93), (3.2, 1.88), (3.85, 1.07), (4.3, .95), (4.62, .78), (4.75, .55)], cab=(2.62, 3.83), pil=(2.62, 3.05, 3.28)),
}
def curves(k):
    c = CARS[k]; b, r = PI(*zip(*c['body'])), PI(*zip(*c['roof'])); L = c['L']
    def half(x):                                                          # plan taper at nose and tail
        e = min(x / .55, 1); f = min((L - x) / .75, 1); return c['W'] / 2 * (1 - .13 * (1 - e) ** 2.4) * (1 - .24 * (1 - f) ** 2.4)
    def low(x):
        y = c['sill'] - .04 * 0; y += .10 * max(0, 1 - x / .35) ** 1.5 + .06 * max(0, 1 - (L - x) / .4) ** 1.5
        for a in c['ax']:
            R = c['r'] + .055; d = abs(x - a)
            if d < R: y = max(y, c['r'] * .98 + math.sqrt(R * R - d * d))
        return y
    return c, b, r, half, low
YT = 2.0                                                                  # height covered by the side skin
def skins(k, Pic, cairo):
    c0, b, r, half, low = curves(k); L, W = c0['L'], c0['W']; out = {}
    def glass(c, pts, a, im):
        g = cairo.LinearGradient(0, 0, 0, 200); g.add_color_stop_rgb(0, .14, .16, .18); g.add_color_stop_rgb(1, .05, .06, .07); c.set_source(g); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.fill()
    def path(c, pts, w=1.3, col=(.10, .10, .10, .85)): c.set_source_rgba(*col); c.set_line_width(w); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.stroke()
    import cv2
    def base(w, h): p = Pic(w, h); p.c.set_source_rgb(1, 1, 1); p.c.rectangle(0, 0, w, h); p.c.fill(); p.a[:] = 1; return p
    def mask(p, pts, v):                                                   # glass 0, trim .5, paint 1: every blend passes through trim, never through glass
        v = 0. if v == .5 else .5 if v < .5 else v; m = np.zeros(p.a.shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(np.float32) / 255; p.a[:] = p.a * (1 - m) + v * m
    def ring(c, pts, w=4): c.set_source_rgb(.045, .045, .05); c.set_line_width(w); c.move_to(*pts[0]); [c.line_to(*z) for z in pts[1:]]; c.close_path(); c.stroke()
    # ---- side: x = 0..L -> 0..768, y = 0..YT -> 288..0
    p = base(768, 288); c = p.c; X = lambda x: x / L * 768; Yy = lambda y: 288 - y / YT * 288; a0, a1 = c0['cab']; xs = np.linspace(a0 + .06, a1 - .05, 60)
    top = [(X(x), Yy(r(x) - .075 - .03 * (x < a0 + .4))) for x in xs if r(x) - .09 > b(x) + .035]; bot = [(X(x), Yy(b(x) + .028)) for x in xs if r(x) - .09 > b(x) + .035]; gl = top + bot[::-1]
    c.set_source_rgb(.05, .05, .055); c.set_line_width(5); c.move_to(*gl[0]); [c.line_to(*q) for q in gl[1:]]; c.close_path(); c.stroke(); glass(c, gl, 1, p); mask(p, gl, .5)
    for i, q in enumerate(c0['pil']):                                     # pillars between the panes
        w = (.055, .09, .05)[i]; t = [(X(q - w / 2 - .05), Yy(r(q) - .07)), (X(q + w / 2 - .05), Yy(r(q) - .07)), (X(q + w / 2), Yy(b(q) + .02)), (X(q - w / 2), Yy(b(q) + .02))]
        if k == 'van' and i == 0: continue
        c.set_source_rgb(.045, .045, .05); c.move_to(*t[0]); [c.line_to(*z) for z in t[1:]]; c.close_path(); c.fill(); mask(p, t, .15)
    s0 = c0['sill']; ax = c0['ax']; pl = c0['pil']
    for q, dy in ((pl[1], 0), (pl[2] + .42, 0), (pl[0] - .02 if k != 'van' else 1.55, .32)): path(c, [(X(q), Yy(b(q) + .02)), (X(q), Yy(s0 + .10 + dy))], 1.6)
    path(c, [(X(max(ax[0] + .42, pl[0])), Yy(s0 + .10)), (X(pl[2] + .42), Yy(s0 + .10))], 1.6); path(c, [(X(.1), Yy(b(.4) - .10)), (X(1.2), Yy(b(1) - .115)), (X(3.0), Yy(b(3.0) - .13)), (X(L - .5), Yy(b(L - .5) - .05))], 1.2, (0, 0, 0, .16)); path(c, [(X(.1), Yy(b(.4) - .115)), (X(1.2), Yy(b(1) - .13)), (X(3.0), Yy(b(3.0) - .145)), (X(L - .5), Yy(b(L - .5) - .065))], 1.6, (1, 1, 1, .5))
    for q in (pl[1] + .16, pl[2] + .22 - (.9 if k == 'van' else 0) * 0): c.set_source_rgb(.35, .35, .35); c.rectangle(X(q - .12) - 26, Yy(b(q) - .16), 26, 5); c.fill(); path(c, [(X(q - .12) - 26, Yy(b(q) - .16) + 5), (X(q - .12), Yy(b(q) - .16) + 5)], 1, (0, 0, 0, .6))
    q = [(0, Yy(s0 + .09)), (768, Yy(s0 + .09)), (768, 288), (0, 288)]; c.set_source_rgb(.075, .075, .08); c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.close_path(); c.fill(); mask(p, q, 0.)     # sills
    for a in ax:                                                          # arch lips and the dark inside
        R = c0['r'] + .075; t = [(X(a + R * math.cos(e)), Yy(c0['r'] + R * math.sin(e))) for e in np.linspace(-.35, math.pi + .35, 30)]; c.set_source_rgb(.03, .03, .032); c.move_to(*t[0]); [c.line_to(*z) for z in t[1:]]; c.close_path(); c.fill(); mask(p, t, 0.)
    y = b(.05); t = [(0, Yy(y + .0)), (X(.16), Yy(y - .02)), (X(.13), Yy(y - .26)), (0, Yy(y - .28))]; ring(c, t); c.set_source_rgb(.42, .03, .03); c.move_to(*t[0]); [c.line_to(*z) for z in t[1:]]; c.close_path(); c.fill(); mask(p, t, .5)
    x = L - .34; t = [(X(x), Yy(b(x) - .06)), (768, Yy(b(L - .12) - .08)), (768, Yy(b(L - .12) - .19)), (X(x + .05), Yy(b(x) - .19))]; ring(c, t); c.set_source_rgb(.62, .65, .68); c.move_to(*t[0]); [c.line_to(*z) for z in t[1:]]; c.close_path(); c.fill(); mask(p, t, .5); path(c, [(X(L - .42), Yy(b(L - .42))), (X(L - .40), Yy(s0 + .1))], 1.3); path(c, [(X(.40), Yy(b(.4) - .2)), (X(.34), Yy(s0 + .1))], 1.3); out['s'] = p
    # ---- top: x -> 0..768, z = -W/2..W/2 -> 0..288
    p = base(768, 288); c = p.c; Z = lambda z: 144 + z / W * 288; f = lambda x0, x1, z0, z1, n=8: [(X(x), Z(-(z0 + (z1 - z0) * (x - x0) / (x1 - x0)))) for x in np.linspace(x0, x1, n)] + [(X(x), Z(z0 + (z1 - z0) * (x - x0) / (x1 - x0))) for x in np.linspace(x1, x0, n)]
    rf = c0['roof']; ws = [q for q in rf if q[0] <= a1 + .06][-1][0]; wt = [q for q in rf if q[0] < ws - .3][-1][0]; q = f(wt - .02, ws - .03, W * .335, W * .425); c.set_source_rgb(.04, .04, .045); c.set_line_width(7); c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.close_path(); c.stroke(); glass(c, q, 1, p); mask(p, q, .5)
    if k != 'van':
        rb = [z for z in rf if z[0] > a0 + .05][0:3]; x0, x1 = (a0 + .03, rf[3][0] - .03) if k != 'saloon' else (.72, 1.30); q = f(x0, x1, W * .37, W * .33); c.set_source_rgb(.04, .04, .045); c.set_line_width(6); c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.close_path(); c.stroke(); glass(c, q, 1, p); mask(p, q, .5)
    path(c, [(X(ws + .08), Z(-W * .40)), (X(L - .3), Z(-W * .36)), (X(L - .16), Z(-W * .2)), (X(L - .16), Z(W * .2)), (X(L - .3), Z(W * .36)), (X(ws + .08), Z(W * .40))], 1.5); path(c, [(X(ws + .3), Z(-W * .26)), (X(L - .4), Z(-W * .22))], 2.4, (0, 0, 0, .10)); path(c, [(X(ws + .3), Z(W * .26)), (X(L - .4), Z(W * .22))], 2.4, (0, 0, 0, .10)); path(c, [(X(ws + .05), Z(-W * .40)), (X(ws + .05), Z(W * .40))], 6, (.03, .03, .03, 1)); out['t'] = p
    # ---- front and rear: z = -W/2..W/2 -> 0..256, y 0..YT -> 288..0
    def end(front):
        p = base(256, 288); c = p.c; Zz = lambda z: 128 + z / W * 256; B = b(L - .3) if front else b(.2); box = lambda z0, z1, y0, y1, col, m: (c.set_source_rgb(*col), c.rectangle(Zz(z0), Yy(y1), Zz(z1) - Zz(z0), Yy(y0) - Yy(y1)), c.fill(), mask(p, [(Zz(z0), Yy(y0)), (Zz(z1), Yy(y0)), (Zz(z1), Yy(y1)), (Zz(z0), Yy(y1))], m))
        box(-W / 2, W / 2, 0, s0 + .11, (.075, .075, .08), 0.); path(c, [(0, Yy(s0 + .10)), (256, Yy(s0 + .10))], 2, (.16, .16, .17, 1))
        if front:
            box(-.52, .52, B - .24, B - .10, (.035, .035, .04), 0.); [path(c, [(Zz(-.5), Yy(B - .13 - i * .035)), (Zz(.5), Yy(B - .13 - i * .035))], 1, (.3, .3, .31, .8)) for i in range(3)]; c.set_source_rgb(.65, .66, .68); c.arc(Zz(0), Yy(B - .165), 6, 0, 6.3); c.fill()
            for s in (-1, 1): t = [(Zz(s * W * .30), Yy(B - .12)), (Zz(s * W * .49), Yy(B - .08)), (Zz(s * W * .49), Yy(B - .20)), (Zz(s * W * .32), Yy(B - .24))]; ring(c, t); c.set_source_rgb(.70, .73, .76); c.move_to(*t[0]); [c.line_to(*z) for z in t[1:]]; c.close_path(); c.fill(); mask(p, t, .5); c.set_source_rgb(.93, .95, .97); c.arc(Zz(s * W * .39), Yy(B - .165), 7, 0, 6.3); c.fill(); path(c, t + t[:1], 1.4, (.05, .05, .05, .9))
            box(-.55, .55, s0 + .10, s0 + .24, (.03, .03, .034), 0.); [path(c, [(Zz(-.53), Yy(s0 + .13 + i * .035)), (Zz(.53), Yy(s0 + .13 + i * .035))], 1.2, (.16, .16, .17, 1)) for i in range(3)]; [(c.set_source_rgb(.55, .56, .57), c.arc(Zz(q * .70), Yy(s0 + .17), 6, 0, 6.3), c.fill()) for q in (-1, 1)]; box(-.26, .26, s0 + .245, s0 + .355, (.93, .93, .90), 0.)
        else:
            gy0, gy1 = b(.2) + .05, r(.45 if k != 'van' else .1) - .12
            if k != 'saloon' and gy1 > gy0 + .1: q = [(Zz(-W * .36), Yy(gy0)), (Zz(W * .36), Yy(gy0)), (Zz(W * .33), Yy(gy1)), (Zz(-W * .33), Yy(gy1))]; glass(c, q, 1, p); mask(p, q, .5)
            for s in (-1, 1): t = [(Zz(s * W * .34), Yy(B - .02)), (Zz(s * W * .5), Yy(B - .0)), (Zz(s * W * .5), Yy(B - .26)), (Zz(s * W * .36), Yy(B - .22))]; ring(c, t); c.set_source_rgb(.45, .025, .03); c.move_to(*t[0]); [c.line_to(*z) for z in t[1:]]; c.close_path(); c.fill(); mask(p, t, .5); c.set_source_rgb(.75, .72, .68); c.rectangle(min(Zz(s * W * .38), Zz(s * W * .48)), Yy(B - .11), abs(Zz(W * .1) - Zz(0)), 6); c.fill()
            if k == 'van': path(c, [(Zz(0), Yy(r(.1) - .05)), (Zz(0), Yy(s0 + .15))], 1.6)
            box(-.26, .26, B - .26, B - .15, (.90, .74, .12), 0.); path(c, [(Zz(-W * .36), Yy(s0 + .30)), (Zz(W * .36), Yy(s0 + .30))], 1.4); path(c, [(Zz(-W * .37), Yy(B)), (Zz(-W * .36), Yy(s0 + .3))], 1.3); path(c, [(Zz(W * .37), Yy(B)), (Zz(W * .36), Yy(s0 + .3))], 1.3)
        c.set_source_rgb(.06, .06, .06); c.select_font_face('Overpass Mono', 0, 1); c.set_font_size(13); yp = (s0 + .27) if front else (B - .238); reg = {'hatch': 'SN25 OWY', 'saloon': 'XM24 SAN', 'suv': 'HO23 HOH', 'van': 'EL22 FVS'}[k]; e = c.text_extents(reg); c.move_to(128 - e[2] / 2, Yy(yp)); c.show_text(reg); return p
    out['f'] = end(True); out['r'] = end(False); return out
