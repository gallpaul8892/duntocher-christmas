"""The four cars you can buy. Same curves as the parked ones, but built to be sat in and driven: windows you can see through, seats, a wheel to hold,
lamps that light, loose road wheels, and a sharper skin, because this one is always close to the camera. One file each: out/v_<name>.bin"""
import cairocffi as cairo, cv2, gzip, json, math, numpy as np, sys
from scipy.interpolate import PchipInterpolator as PI
from base import S, OUT
import carshape as CS, kit
PLAIN, GLASS, GLOW, TEX, SKIN = range(5)
CS.CARS['sport'] = dict(L=4.32, W=1.90, ax=(.80, 3.36), r=.345, sill=.235, body=[(0, .74), (.05, .87), (.35, .925), (.9, .915), (1.6, .86), (2.3, .845), (2.75, .835), (3.3, .765), (3.85, .635), (4.16, .52), (4.32, .40)], roof=[(0, .74), (.05, .87), (.35, .925), (.9, .915), (1.6, .86), (2.3, .845), (2.75, .835), (3.3, .765), (3.85, .635), (4.16, .52), (4.32, .40)], cab=(1.30, 2.72), pil=(1.32, 1.42, 2.45))
CS.CARS['hatch'] = dict(L=3.70, W=1.71, ax=(.60, 3.06), r=.305, sill=.265, body=[(0, .78), (.05, .95), (.35, 1.0), (2.2, .975), (2.62, .95), (3.25, .86), (3.58, .72), (3.70, .53)], roof=[(0, .78), (.03, .92), (.09, 1.06), (.27, 1.38), (.55, 1.485), (1.35, 1.515), (1.80, 1.475), (2.62, .965), (3.25, .86), (3.58, .72), (3.70, .53)], cab=(.13, 2.60), pil=(.50, 1.12, 2.02))
CS.CARS['suv'] = dict(L=4.42, W=1.90, ax=(.82, 3.50), r=.385, sill=.40, body=[(0, 1.00), (.05, 1.15), (.45, 1.20), (2.8, 1.18), (3.12, 1.16), (3.92, 1.09), (4.28, .95), (4.42, .72)], roof=[(0, 1.00), (.03, 1.12), (.10, 1.26), (.26, 1.60), (.62, 1.72), (1.9, 1.755), (2.36, 1.71), (3.13, 1.175), (3.92, 1.09), (4.28, .95), (4.42, .72)], cab=(.12, 3.10), pil=(.78, 1.72, 2.60))
CS.CARS['saloon'] = {**CS.CARS['saloon'], 'roof': [(0, .84), (.06, .98), (.62, 1.03), (1.30, 1.34), (1.75, 1.42), (2.25, 1.425), (2.58, 1.375), (3.28, .945), (4.05, .83), (4.40, .70), (4.55, .54)]}
# ---- eight more for the garage and the streets. 'as' says which of the four it's styled after; rw is the back window seen from above, hb where the high brake light sits
CS.CARS['city'] = {'as': 'hatch', 'face': 'ev', **dict(L=3.42, W=1.65, ax=(.55, 2.92), r=.295, sill=.27, body=[(0, .80), (.05, .98), (.30, 1.03), (2.35, 1.0), (2.72, .97), (3.10, .88), (3.33, .72), (3.42, .52)], roof=[(0, .80), (.03, .94), (.08, 1.10), (.20, 1.42), (.45, 1.545), (1.35, 1.585), (1.95, 1.53), (2.72, .985), (3.10, .88), (3.33, .72), (3.42, .52)], cab=(.11, 2.70), pil=(.42, 1.08, 2.08))}
CS.CARS['classic'] = {'as': 'hatch', 'face': 'retro', **dict(L=3.08, W=1.44, ax=(.50, 2.54), r=.262, sill=.22, body=[(0, .62), (.04, .80), (.22, .86), (2.0, .85), (2.22, .84), (2.80, .80), (3.0, .70), (3.08, .48)], roof=[(0, .62), (.03, .76), (.08, .88), (.24, 1.16), (.46, 1.30), (1.25, 1.345), (1.72, 1.30), (2.22, .865), (2.80, .80), (3.0, .70), (3.08, .48)], cab=(.13, 2.20), pil=(.42, .98, 1.78))}
CS.CARS['estate'] = {'as': 'hatch', **dict(L=4.72, W=1.83, ax=(.94, 3.78), r=.335, sill=.27, body=[(0, .84), (.06, 1.0), (.5, 1.03), (3.0, .985), (3.38, .95), (4.18, .84), (4.55, .70), (4.72, .53)], roof=[(0, .84), (.03, .98), (.12, 1.12), (.50, 1.40), (.95, 1.455), (2.4, 1.465), (2.80, 1.40), (3.40, .965), (4.18, .84), (4.55, .70), (4.72, .53)], cab=(.16, 3.37), pil=(1.02, 2.02, 2.92))}
CS.CARS['cross'] = {'as': 'suv', 'face': 'ev', **dict(L=4.62, W=1.92, ax=(.84, 3.72), r=.385, sill=.37, body=[(0, .96), (.05, 1.10), (.5, 1.14), (3.0, 1.08), (3.4, 1.04), (4.15, .93), (4.48, .78), (4.62, .58)], roof=[(0, .96), (.04, 1.08), (.25, 1.20), (.80, 1.46), (1.35, 1.58), (2.2, 1.615), (2.65, 1.55), (3.42, 1.055), (4.15, .93), (4.48, .78), (4.62, .58)], cab=(.30, 3.38), pil=(.98, 1.90, 2.82))}
CS.CARS['pickup'] = {'as': 'saloon', **dict(L=5.30, W=1.94, ax=(1.16, 4.34), r=.405, sill=.42, body=[(0, 1.04), (.03, 1.16), (.4, 1.18), (2.2, 1.18), (3.6, 1.17), (3.98, 1.15), (4.75, 1.08), (5.14, .92), (5.30, .62)], roof=[(0, 1.04), (.03, 1.16), (2.02, 1.185), (2.14, 1.66), (2.40, 1.80), (2.95, 1.825), (3.32, 1.76), (4.02, 1.16), (4.75, 1.08), (5.14, .92), (5.30, .62)], cab=(2.04, 4.00), pil=(2.32, 2.86, 3.52), rw=(2.045, 2.15), hb=2.10, bed=(.16, 1.94))}
CS.CARS['camper'] = {'as': 'suv', **dict(L=4.95, W=1.92, ax=(.95, 3.98), r=.345, sill=.30, body=[(0, 1.0), (.03, 1.08), (.4, 1.10), (3.55, 1.09), (3.95, 1.06), (4.5, .95), (4.82, .78), (4.95, .55)], roof=[(0, 1.0), (.02, 1.35), (.05, 1.72), (.16, 1.89), (.5, 1.945), (2.95, 1.955), (3.30, 1.89), (4.02, 1.07), (4.5, .95), (4.82, .78), (4.95, .55)], cab=(.10, 3.98), pil=(1.35, 2.50, 3.36))}
CS.CARS['van'] = {**CS.CARS['camper'], 'panel': 2.46}
CS.CARS['taxi'] = {'as': 'hatch', 'sign': 1, **dict(L=4.58, W=1.78, ax=(.84, 3.72), r=.33, sill=.30, body=[(0, .92), (.05, 1.05), (.5, 1.08), (2.9, 1.05), (3.2, 1.03), (4.0, .97), (4.40, .86), (4.58, .60)], roof=[(0, .92), (.03, 1.02), (.10, 1.16), (.40, 1.58), (.80, 1.74), (2.1, 1.775), (2.50, 1.70), (3.22, 1.05), (4.0, .97), (4.40, .86), (4.58, .60)], cab=(.16, 3.19), pil=(.92, 1.84, 2.70))}
CS.CARS['gt'] = {'as': 'saloon', **dict(L=4.68, W=1.92, ax=(.90, 3.72), r=.355, sill=.24, body=[(0, .80), (.06, .95), (.55, 1.0), (1.3, .95), (2.7, .90), (3.1, .87), (4.0, .76), (4.48, .62), (4.68, .46)], roof=[(0, .80), (.06, .95), (.55, 1.01), (1.30, 1.20), (1.90, 1.305), (2.25, 1.305), (2.55, 1.25), (3.15, .88), (4.0, .76), (4.48, .62), (4.68, .46)], cab=(.90, 3.12), pil=(1.42, 1.80, 2.72), rw=(.70, 1.62), hb=1.05)}
AW, AH = 1024, 1536; R = dict(s=(0, 0, 1024, 384), t=(0, 384, 1024, 384), f=(0, 768, 512, 512), r=(512, 768, 512, 512), wheel=(0, 1280, 256, 256), gl=(272, 1296, 64, 64), white=(352, 1296, 64, 64)); YT = 2.0
class Skin:
    """draws colour and mask together. mask: 0 window, .5 trim, 1 takes the paint"""
    K = 2
    def __init__(s): s.c, s.m = [cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, AW * s.K, AH * s.K)) for _ in 'cm']
    def at(s, k, x0, x1, y0, y1):
        """units become metres: x0..x1 across, y0 (bottom) .. y1 (top)"""
        X, Y, W, H = R[k]
        for c in (s.c, s.m): c.identity_matrix(); c.reset_clip(); c.scale(s.K, s.K); c.rectangle(X, Y, W, H); c.clip(); c.translate(X, Y + H); c.scale(W / (x1 - x0), -H / (y1 - y0)); c.translate(-x0, -y0)
    def path(s, c, p, close=True): c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; close and c.close_path()
    def fill(s, p, col, m=None, a=1):
        s.path(s.c, p); s.c.set_source_rgba(*col, a); s.c.fill()
        if m is not None: s.path(s.m, p); s.m.set_source_rgb(m, m, m); s.m.fill()
    def line(s, p, col, w, m=None, a=1, close=False, cap=1):
        for c, k in ((s.c, (*col, a)), (s.m, None if m is None else (m, m, m, 1))):
            if k is None: continue
            s.path(c, p, close); c.set_source_rgba(*k); c.set_line_width(w); c.set_line_cap(cap); c.set_line_join(1); c.stroke()
    def soft(s, p, col, w, a): [s.line(p, col, w * k, None, a / 5) for k in (.3, .6, 1, 1.5, 2.1)]
    def grad(s, p, y0, y1, a, b, m=None):
        s.path(s.c, p); g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); s.c.set_source(g); s.c.fill()
        if m is not None: s.path(s.m, p); s.m.set_source_rgb(m, m, m); s.m.fill()
    def ell(s, x, y, rx, ry, col, m=None, a=1): s.fill([(x + rx * math.cos(t), y + ry * math.sin(t)) for t in np.arange(40) / 40 * 6.2832], col, m, a)
    def text(s, x, y, h, t, col, flip=1):
        c = s.c; c.save(); c.select_font_face('Overpass Mono', 0, 1); c.set_font_matrix(cairo.Matrix(h * flip, 0, 0, -h)); e = c.text_extents(t); c.set_source_rgb(*col); c.move_to(x - e[2] / 2 - e[0], y); c.show_text(t); c.restore()
    def arr(s, c): b = np.frombuffer(c.get_target().get_data(), np.uint8).reshape(AH * s.K, AW * s.K, 4)[..., :3]; return cv2.resize(b.copy(), (AW, AH), interpolation=cv2.INTER_AREA)
