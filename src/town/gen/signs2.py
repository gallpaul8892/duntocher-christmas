"""Name boards for Clydebank's shops, schools, churches and public buildings: plain lettering, nobody's logo. out/sheet2.webp and tmp/signs2.json. python3 signs2.py"""
import json, sys, random, hashlib, cairocffi as C, numpy as np, cv2, os
from base import *; import cbmap
def poi():
    """[(name, kind, x, z)]"""
    out = []; seen = set()
    for t, i, g, p in cbmap.RAW:
        n = g.get('name'); k = next((g[a] for a in ('shop', 'amenity', 'office', 'leisure', 'tourism', 'healthcare', 'craft', 'railway') if a in g), None) or (g.get('building') if g.get('building') not in (None, 'yes', 'house', 'residential', 'apartments') else 'yes' if 'building' in g else None)
        if not n or not k or k in ('park', 'artwork', 'clock', 'parking', 'attraction', 'garden', 'playground', 'pitch', 'golf_course', 'grave_yard', 'rail', 'station', 'halt', 'platform', 'nature_reserve') or len(n) > 46: continue
        q = [(wx(a[1]), wz(a[0])) for a in (p if t in 'nw' else max((r for m, r in p), key=len))]; c = Polygon(q).centroid if len(q) > 3 else Point(q[0])
        if not FULL.contains(c) or not newside(c.x, c.y): continue
        if (n, round(c.x / 30), round(c.y / 30)) in seen: continue
        seen.add((n, round(c.x / 30), round(c.y / 30))); out.append((n, k, float(c.x), float(c.y)))
    return out
POI = cached('poi', poi)
STATIONS = {'Singer': 1, 'Clydebank': 1, 'Dalmuir': 1, 'Drumry': 1, 'Yoker': 1, 'Kilpatrick': 1}
KNOWN = {'Asda': ('#5f9c1c', '#ffffff'), 'Asda Café': ('#5f9c1c', '#ffffff'), 'Aldi': ('#14245c', '#ffffff'), 'Iceland': ('#c4141c', '#ffffff'), 'The Food Warehouse': ('#1a1c20', '#ffffff'), 'Boots': ('#0c2f7c', '#ffffff'), 'Primark': ('#1f9ad6', '#ffffff'), "McDonald's": ('#24281f', '#f7c21a'), 'William Hill': ('#0d2348', '#ffffff'), 'Day-Today': ('#0f7a35', '#ffd21a'), 'Day-Today Express': ('#0f7a35', '#ffd21a'), 'Greggs': ('#0a3a72', '#ffffff'), 'Argos': ('#d2161c', '#ffffff'), 'B&M Bargains': ('#12388c', '#ff7d1a'), 'Home Bargains': ('#1c3c94', '#ffffff'), 'Matalan': ('#1a1a1c', '#ffffff'), 'TK Maxx': ('#b3121a', '#ffffff'), 'KFC': ('#a80f16', '#ffffff'), 'Burger King': ('#4a1c0e', '#f5a623'), 'Lidl': ('#0b4ea2', '#ffe11a'), 'Spar': ('#0f7a35', '#ffffff'), 'Co-op Food': ('#0d95b3', '#ffffff'), 'Smyths': ('#1b3f9c', '#ffd21a'), 'TJ Hughes': ('#5a1a6a', '#ffffff'), 'Sports Direct': ('#16264c', '#ffffff'), 'Subway': ('#0f6a35', '#ffd21a'), "Domino's": ('#0b5c96', '#ffffff'), 'Starbucks': ('#0b5a3c', '#ffffff'), "Nando's": ('#1a1a1a', '#d9304a'), 'Omniplex': ('#101418', '#e23a2e'), 'B&Q': ('#d96a0a', '#ffffff'), 'Dunelm': ('#2b4a3c', '#f0ece2'), 'Farmfoods': ('#0f3c8c', '#ffd21a'), 'Shell': ('#f5c31a', '#b3121a'), 'BP': ('#0f7a35', '#ffe11a'), 'JET': ('#f5c31a', '#12315e'), 'Jet': ('#f5c31a', '#12315e'), 'Keystore': ('#b3121a', '#ffffff'), 'KeyStore': ('#b3121a', '#ffffff'), 'Nisa Local': ('#8a1420', '#ffffff'), 'Scotmid': ('#0f5aa0', '#ffffff'), 'Go Outdoors': ('#1d3a24', '#ffffff'), 'Clyde Shopping Centre': ('#e9ebea', '#1a5a5a'), 'PureGym': ('#101820', '#22c3c9'), 'Club 3000 Bingo': ('#3a1470', '#ffd21a')}
def style(n, k):
    if n in KNOWN: return KNOWN[n], 'Fira Sans' if len(n) % 2 else 'Poppins'
    h = int(hashlib.md5(n.encode()).hexdigest(), 16); r = random.Random(h)
    if k in ('school', 'kindergarten', 'college'): return r.choice([('#1d3c78', '#f2e8b8'), ('#7a1f2e', '#ffffff'), ('#1f5a4a', '#ffffff')]), 'Poppins'
    if k in ('place_of_worship', 'church', 'events_venue'): return r.choice([('#17305a', '#e9eef8'), ('#3a1420', '#f1dfae'), ('#24402f', '#f1ead2')]), 'Lora'
    if k in ('police',): return ('#12315e', '#ffffff'), 'Fira Sans'
    if k in ('townhall', 'library', 'community_centre', 'doctors', 'hospital', 'social_facility', 'fitness_centre', 'sports_centre', 'swimming_pool', 'museum', 'civic'): return r.choice([('#e8e6de', '#1d3a4a'), ('#23507a', '#ffffff'), ('#f0efe9', '#5a1f3a')]), 'Fira Sans'
    if k in ('pub', 'bar'): return r.choice([('#16281f', '#e9c875'), ('#231016', '#e9c875'), ('#10131a', '#d8b46a')]), 'Lora'
    return r.choice([('#8a1420', '#ffffff'), ('#12315e', '#ffffff'), ('#1c1d20', '#f2f2ee'), ('#1f5a34', '#ffffff'), ('#e9e6dc', '#26282c'), ('#d9a514', '#1a1a1a'), ('#4a2368', '#ffffff'), ('#0f6a72', '#ffffff'), ('#b8481c', '#fff6e6'), ('#2a2d33', '#ffd98a')]), r.choice(['Poppins', 'Fira Sans', 'Archivo Black', 'Overpass', 'Barlow Condensed', 'Figtree'])
