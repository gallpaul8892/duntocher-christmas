# ================================================= Clydebank. Every size here is read off the laser survey as the house is built; colours and habits come from the street photographs
import cbtown
import lid as LID
SG2 = _json.load(open(TMP + 'signs2.json')) if os.path.exists(TMP + 'signs2.json') else {}
import signs2 as _S2; from scipy.spatial import cKDTree as _KD; _PK = _KD(np.array([(q[2], q[3]) for q in _S2.POI] or [(1e6, 1e6)]))
def meas(c, a0, a1, t0, t1):
    """what the survey says stands on this rectangle: storeys, eaves and ridge (metres above the ground), which way the ridge runs"""
    L, D_ = a1 - a0, t1 - t0; i = min(.8, L * .2, D_ * .2); n, m = max(4, int(L / .7)), max(4, int(D_ / .7)); A, B = np.meshgrid(np.linspace(a0 + i, a1 - i, n), np.linspace(t0 + i, t1 - i, m)); p = c.b['cen'] + c.U * (A.ravel() * S)[:, None] + c.b['d'] * (B.ravel() * S)[:, None]; h = LID.nd_at(p[:, 0], p[:, 1]); s, t = A.ravel() - (a0 + a1) / 2, B.ravel() - (t0 + t1) / 2; med = float(np.median(h)); cb = c.b['cb']
    if med < 1.7: return dict(st=cb['st'], e=cb['e'], rise=cb['rise'], hip=cb['hip'], along=True, flat=cb['flat'], med=cb['e'], new=1)
    k = h > max(1.6, .5 * med); from recon import tent; a = tent(h[k], s[k], t[k], L / 2, D_ / 2); b = tent(h[k], t[k], s[k], D_ / 2, L / 2); al = a[0] <= b[0] + .05 or L > 1.7 * D_; al = False if D_ > 1.7 * L else al; q = a if al else b; rise = q[2] - q[1]; m_ = float(np.median(h[k])); fl = (float(np.median(np.abs(h[k] - m_))) <= q[0] + .1 and rise < 1.) or rise < .5; e = m_ if fl else q[1]; from cbbld import storeys
    return dict(st=storeys(e), e=float(e), rise=float(rise), hip=float(q[4]), along=bool(al), flat=bool(fl), med=med)
def G_(v): return (v, v * .99, v * .95)
CB = {      # wall, its colours, window sizes, porches ... for each kind of two-storey house
 'cpark': dict(mat='dash', pal=[(.60, .59, .55), (.54, .53, .49), (.66, .655, .62), (.47, .455, .41)], unit=8.2, wf=1.8, wt=('win3', 'win2'), rm='slate', rc=[(.13, .11, .095), SLT, (.15, .10, .075)], porch=.06, can=.45, cm='harl', cc=(.40, .37, .32), base=(.30, .29, .27)),
 'cpost': dict(mat='dash', pal=[(.52, .48, .41), (.58, .55, .49), (.47, .43, .36), (.60, .58, .53)], unit=6.6, wf=1.9, wt=('win4', 'win2'), rm='tile', rc=[(.15, .13, .11), TBR], porch=.10, can=.6, cm='brick', cc=(.30, .17, .11), base=(.24, .22, .20)),
 'cbrown': dict(mat='dash', pal=[(.34, .245, .145), (.39, .30, .20), (.31, .235, .155), (.52, .47, .38)], unit=6.4, wf=2.0, wt=('win4', 'win3'), rm='tile', rc=[TBR, (.13, .11, .09)], porch=.35, can=.5, cm='brick', cc=(.29, .15, .10), base=(.20, .17, .14)),
 'csteel': dict(mat='clad', pal=[(.50, .575, .505), (.53, .59, .525), (.47, .55, .50)], unit=7.2, wf=2.3, wt=('win4', 'win2'), rm='tile', rc=[(.56, .56, .54)], porch=.0, can=.8, cm='brick', cc=(.16, .11, .085), low=('dash', (.50, .45, .37), 2.62), base=(.25, .22, .18)),
 'cnewb': dict(mat='harl', pal=[(.55, .54, .51), (.60, .585, .54), (.50, .47, .41), (.42, .24, .15)], unit=6.2, wf=2.0, wt=('win3', 'win2'), rm='tile', rc=[TRD, TBR], porch=.55, can=.5, pm=('brick', (.36, .15, .095)), cm=None, cc=None, base=(.30, .15, .10)),
 'cbuff': dict(mat='brick', pal=[(.47, .33, .24), (.50, .37, .27), (.43, .27, .19), (.52, .40, .30)], unit=6.4, wf=2.0, wt=('win3', 'win2'), rm='tile', rc=[(.13, .10, .085), TBR], porch=.55, can=.6, cm=None, cc=None, base=(.33, .20, .14)),
 'cred': dict(mat='brick', pal=[(.36, .145, .085), (.39, .17, .10), (.33, .13, .08)], unit=5.6, wf=1.7, wt=('win3', 'win2'), rm='tile', rc=[(.10, .095, .095), (.12, .10, .09)], porch=.45, can=.5, pm=('harl', (.62, .61, .57)), cm=None, cc=None, base=(.24, .11, .07), fr=[UP, (.10, .105, .115)]),
 'cmcg': dict(mat='dash', pal=[(.63, .61, .55), (.57, .54, .47), (.67, .66, .63)], unit=8.0, wf=1.9, wt=('win4', 'win2'), rm='tile', rc=[(.14, .12, .105)], porch=.12, can=.5, cm='harl', cc=(.45, .42, .36), base=(.27, .25, .23)),
 'cvilla': dict(mat='harl', pal=[WHT_, (.63, .60, .53), (.68, .67, .64), (.56, .50, .41)], unit=9.5, wf=2.3, wt=('win4', 'win2'), rm='slate', rc=[SLT, TBR], porch=.25, can=.4, cm='brick', cc=(.28, .16, .11), base=(.13, .13, .135)),
 'cstone': dict(mat='rubble', pal=[(.40, .335, .235), (.36, .20, .13), (.33, .27, .18)], unit=7.6, wf=1.25, wt=('wins', 'wins'), rm='slate', rc=[SLT], porch=.0, can=.05, cm='rubble', cc=(.27, .22, .15), base=(.22, .18, .12)) }
def k_cb2(c, a0, a1, t0, t1, m, q=None):
    r = c.r; b = c.b; T_ = CB[b['kind']] if b['kind'] in CB else CB['cpost']; lk = cbtown.look(b) if b.get('cb') else {}; T_ = {**T_, **lk} if lk and not lk.get('one') else T_; T_ = {**T_, 'fr': [BRF if T_['fr'] == ['BRF'] else UP]} if T_.get('fr') in (['BRF'], ['UP']) else T_; q = q or meas(c, a0, a1, t0, t1); L, D_ = a1 - a0, t1 - t0; col = V(pick(b, T_['pal']) if r.random() < .8 else r.choice(T_['pal']), r, .05); e = min(6.6, max(4.7, q['e'] - .15)); rise = min(min(L, D_) * .55 if not q['along'] else D_ * .55, max(.7, q['rise'] + .1)); fr = r.choice(T_.get('fr', [UP, UP, UP, UP, BRF])); cc = T_['cc'] and V(T_['cc'], r); low = T_.get('low'); mat = T_['mat']
    if b['kind'] == 'cnewb' and not lk and col[0] > col[2] * 2: mat = 'brick'
    if low is None and not lk and b['kind'] in ('cpost', 'cnewb') and pick(b, [0, 0, 0, 1]): low = ('brick', V((.34, .17, .11), r), .7)
    if q['flat']: return k_cbflat2(c, a0, a1, t0, t1, m, q, mat, col, fr, low)
    pm = T_.get('pm'); gab = (not q['along']) if (L < 15 or not q['along']) else False
    f, lo, e_, rs = two_storey(c, a0, a1, t0, t1, m, mat=mat, col=col, unit=T_['unit'] if L > T_['unit'] * 1.35 else L, eaves=e, rise=rise if q['along'] else None, pitch=rise / (L / 2) if not q['along'] else rise / (D_ / 2), roofmat=T_['rm'], roofc=V(r.choice(T_['rc']), r, .08), hip=q['hip'] > .3 and q['along'], chim=('party' if L > 12 else 'one') if T_['cm'] and r.random() < .92 else None, chmat=T_['cm'] or 'brick', chcol=cc or BRND, wfront=T_['wf'], wtype=T_['wt'], low=low, porchp=T_['porch'] if m else 0, canopyp=T_['can'], frame=fr, gab=gab, base=T_['base'])
    if b['kind'] == 'cnewb' and m and L < 9.5 and r.random() < .5: garage_front(c, f[0], lo, r, pm)
