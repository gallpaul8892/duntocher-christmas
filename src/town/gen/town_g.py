# ================================================= yards, courts and fences the aerial photographs show
def yards():
    """each paved court, less whatever stands or runs through it"""
    o = []
    for m_, c, p in gmap.YARD: g = Polygon(p).buffer(0); z = g.buffer(4); o.append((m_, c, g.difference(ROADP.intersection(z)).difference(PAVEP.intersection(z)).difference(PATHP.intersection(z)).difference(near_(g).buffer(.05))))
    for ks, w, m_, c in ((('sp_campus',), 3.2, 'slab', (.215, .208, .195)), (('sp_skyA', 'sp_skyB', 'sp_skyC', 'sp_skyD'), 1.5, 'tar', (.115, .112, .107))):
        u = unary_union([b['poly'] for b in bld.BLD if b['kind'] in ks]); g = u.buffer(w, join_style=2); o.append((m_, c, g.difference(near_(g).buffer(.02)).difference(ROADP.intersection(g)).difference(PAVEP.intersection(g)).difference(PATHP.intersection(g))))
    return o
def town(s):
    W = s.w; r = random.Random(s.I * 53 + s.J)
    for i, (m_, c, g) in enumerate(once('yards', yards)):
        if not g.is_empty and g.intersects(s.big): s.surf.append((m_, g, c, 1.6)); m_ != 'chips' and s.clear.append(g)
    pg = Polygon(gmap.MUGA)
    if pg.intersects(s.big):
        s.surf.append(('tar', pg, (.150, .066, .050), 2)); s.clear.append(pg.buffer(.6)); a = [np.array(p, float) for p in gmap.MUGA + gmap.MUGA[:1]]; m, u, L, Wd = mrr(pg); v = np.array([-u[1], u[0]])
        for p, q in zip(a, a[1:]): e = (q - p) / np.linalg.norm(q - p); k = np.linalg.norm((p + q) / 2 - m - v * Wd / 2) < 1; [s.panels('rail', z, 2.6, 2.4, (.05, .14, .08)) for z in (([p, p + (q - p) * .42], [p + (q - p) * .52, q]) if k else ([p, q],))]
        for t, w in ((Wd / 2 - .5, .035), (-Wd / 2 + .5, .035)): c = m + v * t; paint(s, [c - u * (L / 2 - .5) - v * w, c + u * (L / 2 - .5) - v * w, c + u * (L / 2 - .5) + v * w, c - u * (L / 2 - .5) + v * w], WHT, .5)
        for t in (-L / 2 + .5, 0, L / 2 - .5): c = m + u * t; paint(s, [c - v * (Wd / 2 - .5) - u * .035, c + v * (Wd / 2 - .5) - u * .035, c + v * (Wd / 2 - .5) + u * .035, c - v * (Wd / 2 - .5) + u * .035], WHT, .5)
        for sg in (-1, 1):                                                  # a goal with a hoop over it at each end
            c = m + u * sg * (L / 2 - .45)
            if not s.inside(*c): continue
            y = s.yoff(*c); f = bframe(s, c, v, y, w=3.0); cy = lambda p, q, k: W.cyl('trim', p, q, k * S, k * S, (.62, .62, .60), 7); [cy(f.P(x, -.1, 0), f.P(x, 2.0, 0), .05) for x in (0, 3.)]; cy(f.P(0, 2., 0), f.P(3., 2., 0), .05); cy(f.P(1.5, 2., 0), f.P(1.5, 3.4, 0), .05); obox(s, f, .7, 2.3, 2.7, 3.7, -.05, .05, 'trim', (.60, .60, .58)); solid(s, f, 0, 3.0, -.06, .06)
    pg = Polygon(gmap.TOTS); pg.intersects(s.big) and playpark(s, pg, 77)
