"""Everything you can bump into, town-wide, from the last run: lets a tile see what stands just over its edge. python3 solids.py"""
from base import *; import glob
def gather():
    out = {}
    import os; N = {}
    for f in glob.glob(TMP + 'g_*_[nd].pkl'):                                       # day or night, whichever was made last: the night tiles lag behind until December
        k = f[:-5]; N[k] = max([N.get(k, f), f], key=os.path.getmtime)
    N = list(N.values())
    for f in sorted(N):
        d = pickle.load(open(f, 'rb')); cars = np.array([[i[1], i[3]] for i in d['inst'] if i[0].startswith('car_')] or [[1e9, 1e9]]); L = []
        for s in d['solids']:
            c = np.mean(s, 0)
            if len(s) > 2 and np.hypot(*(cars - c).T).min() < .06: continue
            L.append(s)
        out[d['I'], d['J']] = L
    pickle.dump(out, open(TMP + 'solids_all.pkl', 'wb')); print(len(out), 'tiles', sum(map(len, out.values())))
if __name__ == '__main__': gather()
