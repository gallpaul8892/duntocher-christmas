# ================================================= Second Avenue, looked at in street pictures (exec'd after cbpaul13.py)
def rec14_(c): return c.R[0]
def corner_(f, H, lo, QU=(.50, .46, .37)):
    """long and short stones up the corners of a front"""
    F = f[0]; L = F.W
    for u0, sg in ((0, 1), (L, -1)):
        for i in range(int(H / .36)): w = .5 if i % 2 else .3; v = lo + .3 + i * .36; v + .34 < lo + H and F.box('ashlar', min(u0, u0 + sg * w), max(u0, u0 + sg * w), v, v + .33, 0, .035, QU, .3, 'flrtu', dens=6)
def l_hope(c):
    """Hope Community Church: a big plain church in brown brick, the cross wing's gable to the avenue with one tall pointed window, lancets along the nave over a lower row of small windows"""
    y = min(q[2] for q in c.b['seg']); c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); BR, DK, ST, RF = (.245, .150, .090), (.075, .070, .065), (.36, .31, .24), (.080, .078, .080)
    def block(a0, a1, t0, t1, H): f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', BR, dens=(7, 6, 6, 6), y=y); [q.zone(0, 0, q.W, lo + .5, 'brick', tuple(.8 * v for v in BR)) for q in f]; return f, lo
    f, lo = block(-14.8, 23.1, -6.0, 5.5, 9.0); F, Rr, B, Lf = f
    for q in (F, B):
        n = 5
        for i in range(n): u = 15.0 + i * 4.75 if q is F else q.W - 15.0 - i * 4.75; perp_(c, q, u, lo + 3.9, 1.5, 4.3, 2, ST, .72, .2); window(c, q, u - .95, lo + 1.5, 1.9, .9, 'win2', 'kit', UP)
        q.box('plain', 13.2, q.W, lo + 3.0, lo + 3.16, 0, .12, DK, .3, 'flrtu', dens=5)
    fin(f); pitched(c, f, lo + 9.0, 2.7, 'slate', RF, .3, 's', vcol=BR)
    f, lo = block(-14.8, -1.7, -14.4, 12.0, 10.4); F, Rr, B, Lf = f
    for q in (F, B): perp_(c, q, q.W / 2 - 1.55, lo + 1.7, 3.1, 8.0, 4, ST, .80, .28)
    for q in (Rr, Lf): [perp_(c, q, q.W * p - .7, lo + 3.9, 1.4, 4.3, 2, ST, .72, .2) for p in (.1, .9)]
    fin(f); pitched(c, f, lo + 10.4, 3.3, 'slate', RF, .3, 't', vcol=BR)
    f, lo = block(-23.1, -14.8, -8.8, 6.0, 3.6); slabdoor(c, f[0], f[0].W * .5 - .9, lo + .5, 1.8, 2.4, (.05, .055, .06), 2, .25, 1); window(c, f[0], .8, lo + 1.5, 1.2, .9, 'win2', 'kit', UP); steps(c, f[0], f[0].W * .5 - 1.2, lo + .45, 2.4, 3, .35); fin(f); flat(c, f, lo + 3.5, .2, DK)
    f, lo = block(10.0, 15.6, 5.5, 14.4, 3.6); [window(c, q, q.W * .5 - .6, lo + 1.4, 1.2, 1.1, 'win2', 'kit', UP) for q in (f[0], f[1], f[3])]; fin(f); flat(c, f, lo + 3.5, .2, DK); return c