def garage_front(c, F, lo, r, pm):
    pass
def k_cbflat2(c, a0, a1, t0, t1, m, q, mat, col, fr, low=None):
    """a flat-roofed two-storey block or extension"""
    r = c.r; L, D_ = a1 - a0, t1 - t0; H_ = max(4.8, min(6.6, q['e'])); f, y, lo = c.box4(a0, a1, t0, t1, H_ + .1, mat, col, dens=(8, 5, 5, 5)); F = f[0]; n = max(1, round(L / 6.4)); w = L / n; g = lo + .12; low and [z.zone(0, 0, z.W, lo + low[2], low[0], low[1]) for z in f]; [z.zone(0, 0, z.W, lo + .18, 'plain', (.22, .21, .2)) for z in f]; c.wall = col; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(n)]
    for z in (F, f[2]):
        for i in range(n):
            u = i * w; z is F and m and door(c, F, u + .6, g, wall=col) and canopy(c, F, u + 1.08, g + 2.3, 1.5, .7, TBR); window(c, z, u + w - .7 - min(2.2, w * .4), g + .8, min(2.2, w * .4), 1.3, 'win4', 'live', fr); window(c, z, u + .7, g + 3.2, 1.2, 1.2, 'win2', 'bed', fr); window(c, z, u + w - 2.6, g + 3.2, 1.8, 1.2, 'win3', 'bed', fr)
    [window(c, z, z.W * .5 - .4, g + 3.3, .8, 1.0, 'win1', 'bath', fr) for z in (f[1], f[3]) if r.random() < .6]; fin(f); over(c, f, lo + H_, .18, .24, UP)
def k_cb1(c, a0, a1, t0, t1, m, q=None):
    """bungalows"""
    r = c.r; b = c.b; q = q or meas(c, a0, a1, t0, t1); L, D_ = a1 - a0, t1 - t0; k = b['kind']; jan = k == 'cjan'
    if (a1 - a0) * (t1 - t0) < 16 and not m: return lean(c, a0, a1, t0, t1)
    if q['flat']: return lean(c, a0, a1, t0, t1)
    if b.get('cb') and m and cbtown.look(b).get('hip') and L > 6.5 and D_ > 6: q = dict(q, along=L >= D_ * .8, hip=1.)
    pal = [WHT_, (.68, .67, .64), WHT_, (.58, .50, .36)] if jan else [WHT_, (.60, .58, .53), (.50, .47, .42), (.55, .42, .30)]; col = V(r.choice(pal), r); bk = V((.33, .18, .12), r); rise = max(1.0, min(4.6, q['rise'] + .15)); lk = cbtown.look(b) if b.get('cb') else {}; lk = lk if lk.get('one') else {}; col = V(pick(b, lk['col']), r, .04) if lk else col
    if not q['along'] or (jan and L < 11.5 and m):
        return gabled1(c, a0, a1, t0, t1, m, q, col, rise, jan)
    f, lo, e, rs = one_storey(c, a0, a1, t0, t1, m, mat='harl' if jan else 'dash', col=col, roofmat=lk.get('roofmat') or ('slate' if jan else 'tile'), roofc=V(pick(b, lk['roofc']) if lk else SLT if jan else r.choice([TBR, TGR, TRD]), r, .1), hip=q['hip'] > .3, pitch=rise / (D_ / 2), bay=bool(lk['bay']) if lk else jan and r.random() < .7, dorm=rise > 2.4 and r.random() < (lk['dorm'] if lk else .75 if jan else .3), low=lk['low'] if lk and (lk.get('low') is None or lk['low'][2] > .1) else ('brick', bk, .75) if not jan and r.random() < .4 else ('plain', (.035, .036, .04), .45) if jan else None, unit=11 if L < 17 else 9.5, frame=UP if r.random() < .8 else BKF)
def gabled1(c, a0, a1, t0, t1, m, q, col, rise, jan):
    """a bungalow that turns its gable to the street; the old ones have it hung with slates and a wee attic window in it"""
    r = c.r; L, D_ = a1 - a0, t1 - t0; mat = 'harl' if jan else 'dash'; f, y, lo = c.box4(a0, a1, t0, t1, 2.8, mat, col); F, Rr, B, Lf = f; g = lo + .18; e = lo + 2.8; fr = BKF if jan and r.random() < .6 else UP; rc = V(SLT if jan else r.choice([TRD, TBR]), r, .1); c.wall = col; c.splits += [(a0, a1)]
    [z.zone(0, 0, z.W, lo + (.42 if jan else .2), 'plain', (.04, .04, .045) if jan else (.2, .19, .18)) for z in f]; fl = r.random() < .5; X = lambda u, w: L - u - w if fl else u
    if m: door(c, F, X(L * .60, .95), g, wall=col, col=r.choice([(.03, .03, .033), (.10, .02, .025), UP]) if jan else None)
    if jan and L > 8: bayw(c, F, X(L * .30 - 1.15, 2.3), g + .02, 2.3, .7, mat, col, 'slate', SLT)
    else: window(c, F, X(L * .28 - 1.0, 2.0), g + .72, 2.0, 1.35, 'win4', 'live', fr)
    L > 7.5 and window(c, F, X(L * .84 - .5, 1.0), g + .8, 1.0, 1.25, 'win1', 'bed', fr)
    for z in (Rr, Lf): [window(c, z, z.W * x - .55, g + .85, 1.1, 1.2, 'win2', us, fr) for x, us in ((.25, 'bed'), (.52, 'bath'), (.8, 'kit')) if r.random() < .75]
    door(c, B, B.W * .6, g, .9, light=False, wall=col); [window(c, B, B.W * x - .7, g + .8, 1.4, 1.25, 'win2', 'kit', fr) for x in (.25, .84)]; fin(f); gm, gc = ('slate', V((.085, .085, .092), r)) if jan else (mat, col)
    for z in (F, B): c.w.poly(gm if z is F else mat, [z.P(0, e, .012 if z is F else 0), z.P(z.W, e, .012 if z is F else 0), z.P(z.W / 2, e + rise, .012 if z is F else 0)], gc if z is F else col, dirt=.4, dens=8, off=z.off)
    if rise > 2.2: gwin(c, F, L / 2, e + .55, fr)
    l0 = roof(c, Lf, L, e, rise, .35, .28, 'slate' if jan else 'tile', rc, vcol=(.05, .05, .055) if jan else UP); gutter(c, Rr, -.28, Rr.W + .28, l0, .35); chimney(c, Lf, D_ * r.choice([.35, .6]), -L / 2 + (.0), e + rise - .5, 1.2, 1.2, .62, 'harl' if jan else 'brick', col if jan else V(BRND, r), 3 if jan else 2) if jan or r.random() < .35 else None
    pipe(c, F, .2, lo, e - .2); c.xm and c.rn.random() < .6 and eaves_lights(c, F, .3, L - .3, e - .05, .05)
def piece_kind(fn1, fn2):
    def f(c, a0, a1, t0, t1, m):
        q = meas(c, a0, a1, t0, t1); A = (a1 - a0) * (t1 - t0); fq = (cbtown.look(c.b) if c.b.get('cb') else {}).get('q')
        fk = FLK.get(c.b['id']) or {}; l5 = cbtown.look(c.b) if c.b.get('cb') else {}
        if l5.get('nf') and q['flat'] and A > 26: q.update(flat=False, rise=min(2.3, .24 * min(a1 - a0, t1 - t0)), along=(a1 - a0) >= (t1 - t0), hip=1. if l5.get('hip') else 0., e=min(q['e'], 5.25))      # new since the survey flew over, or read as flat
        if 'n' in fk and (m or A > 120): q.update(st=fk['n'], e=fk['n'] * 2.72 + .35, flat=False, rise=max(1.5, q['rise']))
        if fq and m: q.update({k_: v_ for k_, v_ in fq.items() if k_ != 'emin'}); q['e'] = max(q['e'], fq.get('emin', 0))
        if not m and A < 14: return lean(c, a0, a1, t0, t1)
        if m and c.b['kind'] not in ('cbung', 'cjan') and q['st'] < 2: q['st'] = 2; q['e'] = max(q['e'], 4.8)
        cb = c.b['cb']
        if q['flat'] and not cb['flat'] and not q.get('new') and q['st'] <= 2 and (A > 24 or q['st'] == 2): q.update(flat=False, rise=max(1.3, min(cb['rise'] * .85, min(a1 - a0, t1 - t0) * .42)), along=(a1 - a0) >= .8 * (t1 - t0), hip=0.)      # a side extension takes a roof like its neighbour's
        if q['st'] == 1: return fn1(c, a0, a1, t0, t1, m, q)
        if q['st'] == 2: return fn2(c, a0, a1, t0, t1, m, q)
        return k_cbf(c, a0, a1, t0, t1, m, q)
    return f
