"""A single-deck town bus for the traffic, in nobody's livery: out/v_bus.bin. Same file layout as the cars, but one mesh, solid windows, and lights on inside after dark."""
import sys; sys.argv = ['x', '-']
import cv2, math, numpy as np, json, gzip, cairocffi as cairo
src = open(__file__.replace('busgen', 'drivecar')).read(); src = src[:src.index("for k in (sys.argv[1:] or")]; exec(src)
L, W, H = 10.6, 2.50, 3.02; YT = 3.2; AW, AH = 2048, 1536
R.clear(); R.update(s=(0, 0, 2048, 480), n=(0, 480, 2048, 480), f=(0, 960, 512, 576), r=(512, 960, 512, 576), t=(1024, 960, 768, 320), wheel=(1024, 1280, 256, 256), white=(1300, 1300, 64, 64), gl=(1380, 1300, 64, 64)); Skin.K = 1
s = Skin(); s.c.set_source_rgb(1, 1, 1); s.c.paint(); s.m.set_source_rgb(1, 1, 1); s.m.paint(); G0 = (.075, .085, .095); rr = lambda x0, x1, y0, y1, e=.05: [(x0 + e, y0), (x1 - e, y0), (x1, y0 + e), (x1, y1 - e), (x1 - e, y1), (x0 + e, y1), (x0, y1 - e), (x0, y0 + e)]; AX = (2.15, 7.95); RW = .48
WIN = [(.55, 1.55), (1.62, 3.0), (3.07, 4.45), (4.52, 5.90), (5.97, 7.35), (7.42, 8.45)]; side = lambda near: WIN if not near else WIN[:-1] + [(7.42, 8.10)]
for q, near in (('s', False), ('n', True)):
    s.at(q, 0, L, 0, YT) if not near else s.at(q, 0, L, 0, YT); s.fill([(0, 0), (L, 0), (L, .46), (0, .46)], (.05, .05, .055), .5); s.fill(rr(.42, 9.95 if not near else 8.3, 1.30, 2.62, .10), BLK, .5); [s.fill(rr(a, b, 1.36, 2.56, .06), G0, .5) for a, b in side(near)]; [s.line([(a + .03, 2.18), (b - .03, 2.18)], BLK, .03, .5) for a, b in side(near)[1:]]
    s.fill(rr(8.55, 9.85, 1.18, 2.56, .08), BLK, .5) if not near else None; s.fill(rr(8.62, 9.80, 1.25, 2.50, .06), G0, .5) if not near else None
    if near:
        s.fill(rr(8.42, 9.72, .34, 2.72, .05), BLK, .5); [s.fill(rr(a, b, .42, 2.62, .04), G0, .5) for a, b in ((8.48, 9.05), (9.09, 9.66))]; [s.line([(x, 1.0), (x, 1.7)], (.80, .62, .08), .035, .5) for x in (9.0, 9.14)]
    s.line([(.1, .98), (L - .2, .98)], INK, .010); s.line([(.1, .70), (L - .2, .70)], INK, .008); [s.line([(x, .46), (x, 1.28)], INK, .008) for x in (1.2, 3.2, 4.6, 6.0, 7.1)]; s.line([(.1, 2.74), (L - .1, 2.74)], INK, .010); s.fill([(0, 1.06), (L, 1.02), (L, 1.20), (0, 1.24)], (.62, .64, .65), .9)
    for a in AX: arc = lambda e: [(a + e * math.cos(t), RW + e * math.sin(t)) for t in np.linspace(-.35, math.pi + .35, 30)]; s.fill(arc(RW + .13), (.03, .03, .032), .5)
    s.fill([(L - .02, .62), (L - .28, .62), (L - .24, .86), (L - .02, .90)], (.75, .78, .8), .5); s.fill([(0, .9), (.16, .9), (.16, 1.3), (0, 1.3)], (.40, .02, .025), .5); [s.fill(rr(x, x + .10, .56, .61, .02), (.85, .45, .08), .5) for x in (3.4, 5.4, 7.0)]
