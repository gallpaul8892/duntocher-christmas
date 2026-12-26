# ================================================= the buildings, west to east
def shell(front0, front1, depth, h, mat, col, dirt=.6, y=None, dens=20, sdens=12, skirt=0):
    a, b, c, d, y, u, n = block(front0, front1, depth, y); lo = .6; mk = lambda p, q, k, m=mat, cc=col: Frame(W, p, q, y - lo * S, h + lo, m, cc, dirt, k)
    F, Rr, B, L = mk(a, b, dens), mk(b, c, sdens), mk(c, d, 6), mk(d, a, sdens)
    for f in (F, Rr, B, L):
        f.lo = lo
        if skirt: W.poly(mat, [f.P(0, -skirt, 0), f.P(f.W, -skirt, 0), f.P(f.W, 0, 0), f.P(0, 0, 0)], col, None, dirt, dens=1)
    return F, Rr, B, L, y, u, n
G0 = .6 + .12                                                             # pavement level inside a frame
# ---------------- the Village Tavern
{}
F, E_, B, L, y, u, n = shell((-82.7, 23.6), (-73.9, 21.72), 8.2, 5.4, 'rubble', (.33, .27, .19), .7, y=.28 - .12)
for q in (E_, B, L): q.mat, q.col = 'harl', (.45, .385, .28)
E_.dirt = 1; w = F.W
for x in (1.0, 4.4, 7.8, 10.7): window(F, x, G0 + 3.15, 1.05, 1.45, 'sash', (.42, .36, .26), frame=(.12, .1, .1)); surround(F, x, G0 + 3.15, 1.05, 1.45, (.42, .36, .26), .14)
for x in (.9, 4.2, 9.4): window(F, x, G0 + .85, 1.7, 1.45, 'three', (.3, .25, .18), frame=(.05, .05, .055), inside=5)
door(F, 6.9, G0, 1.15, 2.2, (.12, .02, .03)); door(F, 11.5, G0, 1.0, 2.2, (.05, .05, .055))
fascia(F, 3.6, G0 + 2.5, 5.6, .5, 'vtfront', DK, .1)
for x, ww in ((.6, 2.3), (9.1, 2.3)): awning(F, x, G0 + 2.75, ww, .45, .85, (.03, .032, .04))
F.box('sign', 0, 0, 0, 0, 0, 0, DK) if False else None
F.box('trim', .25, .31, G0 + 3.1, G0 + 4.4, 0, .9, DK, occ=False); par = None; F.box('trim', .2, .36, G0 + 2.95, G0 + 3.85, .15, .85, (.42, .03, .035), .2)
F.box('trim', w - .45, w - .33, G0 + 3.3, G0 + 4.2, .1, .6, (.36, .03, .035), .2, dens=16)
sheet(E_, 'board', .75, G0 + 1.05, .75 + 5.6, G0 + 1.05 + 3.04, .09); E_.box('trim', .67, 6.43, G0 + .97, G0 + 4.17, 0, .08, (.2, .19, .18), .5)
for x in (1.7, 5.3): E_.box('trim', x, x + .06, G0 + 4.17, G0 + 4.26, 0, .6, DK, occ=False); E_.box('trim', x - .2, x + .26, G0 + 4.2, G0 + 4.32, .5, .72, (.1, .1, .1), occ=False)
E_.box('trim', E_.W / 2 - .3, E_.W / 2 + .3, 7.1, 7.45, 0, .03, (.2, .17, .12), .3)
pipe(E_, E_.W - .15, .7, 6.0); pipe(F, .12, .7, 5.9); gutter(F, 0, w, 6.0)
for q in (F, E_, B, L): q.finish()
rs = 3.0; [gable(q, rs) for q in (E_, L)]; roof(F, 8.2, 6.0, rs, gl=.05, gr=.05); chimney(at(st(-82, 19)[0], st(-82, 19)[1]), y + 7.6 * S, 2.0, (0, 1), 1.4, .7, (.42, .36, .27))
xa, xb = np.array((-73.9, 21.72)) - n * 8.2 * S, np.array((-82.7, 23.6)) - n * 8.2 * S                                                     # flat-roofed back part
F, E2, B, L, y2, _, _ = shell(xb, xa, 4.6, 4.6, 'harl', (.45, .385, .28), 1, y=y); door(E2, 1.4, G0, 1.1, 2.1, (.03, .03, .035), frame=(.05, .05, .05)); window(E2, 3.2, G0 + 2.6, .5, .5, 'fix', inside=6); E2.box('trim', 0, E2.W, 5.1, 5.32, 0, .06, (.35, .3, .23), .7); pipe(E2, .3, .7, 5.1)
for q in (E2, B, L): q.finish()
W.poly('felt', [E2.P(0, 5.25, 0), E2.P(E2.W, 5.25, 0), L.P(0, 5.25, 0), L.P(L.W, 5.25, 0)], (.09, .09, .09), None, .5, dens=6)
# ---------------- the three-storey tenement
def tenement(p0, p1, depth, bays, y=None):
    F, Rr, B, L, y, u, n = shell(p0, p1, depth, 8.7, 'harl', (.545, .51, .39), .85, y=y); top = .6 + 6.05
    for q in (F, Rr, L): q.zone(0, top, q.W, q.H, 'brick', (.36, .19, .115), .6); q.zone(0, 0, q.W, .6 + 1.05, 'brick', (.27, .125, .09), .9)
    w = F.W; bw = w / bays
    for i in range(bays):
        x = bw * (i + .5) - .55; cl = i % 4 == 1
        for f in range(3):
            v = .6 + 1.45 + f * 2.72
            if cl and f == 0: door(F, x - .05, .72, 1.2, 2.25, (.05, .1, .16), 1); F.box('trim', x - .35, x + 1.5, 3.1, 3.25, 0, .7, (.3, .28, .24), .5); continue
            window(F, x, v, 1.1, 1.45, 'tilt', TRIM, frame=UPVC)
            if f < 2: F.box('harl', x - .1, x + 1.2, v + 1.45, v + 1.62, 0, .035, (.45, .41, .31), .6, occ=False)
        if i % 3 == 2: dish(F, x + 1.6, .6 + 4.9 + .6 * (i % 2))
    F.box('brick', 0, w, top - .1, top + .02, 0, .05, (.36, .15, .09), .5, occ=False)
    for q in (Rr, L): [window(q, q.W * .5 - .5, .6 + 1.45 + f * 2.72, 1, 1.4, 'tilt') for f in range(3)]
    for x in (bw * 2, bw * (bays - 2)): pipe(F, x, .7, 9.2)
    gutter(F, 0, w, 9.3); [q.finish() for q in (F, Rr, B, L)]; roof(F, depth, 9.3, 2.6, hip=False, gl=.1, gr=.1, col=(.13, .12, .115)); [gable(q, 2.6, (.36, .19, .115), 'brick') for q in (Rr, L)]
    m = (np.array(p0) + p1) / 2 - n * depth / 2 * S
    for k in (-.47, -.16, .16, .47): chimney(m + u * k * w * S, y + 10.9 * S, 2.0, (n[0], n[1]), 1.9, .8, (.27, .125, .09), 'brick', 5)