for _k in CB: globals()['k_' + _k] = piece_kind(k_cb1, k_cb2)
k_cbung = k_cjan = piece_kind(k_cb1, k_cb2)
TWR = {}
FLK = {}     # by street or by the map's number, from photographs: cbpaul5.py
FL = {     # blocks of flats, by street: wall, stair, balconies and so on
 'pale': dict(mat='dash', col=[(.62, .605, .56), (.57, .55, .50), (.66, .65, .62)], stair=[(.62, .605, .56), (.42, .22, .14)], roofc=[(.15, .13, .11), TBR], pitch=.42),
 'terra': dict(mat='dash', col=[(.60, .585, .53)], stair=[(.42, .155, .075)], topc=(.40, .15, .08), roofc=[(.17, .13, .11)], pitch=.42, cano='flat'),
 'brown': dict(mat='dash', col=[(.36, .30, .22), (.42, .36, .27), (.33, .285, .22)], stair=[(.30, .24, .17), (.42, .36, .27)], roofc=[TRD, TBR], pitch=.6),
 'red': dict(mat='brick', col=[(.35, .135, .08), (.38, .16, .095)], stair=[(.60, .575, .50), (.58, .50, .36)], smat='harl', proj=.35, roofc=[(.10, .095, .095)], pitch=.5, low=('brick', (.20, .10, .07), 1.0), wl=2.3),
 'mod': dict(mat='brick', col=[(.50, .42, .32), (.36, .14, .085), (.42, .30, .21), (.24, .20, .18)], stair=[(.10, .11, .12), (.62, .61, .58), (.30, .19, .12)], smat='clad', proj=.0, roofc=[(.11, .11, .115)], pitch=.34, balc=(1.2, None, 'bar'), ch=0, cano='flat', wl=2.0) }
def k_cbf(c, a0, a1, t0, t1, m, q=None):
    r = c.r; b = c.b; q = q or meas(c, a0, a1, t0, t1); n = max(2, min(8, q['st'])); L, D_ = a1 - a0, t1 - t0; k = b['kind']; sn = b['street']; sty = 'terra' if sn in ('Mossgiel Drive',) else 'red' if k == 'cred' else 'mod' if k == 'cmod' else 'brown' if sn in ('Old Dalnottar Road', 'Whitecrook Street', 'Station Road') or k == 'cbrown' else 'pale'; T_ = FL[sty]; fk = FLK.get(b['id']) or FLK.get(sn) or {}; T_ = {**T_, **fk}; sty = 'mod' if fk else sty
    if D_ > L * 1.25: return cbox(c, (a0, a1, t0, t1), q, 'flats')
    if q['flat'] and sty != 'mod' or L < 8.5: return cbox(c, (a0, a1, t0, t1), q, 'flats')
    fh = min(3.1, max(2.55, (q['e'] - .35) / n)); keep = b.get('st'); b['st'] = n; kw = {z: T_[z] for z in ('smat', 'proj', 'low', 'balc', 'ch', 'cano', 'wl', 'topm', 'oriel', 'frame', 'gablet', 'close') if z in T_}; pit = fk['pit'] if 'pit' in fk else max(.12, min(.8, q['rise'] / (D_ / 2))) if not q['flat'] else .07
    flats(c, a0, a1, t0, t1, m, n=n, mat=T_['mat'], col=V(pick(b, T_['col']), r, .03), stair=V(pick(b, T_['stair']), r, .03), roofc=V(r.choice(T_['roofc']), r), roofmat='tile' if pit > .1 else 'metal', pitch=pit, fh=fh, topc=T_.get('topc'), **kw); b['st'] = keep
k_cflat = k_cmod = piece_kind(k_cb1, k_cb2)
def k_ctene(c, a0, a1, t0, t1, m):
    """sandstone tenements: canted bays up the front, tall sashes, a close door with a stone hood, slates and long chimney heads"""
    q = meas(c, a0, a1, t0, t1); A = (a1 - a0) * (t1 - t0)
    if q['st'] < 2 or A < 30: return lean(c, a0, a1, t0, t1) if q['st'] < 2 else back_wing(c, a0, a1, t0, t1, q)
    r = c.r; b = c.b; W = c.w; L, D_ = a1 - a0, t1 - t0
    if D_ > L * 1.5 and not m: return back_wing(c, a0, a1, t0, t1, q)
    n = (b.get('tn') or {}).get('n') or q['st']; H_ = min(4 * 3.6, max(n * 2.9, q['e'] - .1)); fh = (H_ - .5) / n; tn_ = b.get('tn') or {}; ST = V(tn_.get('col') or pick(b, [(.345, .155, .095), (.36, .17, .105), (.44, .36, .245), (.41, .33, .22)]), r, .03); DR = tuple(min(.6, x * 1.10) for x in ST); f, y, lo = c.box4(a0, a1, t0, t1, H_, 'ashlar', ST, dens=(9, 5, 5, 5)); F, Rr, B, Lf = f; c.wall = ST; k = split(L, 15.5); w = L / k; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(k)]; bays = tn_['bays'] if tn_ else pick(b, [1, 1, 0]); sh_ = (tn_.get('shops') or b['id'] in TNU) and m; FR = tn_.get('fr') or r.choice([UP, UP, (.10, .055, .035)]); bk_ = ('brick', (.36, .24, .17)) if ST[0] > ST[2] * 2 else ('rubble', tuple(x * .85 for x in ST))
    side_ = TSIDE.get(b['id']) if m else None; SD = max((Rr, Lf, B), key=lambda z: z.N[0] * side_[0][0] + z.N[2] * side_[0][1]) if side_ else None
    gb_ = tn_.get('gab') or bk_
    for z in (Rr, B, Lf): z is SD or z.zone(0, 0, z.W, lo + H_, *(bk_ if z is B else gb_))
    if SD is not None: tside(c, SD, lo, fh, n, H_, DR, FR, side_[1])
    if m and b['id'] in TNU: tshops3(c, F, lo, fh, w, k, DR, TNU[b['id']])
    elif sh_: tshops(c, F, lo, fh, w, k, DR)
    for i in range(k):
        if tn_ and w <= 11.5:                                                 # half a close: one bay, and the door or another pair of windows
            u = i * w; g = lo + .35; odd = (b['id'] + i) % 2; xb, xd = (u + w * .30, u + w * .76) if odd else (u + w * .70, u + w * .24)
            if bays: tbay(c, F, xb - 1.45, 2.9, .85, lo, g, n, fh, H_, ST, DR, FR, 1, 1 if sh_ else 0) if n > 1 or not sh_ else [swin(c, F, xb - 1.3 + z, g + j * fh + .8, 1.05, min(1.95, fh * .62), DR, .14, .02, 'wins', 'live', FR, sill=.05) for j in range(1, n) for z in (0, 1.55)]
            else: [swin(c, F, xb - 1.3 + z, g + j * fh + .8, 1.05, min(1.95, fh * .62), DR, .14, .02, 'wins', 'live', FR, sill=.05) for j in range(1 if sh_ else 0, n) for z in (0, 1.55)]
            if odd and not sh_: dc = r.choice([(.30, .03, .03), (.05, .09, .06), (.04, .05, .12), (.16, .06, .03)]); slabdoor(c, F, xd - .7, g - .2, 1.4, 2.35, dc, 2, .3); F.box('plain', xd - 1.1, xd + 1.1, g + 2.35, g + 2.75, 0, .2, DR, .4, 'flrtu', dens=8); [swin(c, F, xd - .5, g + j * fh + .95, 1.0, min(1.9, fh * .6), DR, .14, .02, 'wins', 'stair', FR, sill=.05) for j in range(1, n)]
            else: [swin(c, F, xd - .5, g + j * fh + .8, 1.0, min(1.95, fh * .62), DR, .14, .02, 'wins', 'bed', FR, sill=.05) for j in range(1 if sh_ else 0, n)]
            for j in range(n): [window(c, B, L - (u + w * x) - .55, g + j * fh + .9, 1.1, min(1.7, fh * .55), 'wins', us, FR) for x, us in ((.25, 'kit'), (.72, 'bath'))]
            continue
        u = i * w; m_ = u + w / 2; g = lo + .35; dc = r.choice([(.30, .03, .03), (.05, .09, .06), (.04, .05, .12), (.16, .06, .03)]); slabdoor(c, F, m_ - .75, g - .2, 1.5, 2.35, dc, 2, .3); F.box('plain', m_ - 1.15, m_ + 1.15, g + 2.35, g + 2.75, 0, .22, DR, .4, 'flrtu', dens=8); [F.box('plain', m_ + s * .98 - .17, m_ + s * .98 + .17, g - .3, g + 2.35, 0, .12, DR, .4, 'flr', dens=6) for s in (-1, 1)]
        [swin(c, F, m_ - .5, g + j * fh + .95, 1.0, min(1.9, fh * .6), DR, .14, .02, 'wins', 'stair', FR, sill=.05) for j in range(1, n)]
        for s in (-1, 1):
            x0 = u + (w * .22 if s < 0 else w * .78)
            if bays and w > 11: tbay(c, F, x0 - 1.45, 2.9, .85, lo, g, n, fh, H_, ST, DR, FR, 1, 1 if sh_ else 0)
            else: [swin(c, F, x0 - 1.45 + z, g + j * fh + .8, 1.05, min(1.95, fh * .62), DR, .14, .02, 'wins', 'live', FR, sill=.05) for j in range(1 if sh_ else 0, n) for z in (0, 1.75)]
            x1 = u + (w * .39 if s < 0 else w * .61); w > (12.2 if tn_.get('gab') else 13) and [swin(c, F, x1 - .5, g + j * fh + .8, 1.0, min(1.95, fh * .62), DR, .14, .02, 'wins', 'bed', FR, sill=.05) for j in range(1 if sh_ else 0, n)]
        for j in range(n): [window(c, B, L - (u + w * x) - .55, g + j * fh + .9, 1.1, min(1.7, fh * .55), 'wins', us, FR) for x, us in ((.12, 'kit'), (.32, 'bath'), (.68, 'bath'), (.88, 'kit'))]
        door(c, B, L - m_ - .5, g - .2, 1.0, 2.1, (.05, .07, .05), light=False)
    F.box('plain', -.03, L + .03, lo + H_ - .34, lo + H_, 0, .24, DR, .4, 'flrtu', dens=7); n > 1 and F.box('plain', 0, L, lo + fh + .28, lo + fh + .42, 0, .07, DR, .4, 'ftu', dens=6); [pipe(c, F, i * w + .12, lo, lo + H_ - .4) for i in range(k)]; fin(f); e = lo + H_; rs = max(1.8, min(D_ * .42, q['rise'] + .2)); SL = V((.105, .103, .108), r); ends = [c.open(z, z.W / 2, 3) and q['hip'] > .5 for z in (Lf, Rr)]; l0 = roof(c, F, D_, e, rs, .22, .06, 'slate', SL, hip=tuple(D_ / 2 * .9 if z else 0 for z in ends), vcol=DR, fasc=False); gutter(c, F, 0, L, l0, .24); gutter(c, B, 0, L, l0, .22)
    for z, h_ in ((Lf, ends[0]), (Rr, ends[1])): h_ or gable(c, z, rs, *gb_)
    [chimney(c, F, x, -D_ / 2, e + rs - .7, 2.0, 2.6, .8, bk_[0], bk_[1], 6, along=False) for x in ([D_ * .45 + .4 if ends[0] else .45] + [i * w for i in range(1, k) if (not ends[0] or i * w > D_ * .45 + 2) and (not ends[1] or i * w < L - D_ * .45 - 2)] + ([] if ends[1] and L < D_ * 1.1 else [L - D_ * .45 - .4 if ends[1] else L - .45]))]; c.xm and lights(c, F, .3, L - .3, e - .4, .26)