s.at('f', -W / 2, W / 2, 0, YT); s.fill([(-1.3, 0), (1.3, 0), (1.3, .42), (-1.3, .42)], (.05, .05, .055), .5); s.fill(rr(-1.13, 1.13, 1.08, 2.44, .12), BLK, .5); s.fill(rr(-1.08, 1.08, 1.14, 2.38, .10), (.09, .10, .11), .5); s.fill(rr(-1.0, 1.0, 2.50, 2.86, .06), (.015, .015, .016), .5); s.text(0, 2.60, .19, '1 CLYDEBANK', (1., .56, .06)); s.line([(-.95, 1.17), (-.1, 1.34)], (.02, .02, .02), .025, .5); s.line([(.05, 1.17), (.9, 1.34)], (.02, .02, .02), .025, .5)
for g in (-1, 1): s.fill([(g * .72, .60), (g * 1.18, .60), (g * 1.20, .86), (g * .78, .80)], BLK, .5); s.ell(g * .88, .70, .075, .075, (.9, .92, .94), .5); s.ell(g * 1.05, .71, .065, .065, (.9, .92, .94), .5)
s.fill(rr(-.30, .30, .50, .62, .01), (.92, .92, .90), .5); s.text(0, .525, .085, 'SB24 BUS', (.05, .05, .055)); s.line([(-1.2, .96), (1.2, .96)], INK, .012)
s.at('r', -W / 2, W / 2, 0, YT); s.fill([(-1.3, 0), (1.3, 0), (1.3, .42), (-1.3, .42)], (.05, .05, .055), .5); s.fill(rr(-.95, .95, 1.70, 2.50, .10), BLK, .5); s.fill(rr(-.90, .90, 1.75, 2.45, .08), G0, .5); s.fill(rr(-.95, .95, .62, 1.42, .03), (.62, .63, .64), .8); [s.line([(-.85, .72 + i * .09), (.85, .72 + i * .09)], (.12, .12, .125), .022, .5) for i in range(7)]; s.fill(rr(-.27, .27, 1.50, 1.62, .01), (.93, .74, .10), .5); s.text(0, 1.525, .085, 'SB24 BUS', (.05, .05, .055)); [s.fill(rr(g * 1.10 - .10, g * 1.10 + .10, .75, 1.35, .04), (.40, .02, .025), .5) for g in (-1, 1)]; s.fill(rr(-.45, .45, 2.58, 2.80, .03), (.015, .015, .016), .5); s.text(0, 2.625, .14, '1', (1., .56, .06))
s.at('t', 0, L, -W / 2, W / 2); [s.fill(rr(a, b, -.75, .75, .05), (.75, .76, .77), .85) for a, b in ((1., 3.2), (4.2, 5.2), (6.4, 8.8))]
s.at('wheel', -1, 1, -1, 1); s.fill([(-1, -1), (1, -1), (1, 1), (-1, 1)], (.05, .05, .054), .5); s.ell(0, 0, .62, .62, (.52, .53, .55), .5); s.ell(0, 0, .50, .50, (.30, .31, .32), .5); [s.ell(.40 * math.cos(t), .40 * math.sin(t), .045, .045, (.65, .66, .68), .5) for t in np.arange(10) / 10 * 6.2832]; s.ell(0, 0, .22, .22, (.58, .59, .61), .5)
s.at('gl', 0, 1, 0, 1); s.fill([(0, 0), (1, 0), (1, 1), (0, 1)], (.09, .10, .115), 0); s.at('white', 0, 1, 0, 1); s.fill([(0, 0), (1, 0), (1, 1), (0, 1)], (1, 1, 1), .5)
im, a = s.arr(s.c), s.arr(s.m)[..., 0]; UV_ = {k: UVR(k) for k in R}; kit.WC = ((UV_['white'][0] + UV_['white'][2]) / 2, (UV_['white'][1] + UV_['white'][3]) / 2); m = kit.M('lo'); k0 = dict(part=SKIN, tint=1, rough=.26, spec=.05)
X = np.unique(np.concatenate([[0, .05, .14, .30, L - .42, L - .22, L - .09, L - .02, L], np.linspace(.5, L - .6, 12), [x + d for x in AX for d in np.linspace(-.62, .62, 9)]])); X = X[np.concatenate([[True], np.diff(X) > .04])]
def ring(x):
    e = 1 - (1 - min(1, x / .28)) ** 2.2 * .10; f = 1 - (1 - min(1, (L - x) / .40)) ** 2.2 * .13; w = W / 2 * min(e, f); t = H - .10 * (1 - min(1, x / .28)) ** 2 - .16 * (1 - min(1, (L - x) / .42)) ** 2; y0 = .32
    for c in AX:
        d = abs(x - c)
        if d < RW + .12: y0 = max(y0, RW * .96 + math.sqrt(max(0, (RW + .12) ** 2 - d * d)))
    return [(y0, w * .985), (max(y0 + .02, .62), w), (1.2 if y0 < 1.15 else y0 + .06, w), (2.0, w * .995), (2.62, w * .985), (t - .15, w * .965), (t - .04, w * .90), (t, w * .76), (t + .02, w * .35), (t + .025, 0)]