def l_mans(c):
    """a pair of houses under a tall brown tiled mansard, the upper windows let into the slope, a shared wooden porch"""
    a0, a1, t0, t1 = rec14_(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); C2 = (V((.47, .40, .33), r, .04), V((.66, .65, .62), r, .02)); TL = V((.150, .070, .048), r, .08); H = 2.75; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', C2[0], dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = C2[0]; F.zone(L / 2, 0, L, lo + H, 'harl', C2[1]); Rr.zone(0, 0, Rr.W, lo + H, 'harl', C2[1]); B.zone(0, 0, L / 2, lo + H, 'harl', C2[1]); [q.zone(0, 0, q.W, lo + .3, 'plain', (.2, .19, .18)) for q in f]
    [window(c, F, L * p - .75, lo + .95, 1.5, 1.35, 'win2', 'live', UP, C2[i]) for i, p in enumerate((.20, .78))]; [window(c, B, L * p - .8, lo + .95, 1.6, 1.3, 'win3', 'kit', UP, C2[1 - i]) for i, p in enumerate((.25, .75))]; [window(c, q, q.W * .5 - .45, lo + 1.1, .9, 1.0, 'win1', 'bath', UP) for q in (Rr, Lf)]
    slabdoor(c, F, L / 2 - 1.5, lo + .12, 1.2, 2.1, (.20, .045, .045), 1, .1, 1); door(c, F, L / 2 + .45, lo + .12, .95, 2.05, UP, 3); F.box('trim', L / 2 - 1.9, L / 2 + 1.8, lo + 2.4, lo + 2.55, 0, 1.0, (.07, .065, .06), .3, 'flrtu', dens=6); fin(f)
    e = y + KH + H * S; hh_ = 2.55; o, ins = .38, .85; P = lambda a, t, v: (lambda p: np.array([p[0], e + v * S, p[1]]))(c.pt(a, t)); Q0 = [(a0 - o, t1 + o), (a1 + o, t1 + o), (a1 + o, t0 - o), (a0 - o, t0 - o)]; Q1 = [(a0 + ins, t1 - ins), (a1 - ins, t1 - ins), (a1 - ins, t0 + ins), (a0 + ins, t0 + ins)]
    for i in range(4): j = (i + 1) % 4; z = [P(*Q0[i], -.12), P(*Q0[j], -.12), P(*Q1[j], hh_), P(*Q1[i], hh_)]; W.poly('tile', up_(z), TL, dirt=.5, dens=7, two=True); W.poly('trim', [P(*Q0[i], -.3), P(*Q0[j], -.3), P(*Q0[j], -.1), P(*Q0[i], -.1)], UP, dens=5, two=True)
    hip8(c, [c.pt(*q) for q in Q1], e + hh_ * S, 1.45, tuple(.8 * v for v in TL), .12, 'tile', (.06, .05, .045))
    for G, t in ((F, t1), (B, t0)):
        for p, w, h in ((.13, .62, 1.0), (.19, .62, 1.0), (.36, 1.15, 1.15), (.62, 1.25, 1.15), (.81, .62, 1.0), (.87, .62, 1.0)):
            u = L * p; d = .02; K = Frame(W, G.P(u - w / 2 - .12, 0, d)[[0, 2]], G.P(u + w / 2 + .12, 0, d)[[0, 2]], G.P(0, 0, 0)[1], lo + H + 2.25, 'trim', (.07, .05, .045), .3, 6); K.lo = lo; K.holes.append((-.1, -.1, K.W + .1, lo + H + .62)); k_ = c.me, c.nb; c.me = Polygon(); c.nb = Polygon(); window(c, K, .12, lo + H + .78, w, h, 'win1', 'bed', UP); c.me, c.nb = k_; K.finish(); G.box('trim', u - w / 2 - .14, u + w / 2 + .14, lo + H + 2.02, lo + H + 2.14, -1.0, d + .05, (.07, .05, .045), .2, 'flrtu', dens=5)
    chimney(c, F, L / 2, -(t1 - t0) * .5, lo + H + hh_ + .9, 1.2, 1.3, .7, 'brick', (.20, .09, .06), 4, along=True); return c