tenement((-65.0, 15.6), (-43.6, 11.15), 9.0, 9)
# ---------------- the shops, the Spar and the Duntiglennan
p0, p1 = np.array((-41.35, 13.4)), np.array((-11.3, 2.6)); un = (p1 - p0) / np.linalg.norm(p1 - p0); pe = p0 + un * 37.6 * S
F, Rr, B, L, y, u, n = shell(p0, pe, 8.6, 5.5, 'dash', CR, .9); Rr.mat, Rr.col = 'harl', (.17, .172, .18); w = F.W
F.zone(30.9, 3.1, w, 6.1, 'harl', WH, .7)
U0 = .6 + 3.35
for x in (.9, 3.6, 6.9, 9.8, 12.6, 15.6, 18.3, 21.6, 25.0, 28.4, 32.0, 35.2): window(F, x, U0 + .25, .95, 1.4, 'tilt', TRIM if x < 31 else (.55, .54, .5)); surround(F, x, U0 + .25, .95, 1.4, (.42, .375, .285) if x < 31 else (.55, .54, .5), .13)
SF = .6 + .12
# lock-up by the tenement
fascia(F, .15, SF + 2.45, 4.6, .6, None, (.12, .125, .13)); shutter(F, .4, SF, 2.9, 2.4, (.09, .092, .1)); door(F, 3.55, SF, .95, 2.25, (.1, .1, .11))
# lilac front, shutters down
fascia(F, 4.95, SF + 2.45, 5.0, .62, 'lilac', (.24, .30, .275)); F.zone(4.95, 0, 9.95, SF + 2.45, 'plain', (.16, .10, .20), .5); shutter(F, 5.2, SF + .45, 3.1, 1.95, (.42, .43, .43)); shutter(F, 8.65, SF, 1.05, 2.4, (.42, .43, .43))
# the ironing shop
fascia(F, 10.15, SF + 2.4, 4.7, .8, 'ironing', (.2, .2, .2)); F.zone(10.15, 0, 14.85, SF + 2.4, 'plain', (.2, .205, .2), .5); shopwin(F, 11.7, SF + .5, 2.9, 1.85, 2, 'shop2', (.3, .3, .3)); door(F, 10.4, SF, 1.0, 2.3, (.25, .25, .25), 2, frame=(.3, .3, .3))
# gifts, with the awning
fascia(F, 15.05, SF + 2.42, 5.3, .75, 'ginger', (.22, .225, .22)); F.zone(15.05, 0, 20.35, SF + 2.42, 'plain', (.13, .135, .13), .5); shopwin(F, 15.3, SF + .5, 1.8, 1.85, 1, 'shop1', (.4, .39, .36)); door(F, 17.35, SF, .95, 2.3, (.35, .34, .31), 2, frame=(.4, .39, .36)); shopwin(F, 18.5, SF + .5, 1.6, 1.85, 1, 'shop3', (.4, .39, .36)); awning(F, 15.1, SF + 2.52, 5.2, .42, 1.05, (.13, .132, .13), 'awn')
# the Spar
fascia(F, 20.5, SF + 2.45, 10.3, .85, None, (.62, .615, .59), .16); sheet(F, 'spar', 20.65, SF + 2.48, 24.7, SF + 3.28, .175); F.zone(20.5, 0, 30.8, SF + 2.45, 'plain', (.45, .45, .43), .5)
shopwin(F, 20.8, SF + .35, 2.0, 2.0, 1, 'shop0', (.5, .5, .5)); door(F, 23.0, SF, 1.7, 2.35, (.4, .4, .4), 2, frame=(.55, .55, .55)); shopwin(F, 25.0, SF + .35, 5.4, 2.0, 3, None, (.5, .5, .5), vinyl=['vin1', 'vin2', 'shop1'])
awning(F, 24.8, SF + 2.5, 6.0, .28, .75, (.42, .02, .03), None, .14); a = SH['post']; F.box('trim', 24.72, 24.8, SF + 2.9, SF + 3.0, 0, .3, DK, occ=False)
for s_ in (1, -1): P_ = [F.P(24.76 + .03 * s_, SF + 2.55, .2), F.P(24.76 + .03 * s_, SF + 2.55, 1.15), F.P(24.76 + .03 * s_, SF + 3.05, 1.15), F.P(24.76 + .03 * s_, SF + 3.05, .2)]; W.poly('sign', P_ if s_ < 0 else [P_[1], P_[0], P_[3], P_[2]], (1, 1, 1), uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=14, occ=False)
sheet(F, 'aboard', 30.45, SF + .9, 30.75, SF + 1.4, .02)
F.box('trim', 30.5, 30.78, SF + 1.0, SF + 1.6, 0, .2, (.62, .42, .03), .2)                                                              # yellow box by the door
for x in (22.4, 24.9, 27.6, 29.9): pass
# the Duntiglennan: main part, then the flat-roofed corner
def slats(F, u0, u1, v0, v1, col): F.box('clad', u0, u1, v0, v1, 0, .12, col, .4, dens=16); F.box('trim', u0 - .05, u1 + .05, v1, v1 + .08, 0, .2, DK, .3, dens=12)
F.zone(30.9, 0, w, SF + 2.35, 'harl', (.33, .325, .31), .8); slats(F, 30.95, w, SF + 2.35, SF + 3.1, (.12, .122, .128))
door(F, 31.3, SF, 1.2, 2.2, (.03, .03, .035), frame=DK)
for x in (33.6, 35.9): window(F, x, SF + .95, 1.0, 1.15, 'two', frame=DK, inside=5); [F.box('trim', x + e, x + e + .42, SF + .9, SF + 2.15, 0, .05, DK, .3, dens=12, occ=False) for e in (-.46, 1.04)]
gutter(F, 0, w, 6.1)
for x in (.1, 10.05, 20.4, 30.85): pipe(F, x, .8 + 3.2, 6.0)
dish(F, 19.3, 5.5); dish(F, 23.6, 5.3); dish(F, 14.3, 5.6)
for x in (22.9, 26.4, 29.8, 33.4): W.cyl('trim', F.P(x, 3.95 + .5, .1), F.P(x, 3.95 + .5, .45), .012, .012, DK, 5, occ=False); W.leafball = getattr(W, 'leafball', []) + [(*F.P(x, 3.95 + .12, .45), .26)]
[q.finish() for q in (F, Rr, B, L)]; rs = 3.35; roof(F, 8.6, 6.1, rs, gl=.05, gr=.05); [gable(q, rs) for q in (Rr, L)]
mid = lambda x: F.P(x, 0, -4.3)[[0, 2]]
for x, k in ((.4, 4), (10, 5), (20.4, 6), (30.9, 6), (37.0, 4)): chimney(mid(x), y + 8.5 * S, 2.3, (n[0], n[1]), 1.7 + .1 * k, .85, (.17, .15, .13) if x > 20 else (.42, .36, .27), 'harl', k)
def dormer(F, u0, u1, v0, h, back, wins, col=(.085, .075, .07)):          # a box dormer
    D = Frame(W, F.P(u0, 0, -.55)[[0, 2]], F.P(u1, 0, -.55)[[0, 2]], F.P(0, v0)[1], h, 'clad', col, .4, 16); ww = (D.W - .3) / wins
    for i in range(wins): window(D, .2 + i * ww, .35, ww - .15, h - .65, 'two', col, False)
    D.finish(); 
    for z in (0, 1):
        x = D.W * z; t = [D.P(x, 0, 0), D.P(x, 0, -back), D.P(x, h, -back), D.P(x, h, 0)]; W.poly('clad', t if z else t[::-1], col, None, .4, dens=8)
    D.box('trim', -.12, D.W + .12, h, h + .16, -back, .18, (.5, .5, .48), .4, 'flru', dens=10); W.poly('felt', [D.P(-.12, h + .16, .18), D.P(D.W + .12, h + .16, .18), D.P(D.W + .12, h + .16, -back), D.P(-.12, h + .16, -back)], (.1, .1, .1), None, .4, dens=6)
