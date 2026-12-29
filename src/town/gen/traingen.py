"""An electric train for the lines through Singer and Clydebank, in nobody's livery: out/v_train.bin (a car with a cab) and out/v_trainm.bin (one without)."""
import sys; sys.argv = ['x', '-']
import cv2, math, numpy as np, json, gzip, cairocffi as cairo
src = open(__file__.replace('traingen', 'drivecar')).read(); src = src[:src.index("for k in (sys.argv[1:] or")]; exec(src)
L, W, H = 19.6, 2.74, 3.62; YT = 3.8; AW, AH = 2048, 1280; NAVY, SKY, PALE = (.012, .035, .115), (.045, .20, .42), (.70, .72, .73)
rr = lambda x0, x1, y0, y1, e=.05: [(x0 + e, y0), (x1 - e, y0), (x1, y0 + e), (x1, y1 - e), (x1 - e, y1), (x0 + e, y1), (x0, y1 - e), (x0, y0 + e)]
def car(cab):
    global R
    R.clear(); R.update(s=(0, 0, 2048, 400), n=(0, 400, 2048, 400), f=(0, 800, 384, 480), r=(384, 800, 384, 480), t=(768, 800, 1024, 200), white=(1900, 1100, 64, 64), gl=(1980, 1100, 40, 40)); Skin.K = 1
    s = Skin(); s.c.set_source_rgb(1, 1, 1); s.c.paint(); s.m.set_source_rgb(0, 0, 0); s.m.paint(); G0 = (.05, .06, .07); D_ = [(5.6, 6.9), (12.7, 14.0)]; end = 2.3 if cab else .7
    # x runs from the back (0) to the front (L)
    wins = [(.75, 2.05), (2.25, 3.55), (3.75, 5.05), (7.4, 8.7), (8.9, 10.2), (10.4, 11.7), (14.5, 15.8)] + ([(16., 16.9)] if cab else [(16., 17.3), (17.5, 18.8)])
    for q in 'sn':
        s.at(q, 0, L, 0, YT); s.fill([(0, 0), (L, 0), (L, YT), (0, YT)], NAVY, 0); s.fill([(0, 0), (L, 0), (L, .62), (0, .62)], (.03, .03, .034), 0); s.fill([(0, .62), (L, .62), (L, .82), (0, .82)], (.10, .105, .115), 0); s.fill([(0, 1.02), (L, 1.02), (L, 1.12), (0, 1.12)], PALE, 0); s.fill([(0, 1.12), (L, 1.12), (L, 1.20), (0, 1.20)], SKY, 0); s.fill([(0, 3.05), (L, 3.05), (L, 3.3), (0, 3.3)], (.40, .42, .44), 0)
        s.fill(rr(.55, L - end, 1.62, 2.82, .12), (.014, .015, .018), 0); [s.fill(rr(a, b, 1.70, 2.74, .10), G0, 0) for a, b in wins]
        for a, b in D_:
            s.fill(rr(a, b, .78, 3.0, .04), PALE, 0); s.line([((a + b) / 2, .80), ((a + b) / 2, 2.98)], (.02, .02, .022), .035, 0); [s.fill(rr(x, x + .42, 1.55, 2.72, .06), G0, 0) for x in (a + .12, b - .54)]; s.fill(rr(b + .08, b + .20, 1.62, 1.78, .02), (.75, .55, .06), 0)
        if cab: s.fill(rr(L - 2.05, L - 1.35, .82, 2.95, .04), SKY, 0); s.fill(rr(L - 1.95, L - 1.45, 1.75, 2.70, .06), G0, 0); s.fill([(L - 1.2, 1.75), (L - .35, 1.75), (L - .75, 2.75), (L - 1.2, 2.75)], G0, 0)
        for x in np.arange(1.2, L, 2.45): s.line([(x, .64), (x, .80)], INK, .012)
    s.at('f', -W / 2, W / 2, 0, YT); s.fill([(-2, 0), (2, 0), (2, YT), (-2, YT)], NAVY if cab else (.05, .05, .055), 0)
    if cab:
        s.fill(rr(-1.36, 1.36, .55, 1.62, .14), (.72, .50, .035), 0); s.fill(rr(-1.24, 1.24, 1.72, 2.86, .20), (.03, .034, .04), 0); s.line([(0, 1.72), (0, 2.86)], (.01, .01, .012), .05, 0); s.fill(rr(-.62, .62, 2.98, 3.22, .04), (.012, .012, .014), 0); s.text(0, 3.03, .15, 'HELENSBURGH', (1., .56, .06)); s.fill(rr(-1.3, 1.3, .0, .55, .1), (.03, .03, .034), 0); s.fill(rr(-.22, .22, .30, .62, .04), (.06, .06, .065), 0)
        for g in (-1, 1): s.fill(rr(min(g * .82, g * 1.18), max(g * .82, g * 1.18), 1.22, 1.46, .06), (.03, .03, .035), 0); s.ell(g * .92, 1.34, .075, .075, (.93, .94, .95), 0); s.ell(g * 1.08, 1.34, .06, .06, (.75, .05, .04), 0); s.line([(g * .25, 1.78), (g * .72, 2.30)], (.01, .01, .012), .03, 0)
    else: s.fill(rr(-.62, .62, .75, 2.9, .05), (.02, .02, .022), 0)
    s.at('r', -W / 2, W / 2, 0, YT); s.fill([(-2, 0), (2, 0), (2, YT), (-2, YT)], (.05, .05, .055), 0); s.fill(rr(-.62, .62, .75, 2.9, .05), (.02, .02, .022), 0)
    s.at('t', 0, L, -W / 2, W / 2); s.fill([(0, -2), (L, -2), (L, 2), (0, 2)], (.20, .205, .215), 0); [s.fill(rr(a, a + 2.2, -.8, .8, .06), (.27, .275, .285), 0) for a in (2., 8.6, 15.)]; [s.line([(x, -1.3), (x, 1.3)], (.12, .12, .13), .03, 0) for x in np.arange(1, L, 1.6)]
    s.at('gl', 0, 1, 0, 1); s.fill([(0, 0), (1, 0), (1, 1), (0, 1)], (.09, .10, .115), 0); s.at('white', 0, 1, 0, 1); s.fill([(0, 0), (1, 0), (1, 1), (0, 1)], (1, 1, 1), 0)
    im, a_ = s.arr(s.c), s.arr(s.m)[..., 0]; UV_ = {k: UVR(k) for k in R}; kit.WC = ((UV_['white'][0] + UV_['white'][2]) / 2, (UV_['white'][1] + UV_['white'][3]) / 2); m = kit.M('lo'); k0 = dict(part=SKIN, tint=0, rough=.32, spec=.05)
    X = np.unique(np.concatenate([[0, L], np.linspace(.5, L - 2.2, 10), ([L - 1.8, L - 1.3, L - .9, L - .6, L - .35, L - .15, L - .04] if cab else [L - .5])]))
    def ring(x):
        d = L - x; e = 1 - (max(0, 1 - d / 1.0) ** 2.4 * .16 if cab else 0); top = H - (max(0, 1 - d / 1.7) ** 2 * .85 if cab else 0); w = W / 2 * e; f = lambda y: y if y < 1.7 else 1.7 + (y - 1.7) * (top - 1.7) / (H - 1.7); return [(.62, w * .97), (.85, w), (1.6, w), (f(2.4), w * .995), (f(2.95), w * .965), (f(3.25), w * .88), (f(3.46), w * .68), (f(3.58), w * .36), (f(3.62), 0)]
    sl_ = lambda x, y: x - (max(0, y - 1.6) / 2. * .85 * max(0, 1 - (L - x) / 1.4) if cab else 0)
    A = np.array([[(sl_(x, y) - L / 2, y, z) for y, z in ring(x)] for x in X]); n = len(A); full = np.concatenate([A, (A * [1, 1, -1])[:, ::-1][:, 1:]], 1); K = full.shape[1]; P = full.reshape(-1, 3); q = (np.arange(n - 1)[:, None] * K + np.arange(K - 1)).ravel(); I = np.concatenate([np.stack([q, q + K, q + K + 1], 1), np.stack([q, q + K + 1, q + 1], 1)]); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); mid = P[I].mean(1)
    if (fn[:, 1] * (np.abs(mid[:, 2]) < .3)).sum() < 0: I = I[:, ::-1]; fn = -fn
    N = np.zeros_like(P); [np.add.at(N, I[:, z], fn) for z in range(3)]; N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; u = fn / (np.linalg.norm(fn, axis=1)[:, None] + 1e-9); tp = u[:, 1] > .72; sr = ~tp & (mid[:, 2] > 0); sl = ~tp & (mid[:, 2] <= 0)
    for sel, k, f in ((sr, 's', lambda p: ((p[:, 0] + L / 2) / L, p[:, 1] / YT)), (sl, 'n', lambda p: ((p[:, 0] + L / 2) / L, p[:, 1] / YT)), (tp, 't', lambda p: ((p[:, 0] + L / 2) / L, .5 + p[:, 2] / W))):
        t = I[sel]; z, inv = np.unique(t, return_inverse=True); len(t) and m.add(P[z], N[z], V(UV_[k], *f(P[z])), (1, 1, 1), inv.reshape(-1, 3), **k0)
    for e in (0, -1):
        z = full[e]; p = np.vstack([z, [[z[:, 0].mean(), z[:, 1].mean(), 0]]]); uv, sg = (UV_['r'], 1) if e == 0 else (UV_['f'], -1); t = [[i, (i + 1) % K, K] for i in range(K)]; f = np.cross(p[t[2][1]] - p[t[2][0]], p[t[2][2]] - p[t[2][0]]); t = t if f[0] * (-1 if e == 0 else 1) > 0 else [x[::-1] for x in t]; m.add(p, (-1 if e == 0 else 1, .15 if e else 0, 0), V(uv, .5 + sg * p[:, 2] / W, p[:, 1] / YT), (1, 1, 1), t, **k0)
    D = (.014, .014, .015); m.quad([(-L / 2, .63, W / 2 - .05), (-L / 2, .63, -W / 2 + .05), (L / 2 - .3, .63, -W / 2 + .05), (L / 2 - .3, .63, W / 2 - .05)], D)
    for x in (2.9, L - 3.1):                                                    # bogies: frames and wheels
        for g in (-1, 1):
            z0, z1 = sorted((g * .78, g * 1.12)); m.box(x - 1.65 - L / 2, x + 1.65 - L / 2, .34, .70, z0, z1, (.045, .045, .05), rough=.8)
            for a in (-1.2, 1.2): m.cyl((x + a - L / 2, .40, g * .66), (x + a - L / 2, .40, g * .80), .40, .40, (.10, .095, .09), 14, rough=.5)
    m.box(6.8 - L / 2, 12.4 - L / 2, .22, .64, -1.1, 1.1, (.05, .05, .055), rough=.8)
    if not cab: [m.box(L / 2 - 9.2 + a, L / 2 - 9.1 + a, 3.6, 3.75, -.5, .5, (.05, .05, .05)) for a in (0, 1.2)]; m.cyl((-.4, 3.7, .0), (.7, 4.30, 0), .03, .03, (.05, .05, .05), 5); m.cyl((.7, 4.30, 0), (-.2, 4.78, 0), .03, .03, (.05, .05, .05), 5); m.box(-.32, -.1, 4.74, 4.80, -.85, .85, (.05, .05, .05))
    lens = lambda code, p, col: m.quad(np.array(p, float), col, part=GLOW, ao=code / 255.); zz = lambda y: W / 2 * (1 if y < 1.8 else .992) + .012
    for sg in (1, -1):
        rg = np.random.default_rng(3 + sg)
        for a0, a1 in wins + [(a + .12, a + .54) for a, b in D_] + [(b - .54, b - .12) for a, b in D_]:
            y0, y1 = 1.74, 2.68; x0, x1 = a0 + .05 - L / 2, a1 - .05 - L / 2; z0, z1 = zz(y0) * sg, zz(y1) * sg; q = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)]; lens(5, q if sg > 0 else q[::-1], (.95, .93, .82))
            if a1 - a0 > 1:
                for c in np.arange(x0 + .32, x1 - .1, .62):
                    e = .012 * sg; b_ = [(c - .20, y0, z0 + e), (c + .20, y0, z0 + e), (c + .17, y0 + .32, z0 + e), (c - .20, y0 + .36, z0 + e)]; m.quad(b_ if sg > 0 else b_[::-1], (.03, .05, .11), rough=.8)
                    if rg.random() < .5: h_ = [(c - .11, y0 + .2, z0 + 2 * e), (c + .12, y0 + .2, z0 + 2 * e), (c + .10, y0 + .52, z0 + 2 * e), (c + .02, y0 + .60, z0 + 2 * e), (c - .06, y0 + .58, z0 + 2 * e), (c - .11, y0 + .46, z0 + 2 * e)]; h_ = h_ if sg > 0 else h_[::-1]; m.add(h_, (0, 0, sg), None, (.035, .03, .03), [[0, i, i + 1] for i in range(1, 5)], rough=.9)
    if cab:
        fx = L / 2 - .02
        for g in (-1, 1): lens(1, [(fx, 1.26, g * .92 + .075), (fx, 1.26, g * .92 - .075), (fx, 1.42, g * .92 - .075), (fx, 1.42, g * .92 + .075)], (1., .96, .88))
    buf = bytearray(); P, N, T, C, Q, Lx, I = m.arr(); I = np.asarray(I, int); c = len(P); v = np.zeros(c, dtype=[('p', '<f4', 3), ('n', 'i1', 4), ('t', '<u2', 2), ('c', 'u1', 4), ('q', 'u1', 4), ('l', '<f4', 2)]); tw = lambda q: np.stack([-q[:, 2], q[:, 1], q[:, 0]], 1); v['p'] = tw(P) * S; v['n'][:, :3] = np.round(tw(N) * 127); v['t'] = np.round(np.clip(T, 0, 1) * 65535); v['c'] = np.round(np.sqrt(np.clip(C, 0, 1)) * 255); v['c'][:, 3] = np.round(C[:, 3] * 255); v['q'] = np.round(np.clip(Q, 0, 1) * 255); v['q'][:, 2] = np.round(Q[:, 2] * 16); v['l'] = Lx; buf += v.tobytes(); b_ = len(buf); buf += I.astype('<u2').tobytes(); H_ = {'lo': [0, c, b_, int(I.size), 0]}; img = {}
    for nm, x, q in (('rgb', im, 88), ('a', a_, 86)):
        while len(buf) % 4: buf.append(0)
        e = cv2.imencode('.webp', x, [cv2.IMWRITE_WEBP_QUALITY, q])[1].tobytes(); img[nm] = [len(buf), len(e)]; buf += e
    k = 'train' if cab else 'trainm'; meta = dict(L=round(L * S, 4), W=round(W * S, 4), r=round(.4 * S, 4), ax=[round((x - L / 2) * S, 4) for x in (2.9, L - 3.1)], track=.5, bonnet=.1, boot=.1, top=round(H * S, 4), shell=0); h = json.dumps(dict(m=H_, img=img, meta=meta), separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); z = gzip.compress(np.uint32([len(h)]).tobytes() + h + bytes(buf), 9); open(OUT + f'v_{k}.bin', 'wb').write(z); cv2.imwrite(f'/tmp/skin_{k}.png', im); print(k, len(z) // 1024, 'KB', I.size // 3, meta)
car(True); car(False)
