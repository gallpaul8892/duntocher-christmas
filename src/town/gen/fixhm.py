"""finished tiles whose height picture has holes (over water, past the edge of the ground): fills them with the lie of the land. python3 fixhm.py <folder>  Safe to run twice."""
import sys, os, gzip, json, glob, numpy as np, cv2
O = sys.argv[1]; sys.argv = sys.argv[:1]
import hgt; from pack import dz, un
n_ = 0
for f in sorted(glob.glob(O + '/t_*_*_[nd].bin')):
    z = gzip.decompress(open(f, 'rb').read()); hl = int(np.frombuffer(z[:4], np.uint32)[0]); H = json.loads(z[4:4 + hl]); b = bytearray(z[4 + hl:])
    if 'hm' not in H: continue
    n, o = H['hm']; h = un(bytes(b), o, n * n, 1, np.uint16).reshape(n, n); hb = H.get('hb', -20); y = h / 500. + hb; g = H['g']; u = (np.arange(n) + .5) / n / g[2]; X = np.stack(np.meshgrid(g[0] + u, g[1] + u), -1).reshape(-1, 2); t = hgt.hh(X).reshape(n, n)
    seed = (np.abs(y) < .005) & (np.abs(t) > .6)
    if not seed.any(): continue
    bad = cv2.dilate(seed.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (np.abs(y - t) > .12); y[bad] = t[bad]; b[o:o + n * n * 2] = dz(np.clip(np.round((y - hb) * 500 / 2) * 2, 0, 65534).astype(np.uint16).reshape(-1, 1)); n_ += 1
    open(f, 'wb').write(gzip.compress(z[:4 + hl] + bytes(b), 9))
print('heights mended in', n_, 'tiles')