dormer(F, 11.4, 14.0, 6.35, 1.9, 2.6, 1); dormer(F, 15.0, 18.6, 6.35, 1.9, 2.6, 2)
q0 = pe; q1 = np.array((-11.3, 2.6)); F2, R2, B2, L2, y2, _, _ = shell(q0, q1, 9.4, 3.15, 'harl', (.33, .325, .31), .8, y=y); w2 = F2.W
for G, xs in ((F2, (.9, 4.4)), (R2, (4.6, 7.2))):
    for x in xs: window(G, x, SF + .95, 1.05, 1.2, 'two', frame=DK, inside=5); [G.box('trim', x + e, x + e + .42, SF + .9, SF + 2.2, 0, .05, DK, .3, dens=12, occ=False) for e in (-.46, 1.09)]
door(F2, 2.6, SF, 1.15, 2.2, (.03, .03, .035), frame=DK); door(R2, 1.2, SF, 1.2, 2.2, (.03, .03, .035), frame=DK)
for G, x in ((F2, .5), (R2, 2.0)): G.box('trim', -.12, G.W + .12, 3.05, 3.95, 0, .16, (.30, .29, .265), .5, dens=16); G.box('trim', -.2, G.W + .2, 3.95, 4.05, 0, .26, DK, .3, dens=12); sheet(G, 'dunti', (G.W - 6.4) / 2, 3.14, (G.W + 6.4) / 2, 3.84, .172)
R2.box('trim', 2.9, 4.0, .72, 2.1, 0, .35, (.5, .5, .49), .5)
[q.finish() for q in (F2, R2, B2)]; W.poly('felt', [F2.P(0, 3.9, 0), F2.P(w2, 3.9, 0), F2.P(w2, 3.9, -9.4), F2.P(0, 3.9, -9.4)], (.1, .1, .1), None, .5, dens=6)
# ---------------- the white corner building over Chapel Road
F, Rr, B, L, y, u, n = shell((4.2, -3.6), (14.5, -8.17), 8.6, 5.4, 'harl', WH, .75); w = F.W; m = (.56, .5, .36)
for x in (1.2, 5.6, 9.2, 12.4): window(F, x, .72 + 3.0, .95, 1.55, 'tilt', m); surround(F, x, .72 + 3.0, .95, 1.55, m, .14)
F.zone(0, 0, w, .6 + .5, 'harl', (.12, .12, .12), .5)
shutter(F, .9, SF + .85, 1.35, 1.45, (.1, .1, .105)); surround(F, .9, SF + .85, 1.35, 1.45, m, .12); shutter(F, 2.65, SF, 1.0, 2.2, (.1, .1, .105)); sheet(F, 'cafe', .75, SF + 2.28, 3.55, SF + 2.28 + .535, .06); F.box('trim', .71, 3.59, SF + 2.25, SF + 2.85, 0, .055, DK)
window(F, 5.6, SF + .75, .95, 1.6, 'tilt', m, inside=4); surround(F, 5.6, SF + .75, .95, 1.6, m, .14); door(F, 8.9, SF + .1, .95, 2.15, (.62, .62, .6), 1); surround(F, 8.9, SF + .1, .95, 2.15, m, .14)
F.box('trim', 5.6, 10.4, SF + 2.62, SF + 3.44, 0, .05, DK) if False else None
sheet(F, 'barber', 5.1, SF + 2.56, 5.1 + 1.9, SF + 2.56 + .336, .06); window(F, 11.6, SF + .75, 1.2, 1.6, 'two', m, inside=4); surround(F, 11.6, SF + .75, 1.2, 1.6, m, .14)
W.cyl('trim', F.P(4.7, SF + 1.7, .25), F.P(4.7, SF + 2.4, .25), .07, .07, (.6, .6, .6), 8); [W.cyl('trim', F.P(4.7, SF + 1.75 + .16 * i, .25), F.P(4.7, SF + 1.82 + .16 * i, .25), .073, .073, [(.5, .03, .04), (.05, .12, .4)][i % 2], 8, occ=False) for i in range(4)]
dish(F, 3.4, 5.6); dish(F, 11.1, 5.5); pipe(F, 4.1, .8, 5.9); pipe(F, w - .12, .8, 5.9); gutter(F, 0, w, 6.0); window(L, 3, .72 + 3, .9, 1.4); window(Rr, 5.6, 4.9, .7, 1.0)
[q.finish() for q in (F, Rr, B, L)]; roof(F, 8.6, 6.0, 3.1, gl=.05, gr=.05); [gable(q, 3.1) for q in (Rr, L)]; mm = lambda x: F.P(x, 0, -4.3)[[0, 2]]
for x, k in ((.5, 4), (w - .5, 5)): chimney(mm(x), y + 8.3 * S, 2.3, (n[0], n[1]), 2.1, .85, (.6, .59, .55), 'harl', k)
e0 = np.array((14.5, -8.17)); e1 = e0 + u * 3.3 * S; F3, R3, B3, _, y3, _, _ = shell(e0, e1, 8.0, 2.4, 'harl', WH, .75, y=y)                 # lean-to: Glam Rocks
F3.box('trim', .05, 3.35, SF + 2.05, SF + 2.75, 0, .1, DK, dens=16); sheet(F3, 'glam', .35, SF + 2.06, 2.55 + .3, SF + 2.72, .112); door(F3, .75, SF, .95, 2.0, (.6, .6, .58), 1); F3.box('trim', 1.9, 1.96, SF + .6, SF + 1.6, 0, .02, DK)
[q.finish() for q in (F3, R3, B3)]; k = 1.6
W.poly('harl', [F3.P(0, 3.0, 0), F3.P(3.3, 3.0, 0), F3.P(0, 3.0 + k, 0)], WH, None, .7, dens=14, off=F3.off); W.poly('harl', [B3.P(0, 3.0, 0), B3.P(3.3, 3.0, 0), B3.P(3.3, 3.0 + k, 0)], WH, None, .7, dens=8)
W.poly('tile', [F3.P(3.55, 2.88, .2), F3.P(3.55, 2.88, -8.2), F3.P(0, 3.05 + k, -8.2), F3.P(0, 3.05 + k, .2)], (.115, .075, .055), None, .5, dens=9)
# ---------------- the flats up on the bank
def flats(p0, p1, depth, storeys, bays, col, y=None, rcol=(.14, .1, .08)):
    F, Rr, B, L, y, u, n = shell(p0, p1, depth, storeys * 2.75 + .4, 'dash', col, .6, y=y, dens=9, sdens=7, skirt=4); bw = F.W / bays
    for q, nb in ((F, bays), (B, bays), (Rr, 2), (L, 2)):
        for i in range(nb):
            for f in range(storeys): window(q, q.W / nb * (i + .5) - .75, .6 + 1.0 + f * 2.75, 1.5 if i % 2 else 1.1, 1.3, 'two' if i % 2 else 'tilt', col)
    gutter(F, 0, F.W, F.H); [q.finish() for q in (F, Rr, B, L)]; roof(F, depth, F.H, 2.9, .4, 'tile', rcol, gl=.25, gr=.25); [gable(q, 2.9) for q in (Rr, L)]