_hx = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 * .92 for i in (1, 3, 5)); GENC = {'gen:' + n: _hx(b) for n, b, f, t in _S2.GEN} | {n: _hx(_S2.style(n, k)[0][0]) for n, k, x, z in _S2.POI}
SHOPC = [(.03, .16, .42), (.045, .047, .052), (.62, .62, .60), (.34, .03, .035), (.025, .13, .08), (.05, .09, .19), (.42, .30, .05), (.10, .02, .10)]
def genname(c, r, used):
    """a plain trade name for a shop the map doesn't name, never the same one twice in a row of shops"""
    l = [n for n in SG2 if n.startswith('gen:') and n not in used]; n = r.choice(sorted(l)) if l else None; n and used.add(n); return n
def shopname(c, F, nm, u0, u1, v, h, d):
    """the board over a shop, coloured to match its own lettering"""
    name_sign(c, F, nm, (u0 + u1) / 2, v, u1 - u0 - .3, h, d)
def tshops(c, F, lo, fh, w, k, DR):
    """the shops along the foot of a tenement: painted timber fronts between stone pilasters, one name to each"""
    r = c.r; used = getattr(c, 'used', None) or set(); c.used = used; h = min(2.75, fh - .55)
    for i in range(k):
        for s in (0, 1):
            a, e = i * w + (0 if s == 0 else w / 2 + 1.2), i * w + (w / 2 - 1.2 if s == 0 else w); q = 1 if e - a < 7.5 else 2
            for j in range(q):
                x0, x1 = a + (e - a) * j / q + .22, a + (e - a) * (j + 1) / q - .22; p = F.P((x0 + x1) / 2, 0, -3)[[0, 2]]; nm = poi_at(*p, 7., used=used); col = r.choice(SHOPC); shut = r.random() < .16 and not nm; nm = nm or (genname(c, r, used) if r.random() < .85 else None); nm and used.add(nm); col = GENC.get(nm, col)
                F.zone(x0 - .1, 0, x1 + .1, lo + h + 1.0, 'plain', tuple(x * .8 for x in col))
                if shut: shutterb(c, F, x0, lo + .15, x1 - x0, h - .1, (.40, .41, .42))
                else: n_ = max(3, round((x1 - x0) / 1.25)); glaze(c, F, x0, lo + .2, x1 - x0, h - .15, n_, r.choice(['imkt', 'icafe', 'ibarber', 'ibake', 'ioff']), r.choice([.25, .5, .6]), col if max(col) < .5 else (.10, .105, .11), door=r.choice([0, n_ - 1]), rail=.55, lc=r.choice([COOL, WRM]), span=3)
                F.box('trim', x0 - .1, x1 + .1, lo + h + .08, lo + h + .92, 0, .2, col, .3, 'flrtu', dens=6); nm and shopname(c, F, nm, x0, x1, lo + h + .16, .68, .22)
            [F.box('ashlar', x - .16, x + .16, lo - .2, lo + h + 1.0, 0, .14, DR, .5, 'flr', dens=6) for x in (a + .06, e - .06)]
    F.box('plain', 0, F.W, lo + h + .98, lo + h + 1.14, 0, .28, DR, .5, 'ftu', dens=6)
def tbay(c, F, u, w, d, lo, g, n, fh, H_, ST, DR, FR, base=1, first=0):
    """a stone bay rising through every floor"""
    W = c.w; P = F.P; k = .75; pts = [P(u, 0, 0), P(u + k, 0, d), P(u + w - k, 0, d), P(u + w, 0, 0)]; zb = g + first * fh + .30 if first else 0; F.holes.append((u + .02, zb, u + w - .02, lo + H_ - .36)); y = P(0, 0, 0)[1]
    for i in range(3):
        z = Frame(W, pts[i][[0, 2]], pts[i + 1][[0, 2]], y, lo + H_ - .36, 'ashlar', ST, .4, 9); z.lo = lo; ww = z.W - .36; first and (z.holes.append((0, 0, z.W, zb)), z.box('plain', -.06, z.W + .06, zb - .05, zb + .2, 0, .10, DR, .4, 'flrtu', dens=6))
        for j in range(first, n): v = g + j * fh + .8; h = min(1.95, fh * .62); window(c, z, .18, v, ww, h, 'wins', 'live', FR, DR); z.box('plain', 0, z.W, v - .16, v - .02, 0, .07, DR, .4, 'ftu', dens=6); z.box('plain', 0, z.W, v + h + .04, v + h + .22, 0, .05, DR, .4, 'ftu', dens=6)
        z.finish(); z.box('plain', -.04, z.W + .04, lo + H_ - .36, lo + H_ - .02, 0, .16, DR, .4, 'flrtu', dens=6)
    if first: b_ = [P(u, zb, 0), P(u + k, zb, d), P(u + w - k, zb, d), P(u + w, zb, 0)]; q_ = [P(u + .35, zb - .55, 0), P(u + w - .35, zb - .55, 0)]; W.poly('plain', [q_[0], q_[1], b_[2], b_[1]], DR, dirt=.4, dens=6, two=True); W.poly('plain', [q_[0], b_[1], b_[0]], DR, dirt=.4, dens=6, two=True); W.poly('plain', [q_[1], b_[3], b_[2]], DR, dirt=.4, dens=6, two=True)
    e = lo + H_ - .04; W.poly('felt', [P(u, e, .0), P(u + k, e, d + .1), P(u + w - k, e, d + .1), P(u + w, e, .0)], (.09, .09, .095), dens=5)