BLK, CHR, INK = (.045, .045, .05), (.58, .60, .62), (.06, .06, .065); PLATE = dict(hatch='SN26 DCK', saloon='SK26 HGT', suv='SV26 FFL', sport='S26 SNO', city='SE26 VLT', classic='DUN 70C', estate='SL25 TRD', cross='SW26 EVX', pickup='SM25 CDB', camper='SB24 KLP', van='SH23 VAN', taxi='SP25 CAB', gt='G26 TNR')
def draw(k):
    nm = k; c0, b, r, half, low = CS.curves(k); k = c0.get('as', k); L, W, s0, ax, pl, wr = c0['L'], c0['W'], c0['sill'], c0['ax'], c0['pil'], c0['r']; a0, a1 = c0['cab']; s = Skin(); s.c.set_source_rgb(1, 1, 1); s.c.paint(); s.m.set_source_rgb(1, 1, 1); s.m.paint(); fit = lambda x0, x1, f, n=40: [(float(x), float(f(x))) for x in np.linspace(x0, x1, n)]; suv, sp = k == 'suv', k == 'sport'
    # ---------------- the side
    s.at('s', 0, L, 0, YT); clad = s0 + (.16 if suv else .085)
    for y, a in ((.13, .10), (.36, .07)): s.soft([(x, float(b(x)) - y - .02 * math.sin(x * 1.3)) for x in np.linspace(.25, L - .35, 40)], (0, 0, 0), .035, a)       # creases in the panels
    s.soft([(x, float(b(x)) - .165) for x in np.linspace(.25, L - .35, 40)], (1, 1, 1), .02, .5)
    if not sp:
        X = [x for x in np.linspace(a0 + .05, a1 - .04, 90) if r(x) - .085 > b(x) + .03]; gl = [(x, float(r(x)) - .072 - .035 * max(0, 1 - (x - a0) / .4)) for x in X] + [(x, float(b(x)) + .030) for x in X[::-1]]; s.line(gl, BLK, .055, .5, close=True); s.grad(gl, .9, 1.5, (.05, .06, .07), (.14, .16, .18), 0)
        for i, q in enumerate(pl): w = (.06, .10, .05)[i]; s.fill([(q - w / 2 - .05, float(r(q)) - .05), (q + w / 2 - .05, float(r(q)) - .05), (q + w / 2, float(b(q)) + .015), (q - w / 2, float(b(q)) + .015)], BLK, .5)
        s.line([(x, float(b(x)) + .008) for x in X], CHR, .013, .5); s.fill([(0, 0), (L, 0), (L, clad), (0, clad)], (.075, .075, .08), .5); s.line([(ax[0] + .5, s0 + .045), (ax[1] - .5, s0 + .045)], (.19, .19, .2), .012)
        doors = ((pl[1], 0), (pl[2] + .44, 0), (pl[0] - .02, .32))
        if c0.get('panel'):
            e_ = c0['panel']; q = [(x, float(r(x)) - .045) for x in np.linspace(a0 - .02, e_, 40)] + [(x, float(b(x)) + .0) for x in np.linspace(e_, a0 - .02, 40)]; s.fill(q, (1, 1, 1), 1); [s.line([(x, float(b(x)) + .02), (x, float(r(x)) - .09)], INK, .010) for x in (1.30, e_ - .01)]; s.line([(1.30, 1.40), (e_, 1.40)], (.3, .3, .3), .012, None, .5)
    else:
        s.fill([(0, 0), (L, 0), (L, s0 + .07), (0, s0 + .07)], BLK, .5); s.fill([(1.18, .36), (1.52, .40), (1.40, .66), (1.22, .62)], (.03, .03, .033), .5); s.line([(1.40, .66), (1.52, .40)], CHR, .014, .5); doors = ((1.52, 0), (2.72, 0)); s.line([(x, float(b(x)) - .005) for x in np.linspace(1.35, 2.66, 20)], BLK, .02, .5)
        s.fill([(2.86, .56), (3.02, .60), (2.98, .50), (2.88, .47)], (.03, .03, .033), .5); s.line([(1.6, .42), (2.78, .47)], (0, 0, 0), .03, None, .22)
    for q, dy in doors: s.line([(q, float(b(q)) + .015), (q - .02, float(b(q)) - .3), (q, clad + .02 + dy)], INK, .010)
    s.line([(max(ax[0] + .44, pl[0]) if not sp else 1.52, clad + .02), (doors[1][0], clad + .02)], INK, .010)
    for q in ((pl[1] + .17, pl[2] + .24) if not sp else (1.80,)): y = float(b(q)) - (.155 if not sp else .10); s.fill([(q - .19, y - .014), (q - .02, y - .014), (q - .02, y + .014), (q - .19, y + .014)], (.80, .80, .80)); s.line([(q - .19, y - .017), (q - .02, y - .017)], (0, 0, 0), .010, None, .7)
    s.ell(ax[0] + (.05 if not sp else .30), float(b(.8)) - .14, .075, .075, (.93, .93, .93)); s.line([(ax[0] + (.05 if not sp else .30) + .078 * math.cos(t), float(b(.8)) - .14 + .078 * math.sin(t)) for t in np.linspace(0, 6.3, 30)], INK, .006)                      # the filler cap
    for a in ax: lip = wr + (.125 if suv else .070); arc = lambda q, e=.35: [(a + q * math.cos(t), wr + q * math.sin(t)) for t in np.linspace(-e, math.pi + e, 40)]; suv and s.fill(arc(lip), (.085, .085, .09), .5); s.fill(arc(wr + .066), (.02, .02, .022), .5); not suv and s.line(arc(wr + .074), (0, 0, 0), .02, None, .25)
    y = float(b(.05)); s.fill([(0, y - .02), (.20, y - .035), (.15, y - .24 + .10 * sp), (0, y - .26 + .10 * sp)], BLK, .5); s.fill([(0, y - .035), (.185, y - .05), (.14, y - .225 + .10 * sp), (0, y - .24 + .10 * sp)], (.40, .02, .025), .5)
    x = L - (.36 if not sp else .52); y1, y2 = float(b(x)), float(b(L - .12)); h = .13 - .03 * sp; s.fill([(x - .02, y1 - .045), (L, y2 - .06), (L, y2 - .08 - h), (x + .05, y1 - .06 - h)], BLK, .5); s.fill([(x + .015, y1 - .06), (L, y2 - .075), (L, y2 - .07 - h), (x + .07, y1 - .05 - h)], (.58, .62, .66), .5)
    s.line([(L - .42, float(b(L - .42)) - .02), (L - .40, clad)], INK, .008); s.line([(.42, float(b(.42)) - .2), (.36, clad)], INK, .008); s.fill([(ax[1] - .56, .60), (ax[1] - .48, .605), (ax[1] - .50, .575), (ax[1] - .55, .572)], (.85, .45, .08), .5)
    # ---------------- from above: x to the front, z to the right
    s.at('t', 0, L, -W / 2, W / 2); sym = lambda x0, x1, z0, z1, n=10, bow=0: [(x + bow * math.sin((x - x0) / (x1 - x0) * math.pi), -(z0 + (z1 - z0) * (x - x0) / (x1 - x0))) for x in np.linspace(x0, x1, n)] + [(x, z0 + (z1 - z0) * (x - x0) / (x1 - x0)) for x in np.linspace(x1, x0, n)]
    if not sp:
        rf = c0['roof']; ws = [q for q in rf if q[0] <= a1 + .06][-1][0]; wt = [q for q in rf if q[0] < ws - .3][-1][0]; q = sym(wt - .03, ws - .02, W * .345, W * .435); s.line(q, BLK, .05, .5, close=True); s.fill(q, (.09, .10, .115), 0); s.fill([(ws - .06, -W * .44), (ws + .05, -W * .44), (ws + .05, W * .44), (ws - .06, W * .44)], (.04, .04, .043), .5)
        [s.line([(ws - .03, z), (ws - .09, z + .62)], (.02, .02, .02), .022, .5) for z in (-.68, -.02)]; x0, x1 = (a0 + .03, rf[3][0] - .02) if k != 'saloon' else c0.get('rw', (.70, 1.32)); q = sym(x0, x1, W * .385, W * .345); s.line(q, BLK, .05, .5, close=True); s.fill(q, (.08, .09, .10), 0); [s.line([(x0 + (x1 - x0) * t, -W * .33), (x0 + (x1 - x0) * t, W * .33)], (.02, .02, .02), .004, None, .8) for t in np.linspace(.2, .9, 7)]
        if suv: q = sym(rf[3][0] + .20, wt - .20, W * .30, W * .30); s.fill(q, (.05, .055, .06), .5); s.line([(1.55, -W * .30), (1.55, W * .30)], (.10, .10, .10), .02)
        [s.line([(rf[3][0] + .05, z), (wt - .05, z)], (0, 0, 0), .016, None, .5) for z in (-W * .365, W * .365)]; hb = ws + .10
        if nm == 'saloon': s.line([(.64, -W * .40), (.18, -W * .38)], INK, .010); s.line([(.64, W * .40), (.18, W * .38)], INK, .010); s.line([(.64, -W * .40), (.64, W * .40)], INK, .012)
    else:
        q = [(1.30, -.60), (1.36, -.66), (2.45, -.70), (2.62, -.66), (2.72, -.40), (2.74, 0), (2.72, .40), (2.62, .66), (2.45, .70), (1.36, .66), (1.30, .60)]; s.line(q, BLK, .075, .5, close=True); s.fill(q, (.01, .01, .01), 0); hb = 2.88                                       # nothing over the seats but sky
        for z in (-.38, .38): s.soft([(.55, z), (1.22, z)], (0, 0, 0), .16, .16)
        [s.line([(.42 + i * .10, -.42), (.42 + i * .10, .42)], (.03, .03, .032), .035, .5) for i in range(4)]; s.line([(.36, -W * .36), (1.20, -W * .38)], INK, .010); s.line([(.36, W * .36), (1.20, W * .38)], INK, .010); [s.fill([(3.02, z * .30 - .10), (3.22, z * .27 - .08), (3.22, z * .27 + .08), (3.02, z * .30 + .10)], BLK, .5) for z in (-1, 1)]
    s.line([(hb, -W * .41), (L - .30, -W * .37), (L - .16, -W * .20), (L - .16, W * .20), (L - .30, W * .37), (hb, W * .41)], INK, .011); [s.soft([(hb + .15, z * W * .27), (L - .42, z * W * .21)], (0, 0, 0), .05, .13) for z in (-1, 1)]
    # ---------------- nose and tail, seen face on: z across
    for e in 'fr':
        front = e == 'f'; s.at(e, -W / 2, W / 2, 0, YT); B = float(b(L - .3) if front else b(.2)); H_ = W / 2; box = lambda z0, z1, y0, y1, col, m=None: s.fill([(z0, y0), (z1, y0), (z1, y1), (z0, y1)], col, m); two = lambda p, col, m=None: [s.fill([(z * g, y) for z, y in p], col, m) for g in (-1, 1)]; ln = lambda p, w=.010, col=INK, m=None: [s.line([(z * g, y) for z, y in p], col, w, m) for g in (-1, 1)]
        lo_ = clad + (.02 if not sp else -.02 if front else .16)
        if front:
            box(-H_, H_, 0, lo_, (.07, .07, .075), .5)
            if sp:
                two([(.10, .30), (.44, .30), (.40, .17), (.12, .17)], (.02, .02, .022), .5); two([(.50, .34), (.86, .40), (.84, .24), (.54, .20)], (.02, .02, .022), .5); two([(.52, B - .17), (H_ * .97, B - .09), (H_ * .97, B - .175), (.56, B - .235)], BLK, .5); two([(.55, B - .18), (H_ * .95, B - .105), (H_ * .95, B - .165), (.58, B - .222)], (.60, .64, .68), .5); box(-.26, .26, .345, .455, (.92, .92, .90), .5); s.text(0, .372, .085, PLATE[nm], (.05, .05, .055))
            else:
                g0, g1 = B - .27, B - .10; s.fill([(-.50, g1), (.50, g1), (.44, g0), (-.44, g0)], (.025, .025, .028), .5); [s.line([(-.47, g1 - .025 - i * .034), (.47, g1 - .025 - i * .034)], (.20, .20, .21), .007) for i in range(5)]; s.line([(-.50, g1), (-.44, g0), (.44, g0), (.50, g1)], CHR, .012, .5, close=True); s.ell(0, B - .185, .052, .052, (.50, .52, .54), .5); s.ell(0, B - .185, .036, .036, (.16, .17, .18), .5)
                two([(.53, B - .13), (H_ * .985, B - .075), (H_ * .985, B - .20), (.57, B - .25)], BLK, .5); two([(.56, B - .142), (H_ * .965, B - .092), (H_ * .965, B - .187), (.60, B - .232)], (.58, .62, .66), .5); [s.ell(g * z, B - .165, .042, .042, (.90, .93, .96), .5) for g in (-1, 1) for z in (.66, .77)]
                s.fill([(-.56, lo_ + .13), (.56, lo_ + .13), (.50, lo_ - .02), (-.50, lo_ - .02)], (.025, .025, .028), .5); [s.line([(-.52, lo_ + .10 - i * .035), (.52, lo_ + .10 - i * .035)], (.15, .15, .155), .008) for i in range(3)]; two([(.63, lo_ + .13), (.83, lo_ + .15), (.82, lo_ + .02), (.66, lo_ + .01)], (.03, .03, .034), .5); [s.ell(g * .74, lo_ + .08, .038, .038, (.62, .64, .66), .5) for g in (-1, 1)]
                fc = c0.get('face')
                if fc == 'ev': s.fill([(-.535, g1 + .02), (.535, g1 + .02), (.50, g0 - .02), (-.50, g0 - .02)], (1, 1, 1), 1); s.line([(-H_ * .9, B - .085), (H_ * .9, B - .085)], (.10, .105, .115), .030, .5); s.line([(-H_ * .88, B - .085), (H_ * .88, B - .085)], (.72, .78, .84), .010, .5)
                if fc == 'ev' and k == 'suv': two([(.56, lo_ + .005), (H_ * 1.02, lo_ + .005), (H_ * 1.02, B - .215), (.56, B - .262)], (1, 1, 1), 1); two([(.66, lo_ + .015), (H_ * .94, lo_ + .03), (H_ * .94, lo_ + .055), (.68, lo_ + .04)], (.5, .52, .55), .5)
                if fc == 'retro':
                    two([(.44, B - .02), (H_ * 1.02, B - .02), (H_ * 1.02, B - .36), (.44, B - .36)], (1, 1, 1), 1); s.fill([(-.43, g1 + .02), (.43, g1 + .02), (.47, (g0 + g1) / 2), (.40, g0 - .03), (-.40, g0 - .03), (-.47, (g0 + g1) / 2)], CHR, .5); s.fill([(-.40, g1), (.40, g1), (.44, (g0 + g1) / 2), (.37, g0 - .01), (-.37, g0 - .01), (-.44, (g0 + g1) / 2)], (.03, .03, .033), .5); [s.line([(-.42, g1 - .03 - i * .032), (.42, g1 - .03 - i * .032)], CHR, .009, .5) for i in range(5)]; [(s.ell(g * .555, B - .175, .115, .105, CHR, .5), s.ell(g * .555, B - .175, .098, .088, (.88, .90, .92), .5), s.ell(g * .555, B - .32, .035, .032, (.85, .45, .08), .5)) for g in (-1, 1)]; box(-H_, H_, lo_ - .03, lo_ + .065, CHR, .5); box(-H_, H_, lo_ + .066, lo_ + .072, (.2, .2, .2), .5)
                pd = .10 if fc == 'ev' and k == 'suv' else 0; box(-.26, .26, lo_ + .15 - pd, lo_ + .26 - pd, (.92, .92, .90), .5) if fc != 'retro' else box(-.26, .26, lo_ - .10, lo_ + .005, (.02, .02, .02), .5); s.text(0, lo_ + (.177 - pd if fc != 'retro' else -.080), .085, PLATE[nm], (.05, .05, .055) if fc != 'retro' else (.75, .75, .72))
        else:
            if k in ('hatch', 'suv'):
                y0, y1 = B + .035, float(r(.42)) - .105; q = [(-W * .385, y0), (W * .385, y0), (W * .345, y1), (-W * .345, y1)]; s.line(q, BLK, .06, .5, close=True); s.fill(q, (.08, .09, .10), 0); [s.line([(-W * .35, y0 + (y1 - y0) * t), (W * .35, y0 + (y1 - y0) * t)], (.02, .02, .02), .004, None, .8) for t in np.linspace(.2, .85, 7)]; s.line([(0, y0 + .02), (.40, y0 + .05)], (.02, .02, .02), .025, .5)
            box(-H_, H_, 0, lo_ + (.10 if not sp else .03), (.07, .07, .075), .5); s.line([(-.60, lo_ - .03), (.60, lo_ - .03)], (.17, .17, .18), .02)
            if sp:
                box(-H_, H_, B - .235, B - .115, BLK, .5); box(-H_ * .97, H_ * .97, B - .20, B - .15, (.42, .02, .025), .5); [(s.ell(g * z, .415, .056, .050, CHR, .5), s.ell(g * z, .415, .042, .037, (.01, .01, .01), .5)) for g in (-1, 1) for z in (.42, .55)]; box(-.26, .26, .525, .63, (.93, .74, .10), .5); s.text(0, .550, .085, PLATE[nm], (.05, .05, .055)); [s.line([(z, .34), (z, .47)], (.16, .16, .17), .022, .5) for z in (-.24, -.08, .08, .24)]
            else:
                tl = [(W * .315, B - .035), (H_, B - .01), (H_, B - .26), (W * .35, B - .225)] if k != 'suv' else [(W * .33, B - .03), (H_, B - .005), (H_, B - .20), (W * .33, B - .165)]; two(tl, BLK, .5); cx = sum(p[0] for p in tl) / 4; cy = sum(p[1] for p in tl) / 4; two([(cx + (z - cx) * .90, cy + (y - cy) * .87) for z, y in tl], (.40, .02, .025), .5); two([(W * .37, B - .10), (W * .47, B - .09), (W * .47, B - .125), (W * .37, B - .13)], (.72, .70, .68), .5)
                suv and box(-W * .33, W * .33, B - .115, B - .080, (.36, .02, .025), .5); not suv and s.line([(-W * .30, B - .065), (W * .30, B - .065)], CHR, .014, .5); box(-.27, .27, B - .295, B - .175, (.05, .05, .052), .5); box(-.26, .26, B - .29, B - .18, (.93, .74, .10), .5); s.text(0, B - .263, .085, PLATE[nm], (.05, .05, .055))
                ln([(W * .385, B + .02 if k == 'saloon' else B), (W * .37, B - .27), (W * .30, lo_ + .19)]); s.line([(-W * .30, lo_ + .19), (W * .30, lo_ + .19)], INK, .010); two([(.56, lo_ - .06), (.70, lo_ - .06), (.70, lo_ - .015), (.56, lo_ - .015)], CHR if k != 'hatch' else (.2, .2, .2), .5); two([(.60, lo_ + .09), (.80, lo_ + .10), (.80, lo_ + .07), (.60, lo_ + .06)], (.40, .02, .025), .5)
    # ---------------- a road wheel, and flat swatches
    s.at('wheel', -1, 1, -1, 1); s.fill([(-1, -1), (1, -1), (1, 1), (-1, 1)], (.05, .05, .054), .5); s.ell(0, 0, .985, .985, (.075, .075, .08), .5); [s.line([(q * math.cos(t), q * math.sin(t)) for t in np.linspace(0, 6.3, 60)], (.12, .12, .125), .012) for q in (.93, .84)]; rim = .77 if not suv else .74; s.ell(0, 0, rim, rim, (.36, .37, .39), .5); s.ell(0, 0, rim * .955, rim * .955, (.03, .03, .033), .5); s.ell(0, 0, .46, .46, (.17, .17, .18), .5); s.ell(0, 0, .40, .40, (.10, .10, .11), .5)
    n = dict(hatch=5, saloon=10, suv=6, sport=5)[k]
    for i in range(n):
        t = i / n * 6.2832
        for d in ((-.10, .10) if sp else (0,)):
            w = dict(hatch=.21, saloon=.095, suv=.20, sport=.085)[k]; p, q = (.12 * math.cos(t), .12 * math.sin(t)), (rim * .97 * math.cos(t + d), rim * .97 * math.sin(t + d)); s.line([p, q], (.40, .41, .43), w, .5, cap=0); s.line([p, q], (.68, .70, .72), w * .62, .5, cap=0)
        s.ell(.15 * math.cos(t + .3), .15 * math.sin(t + .3), .022, .022, (.12, .12, .12), .5)
    s.line([(rim * .975 * math.cos(t), rim * .975 * math.sin(t)) for t in np.linspace(0, 6.3, 70)], (.70, .72, .74), .035, .5); s.ell(0, 0, .19, .19, (.55, .57, .59), .5); s.ell(0, 0, .10, .10, (.20, .21, .22), .5); sp and s.fill([(.52, .30), (.66, .20), (.72, -.05), (.60, -.02)], (.75, .10, .06), .5)
    s.at('gl', 0, 1, 0, 1); s.fill([(0, 0), (1, 0), (1, 1), (0, 1)], (.09, .10, .115), 0); s.at('white', 0, 1, 0, 1); s.fill([(0, 0), (1, 0), (1, 1), (0, 1)], (1, 1, 1), .5); return s.arr(s.c), s.arr(s.m)[..., 0]