flats((12.9, -23.7), (31.4, -30.9), 8.2, 3, 9, (.52, .475, .33), land(24, -24)); flats((32.6, -31.3), (50.7, -38.4), 8.2, 3, 9, (.52, .475, .33), land(38, -29))
# ---------------- the pharmacy and Beeches
SR = (.225, .178, .125); F, Rr, B, L, y, u, n = shell((63.75, -34.2), (75.3, -40.85), 8.2, 5.6, 'rubble', SR, .9, sdens=16); w = F.W; dr = (.36, .29, .19)
Rr.col = (.14, .115, .085); SF = .72
for x in (1.3, 4.3, 7.4, 10.6, 13.6, 16.2): window(F, x, .72 + 3.15, 1.0, 1.75, 'tilt', dr); surround(F, x, .72 + 3.15, 1.0, 1.75, dr, .16)
fascia(F, 3.0, SF + 2.35, 8.9, .95, 'pharm', (.62, .62, .61), .16)
window(F, .8, SF + .8, 1.0, 1.6, 'tilt', dr); surround(F, .8, SF + .8, 1.0, 1.6, dr, .16); window(F, 3.6, SF + .65, 1.3, 1.6, 'two', dr, inside=4); shopwin(F, 5.6, SF + .55, 1.6, 1.75, 1, 'shop1', (.6, .6, .6)); door(F, 7.6, SF, 1.3, 2.3, (.05, .05, .06), 2, frame=(.05, .05, .06)); F.box('trim', 9.3, 10.5, SF + .25, SF + 2.25, 0, .04, (.03, .10, .20), .2, dens=14); door(F, 10.75, SF, .95, 2.2, (.3, .22, .15))
F.zone(12.1, 0, w, SF + 2.35, 'brick', (.24, .085, .06), .5); fascia(F, 12.05, SF + 2.35, w - 12.1, .95, 'beeches', (.022, .03, .075), .16); door(F, 12.6, SF, 1.0, 2.25, (.33, .04, .035)); shopwin(F, 14.3, SF + .75, 2.9, 1.55, 1, 'shop3', (.62, .62, .6))
for x in (12.0, 2.8): pipe(F, x, .8, 6.1)
gutter(F, 0, w, 6.2); [q.finish() for q in (F, Rr, B, L)]; roof(F, 8.2, 6.2, 3.3, gl=0, gr=0); [gable(q, 3.45) for q in (Rr, L)]
for x in (3.2, 9.6, 14.6):                                               # little pitched dormers
    D = Frame(W, F.P(x, 0, -.9)[[0, 2]], F.P(x + 1.5, 0, -.9)[[0, 2]], F.P(0, 6.55)[1], 1.55, 'clad', (.55, .55, .53), .3, 14); window(D, .22, .2, 1.06, 1.25, 'two', (.55, .55, .53), False); D.finish()
    W.poly('clad', [D.P(0, 1.55, 0), D.P(1.5, 1.55, 0), D.P(.75, 2.2, 0)], (.55, .55, .53), None, .3, dens=12)
    for z in (0, 1): t = [D.P(1.5 * z, 0, 0), D.P(1.5 * z, 0, -2.2), D.P(1.5 * z, 1.55, -2.2), D.P(1.5 * z, 1.55, 0)]; W.poly('slate', t if z else t[::-1], SLATE, None, .4, dens=8)
    W.poly('slate', [D.P(-.15, 1.42, .15), D.P(.75, 2.3, .15), D.P(.75, 2.3, -3.2), D.P(-.15, 1.42, -2.6)][::-1], SLATE, None, .4, dens=8); W.poly('slate', [D.P(1.65, 1.42, .15), D.P(1.65, 1.42, -2.6), D.P(.75, 2.3, -3.2), D.P(.75, 2.3, .15)], SLATE, None, .4, dens=8)
