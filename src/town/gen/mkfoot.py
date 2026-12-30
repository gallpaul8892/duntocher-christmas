"""Where a bridge deck comes down to the street, the street goes on underneath it: its road and pavements run on under the first few steps of the deck, so no kerb, grass, hedge or wall crosses the way on. tmp/deckfoot.pkl. python3 mkfoot.py"""
import sys, os, pickle; f_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tmp', 'deckfoot.pkl'); [os.path.exists(q) and os.remove(q) for q in (f_, f_.replace('deckfoot', 'ground2'), f_.replace('deckfoot', 'hard2'))]
from base import *; import hgt, cbspan as SP; from cbdeck import deck_of, TWIN
from shapely.ops import substring
R_, P_, H_ = [], [], []
for b in SP.BRIDGES:
    if b['k'] == 'rail': continue
    l = b['l']; dd, yy = zip(*deck_of(b)); L = l.length; t = np.arange(.25, L, .5); c = np.array([l.interpolate(v).coords[0][:2] for v in t]); gap = np.interp(t, dd, yy) - hgt.hh(c); low = gap < 2.6; ends = np.minimum(t, L - t) < 5.; hw = min(b['half'], 1.) if b['k'] == 'foot' else b['half']
    for v, lo, e in zip(t, low, ends):
        if lo: s = substring(l, max(0, v - .3), min(L, v + .3)); H_.append(s.buffer(hw + .35, cap_style=2)); b['k'] == 'road' and b['id'] not in TWIN and e and (R_.append(s.buffer(b['w'], cap_style=2)), P_.append(s.buffer(hw, cap_style=2)))
    for e in (0., 1.):                                                          # and a step or two of open ground before it
        p, q = (np.array(l.interpolate(d).coords[0][:2]) for d in ((0, min(1., L / 2)) if e == 0 else (L, max(L - 1., L / 2)))); u = (p - q) / np.linalg.norm(p - q); H_.append(LineString([p - u * .3, p + u * (4.5 if b['k'] == 'foot' else 3.)]).buffer(hw + (.65 if b['k'] == 'foot' else .3), cap_style=2))
u = lambda L: unary_union(L).buffer(.06).buffer(-.05); o = dict(R=u(R_), P=u(P_), H=u(H_)); pickle.dump(o, open(f_, 'wb')); print({k: round(v.area) for k, v in o.items()}, len(SP.BRIDGES), 'bridges')
os.path.exists(TMP + 'ground2.pkl') and os.remove(TMP + 'ground2.pkl')