def back_wing(c, a0, a1, t0, t1, q):
    r = c.r; H_ = q['e']; f, y, lo = c.box4(a0, a1, t0, t1, H_, 'brick', (.34, .22, .16), dens=(5, 5, 5, 5)); n = max(1, q['st'])
    for z in f:
        k = int(z.W / 3); [window(c, z, z.W * (i + .5) / k - .5, lo + 1.1 + j * (H_ / n), 1.0, 1.4, 'wins', 'kit', UP) for i in range(k) for j in range(n)]
    fin(f); L, D_ = a1 - a0, t1 - t0
    if q['flat']: over(c, f, lo + H_, .1, .2, (.2, .2, .2))
    else: pitched(c, f, lo + H_, max(1., min(q['rise'], min(L, D_) * .5)), 'slate', SLT, .2, 's' if q['along'] else 't', vcol=(.2, .15, .12))
# ------------------------------------------------ everything bigger: the footprint cut up where the survey shows the roof changing height, each piece walled, roofed and windowed
import triangle as _tri
from scipy.ndimage import median_filter as _mf
def mass(c, poly=None):
    """[(polygon in metres along U and d, height, tent or None)] and the plant standing on the roofs"""
    b = c.b; U, d = c.U, b['d']; pg = poly or Polygon([((np.array(p) - b['cen']) @ U / S, (np.array(p) - b['cen']) @ d / S) for p in b['poly'].exterior.coords]).buffer(0); pg = pg if pg.geom_type == 'Polygon' else max(pg.geoms, key=lambda q: q.area); pg = pg.simplify(.12); x0, z0, x1, z1 = pg.bounds; st = 1.0 if pg.area < 900 else 1.5 if pg.area < 5000 else 2.2; nx, nz = max(2, int(math.ceil((x1 - x0) / st))), max(2, int(math.ceil((z1 - z0) / st))); A, B = np.meshgrid(x0 + (np.arange(nx) + .5) * (x1 - x0) / nx, z0 + (np.arange(nz) + .5) * (z1 - z0) / nz); P_ = b['cen'] + U * (A.ravel() * S)[:, None] + d * (B.ravel() * S)[:, None]; H_ = LID.nd_at(P_[:, 0], P_[:, 1]).reshape(nz, nx); from shapely import contains_xy as cxy; ins = cxy(pg.buffer(-.35), A.ravel(), B.ravel()).reshape(nz, nx); H_ = _mf(H_, 3); med = float(np.median(H_[ins])) if ins.any() else 0; cb = b['cb']
    if med < 1.7 or ins.sum() < 6: return pg, [(pg, max(2.8, cb['e']), None)], []
    lab = np.zeros((nz, nx), int); k = 0; ok = ins & (H_ > 1.5)
    for j, i in sorted(zip(*np.nonzero(ok)), key=lambda q: -H_[q]):
        if lab[j, i]: continue
        k += 1; lab[j, i] = k; q = [(j, i)]
        while q:
            a, e = q.pop()
            for a2, e2 in ((a + 1, e), (a - 1, e), (a, e + 1), (a, e - 1)):
                if 0 <= a2 < nz and 0 <= e2 < nx and ok[a2, e2] and not lab[a2, e2] and abs(H_[a2, e2] - H_[a, e]) < .62 * st ** .5: lab[a2, e2] = k; q.append((a2, e2))
    ca = (x1 - x0) * (z1 - z0) / nx / nz; mn = max(16., pg.area * .012); reg = {v: (lab == v) for v in range(1, k + 1)}; big = {v for v, m in reg.items() if m.sum() * ca >= mn}; plant = []
    if not big: return pg, [(pg, med, None)], []
    for v, m in reg.items():                                                    # a small high patch in the middle of a roof is plant: lift gear, chillers
        ar = m.sum() * ca
        if v in big or ar < 5: continue
        jj, ii = np.nonzero(m); h = float(np.median(H_[m])); a0, a1, b0, b1 = x0 + ii.min() * (x1 - x0) / nx, x0 + (ii.max() + 1) * (x1 - x0) / nx, z0 + jj.min() * (z1 - z0) / nz, z0 + (jj.max() + 1) * (z1 - z0) / nz
        if (a1 - a0) * (b1 - b0) < 90 and pg.buffer(-.8).contains(sbox(a0, b0, a1, b1)): plant.append((a0, a1, b0, b1, h))
    sd = np.zeros((nz, nx), int); 
    for v in big: sd[reg[v]] = v
    from scipy.ndimage import distance_transform_edt as edt; idx = edt(sd == 0, return_distances=False, return_indices=True); sd = sd[idx[0], idx[1]]; out = []; left = pg
    for v in sorted(big, key=lambda v: -(reg[v].sum())):
        m = sd == v; m = _mf(m.astype(np.uint8), 3) > 0; rows = [];
        for j in range(nz):
            i = 0
            while i < nx:
                if m[j, i]:
                    e = i
                    while e < nx and m[j, e]: e += 1
                    rows.append(sbox(x0 + i * (x1 - x0) / nx - (9 if i == 0 else 0), z0 + j * (z1 - z0) / nz - (9 if j == 0 else 0), x0 + e * (x1 - x0) / nx + (9 if e == nx else 0), z0 + (j + 1) * (z1 - z0) / nz + (9 if j == nz - 1 else 0))); i = e
                else: i += 1
        if not rows: continue
        g = unary_union(rows).buffer(.02).simplify(st * .8).intersection(left).buffer(-.05).buffer(.05); left = left.difference(g.buffer(.02))
        for z in (g.geoms if hasattr(g, 'geoms') else [g]):
            if z.geom_type != 'Polygon' or z.area < 9: continue
            hm = H_[reg[v]]; h = float(np.median(hm)); t = None
            if z.area > 40 and np.percentile(hm, 90) - np.percentile(hm, 10) > .75:
                w = piece_tent(c, z); t = w if w and w['rise'] > .8 else None
            out.append((z.simplify(.15), h, t))
    if left.area > 12:
        for z in (left.geoms if hasattr(left, 'geoms') else [left]):
            if z.geom_type == 'Polygon' and z.buffer(-.6).area > 9: q = z.representative_point(); p = b['cen'] + U * q.x * S + d * q.y * S; h = float(LID.nd_at(np.array([p[0]]), np.array([p[1]]))[0]); out.append((z.buffer(-.02).buffer(.02).simplify(.15), h if h > 2 else med, None))
    return pg, out, plant
def piece_tent(c, z):
    m = z.minimum_rotated_rectangle
    if z.area / m.area < .86: return None
    x0, z0, x1, z1 = z.bounds
    if z.area / ((x1 - x0) * (z1 - z0)) < .86: return None
    q = meas(c, x0, x1, z0, z1); return None if q['flat'] else dict(q, r=(x0, x1, z0, z1))
def roofpoly(c, pg, y, mat, col, dens=3.5):
    """a level roof over any outline. y: world height"""
    pg = pg if pg.geom_type == 'Polygon' else max(pg.geoms, key=lambda q: q.area); V_, E_, hl = [], [], []
    for r_ in [pg.exterior, *pg.interiors]: k = len(V_); q = list(r_.coords)[:-1]; V_ += q; E_ += [(k + i, k + (i + 1) % len(q)) for i in range(len(q))]
    hl = [Polygon(r_).representative_point().coords[0] for r_ in pg.interiors]; D = dict(vertices=np.array(V_), segments=np.array(E_)); hl and D.update(holes=np.array(hl)); T = _tri.triangulate(D, 'p'); v = T['vertices']; p = c.b['cen'] + c.U * (v[:, 0] * S)[:, None] + c.b['d'] * (v[:, 1] * S)[:, None]; P3 = np.stack([p[:, 0], np.full(len(p), y), p[:, 1]], 1); I = T['triangles']; f = np.cross(P3[I[:, 1]] - P3[I[:, 0]], P3[I[:, 2]] - P3[I[:, 0]]); I = np.where((f[:, 1] < 0)[:, None], I[:, ::-1], I); lo, hi = P3.min(0), P3.max(0); pt = c.w.patch(np.array([lo[0], y, hi[2]]), np.array([hi[0] - lo[0], 0, 0]), np.array([0, 0, lo[2] - hi[2]]), dens); c.w.mesh(mat).add(P3, Y, np.stack([P3[:, 0], -P3[:, 2]], 1), col, .4, pt, I); c.w.occ += [(P3[t], Y.copy(), col) for t in I]; far = c.w.far; sn = NIGHT and (.74, .76, .80) or tuple(col); far += [(P3[t], Y.copy(), sn) for t in I]