A = np.array([[(x - L / 2, y, z) for y, z in ring(x)] for x in X]); n = len(A); full = np.concatenate([A, (A * [1, 1, -1])[:, ::-1][:, 1:]], 1); K = full.shape[1]; P = full.reshape(-1, 3); q = (np.arange(n - 1)[:, None] * K + np.arange(K - 1)).ravel(); I = np.concatenate([np.stack([q, q + K, q + K + 1], 1), np.stack([q, q + K + 1, q + 1], 1)]); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); mid = P[I].mean(1)
if (fn[:, 1] * (np.abs(mid[:, 2]) < .3)).sum() < 0: I = I[:, ::-1]; fn = -fn
N = np.zeros_like(P); [np.add.at(N, I[:, z], fn) for z in range(3)]; N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; u = fn / (np.linalg.norm(fn, axis=1)[:, None] + 1e-9); fr = (u[:, 0] > .6) & (mid[:, 0] > 0); re = (u[:, 0] < -.6) & (mid[:, 0] < 0); tp = ~fr & ~re & (u[:, 1] > .62); sr = ~fr & ~re & ~tp & (mid[:, 2] > 0); sl = ~fr & ~re & ~tp & (mid[:, 2] <= 0)
for sel, k, f in ((sr, 's', lambda p: ((p[:, 0] + L / 2) / L, p[:, 1] / YT)), (sl, 'n', lambda p: ((p[:, 0] + L / 2) / L, p[:, 1] / YT)), (tp, 't', lambda p: ((p[:, 0] + L / 2) / L, .5 + p[:, 2] / W)), (fr, 'f', lambda p: (.5 - p[:, 2] / W, p[:, 1] / YT)), (re, 'r', lambda p: (.5 + p[:, 2] / W, p[:, 1] / YT))):
    t = I[sel]; z, inv = np.unique(t, return_inverse=True); len(t) and m.add(P[z], N[z], V(UV_[k], *f(P[z])), (1, 1, 1), inv.reshape(-1, 3), **k0)
for e in (0, -1):
    z = full[e]; p = np.vstack([z, [[z[0, 0], z[:, 1].mean(), 0]]]); uv, sg = (UV_['r'], 1) if e == 0 else (UV_['f'], -1); t = [[i, (i + 1) % K, K] for i in range(K)]; f = np.cross(p[t[2][1]] - p[t[2][0]], p[t[2][2]] - p[t[2][0]]); t = t if f[0] * (-1 if e == 0 else 1) > 0 else [x[::-1] for x in t]; m.add(p, (-1 if e == 0 else 1, 0, 0), V(uv, .5 + sg * p[:, 2] / W, p[:, 1] / YT), (1, 1, 1), t, **k0)
D = (.012, .012, .013); m.quad([(-L / 2 + .2, .34, W / 2 - .1), (-L / 2 + .2, .34, -W / 2 + .1), (L / 2 - .3, .34, -W / 2 + .1), (L / 2 - .3, .34, W / 2 - .1)], D)
def lens(code, p, col): m.quad(np.array(p, float), col, part=GLOW, ao=code / 255.)
zz = lambda y: W / 2 * (.995 if y < 2.1 else .985) + .010
for near, sg in ((False, 1), (True, -1)):                                      # light inside, and the folk who are on it
    rg = np.random.default_rng(3 + near)
    for a0, a1 in side(near) + ([] if near else [(8.62, 9.80)]) + ([(8.48, 9.05), (9.09, 9.66)] if near else []):
        lo_ = 1.40 if a0 < 8.4 else .50 if near else 1.30; hi_ = 2.14 if a0 < 8.4 else 2.55 if near else 2.45; x0, x1 = a0 + .04 - L / 2, a1 - .04 - L / 2; z0, z1 = zz(lo_) * sg, zz(hi_) * sg; q = [(x0, lo_, z0), (x1, lo_, z0), (x1, hi_, z1), (x0, hi_, z1)]; lens(5, q if sg > 0 else q[::-1], (.95, .84, .62)); a0 < 8.4 and lens(5, (lambda w_: w_ if sg > 0 else w_[::-1])([(x0, 2.22, z1), (x1, 2.22, z1), (x1, 2.53, z1 - .01 * sg), (x0, 2.53, z1 - .01 * sg)]), (1., .92, .74))
        if a0 < 8.4:
            for c in np.arange(x0 + .3, x1 - .1, .62):
                e = .012 * sg; b_ = [(c - .20, lo_, z0 + e), (c + .20, lo_, z0 + e), (c + .16, lo_ + .22, z0 + e), (c - .20, lo_ + .26, z0 + e)]; m.quad(b_ if sg > 0 else b_[::-1], (.03, .045, .07), rough=.8)
                if rg.random() < .42: h_ = [(c - .10, lo_ + .12, z0 + e * 2), (c + .12, lo_ + .12, z0 + e * 2), (c + .10, lo_ + .46, z0 + e * 2), (c + .03, lo_ + .56, z0 + e * 2), (c - .05, lo_ + .54, z0 + e * 2), (c - .10, lo_ + .42, z0 + e * 2)]; h_ = h_ if sg > 0 else h_[::-1]; m.add(h_, (0, 0, sg), None, (.035, .03, .03), [[0, i, i + 1] for i in range(1, 5)], rough=.9)
