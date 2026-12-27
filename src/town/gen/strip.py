"""Run the old street once per look and keep what it made: python3 strip.py ; MODE=night python3 strip.py"""
import os, sys, pickle
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../real/src'); os.chdir(H + '/../../real/src')
os.environ['TOWN'] = '1'          # no stand-in houses round the edges: the real neighbours are built now
import runpy; g = runpy.run_path('street.py'); T = H + '/../tmp/'; n = os.environ.get('MODE') == 'night'
if not n: pickle.dump(dict(ROAD=g['ROAD'], PAVE=g['PAVE']), open(T + 'strip_ground.pkl', 'wb'))
W = g['W']; pickle.dump(dict(m={k: v.__dict__ for k, v in W.m.items() if k not in ('road', 'pave', 'grass')}, occ=W.occ[g['GOCC']:], boxes=W.boxes, lamps=W.lamps, emit=W.emit, doors=W.doors, trees=g['TREES'], bush=g['BUSH'], ball=getattr(W, 'leafball', [])), open(T + ('strip_n.pkl' if n else 'strip_d.pkl'), 'wb')); print('ok', {k: v.n for k, v in W.m.items()})
