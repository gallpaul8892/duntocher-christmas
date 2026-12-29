"""Finished tiles, squeezed: the same picture in about two thirds of the bytes. python3 pack.py [n|d] [i,j ...]  Safe to run twice."""
import sys, os, gzip, json, glob, numpy as np, cv2, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path += [HERE, os.path.dirname(HERE), HERE + '/../../real/src']; OUT = os.environ.get('OUTD') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/out/'; TMP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tmp/'
def dz(a):
    a = np.ascontiguousarray(a); a = a.reshape(len(a), -1); w = a.dtype.itemsize; u = a.view({1: np.uint8, 2: np.uint16, 4: np.uint32}[w]).astype(np.int64); d = np.diff(u, axis=0, prepend=0) & ((1 << 8 * w) - 1); d = d.astype({1: np.uint8, 2: np.uint16, 4: np.uint32}[w]); return b''.join(((d[:, k] >> (8 * b)) & 255).astype(np.uint8).tobytes() for k in range(d.shape[1]) for b in range(w))
def un(b, o, n, c, t):
    w = np.dtype(t).itemsize; q = np.frombuffer(b, np.uint8, n * c * w, o).reshape(c, w, n).astype(np.uint64); v = sum(q[:, i] << np.uint64(8 * i) for i in range(w)); v = np.cumsum(v, axis=1) & np.uint64((1 << 8 * w) - 1); return v.T.astype({1: np.uint8, 2: np.uint16, 4: np.uint32}[w]).copy().view(t).reshape(n, c)
import zlib; sz = lambda b: len(zlib.compress(b, 6))
WORLD = {'grass', 'pave2', 'road', 'tar', 'mud', 'slab', 'chips', 'mono', 'pitch'}
def morton(x, z):
    f = lambda v: sum(((v >> i) & 1) << (2 * i) for i in range(10)); return f(x) | f(z) << 1