def l_band(c):
    """flats above Second Avenue: red brick, a band of pale render between the floors and another under the eaves, roughcast sides, tall red chimneys"""
    a0, a1, t0, t1 = bbox(c); t0 = t1 - min(t1 - t0, 12.2); r = c.r; c.b = dict(c.b, rc=None); c.open = lambda *a, **k: True; y = min(q[2] for q in c.b['seg']); RB, CR, DS, RF = V((.245, .082, .055), r, .05), V((.48, .425, .36), r, .04), V((.33, .285, .23), r, .05), V((.075, .068, .064), r, .08); H = 6.9; f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', DS, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = RB; [q.zone(0, 0, q.W, lo + .35, 'plain', (.2, .19, .18)) for q in f]
    F.zone(0, lo + .35, L, lo + H, 'brick', RB); [F.zone(.5, lo + a, L - .5, lo + b, 'harl', CR) for a, b in ((3.0, 3.95), (6.25, 6.9))]; c.wall = RB
    for p, w in ((.16, 1.9), (.36, 1.0), (.64, 1.0), (.84, 1.9)): [window(c, F, L * p - w / 2, lo + v, w, 1.55, 'win3' if w > 1.5 else 'win1', k, UP, RB) for v, k in ((1.15, 'live'), (4.3, 'bed'))]
    door(c, F, L * .5 - .55, lo + .15, 1.1, 2.15, (.05, .06, .07), 4); F.box('trim', L * .5 - 1.1, L * .5 + 1.1, lo + 2.5, lo + 2.64, 0, .8, UP, .3, 'flrtu', dens=6); window(c, F, L * .5 - .4, lo + 4.2, .8, 1.6, 'win1', 'stair', UP, RB)
    [window(c, B, L * p - .7, lo + v, 1.4, 1.3, 'win2', 'kit', UP, DS) for p in (.15, .38, .62, .85) for v in (1.15, 4.3)]; [window(c, q, q.W * .5 - .45, lo + v, .9, 1.3, 'win1', 'bath', UP, DS) for q in (Rr, Lf) for v in (1.3, 4.4)]; fin(f); D_ = t1 - t0; roof(c, F, D_, lo + H, D_ * .30, .3, .1, 'slate', RF, vcol=(.1, .05, .04), fasc=True); gutter(c, F, 0, L, lo + H - .05, .3); [chimney(c, F, L * p, -D_ * .5, lo + H + D_ * .30 - .8, 2.0, 1.5, .7, 'brick', (.27, .075, .048), 4, along=False) for p in (.04, .96)]; return c
def l_arch(n_=2, BR=(.37, .185, .090), up=3.3):
    """newer flats: brick below and pale render above, a brick bay in the middle with its own gable, an arched window with a rail and double doors up a few steps"""
    def g(c):
        a0, a1, t0, t1 = rec14_(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); CR, RF, QU = V((.60, .565, .50), r, .03), (.050, .046, .044), (.47, .42, .33); H = 2.75 * n_ + .35; B_ = V(BR, r, .04); f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', CR, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; L = F.W; D_ = t1 - t0; c.wall = CR; [q.zone(0, 0, q.W, lo + up, 'brick', B_) for q in f]; corner_(f, H, lo, QU); m = [L / 2] if L < 26 else [L * .26, L * .74]
        [F.zone(x - 1.9, 0, x + 1.9, lo + H, 'brick', B_) for x in m]; vs = [1.0 + 2.75 * i for i in range(n_)]
        for v in vs:
            cl = B_ if v < up - 1 else CR
            for x in m: [window(c, F, x + s_ * e - w / 2, lo + v, w, 1.25, 'win3' if w > 1.5 else 'win1', k, UP, cl) for s_ in (-1, 1) for e, w, k in ((6.9 if L < 26 else 6.4, 1.9, 'live'), (4.4, .9, 'bath'), (2.85, 1.3, 'bed'))]
            [window(c, B, L * p - .7, lo + v, 1.4, 1.2, 'win2', 'kit', UP, cl) for p in np.linspace(.08, .92, max(4, int(L / 3.4)))]; [window(c, q, q.W * p - .5, lo + v, 1.0, 1.2, 'win1', 'bed', UP, cl) for q in (Rr, Lf) for p in (.3, .7)]
        for x in m:
            slabdoor(c, F, x - 1.05, lo + .35, 2.1, 2.3, (.62, .62, .60), 2, .2, 1); steps(c, F, x - 1.2, lo + .3, 2.4, 3, .33, (.30, .29, .27)); [F.box('ashlar', x + s_ * 1.35 - .2, x + s_ * 1.35 + .2, lo, lo + 2.8, 0, .08, QU, .3, 'flrt', dens=6) for s_ in (-1, 1)]; v0 = lo + H - 2.35; F.holes.append((x - 1.25, v0, x + 1.25, v0 + 2.1)); ring = [(x + 1.25 * math.cos(t), v0 + .85 + 1.25 * math.sin(t)) for t in np.linspace(0, math.pi, 13)]; z = [(x - 1.25, v0), (x + 1.25, v0)] + ring; W.poly('plain', [F.P(a, b, -.16) for a, b in z], (.085, .10, .115), dens=6, two=True)
            for (a, b), (a2, b2) in zip(ring, ring[1:]): W.poly('brick', [F.P(a, b, .0), F.P(a2, b2, .0), F.P(a2, v0 + 2.12, .0), F.P(a, v0 + 2.12, .0)], B_, dens=6, two=True); W.poly('trim', [F.P(a, b, -.16), F.P(a2, b2, -.16), F.P(a2, b2, .03), F.P(a, b, .03)], UP, dens=5, two=True)
            [F.box('trim', x + e - .03, x + e + .03, v0, v0 + (2.05 if abs(e) < .1 else 1.75), -.15, -.08, UP, 0, 'flr', dens=5) for e in (-.62, 0, .62)]; F.box('trim', x - 1.25, x + 1.25, v0 + .85, v0 + .92, -.15, -.08, UP, 0, 'ftu', dens=5); [F.box('trim', x - 1.2 + i * .16, x - 1.18 + i * .16, v0 - .05, v0 + .8, .04, .06, (.05, .05, .055), 0, 'flr', dens=4, occ=False) for i in range(16)]; F.box('trim', x - 1.25, x + 1.25, v0 + .78, v0 + .83, .02, .08, (.05, .05, .055), 0, 'flrtu', dens=5)
        fin(f); roof(c, F, D_, lo + H, D_ * .27, .45, .12, 'tile', RF, hip=(D_ * .5, D_ * .5), vcol=UP, fasc=True); gutter(c, F, 0, L, lo + H - .05, .45); [gablet(c, F, x, lo + H - .25, 4.1, 1.25, 'brick', B_, RF, 3.4, 'tile', UP) for x in m]; return c
    return g