mm = lambda x: F.P(x, 0, -4.1)[[0, 2]]
for x, k in ((.5, 4), (w * .52, 6), (w - .5, 4)): chimney(mm(x), y + 8.8 * S, 1.9, (n[0], n[1]), 2.0, .85, (.2, .16, .11), 'rubble', k)
# ---------------- the Glenhead Tavern
yg = float(land(88, -48)) + .06; pA, pB = np.array((80.6, -44.2)), np.array((97.6, -54.5)); ug = (pB - pA) / np.linalg.norm(pB - pA); pM = pA + ug * 15.6 * S; stone = (.23, .17, .11); mar = (.105, .018, .03)
def tavern(p, q, depth, hh, rise, spec, long=False):
    F, Rr, B, L, y, u, n = shell(p, q, depth, hh, 'harl', WH, .85, y=yg); w = F.W; g = .6 + .2
    for G in (F, Rr, L): G.zone(0, 0, G.W, g + .62, 'plain', (.10, .105, .115), .6)
    for k, x, ww in spec:
        if k == 'w': window(F, x, g + .75, ww, 1.45, 'two' if ww > 1 else 'sash', stone, frame=(.09, .05, .04), inside=5); surround(F, x, g + .75, ww, 1.45, stone, .15, .05, 'plain'); F.box('plain', x - .2, x + ww + .2, g + 2.2, g + 2.42, 0, .1, stone, .5, dens=14)
        if k == 'd': door(F, x, g - .03, ww, 2.15, (.10, .02, .03), frame=(.1, .03, .03)); surround(F, x, g, ww, 2.12, (.14, .03, .04), .1, .06, 'plain')
        if k == 'l': F.box('trim', x - .05, x + .05, g + 2.0, g + 2.06, 0, .28, DK, occ=False); F.box('trim', x - .1, x + .1, g + 1.6, g + 1.98, .16, .38, (.05, .05, .05), .1, dens=10); F.box('trim', x - .14, x + .14, g + 1.98, g + 2.05, .12, .42, DK, occ=False)
        if k == 'b': W.leafball += [(*F.P(x, g + 1.9, .36), .24)]; F.box('trim', x - .015, x + .015, g + 2.3, g + 2.33, 0, .38, DK, occ=False); W.cyl('trim', F.P(x, g + 1.72, .36), F.P(x, g + 1.9, .36), .05, .13, (.09, .06, .035), 8, occ=False); W.cyl('trim', F.P(x, g + 1.9, .36), F.P(x, g + 2.31, .36), .004, .004, DK, 4, occ=False)
    gutter(F, 0, w, hh + .6); return F, Rr, B, L, y, u, n