def edges(pg):
    """round the outline with the outside on the right"""
    from shapely.geometry.polygon import orient; g = orient(pg, 1.0); return [(p, q) for r_ in [g.exterior, *g.interiors] for p, q in zip(list(r_.coords), list(r_.coords)[1:]) if math.hypot(q[0] - p[0], q[1] - p[1]) > .05]
SPLIT = []; GAP = []
def _runs(R, i, z, top, E):
    """the edges of one part of a building, cut wherever what stands against them changes: (from, to, which side is outside, height of the part next to it or None)"""
    for p, q in E:
        u = np.array([q[0] - p[0], q[1] - p[1]]); Ln = np.linalg.norm(u); u = u / Ln; n = np.array([-u[1], u[0]]); m = (np.array(p[:2]) + np.array(q[:2])) / 2; sg = 1. if not z.contains(Point(m + n * .45)) else -1.
        def at(d):
            o = np.array(p[:2]) + u * d
            for dp in (.45, 1.1, 1.8):                                            # is there another part of the building up against this wall?
                w = Point(o + n * dp * sg)
                for j, (z2, h2, t2) in enumerate(R):
                    if j != i and z2.contains(w):
                        h_ = max(2.4, t2['e'] if t2 else h2)
                        if dp > .5 and h_ >= top - .25: GAP.append((i, j)); return None      # close, but not touching: the slit between them needs its wall
                        return h_
            return None
        k = max(1, int(Ln / .7)); v = [at(Ln * (j + .5) / k) for j in range(k)]; mid = at(Ln / 2); run = []
        for j, h in enumerate(v):
            if run and run[-1][2] == h: run[-1][1] = j + 1
            else: run.append([j, j + 1, h])
        while len(run) > 1 and min((r[1] - r[0]) * Ln / k for r in run) < 1.3:      # slivers go with their longer neighbour
            j = min(range(len(run)), key=lambda j: run[j][1] - run[j][0]); o = j - 1 if j and (j + 1 == len(run) or run[j - 1][1] - run[j - 1][0] >= run[j + 1][1] - run[j + 1][0]) else j + 1; hs = [run[j][2], run[o][2]]; h = None if None in hs else min(hs); run[o] = [min(run[j][0], run[o][0]), max(run[j][1], run[o][1]), h]; run.pop(j)
            t = []
            for r in run:
                if t and t[-1][2] == r[2]: t[-1][1] = r[1]
                else: t.append(r)
            run = t
        if len(run) == 1: yield p, q, sg, mid if len(set(v)) == 1 else run[0][2]; continue
        SPLIT.append((i, run, mid, top))
        for a, e, h in run: yield tuple(np.array(p[:2]) + u * Ln * a / k), tuple(np.array(p[:2]) + u * Ln * e / k), sg, h
def blockwork(c, style, regs=None):
    """walls, roofs and openings for a block of any shape. style(c, frame, lo, height, base, outer) puts the openings in"""
    pg, R, plant = regs or mass(c); b = c.b; y = min(q[2] for q in b['seg']); lo = 1.1; W = c.w; pt = lambda p: c.pt(*p); T_ = style; big = pg.area > 900; dn = 3 if big else 5
    for i, (z, h, tn) in enumerate(R):
        H_ = max(2.4, h); 
        if tn: H_ = max(2.4, tn['e'])
        rf = T_['roof'](c, H_, tn is not None, z.area); par = 0 if tn else T_.get('par', .4); E = edges(z)
        for p, q, sg_, hn in _runs(R, i, z, H_ + par, E):
            Ln = math.hypot(q[0] - p[0], q[1] - p[1])
            if hn is not None and hn >= H_ + par - .25: continue
            a, e = pt(p), pt(q); base = 0 if hn is None else hn + lo - .3; F = Frame(W, a, e, y + KH - lo * S, H_ + par + lo, T_['mat'], T_['col'], .4, 7 if Ln < 14 and not big else dn); nn = np.array([F.N[0], F.N[2]]); mid = (a + e) / 2; po = Point(*(mid + nn * .3)); 
            if (z.contains(Point((np.array([po.x, po.y]) - b['cen']) @ c.U / S, (np.array([po.x, po.y]) - b['cen']) @ b['d'] / S))): F = Frame(W, e, a, y + KH - lo * S, H_ + par + lo, T_['mat'], T_['col'], .4, 7 if Ln < 14 and not big else dn)
            F.lo = lo if hn is None else 0; hn is not None and F.holes.append((0, 0, F.W, base)); hn is None and F.zone(0, 0, F.W, lo + .2, 'plain', (.21, .20, .19)); T_['face'](c, F, lo if hn is None else base, H_ + lo, hn is None, i == 0); F.finish(); cp = T_.get('cope', (.33, .33, .33)); 
            if not tn: F.box('trim', -.04, F.W + .04, H_ + par + lo - .02, H_ + par + lo + .08, -.28, .05, cp, .4, 'flrt', dens=4); par and W.poly(T_['mat'], [F.P(F.W, H_ + lo, -.25), F.P(0, H_ + lo, -.25), F.P(0, H_ + par + lo, -.25), F.P(F.W, H_ + par + lo, -.25)], tuple(x * .8 for x in T_['col']), dens=3)
        if tn:
            a0, a1, t0, t1 = tn['r']; f, _, l_ = c.box4(a0, a1, t0, t1, H_, T_['mat'], T_['col'], dens=(2, 2, 2, 2), y=y); rs = min(tn['rise'], (min(a1 - a0, t1 - t0)) * .5); al = 's' if tn['along'] else 't'; pitched(c, f, l_ + H_, rs, rf[0], rf[1], .3 if pg.area > 500 else .22, al, vcol=T_.get('vc', UP), fasc=True)
        else: roofpoly(c, z, y + KH + H_ * S, rf[0], rf[1])
    for a0, a1, t0, t1, h in plant:
        f, _, l_ = c.box4(a0, a1, t0, t1, h, 'clad', (.32, .33, .34), dens=(3, 3, 3, 3), y=y); 
        for q in f: under = min((hh_ for z, hh_, tt in R if z.buffer(.1).contains(Point((a0 + a1) / 2, (t0 + t1) / 2))), default=0); q.holes.append((0, 0, q.W, l_ + max(0, under - .1))); q.lo = 0; q.finish()
        W.poly('metal', [f[0].P(0, l_ + h, 0), f[0].P(f[0].W, l_ + h, 0), f[0].P(f[0].W, l_ + h, -(t1 - t0)), f[0].P(0, l_ + h, -(t1 - t0))], (.36, .37, .38), dens=3)
    return R
def rows(c, F, v0, v1, fh, wd, hg, sp, kind='win3', use='kit', fr=UP, sill=.95, first=0, skip=None, m=1.):
    n = max(0, int((v1 - v0 - .4) / fh)); k = max(0, int((F.W - 2 * m + (sp - wd)) / sp)); x0 = (F.W - (k * sp - (sp - wd))) / 2
    for j in range(first, n):
        for i in range(k):
            if skip and skip(i, j, k, n): continue
            window(c, F, x0 + i * sp, v0 + j * fh + sill, wd, hg, kind, use, fr)
    return n, k
def fronts(c, F): return F.N[0] * c.b['d'][0] + F.N[2] * c.b['d'][1]
# --- how each sort of building wears its walls
def sty_civic(c):
    r = c.r; b = c.b; mat, col = pick(b, [('brick', (.36, .19, .125)), ('brick', (.46, .33, .23)), ('harl', (.62, .60, .55)), ('brick', (.30, .15, .10)), ('dash', (.52, .48, .41))]); fr = r.choice([UP, UP, (.10, .105, .11)]); pn = r.choice([None, None, (.09, .16, .26), (.30, .05, .05), (.10, .22, .18)]); done = [0]
    def face(c, F, lo, top, outer, main):
        fh = 3.3 if top - lo > 6 else min(3.6, max(2.6, top - lo)); 
        if F.W < 2.2: return
        if outer and not done[0] and fronts(c, F) > .7 and F.W > 6: done[0] = 1; x = F.W / 2; F.box('trim', x - 2.6, x + 2.6, lo + 2.75, lo + 3.0, 0, 1.6, (.30, .31, .32), .3, 'flrtu', dens=5); glaze(c, F, x - 1.9, lo + .12, 3.8, 2.5, 3, 'inight', .35, (.10, .105, .11), door=1, lc=WRM); nm = sname(b); nm and name_sign(c, F, nm, x, lo + 3.06, min(F.W * .6, 6.4), min(.78, max(.5, top - lo - 3.1)), 1.5 if F.W > 9 else .1)
        n, k = rows(c, F, lo, top, fh, 1.9, 1.55, 2.95, 'win3', 'kit', fr)
        if pn and k and outer: x0 = (F.W - (k * 2.95 - 1.05)) / 2; [F.box('trim', x0 + i * 2.95, x0 + i * 2.95 + 1.9, lo + j * fh + .3, lo + j * fh + .88, 0, .03, pn, .3, 'f', dens=4) for i in range(k) for j in range(n) if c.open(F, x0 + i * 2.95 + .9, lo + 1)]
    return dict(mat=mat, col=V(col, r, .03), face=face, roof=lambda c, h, t, a: ('tile', tuple(c.b.get('rc') or TBR)) if t and a < 700 else ('metal', (.38, .39, .40)) if t else ('felt', (.10, .10, .105)))
