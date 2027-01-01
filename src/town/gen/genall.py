import sys, os, subprocess, time
from base import *
import stage; TILES = stage.TILES
def one(a):
    os.environ['MODE'] = a[0]; import tile; ok = []
    for I, J in a[1]:
        try: tile.generate(I, J)
        except Exception: import traceback; print('FAIL', I, J); traceback.print_exc()
if __name__ == '__main__':
    import multiprocessing as mp; m = sys.argv[1]; T = [tuple(map(int, a.split(','))) for a in sys.argv[2:]] or TILES; print(len(T), 'tiles'); os.environ['MODE'] = m
    from concurrent.futures import ThreadPoolExecutor as TP; C = [T[i:i + 14] for i in range(0, len(T), 14)]      # a fresh worker every fourteen tiles, so memory doesn't creep up
    def go(c): p = mp.get_context('spawn').Process(target=one, args=((m, c),)); p.start(); p.join(); p.exitcode and print('FAIL worker', p.exitcode, c)
    with TP(2) as ex: list(ex.map(go, C))
