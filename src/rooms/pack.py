"""Puts the hundred and eighty small room files on a few dozen shelves: files that are wanted together travel together.
python3 rooms/pack.py [how many shelves]   reads rooms/out, writes rooms/ship and src/08d-shelves.js"""
import os, sys, json, gzip, glob, shutil, hashlib, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); O, D = H + '/out/', H + '/ship/'; N = int(sys.argv[1]) if len(sys.argv) > 1 else 36
def head(f):
    b = open(f, 'rb').read(); b = gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b; return json.loads(b[4:4 + int(np.frombuffer(b[:4], np.uint32)[0])])
use = {}
for f in sorted(glob.glob(O + 'r_*.bin')):
    h = head(f); r = os.path.basename(f)[2:-4]
    for m in h['mats'].values():
        if m.get('p') or m.get('t'): use.setdefault(f"p_{m['p']}.bin" if m.get('p') else f"m_{m['t']}.bin", set()).add(r)
    for i in h['inst']: use.setdefault(f"p_{i['n']}.bin", set()).add(r)
sz = lambda f: os.path.getsize(O + f); G = [({f}, frozenset(u), sz(f)) for f, u in sorted(use.items())]; miss = [f for f in use if not os.path.exists(O + f)]; assert not miss, miss
byuse = {}
for fs, u, s in G: a = byuse.setdefault(u, [set(), 0]); a[0] |= fs; a[1] += s
G = [(a[0], u, a[1]) for u, a in byuse.items()]
def cost(a, b): u = a[1] | b[1]; return a[2] * len(u - a[1]) + b[2] * len(u - b[1])           # bytes sent to a room that does not want them
while len(G) > N:
    c, i, j = min((cost(G[i], G[j]), i, j) for i in range(len(G)) for j in range(i)); a, b = G[i], G[j]; G = [g for k, g in enumerate(G) if k not in (i, j)] + [(a[0] | b[0], a[1] | b[1], a[2] + b[2])]
G.append((set(os.path.basename(f) for f in glob.glob(O + 'g_*')), frozenset(['views']), 0)); shutil.rmtree(D, ignore_errors=True); os.makedirs(D); IX = {}
for fs, u, s in G:
    b = bytearray(b'shelf\0\0\0'); at = {}
    for f in sorted(fs): at[f] = [len(b), sz(f)]; b += open(O + f, 'rb').read()
    n = 'k_' + hashlib.md5(b).hexdigest()[:8] + '.bin'; open(D + n, 'wb').write(b); [IX.__setitem__(f, [n, *q]) for f, q in at.items()]
[shutil.copy(f, D) for f in glob.glob(O + 'r_*.bin')]
P = sorted({v[0] for v in IX.values()}); open(H + '/../src/08d-shelves.js', 'w').write('// where each paint, picture and piece of furniture sits: file, start, length (made by rooms/pack.py)\nconst SHELVES = ' + json.dumps({'k': P, 'f': {f: [P.index(v[0]), *v[1:]] for f, v in sorted(IX.items())}, 'e': sorted(os.path.basename(f)[3:-4] for f in glob.glob(O + 'r_e*.bin'))}, separators=(',', ':')) + ';\n')
for r in sorted({r for u in use.values() for r in u}): need = sum(sz(f) for f, u in use.items() if r in u); got = sum(os.path.getsize(D + p) for p in {IX[f][0] for f, u in use.items() if r in u}); print(f'{r}: wants {need // 1024} KB, fetches {got // 1024} KB in {len({IX[f][0] for f, u in use.items() if r in u})}')
print(len(IX), 'files on', len(P), 'shelves;', len(os.listdir(D)), 'files to ship,', sum(os.path.getsize(D + f) for f in os.listdir(D)) // 1000000, 'MB')