UVR = lambda k: (R[k][0] / AW, (R[k][1] + R[k][3]) / AH, (R[k][0] + R[k][2]) / AW, R[k][1] / AH)
WC = ((UVR('white')[0] + UVR('white')[2]) / 2, (UVR('white')[1] + UVR('white')[3]) / 2)
def V(u, a, b_): a, b_ = np.clip(a, .003, .997), np.clip(b_, .003, .997); return np.stack([u[0] + (u[2] - u[0]) * a, u[1] + (u[3] - u[1]) * b_], 1)
def build(k, lo=False):
    nm = k; c, b, r, half0, low = CS.curves(k); k = c.get('as', k); L, W, ax = c['L'], c['W'], c['ax']; sp = k == 'sport'; us, ut, uf, ur = (UVR(q) for q in 'stfr'); kit.WC = WC; body, wheel, inn, glass, drv = kit.M('body'), kit.M('wheel'), kit.M('in'), kit.M('glass'), kit.M('drv')
    bump = lambda x, w=.50: sum(math.exp(-((x - a) / w) ** 2) for a in ax); half = (lambda x: half0(x) * (.955 + .05 * bump(x))) if sp else (lambda x: half0(x) * (.985 + .018 * bump(x, .42)))
    X = np.unique(np.concatenate([np.linspace(0, L, 74), [.03, .08, L - .03, L - .10], [a + d for a in ax for d in np.linspace(-c['r'] - .06, c['r'] + .06, 15)], [q[0] for q in c['roof']]])); X = X[np.concatenate([[True], np.diff(X) > .010])]
    if lo: X = np.unique(np.concatenate([np.linspace(0, L, 15), [.06, L - .08], [a + d for a in ax for d in np.linspace(-c['r'] - .06, c['r'] + .06, 7)], [q[0] for q in c['roof'][1:-1]]])); X = X[np.concatenate([[True], np.diff(X) > .035])]
    def ring(x):
        w, y0, yb, yr = half(x), low(x), float(b(x)), float(r(x)); g = max(0, yr - yb); rel = min(1, g / .4); q = [(y0, w * .975), (y0 + (yb - y0) * .16, w * .992), (y0 + (yb - y0) * .34, w * 1.0), (y0 + (yb - y0) * .58, w * 1.0), (y0 + (yb - y0) * .80, w * .994), (yb - .045, w * .982), (yb + .004, w * (.958 - .02 * (1 - rel)))]
        if sp: f = .052 * bump(x, .46); q[-2:] = [(yb - .05, w * .978), (yb + .004 + f * .5, w * .93)]; q += [(yb + .012 + f, w * .86), (yb + .016 + f, w * .80), (yb + .020 + f * .55, w * .70), (yb + .026 + f * .1, w * .58), (yb + .034, w * .38), (yb + .040, w * .19), (yb + .042, 0)]
        elif g > .02: t = .175 * rel; q += [(yb + g * .30, w * (.952 - t * .28)), (yb + g * .62, w * (.95 - t * .62)), (yr - .07 * rel - .01, w * (.945 - t)), (yr - .030, w * (.905 - t)), (yr - .010, w * (.83 - t)), (yr - .001, w * .45), (yr + .005, w * .2), (yr + .006, 0)]
        else: q += [(yb + .012, w * .90), (yb + .018, w * .84), (yb + .024, w * .72), (yb + .030, w * .58), (yb + .036, w * .38), (yb + .039, w * .30), (yb + .041, w * .16), (yb + .042, 0)]
        return q if not lo else [q[i] for i in ((0, 2, 5, 6, 7, 9, 11, 14) if len(q) > 14 else (0, 2, 5, 6, 8, 10, 12, 14))[:8]] if len(q) >= 15 else q[::2] + [q[-1]]
    A = np.array([[(x - L / 2, y, z) for y, z in ring(x)] for x in X]); n = len(A); full = np.concatenate([A, (A * [1, 1, -1])[:, ::-1][:, 1:]], 1); K = full.shape[1]; P = full.reshape(-1, 3); a = (np.arange(n - 1)[:, None] * K + np.arange(K - 1)).ravel(); I = np.concatenate([np.stack([a, a + K, a + K + 1], 1), np.stack([a, a + K + 1, a + 1], 1)])
    fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); mid = P[I].mean(1)
    if (fn[:, 1] * (np.abs(mid[:, 2]) < .3)).sum() < 0: I = I[:, ::-1]; fn = -fn
    N = np.zeros_like(P); [np.add.at(N, I[:, q], fn) for q in range(3)]; N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; u = fn / (np.linalg.norm(fn, axis=1)[:, None] + 1e-9); k0 = dict(part=SKIN, tint=1, rough=.26, spec=.05)
    front = (u[:, 0] > .55) & (mid[:, 0] > L / 2 - .5); rear = (u[:, 0] < -.55) & (mid[:, 0] < -L / 2 + .6); sd = ~front & ~rear & (np.abs(u[:, 2]) > .50); tp = ~front & ~rear & ~sd
    for sel, uv, fu in ((sd, us, lambda p: ((p[:, 0] + L / 2) / L, p[:, 1] / YT)), (tp, ut, lambda p: ((p[:, 0] + L / 2) / L, .5 + p[:, 2] / W)), (front, uf, lambda p: (.5 - p[:, 2] / W, p[:, 1] / YT)), (rear, ur, lambda p: (.5 + p[:, 2] / W, p[:, 1] / YT))):
        t = I[sel]; q, inv = np.unique(t, return_inverse=True); len(t) and body.add(P[q], N[q], V(uv, *fu(P[q])), (1, 1, 1), inv.reshape(-1, 3), **k0)
    for e in (0, -1):                                                       # close the two ends
        q = full[e]; p = np.vstack([q, q.mean(0)]); uv, sg = (ur, 1) if e == 0 else (uf, -1); t = [[i, (i + 1) % K, K] for i in range(K)]; f = np.cross(p[t[2][1]] - p[t[2][0]], p[t[2][2]] - p[t[2][0]]); t = t if f[0] * (-1 if e == 0 else 1) > 0 else [x[::-1] for x in t]; body.add(p, (-1 if e == 0 else 1, 0, 0), V(uv, .5 + sg * p[:, 2] / W, p[:, 1] / YT), (1, 1, 1), t, **k0)
    nb = len(np.concatenate(body.I)); D = (.012, .012, .013)                                    # the shell ends here: what follows is never glass
    body.quad([(-L / 2 + .32, c['sill'] + .03, W / 2 - .22), (-L / 2 + .32, c['sill'] + .03, -W / 2 + .22), (L / 2 - .36, c['sill'] + .03, -W / 2 + .22), (L / 2 - .36, c['sill'] + .03, W / 2 - .22)], D)
    for s_ in (-1, 1): zz = s_ * (W / 2 - .29); q = [(-L / 2 + .30, c['sill'] + .04, zz), (L / 2 - .34, c['sill'] + .04, zz), (L / 2 - .34, .58, zz), (-L / 2 + .30, .64, zz)]; body.quad(q if s_ > 0 else q[::-1], D, rough=1., spec=0)
    for a_ in ax:
        for g in (-1, 1): x_ = a_ + g * (c['r'] + .058); xx = x_ - L / 2; zw = half(x_) * .93; yl = low(x_) + .02; q = [(xx, yl, zw), (xx, yl, -zw), (xx, .60, -zw), (xx, .60, zw)]; body.quad(q if g < 0 else q[::-1], D, rough=1., spec=0)
    p = (c['pil'][2] + .30) if not sp else 2.52; x = p - L / 2; y = float(b(p)) + .05
    if lo: [body.box(x - .05, x + .05, y, y + .10, *sorted((s_ * W / 2 * .94, s_ * (W / 2 * .94 + .19))), (.03, .03, .032)) for s_ in (-1, 1)]
    if c.get('bed'):
        x0_, x1_ = c['bed']; X0_, X1_ = x0_ - L / 2, x1_ - L / 2; yb_ = float(b(1.)) + .045; w_ = W / 2 - .17; kb = dict(rough=.75)
        body.quad([(X0_, yb_ + .004, w_), (X1_, yb_ + .004, w_), (X1_, yb_ + .004, -w_), (X0_, yb_ + .004, -w_)], (.022, .022, .024), **kb); [body.box(X0_ + i * (X1_ - X0_) / 4 - .012, X0_ + i * (X1_ - X0_) / 4 + .012, yb_, yb_ + .022, -w_, w_, (.05, .05, .052), 'fblrt', **kb) for i in range(1, 4)]
        for s_ in (-1, 1): body.box(X0_ - .06, X1_, yb_ - .03, yb_ + .075, *sorted((s_ * w_, s_ * (w_ + .10))), (.03, .03, .032), 'fblrt', rough=.5)
        for s_ in (-1, 1): body.cyl((X1_ + .02, yb_, s_ * (w_ - .02)), (X1_ - .10, yb_ + .44, s_ * (w_ - .10)), .035, .035, (.55, .56, .58), 9, rough=.2, spec=.3)
        body.cyl((X1_ - .10, yb_ + .44, -(w_ - .10)), (X1_ - .10, yb_ + .44, w_ - .10), .035, .035, (.55, .56, .58), 9, rough=.2, spec=.3)
    if c.get('sign'):
        tz = float(r(2.02)) + .005; x_ = 2.02 - L / 2; body.box(x_ - .07, x_ + .07, tz, tz + .15, -.24, .24, (.03, .03, .03), 'fblrt'); [body.quad([(x_ + g * .072, tz + .025, -.21 * g), (x_ + g * .072, tz + .025, .21 * g), (x_ + g * .072, tz + .125, .21 * g), (x_ + g * .072, tz + .125, -.21 * g)][::-1], (1., .52, .08), part=GLOW, ao=1 / 255.) for g in (1, -1)]
    for s_ in (() if lo else (-1, 1)):                                                      # door mirrors
        z = s_ * W / 2 * .945; body.box(x - .02, x + .03, y, y + .03, min(z - s_ * .03, z + s_ * .07), max(z - s_ * .03, z + s_ * .07), (.03, .03, .032)); z0, z1 = z + s_ * .05, z + s_ * .20; o = np.array([x, y + .045, (z0 + z1) / 2]); g = 10
        for i in range(4):                                                  # a rounded pod
            for j in range(g): pp = []; [pp.append(o + [-.035 + .11 * math.sin(e1 * math.pi / 8), .052 * math.cos(e1 * math.pi / 8) * math.sin(e2 * 6.2832 / g), .078 * math.cos(e1 * math.pi / 8) * math.cos(e2 * 6.2832 / g)]) for e1, e2 in ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))]; nn = (np.array(pp) - o) * [1 / .11, 1 / .052, 1 / .078]; nn /= np.linalg.norm(nn, axis=1)[:, None]; cr = np.cross(pp[1] - pp[0], pp[2] - pp[0]); T_ = [[0, 1, 2], [0, 2, 3]]; body.add(pp, nn, None, (1, 1, 1), T_ if cr @ (np.mean(pp, 0) - o) > 0 else [q[::-1] for q in T_], tint=1, rough=.26, spec=.05)
        body.quad([tuple(o + [-.036, .047 * a1, .072 * b1]) for a1, b1 in ((-1, -1), (-1, 1), (1, 1), (1, -1))], (.10, .12, .15), rough=.05, spec=.08)
    # lamps that light: 1 head, 2 tail, 3 brake and tail, kept in the ao byte so the shader can tell them apart
    Bf, Br = float(b(L - .3)), float(b(.2)); front_x = lambda y: max((x - L / 2 for x in X if float(b(x)) >= y), default=0)
    def lens(code, p, col): p = np.array(p, float); body.quad(p, col, part=GLOW, ao=code / 255.)
    fx = lambda z, x: x
    def onskin(z, y, fr):
        """x of the shell at this height and distance from the middle, just proud of it"""
        d = [(abs(q[2] - abs(z)) + abs(q[1] - y) * 1.0, q[0]) for q in A[(n * 3 // 4 if fr else 0):(n if fr else n // 4)].reshape(-1, 3)]; return min(d)[1] + (.012 if fr else -.012)
    def strip(code, pts, h, fr, col):
        """a lit band along the shell through (z, y) points"""
        for g in (-1, 1):
            for (za, ya), (zb, yb_) in zip(pts, pts[1:]):
                q = [(onskin(za, ya, fr), ya - h / 2, g * za), (onskin(zb, yb_, fr), yb_ - h / 2, g * zb), (onskin(zb, yb_, fr), yb_ + h / 2, g * zb), (onskin(za, ya, fr), ya + h / 2, g * za)]; nn = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); lens(code, q if (nn[0] > 0) == fr else q[::-1], col)
    hw = W / 2
    if sp: strip(1, [(.60, Bf - .205), (.72, Bf - .18), (.84, Bf - .155)], .028, True, (1., .95, .86)); strip(3, [(z, Br - .175) for z in np.linspace(0, hw * .93, 9)], .026, False, (1., .035, .02))
    else:
        if c.get('face') == 'retro':
            for g in (-1, 1): cc = [(onskin(.555 + .08 * math.cos(t), Bf - .175 + .075 * math.sin(t), True), Bf - .175 + .075 * math.sin(t), g * (.555 + .08 * math.cos(t))) for t in np.arange(12) / 12 * 6.2832]; cc = cc if np.cross(np.subtract(cc[3], cc[0]), np.subtract(cc[6], cc[0]))[0] > 0 else cc[::-1]; body.add(cc, (1, 0, 0), None, (1., .93, .80), [[0, i, i + 1] for i in range(1, 11)], part=GLOW, ao=1 / 255.)
        else:
            wf = W / 1.84
            for z in (.66 * wf, .77 * wf): strip(1, [(z - .036, Bf - .165), (z + .036, Bf - .165)], .066, True, (1., .95, .86))
            strip(2, [(.60 * wf, Bf - .235), (.75 * wf, Bf - .215), (hw * .94, Bf - .19)], .012, True, (.80, .88, 1.))
            c.get('face') == 'ev' and strip(2, [(z, Bf - .085) for z in np.linspace(0, hw * .86, 6)], .010, True, (.80, .88, 1.))
        zz = np.linspace(W * .345, hw * .955, 5); y_ = Br - (.10 if k != 'suv' else .075); strip(3, [(z, y_ + .004 * i) for i, z in enumerate(zz)], .038, False, (1., .035, .02)); strip(3, [(W * .37, y_ - .065), (hw * .93, y_ - .06)], .022, False, (1., .035, .02)); k == 'suv' and strip(3, [(z, Br - .097) for z in np.linspace(0, W * .33, 5)], .018, False, (1., .035, .02))
        q = a_x = c['roof'][3][0]; ty = float(r(.24 if k != 'saloon' else 1.42)); tx = (.20 if k != 'saloon' else c.get('hb', 1.36)) - L / 2
        if k != 'saloon': lens(4, [(tx - .10, ty - .15 + .05, .16), (tx - .10, ty - .15 + .05, -.16), (tx - .09, ty - .15 + .075, -.16), (tx - .09, ty - .15 + .075, .16)][::-1], (1., .03, .02))
    if lo:
        for a_ in ax:
            for g in (-1, 1):
                sg = 12; z1 = g * (W / 2 - .03); t_ = [i / sg * 6.2832 for i in range(sg)]; u4 = UVR('wheel'); Rw = c['r']; body.cyl((a_ - L / 2, Rw, z1 - g * .2), (a_ - L / 2, Rw, z1), Rw, Rw, (.024, .024, .026), sg, rough=.88); p_ = [(a_ - L / 2 + Rw * math.cos(t), Rw + Rw * math.sin(t), z1) for t in t_]; tr = [[0, i, i + 1] for i in range(1, sg - 1)]; tr = tr if g > 0 else [q[::-1] for q in tr]; body.add(p_, (0, 0, g), [((u4[0] + u4[2]) / 2 + math.cos(t) * .98 * (u4[2] - u4[0]) / 2, (u4[1] + u4[3]) / 2 + math.sin(t) * .98 * (u4[3] - u4[1]) / 2) for t in t_], (1, 1, 1), tr, part=TEX, rough=.32, spec=.25)
        return body
    # ---------------- inside: x forward, z to the right, and the wheel's on the right because this is Clydebank
    a0, a1 = c['cab']; cab0, cab1 = (a0 + .10 - L / 2, a1 - .05 - L / 2) if not sp else (1.30 - L / 2, 2.76 - L / 2); fl = .30 if k != 'suv' else .46; fl = .23 if sp else fl; CL = (.045, .046, .050); LE = (.26, .115, .045) if sp else (.075, .078, .085) if k != 'saloon' else (.16, .135, .10); AO = .75 if sp else .55; wz = W / 2 - .17; bt = float(b(a1 - .6)) - .02
    inn.quad([(cab0, fl, wz), (cab1, fl, wz), (cab1, fl, -wz), (cab0, fl, -wz)], (.02, .02, .021), ao=.4, rough=1.)
    for s_ in (-1, 1): q = [(cab0, fl, s_ * wz), (cab1, fl, s_ * wz), (cab1, bt, s_ * (wz + .02)), (cab0, bt, s_ * (wz + .02))]; inn.quad(q[::-1] if s_ > 0 else q, CL if not sp else LE, ao=.45, rough=.9); sp and inn.box(cab0, cab1 - .1, bt - .06, bt, s_ * wz - .05, s_ * wz + .05, (.02, .02, .021), 'fblrt', rough=.6)
    q = [(cab0, fl, -wz), (cab0, fl, wz), (cab0, bt, wz), (cab0, bt, -wz)]; inn.quad(q[::-1], CL, ao=.4, rough=.9)
    def rbox(m, x0, x1, y0, y1, z0, z1, col, e=.045, tilt=0, o=(0, 0), **kw):
        """a cushion: a box with its edges taken off, leaned back about (x, y)"""
        B_ = np.array([(x0, x1), (y0, y1), (z0, z1)]); C_ = B_.mean(1); H2 = (B_[:, 1] - B_[:, 0]) / 2; pts, ns, tr = [], [], []; cc = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; ct, st = math.cos(tilt), math.sin(tilt); rot = lambda v, w_=True: np.array([(v[0] - o[0] * w_) * ct - (v[1] - o[1] * w_) * st + o[0] * w_, (v[0] - o[0] * w_) * st + (v[1] - o[1] * w_) * ct + o[1] * w_, v[2]])
        g = 5; sph = lambda i, j: np.array([math.cos(i) * math.cos(j), math.sin(i), math.cos(i) * math.sin(j)])
        th = [(-math.pi / 2 + math.pi * i / (2 * g - 1)) for i in range(2 * g)]; ph = [2 * math.pi * j / 16 for j in range(17)]
        for i, t1 in enumerate(th):
            for t2 in ph: d = sph(t1, t2); v = C_ + np.sign(np.round(d, 6)) * np.maximum(H2 - e, 0) * [1, 1, 1] + d * np.minimum(e, H2); v = np.where(np.abs(np.round(d, 6)) == 0, C_ + d * e, v) if False else v; pts.append(rot(v)); ns.append(rot(d, False))
        for i in range(2 * g - 1):
            for j in range(16): q_ = i * 17 + j; tr += [[q_, q_ + 17, q_ + 18], [q_, q_ + 18, q_ + 1]]
        m.add(pts, ns, None, col, tr, **kw)
    sx = (a1 - {'hatch': 1.08, 'saloon': 1.20, 'suv': 1.12}[k] if not sp else 1.60) - L / 2; sy = fl + (.16 if not sp else .11)
    for s_ in (-1, 1):
        z = s_ * .37; rbox(inn, sx - .02, sx + .48, sy - .08, sy + .06, z - .25, z + .25, LE, ao=AO, rough=.75); rbox(inn, sx - .09, sx + .05, sy + .02, sy + .60, z - .25, z + .25, LE, .05, .26, (sx, sy), ao=AO, rough=.75); rbox(inn, sx - .05, sx + .05, sy + .66, sy + .85, z - .13, z + .13, LE, .04, .22, (sx, sy), ao=AO, rough=.75)
    if not sp: bx = sx - .86; rbox(inn, bx, bx + .46, sy - .08, sy + .06, -.62, .62, LE, ao=AO, rough=.8); rbox(inn, bx - .08, bx + .05, sy + .02, sy + .52, -.62, .62, LE, .05, .28, (bx, sy), ao=AO, rough=.8); [rbox(inn, bx - .04, bx + .03, sy + .56, sy + .70, z - .11, z + .11, LE, .03, .25, (bx, sy), ao=AO, rough=.8) for z in (-.40, .40)]
    dx = (a1 - .42 if not sp else 2.42) - L / 2; dy = bt + (.02 if not sp else .0); inn.box(dx, cab1 + .12, dy - .30, dy, -wz, wz, CL, 'lt', ao=.7, rough=.8); inn.box(dx + .01, cab1, dy, dy + .065, .37 - .17, .37 + .17, (.03, .03, .032), 'lrtfb', ao=.8)
    lens(5, [(dx + .004, dy + .008, .37 + .13), (dx + .004, dy + .008, .37 - .13), (dx + .004, dy + .055, .37 - .13), (dx + .004, dy + .055, .37 + .13)], (.45, .75, 1.)); lens(5, [(dx - .006, dy - .13, .11), (dx - .006, dy - .13, -.11), (dx - .006, dy - .01, -.11), (dx - .006, dy - .01, .11)], (.16, .34, .62)); inn.box(sx + .5, dx, fl, fl + .20, -.09, .09, CL, 'lrtfb', ao=.5)
    hub = np.array([dx - .16, dy - .035, .37]); tl_ = .42; uu, vv = np.array([math.sin(tl_), math.cos(tl_), 0]), np.array([0, 0, 1.]); ringp = lambda t, q=.172: hub + uu * q * math.cos(t) + vv * q * math.sin(t); [inn.cyl(ringp(i * .3927), ringp((i + 1) * .3927), .015, .015, (.02, .02, .021), 7, rough=.5) for i in range(16)]; [inn.cyl(hub, ringp(t), .014, .012, (.05, .05, .052), 6) for t in (1.57, -1.57, 3.14)]; inn.cyl(hub - np.array([.02, 0, 0]), hub + np.array([.14, -.05, 0]), .045, .03, (.03, .03, .032), 10, True)
    # somebody at the wheel, for the cars that go about by themselves
    jk, sk, hr = {'hatch': (.05, .07, .12), 'saloon': (.06, .06, .065), 'suv': (.14, .045, .04)}.get(k, (.05, .09, .07)), (.42, .26, .19), (.05, .032, .022); rbox(drv, sx - .02, sx + .19, sy + .03, sy + .58, .37 - .21, .37 + .21, jk, .09, .20, (sx, sy), ao=AO, rough=.9); rbox(drv, sx - .10, sx + .10, sy + .60, sy + .85, .37 - .08, .37 + .08, sk, .08, .05, (sx, sy + .6), ao=AO, rough=.7); rbox(drv, sx - .125, sx + .06, sy + .70, sy + .875, .37 - .09, .37 + .09, hr, .08, .05, (sx, sy + .6), ao=AO, rough=.9)
    for g in (-1, 1): a_ = np.array([sx - .02, sy + .50, .37 + g * .21]); e_ = np.array([sx + .20, sy + .24, .37 + g * .24]); h_ = ringp(g * 1.2); drv.cyl(a_, e_, .055, .045, jk, 8, rough=.9); drv.cyl(e_, h_, .045, .032, jk, 8, rough=.9); drv.cyl(h_ - uu * .03, h_ + uu * .05, .038, .034, sk, 7, True, rough=.7)
    rbox(drv, sx + .10, sx + .50, sy - .02, sy + .12, .37 - .17, .37 + .17, (.03, .035, .05), .06, ao=AO * .8, rough=.9)
    if sp:                                                                  # hoops behind the heads, and a windscreen to hide behind
        for z in (-.37, .37): p_ = [(sx - .20, float(b(1.4)) + .0, z - .17), (sx - .20, float(b(1.4)) + .20, z - .15), (sx - .20, float(b(1.4)) + .26, z - .08), (sx - .20, float(b(1.4)) + .26, z + .08), (sx - .20, float(b(1.4)) + .20, z + .15), (sx - .20, float(b(1.4)) + .0, z + .17)]; [body.cyl(np.array(q0), np.array(q1), .020, .020, (.55, .56, .58), 9, rough=.18, spec=.35) for q0, q1 in zip(p_, p_[1:])]
        m_ = 13; bo = lambda t: np.array([2.80 - .20 * abs(t) ** 2.2 - L / 2, float(b(2.78)) + .030 - .035 * abs(t) ** 2, t * .765]); to = lambda t: np.array([2.36 - .10 * abs(t) ** 2.2 - L / 2, float(b(2.78)) + .400 - .035 * abs(t) ** 2, t * .635]); T = np.linspace(-1, 1, m_); gp = [f(t) for t in T for f in (bo, to)]; gn = []
        for t in T: d = np.cross(to(t) - bo(t), bo(min(1, t + .05)) - bo(max(-1, t - .05))); d = d / np.linalg.norm(d); d = d if d[0] > 0 else -d; gn += [d, d]
        gi = []
        for i in range(m_ - 1): q = i * 2; gi += [[q, q + 2, q + 3], [q, q + 3, q + 1]]
        g0 = np.array(gp); f = np.cross(g0[gi[0][1]] - g0[gi[0][0]], g0[gi[0][2]] - g0[gi[0][0]]); gi = gi if f @ gn[0] > 0 else [q[::-1] for q in gi]; ug = UVR('gl'); glass.add(gp, gn, np.tile(((ug[0] + ug[2]) / 2, (ug[1] + ug[3]) / 2), (len(gp), 1)), (1, 1, 1), gi, part=SKIN, rough=.05, spec=.06)
        for f_, w_ in ((to, .020), (bo, .014)): [body.cyl(f_(t0), f_(t1), w_, w_, (.03, .03, .032), 7, rough=.3) for t0, t1 in zip(T, T[1:])]
        [body.cyl(bo(t), to(t), .024, .020, (.03, .03, .032), 8, rough=.3) for t in (-1, 1)]
    # ---------------- the road wheel, axle along z, face at +z
    Rw = c['r']; tw = .235 if sp else .205; sg = 28; u4 = UVR('wheel'); T_ = np.arange(sg) / sg * 6.2832; prof = [(-tw, Rw * .90), (-tw + .02, Rw * .975), (-tw + .05, Rw), (-.05, Rw), (-.022, Rw * .975), (-.004, Rw * .92)]
    for (z0, q0), (z1, q1) in zip(prof, prof[1:]): nn = np.array([-(q1 - q0), z1 - z0]); nn = nn / np.linalg.norm(nn); p = [(q * math.cos(t), q * math.sin(t), z) for t in np.append(T_, 0) for z, q in ((z0, q0), (z1, q1))]; ns = [(nn[1] * math.cos(t), nn[1] * math.sin(t), nn[0]) for t in np.append(T_, 0) for _ in (0, 1)]; t = []; [t.extend([[i * 2, i * 2 + 2, i * 2 + 3], [i * 2, i * 2 + 3, i * 2 + 1]]) for i in range(sg)]; wheel.add(p, ns, None, (.024, .024, .026), t, rough=.88)
    face = [(Rw * .92, -.004), (Rw * .76, -.012), (Rw * .70, -.034), (Rw * .20, -.012), (0, -.004)]
    for (q0, z0), (q1, z1) in zip(face, face[1:]): p = [(q * math.cos(t), q * math.sin(t), z) for t in np.append(T_, 0) for q, z in ((q0, z0), (q1, z1))]; p = np.array(p); uv = np.stack([(u4[0] + u4[2]) / 2 + p[:, 0] / Rw * .98 * (u4[2] - u4[0]) / 2, (u4[1] + u4[3]) / 2 + p[:, 1] / Rw * .98 * (u4[3] - u4[1]) / 2], 1); t = []; [t.extend([[i * 2, i * 2 + 2, i * 2 + 3], [i * 2, i * 2 + 3, i * 2 + 1]]) for i in range(sg)]; f = np.cross(p[t[0][1]] - p[t[0][0]], p[t[0][2]] - p[t[0][0]]); f = f if np.linalg.norm(f) > 1e-9 else np.cross(p[t[1][1]] - p[t[1][0]], p[t[1][2]] - p[t[1][0]]); t = t if f[2] > 0 else [x[::-1] for x in t]; wheel.add(p, (0, 0, 1), uv, (1, 1, 1), t, part=TEX, rough=.32, spec=.25)
    p = [(Rw * .9 * math.cos(t), Rw * .9 * math.sin(t), -tw) for t in T_]; wheel.add(p, (0, 0, -1), None, (.012, .012, .013), [[0, i + 1, i] for i in range(1, sg - 1)], rough=1.)
    return dict(body=body, wheel=wheel, drv=drv, **{'in': inn}, **({'glass': glass} if sp else {})), dict(L=L, W=W, ax=[a - L / 2 for a in ax], r=Rw, shell=nb * 3, track=W / 2 - .03, seat=[sx + .10, sy + .06, .37], hub=hub.tolist(), sill=c['sill'], bonnet=float(b(L - .3)), boot=float(b(.2)), top=max(q[1] for q in c['roof']) if not sp else float(b(2.78)) + .40)
def write(k):
    M, meta = build(k); M['lo'] = build(k, True); im, a = draw(k); buf = bytearray(); H = {}
    for n, m in M.items():
        P, N, T, C, Q, Lx, I = m.arr(); I = np.asarray(I, int); c = len(P); v = np.zeros(c, dtype=[('p', '<f4', 3), ('n', 'i1', 4), ('t', '<u2', 2), ('c', 'u1', 4), ('q', 'u1', 4), ('l', '<f4', 2)]); tw = lambda q: np.stack([-q[:, 2], q[:, 1], q[:, 0]], 1); v['p'] = tw(P) * S; v['n'][:, :3] = np.round(tw(N) * 127); v['t'] = np.round(np.clip(T, 0, 1) * 65535); v['c'] = np.round(np.sqrt(np.clip(C, 0, 1)) * 255); v['c'][:, 3] = np.round(C[:, 3] * 255); v['q'] = np.round(np.clip(Q, 0, 1) * 255); v['q'][:, 2] = np.round(Q[:, 2] * 16); v['l'] = Lx
        while len(buf) % 4: buf.append(0)
        o = len(buf); buf += v.tobytes(); b_ = len(buf); buf += I.astype('<u2').tobytes(); H[n] = [o, c, b_, int(I.size), 0]
    img = {}
    for n, x, q in (('rgb', im, 90), ('a', a, 88)): e = cv2.imencode('.webp', x, [cv2.IMWRITE_WEBP_QUALITY, q])[1].tobytes(); img[n] = [len(buf), len(e)]; buf += e
    sc = lambda q: [round(-q[2] * S, 4), round(q[1] * S, 4), round(q[0] * S, 4)]; meta = {**{n: round(v * S, 4) if isinstance(v, float) else v for n, v in meta.items() if n not in ('seat', 'hub', 'ax')}, 'ax': [round(v * S, 4) for v in meta['ax']], 'seat': sc(meta['seat']), 'hub': sc(meta['hub'])}
    h = json.dumps(dict(m=H, img=img, meta=meta), separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); z = gzip.compress(np.uint32([len(h)]).tobytes() + h + bytes(buf), 9); open(OUT + f'v_{k}.bin', 'wb').write(z); cv2.imwrite(f'/tmp/skin_{k}.png', im); cv2.imwrite(f'/tmp/skin_{k}_a.png', a); print(k, len(z) // 1024, 'KB', {n: q[3] // 3 for n, q in H.items()}, meta)
for k in (sys.argv[1:] or ('hatch', 'saloon', 'suv', 'sport', 'city', 'classic', 'estate', 'cross', 'pickup', 'camper', 'van', 'taxi', 'gt')): write(k)
