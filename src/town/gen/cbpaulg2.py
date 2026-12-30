# ================================================= the ground round the fire station bend, and along Kilbowie Road as far as Montrose Street (exec'd after cbpaulg.py)
_GL = {'S': [[(1, .82), (.8, .98), (.2, .98), (0, .82), (0, .66), (.2, .52), (.8, .48), (1, .34), (1, .18), (.8, .02), (.2, .02), (0, .18)]], 'L': [[(0, 1), (0, .02), (1, .02)]], 'O': [[(.25, 1), (.75, 1), (1, .8), (1, .2), (.75, 0), (.25, 0), (0, .2), (0, .8), (.25, 1)]], 'W': [[(0, 1), (.22, 0), (.5, .7), (.78, 0), (1, 1)]], 'A': [[(0, 0), (.5, 1), (1, 0)], [(.2, .36), (.8, .36)]], '8': [[(.25, .52), (0, .68), (0, .86), (.25, 1), (.75, 1), (1, .86), (1, .68), (.75, .52), (.25, .52), (0, .36), (0, .14), (.25, 0), (.75, 0), (1, .14), (1, .36), (.75, .52)]], '2': [[(0, .8), (.2, 1), (.8, 1), (1, .8), (1, .62), (0, .02), (1, .02)]], 'B': [[(0, 0), (0, 1), (.75, 1), (.95, .88), (.95, .66), (.75, .54), (0, .54)], [(.75, .54), (1, .4), (1, .14), (.75, 0), (0, 0)]], 'U': [[(0, 1), (0, .2), (.25, 0), (.75, 0), (1, .2), (1, 1)]]}
def roadword(s, p, t, word, h=2.0, w=.62, gap=.30, sw=.115, col=None):
    """long letters painted on the road for whoever is driving along t"""
    t = np.array(t, float) / np.linalg.norm(t); rt = np.array([-t[1], t[0]]); p = np.array(p, float); tot = len(word) * w + (len(word) - 1) * gap
    if not s.big.contains(Point(p)): return
    for i, ch in enumerate(word):
        for pl in _GL.get(ch, []):
            Q = [p + rt * (-tot / 2 + i * (w + gap) + x * w) + t * (y - .5) * h for x, y in pl]
            for a, b in zip(Q, Q[1:]): d = (b - a) / max(1e-6, np.linalg.norm(b - a)); n = np.array([-d[1], d[0]]) * sw / 2; e = d * sw * .35; paint(s, [a - e + n, b + e + n, b + e - n, a - e - n], col or WHT, .42, .015)
def lanetext(s, p, t, word, k=.5):
    """the same, set in the left-hand lane: k = how far out from the middle of the road"""
    z = side_of(p, 8)
    if z is None: return
    t = np.array(t, float); u = z[3] / np.linalg.norm(z[3]); u = u if u @ t > 0 else -u; rt = np.array([-u[1], u[0]]); hw = z[0]['w']; n = len(word); m = hw * .62; roadword(s, z[2] - rt * hw * k, u, word, 2.2, m / (n + .45 * (n - 1)), m / (n + .45 * (n - 1)) * .45, .10)
def boxhatch(s, q, col=None, st=1.5, sw=.11):
    """yellow box junction: an outline and two sets of diagonals"""
    col = col or (.52, .36, .05); g = Polygon(q)
    if not g.intersects(s.box): return
    seg = [list(zip(q, list(q[1:]) + [q[0]]))][0]; c = np.array(g.centroid.coords[0]); u = np.array(q[1], float) - q[0]; u = u / np.linalg.norm(u); v = np.array([-u[1], u[0]]); R = 40
    for dg in ((u + v) / math.sqrt(2), (u - v) / math.sqrt(2)):
        n = np.array([-dg[1], dg[0]])
        for k in range(-20, 21):
            l = LineString([c + n * k * st - dg * R, c + n * k * st + dg * R]).intersection(g)
            if not l.is_empty and l.geom_type == 'LineString' and l.length > .3: seg.append(tuple(l.coords[:]))
    for a, b in seg:
        a, b = np.array(a, float)[:2], np.array(b, float)[:2]; m = max(1, int(np.linalg.norm(b - a) / 1.6)); d = (b - a) / np.linalg.norm(b - a); n = np.array([-d[1], d[0]]) * sw / 2
        for i in range(m): p, r_ = a + (b - a) * i / m, a + (b - a) * (i + 1) / m; paint(s, [p + n, r_ + n, r_ - n, p - n], col, .45, .013)