F, Rr, B, L, y, u, n = tavern(pA, pM, 9.5, 3.15, 3.0, [('w', 1.0, 1.0), ('l', 2.5, 0), ('w', 3.6, 1.35), ('b', 5.6, 0), ('d', 6.5, 1.2), ('l', 8.3, 0), ('w', 9.0, 1.35), ('b', 11.0, 0), ('w', 11.7, 1.35), ('l', 13.9, 0)])
fascia(F, 5.2, .8 + 2.26, 3.8, .46, 'glenbar', mar, .1, cornice=False); [q.finish() for q in (F, B, L)]; roof(F, 9.5, 3.75, 3.0, gl=.05, gr=0); gable(L, 3.0); chimney(F.P(.5, 0, -4.7)[[0, 2]], y + 5.7 * S, 1.6, (n[0], n[1]), 1.6, .8, (.6, .59, .55), 'harl', 4)
F, Rr, B, L, y, u, n = tavern(pM, pB, 12.0, 3.75, 3.6, [('w', .9, 1.0), ('d', 3.0, 1.2), ('l', 4.7, 0), ('w', 5.6, 1.4), ('b', 7.8, 0), ('w', 9.2, 1.0)])
fascia(F, .25, .8 + 2.52, F.W - .5, .62, 'glen', mar, .12); [q.finish() for q in (F, Rr, B, L)]; roof(F, 12, 4.35, 3.6, gl=.05, gr=.05); [gable(q, 3.6) for q in (Rr, L)]; chimney(F.P(F.W - .5, 0, -6)[[0, 2]], y + 7.0 * S, 1.6, (n[0], n[1]), 1.8, .8, (.6, .59, .55), 'harl', 4); Rr.box('trim', 2.6, 3.2, 3.0, 3.5, 0, .3, (.12, .12, .12), .3)
# ================================================= south side
# ---------------- the grey hall on the far corner of Old Street
F, Rr, B, L, y, u, n = shell((-84.9, 37.9), (-95.1, 39.6), 14.5, 6.2, 'harl', (.36, .335, .28), 1.2, dens=14)
for q, nb in ((F, 4), (Rr, 4), (L, 4)):
    for i in range(nb):
        x = q.W / nb * (i + .5) - .6; q.hole(x, 4.4, x + 1.2, 5.9, .16); sheet(q, 'boards', x, 4.4, x + 1.2, 5.9, -.16); surround(q, x, 4.4, 1.2, 1.5, (.33, .27, .2), .15); window(q, x, 1.6, 1.2, 1.6, 'two', (.3, .26, .2), inside=6)