def sty_office(c):
    s = sty_civic(c); r = c.r; mat, col = pick(c.b, [('brick', (.42, .27, .18)), ('clad', (.52, .53, .54)), ('brick', (.33, .155, .10)), ('clad', (.60, .61, .62))]); g = r.choice([(.10, .105, .11), (.05, .09, .16)])
    def face(c, F, lo, top, outer, main):
        n = max(1, round((top - lo - .3) / 3.5)) if top - lo > 2.6 else 0; fh = (top - lo - .3) / max(1, n)
        if F.W < 3: return
        for j in range(n): F.zone(0, lo + j * fh + .1, F.W, lo + j * fh + .9, 'clad', tuple(x * .85 for x in s['col'])) if mat == 'clad' else None
        rows(c, F, lo, max(top, lo + n * fh + .45), fh, 2.4, 1.6, 2.62, 'win3', 'kit', g, .95)
    s.update(mat=mat, col=V(col, r, .03), face=face, cope=(.20, .21, .22)); return s
def sty_flats(c):
    r = c.r; b = c.b; mat, col = pick(b, [('brick', (.36, .155, .095)), ('brick', (.47, .36, .26)), ('dash', (.58, .56, .51)), ('harl', (.66, .65, .61)), ('brick', (.27, .22, .19))]); fr = r.choice([UP, (.10, .105, .11)]); bal = r.random() < .5
    def face(c, F, lo, top, outer, main):
        if F.W < 1.8: return
        fh = 2.75; n = max(1, int((top - lo - .15) / fh)); fh = (top - lo - .25) / n; f_ = outer and fronts(c, F) > .6 and F.W > 7; k = max(1, int(F.W / 3.3)); sp = F.W / k
        if f_:
            for x in np.arange(F.W / max(1, round(F.W / 16)) / 2, F.W, F.W / max(1, round(F.W / 16))): door(c, F, x - .55, lo + .12, 1.1, 2.15, (.06, .07, .08), 4, True, None, True); canopy(c, F, x, lo + 2.5, 2.0, 1.0, (.2, .2, .21))
        for j in range(n):
            for i in range(k): x = (i + .5) * sp; big_ = (i % 3) != 1; window(c, F, x - (.95 if big_ else .55), lo + j * fh + .85, 1.9 if big_ else 1.1, 1.35, 'win3' if big_ else 'win1', 'live' if big_ else 'bed', fr)
    return dict(mat=mat, col=V(col, r, .03), face=face, roof=lambda c, h, t, a: ('tile', tuple(c.b.get('rc') or TGR)) if t else ('felt', (.10, .10, .105)))
def sty_work(c):
    r = c.r; b = c.b; rc = c.b.get('rc') or (.36, .37, .38); col = pick(b, [(.50, .51, .52), (.42, .45, .48), (.10, .17, .28), (.56, .56, .53), (.30, .33, .34), (.16, .27, .22)]); br = r.choice([(.34, .17, .11), (.42, .28, .19), (.45, .43, .39)]); hb = r.choice([1.2, 2.3, 0]); dr = r.choice([(.42, .43, .44), (.10, .16, .26), (.30, .05, .05), (.16, .17, .18)]); done = [0]
    def face(c, F, lo, top, outer, main):
        if not outer: return
        if hb: F.zone(0, 0, F.W, lo + hb, 'brick', br)
        fr_ = fronts(c, F)
        if F.W > 7 and (fr_ > .6 or r.random() < .35):
            n = max(1, int(F.W / 13)); h = min(4.4, top - lo - .8)
            for i in range(n):
                x = F.W * (i + .5) / n; c.open(F, x, lo + 1, 1.5) and shutterb(c, F, x - 1.9, lo + .06, 3.8, h, dr); x + 4.2 < F.W and c.open(F, x + 3, lo + 1, 1.5) and door(c, F, x + 2.5, lo + .1, .95, 2.1, dr, 5, True)
                if x - 5.2 > .4 and c.open(F, x - 4, lo + 1): window(c, F, x - 5.0, lo + 1.0, 2.2, 1.3, 'win3', 'kit', (.12, .125, .13)); top - lo > 6 and window(c, F, x - 5.0, lo + 4.0, 2.2, 1.3, 'win3', 'kit', (.12, .125, .13))
            nm = sname(c.b)
            if nm and not done[0] and fr_ > .6 and top - lo > 4.4: done[0] = 1; name_sign(c, F, nm, F.W / 2, top - 1.3, min(F.W * .6, 9), 1.0)
    return dict(mat='clad', col=V(col, r, .04), face=face, par=.15, cope=tuple(x * .55 for x in col), vc=tuple(x * .6 for x in col), roof=lambda c, h, t, a: ('metal', tuple(max(.10, min(.52, x)) for x in rc)))
def sty_shop(c):
    r = c.r; b = c.b; mat, col = pick(b, [('brick', (.38, .20, .13)), ('brick', (.47, .34, .24)), ('clad', (.55, .56, .57)), ('harl', (.60, .58, .53))]); fc = r.choice([(.04, .07, .16), (.24, .03, .03), (.03, .14, .09), (.05, .05, .055), (.32, .10, .02)]); done = [0]; nm = sname(b); seen_ = set()
    def face(c, F, lo, top, outer, main):
        if not outer or F.W < 2.5: return
        fr_ = fronts(c, F)
        if fr_ > .6 and F.W > 4 and c.open(F, F.W / 2, lo + 1, 1.2):
            h = min(2.9, top - lo - .9); n = max(1, round(F.W / 7.5)); w = F.W / n
            for i in range(n):
                u = i * w; pw = F.P(u + w / 2, 0, -3.)[[0, 2]]; un = poi_at(*pw, max(6., w * S * .8), used=seen_); un and seen_.add(un); shut = r.random() < .18 and not nm and not un; a, e = u + .3, u + w - .3; q = max(2, round((e - a) / 1.5))
                if shut: shutterb(c, F, a, lo + .1, e - a, h - .1, (.40, .41, .42))
                else: glaze(c, F, a, lo + .12, e - a, h - .12, q, r.choice(['imkt', 'icafe', 'ibarber', 'ibake', 'imkt']), .5, (.12, .125, .13), door=r.randrange(q), lc=COOL if r.random() < .6 else WRM, span=max(1, min(3, q)))
                F.box('trim', u + .1, u + w - .1, lo + h + .1, min(top - .05, lo + h + .95), 0, .16, fc if nm else r.choice([fc, (.05, .08, .17), (.25, .04, .04), (.04, .15, .09), (.07, .07, .08), (.30, .16, .03)]), .3, 'flrtu', dens=6); un and name_sign(c, F, un, u + w / 2, lo + h + .16, min(w - .5, 7), .72, .18)
            if nm and not done[0]: done[0] = 1; name_sign(c, F, nm, F.W / 2, lo + h + .16, min(F.W * .8, 10), .72, .18)
            if top - lo > 6.4: rows(c, F, lo + 3.6, top, 3., 1.5, 1.4, 2.8, 'win3', 'kit', UP, .7)
        elif F.W > 8: n = max(1, int(F.W / 14)); [door(c, F, F.W * (i + .5) / n - .5, lo + .1, 1.0, 2.1, (.20, .21, .22), 5, False) for i in range(n)]
    return dict(mat=mat, col=V(col, r, .03), face=face, par=.35, roof=lambda c, h, t, a: ('tile', tuple(c.b.get('rc') or TGR)) if t and a < 600 else ('metal', tuple(max(.12, min(.5, x)) for x in (c.b.get('rc') or (.36, .37, .38)))))
STY = dict(civic=sty_civic, office=sty_office, flats=sty_flats, work=sty_work, shop=sty_shop)
def name_sign(c, F, nm, u, v, w, h, d=.06):
    if nm in SG2: signfit2(c, F, nm, u - w / 2, v, w, h, d)
