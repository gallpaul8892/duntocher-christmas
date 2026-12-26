"""Light the street, then write it out for the browser."""
import numpy as np, math, json, gzip, time, sys, os, cv2, random
import bake, trees
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/out/'; TMP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tmp/'
AT = 2048
def webp(n, im, q): cv2.imwrite(OUT + n, im, [cv2.IMWRITE_WEBP_QUALITY, q]); print(n, im.shape, os.path.getsize(OUT + n) // 1024, 'KB')
NIGHT = bake.NIGHT; PRE = 'n' if NIGHT else ''
def run(g):
    t0 = time.time(); W, land, at, sx, st, CL, CS = (g[k] for k in ('W', 'land', 'at', 'sx', 'st', 'CL', 'CS')); say = lambda *a: print('%5.0fs' % (time.time() - t0), *a, flush=True); fast = 'fast' in sys.argv
    # ---- light map places
    ps = sorted(W.patches, key=lambda p: -p.h); x = y = rh = 1
    for p in ps:
        if x + p.w + 2 > AT: x = 1; y += rh + 2; rh = 0
        p.x, p.y = x, y; x += p.w + 2; rh = max(rh, p.h)
    say('patches', len(ps), 'atlas height', y + rh, 'of', AT); AH = (y + rh + 1 + 63) // 64 * 64; assert AH <= 3072, 'light map full'
    # ---- trees
    kinds = [trees.grow(3, (0, 1)), trees.grow(8, (2, 3)), trees.grow(15, (0, 4)), trees.grow(21, (5, 3), dens=.75), trees.bushy(5, (5, 3)), trees.bushy(9, (0, 5))]; rr = np.random.default_rng(5)
    def small(C, k=5):
        T = []
        for p, up, sd, s, _ in C:
            for _ in range(k): c = p + up * s * rr.uniform(-.4, .5) + sd * s * rr.uniform(-.42, .42); a, b = rr.normal(0, 1, 3), rr.normal(0, 1, 3); a /= np.linalg.norm(a); b /= np.linalg.norm(b); e = s * .30; T.append([c - a * e * .5, c + a * e * .5, c + b * e * .8])
        return np.array(T)
    def tubes(tw, seg=(9, 6, 4, 3), minr=0, maxlev=3):
        P, N, T, I = [], [], [], []; n = 0
        for p, q, a, b, l in tw:
            if a < minr or l > maxlev: continue
            ax = (q - p); L = np.linalg.norm(ax); ax /= L; u = np.cross(ax, [0, 0, 1.] if abs(ax[2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); v = np.cross(ax, u); s = seg[l]
            for i in range(s + 1): t = i / s * 2 * math.pi; d = u * math.cos(t) + v * math.sin(t); fl = 1.0 + (.9 * max(0, 1 - p[1] / .03) if l == 0 else 0); P += [p + d * a * fl, q + d * b]; N += [d, d]; T += [[i / s * 1.0, p[1] * 5], [i / s * 1.0, (p[1] + L) * 5]]
            for i in range(s): k = n + i * 2; I += [[k, k + 1, k + 3], [k, k + 3, k + 2]]
            n += (s + 1) * 2
        P, N, I = np.array(P), np.array(N), np.array(I); f = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); fl = (f * N[I[:, 0]]).sum(1) < 0; I[fl] = I[fl][:, ::-1]; return P, N, np.array(T), I
    occT = [small(k[1], 1 if NIGHT and i < 4 else 5) for i, k in enumerate(kinds)]; occB = []
    for k in kinds:
        if k[0]: P, N, T, I = tubes(k[0], (6, 4, 3, 3), .0035 if not NIGHT else .0022); occB.append(P[I])
        else: occB.append(np.zeros((0, 3, 3)))
    # ---- everything that blocks light
    Tr, No, Al = [], [], []
    for P, n, c in W.occ:
        for i in range(1, len(P) - 1): Tr.append(P[[0, i, i + 1]]); No.append(n); Al.append(c)
    Tr, No, Al = [np.array(Tr)], [np.array(No)], [np.array(Al)]
    gpu = []
    def place(k, x, y, z, s, r=0, sy=None):
        c, d = math.cos(r), math.sin(r); M = np.array([[c, 0, d], [0, 1, 0], [-d, 0, c]])
        for T, col in ((occT[k], (.09, .15, .035)), (occB[k], (.12, .1, .07))):
            if not len(T): continue
            q = (T.reshape(-1, 3) * s) @ M.T + [x, y, z]; q = q.reshape(-1, 3, 3); n = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; Tr.append(q); No.append(n); Al.append(np.tile(col, (len(q), 1)))
    for k, x, y, z, h, v in g['TREES']: place(k, x, y - .03, z, h)
    for k, x, y, z, r, a in g['BUSH']: place(4 + k, x, y, z, r, a)
    Tr, No, Al = np.concatenate(Tr), np.concatenate(No), np.concatenate(Al); say('blockers', len(Tr)); B = bake.Baker(Tr, No, Al, W.lamps, W.emit) if NIGHT else bake.Baker(Tr, No, Al)
    ks, ka = (2, 12) if fast else (10, 80)
    # ---- wall light
    sunA, ambA = np.full((AH, AT), .0, np.float32), np.zeros((AH, AT, 3), np.float32); Pp, Nn, idx = [], [], []
    for p in ps:
        a = (np.arange(p.w)) / (p.w - 1); b = (np.arange(p.h)) / (p.h - 1); a = np.clip(a, .02 / p.lu if p.lu > .1 else .2, 1 - (.02 / p.lu if p.lu > .1 else .2)); b = np.clip(b, .02 / p.lv if p.lv > .1 else .2, 1 - (.02 / p.lv if p.lv > .1 else .2)); q = p.O + a[None, :, None] * p.U + b[:, None, None] * p.V; Pp.append(q.reshape(-1, 3)); Nn.append(np.tile(p.n, (p.w * p.h, 1)))
    P, N = np.concatenate(Pp), np.concatenate(Nn); say('wall texels', len(P)); dirA = np.zeros((AH, AT, 3), np.float32); lum = np.array([.3, .59, .11], np.float32)
    if NIGHT: am = B.namb(P, N, ka // 2 + 4); say('bounce done'); s = np.zeros(len(P), np.float32); dE, dD = B.direct(P, N, max(2, ks * 6 // 10)); say('lamps done')
    else: s = B.sun(P, N, ks); say('sun done'); am = B.amb(P, N, ka); say('sky done')
    o = 0
    for p in ps:
        n = p.w * p.h; a, b = s[o:o+n].reshape(p.h, p.w), am[o:o+n].reshape(p.h, p.w, 3); o += n; b = cv2.GaussianBlur(b.astype(np.float32), (0, 0), .9, borderType=cv2.BORDER_REPLICATE) if min(p.w, p.h) > 3 else b
        if NIGHT: q = dE[o-n:o].reshape(p.h, p.w, 3); q = cv2.GaussianBlur(q, (0, 0), .55, borderType=cv2.BORDER_REPLICATE) if min(p.w, p.h) > 3 else q; b = b + q; v = dD[o-n:o].reshape(p.h, p.w, 3) / np.maximum(b @ lum, 1e-5)[..., None]; dirA[p.y - 1:p.y + p.h + 1, p.x - 1:p.x + p.w + 1] = np.pad(v, ((1, 1), (1, 1), (0, 0)), 'edge')
        sl = (slice(p.y - 1, p.y + p.h + 1), slice(p.x - 1, p.x + p.w + 1)); sunA[sl] = np.pad(a, 1, 'edge'); ambA[sl] = np.pad(b, ((1, 1), (1, 1), (0, 0)), 'edge')
    # ---- ground light: a long strip along the road
    a, b = at(sx(-128)), at(sx(134)); th = math.atan2(b[1] - a[1], b[0] - a[0]); e, f = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)]); c = np.array([at(s, t) for s in np.arange(sx(-128), sx(134), 2) for t in (-11, 15)]); u0, u1, v0, v1 = (c @ e).min(), (c @ e).max(), (c @ f).min(), (c @ f).max(); GW = 4096; GHt = int(math.ceil((v1 - v0) / (u1 - u0) * GW / 32) * 32 * 1.0); say('ground', round(u1 - u0, 1), round(v1 - v0, 1), GW, GHt)
    m = [W.m[k] for k in ('road', 'pave', 'grass')]; V = np.concatenate([np.concatenate(q.P) for q in m]); o = 0; GI = []
    for q in m: GI.append(np.concatenate(q.I) + o); o += q.n
    GI = np.concatenate(GI); NV = np.concatenate([np.concatenate(q.N) for q in m])
    from embreex import rtcore_scene as rt; from embreex.mesh_construction import TriangleMesh
    S = rt.EmbreeScene(); _ = TriangleMesh(S, V[GI].astype(np.float32))
    def ground(w, h):
        uu = u0 + (np.arange(w) + .5) / w * (u1 - u0); vv = v0 + (np.arange(h) + .5) / h * (v1 - v0); X = uu[None, :, None] * e + vv[:, None, None] * f; X = X.reshape(-1, 2); O = np.stack([X[:, 0], np.full(len(X), 30.), X[:, 1]], 1).astype(np.float32); D = np.tile(np.array([0, -1, 0], np.float32), (len(X), 1)); r = S.run(O, D, dists=np.full(len(X), 400, np.float32), output=1); ok = r['primID'] >= 0; P = np.stack([X[:, 0], 30 - r['tfar'], X[:, 1]], 1); n = np.zeros((len(X), 3)); n[:, 1] = 1; n[ok] = NV[GI[r['primID'][ok], 0]]; return P, n, ok
    P, N, ok = ground(GW, GHt); sg = np.ones(len(P), np.float32); dG = np.zeros((len(P), 3), np.float32); eG = np.zeros((len(P), 3), np.float32)
    if NIGHT: eG[ok], dG[ok] = B.direct(P[ok] + [0, .004, 0], N[ok], max(2, ks * 8 // 10))
    else: sg[ok] = B.sun(P[ok] + [0, .004, 0], N[ok], ks)
    sg = sg.reshape(GHt, GW); say('ground sun')
    P, N, ok = ground(GW // 4, GHt // 4); ag = np.tile(bake.HOR * .9, (len(P), 1)).astype(np.float32); ag[ok] = (B.namb if NIGHT else B.amb)(P[ok] + [0, .004, 0], N[ok], ka); ag = cv2.GaussianBlur(ag.reshape(GHt // 4, GW // 4, 3), (0, 0), .8); say('ground sky'); hw, hh = 1024, max(64, GHt // 4); hP, _, hok = ground(hw, hh)
    AM = 2.4 if NIGHT else 1.6; enc = lambda a: np.clip(np.sqrt(np.maximum(a, 0) / AM) * 255 + .5, 0, 255).astype(np.uint8); u8 = lambda a: np.clip(a * 255 + .5, 0, 255).astype(np.uint8); Fl = lambda a: a[::-1]
    if NIGHT:
        d8 = lambda v: np.clip((v / np.maximum(1, np.linalg.norm(v, axis=2))[..., None] * .5 + .5) * 255 + .5, 0, 255).astype(np.uint8); eG = cv2.GaussianBlur(eG.reshape(GHt, GW, 3), (0, 0), .5) + cv2.resize(ag, (GW, GHt), interpolation=cv2.INTER_CUBIC); dG = dG.reshape(GHt, GW, 3) / np.maximum(eG @ lum, 1e-5)[..., None]
        webp('nla.webp', Fl(enc(ambA))[..., ::-1], 93); webp('nld.webp', Fl(d8(cv2.resize(dirA, (AT // 2, AH // 2), interpolation=cv2.INTER_AREA)))[..., ::-1], 84); webp('nga.webp', Fl(enc(eG))[..., ::-1], 96); webp('ngd.webp', Fl(d8(cv2.resize(dG, (GW // 2, GHt // 2), interpolation=cv2.INTER_AREA)))[..., ::-1], 86)
        mk = g['paintmask'](GW, GHt, u0, v0, 1 / (u1 - u0), 1 / (v1 - v0), e, f); webp('nmask.webp', Fl(u8(mk))[..., ::-1], 82); say('snow mask')
    else:
        webp('ls.webp', Fl(u8(sunA)), 82); webp('la.webp', Fl(enc(cv2.resize(ambA, (AT // 2, AH // 2), interpolation=cv2.INTER_AREA)))[..., ::-1], 84); webp('gs.webp', Fl(u8(sg)), 80); webp('ga.webp', Fl(enc(ag))[..., ::-1], 84)
    # ---- lit per vertex
    MATS = sorted(W.m); vl = []; 
    for k in MATS:
        q = W.m[k]; o = 0
        for i, (p, n) in enumerate(q.pt):
            if isinstance(p, str) and p == 'v': vl.append((k, i))
    P = np.concatenate([W.m[k].P[i] for k, i in vl]); N = np.concatenate([W.m[k].N[i] for k, i in vl]); say('vertex lit', len(P)); o = 0; VL = {}
    if NIGHT: am = B.namb(P + N * .01, N, ka // 3 + 2) + B.direct(P + N * .01, N, 3)[0]; s = np.zeros(len(P))
    else: s = B.sun(P + N * .01, N, 6); am = B.amb(P + N * .01, N, ka // 2)
    for k, i in vl: n = W.m[k].pt[i][1]; VL[k, i] = (s[o:o+n], am[o:o+n] if NIGHT else am[o:o+n].mean(1)); o += n
    # ---- write
    buf = bytearray(); H = {'mesh': {}, 'g': [float(v) for v in (u0, v0, 1 / (u1 - u0), 1 / (v1 - v0), e[0], e[1], f[0], f[1])], 'am': AM, 'sun': bake.SUN.tolist(), 'lamp': [[round(float(v), 3) for v in p] for p in W.lamps], 'lampI': bake.LAMPI, 'lampC': bake.LAMPC.tolist()}
    def put(a): 
        while len(buf) % 4: buf.append(0)
        o = len(buf); buf.extend(np.ascontiguousarray(a).tobytes()); return [o, int(np.size(a))]
    LO, SCL = np.array([-260., -20, -190]), 520.
    quant = lambda P: np.clip(np.round((P - LO) / SCL * 65535), 0, 65535).astype(np.uint16)
    order = lambda a: a
    for k in MATS:
        q = W.m[k]; P, N, T, K = np.concatenate(q.P), np.concatenate(q.N), np.concatenate(q.T), np.concatenate(q.K); I = np.concatenate(q.I); A = np.zeros((len(P), 4), np.uint16); o = 0
        for i, (p, n) in enumerate(q.pt):
            if isinstance(p, str):
                if p == 'v' and NIGHT: A[o:o+n, [0, 1, 3]] = np.round(np.sqrt(np.clip(VL[k, i][1] / AM, 0, 1)) * 65535); A[o:o+n, 2] = 2
                elif p == 'v': s, a = VL[k, i]; A[o:o+n, 0] = np.round(np.clip(s, 0, 1) * 65535); A[o:o+n, 1] = np.round(np.clip(a / AM, 0, 1) * 65535); A[o:o+n, 2] = 2
                else: A[o:o+n, 2] = 1
            else: ab = q.A[i]; A[o:o+n, 0] = np.round((p.x + .5 + ab[:, 0] * (p.w - 1)) / AT * 65535); A[o:o+n, 1] = np.round((p.y + .5 + ab[:, 1] * (p.h - 1)) / AH * 65535)
            o += n
        n8 = np.zeros((len(P), 4), np.int8); n8[:, :3] = np.round(N * 127); c = np.clip(np.sqrt(np.clip(K, 0, 1)) * 255 + .5, 0, 255).astype(np.uint8); c[:, 3] = np.clip(K[:, 3] * 200, 0, 255); T = np.round(T * 2048) / 2048; wide = len(P) > 65535
        P4 = np.zeros((len(P), 4), np.uint16); P4[:, :3] = quant(P); H['mesh'][k] = dict(n=len(P), p=put(P4), nr=put(n8), uv=put(T.astype(np.float32)), c=put(c), l=put(A), i=put(I.astype(np.uint32 if wide else np.uint16)), w=int(wide))
    say('street triangles', sum(sum(len(i) for i in W.m[k].I) for k in MATS), {k: sum(len(i) for i in W.m[k].I) for k in MATS})
    # ---- trees: light each one from its own leaves
    H['tree'] = []
    for ki, (tw, C, cen, ext) in enumerate(kinds):
        own = np.concatenate([occT[ki], occB[ki]]); n = np.cross(own[:, 1] - own[:, 0], own[:, 2] - own[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; b2 = bake.Baker(own * 8, n, np.tile((.09, .15, .035), (len(own), 1))); P, N, T, I = [], [], [], []
        for p, up, sd, s, cell in C:
            o = len(P); cx, cy = cell % 4 / 4, 1 - (cell // 4 + 1) / 2; e = .004
            for a, b in ((-.5, -.35), (.5, -.35), (.5, .65), (-.5, .65)): q = p + sd * s * a + up * s * b; m = (q - cen) / ext + up * .35 + np.array([0, .25, 0]); P.append(q); N.append(m / np.linalg.norm(m)); T.append((cx + (e if a < 0 else .25 - e), cy + (e if b < 0 else .5 - e)))
            I += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
        P, N, T, I = map(np.array, (P, N, T, I)); ss = np.zeros(len(P)); 
        for j in range(10): ss += b2.sun(P * 8 + rr.normal(0, .16, P.shape), np.tile(bake.SUN, (len(P), 1)), 1)
        aa = b2.amb(P * 8 + N * .1, N, 24).mean(1) / (bake.HOR + bake.ZEN).mean() * 2; ss /= 10; ss = .12 + .88 * ss; L = np.stack([np.clip(ss, 0, 1), np.clip(aa * .8, 0, 1)], 1)
        d = dict(n=len(P), p=put(P.astype(np.float32)), nr=put(np.pad(np.round(N * 127), ((0, 0), (0, 1))).astype(np.int8)), uv=put(T.astype(np.float32)), l=put((L * 255).astype(np.uint8)), i=put(I.astype(np.uint16)))
        if tw:
            P, N, T, I = tubes(tw, (9, 6, 4, 3), .0008 if NIGHT else .0016); s = b2.sun(P * 8 + N * .02, N, 6); a = b2.amb(P * 8 + N * .02, N, 24).mean(1); L = np.stack([s, np.clip(a / bake.HOR.mean(), 0, 1)], 1); d['wood'] = dict(n=len(P), p=put(P.astype(np.float32)), nr=put(np.pad(np.round(N * 127), ((0, 0), (0, 1))).astype(np.int8)), uv=put(T.astype(np.float32)), l=put((L * 255).astype(np.uint8)), i=put(I.astype(np.uint16)))
        b2.close(); d['at'] = [[round(float(v), 3) for v in q[1:]] + ([int(abs(st(q[1], q[3])[1]) > 24 or not sx(-150) < st(q[1], q[3])[0] < sx(165))] if ki < 4 else []) for q in (g['TREES'] if ki < 4 else g['BUSH']) if q[0] == (ki if ki < 4 else ki - 4)]; H['tree'].append(d); say('tree', ki, len(C), len(I))
    H['ball'] = [[round(float(v), 3) for v in b] for b in W.leafball]
    # ---- grass
    from shapely.geometry import Point; from shapely.prepared import prep
    r = random.Random(3); GR = prep(g['rest'].intersection(g['near'])); ED = prep(g['PAVE'].buffer(-.03)); tf = []; bx = [__import__('shapely').geometry.Polygon(b[0]).buffer(.12) for b in W.boxes if len(b[0]) > 2]; from shapely.ops import unary_union; BX = prep(unary_union(bx))
    for a, b, t0, t1, n in ((sx(18), sx(56), 6.0, 15.5, 9000), (sx(-32), sx(-12), -9.5, -5.1, 2600), (sx(52), sx(118), -9, -5.1, 2200), (sx(-126), sx(-86), 5.8, 9, 900), (sx(-100), sx(-80), -9, -4.8, 700), (sx(100), sx(130), 5.8, 9, 500), (sx(-12), sx(46), -7, -5.2, 900)):
        for _ in range(n):
            s, t = r.uniform(a, b), t0 + (t1 - t0) * r.random() ** 1.25; x, z = at(s, t)
            if GR.contains(Point(x, z)) and not BX.contains(Point(x, z)): tf.append((x, land(x, z) - .02, z, r.uniform(.13, .27) * (1.4 if r.random() < .12 else 1)))
    H['grass'] = put(np.round(np.array(tf, np.float32), 3).astype(np.float32)); H['grassN'] = len(tf)
    H['box'] = W.boxes; H['cl'] = [[round(float(p[0]), 2), round(float(p[1]), 2)] for p in CL[8:-8]]; s = np.arange(sx(-130), sx(135), 2.); H['s0'] = float(s[0]); H['lim'] = [sx(-90.5), sx(101.5), -4.55, 5.75]; H['csx'] = [float(sx(CL[8][0]))]
    # walking height, sampled over the strip
    y = np.where(hok, hP[:, 1], 0); H['hm'] = [hw, hh, put(np.round(y * 200 + 2000).astype(np.uint16))]
    head = json.dumps(H, separators=(',', ':')).encode(); head += b' ' * (-len(head) % 4); raw = np.uint32([len(head)]).tobytes() + head + bytes(buf); z = gzip.compress(raw, 9); open(OUT + (PRE and 'night.bin' or 'street.bin'), 'wb').write(z); say(PRE and 'night.bin' or 'street.bin', len(raw) // 1024, 'KB ->', len(z) // 1024, 'KB', 'tufts', len(tf)); B.close()