gutter(F, 0, F.W, 6.8); [q.finish() for q in (F, Rr, B, L)]; roof(F, 14.5, 6.8, 3.4, .4, hip=True, col=(.17, .165, .16))
# ---------------- the old stone villa on Old Street
F, Rr, B, L, y, u, n = shell((-56.5, 28.9), (-63.7, 30.3), 13.5, 5.8, 'rubble', (.21, .175, .125), 1, dens=16, sdens=16)
for q, xs in ((F, (1.2, 4.4, 7.4)), (Rr, (1.0, 4.2, 7.4, 10.6))):
    for x in xs: window(q, x, 3.9, 1.05, 1.6, 'sash', dr); surround(q, x, 3.9, 1.05, 1.6, dr, .15); x > 5 and q is F or window(q, x, 1.5, 1.05, 1.5, 'sash', dr)
fascia(Rr, .4, 3.0, 7.0, .5, 'envy', DK, .12); awning(Rr, .4, 3.0, 7.0, .4, .8, (.02, .03, .08)); gutter(F, 0, F.W, 6.4); [q.finish() for q in (F, Rr, B, L)]; roof(F, 13.5, 6.4, 3.4, hip=True); dormer(F, 1.4, 4.4, 6.5, 1.7, 3, 1); chimney(F.P(8.4, 0, -6)[[0, 2]], y + 8.4 * S, 2.6, (n[0], n[1]), 1.8, .8, (.2, .16, .11), 'rubble', 5)
# ---------------- the brick flats behind the wall
BF, BB = (.36, .235, .13), (.22, .085, .05)
def brickflats(p0, p1, depth, y=None, st_=3):
    F, Rr, B, L, y, u, n = shell(p0, p1, depth, st_ * 2.8, 'brick', BF, .5, y=y, dens=16, sdens=14)
    for q in (F, Rr, B, L):
        for f in range(1, st_ + 1): q.zone(0, .6 + f * 2.8 - .45, q.W, .6 + f * 2.8 - .18, 'brick', BB, .4)
        nb = max(2, int(q.W / 3.2))
        for i in range(nb):
            x = q.W / nb * (i + .5) - .6
            for f in range(st_): window(q, x, .6 + .95 + f * 2.8, 1.2, 1.35, 'two', BB, inside=(i * 3 + f) % 8)
    x = F.W * .5; D = 1.1; F.box('brick', x - 1.9, x + 1.9, 0, .6 + st_ * 2.8, 0, D, BB, .5, 'flr', dens=14)
    for f in range(st_): F.box('trim', x - 1.2, x + 1.2, .6 + 1.0 + f * 2.8, .6 + 2.3 + f * 2.8, D, D + .05, UPVC, .1, dens=12); sheet(F, f'win{(f * 3 + 2) % 8}', x - 1.12, .6 + 1.07 + f * 2.8, x - .03, .6 + 2.22 + f * 2.8, D + .056, 'glass', occ=False); sheet(F, f'win{(f * 3 + 2) % 8}', x + .03, .6 + 1.07 + f * 2.8, x + 1.12, .6 + 2.22 + f * 2.8, D + .056, 'glass', occ=False)
    gutter(F, 0, F.W, F.H); [q.finish() for q in (F, Rr, B, L)]; roof(F, depth, F.H, 2.7, .45, 'tile', (.12, .1, .088), hip=True); e = F.H; W.poly('tile', [F.P(x - 2.2, e - .15, D + .4), F.P(x + 2.2, e - .15, D + .4), F.P(x, e + 1.2, 0)][:3], (.12, .1, .088), None, .4, dens=8)
    W.poly('tile', [F.P(x + 2.2, e - .15, D + .4), F.P(x + 2.2, e - .15, -.6), F.P(x, e + 1.7, -2.2), F.P(x, e + 1.2, 0)], (.12, .1, .088), None, .4, dens=8); W.poly('tile', [F.P(x - 2.2, e - .15, -.6), F.P(x - 2.2, e - .15, D + .4), F.P(x, e + 1.2, 0), F.P(x, e + 1.7, -2.2)], (.12, .1, .088), None, .4, dens=8)