def closegap(s, box, r=1.35, col=(.125, .121, .114)):
    """a pavement and the footpath the map draws beside it are one and the same: fill the sliver left between them"""
    if not box.intersects(s.big): return
    b = box.intersection(s.big.buffer(6)); g = unary_union([P[k].intersection(b) for k in ('ROAD', 'WALK', 'PATH')]); f = g.buffer(r).buffer(-r - .01).difference(g.buffer(-.02)).difference(P['BL'].intersection(b).buffer(.2)).intersection(s.big); [s.surf.append(('tar', q, col, 1)) for q in parts(f, 'Polygon') if q.area > .05]
FIREZ = sbox(498, 238, 632, 362)
def flagpole(s, p, h, flag=None, U=(.9, -.3)):
    if not s.inside(*p): return
    W = s.w; y = s.gy(*p); at = lambda v, a=0: (p[0] + U[0] * a * S, y + v * S, p[1] + U[1] * a * S); W.cyl('metal', at(-.1), at(h), .055 * S, .035 * S, (.62, .63, .63), 7, dens=4); W.solids.append([[p[0] + a, p[1] + b] for a, b in ((-.05, -.05), (.05, -.05), (.05, .05), (-.05, .05))])
    if flag == 'saltire':
        BL_, WH_ = (.035, .13, .46), (.60, .61, .62); hh, ww, n = 1.15, 1.8, 6; f = lambda i: .10 * math.sin(i * 1.5) * i / n; V_ = np.array([-U[1], U[0]]); q = lambda i, v, o=0.: (p[0] + (U[0] * ww * i / n + V_[0] * (f(i) + o)) * S, y + (h - .15 - hh + v * hh - .10 * i / n) * S, p[1] + (U[1] * ww * i / n + V_[1] * (f(i) + o)) * S)
        for i in range(n):
            W.poly('cloth', [q(i, 0), q(i + 1, 0), q(i + 1, 1), q(i, 1)], BL_, dens=8, two=True); a, b = i / n, (i + 1) / n
            for g in (lambda x: x, lambda x: 1 - x):
                for o in (.012, -.012): W.poly('cloth', [q(i, max(0, g(a) - .11), o), q(i + 1, max(0, g(b) - .11), o), q(i + 1, min(1, g(b) + .11), o), q(i, min(1, g(a) + .11), o)], WH_, dens=8, two=True)
