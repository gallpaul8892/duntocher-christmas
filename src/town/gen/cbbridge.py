# ================================================= bridges: deck, parapets, piers and the walls they land on. The ground beneath already runs at the lower way's level
import cbspan as SP, cbdeck; from cbdeck import deck_of, rail_y
def _joins():
    """decks that run into one another at the same level: neither may put a parapet, a pier or a second road surface across the other. {bridge: (where others are, where a bigger one is)}"""
    R_ = [b for b in SP.BRIDGES if b['k'] == 'road' and b['id'] not in cbdeck.TWIN]; o = {}
    for i, b in enumerate(R_):
        for c in R_[i + 1:]:
            if b['l'].distance(c['l']) > b['half'] + c['half'] + .5: continue
            pb, pc = (q['l'].buffer(q['half'], cap_style=2) for q in (b, c)); A = pb.intersection(pc)
            if A.area < .5: continue
            z = A.representative_point(); hb, hc = (float(np.interp(q['l'].project(z), *zip(*deck_of(q)))) for q in (b, c))
            if abs(hb - hc) > .9: continue
            big = b if b['l'].length * b['half'] >= c['l'].length * c['half'] else c
            for q, pq, r_ in ((b, pc, c), (c, pb, b)): e = o.setdefault(q['id'], [Polygon(), Polygon()]); e[0] = e[0].union(pq); e[1] = e[1].union(pq) if big is r_ else e[1]
    return o
JOIN = _joins()
def _cuts(b):
    """where the sides and the middle of a deck go in and out of the ones it joins"""
    if b['id'] not in JOIN: return set()
    from shapely import contains_xy; l = b['l']; J = JOIN[b['id']][0].buffer(.12); t = np.arange(.05, l.length - .04, .1); p = np.array([l.interpolate(v).coords[0][:2] for v in t]); q = np.array([l.interpolate(min(l.length, v + .05)).coords[0][:2] for v in t]) - np.array([l.interpolate(max(0, v - .05)).coords[0][:2] for v in t]); q /= np.linalg.norm(q, axis=1)[:, None]; n = np.stack([-q[:, 1], q[:, 0]], 1); o = set()
    for k in (0, .97 * b['half'], -.97 * b['half']): e = p + n * k; f = contains_xy(J, e[:, 0], e[:, 1]); o |= {round(float(t[i] + .05), 3) for i in np.nonzero(f[1:] != f[:-1])[0]}
    return o
def _sect(b):
    """cross-sections along the deck: distance, centre, sideways direction (mitred), height"""
    l = b['l']; pr = deck_of(b); c = np.array(l.coords)[:, :2]; cd = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); D_ = sorted({round(t, 3) for t, _ in pr} | {round(float(t), 3) for t in cd} | _cuts(b)); D_ = [t for i, t in enumerate(D_) if i == 0 or t - D_[i - 1] > .02 or i == len(D_) - 1]; dd, yy = zip(*pr); out = []
    for t in D_:
        p = np.array(l.interpolate(t).coords[0][:2]); a, e = np.array(l.interpolate(max(0, t - .05)).coords[0][:2]), np.array(l.interpolate(min(l.length, t + .05)).coords[0][:2]); u0 = (p - a) if t > .06 else (e - p); u1 = (e - p) if t < l.length - .06 else u0; u0 = u0 / (np.linalg.norm(u0) + 1e-9); u1 = u1 / (np.linalg.norm(u1) + 1e-9); m = u0 + u1; m = m / (np.linalg.norm(m) + 1e-9); k = 1 / max(.5, float(m @ u0)); out.append((t, p, np.array([-m[1], m[0]]) * k, float(np.interp(t, dd, yy))))
    return out
def _decktop(W, v, mat, col, dens=3.5):
    """a piece of deck: lit for itself, since the ground's own light map belongs to whatever lies beneath"""
    U, V_ = v[1] - v[0], v[3] - v[0]; f = np.cross(U, V_)[1] > 0; pt = W.patch(v[0], U if f else V_, V_ if f else U, dens); W.mesh(mat).add(v, Y, np.stack([v[:, 0], -v[:, 2]], 1), col, .5, pt, [[0, 1, 2], [0, 2, 3]] if f else [[0, 2, 1], [0, 3, 2]])