def poi_at(x, z, r=7., kinds=None, used=None):
    """the named shop nearest a spot"""
    for i in sorted(_PK.query_ball_point((x, z), r), key=lambda i: math.dist((x, z), _S2.POI[i][2:4])):
        n = _S2.POI[i][0]
        if n in SG2 and (used is None or n not in used): return n
    return None
def _snames():
    import bld; from shapely.strtree import STRtree; B = [b for b in bld.BLD if b.get('new') and b['kind'] in ('cblock', 'cchurch', 'cwork', 'cretail', 'cflat', 'ctower', 'cmod', 'cstone', 'cvilla')]; P_ = [b['poly'] for b in B]; T = STRtree(P_); out = {}
    for n, k, x, z in _S2.POI:
        if n not in SG2 or k in ('convenience', 'hairdresser', 'fast_food', 'bookmaker', 'newsagent', 'beauty', 'charity', 'butcher', 'bakery', 'cafe', 'pharmacy', 'clothes', 'shoes', 'mobile_phone', 'optician', 'travel_agency', 'yes', 'clock', 'fuel'): continue
        pt = Point(x, z); I = [int(i) for i in T.query(pt.buffer(60))]; I = [i for i in I if P_[i].area * 2 > 90]
        if not I: continue
        hit = [i for i in I if P_[i].contains(pt)]; big = k in ('school', 'hospital', 'college', 'hotel')
        i = max(hit, key=lambda i: P_[i].area) if hit else max(I, key=lambda i: P_[i].area) if big else min(I, key=lambda i: P_[i].distance(pt))
        if not hit and P_[i].distance(pt) > (45 if big else 14): continue
        out.setdefault(B[i]['id'], n)
    return out
_SN = None
def sname(b):
    global _SN
    if _SN is None: _SN = cached('sname', _snames)
    return _SN.get(b['id']) or (b['cb'].get('name') if b['cb'].get('name') in SG2 else None)
def signfit2(c, F, n, u, v, w, h, d, lit=.4):
    a = SG2[n]; r = a[4]; sw = min(w, h * r); sh = sw / r; x, y = u + (w - sw) / 2, v + (h - sh) / 2; k = (lit,) * 3 if NIGHT else (0, 0, 0); F.q('sign2', x, y, x + sw, y + sh, d + .02, k, 0, uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=10)
class one_rect:
    """a House cut down to a single rectangle of itself"""
def cbox(c, R, q, use):
    a0, a1, t0, t1 = R; z = sbox(a0, t0, a1, t1); tn = None if q['flat'] or q['rise'] < .8 else dict(q, r=R); blockwork(c, STY[use](c), (z, [(z, q['e'] if tn else q['med'], tn)], []))
def whole(fn):
    def f(c, a0, a1, t0, t1, m): return fn(c) if m else None
    return f
def _block(c): blockwork(c, STY.get(c.b['cb'].get('use'), sty_civic)(c))
k_cblock = k_cwork = k_cretail = whole(_block)
def _tower(c):
    """a tower block: panels and windows floor on floor, a dark band of stair windows, tanks on the roof"""
    r = c.r; b = c.b; pg, R, plant = mass(c); H_ = max(h for z, h, t in R if z.area > 60) if any(z.area > 60 for z, h, t in R) else R[0][1]; n = max(8, round((H_ - .6) / 2.75)); fh = (H_ - .6) / n; z = pg.simplify(.6); mat, col, pan = TWR.get(b['id']) or pick(b, [('dash', (.60, .585, .54), (.42, .20, .12)), ('brick', (.40, .22, .145), (.58, .55, .48)), ('dash', (.55, .50, .42), (.30, .24, .20)), ('harl', (.66, .65, .62), (.40, .13, .07))]); fr = UP; done = [0]
    def face(c, F, lo, top, outer, main):
        if F.W < 2: return
        k = max(1, round(F.W / 3.1)); sp = F.W / k; pi = [i for i in range(k) if (i in (0, k - 1) if k > 4 else i == k // 2)]
        for i in pi: F.zone(i * sp + .25, lo + 2.9, (i + 1) * sp - .25, top - .5, 'dash' if mat != 'dash' else 'plain', pan)
        for j in range(n):
            v = lo + .4 + j * fh
            for i in range(k):
                if j == 0 and fronts(c, F) > .6 and i == k // 2: glaze(c, F, i * sp + .3, lo + .1, sp - .6, 2.3, 2, 'inight', .4, (.10, .105, .11), door=0, lc=WRM) if not done[0] else None; done[0] = 1; continue
                b_ = i not in pi; window(c, F, (i + .5) * sp - (1.0 if b_ else .6), v + .8, 2.0 if b_ else 1.2, 1.3, 'win3' if b_ else 'win1', 'live' if (i + j) % 2 else 'bed', fr)
    blockwork(c, dict(mat=mat, col=V(col, r, .03), face=face, par=.9, roof=lambda c, h, t, a: ('felt', (.10, .10, .105))), (z, [(z, H_, None)], [p for p in plant if p[4] > H_ + .8] or [(-3, 3, -2, 2, H_ + 2.6)]))
k_ctower = whole(_tower)
def _church(c):
    r = c.r; b = c.b; st_ = pick(b, [('rubble', (.40, .33, .235)), ('rubble', (.36, .20, .135)), ('brick', (.36, .18, .115)), ('harl', (.62, .60, .55))]); fl = []
    def face(c, F, lo, top, outer, main):
        if not outer or F.W < 2.4: return
        h = min(3.4, (top - lo) * .55)
        if fronts(c, F) > .7 and not fl: fl.append(1); slabdoor(c, F, F.W / 2 - .9, lo + .1, 1.8, 2.5, (.16, .07, .035), 2, .3); nm = sname(b); nm and name_sign(c, F, nm, F.W / 2, lo + 2.72, min(F.W * .7, 4.2), .5, .1); F.W > 7 and [swin(c, F, F.W * x - .5, lo + 1.3, 1.0, h, tuple(min(.6, q * 1.2) for q in st_[1]), .16, .04, 'wins', 'stair', (.2, .2, .2)) for x in (.2, .8)]; return
        k = max(1, int(F.W / 3.4)); [swin(c, F, F.W * (i + .5) / k - .5, lo + 1.3, 1.0, h, tuple(min(.6, q * 1.2) for q in st_[1]), .16, .04, 'wins', 'stair', (.2, .2, .2)) for i in range(k)]
    blockwork(c, dict(mat=st_[0], col=V(st_[1], r, .03), face=face, vc=tuple(x * 1.1 for x in st_[1]), roof=lambda c, h, t, a: ('slate', SLT) if t else ('felt', (.09, .09, .095))))
k_cchurch = whole(_church)
def _tank(c):
    b = c.b; y = b['seg'][0][2]; R_ = math.sqrt(b['poly'].area / math.pi); h = max(5., b['cb']['med'] if b['cb'].get('med', 0) > 3 else 9.) * S; p = np.array([b['cen'][0], y, b['cen'][1]]); W = c.w; W.cyl('metal', p - Y * .4, p + Y * h, R_, R_, (.60, .605, .60), 28, dirt=.4, dens=4); W.cyl('metal', p + Y * h, p + Y * (h + R_ * .16), R_, .05, (.55, .555, .55), 28, dirt=.4, dens=4); [W.cyl('trim', p + Y * (h * q), p + Y * (h * q + .06), R_ + .05, R_ + .05, (.45, .46, .46), 28) for q in (.33, .66, 1.)]
k_ctank = whole(_tank)
def _canopy(c):
    b = c.b; f, y, lo = c.box4(*c.R[0], max(3.2, b['cb'].get('med', 3.4)), 'trim', (.5, .5, .5)); H_ = f[0].H; L, D_ = f[0].W, f[1].W; P = f[0].P; W = c.w; W.poly('metal', [P(0, H_, 0), P(L, H_, 0), P(L, H_, -D_), P(0, H_, -D_)], (.40, .41, .42), dens=4); W.poly('trim', [P(0, H_ - .3, -D_), P(L, H_ - .3, -D_), P(L, H_ - .3, 0), P(0, H_ - .3, 0)], (.5, .5, .5), dens=4); [q.box('trim', 0, q.W, H_ - .3, H_, 0, .03, (.12, .16, .24), .3, 'f', dens=5) for q in f]; [W.cyl('trim', P(x, 0, -z), P(x, H_ - .3, -z), .08 * S, .08 * S, (.45, .46, .47), 8) for x in (.4, L - .4) for z in (.4, D_ - .4)]; c.nosolid = 1
k_croof = whole(_canopy)
k_clock = k_lockup