FWALL = [(566.0, 275.6), (583.7, 273.5), (595.0, 270.9), (603.6, 268.3), (610.2, 264.7), (617.9, 260.6)]
def firepre(s):
    W = s.w; closegap(s, sbox(500, 240, 640, 372))
    s.surf += [('tar', Polygon(q), c, o) for q, c, o in (([(505.0, 317), (518.2, 319.3), (523.6, 324), (520.9, 348), (521.2, 354), (503.4, 354), (502.6, 338)], (.112, .108, .102), 2), ([(507.6, 304), (522.5, 305), (520.6, 319.6), (507.0, 317.6)], (.118, .113, .106), 2), ([(505, 251), (511, 249.8), (514.8, 256.4), (518.2, 261.4), (552.2, 259.2), (560.8, 259.2), (561.4, 263.2), (550, 265.1), (527, 268.4), (519.4, 270.6), (516.8, 273.4)], (.130, .125, .118), 2), ([(516.8, 273.4), (519.4, 270.5), (527, 268.3), (550, 265.0), (561.4, 263.4), (562, 267.4), (550, 269.4), (527, 274.6), (518.4, 279)], (.125, .121, .114), 1))]
    s.clear += [Polygon([(505, 317), (523, 320), (521, 354), (503, 354)]), Polygon([(507.6, 304), (522.5, 305), (520.6, 319.6), (507.0, 317.6)]), Polygon([(511, 249), (520, 248.6), (552.6, 254), (561, 259), (561.4, 263.2), (550, 265), (519.4, 270.6)])]
    BW, BC = (.235, .205, .160), (.27, .255, .23); s.wall(FWALL, 1.25, .34, 'brick', BW, BC, dirt=.8); s.pier(FWALL[0], np.array([.99, -.1]), 1.4, 'brick', BW, .45)
    s.panels('rail', [(566.0, 275.6), (553.2, 277.2)], 1.2, 2.); s.panels('rail', [(549.3, 277.6), (540.3, 278.8), (530.4, 280.3), (525.4, 281.9), (521.0, 284.7), (516.3, 290.7), (513.5, 297.3)], 1.2, 2.)
    s.wall([(513.5, 297.3), (512.2, 306.0), (510.9, 314.6)], .55, .26, 'brick', BW, BC, dirt=.8); s.panels('rail', [(513.9, 297.5), (512.6, 306.2), (511.3, 314.8)], 1.75, 2.); s.panels('rail', [(518.0, 319.3), (514.9, 318.9)], 1.75, 2.); s.panels('rail', [(511.3, 314.8), (510.8, 316.4)], 1.75, 1.)
    # in front of the funeral director's: a low rough wall with a clipped hedge behind it, and the high wall holding back the bank
    LW = [(519.6, 270.4), (527.0, 268.3), (538.0, 266.7), (549.6, 265.0)]; s.wall(LW, .72, .26, 'plain', (.22, .21, .19), (.27, .26, .24), dirt=.9); s.hedge([np.array(p) + [0, -.62] for p in LW], 1.35, random.Random(9)); s.wall([(560.6, 258.9), (561.8, 262.6)], 1.0, .3, 'harl', (.36, .355, .335), (.30, .295, .28), dirt=.8); s.hedge([np.array(p) for p in ((553.6, 263.9), (561.6, 263.2))], 1.05, random.Random(10))
    s.wall([(552.2, 258.9), (556.4, 258.9), (560.6, 258.9)], 2.0, .34, 'harl', (.36, .355, .335), (.30, .295, .28), dirt=.8); s.panels('rail', [(516.6, 272.6), (519.3, 270.6)], 1.1, 1.); s.panels('rail', [(549.9, 264.9), (553.3, 264.2)], 1.05, 1.)
def firethings(s):
    yellows(s, 'Kilbowie Road', sbox(498, 240, 625, 352)); 
    for p, t, w, k in (((583.5, 266.4), (-.985, .17), 'SLOW', .5), ((532.0, 272.6), (-.95, .28), 'SLOW', .5), ((503.4, 319.0), (-.13, .99), 'A82', .28), ((502.2, 329.6), (-.13, .99), 'A82', .72)): lanetext(s, p, t, w, k)
    boxhatch(s, [(509.2, 331.6), (518.0, 332.6), (516.7, 345.8), (507.7, 344.6)])
    for k in range(2): p = np.array([518.6 - 2.6 * k, 325.4]); boxhatch(s, [tuple(p), tuple(p + [2.0, .2]), tuple(p + [1.7, 3.4]), tuple(p + [-.3, 3.2])], st=1.0, sw=.08)
    signon(s, (511.0, 304.0), (.1, -1.), 'a82dir', 3.4, 3.1, 1.9, posts=2)
    if s.inside(523.6, 282.0): y = s.gy(523.6, 282.0); f = bframe(s, (523.6, 282.2), (.82, -.57), y, 'trim', (.028, .075, .058), 1.7); obox(s, f, 0, 1.7, 0, 1.25, -.25, .25, 'trim', (.028, .075, .058)); solid(s, f, 0, 1.7, -.25, .25)
    flagpole(s, (529.4, 267.0), 6.2, 'saltire'); r = random.Random(12)
    for i in range(9): x = 531 + i * 2.1; q = (x, 263.6 + .5 * r.random()); s.inside(*q) and i not in (3, 7) and s.bush.append((i % 2, *q, r.uniform(.6, 1.0)))
    for p, u, k in (((512.6, 309.0), (.99, .1), 5), ((513.0, 312.2), (-.99, -.1), 9), ((519.2, 309.4), (.99, .1), 14), ((515.6, 266.6), (.6, .8), 3), ((524.6, 264.6), (.99, .0), 21)): s.car(np.array(p), np.array(u), random.Random(k))
_paulpre, _paulthings = paulpre, paulthings
def paulpre(s): _paulpre(s); FIREZ.intersects(s.big) and firepre(s); 'kilbpre' in globals() and KILZ.intersects(s.big) and kilbpre(s)
def paulthings(s): _paulthings(s); FIREZ.intersects(s.big) and firethings(s); 'kilbthings' in globals() and KILZ.intersects(s.big) and kilbthings(s)
