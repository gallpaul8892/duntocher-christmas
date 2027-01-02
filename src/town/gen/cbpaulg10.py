# ================================================= the railway over Argyll Road and Whitecrook Street: red plate girders, a stone viaduct with arches between them (exec'd after cbpaulg9.py)
VIA = (97696443, 292287933); _VST, _VSD, _VCP = (.170, .132, .095), (.095, .078, .060), (.110, .096, .076)
def _vaxis():
    B = {x['id']: x for x in SP.BRIDGES}; A = [np.array(B[i]['l'].coords)[:, :2] for i in VIA]; A[1] = A[1][::-1]; e0, e1 = (A[0][0] + A[1][0]) / 2, (A[0][-1] + A[1][-1]) / 2; LL = np.linalg.norm(e1 - e0); u = (e1 - e0) / LL; return e0, u, np.array([-u[1], u[0]]), LL, B[VIA[0]]
def viaduct(s):
    e0, u, n, LL, b = _vaxis(); c = e0 + u * LL / 2
    if not s.inside(*c): return
    W = s.w; H = 3.45; Y0, Y1 = [float(np.interp(t, *zip(*deck_of(b)))) for t in (0, b['l'].length)]; Yd = lambda t: Y0 + (Y1 - Y0) * min(1., max(0., t / LL)); at = lambda t, v: e0 + u * t + n * v; gnd = lambda p: float(hgt.h1(*p)); r = random.Random(7); RED, BK_ = (.43, .035, .030), (.026, .027, .029)
    A, WC = np.array([685.9, 1944.3]), np.array([714.9, 1961.2]); ra, rw = np.array([-.226, .974]), np.array([-.256, .967]); hit = lambda a, rd, o: (lambda q: (lambda v: _hit(e0 + n * v, u, a + q * o, rd)))(np.array([rd[1], -rd[0]]))
    aw, ae, ww, we = hit(A, ra, -5.6), hit(A, ra, 5.5), hit(WC, rw, -3.75), hit(WC, rw, 3.75); par = lambda f, d: (lambda v: f(v) + d); P0 = par(aw, -1.5); W0 = lambda v: 1.2
    print('viaduct faces', [(k, round(float(f(-H)), 1), round(float(f(H)), 1)) for k, f in zip(('aw', 'ae', 'ww', 'we'), (aw, ae, ww, we))], 'deck', round(Y0, 2), round(Y1, 2))
    quad = lambda m, z, col, up=None, **k: (lambda v: W.poly(m, v if up is None or (np.cross(np.subtract(v[1], v[0]), np.subtract(v[2], v[0]))[1] > 0) == up else v[::-1], col, **k))([tuple(map(float, x)) for x in z]); p3 = lambda t, v, y: (lambda q: (q[0], y, q[1]))(at(t, v))
    def block(f0, f1, arches=(), par_=.95, ends=(1, 1), top=True):
        """a run of stonework between two skewed faces, with arches through it; the parapet stands on it"""
        for v in (-H, H):
            sg = np.sign(v); t0, t1 = f0(v), f1(v); cuts = sorted({t0, t1, *np.arange(math.ceil(t0 / 2) * 2, t1, 2), *[x for tc, w, h in arches for x in tc + w / 2 * np.cos(np.linspace(0, math.pi, 17))]}); cuts = [t for t in cuts if t0 <= t <= t1]
            out = lambda t, y, d=0.: (lambda q: (float(q[0]), float(y), float(q[1])))(at(t, v + sg * d)); base = lambda t: gnd(at(t, v + sg * .3)) - .5
            def crown(t):
                for tc, w, h in arches:
                    if abs(t - tc) < w / 2 - 1e-4: return gnd(at(tc, v)) + h * (.34 + .66 * math.sqrt(max(0, 1 - ((t - tc) / (w / 2)) ** 2)))
                    if abs(abs(t - tc) - w / 2) <= 1e-4: return gnd(at(tc, v)) + h * .34
                return None
            def face(t, t2, y0, y1, y2, y3, d, m='rubble2', col=_VST, **k):
                z = [out(t, y0, d), out(t2, y1, d), out(t2, y2, d), out(t, y3, d)]; nn = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); W.poly(m, z if (nn[0] * n[0] + nn[2] * n[1]) * sg > 0 else z[::-1], col, dirt=.85, dens=6, **k)
            for t, t2 in zip(cuts, cuts[1:]):
                if t2 - t < 1e-3: continue
                m_ = (t + t2) / 2; op = any(abs(m_ - tc) < w / 2 for tc, w, h in arches); a, b_ = (crown(t) or base(t), crown(t2) or base(t2)) if op else (base(t), base(t2)); h0, h1 = Yd(t) + par_ * S, Yd(t2) + par_ * S; face(t, t2, a, b_, h1, h0, 0.)
                z = [out(t, Yd(t) - .1, -.42), out(t2, Yd(t2) - .1, -.42), out(t2, h1, -.42), out(t, h0, -.42)]; W.poly('rubble2', z, _VSD, dirt=.8, dens=5, two=True)
                for yy, d0, d1 in ((.14, .08, -.5),): quad('plain', [out(t, h0 + yy, d0), out(t2, h1 + yy, d0), out(t2, h1 + yy, d1), out(t, h0 + yy, d1)], _VCP, True, dirt=.8, dens=5); face(t, t2, h0 - .05, h1 - .05, h1 + yy, h0 + yy, d0, 'plain', _VCP); face(t, t2, Yd(t) - .34, Yd(t2) - .34, Yd(t2) - .16, Yd(t) - .16, .07, 'plain', _VCP); quad('plain', [out(t, Yd(t) - .16, .07), out(t2, Yd(t2) - .16, .07), out(t2, Yd(t2) - .16, 0), out(t, Yd(t) - .16, 0)], _VCP, True, dens=4)
            for tc, w, h in arches:                                              # the ring of cut stones round each arch
                g0 = gnd(at(tc, v)); th = np.linspace(0, math.pi, 20); I_ = [(tc + w / 2 * math.cos(x), g0 + h * (.34 + .66 * math.sin(x))) for x in th]; O_ = [(tc + (w / 2 + .42) * math.cos(x), g0 + h * .34 + (h * .66 + .42) * math.sin(x)) for x in th]
                for i in range(19):
                    k = .88 + .24 * ((i * 7) % 5) / 4; z = [out(*I_[i], .05), out(*I_[i + 1], .05), out(*O_[i + 1], .05), out(*O_[i], .05)]; nn = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); W.poly('plain', z if (nn[0] * n[0] + nn[2] * n[1]) * sg > 0 else z[::-1], tuple(x * k for x in (.165, .140, .108)), dirt=.9, dens=7)
        for tc, w, h in arches:                                                 # the vault
            g0, g1 = gnd(at(tc, -H)), gnd(at(tc, H)); th = np.linspace(0, math.pi, 20); P_ = lambda x, v: p3(tc + w / 2 * math.cos(x), v, (g0 if v < 0 else g1) + h * (.34 + .66 * math.sin(x)))
            for i in range(19):
                for v0, v1 in ((-H, 0.), (0., H)): W.poly('brick', [P_(th[i], -H), P_(th[i + 1], -H), P_(th[i + 1], H), P_(th[i], H)] if 0 else [tuple(np.array(P_(th[i], -H)) + (np.array(P_(th[i], H)) - np.array(P_(th[i], -H))) * (v0 + H) / (2 * H)), tuple(np.array(P_(th[i + 1], -H)) + (np.array(P_(th[i + 1], H)) - np.array(P_(th[i + 1], -H))) * (v0 + H) / (2 * H)), tuple(np.array(P_(th[i + 1], -H)) + (np.array(P_(th[i + 1], H)) - np.array(P_(th[i + 1], -H))) * (v1 + H) / (2 * H)), tuple(np.array(P_(th[i], -H)) + (np.array(P_(th[i], H)) - np.array(P_(th[i], -H))) * (v1 + H) / (2 * H))], (.085, .066, .052), dirt=.9, dens=5, two=True)
            for x in (-1, 1): t = tc + x * w / 2; W.poly('rubble2', [p3(t, -H, g0 - .6), p3(t, H, g1 - .6), p3(t, H, g1 + h * .34), p3(t, -H, g0 + h * .34)], _VSD, dirt=.9, dens=5, two=True)
        for f, on in zip((f0, f1), ends):                                        # the faces at the spans
            if not on: continue
            ya = min(gnd(at(f(-H), -H)), gnd(at(f(H), H))) - .5; W.poly('rubble2', [p3(f(-H), -H, ya), p3(f(H), H, ya), p3(f(H), H, Yd(f(H)) - .1), p3(f(-H), -H, Yd(f(-H)) - .1)], _VST, dirt=.9, dens=6, two=True); W.solids.append([list(map(float, at(f(-H), -H))), list(map(float, at(f(H), H)))])
            for v in (-H, H):
                sg = np.sign(v); t = f(v) + (.55 if f is f0 else -.55); q = at(t, v); y_ = Yd(t) + (par_ + .30) * S; slab_(s, [q + u * a + n * d for a, d in ((-.55, .55), (.55, .55), (.55, -.55), (-.55, -.55))], gnd(at(t, v + sg * .5)) - .4, y_, _VST, 'rubble2'); slab_(s, [q + u * a + n * d for a, d in ((-.64, .64), (.64, .64), (.64, -.64), (-.64, -.64))], y_, y_ + .16, _VCP)
        if top:
            m = 6
            for i in range(m): a = [f0(v) + (f1(v) - f0(v)) * i / m for v in (-H, H)]; b_ = [f0(v) + (f1(v) - f0(v)) * (i + 1) / m for v in (-H, H)]; quad('chips', [p3(a[0], -H, Yd(a[0]) - .04), p3(b_[0], -H, Yd(b_[0]) - .04), p3(b_[1], H, Yd(b_[1]) - .04), p3(a[1], H, Yd(a[1]) - .04)], (.13, .12, .105), True, dirt=.6, dens=3)
        for v in (-H, H):                                                       # what stops you, leaving the arches open
            t = f0(v)
            for tc, w, h in sorted(arches) + [(None, 0, 0)]:
                e = f1(v) if tc is None else tc - w / 2
                if e - t > .3: W.solids.append([list(map(float, at(t, v))), list(map(float, at(e, v)))])
                t = e if tc is None else tc + w / 2
        for tc, w, h in arches: [W.solids.append([list(map(float, at(tc + x * w / 2, -H))), list(map(float, at(tc + x * w / 2, H)))]) for x in (-1, 1)]
        for v in (-H, H):
            for k in range(int((f1(v) - f0(v)) / .9)):
                if r.random() < .45: t = r.uniform(f0(v) + .4, f1(v) - .4); q = at(t, v + np.sign(v) * r.uniform(-.3, .2)); s.bush.append((r.randrange(2), float(q[0]), float(q[1]), r.uniform(.45, 1.0), float(Yd(t) + par_ * S - r.uniform(.1, .9) - s.yoff(float(q[0]), float(q[1])))))
    def span(f0, f1, TH=1.62, lat=True, gy=None):
        """a pair of red plate girders with the floor slung between them"""
        A0, A1 = [f0(v) - .3 for v in (-H, H)], [f1(v) + .3 for v in (-H, H)]; q = [(A0[0], -H), (A1[0], -H), (A1[1], H), (A0[1], H)]; quad('chips', [p3(t, v, Yd(t) - .03) for t, v in q], (.13, .12, .11), True, dirt=.6, dens=3); quad('trim', [p3(t, v, Yd(t) - TH * S + .34) for t, v in q], (.042, .046, .043), False, dirt=.6, dens=3); m = int(max(A1) - min(A0)) + 1
        for k in range(m):
            t = min(A0) + (k + .5) * (max(A1) - min(A0)) / m; v0, v1 = -H + .1, H - .1
            if max(A0) < t < min(A1): G = Frame(W, at(t, v0), at(t, v1), Yd(t) - TH * S + .02, 1, 'trim', BK_); G.box('trim', 0, G.W, .0, .46, -.10, .10, (.036, .040, .038), .6, 'fu', dens=3); W.poly('trim', [G.P(G.W, 0, -.10), G.P(0, 0, -.10), G.P(0, .46, -.10), G.P(G.W, .46, -.10)], (.036, .040, .038), dens=3)
        for i, v in enumerate((-H, H)):
            p, q_ = at(A0[i], v), at(A1[i], v); G = Frame(W, p, q_, Yd((A0[i] + A1[i]) / 2), 1, 'trim', RED, .5, 7); G = G if G.N[[0, 2]] @ (n * np.sign(v)) > 0 else Frame(W, q_, p, Yd((A0[i] + A1[i]) / 2), 1, 'trim', RED, .5, 7); L = G.W; k_ = max(4, round((L - .5) / 1.5)); x0 = .25; sw = (L - .5) / k_; back = lambda a, b_, y0, y1, d, col: W.poly('trim', [G.P(b_, y0, d), G.P(a, y0, d), G.P(a, y1, d), G.P(b_, y1, d)], col, dens=4)
            G.box('trim', 0, L, -TH, -.02, -.12, -.06, RED, .5, 'f', dens=7); back(0, L, -TH, -.02, -.12, (.05, .05, .05)); G.box('trim', 0, L, -.12, .02, -.30, .14, BK_, .5, 'ftu', dens=6); G.box('trim', 0, L, -TH, -TH + .09, -.30, .14, BK_, .5, 'ftu', dens=6); SC = (.60, .40, .03) if gy is None or v * gy < 0 else (.50, .49, .46)
            for j in range(k_ + 1): x = x0 + j * sw; G.box('trim', x - .06, x + .06, -TH + .09, -.12, -.06, .11, BK_, .5, 'flr', dens=6)
            for j in range(k_):
                a_, b_ = x0 + j * sw + .06, x0 + (j + 1) * sw - .06; W.poly('trim', [G.P(a_, -TH + .10, -.05), G.P(b_, -TH + .10, -.05), G.P(b_, -TH + .38, -.05), G.P(a_, -TH + .38, -.05)], (.018, .018, .02), dens=6); g_ = (b_ - a_) / 6
                for e in range(6): l_ = a_ + e * g_; W.poly('trim', [G.P(l_, -TH + .10, -.045), G.P(l_ + g_ * .5, -TH + .10, -.045), G.P(min(b_, l_ + g_ * .5 + .15), -TH + .38, -.045), G.P(min(b_, l_ + .15), -TH + .38, -.045)], SC, dirt=.25, dens=7)
            if lat:                                                             # the lattice along the top
                for h in (.04, .98): G.box('trim', 0, L, h, h + .09, -.10, -.02, BK_, .5, 'ftu', dens=6); back(0, L, h, h + .09, -.10, BK_)
                m = int(L / .62); g_ = L / m
                for j in range(m):
                    for a, b_ in ((j, j + 1), (j + 1, j)): W.poly('trim', [G.P(a * g_ - .035, .12, -.06), G.P(a * g_ + .035, .12, -.06), G.P(b_ * g_ + .035, .99, -.06), G.P(b_ * g_ - .035, .99, -.06)], BK_, dens=5, two=True)
                for j in range(k_ + 1): x = x0 + j * sw; G.box('trim', x - .05, x + .05, .02, 1.10, -.12, .02, BK_, .5, 'flrt', dens=6); back(x - .05, x + .05, .02, 1.1, -.12, BK_)
            else:
                TM = (.075, .070, .055)
                for j in range(k_ + 1): x = x0 + j * sw; G.box('trim', x - .06, x + .06, .02, 1.22, -.08, .04, TM, .6, 'flrt', dens=6); back(x - .06, x + .06, .02, 1.22, -.08, TM)
                for h in (.14, .62, 1.14): G.box('trim', 0, L, h, h + .09, -.13, -.08, TM, .6, 'ftu', dens=6); back(0, L, h, h + .09, -.13, TM)
    A1_ = (ae(0) + 2.2 + 2.6, 5.0, 2.72); A2_ = (A1_[0] + 7.4, 5.0, 2.60)
    block(lambda v: -3.2, W0, ends=(0, 1), par_=.6); span(W0, P0, gy=1); block(P0, aw, par_=.95); span(aw, ae, gy=1); block(ae, ww, arches=(A1_, A2_)); span(ww, we, TH=1.25, lat=False); block(we, lambda v: LL + 3.2, ends=(1, 0), par_=.6)
_bridge10 = bridge
def bridge(s, b):
    if b['id'] == VIA[0]: return viaduct(s)
    if b['id'] == VIA[1]: return None
    return _bridge10(s, b)
# the cobbled banks between the road and the stonework
def _sett():
    e0, u, n, LL, b = _vaxis(); A = np.array([685.9, 1944.3]); ra = np.array([-.226, .974]); q = np.array([ra[1], -ra[0]]); return unary_union([Polygon([A + ra * a + q * o for a, o in z]) for z in (((-17, -3.3), (9, -3.3), (9, -5.5), (-17, -7.6)), ((-12, 3.3), (9, 3.3), (9, 5.4), (-12, 6.6)))])
SETT = _sett()
_pre101 = paulpre
def paulpre(s):
    _pre101(s)
    if SETT.intersects(s.big): s.surf.append(('mono', SETT.difference(RWU()), (.150, .130, .105), -2))