def l_comm(c):
    """the community centre by the bus stop: a long low cream hall on a red brick foot under dark tiles, a brick gable in the middle of the front"""
    a0, a1, t0, t1 = bbox(c); c.b = dict(c.b, rc=None); c.open = lambda *a, **k: True; y = min(q[2] for q in c.b['seg']); CR, RB, RF = (.60, .565, .46), (.265, .070, .050), (.058, .056, .056); H = 3.1; f, _, lo = c.box4(a0, a1, t0 + 2.3, t1 - 2.2, H, 'harl', CR, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; L = F.W; [q.zone(0, 0, q.W, lo + .95, 'brick', RB) for q in f]; c.wall = CR
    for q in (F, B): [window(c, q, L * p - .8, lo + 1.45, 1.6, .95, 'win2', 'kit', UP, CR) for p in (.07, .2, .33, .68, .81, .93)]
    for q in (Rr, Lf): [window(c, q, q.W * p - .5, lo + 1.45, 1.0, .95, 'win1', 'kit', UP, CR) for p in (.3, .7)]
    fin(f); D_ = t1 - t0 - 4.5; roof(c, F, D_, lo + H, D_ * .26, .4, .12, 'tile', RF, vcol=UP, fasc=True)
    k, _, lo = c.box4(-3.2, 3.4, t1 - 3.0, t1, 3.3, 'brick', RB, y=y); slabdoor(c, k[0], k[0].W / 2 - .9, lo + .12, 1.8, 2.25, (.62, .62, .60), 2, .2, 1); fin(k); pitched(c, k, lo + 3.3, 1.6, 'tile', RF, .35, 't', vcol=RB); return c
LANDM[696230930] = l_hope; LANDM[1160670931] = LANDM[1160670932] = l_mans; LANDM[1360178723] = l_comm
for _i in (1368102745, 1368102744, 1368102699, 1368102697): LANDM[_i] = l_band
for _i in (1160670924, 1160670925, 1160670928, 1160670929): LANDM[_i] = l_arch(2)
LANDM[1160670930] = l_arch(3, (.245, .082, .058), 6.1)
for _i in (1357620020, 1357620019, 1357620018, 1357620017): LANDM[_i] = whole_(lambda c, a0, a1, t0, t1, m: two_storey(c, a0, a1, t0, t1, m, mat='harl', col=V((.62, .595, .54), c.r, .04), unit=7.2, eaves=5.0, pitch=.62, roofmat='tile', roofc=V((.045, .044, .044), c.r, .1), hip=True, chmat='brick', chcol=(.17, .07, .05), wfront=1.7, wtype=('win3', 'win2'), porchp=.12, canopyp=.5, low=('brick', V((.22, .085, .060), c.r, .06), 2.65)))