def _noparapet(b, q): return b['id'] == 97696462 and q[0] < 565.4 - (q[1] - 1312) * .245 and q[1] < 1320.6      # Singer station's front stands here instead
def bridge(s, b):
    if not b['l'].buffer(b['half'] + 3).intersects(s.box): return
    if b['id'] == 1201366131: return renfrew(s, b)
    if b.get('wide'): return
    if b['id'] in cbdeck.TWIN: return twindeck(s) if b['id'] == cbdeck.TWIN[0] else None
    W = s.w; Q = _sect(b); k = b['k']; foot = k == 'foot'; hw = min(b['half'], 1.0) if foot else b['half']; th = (.28 if foot else .9 if k == 'road' else 1.1) * S; CO = (.36, .35, .33); red = k == 'rail' and any(q[1] == 'road' for q in b['low']); RED = (.36, .030, .026); ST = (.13, .17, .20) if foot or k == 'rail' else (.30, .29, .27); r = random.Random(b['id']); wr = b['w']; steps = b['g'].get('highway') == 'steps'
    JA, JB = JOIN.get(b['id'], (Polygon(), Polygon())); JW = JA.buffer(.55); JA, JB = JA.buffer(.12), JB.buffer(-.05)
    low = unary_union([l.buffer(w + (.6 if kk != 'rail' else 1.3), cap_style=2) for i, kk, l, w, sd in b['low']]) if b['low'] else Polygon(); under = lambda x, z: hgt.h1(x, z)
    for (t0, p0, n0, y0), (t1, p1, n1, y1) in zip(Q, Q[1:]):
        m = (p0 + p1) / 2
        if not s.inside(*m) or t1 - t0 < .02: continue
        L = t1 - t0; P3 = lambda p, n, o, y: (p[0] + n[0] * o, y, p[1] + n[1] * o); top = lambda a, c, mat, col, dy=0.: _decktop(W, np.array([P3(p0, n0, a, y0 + dy), P3(p1, n1, a, y1 + dy), P3(p1, n1, c, y1 + dy), P3(p0, n0, c, y0 + dy)]), mat, col)
        if foot and abs(y1 - y0) > .24 * L and abs(y1 - y0) > .1:                  # too steep for a ramp: steps
            k_ = max(1, round(abs(y1 - y0) / (.17 * S)))
            for j in range(k_):
                f0, f1 = j / k_, (j + 1) / k_; a_, e_ = p0 + (p1 - p0) * f0, p0 + (p1 - p0) * f1; na, ne = n0 + (n1 - n0) * f0, n0 + (n1 - n0) * f1; h0, h1_ = y0 + (y1 - y0) * f0, y0 + (y1 - y0) * f1; hi = max(h0, h1_); lo_, ln, pl_ = (h0, na, a_) if h0 < h1_ else (h1_, ne, e_)
                _decktop(W, np.array([P3(a_, na, -hw, hi), P3(e_, ne, -hw, hi), P3(e_, ne, hw, hi), P3(a_, na, hw, hi)]), 'pave2', GCOL['pave']); v = [P3(pl_, ln, -hw, lo_), P3(pl_, ln, hw, lo_), P3(pl_, ln, hw, hi), P3(pl_, ln, -hw, hi)]; W.poly('plain', v, (.30, .29, .27), None, .5, dens=4); W.poly('plain', v[::-1], (.30, .29, .27), None, .5, dens=4)
        elif foot: top(-hw, hw, 'pave2', GCOL['pave'])
        elif k == 'road':
            if JB.contains(Point(m)): continue
            sd = b['side']; top(-wr, wr, 'road', GCOL['road'], .03)
            for g in (1, -1):
                a, c = (wr, hw) if g > 0 else (-hw, -wr)
                if not JW.is_empty and JW.contains(Point(m + (n0 + n1) / 2 * (wr + hw) / 2 * g)): top(a, c, 'road', GCOL['road'], .03); continue
                top(a, c, 'pave2', GCOL['pave'], .03 + KH); v = [P3(p0, n0, wr * g, y0 + .03), P3(p1, n1, wr * g, y1 + .03), P3(p1, n1, wr * g, y1 + .03 + KH), P3(p0, n0, wr * g, y0 + .03 + KH)]; W.poly('plain', v if g < 0 else v[::-1], (.23, .225, .215), None, .4, dens=4)
        else: top(-hw, hw, 'chips', (.13, .12, .11))
        # edge beams and the underside
        for g in (1, -1):
            v = [P3(p0, n0, hw * g, y0 - th), P3(p1, n1, hw * g, y1 - th), P3(p1, n1, hw * g, y1 + .06), P3(p0, n0, hw * g, y0 + .06)]; v = v if (np.cross(np.array(v[1]) - v[0], np.array(v[2]) - v[0]) @ np.array([n0[0] * g, 0, n0[1] * g])) > 0 else v[::-1]; W.poly('trim' if red else 'plain', v, RED if red else ST, None, .5, dens=4)
            if red and y0 - under(*p0) > 1.4:                                      # the yellow and black edge that warns high vans
                hz = max(1, round(L / .34)); fl = (np.cross(np.array(v[1]) - v[0], np.array(v[2]) - v[0]) @ np.array([n0[0] * g, 0, n0[1] * g])) > 0
                for q in range(hz):
                    f0, f1 = q / hz, (q + 1) / hz; a0, a1 = p0 + (p1 - p0) * f0, p0 + (p1 - p0) * f1; e = [P3(a0, n0, (hw + .015) * g, y0 - th), P3(a1, n0, (hw + .015) * g, y0 - th), P3(a1, n0, (hw + .015) * g, y0 - th + .17), P3(a0, n0, (hw + .015) * g, y0 - th + .17)]; e = e if (np.cross(np.array(e[1]) - e[0], np.array(e[2]) - e[0]) @ np.array([n0[0] * g, 0, n0[1] * g])) > 0 else e[::-1]; W.poly('trim', e, (.62, .42, .03) if (q + int(t0 / .34)) % 2 else (.02, .02, .022), None, .2, dens=3)
        v = [P3(p0, n0, -hw, y0 - th), P3(p1, n1, -hw, y1 - th), P3(p1, n1, hw, y1 - th), P3(p0, n0, hw, y0 - th)]; v = v if np.cross(np.array(v[1]) - v[0], np.array(v[2]) - v[0])[1] < 0 else v[::-1]; W.poly('plain', v, tuple(x * .8 for x in ST), None, .5, dens=3)
        # parapets
        for g in (1, -1):
            a, c = p0 + n0 * hw * .97 * g, p1 + n1 * hw * .97 * g; LL = np.linalg.norm(c - a)
            if LL < .05 or max(y0 - under(*a), y1 - under(*c)) < .55 * S: continue
            u = (c - a) / LL; q = (a + c) / 2
            if JA.contains(Point(q)) or _noparapet(b, q): continue
            if k == 'road' and any(o[1] == 'rail' for o in b['low']):                         # over the wires: a solid concrete parapet with a cope, brick piers at the ends
                N_ = np.array([-u[1], u[0]]); N_ = N_ if N_ @ (n0 * g) > 0 else -N_; h = 1.55 * S; t_ = .20 * S; PC = (.205, .172, .135) if b['id'] == 97696462 else (.33, .32, .295); fl = np.cross([u[0], 0, u[1]], [0, 1, 0]) @ np.array([N_[0], 0, N_[1]]) > 0; V4 = lambda o, z0, z1: [(a[0] + N_[0] * o, y0 + z0, a[1] + N_[1] * o), (c[0] + N_[0] * o, y1 + z0, c[1] + N_[1] * o), (c[0] + N_[0] * o, y1 + z1, c[1] + N_[1] * o), (a[0] + N_[0] * o, y0 + z1, a[1] + N_[1] * o)]
                q1, q0 = V4(t_, -.1, h), V4(0, 0, h); W.poly('plain', q1 if fl else q1[::-1], PC, None, .6, dens=5); W.poly('plain', q0[::-1] if fl else q0, PC, None, .6, dens=5); e0, e1 = V4(-.05, h, h + .09 * S), V4(t_ + .05, h, h + .09 * S); W.poly('plain', e1 if fl else e1[::-1], (.40, .39, .36), None, .4, dens=5); W.poly('plain', e0[::-1] if fl else e0, (.40, .39, .36), None, .4, dens=5); tp = [e0[3], e0[2], e1[2], e1[3]]; W.poly('plain', tp if np.cross(np.subtract(tp[1], tp[0]), np.subtract(tp[2], tp[0]))[1] > 0 else tp[::-1], (.40, .39, .36), None, .4, dens=5)
                hi_ = [max(Y0 - under(*(P0 + N0 * hw * .97 * g)), Y1 - under(*(P1 + N1 * hw * .97 * g))) >= .55 * S and not _noparapet(b, (P0 + P1) / 2 + N0 * hw * .97 * g) for (T0, P0, N0, Y0), (T1, P1, N1, Y1) in zip(Q, Q[1:])]; j_ = next(j for j in range(len(Q)) if Q[j][1] is p0)
                for z, y_, on in ((a, y0, j_ == 0 or not hi_[j_ - 1]), (c, y1, j_ == len(Q) - 2 or not hi_[j_ + 1])):
                    if not on or JA.buffer(.4).contains(Point(z)): continue
                    m = np.array(z) + N_ * t_ * .5; r_ = .42 * S; cr = [m + u * i * r_ + N_ * j * r_ for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; cr = cr if np.cross([*(cr[1] - cr[0]), 0], [*(cr[2] - cr[0]), 0])[2] < 0 else cr[::-1]
                    for i in range(4): p_, q_ = cr[i], cr[(i + 1) % 4]; W.poly('brick', [(p_[0], y_ - .4, p_[1]), (q_[0], y_ - .4, q_[1]), (q_[0], y_ + 1.9 * S, q_[1]), (p_[0], y_ + 1.9 * S, p_[1])], (.20, .085, .055), None, .5, dens=6, two=True)
                    W.poly('plain', [(p_[0], y_ + 1.9 * S, p_[1]) for p_ in cr], (.38, .37, .34), None, .4, dens=5, two=True)
            elif foot or k == 'road' and not b['g'].get('stone'):
                m_ = max(1, round(LL / (2.0 * S)))
                for i in range(m_): e0, e1 = a + (c - a) * i / m_, a + (c - a) * (i + 1) / m_; f0, f1 = y0 + (y1 - y0) * i / m_, y0 + (y1 - y0) * (i + 1) / m_; z = (e0 + e1) / 2; W.put('rail', (z[0], (f0 + f1) / 2 + .05, z[1]), u, LL / m_, 1.2 * S, (1, 1, 1), r.random(), sh=(f1 - f0) / (LL / m_), n=0.)
            else:
                h = 1.15 * S; v = [(a[0], y0, a[1]), (c[0], y1, c[1]), (c[0], y1 + h, c[1]), (a[0], y0 + h, a[1])]; pc = (.05, .052, .056) if red else ST; W.poly('plain', v, pc, None, .5, dens=5); W.poly('plain', v[::-1], pc, None, .5, dens=5)
    for e in (0, 1): apron(s, b, Q, e)
    # piers, kept out of the way beneath
    LN = Q[-1][0]; gap = 9.5 if foot else 13.; n = max(0, int(LN / gap)); at = [LN * (i + 1) / (n + 1) for i in range(n)]
    for t in at:
        for o in (0, 1.5, -1.5, 3, -3, 4.5, -4.5):
            z = min(max(t + o, .5), LN - .5); i = max(0, min(len(Q) - 2, next((j for j in range(len(Q) - 1) if Q[j + 1][0] >= z), 0))); f = (z - Q[i][0]) / max(1e-6, Q[i + 1][0] - Q[i][0]); p = Q[i][1] * (1 - f) + Q[i + 1][1] * f; nn = Q[i][2] / np.linalg.norm(Q[i][2]); y = Q[i][3] * (1 - f) + Q[i + 1][3] * f - th; bx = Polygon([p + nn * a * (.35 if foot else hw * .85) + np.array([nn[1], -nn[0]]) * c * .35 for a, c in ((1, 1), (1, -1), (-1, -1), (-1, 1))])
            if low.intersects(bx) or s.rp.intersects(bx) or y - under(*p) < 1.6 * S or RIVER.contains(Point(p)): continue
            if s.inside(*p):
                g = under(*p) - .3
                if foot: W.cyl('plain', (p[0], g, p[1]), (p[0], y, p[1]), .20 * S, .20 * S, CO, 10); W.solids.append([[float(p[0] + a), float(p[1] + c)] for a, c in ((-.15, -.15), (.15, -.15), (.15, .15), (-.15, .15))])
                else: c = list(bx.exterior.coords)[:-1]; c = c if not bx.exterior.is_ccw else c[::-1]; [W.poly('plain', [(e[0], g, e[1]), (q[0], g, q[1]), (q[0], y, q[1]), (e[0], y, e[1])][::k_], CO, None, .6, dens=4) for e, q in zip(c, c[1:] + c[:1]) for k_ in (1, -1)]; W.solids.append([list(map(float, q)) for q in c])
            break
    # where it lands: a wall from the lower ground up to the deck
    if not foot:
        for t, p, n, y in (Q[0], Q[-1]):
            if not s.inside(*p) or JA.contains(Point(p)): continue
            g = min(under(*(p + n * o)) for o in (-hw, 0, hw)) - .8; a, c = p - n * hw, p + n * hw; v = [(a[0], g, a[1]), (c[0], g, c[1]), (c[0], y, c[1]), (a[0], y, a[1])]; W.poly('rubble2' if r.random() < .5 else 'brick', v, (.22, .18, .135), None, .7, dens=5); W.poly('plain', v[::-1], CO, None, .7, dens=3)
def apron(s, b, Q, e):
    """where the deck meets the street: a skin over the last few steps of one and the first few of the other, so there's no lip between them"""
    W = s.w; foot = b['k'] == 'foot'; hw = min(b['half'], 1.) if foot else b['half']; wr = b['w']; l = b['l']; L = l.length; q0 = Q[0] if e == 0 else Q[-1]; q1 = Q[1] if e == 0 else Q[-2]; p = q0[1]; u = p - q1[1]; u = u / (np.linalg.norm(u) + 1e-9); n = np.array([-u[1], u[0]]); dd, yy = zip(*deck_of(b))
    if not s.inside(*p) or JOIN.get(b['id'], (Polygon(),))[0].buffer(.3).contains(Point(p)): return
    if abs(float(hgt.h1(*(p + u * 2.))) - q0[3]) > 1.2: return                    # it runs on to another bridge
    TT = [t for t in (-2.6, -1.7, -.9, -.3, 0., .5, 1.1, 1.8, 2.6) if -t < L * .45]
    def lev(o, t, up):
        x = p + u * t + n * o; g = float(hgt.h1(*x)) + up + .016
        if t <= 0: return x, max(float(np.interp(L + t if e else -t, dd, yy)) + .034 + (0 if foot else up), g)
        f = t / TT[-1]; f = f * f * (3 - 2 * f); d = q0[3] + .034 + (0 if foot else up); return x, max(d * (1 - f) + g * f, g)
    bands = [(np.linspace(-hw, hw, 4), 'pave2', 'pave', 0.)] if foot else [(np.linspace(-wr, wr, 6), 'road', 'road', 0.), (np.linspace(-hw, -wr, 3), 'pave2', 'pave', KH), (np.linspace(wr, hw, 3), 'pave2', 'pave', KH)]
    JW = JOIN.get(b['id'], (Polygon(),))[0].buffer(.55); inn = [g for g in (1, -1) if any(JW.contains(Point(p + u * t + n * g * (wr + hw) / 2)) for t in (0., 1.4))] if not JW.is_empty else []; bands = [(o, 'road', 'road', 0.) if m_ == 'pave2' and not foot and np.sign(o.mean()) in inn else (o, m_, c_, z_) for o, m_, c_, z_ in bands]
    for OO, mt, cl, up in bands:
        if OO[-1] - OO[0] < .08: continue
        for a, c in zip(OO, OO[1:]):
            for t0, t1 in zip(TT, TT[1:]):
                v = [lev(o, t, up) for o, t in ((a, t0), (a, t1), (c, t1), (c, t0))]; _decktop(W, np.array([(x[0], y, x[1]) for x, y in v]), mt, GCOL[cl])
    if not foot:
        for g in (1, -1):
            if g in inn: continue
            for t0, t1 in zip(TT, TT[1:]):
                (x0, y0), (x1, y1) = lev(wr * g, t0, 0.), lev(wr * g, t1, 0.); (_, Y0), (_, Y1) = lev(wr * g, t0, KH), lev(wr * g, t1, KH); v = [(x0[0], y0, x0[1]), (x1[0], y1, x1[1]), (x1[0], Y1, x1[1]), (x0[0], Y0, x0[1])]; [W.poly('plain', z, (.23, .225, .215), None, .4, dens=4) for z in (v, v[::-1])]
def twindeck(s):
    """the sloping bit of Dock Street over the Yoker Burn"""
    W = s.w; L = [cbdeck.twin(n) for n in range(cbdeck.TWN + 1)]; n_ = cbdeck.TWN; r = random.Random(5); th = .8 * S; ST = (.30, .29, .27)
    if not s.inside(L[4][3][0], L[4][3][2]): return
    for j, (a, c) in enumerate(zip(L, L[1:])):
        pv = j in (0, n_ - 1); dy = .03 + (KH if pv else 0)
        for i in range(len(a) - 1): _decktop(W, np.array([(q[0], q[1] + dy, q[2]) for q in (a[i], a[i + 1], c[i + 1], c[i])]), 'pave2' if pv else 'road', GCOL['pave' if pv else 'road'])
        if pv:
            k = c if j == 0 else a
            for i in range(len(k) - 1): v = [(k[i][0], k[i][1] + .03, k[i][2]), (k[i + 1][0], k[i + 1][1] + .03, k[i + 1][2]), (k[i + 1][0], k[i + 1][1] + .03 + KH, k[i + 1][2]), (k[i][0], k[i][1] + .03 + KH, k[i][2])]; [W.poly('plain', q, (.23, .225, .215), None, .4, dens=4) for q in (v, v[::-1])]
    for e in (L[0], L[-1]):
        for p, q in zip(e, e[1:]):
            v = [(p[0], p[1] - th, p[2]), (q[0], q[1] - th, q[2]), (q[0], q[1] + .06 + KH, q[2]), (p[0], p[1] + .06 + KH, p[2])]; [W.poly('plain', z, ST, None, .5, dens=4) for z in (v, v[::-1])]
            a, c = np.array([p[0], p[2]]), np.array([q[0], q[2]]); LL = float(np.linalg.norm(c - a)); W.put('rail', ((a[0] + c[0]) / 2, (p[1] + q[1]) / 2 + .1, (a[1] + c[1]) / 2), (c - a) / LL, LL, 1.2 * S, (1, 1, 1), r.random(), sh=(q[1] - p[1]) / LL, n=0.)
    for i in (0, 6): a, c = L[0][i], L[-1][i]; v = [(a[0], a[1] - 2.2, a[2]), (c[0], c[1] - 2.2, c[2]), (c[0], c[1], c[2]), (a[0], a[1], a[2])]; [W.poly('rubble2', z, (.22, .18, .135), None, .7, dens=4) for z in (v, v[::-1])]
def _twindecks():
    L = [cbdeck.twin(n) for n in range(cbdeck.TWN + 1)]; return [dict(p=[[round((u + v) / 2, 2) for u, v in zip(p, q)] for p, q in zip(a, c)], w=.95 if j in (0, cbdeck.TWN - 1) else 1.6, k='road', r=.8) for j, (a, c) in enumerate(zip(L, L[1:]))]
def deckdata():
    """for the game: decks people and cars can go over"""
    return ([] if not any(b['id'] in cbdeck.TWIN for b in SP.BRIDGES) else _twindecks()) + [dict(p=[[round(float(p[0]), 2), round(float(y), 2), round(float(p[1]), 2)] for t, p, n, y in _sect(b)], w=round(min(b['half'], 1.0) if b['k'] == 'foot' and not b.get('wide') else b['half'], 2), k=b['k'], r=round(float(b['w']), 2)) for b in SP.BRIDGES if b['k'] != 'rail' and b['id'] not in cbdeck.TWIN]
BRT = STRtree([b['l'].buffer(b['half'] + 3) for b in SP.BRIDGES])
def bridges(s): [bridge(s, SP.BRIDGES[i]) for i in BRT.query(s.box)]
