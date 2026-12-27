import sys, os, subprocess, time
from base import *
TILES = [(i, j) for i in range(NX) for j in range(NZ) if FULL.intersection(sbox(X0 + i * TS, Z0 + j * TS, X0 + i * TS + TS, Z0 + j * TS + TS)).area > 60]
def one(a):
    os.environ['MODE'] = a[0]; import tile; ok = []
    for I, J in a[1]:
        try: tile.generate(I, J)
        except Exception: import traceback; print('FAIL', I, J); traceback.print_exc()
if __name__ == '__main__':
    import multiprocessing as mp; m = sys.argv[1]; T = [tuple(map(int, a.split(','))) for a in sys.argv[2:]] or TILES; print(len(T), 'tiles'); os.environ['MODE'] = m
    ps = [mp.get_context('spawn').Process(target=one, args=((m, T[k::2]),)) for k in range(2)]; [p.start() for p in ps]; [p.join() for p in ps]