fx = L / 2 + .012; lens(5, [(fx - .10, 1.24, .95), (fx - .10, 1.24, -.95), (fx - .13, 2.28, -.95), (fx - .13, 2.28, .95)], (.30, .27, .21)); 
for g in (-1, 1):
    for z in (.88, 1.05): lens(1, [(fx, .64, g * z + .06), (fx, .64, g * z - .06), (fx, .76, g * z - .06), (fx, .76, g * z + .06)], (1., .95, .86))
    lens(3, [(-fx, .80, g * 1.10 - .07), (-fx, .80, g * 1.10 + .07), (-fx, 1.10, g * 1.10 + .07), (-fx, 1.10, g * 1.10 - .07)], (1., .035, .02))
    m.box(L / 2 - .1, L / 2 + .02, 1.95, 2.35, *sorted((g * 1.32, g * 1.50)), (.03, .03, .032)); m.box(L / 2 - .08, L / 2 - .02, 2.30, 2.40, *sorted((g * 1.1, g * 1.45)), (.03, .03, .032))
sg_ = 18; u4 = UV_['wheel']
for x in AX:
    for g in (-1, 1): z1 = g * (W / 2 - .05); t_ = [i / sg_ * 6.2832 for i in range(sg_)]; m.cyl((x - L / 2, RW, z1 - g * .3), (x - L / 2, RW, z1), RW, RW, (.024, .024, .026), sg_, rough=.88); p_ = [(x - L / 2 + RW * math.cos(t), RW + RW * math.sin(t), z1) for t in t_]; tr = [[0, i, i + 1] for i in range(1, sg_ - 1)]; tr = tr if g > 0 else [q[::-1] for q in tr]; m.add(p_, (0, 0, g), [((u4[0] + u4[2]) / 2 + math.cos(t) * .98 * (u4[2] - u4[0]) / 2, (u4[1] + u4[3]) / 2 + math.sin(t) * .98 * (u4[3] - u4[1]) / 2) for t in t_], (1, 1, 1), tr, part=TEX, rough=.4, spec=.15)
buf = bytearray(); P, N, T, C, Q, Lx, I = m.arr(); I = np.asarray(I, int); c = len(P); v = np.zeros(c, dtype=[('p', '<f4', 3), ('n', 'i1', 4), ('t', '<u2', 2), ('c', 'u1', 4), ('q', 'u1', 4), ('l', '<f4', 2)]); tw = lambda q: np.stack([-q[:, 2], q[:, 1], q[:, 0]], 1); v['p'] = tw(P) * S; v['n'][:, :3] = np.round(tw(N) * 127); v['t'] = np.round(np.clip(T, 0, 1) * 65535); v['c'] = np.round(np.sqrt(np.clip(C, 0, 1)) * 255); v['c'][:, 3] = np.round(C[:, 3] * 255); v['q'] = np.round(np.clip(Q, 0, 1) * 255); v['q'][:, 2] = np.round(Q[:, 2] * 16); v['l'] = Lx; buf += v.tobytes(); b_ = len(buf); buf += I.astype('<u2').tobytes(); H_ = {'lo': [0, c, b_, int(I.size), 0]}; img = {}
for nm, x, q in (('rgb', im, 88), ('a', a, 86)):
    while len(buf) % 4: buf.append(0)
    e = cv2.imencode('.webp', x, [cv2.IMWRITE_WEBP_QUALITY, q])[1].tobytes(); img[nm] = [len(buf), len(e)]; buf += e
meta = dict(L=round(L * S, 4), W=round(W * S, 4), r=round(RW * S, 4), ax=[round((x - L / 2) * S, 4) for x in AX], track=round((W / 2 - .05) * S, 4), bonnet=round(.84 * S, 4), boot=round(1.15 * S, 4), top=round(H * S, 4), shell=0); h = json.dumps(dict(m=H_, img=img, meta=meta), separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); z = gzip.compress(np.uint32([len(h)]).tobytes() + h + bytes(buf), 9); open(OUT + 'v_bus.bin', 'wb').write(z); cv2.imwrite('/tmp/skin_bus.png', im); print('bus', len(z) // 1024, 'KB', I.size // 3, meta)
