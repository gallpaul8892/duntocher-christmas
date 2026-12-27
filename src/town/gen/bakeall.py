import sys, os, subprocess
from genall import TILES
if __name__ == '__main__':
    m = sys.argv[1]; fast = ['fast'] if 'fast' in sys.argv else []; T = [tuple(map(int, a.split(','))) for a in sys.argv[2:] if ',' in a] or TILES
    e = {**os.environ, 'MODE': m}; T = sorted(T, key=lambda t: ((t[0] - 4) ** 2 + (t[1] - 6) ** 2) // 9 * 1000 + t[0] * 10 + t[1]); ps = [subprocess.Popen([sys.executable, 'bake2.py', *fast, *[f'{i},{j}' for i, j in t]], env=e) for t in (T[::2], T[1::2])]; [p.wait() for p in ps]; print('done')
