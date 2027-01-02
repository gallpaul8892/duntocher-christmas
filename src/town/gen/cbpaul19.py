# ================================================= Old Kilpatrick against street pictures, 2 January (exec'd after cbpaul18.py)
def l_lock19(wht):
    def g(c):
        """new flats by the canal: six floors, brown-grey brick and white render, tall dark slots of windows, flat roofed"""
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); BR, WH, DK = (.335, .270, .215), (.60, .60, .585), (.045, .047, .052); H = 17.4; f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', BR, dens=(7, 7, 7, 7), y=y); fh = 2.85; c.wall = BR
        for i, q in enumerate(f):
            q.zone(0, 0, q.W, lo + .4, 'plain', (.20, .19, .18)); n = max(2, round(q.W / 4.6)); g_ = q.W / n
            for k in range(n):
                u = k * g_; w_ = (k + i + wht) % 2 == 0; w_ and q.zone(u, lo + .4, u + g_, lo + H, 'harl', WH)
                for p, w in ((.28, 1.0), (.70, 1.5)):
                    x = u + g_ * p; p < .5 and q.zone(x - w / 2 - .05, lo + .6, x + w / 2 + .05, lo + H - .7, 'clad', DK)
                    for j in range(6): window(c, q, x - w / 2, lo + .75 + j * fh, w, 1.75 if p < .5 else 1.35, 'win1' if w < 1.2 else 'win2', r.choice(['live', 'bed', 'kit']), DK)
            q.box('trim', -.06, q.W + .06, lo + H - .22, lo + H + .05, 0, .07, (.24, .24, .245), .3, 'flrtu', dens=6)
        fin(f); flat(c, f, lo + H - .35, .3, (.24, .24, .245)); k, _, l2 = c.box4((a0 + a1) / 2 - 2.5, (a0 + a1) / 2 + 2.5, (t0 + t1) / 2 - 2, (t0 + t1) / 2 + 2, H + 2.3, 'clad', DK, dens=(4, 4, 4, 4), y=y); [q.holes.append((0, 0, q.W, l2 + H - .3)) for q in k]; fin(k); flat(c, k, l2 + H + 2.2, .05, DK); return c
    return g
LANDM[1228728435] = l_lock19(0); LANDM[1228728436] = l_lock19(1)
_h19, _d19 = cbtown.cblooks._h, cbtown.cblooks._d
cbtown.cblooks.TAB.setdefault('#id', {}).update({**{i: _d19('b58f68', 'ad8760', rm='tile', rc=[(.115, .092, .076)], cm=None, base=(.20, .15, .11), porch=.0, can=.55) for i in (1197463271, 1197463272, 1197463273, 1197463274, 1197463275)}, 1197459747: _h19('dba695', 'dba695', rm='tile', rc=[(.215, .090, .060)], cm='brick', cc=(.25, .12, .08), porch=.1, can=.5), 1197459748: _h19('c29c78', 'c29c78', rm='tile', rc=[(.215, .090, .060)], cm='brick', cc=(.25, .12, .08), porch=.1, can=.5)})
