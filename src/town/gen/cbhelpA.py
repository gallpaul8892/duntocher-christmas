# ================================================= odds and ends round Singer station and the Atlantis (exec'd after cbpaulg2.py)
HAZ = sbox(545, 1255, 620, 1345)
def helpA_pre(s):
    if not HAZ.intersects(s.big): return
    # black bars along the pavement south of the Atlantis, rough grass and bushes behind
    s.panels('rail', kbl(1275.5, 1309.0, 5.05, 5.), 1.75, 2.); r = random.Random(19)
    for k in range(34): z = 1276 + r.random() * 32; q = kbp(z, 5.9 + 5.5 * r.random()); s.inside(*q) and s.bush.append((k % 2, float(q[0]), float(q[1]), r.uniform(1.0, 2.3)))
def helpA_things(s):
    if not HAZ.intersects(s.big): return
    # the kerbside rail in front of the station, on the bridge deck
    b = next((q for q in SP.BRIDGES if q['id'] == 97696462), None); dd, yy = zip(*deck_of(b)); l = b['l']; pts = []
    for z in np.arange(1311.9, 1321.2, 1.85):
        p = kbp(z, -3.45); t = l.project(Point(p)); pts.append((p, float(np.interp(t, dd, yy)) + KH + .03))
    for (p, y0), (q, y1) in zip(pts, pts[1:]):
        m = (p + q) / 2
        if s.inside(*m): u = (q - p) / np.linalg.norm(q - p); s.w.put('guard', (m[0], (y0 + y1) / 2 + .02, m[1]), u, np.linalg.norm(q - p), 1.1 * S, (1, 1, 1), .4, sh=(y1 - y0) / np.linalg.norm(q - p), n=0.)
_pre0, _things0 = paulpre, paulthings
def paulpre(s): _pre0(s); helpA_pre(s)
def paulthings(s): _things0(s); helpA_things(s)
