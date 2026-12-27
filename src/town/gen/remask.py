"""small repairs to finished tiles, without baking the light again: snow and ruts redrawn (night), hedges leaning with the slope. python3 remask.py night|day k n"""
import sys, os; os.environ['MODE'] = sys.argv[1]; k0, k1 = int(sys.argv[2]), int(sys.argv[3]); ONLY = [tuple(map(int, a.split(','))) for a in sys.argv[4:]]; sys.argv = sys.argv[:1]
from bake2 import *; from genall import TILES
class Q: pass
from shapely import contains_xy; _G = ground_polys(); HARD = unary_union([_G['PAVE'], _G['ROAD']]).buffer(.35)
lo = lambda k: cv2.resize(k, (144 * 102 // 96, 144 * 102 // 96), interpolation=cv2.INTER_AREA)
for I, J in ONLY or TILES[k0::k1]:
    f = OUT + f't_{I}_{J}_{M_}.bin'
    if not os.path.exists(f): continue
    z = gzip.decompress(open(f, 'rb').read()); hl = int(np.frombuffer(z[:4], np.uint32)[0]); H = json.loads(z[4:4 + hl]); buf = bytearray(z[4 + hl:]); note = ''
    if 'hedge' in H.get('inst', {}):
        o, c = H['inst']['hedge']; q = np.frombuffer(bytes(buf[o:o + c * 64]), np.float32).reshape(c, 16).copy(); d = .6; up = hgt.hh(np.stack([q[:, 0] + q[:, 4] * d, q[:, 2] + q[:, 5] * d], 1)) - hgt.hh(np.stack([q[:, 0] - q[:, 4] * d, q[:, 2] - q[:, 5] * d], 1)); new = np.abs(q[:, 3]) * np.where(up < 0, -1, 1); note = f'hedges turned {int((np.sign(new) != np.sign(q[:, 3])).sum())}/{c}'; q[:, 3] = new; buf[o:o + c * 64] = q.tobytes()
    if 'rock' in H.get('inst', {}):                                          # no boulders on the pavement
        o, c = H['inst']['rock']; q = np.frombuffer(bytes(buf[o:o + c * 64]), np.float32).reshape(c, 16).copy(); bad = contains_xy(HARD, q[:, 0], q[:, 2]) & (q[:, 6] > 0); q[bad, 6:8] = 0; buf[o:o + c * 64] = q.tobytes(); note += f' rocks off {int(bad.sum())}/{c}'
    if NIGHT and 'hedge' in H.get('inst', {}) and 'bulb' in H:                # lights on a hedge sit on its snow, and do not burn a hole in it
        o, c = H['inst']['hedge']; w = np.frombuffer(bytes(buf[o:o + c * 64]), np.int16).reshape(c, 32).copy(); dc = w[:, [23, 27, 31]].max(1) / 32767 * 3; k = np.minimum(1, .85 / np.maximum(dc, 1e-3)); k = np.where(k < 1, k ** .85, 1); w[:, 20:] = np.round(w[:, 20:] * k[:, None]); buf[o:o + c * 64] = w.tobytes(); q = np.frombuffer(w.tobytes(), np.float32).reshape(c, 16); o, c = H['bulb']; b = np.frombuffer(bytes(buf[o:o + c * 16]), np.float32).reshape(c, 4).copy(); d, i = cKDTree(q[:, [0, 2]]).query(b[:, [0, 2]]); along = (b[:, 0] - q[i, 0]) * q[i, 4] + (b[:, 2] - q[i, 2]) * q[i, 5]; across = (b[:, 0] - q[i, 0]) * -q[i, 5] + (b[:, 2] - q[i, 2]) * q[i, 4]; top = q[i, 1] + q[i, 3] * along + q[i, 7]; ok = (np.abs(along) < q[i, 6] * .56) & (np.abs(across) < .24) & (np.abs(b[:, 1] - top) < .14); b[ok, 1] = top[ok] + .155 - .20 * (np.abs(across[ok]) / .245) ** 2; buf[o:o + c * 16] = b.tobytes(); note += f' bulbs {int(ok.sum())} dimmed {int((k < 1).sum())}'
    if NIGHT:
        g = load(I, J); s = Q(); s.nb = [d for d in (load(I + a, J + b) for a in (-1, 0, 1) for b in (-1, 0, 1)) if d is not None]; GL = TS + 2 * GM; m = mask(s, g, X0 + I * TS - GM, Z0 + J * TS - GM, GL, GPX).astype(np.float32); im = webp(u8(m)[..., ::-1], 76); a, n = H['img']['mk']; buf[a:a + n] = bytes(n)
        if len(im) <= n: buf[a:a + len(im)] = im
        else:
            while len(buf) % 4: buf.append(0)
            a = len(buf); buf.extend(im)
        H['img']['mk'] = [a, len(im)]; p = TMP + f'far_{I}_{J}_n.pkl'; d = pickle.load(open(p, 'rb')); d['mk'] = lo(m); pickle.dump(d, open(p, 'wb'))
    head = json.dumps(H, separators=(',', ':')).encode(); head += b' ' * (-(len(head) + 4) % 4); open(f, 'wb').write(gzip.compress(np.uint32([len(head)]).tobytes() + head + bytes(buf), 9)); print(I, J, note, os.path.getsize(f) // 1024, 'KB', flush=True)