brickflats((-40.4, 27.0), (-49.8, 29.0), 10.5); brickflats((-38.0, 33.5), (-36.9, 37.5), 9, None) if False else None
# ---------------- the groomer's hut
F, Rr, B, L, y, u, n = shell((72.9, -26.3), (68.9, -23.8), 6, 3.0, 'harl', (.42, .42, .4), .7, y=.5); 
window(F, .8, 1.5, 1.6, 1.3, 'three'); door(F, 3.6, .72, 1.0, 2.1, (.2, .22, .3)); window(Rr, 1.5, 1.5, 1.3, 1.3); window(L, 1.5, 1.5, 1.3, 1.3); [q.box('trim', -.15, q.W + .15, 3.35, 3.7, 0, .18, (.08, .09, .12), .3) for q in (F, Rr, B, L)]; [q.finish() for q in (F, Rr, B, L)]; W.poly('felt', [F.P(-.2, 3.7, .2), F.P(F.W + .2, 3.7, .2), F.P(F.W + .2, 3.7, -6.2), F.P(-.2, 3.7, -6.2)], (.1, .1, .1), None, .5, dens=6)
# ================================================= the neighbours, seen past the ends and over the roofs
def plain(p0, p1, depth, storeys, col, mat='harl', rc=SLATE, hip=False, y=None):
    F, Rr, B, L, y, u, n = shell(p0, p1, depth, storeys * 2.75 + .2, mat, col, .7, y=y, dens=5, sdens=4, skirt=1.6)
    for q in (F, Rr, B, L):
        nb = max(1, int(q.W / 3.6))
        for i in range(nb):
            for f in range(storeys):
                x = q.W / nb * (i + .5) - .6; q.hole(x, 1.6 + f * 2.75, x + 1.2, 2.95 + f * 2.75, .12); a = SH[f'win{(i * 5 + f * 3) % 8}']; q.q('glass', x, 1.6 + f * 2.75, x + 1.2, 2.95 + f * 2.75, -.1, lit(f'win{(i * 5 + f * 3) % 8}'), uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=4)
                q.box('trim', x + .57, x + .63, 1.6 + f * 2.75, 2.95 + f * 2.75, -.1, -.05, UPVC, 0, 'f', dens=4, occ=False)
    [q.finish() for q in (F, Rr, B, L)]; roof(F, depth, F.H, 2.8, .3, 'slate', rc, hip=hip, gl=.1, gr=.1); hip or [gable(q, 2.8) for q in (Rr, L)]; chimney((np.array(p0) + p1) / 2 - n * depth / 2 * S, y + (F.H + 2.2) * S, 1.6, (n[0], n[1]), 1.5, .8, (.3, .26, .2), 'harl', 4)
plain((-121.4, 18.2), (-90.3, 12.2), 7.6, 2, (.5, .46, .37), rc=(.13, .11, .1)); plain((-138.5, 26.3), (-133.2, 25.3), 18, 2, (.48, .45, .4), hip=True); plain((-150.4, 37), (-141.5, 35.7), 17, 2, (.5, .47, .42), hip=True)
plain((-116, 48.4), (-143, 50.3), 8.6, 2, (.44, .4, .33)); plain((-153.8, 57), (-160, 57.4), 9, 2, (.5, .48, .42)); plain((-19.5, -26.3), (-13.4, -28.2), 11, 2, (.5, .48, .42)); plain((-2.6, -23.4), (7.1, -26.6), 9.4, 2, (.5, .48, .42), y=land(3, -26)); plain((-6.5, -33.2), (1.1, -36.1), 20, 2, (.5, .46, .37))
plain((-104, -8.8), (-101.3, -12.2), 14, 2, (.48, .45, .4)); plain((-92.6, -.9), (-88.5, -5.7), 14, 2, (.48, .45, .4)); plain((119.9, -72.2), (136.5, -77.4), 9, 2, (.48, .45, .4), y=.55); plain((160.6, -87.6), (166.4, -90), 10, 2, (.5, .48, .42)); plain((140.4, -81.2), (146.4, -83.5), 17, 2, (.44, .36, .28)); plain((57.0, -67.7), (67.6, -72.1), 14, 1, (.3, .2, .13), 'brick'); plain((36, -78), (43, -81), 10, 2, (.5, .48, .42)); plain((-50.1, 52.7), (-56.7, 53.9), 21, 2, (.4, .3, .2), 'brick'); plain((-78.6, 57.5), (-92.9, 60), 9, 2, (.45, .42, .36)); plain((175, -60), (185, -64), 14, 2, (.45, .42, .36))
for a in ((-34, 62), (-52, 104), (92, 128), (70, 118), (112, 108), (136, 84), (150, 100)): pass
for (x0, z0), (x1, z1), n in (((60, 118), (120, 100), 6), ((-60, 118), (40, 104), 9), ((-150, 96), (-80, 104), 6), ((-60, -52), (-20, -66), 4), ((-140, -40), (-70, -62), 6), ((150, -120), (210, -146), 5), ((-215, 74), (-160, 82), 5), ((60, -110), (110, -128), 4), ((-190, 14), (-160, 8), 3)):
    for i in range(n):
        x, z = x0 + (x1 - x0) * (i + .5) / n, z0 + (z1 - z0) * (i + .5) / n; d = np.array([x1 - x0, z1 - z0], float); d /= np.linalg.norm(d); d = d * 3.6 * (1 if z < st(0, 0)[1] * 0 + (z if z < 0 else -1e9) + .5 else -1); plain((x - d[0], z - d[1]), (x + d[0], z + d[1]), 8.5, 2, [(.5, .48, .42), (.44, .4, .33), (.35, .24, .16), (.52, .5, .46)][(i * 7 + n) % 4], rc=[SLATE, (.14, .1, .08), (.12, .11, .105)][i % 3], hip=i % 3 == 1)
for i in range(9): plain((-34 + i * 11, 78 - i * 3), (-41 + i * 11, 80 - i * 3), 9, 2, [(.5, .48, .42), (.44, .4, .33), (.35, .24, .16)][i % 3], y=-1.1)