def pack(f, decks):
    z = gzip.decompress(open(f, 'rb').read()); hl = int(np.frombuffer(z[:4], np.uint32)[0]); H = json.loads(z[4:4 + hl]); b = z[4 + hl:]
    if H.get('pk'): return None
    buf = bytearray()
    def put(x):
        while len(buf) % 4: buf.append(0)
        o = len(buf); buf.extend(x); return o
    lo = np.array(H['lo']); SCL = 160.
    for k, m in H['mesh'].items():
        nv, p, nr, uv, c, l, ix, ni, w = m; P = un(b, p, nv, 4, np.uint16); N = un(b, nr, nv, 4, np.int8); T = un(b, uv, nv, 2, np.float32); C = un(b, c, nv, 4, np.uint8); A = un(b, l, nv, 4, np.uint16); I = un(b, ix, ni, 1, np.uint32 if w else np.uint16).astype(np.int64).reshape(-1, 3); P[:, [0, 2]] = np.minimum(65534, (P[:, [0, 2]].astype(int) + 1) & ~1)
        X = lo + P[:, :3] / 65535. * SCL; wd = k in WORLD and np.mean((np.abs(T[:, 0] - X[:, 0]) < .02) & (np.abs(T[:, 1] + X[:, 2]) < .02)) > .93; best = None
        for order in (0, 1):
            J = I
            if order: cx = P[I].mean(1).astype(int) >> 6; J = I[np.argsort(morton(cx[:, 0], cx[:, 2]), kind='stable')]
            fl = J.ravel(); u, first = np.unique(fl, return_index=True); perm = u[np.argsort(first)]; inv = np.empty(nv, int); inv[:] = 0; inv[perm] = np.arange(len(perm)); K = inv[J].ravel().astype(np.uint32 if len(perm) > 65535 else np.uint16); parts = [dz(P[perm]), dz(N[perm]), None if wd else dz((np.round(T[perm] * 256) / 256).astype(np.float32)), dz(C[perm]), dz(A[perm]), dz(K.reshape(-1, 1))]; s = sum(sz(q) for q in parts if q)
            if best is None or s < best[0]: best = (s, parts, len(perm), len(K), int(len(perm) > 65535))
        s, parts, nv2, ni2, w2 = best; o = [put(q) if q else -1 for q in parts]; H['mesh'][k] = [nv2, o[0], o[1], o[2], o[3], o[4], o[5], ni2, w2]
    for n, (o, c) in H.get('inst', {}).items():
        q = np.frombuffer(b, np.uint8, c * 64, o).copy(); F = q.view(np.float32).reshape(c, 16); G = q.view(np.int16).reshape(c, 32); r = lambda v, k: np.round(v * k) / k; F[:, [0, 2]] = r(F[:, [0, 2]], 512); F[:, 1] = r(F[:, 1], 1024); F[:, 3:6] = r(F[:, 3:6], 4096); F[:, 6:8] = r(F[:, 6:8], 1024);
        G[:, 20:] = np.clip(np.round(G[:, 20:] / 8.) * 8, -32768, 32760); x, zz = F[:, 0].copy(), F[:, 2].copy(); od = np.argsort(morton(((x - x.min()) * 4).astype(int), ((zz - zz.min()) * 4).astype(int)), kind='stable'); R = q.reshape(c, 64)[od]; h = dz(R.view(np.uint16).reshape(c, 32)); H['inst'][n] = [put(h), c]
    if 'bulb' in H: o, c = H['bulb']; q = np.frombuffer(b, np.uint8, c * 16, o).copy(); F = q.view(np.float32).reshape(c, 4); F[:, :3] = np.round(F[:, :3] * 1024) / 1024; H['bulb'] = [put(dz(q.view(np.uint16).reshape(c, 8))), c]
    n, o = H['hm']; h = un(b, o, n * n, 1, np.uint16).reshape(n, n).astype(np.float32)
    if n > 160 and not decks: m = 152; g = (np.arange(m, dtype=np.float32) + .5) * n / m - .5; mx, my = np.meshgrid(g, g); h = cv2.remap(h, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); n = m
    H['hm'] = [n, put(dz((np.round(h / 2) * 2).clip(0, 65534).astype(np.uint16).reshape(-1, 1)))]
    if 'tuft' in H: o, c = H['tuft']; H['tuft'] = [put(b[o:o + c * 16]), c]
    for k, (o, c) in H['img'].items():
        d = b[o:o + c]
        if k == 'la' and c > 9000: im = cv2.imdecode(np.frombuffer(d, np.uint8), cv2.IMREAD_UNCHANGED); e = cv2.imencode('.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 74])[1].tobytes(); d = e if len(e) < c * .97 else d
        H['img'][k] = [put(d), len(d)]
    H['pk'] = 1; head = json.dumps(H, separators=(',', ':')).encode(); head += b' ' * (-(len(head) + 4) % 4); return gzip.compress(np.uint32([len(head)]).tobytes() + head + bytes(buf), 9)
def one(f):
    n = os.path.basename(f)[2:-6].split('_'); g = TMP + f'g_{n[0]}_{n[1]}_n.pkl'; d = bool(pickle.load(open(g, 'rb')).get('decks')) if os.path.exists(g) else True; r = pack(f, d); a = os.path.getsize(f)
    if r is None: return (f, a, a)
    if '--dry' not in sys.argv: open(f, 'wb').write(r)
    return (f, a, len(r))
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; M = [x for x in a if x in 'nd'] or ['n', 'd']; T = [x.replace(',', '_') for x in a if ',' in x]; F = [OUT + f't_{t}_{m}.bin' for t in T for m in M] if T else [f for m in M for f in sorted(glob.glob(OUT + f't_*_{m}.bin'))]; F = [f for f in F if os.path.exists(f)]
    import multiprocessing as mp
    with mp.Pool(2) as p: R = p.map(one, F, chunksize=4)
    print(len(R), 'tiles', sum(r[1] for r in R) // 1024, '->', sum(r[2] for r in R) // 1024, 'KB')