hx = lambda c: tuple(int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
def clock(c, x, y, h):
    m = h / 2; cx, cy = x + m, y + m; c.set_source_rgb(.93, .92, .86); c.arc(cx, cy, m, 0, 6.2832); c.fill(); c.set_source_rgb(.06, .06, .07)
    for r_, w in ((m * .96, m * .03), (m * .74, m * .015)): c.set_line_width(w); c.arc(cx, cy, r_, 0, 6.2832); c.stroke()
    c.select_font_face('Lora', 0, 1); c.set_font_size(m * .25)
    for i, t in enumerate('XII I II III IIII V VI VII VIII IX X XI'.split()): a = np.pi * 2 * i / 12; c.save(); c.translate(cx + np.sin(a) * m * .85, cy - np.cos(a) * m * .85); c.rotate(a); e = c.text_extents(t); c.scale(.8, 1); c.move_to(-e[2] / 2 - e[0], m * .08); c.show_text(t); c.restore()
    for a, l, w in ((np.pi * 2 * (11 + 52 / 60) / 12, .48, .085), (np.pi * 2 * 52 / 60, .72, .055)): c.set_line_width(m * w); c.move_to(cx - np.sin(a) * m * .12, cy + np.cos(a) * m * .12); c.line_to(cx + np.sin(a) * m * l, cy - np.cos(a) * m * l); c.stroke()
    c.arc(cx, cy, m * .07, 0, 6.2832); c.fill()
GEN = [('Barber', '#1c1d20', '#f2f2ee', 'Archivo Black'), ('Hair & Beauty', '#c98fa2', '#2a1420', 'Lora'), ('Nail Studio', '#f0ece6', '#8a2a55', 'Poppins'), ('Café', '#24402f', '#f3e8c8', 'Lora'), ('Coffee House', '#3a2417', '#f0dcb8', 'Lora'), ('Bakery', '#e9dfc8', '#7a2a14', 'Lora'), ('Fish & Chips', '#12315e', '#ffd84a', 'Archivo Black'), ('Pizza  Kebab  Burgers', '#a51d1d', '#fff3d0', 'Archivo Black'), ('Chinese Takeaway', '#8a1420', '#f2c94a', 'Poppins'), ('Indian Takeaway', '#3a1420', '#f2b04a', 'Lora'), ('Newsagent', '#1f4f9a', '#ffffff', 'Archivo Black'), ('Pharmacy', '#0f7a4a', '#ffffff', 'Poppins'), ('Dry Cleaners', '#2478a8', '#ffffff', 'Poppins'), ('Solicitors', '#1a2233', '#d8dde8', 'Lora'), ('Estate Agents', '#0f5f6b', '#ffffff', 'Figtree'), ('Phone Repairs', '#1b1b3a', '#57e0ff', 'Barlow Condensed'), ('Vape Shop', '#22242a', '#9be15d', 'Archivo Black'), ('Tattoo', '#141414', '#e9c875', 'Lora'), ('Florist', '#e6efe0', '#2f6a34', 'Lora'), ('Butcher', '#7a1420', '#ffffff', 'Overpass'), ('Off Sales', '#4a2368', '#ffffff', 'Archivo Black'), ('Charity Shop', '#e8e4d8', '#0f5f6b', 'Poppins'), ('Bookmaker', '#0f5a34', '#ffffff', 'Archivo Black'), ('Credit Union', '#1d3c78', '#ffffff', 'Figtree'), ('Advice Centre', '#dfe3e6', '#1d3a5a', 'Figtree'), ('Travel', '#0a5ea8', '#ffffff', 'Figtree')]
def sheet():
    W = 2048; items = []; sf = C.ImageSurface(C.FORMAT_RGB24, 8, 8); c = C.Context(sf); H = 58
    for n, k in sorted({(n, k) for n, k, x, z in POI}): (bg, fg), f = style(n, k); c.select_font_face(f, 0, 1); c.set_font_size(32); w = c.text_extents(n)[4]; items.append((n, bg, fg, f, int(min(620, max(170, w + 46))), H, 0))
    for n, bg, fg, f in GEN: c.select_font_face(f, 0, 1); c.set_font_size(32); w = c.text_extents(n)[4]; items.append(('gen:' + n, bg, fg, f, int(max(190, w + 60)), H, 2))
    for n in STATIONS: items.append(('stn:' + n, '#f4f5f7', '#1b2a63', 'Fira Sans', 330, H, 1))
    # boards keep their place on the sheet for good, because finished tiles point at them; new ones go on the end
    LF = TMP + 'signs2_layout.json'; lay = json.load(open(LF)) if os.path.exists(LF) else {}; HH = 3072; ends = {}
    for n, (x, j, w) in lay.items(): ends[j] = max(ends.get(j, 0), x + w + 4)
    seen = set(); items = [i for i in items if not (i[0] in seen or seen.add(i[0]))]; items.sort(key=lambda i: -i[4]); rows = {}
    for it in items:
        if it[0] not in lay:
            j = next((j for j in sorted(ends) if ends[j] + it[4] <= W), len(ends)); lay[it[0]] = [ends.get(j, 0), j, it[4]]; ends[j] = ends.get(j, 0) + it[4] + 4
        x, j, w = lay[it[0]]; rows.setdefault(j, []).append((x, it[:4] + (w,) + it[5:]))
    assert len(ends) * (H + 4) < HH - 240, 'the second sign sheet is full'
    json.dump(lay, open(LF, 'w')); sf = C.ImageSurface(C.FORMAT_RGB24, W, HH); c = C.Context(sf); c.set_source_rgb(.1, .1, .1); c.paint(); UV = {}
    for j, r in rows.items():
        y = j * (H + 4)
        for x, (n, bg, fg, f, w, h, st) in r:
            c.save(); c.rectangle(x, y, w, h); c.clip(); g = C.LinearGradient(0, y, 0, y + h); a = hx(bg); g.add_color_stop_rgb(0, *[min(1, v * 1.06) for v in a]); g.add_color_stop_rgb(1, *[v * .90 for v in a]); c.set_source(g); c.paint(); t = n[4:] if st else n; c.select_font_face(f, 0, 1); fs = 32.; c.set_font_size(fs); e = c.text_extents(t)
            if e[4] > w - 30: fs *= (w - 30) / e[4]; c.set_font_size(fs); e = c.text_extents(t)
            c.set_source_rgb(*hx(fg)); c.move_to(x + w / 2 - e[2] / 2 - e[0], y + h / 2 + fs * .34); c.show_text(t); c.restore(); UV[n] = (x / W, 1 - (y + h) / HH, (x + w) / W, 1 - y / HH, w / h)
    z = 230; clock(c, W - z - 4, HH - z - 4, z); UV['clock'] = ((W - z - 4) / W, 4 / HH, (W - 4) / W, (z + 4) / HH, 1.)
    im = np.frombuffer(sf.get_data(), np.uint8).reshape(HH, W, 4)[..., :3].copy(); cv2.imwrite(OUT + 'sheet2.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 86]); json.dump(UV, open(TMP + 'signs2.json', 'w')); cv2.imwrite('/tmp/w/sheet2.jpg', im); print(len(items), 'boards', im.shape, os.path.getsize(OUT + 'sheet2.webp') // 1024, 'KB')
if __name__ == '__main__': sheet()
