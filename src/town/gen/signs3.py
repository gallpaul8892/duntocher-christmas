"""The third sign sheet: boards for shops, bars and offices that were looked at in photographs, each in its own colours. Lettering is set in free fonts and nobody's logo is drawn.
out/sheet3.webp and tmp/signs3.json: SG3[name] = (u0, v0, u1, v1, aspect). python3 signs3.py"""
import sys, os, json, math, random, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.append(H + '/../../real/src'); T = H + '/../tmp/'
import cairocffi as C
from art import bg, text, edge, hexc
W, HH, PX = 2048, 2048, 64                                     # 64 dots to a metre
B = {}; BC = {}
def marble(c, X, Y, s=5):
    r = random.Random(s)
    for i in range(46):
        x, y = r.uniform(-20, X), r.uniform(0, Y); c.set_source_rgba(*((.80, .74, .66) if i % 3 else (.22, .18, .16)), r.uniform(.10, .34)); c.set_line_width(r.uniform(.8, 3.2)); c.move_to(x, y)
        for k in range(4): x += r.uniform(12, 44); y += r.uniform(-16, 16); c.line_to(x, y)
        c.stroke()
def rect(c, x, y, w, h, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.arc(x, y, r, 0, 6.2832); c.fill()
def pol(c, p, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def spaced(c, s, x, y, size, col, font, gap):
    """widely spaced capitals"""
    c.select_font_face(font, 0, 1); c.set_font_size(size); ws = [c.text_extents(q)[4] for q in s]; t = sum(ws) + gap * (len(s) - 1); u = x - t / 2; c.set_source_rgb(*hexc(col))
    for q, w in zip(s, ws): c.move_to(u, y + size * .35); c.show_text(q); u += w + gap
def board(n, w, h, col, *L, dark=.88, trim=None):
    """a board w x h metres. L = (words, x 0..1, y 0..1, size as a share of the height, colour, font, extra)"""
    def f(c, X, Y):
        a = hexc(col); bg(c, X, Y, col, '#%02x%02x%02x' % tuple(int(255 * v * dark) for v in a))
        for q in L:
            if callable(q): q(c, X, Y); continue
            s, x, y, z, k, ft, *o = q; o = o[0] if o else {}
            if o.get('gap'): spaced(c, s, X * x, Y * y, Y * z, k, ft, o['gap'] * Y)
            else: text(c, s, X * x if o.get('al') != 'l' else X * x, Y * y, Y * z, k, ft, X * o.get('max', .94), **{q: o[q] for q in ('it', 'bold') if q in o}, **({'align': 'l'} if o.get('al') == 'l' else {}))
        trim and edge(c, X, Y, trim, 3)
    B[n] = (w, h, f); BC[n] = col
AB, PO, FS, LO, OS, PA, AN = 'Archivo Black', 'Poppins', 'Fira Sans', 'Lora', 'Oswald SemiBold', 'Pacifico', 'Anton'
# ---- Parkhall, Duntocher Road
board('ladb', 3.6, .8, '#d5131f', ('Ladbrokes', .46, .5, .52, '#ffffff', PO, dict(bold=1)))
board('rajas', 4.6, .8, '#14204e', lambda c, X, Y: rect(c, X * .62, 0, X * .38, Y, '#c21c26'), ("RAJA'S", .32, .5, .66, '#f4f4f2', AB, dict(max=.5)), ('Fast food', .81, .36, .27, '#ffffff', PO, dict(max=.32, bold=1)), ('Kebabs  Pizza  Curry', .81, .70, .19, '#ffe9a8', PO, dict(max=.34)))
board('willis', 7.2, 1.0, '#f1f2f2', lambda c, X, Y: (pol(c, [(X * .19, Y * .12), (X * .165, Y * .58), (X * .215, Y * .58)], '#e8541c'), disc(c, X * .19, Y * .62, Y * .21, '#e8541c'), rect(c, X * .76, Y * .16, X * .010, Y * .30, '#e8541c'), rect(c, X * .7425, Y * .27, X * .045, Y * .075, '#e8541c')), ('willis', .335, .54, .46, '#2b2e33', PO, dict(max=.3)), ('pharmacy', .585, .54, .46, '#2b2e33', PO, dict(max=.4, bold=1)), dark=.94)
board('coopk', 9.6, .9, '#1c2a5e', ('KeyStore', .24, .44, .50, '#ffffff', AB, dict(it=1, max=.3)), ('* * * * * * *', .24, .80, .18, '#f0c23a', PO, dict(max=.2)), lambda c, X, Y: (rect(c, X * .70, Y * .06, X * .27, Y * .88, '#f3f4f3'),), ('Clydebank', .785, .5, .34, '#27315f', PA, dict(max=.16)), ('Co-op', .905, .5, .36, '#4f8f3a', PO, dict(max=.1, bold=1)))
board('npark', 5.2, .85, '#34373b', lambda c, X, Y: pol(c, [(0, 0), (X * .34, 0), (X * .20, Y * .55), (0, Y * .8)], '#5fae2e'), ('new parkhall', .62, .42, .50, '#f07a1c', AB, dict(max=.5)), ('Chinese takeaway   0141', .30, .86, .16, '#e8e8e4', PO, dict(max=.5)))
board('ulook', 4.0, .85, '#d4d2cf', lambda c, X, Y: (disc(c, X * .15, Y * .5, Y * .34, '#7a5a66'), disc(c, X * .15, Y * .5, Y * .26, '#d4d2cf')), ('ULTIMATE LOOK', .60, .40, .34, '#7a5a66', LO, dict(max=.72, bold=1)), ('HAIR SALON', .60, .76, .20, '#7a5a66', PO, dict(max=.6)))
board('lsx', 11.0, .85, '#c8242c', ('NEWSAGENTS', .15, .5, .44, '#ffffff', PO, dict(max=.2, bold=1)), ('LS', .322, .5, .66, '#f3cf35', AB, dict(max=.1, it=1)), ('XPRESS', .49, .5, .66, '#ffffff', AB, dict(max=.24, it=1)), ('LICENSED GROCER', .80, .5, .42, '#ffffff', PO, dict(max=.34, bold=1)))
# ---- Kilbowie Road by Radnor Street
board('vape', 5.4, .85, '#16181d', lambda c, X, Y: rect(c, X * .22, Y * .08, X * .50, Y * .84, '#e6e7e8'), ('Kilted Vapor', .47, .5, .46, '#1f5f9a', AB, dict(max=.44)), ('0141', .86, .34, .24, '#e9eaea', PO, dict(max=.2, bold=1)), ('Vape shop', .86, .68, .20, '#e9eaea', PO, dict(max=.2)))
board('adriano', 5.0, .9, '#efeee9', ("ADRIANO'S", .52, .46, .56, '#c5202a', FS, dict(max=.56, bold=1)), ('FISH & CHIPS        PIZZERIA', .52, .86, .15, '#8a8a86', PO, dict(max=.6)), lambda c, X, Y: [rect(c, X * x + i * Y * .15, Y * .36 + ((i) % 2) * Y * .15, Y * .13, Y * .13, '#c5202a') for x in (.06, .84) for i in range(4)])
board('bbq', 4.0, .85, '#b01c22', ('BBQ HUT', .5, .42, .52, '#fff3d0', AB, dict(max=.8)), ('Peri peri   Desserts', .5, .82, .20, '#ffffff', PO, dict(max=.7)))
board('titan', 4.6, .8, '#191613', ('TITAN TATTOO', .5, .5, .56, '#c79a4a', LO, dict(max=.86, bold=1)))
board('nu', 4.6, .8, '#121315', ('NU', .30, .5, .62, '#f2f2f0', LO, dict(max=.3, bold=1)), ('Hair', .60, .5, .40, '#c9cacb', 'Great Vibes', dict(max=.3)))
board('butch', 4.4, .95, '#b81f2a', lambda c, X, Y: edge(c, X, Y, '#f2e9da', 5), ('BUTCHERS', .58, .34, .44, '#ffffff', LO, dict(max=.66, bold=1)), ('& FISHMONGERS', .58, .76, .28, '#ffffff', LO, dict(max=.66, bold=1)), ('Top of', .13, .30, .20, '#ffe6b0', LO, dict(max=.18)), ('the Hill', .13, .62, .20, '#ffe6b0', LO, dict(max=.18)))
board('cleddans', 8.6, .75, '#121419', ('CLEDDANS', .5, .5, .58, '#f3f3f0', LO, dict(gap=.42)))
board('whill', 6.0, .75, '#16265c', ('William Hill', .5, .5, .54, '#f3f4f6', FS, dict(max=.6, bold=1, it=1)), lambda c, X, Y: rect(c, 0, Y * .92, X, Y * .08, '#d9a72a'))
board('well', 6.2, .85, '#eef0ef', ('well', .16, .46, .62, '#0e8a83', PO, dict(max=.2, bold=1)), ('Pharmacy', .42, .5, .46, '#1f3b63', PO, dict(max=.36, bold=1)), ('Kilbowie Road', .70, .62, .18, '#55606a', PO, dict(max=.2)), ('NHS', .90, .42, .36, '#1a4fa3', AB, dict(max=.12, it=1)), dark=.95)
board('bankb', 7.4, .85, '#15171b', ('Bankies Bites', .50, .48, .64, '#f1f1ee', PA, dict(max=.6)), ('TAKEAWAY', .09, .66, .22, '#f1f1ee', PO, dict(max=.14, bold=1)), ('HOT & COLD FOOD', .89, .66, .20, '#f1f1ee', PO, dict(max=.18, bold=1)))
board('coopk2', 15.0, .9, '#1c2a5e', ('KeyStore', .18, .44, .50, '#ffffff', AB, dict(it=1, max=.3)), ('more', .296, .30, .26, '#e23a3a', PO, dict(max=.05, bold=1)), ('* * * * * * *', .18, .80, .18, '#f0c23a', PO, dict(max=.2)), lambda c, X, Y: rect(c, X * .68, Y * .05, X * .30, Y * .90, '#f3f4f3'), ('Clydebank', .775, .5, .38, '#27315f', PA, dict(max=.14)), ('Co-op', .91, .5, .42, '#4f8f3a', PO, dict(max=.1, bold=1)))
# ---- the foot of Kilbowie Road, Chalmers Street and Alexander Street
board('chand', 3.0, 1.9, '#878f74', lambda c, X, Y: (c.save(), c.translate(X * .5, Y * .46), c.scale(1, .62), c.set_line_width(5), c.set_source_rgb(*hexc('#c9ccb8')), c.arc(0, 0, X * .43, 0, 6.2832), c.stroke(), c.restore()), ('Chandlers', .5, .47, .27, '#15171a', 'Uncial Antiqua', dict(max=.96)), dark=1.)
board('blair', 10.4, .85, '#eceded', ('SOLICITORS', .19, .5, .34, '#15171a', FS, dict(max=.2, bold=1)), lambda c, X, Y: [rect(c, X * .345 + i * Y * .28, Y * (.14 + j * .39), Y * .24, Y * .34, '#c8202c') for i in (0, 1) for j in (0, 1)], ('BLAIR & BRYDEN', .59, .5, .56, '#15171a', OS, dict(max=.38)), ('ESTATE AGENTS', .885, .5, .30, '#15171a', FS, dict(max=.18, bold=1)), dark=.95)
board('dance', 4.0, .95, '#23282d', ('Dance OFF', .36, .48, .56, '#f2f2f0', PA, dict(max=.6)), ('Musical theatre', .82, .36, .20, '#f2f2f0', PO, dict(max=.3)), ('& performing arts', .82, .62, .18, '#f2f2f0', PO, dict(max=.3)))
board('caled', 3.6, .75, '#2a2d33', lambda c, X, Y: (pol(c, [(X * .06, Y * .22), (X * .09, Y * .22), (X * .19, Y * .78), (X * .16, Y * .78)], '#d8d9da'), pol(c, [(X * .16, Y * .22), (X * .19, Y * .22), (X * .09, Y * .78), (X * .06, Y * .78)], '#e07a2c')), ('CALEDONIA', .58, .33, .42, '#f0f0ee', FS, dict(max=.72, bold=1)), ('BUREAU', .58, .74, .32, '#f0f0ee', FS, dict(gap=.12)))
board('jbrowns', 5.4, .8, '#17261f', ('JOHN BROWNS', .5, .5, .54, '#e2c271', LO, dict(max=.84, bold=1)), trim='#b08c45')
board('boss', 5.6, .9, '#c9222b', ('BOSS PIZZA', .54, .5, .60, '#f6f6f3', 'Rubik Mono One', dict(max=.62, bold=1)), lambda c, X, Y: (pol(c, [(X * .04, Y * .62), (X * .20, Y * .62), (X * .18, Y * .74), (X * .06, Y * .74)], '#17181b'), pol(c, [(X * .075, Y * .62), (X * .09, Y * .30), (X * .15, Y * .30), (X * .165, Y * .62)], '#17181b'), disc(c, X * .92, Y * .5, Y * .40, '#17181b'), disc(c, X * .92, Y * .5, Y * .33, '#d9343d')))
board('dojo', 3.6, .95, '#e6e6e3', lambda c, X, Y: (disc(c, X * .46, Y * .5, Y * .42, '#d8323a'), disc(c, X * .46, Y * .5, Y * .35, '#e6e6e3')), ('dojo', .46, .36, .28, '#1a1b1e', PO, dict(max=.3, bold=1)), ('54', .46, .66, .32, '#1a1b1e', AB, dict(max=.3)))
board('candy', 5.4, .95, '#cf4650', ('CANDY BOX', .5, .42, .60, '#ffffff', 'Comic Relief', dict(max=.86, bold=1)), ('Newsagents  Groceries  Confectionery  Lottery', .5, .85, .15, '#ffffff', PO, dict(max=.9)))
board('coopsoc', 17., .9, '#d8cfae', ('CLYDEBANK CO-OPERATIVE SOCIETY', .5, .5, .50, '#9a2f24', LO, dict(gap=.10)))
board('n24', 5.2, .9, '#eceeef', lambda c, X, Y: rect(c, 0, Y * .70, X, Y * .30, '#4a95cf'), ('Support centre', .5, .38, .40, '#2b6fae', PO, dict(max=.8, bold=1)))
board('lavisa', 5.8, .9, '#ececea', ('LaViSa  Hair & Beauty', .5, .40, .50, '#2d2d2f', 'Great Vibes', dict(max=.86)), ('07856', .62, .82, .20, '#2d2d2f', PO, dict(max=.3, bold=1)), dark=.95)
board('clydeb', 5.6, .85, '#16181b', ('CLYDE', .28, .5, .44, '#e9e9e6', LO, dict(max=.3, bold=1)), ('BARBER', .72, .5, .44, '#e9e9e6', LO, dict(max=.32, bold=1)), lambda c, X, Y: disc(c, X * .5, Y * .5, Y * .26, '#8f8f8c'))
board('support', 5.6, .85, '#2f74b8', ('Volunteer & Community Hub', .5, .5, .40, '#ffffff', PO, dict(max=.88, bold=1)))
board('tattoo', 4.6, .85, '#171a28', ('TATTOO STUDIO', .5, .5, .50, '#d6d8e6', AN, dict(max=.8)))
board('glori', 5.6, .85, '#d6585c', ('GLORIOUS', .5, .40, .50, '#ffffff', LO, dict(max=.8, bold=1)), ('Beauty lounge', .5, .80, .24, '#ffffff', LO, dict(max=.6, it=1)))
board('ballan', 4.8, .8, '#a3174f', ("BALLANTYNE'S", .5, .5, .50, '#ffffff', PO, dict(max=.86, bold=1)))
board('hollyw', 4.6, .8, '#bfe0ec', ('Hollywood Nails', .5, .5, .46, '#c2255c', PA, dict(max=.86)))
board('alexb', 5.8, .85, '#5c1218', ("ALEXANDER'S", .5, .5, .54, '#e9c877', LO, dict(max=.84, bold=1)), trim='#c9a254')
board('clydel', 8.6, .95, '#cf2a31', ('Clyde Defence Lawyers', .5, .40, .48, '#ffffff', PO, dict(max=.78, bold=1)), ('Criminal law  Road traffic  Legal aid', .5, .80, .18, '#ffffff', PO, dict(max=.6)))
board('charity', 5., .8, '#e9eae8', ('Charity Shop', .5, .5, .50, '#3a4a86', PO, dict(max=.8, bold=1)), dark=.95)
board('foodh', 4.6, .8, '#f1f1ee', ('The Food House', .5, .5, .46, '#a8252c', LO, dict(max=.84, bold=1)))
# ---- Dumbarton Road, Dalmuir
board('sixty', 4.8, .75, '#111317', ('Sixty', .235, .50, .62, '#d9dbde', PO, dict(max=.34, bold=1)), ('Ate', .52, .50, .62, '#8d97a8', PO, dict(max=.24, bold=1)), ('Bar', .78, .50, .62, '#d9dbde', PO, dict(max=.24, bold=1)))
board('atlan', 8.6, 1.0, '#6d625a', lambda c, X, Y: marble(c, X, Y), ('THE ATLANTIS', .5, .5, .74, '#dfe1e3', AN, dict(gap=.16)), dark=1.)
board('atlanw', 4.4, .55, '#9aa6a3', ('THE ATLANTIS BAR', .5, .5, .42, '#2c3234', LO, dict(max=.84, bold=1)))
board('parkb', 7.0, .75, '#1b1d22', ('THE PARK BAR', .5, .5, .58, '#d8d9da', LO, dict(gap=.16)))
board('dalmor', 9.4, .85, '#17181a', ('DAL', .26, .5, .72, '#d3a94c', 'Uncial Antiqua', dict(gap=.42)), ('MÒR', .73, .5, .72, '#d3a94c', 'Uncial Antiqua', dict(gap=.42)), lambda c, X, Y: (rect(c, 0, Y * .1, X * .10, Y * .8, '#8a4a2c'), rect(c, X * .90, Y * .1, X * .10, Y * .8, '#8a4a2c'), [rect(c, X * x + i * 5, Y * .1, 1.5, Y * .8, '#5d2f1a') for x in (0, .9) for i in range(12)], stag(c, X * .5, Y * .52, Y * .44, '#d3a94c')))
def stag(c, x, y, s, k):
    """a stag's head, front on"""
    pol(c, [(x - s * .20, y - s * .05), (x + s * .20, y - s * .05), (x + s * .12, y + s * .62), (x, y + s * .90), (x - s * .12, y + s * .62)], k); [pol(c, [(x + d * s * .20, y), (x + d * s * .52, y - s * .10), (x + d * s * .26, y + s * .16)], k) for d in (-1, 1)]
    c.set_source_rgb(*hexc(k)); c.set_line_width(max(1.5, s * .10)); c.set_line_cap(1)
    for d in (-1, 1): c.move_to(x + d * s * .10, y - s * .04); c.curve_to(x + d * s * .30, y - s * .4, x + d * s * .75, y - s * .3, x + d * s * .78, y - s * 1.0); c.stroke(); [(c.move_to(x + d * s * a, y - s * b), c.line_to(x + d * s * e, y - s * f), c.stroke()) for a, b, e, f in ((.42, .32, .40, .85), (.62, .42, .66, .88), (.75, .72, .98, .90))]
board('dallive', 2.6, 2.1, '#d9cdae', ('DAL MÒR', .5, .30, .13, '#4a3a22', 'Uncial Antiqua', dict(max=.86)), ('LIVE MUSIC', .5, .56, .13, '#b98c4e', AN, dict(max=.86)), ('COCKTAILS', .5, .78, .13, '#b98c4e', AN, dict(max=.86)), dark=.97)
board('dalpizza', 2.9, 2.1, '#d9cdae', lambda c, X, Y: stag(c, X * .5, Y * .32, Y * .20, '#a5683c'), ('PIZZA  PINTS', .5, .70, .12, '#b98c4e', AN, dict(max=.86)), ('POOL  DARTS', .5, .87, .12, '#b98c4e', AN, dict(max=.86)), dark=.97)
board('rolling', 8.2, .95, '#6d3a22', lambda c, X, Y: ([rect(c, 0, Y * i / 6, X, 2, '#55290f') for i in range(6)], disc(c, X * .06, Y * .5, Y * .34, '#c2242c')), ('ROLLING SMOKE', .38, .5, .60, '#f3f1ec', AN, dict(max=.5)), ('GRILL & BURGER', .80, .5, .30, '#f0b429', PO, dict(max=.3, bold=1)))
board('horseb', 8.8, .85, '#4a2a18', ('THE HORSE & BARGE', .5, .5, .56, '#dcb65c', LO, dict(max=.90, bold=1)), trim='#7a5228')
board('charism', 5.6, .95, '#3a3d42', ('CHARISMA', .5, .40, .52, '#f3f3f0', PO, dict(max=.8, bold=1)), ('KURDISH STYLE BARBERS', .5, .80, .22, '#e0333a', PO, dict(max=.8, bold=1)))
board('usave', 5.6, .85, '#141518', ('ü', .33, .46, .66, '#e2303a', PO, dict(max=.1, bold=1)), ('save', .52, .5, .62, '#f4f4f2', PO, dict(max=.34, bold=1)), ('Convenience store', .82, .5, .20, '#f4f4f2', PO, dict(max=.24)))
board('mackb', 5.6, .8, '#1c2536', ('THE MACKINTOSH BAR', .5, .5, .48, '#dfe2ea', LO, dict(max=.88, bold=1)), trim='#8f96a8')
board('mountb', 7.4, .8, '#101215', ('THE MOUNTBLOW', .5, .5, .58, '#d8b04f', LO, dict(max=.86, bold=1)))
board('dcafe', 4.6, .8, '#1f3b2c', ('DALMUIR CAFE', .5, .5, .50, '#efe6c8', LO, dict(max=.86, bold=1)))
board('mstop', 5.6, .8, '#1a7d46', ('Dalmuir News & Post', .5, .5, .44, '#ffffff', PO, dict(max=.86, bold=1)))
board('pbarb', 4.4, .8, '#e6e8ea', ("Sportsman's Barber", .5, .5, .42, '#1d2f5c', PO, dict(max=.88, bold=1)), dark=.95)
board('fleur', 4.6, .8, '#2f4a44', ('Fleur & Blume', .5, .5, .54, '#f0e4e0', 'Great Vibes', dict(max=.86)))
board('marb', 8., 2., '#6d625a', lambda c, X, Y: (marble(c, X, Y, 8), marble(c, X, Y, 9)), dark=1.)
board('lucky', 11.6, .95, '#1c7a55', lambda c, X, Y: (rect(c, 0, 0, X, Y * .10, '#c8323a'), rect(c, 0, Y * .90, X, Y * .10, '#c8323a')), ('LUCKY BREAK', .36, .5, .60, '#f3f2e6', LO, dict(gap=.10)), lambda c, X, Y: (rect(c, X * .66, Y * .47, X * .20, Y * .08, '#8a5a2c'), rect(c, X * .84, Y * .44, X * .05, Y * .14, '#e8dcc0'), disc(c, X * .915, Y * .51, Y * .14, '#f3f2e6')))
board('lovat', 11., .9, '#0e0f11', ('THE LOVAT', .5, .5, .66, '#d2a748', LO, dict(gap=.34)))
board('station', 7.4, .85, '#20488c', ('THE STATION BAR', .5, .5, .56, '#e0b24a', LO, dict(max=.86, bold=1)), trim='#b3262c')
board('okpub', 4.4, .8, '#27323f', ('THE ETTRICK', .5, .5, .50, '#e9e8e2', LO, dict(max=.86, bold=1)))
board('lifest', 5.6, .85, '#8fa9c4', ('Lifestyle Express', .5, .5, .46, '#ffffff', PO, dict(max=.86, bold=1)))
board('cfuneral', 5., 1.3, '#ecebe7', ('Clydebank Co-operative', .5, .28, .16, '#26282c', LO, dict(max=.86, bold=1)), ('Funeral Directors', .5, .58, .22, '#26282c', LO, dict(max=.86, bold=1)), ('24 hours', .5, .86, .12, '#26282c', PO), dark=.96)
board('dunelm', 12., 1.7, '#dcdddd', ('DUNELM', .5, .5, .80, '#2c5a49', LO, dict(gap=.16)), dark=1.)
board('mallp0', 7., 2.2, '#1f5f66', lambda c, X, Y: (disc(c, X * .80, Y * .5, Y * .62, '#2f8a8c'), disc(c, X * .80, Y * .5, Y * .40, '#f2c14a')), ('Shops, food', .36, .34, .26, '#ffffff', PO, dict(max=.6, bold=1)), ('and a film after', .36, .66, .20, '#d6eeee', PO, dict(max=.6)))
board('mallp1', 7., 2.2, '#e9e4da', lambda c, X, Y: (rect(c, 0, 0, X * .30, Y, '#b8424e'), disc(c, X * .15, Y * .5, Y * .26, '#e9e4da')), ('Meet you by', .64, .34, .22, '#3a3a3e', PO, dict(max=.62)), ('the canal', .64, .66, .30, '#b8424e', PO, dict(max=.62, bold=1)))
board('hgkey', 5.4, .95, '#1c2852', ('KeyStore', .40, .48, .60, '#ffffff', AB, dict(it=1, max=.62)), ('more', .84, .36, .40, '#e23a44', PO, dict(max=.24, bold=1)))
board('hgcoop', 3.0, 1.0, '#eef0ef', ('Clydebank', .34, .32, .30, '#2a3a6c', 'Great Vibes', dict(max=.56)), ('Co-op', .34, .68, .30, '#2a3a6c', PO, dict(max=.5, bold=1)), lambda c, X, Y: rect(c, X * .70, Y * .12, X * .24, Y * .76, '#1d2a66'), ('CO', .82, .33, .32, '#ffffff', AB, dict(max=.2)), ('OP', .82, .66, .32, '#ffffff', AB, dict(max=.2)), dark=.97)
board('salt', 1.6, 1.0, '#2f7fc4', lambda c, X, Y: (pol(c, [(0, 0), (X * .10, 0), (X, Y * .86), (X, Y), (X * .90, Y), (0, Y * .14)], '#f4f6f7'), pol(c, [(X, 0), (X, Y * .14), (X * .10, Y), (0, Y), (0, Y * .86), (X * .90, 0)], '#f4f6f7')), dark=1.)
board('kurd3', 5.0, 1.25, '#23272b', lambda c, X, Y: [(disc(c, X * a, Y * .34, Y * .25, '#d9dcdc'), disc(c, X * a, Y * .34, Y * .21, '#4a4f54'), disc(c, X * a, Y * .30, Y * .09, '#c9b7a4'), pol(c, [(X * a - Y * .14, Y * .50), (X * a - Y * .06, Y * .38), (X * a + Y * .06, Y * .38), (X * a + Y * .14, Y * .50)], '#16181a')) for a in (.075, .925)], ('Kurdish Barbers', .5, .36, .38, '#f1f2f2', 'Lora', dict(max=.76, bold=1)), ('TURKISH STYLE', .5, .76, .22, '#d8dada', LO, dict(max=.6)), trim='#8d9396')
board('mch3', 5.0, 1.25, '#e9efee', lambda c, X, Y: (rect(c, X * .08, Y * .20, X * .11, Y * .44, '#7fb4b8'), rect(c, X * .14, Y * .42, X * .10, Y * .40, '#1f4a78')), ('McHugh', .58, .40, .52, '#2b6a86', PO, dict(max=.56)), ('Estate Agents', .62, .78, .20, '#2b6a86', PO, dict(max=.4)), dark=.97)
board('mch4', 3.4, .85, '#e6eeeb', lambda c, X, Y: (rect(c, X * .06, Y * .2, X * .10, Y * .36, '#7fb4b8'), rect(c, X * .11, Y * .4, X * .09, Y * .36, '#1f4a78')), ('McHugh', .60, .40, .50, '#2b6a86', PO, dict(max=.6)), ('Estate Agents', .62, .80, .20, '#2b6a86', PO, dict(max=.4)), dark=.97)
board('india3', 6.2, 1.25, '#2b3033', lambda c, X, Y: (disc(c, X * .075, Y * .5, Y * .38, '#e9ecec'), disc(c, X * .075, Y * .5, Y * .33, '#2b3033')), ('INDIA', .075, .5, .22, '#e9ecec', LO, dict(max=.11, bold=1)), ('PIZZAS · CURRIES · PAKORAS', .58, .24, .23, '#f1f3f3', PO, dict(max=.74, bold=1)), ('KEBABS · BURGERS · BIRYANIS', .58, .54, .23, '#f1f3f3', PO, dict(max=.76, bold=1)), ('HOME DELIVERY', .58, .83, .17, '#d64a44', PO, dict(max=.4, bold=1)))
board('india4', 5.4, .85, '#141517', ('LITTLE INDIA', .5, .44, .60, '#c9cccc', OS, dict(gap=.10)), lambda c, X, Y: rect(c, X * .70, Y * .80, X * .16, Y * .05, '#c23a36'))
board('emp3', 4.4, .85, '#d8311c', ('Empire', .30, .5, .62, '#ffe9a6', LO, dict(max=.44, bold=1)), ('Chinese food to go', .74, .5, .24, '#ffffff', PO, dict(max=.42, bold=1)))
board('fox3', 4.4, .85, '#d63527', ('FOX', .20, .5, .66, '#ffffff', AB, dict(max=.26)), ('NEWSAGENTS', .66, .5, .44, '#ffffff', AB, dict(max=.60)))
board('perf3', 5.0, .9, '#2a1d52', ('PERFECT CATCH', .5, .42, .52, '#a9c8f6', AB, dict(max=.88)), ('Fish  ·  Pizza  ·  Kebabs', .5, .84, .17, '#f0c13a', PO, dict(max=.6, bold=1)), trim='#e6b62e')
board('sams3', 5.6, 1.1, '#d9dbdc', lambda c, X, Y: marble(c, X, Y, 11), lambda c, X, Y: rect(c, X * .26, Y * .1, X * .48, Y * .8, '#e2e4e4'), ("SAM'S", .5, .46, .56, '#26282b', LO, dict(gap=.08)), ('cafe & sandwich bar', .5, .84, .14, '#4a4c50', LO, dict(max=.4, it=1)), dark=1.)
board('pharm3', 6.0, .85, '#1f6fc2', lambda c, X, Y: (disc(c, X * .14, Y * .5, Y * .28, '#ffffff'), rect(c, X * .14 - Y * .06, Y * .32, Y * .12, Y * .36, '#1f6fc2'), rect(c, X * .14 - Y * .18, Y * .44, Y * .36, Y * .12, '#1f6fc2')), ('Pharmacy', .52, .5, .56, '#ffffff', PO, dict(max=.6)))
board('chem3', 6.0, .85, '#1f6fc2', ('Hardgate Chemists', .5, .5, .50, '#ffffff', PO, dict(max=.86)))
board('mck3', 6.0, .85, '#33549a', ('McLaren & McKechnie', .5, .40, .40, '#e7ebf4', LO, dict(max=.86, bold=1)), ('Opticians', .5, .80, .20, '#e7ebf4', LO, dict(max=.4)))
board('hcafe3', 4.4, .8, '#17181a', ('HARDGATE CAFE', .5, .5, .46, '#e4e2da', OS, dict(gap=.08)))
board('hour3', 9.0, .9, '#3a78b8', lambda c, X, Y: [disc(c, X * a, Y * b, Y * .13, k) for a, b, k in ((.03, .4, '#f2c230'), (.97, .5, '#e4572e'), (.06, .75, '#59b36b'), (.94, .22, '#f2c230'))], *[(w, x, .5, .56, k, 'Comic Relief', dict(max=.3, bold=1)) for w, x, k in (("Children's", .27, '#ffe04a'), ('Hour', .54, '#ff8a5c'), ('Nursery', .76, '#c8f07a'))])
def _oval(c, X, Y): c.save(); c.translate(X * .5, Y * .5); c.scale(X * .26, Y * .42); c.set_source_rgb(*hexc('#17130f')); c.arc(0, 0, 1, 0, 6.2832); c.fill(); c.restore()
board('hot3', 5.4, 1.0, '#e2b33c', lambda c, X, Y: _oval(c, X, Y), ('HOT!', .5, .5, .54, '#f28a1e', AB, dict(max=.34)))
board('hotp', 1.3, 1.9, '#ee7a18', lambda c, X, Y: (c.save(), c.translate(X * .5, Y * .45), c.scale(X * .40, Y * .16), c.set_source_rgb(*hexc('#17130f')), c.arc(0, 0, 1, 0, 6.2832), c.fill(), c.restore()), ('HOT!', .5, .45, .15, '#f2a63a', AB, dict(max=.6)))
board('three3', 7.4, 1.0, '#121315', ('THREE IN ONE', .5, .42, .60, '#cfd3d8', PO, dict(max=.9, bold=1)), ('Kebabs   Pizza   Home delivery', .5, .86, .16, '#cfd3d8', PO, dict(max=.6)))
board('bomb3', 5.4, .85, '#3b4146', ('BOMBAY GRILL', .5, .5, .68, '#c98456', OS, dict(max=.92)))
board('hairb3', 5.0, .8, '#3b4146', ('HAIR & BEAUTY', .5, .5, .62, '#b9744c', PO, dict(max=.92, bold=1)))
board('peug3', 11., 1.2, '#1b2542', ('PEUGEOT', .5, .5, .74, '#f3f5f7', PO, dict(gap=.24)), dark=1.)
board('peugv', 1.7, 5.2, '#151d38', *[(ch, .5, .30 + i * .098, .078, '#f3f5f7', PO, dict(max=.8)) for i, ch in enumerate('PEUGEOT')], lambda c, X, Y: (pol(c, [(X * .28, Y * .05), (X * .72, Y * .05), (X * .72, Y * .15), (X * .5, Y * .20), (X * .28, Y * .15)], '#e9edf2'), pol(c, [(X * .33, Y * .062), (X * .67, Y * .062), (X * .67, Y * .145), (X * .5, Y * .185), (X * .33, Y * .145)], '#151d38')), dark=1.)
board('nisa', 8.6, .95, '#dfe3e6', ('Nisa', .40, .5, .62, '#4a3f95', PO, dict(max=.24, bold=1)), ('local', .60, .5, .62, '#8a9a2c', PO, dict(max=.26)), dark=.97)
board('vbarb', 4.8, .85, '#b9bcbb', ('The Village Barbers', .5, .5, .52, '#2b2c2e', LO, dict(max=.90, bold=1)), trim='#8a8d8c')
board('glenc', 5.4, .85, '#17181a', ('THE GLEN CAFE', .5, .5, .54, '#ecebe6', LO, dict(max=.88, bold=1)))
board('glenl', 6.8, 1.9, '#d9d8d3', ('The', .30, .20, .26, '#1c1d1f', 'Pacifico', dict(max=.2)), ('GLEN LUSSET', .5, .52, .36, '#1c1d1f', PO, dict(max=.96, bold=1)), ('Bar & Dining', .74, .83, .20, '#1c1d1f', 'Pacifico', dict(max=.4)), dark=1.)
board('spar3', 11., .95, '#eceeed', ('SPAR', .46, .5, .74, '#d3212c', AB, dict(max=.4)), lambda c, X, Y: (disc(c, X * .66, Y * .5, Y * .38, '#1d8a4a'), disc(c, X * .66, Y * .5, Y * .29, '#eceeed'), disc(c, X * .66, Y * .5, Y * .17, '#1d8a4a')), dark=.97)
board('pizza3', 5.2, .95, '#151618', ('PIZZA  BURGERS  FRIES', .5, .36, .32, '#f0a63a', PO, dict(max=.88, bold=1)), ('Shakes & drinks', .5, .74, .22, '#e6e6e2', PO, dict(max=.6)))
board('kcafe3', 5.4, .95, '#1b1d20', ('KILBOWIE CAFE', .5, .44, .50, '#eceae4', OS, dict(gap=.08)), ('Breakfast  Rolls  Coffee', .5, .84, .17, '#d98a3a', PO, dict(max=.6)))
board('ahmad', 14.4, 1.0, '#cf2a34', ('AHMAD BROS', .5, .40, .36, '#ffffff', PO, dict(max=.3, bold=1)), ('Newsagents & licensed grocers', .5, .74, .20, '#ffffff', PO, dict(max=.3)))
board('wpharm', 8.6, .95, '#1a55c8', lambda c, X, Y: [(rect(c, X * a - Y * .10, Y * .18, Y * .20, Y * .64, '#7fe0a8'), rect(c, X * a - Y * .32, Y * .40, Y * .64, Y * .20, '#7fe0a8')) for a in (.055, .945)], ('your local  Boots  pharmacy', .5, .5, .40, '#ffffff', PO, dict(max=.78, bold=1)))
board('scotm', 5.4, .8, '#1d3f9e', ('scotmid', .36, .48, .70, '#ffffff', PO, dict(max=.5, bold=1)), ('co-op', .78, .48, .50, '#ffffff', PO, dict(max=.3)))
board('wph', 7.6, 1.6, '#8f7f70', ('WEST PARK', .5, .30, .40, '#e4e6e6', PO, dict(max=.92, bold=1)), ('HOTEL', .5, .74, .40, '#e4e6e6', PO, dict(max=.6, bold=1)), dark=1.)
board('hotelv3', 1.6, 3.2, '#e6e4de', *[(ch, .5, .14 + i * .18, .15, '#3a3c40', PO, dict(max=.7, bold=1)) for i, ch in enumerate('HOTEL')], dark=1.)
board('recep', 4.2, .4, '#17181a', ('RECEPTION', .5, .5, .5, '#e8e6df', PO, dict(gap=.2)))
board('canton', 5.0, .85, '#e9e7e0', ('NEW CANTON HOUSE', .5, .36, .38, '#1d1d1f', OS, dict(max=.9)), ('Chinese food to carry out', .5, .76, .20, '#b3262c', PO, dict(max=.7)), dark=.95)
board('littleo', 5.4, .95, '#131416', ("LITTLE O'S", .5, .46, .54, '#e9e7e1', AB, dict(max=.6)), lambda c, X, Y: (rect(c, X * .30, Y * .78, X * .40, Y * .04, '#c23a36'), rect(c, X * .30, Y * .12, X * .40, Y * .04, '#c23a36')))
board('empor', 9.0, .95, '#191c2c', ('BARBERS', .5, .36, .52, '#e6e4dd', LO, dict(gap=.22)), ("GENTLEMEN'S EMPORIUM", .5, .80, .22, '#e6e4dd', PO, dict(max=.5)))
board('roma', 4.0, .85, '#1c3fa8', ('ROMA', .5, .48, .66, '#ffffff', AB, dict(max=.7)))
board('dayt3', 9.0, .9, '#141416', lambda c, X, Y: pol(c, [(X * .015, Y * .08), (X * .34, Y * .08), (X * .27, Y * .92), (X * .015, Y * .92)], '#eceded'), ('Your local', .15, .24, .20, '#26282b', PO, dict(max=.2)), lambda c, X, Y: rect(c, X * .05, Y * .38, X * .18, Y * .26, '#d8352e'), ('independent', .14, .51, .20, '#ffffff', PO, dict(max=.17)), ('Day-Today', .64, .48, .74, '#eef0f1', PO, dict(max=.4, bold=1)))
board('farmf', 4.6, 1.5, '#23262a', ('farmfoods', .5, .48, .56, '#e98a3c', PO, dict(max=.9, bold=1)), dark=1.)
board('c81', 2.2, 1.3, '#e9eae9', ('Centre', .40, .42, .30, '#b32a30', 'Great Vibes', dict(max=.6)), ('81', .74, .56, .52, '#1b1c1e', OS, dict(max=.3)), dark=1.)
board('rolln', 5.4, .8, '#14161a', ('Roll N One', .5, .40, .62, '#f1f1ee', LO, dict(max=.92)), ('Hot & cold food to take away', .66, .86, .17, '#f1f1ee', PO, dict(max=.6)))
board('titant', 3.8, .75, '#3a3d42', ('TITAN TATTOOS', .5, .5, .48, '#e6e8ea', LO, dict(max=.9, bold=1)))
board('titanp', 3.8, .75, '#d4d7d9', ('TITAN PIERCINGS', .5, .5, .44, '#1a1b1d', LO, dict(max=.9, bold=1)))
board('boops', 4.4, .75, '#14151a', ('BOOPS & BARKS', .5, .40, .46, '#d8484c', OS, dict(max=.8)), ('dog grooming', .5, .80, .20, '#d8484c', PO, dict(max=.6)))
board('smhair', 4.4, .75, '#17181b', ('SM', .22, .48, .72, '#eceae6', LO, dict(max=.3)), ('HAIR BY SINEAD', .66, .62, .20, '#eceae6', PO, dict(max=.56)))
board('sweett', 8.0, .85, '#111214', ('SWEET TOOTH', .5, .40, .56, '#f0f0ee', LO, dict(gap=.10, bold=1)), ('by Carla', .5, .84, .20, '#f0f0ee', PO, dict(max=.4)))
board('dougl', .8, .8, '#4a2416', ('DOUGLAS', .5, .34, .22, '#cbb9a6', PO, dict(max=.86)), ('HOTEL', .5, .68, .22, '#cbb9a6', PO, dict(max=.7)))
def _dial(c, X, Y):
    m = X / 2; rect(c, 0, 0, X, Y, '#101a33'); disc(c, m, m, X * .49, '#0f1c40'); c.set_source_rgb(*hexc('#e8e9e6'))
    for r_, w_ in ((.445, .010), (.31, .008)): c.set_line_width(X * w_); c.arc(m, m, X * r_, 0, 6.2832); c.stroke()
    for i in range(60): a = i * math.pi / 30; k = .025 if i % 5 else .05; c.set_line_width(X * (.004 if i % 5 else .010)); c.move_to(m + X * .445 * math.cos(a), m + X * .445 * math.sin(a)); c.line_to(m + X * (.445 - k) * math.cos(a), m + X * (.445 - k) * math.sin(a)); c.stroke()
    c.select_font_face(LO, 0, 1); c.set_font_size(X * .095)
    for i, t in enumerate('XII I II III IIII V VI VII VIII IX X XI'.split()): a = i * math.pi / 6; c.save(); c.translate(m + X * .355 * math.sin(a), m - X * .355 * math.cos(a)); c.rotate(a); e = c.text_extents(t); c.move_to(-e[2] / 2 - e[0], X * .034); c.show_text(t); c.restore()
    for a, l, w_ in ((2 * math.pi * 10.17 / 12, .22, .022), (2 * math.pi * 10 / 60, .34, .014)): c.set_line_width(X * w_); c.move_to(m - X * .05 * math.sin(a), m + X * .05 * math.cos(a)); c.line_to(m + X * l * math.sin(a), m - X * l * math.cos(a)); c.stroke()
    disc(c, m, m, X * .022, '#e8e9e6')
board('clockb', 2.6, 2.6, '#0f1c40', _dial)
board('slc', 5.2, .95, '#eceae6', ('slc', .5, .42, .80, '#1b1b1d', PO, dict(max=.4)), ('HAIRDRESSING', .5, .88, .14, '#8d8b88', PO, dict(gap=.3)), dark=1.)
board('walters', 5.2, .95, '#1a1b1d', ('WALTERS', .5, .42, .56, '#c96a4a', PO, dict(gap=.10, bold=1)), ('OF CLYDEBANK', .5, .84, .17, '#d9d5cd', PO, dict(gap=.3)))
board('scanlon', 4.4, .75, '#e8e6e1', ('Scanlon Ewing', .5, .44, .58, '#2b3038', LO, dict(max=.9)), ('solicitors', .5, .86, .20, '#4b525c', LO, dict(max=.4)), dark=1.)
board('graham', 3.2, .75, '#eef0f1', ('Graham & Co', .5, .40, .40, '#26305c', LO, dict(max=.72, bold=1)), ('Accountants', .5, .80, .20, '#26305c', PO, dict(max=.5)), dark=1.)
board('cpw', 3.2, .75, '#e9edf0', lambda c, X, Y: pol(c, [(X * .66, 0), (X, 0), (X, Y), (X * .54, Y)], '#2b62a8'), ('CPW', .26, .5, .56, '#22324e', LO, dict(max=.4)), dark=1.)
board('morim', 3.2, .75, '#f0f0ed', lambda c, X, Y: (rect(c, X * .09, Y * .16, X * .022, Y * .68, '#2c4a86'), rect(c, X * .055, Y * .32, X * .092, Y * .10, '#2c4a86')), ('MORISON', .60, .32, .36, '#22262c', PO, dict(max=.62, bold=1)), ('MEMORIAL', .60, .70, .36, '#22262c', PO, dict(max=.62, bold=1)), dark=1.)
board('tempest', 2.2, .75, '#1b1614', ('Tempest', .5, .5, .66, '#c8322f', 'Great Vibes', dict(max=.86)))
board('solid', 8.4, .85, '#e9e9e6', ('SOLIDARITY', .5, .5, .74, '#6e747a', PO, dict(gap=.22, bold=1)), dark=.98)
board('mori2', 1.2, 1.2, '#17264c', lambda c, X, Y: (disc(c, X * .5, Y * .5, X * .36, '#e9eeea'), disc(c, X * .5, Y * .5, X * .27, '#2f8a5a'), pol(c, [(X * .5, Y * .28), (X * .62, Y * .62), (X * .38, Y * .62)], '#e9eeea')))
# ---- Faifley
board('munch', 5.0, .9, '#cc1f28', ('Munchies', .5, .42, .62, '#f7d23c', 'Rubik Mono One', dict(max=.72, bold=1)), ('Pizza  Burgers  Kebabs  Curry', .5, .85, .17, '#ffffff', PO, dict(max=.8)))
board('coopf', 15.6, .9, '#1c2a5e', lambda c, X, Y: rect(c, X * .03, Y * .06, X * .27, Y * .88, '#f3f4f3'), ('Clydebank', .115, .5, .36, '#27315f', PA, dict(max=.13)), ('Co-op', .24, .5, .42, '#4f8f3a', PO, dict(max=.1, bold=1)), ('KeyStore', .60, .44, .50, '#ffffff', AB, dict(it=1, max=.3)), ('* * * * * * *', .60, .80, .18, '#f0c23a', PO, dict(max=.2)), ('Faifley Road', .93, .72, .20, '#ffffff', PO, dict(max=.1)))
board('fnews', 7.6, .95, '#c5202a', lambda c, X, Y: (rect(c, 0, 0, X * .12, Y, '#f1c62e'), rect(c, X * .86, 0, X * .14, Y, '#f1c62e')), ('FAIFLEY FOOD & NEWS', .49, .5, .44, '#ffffff', PO, dict(max=.68, bold=1)))
board('usavef', 5.6, .85, '#c5242c', ('ü', .20, .46, .60, '#17181b', PO, dict(max=.1, bold=1)), ('save', .35, .5, .56, '#f4f4f2', PO, dict(max=.3, bold=1)), ('convenience store', .72, .5, .30, '#f4f4f2', PO, dict(max=.44, bold=1)))
def make():
    rng = np.random.default_rng(7); big = cv2.resize(rng.random((96, 96)).astype(np.float32), (W, HH), interpolation=cv2.INTER_CUBIC); img = np.full((HH, W, 3), 90, np.uint8); SG = {}; P = 3; LF = T + 'signs3_layout.json'; lay = json.load(open(LF)) if os.path.exists(LF) else {}
    occ = np.zeros((HH // 4, W // 4), np.int32); size = {n: (min(W - 8, round(w * PX)), round(h * PX)) for n, (w, h, f) in B.items()}
    for n, (x, y, w, h) in lay.items(): occ[y // 4:(y + h + 2 * P + 3) // 4, x // 4:(x + w + 2 * P + 3) // 4] = 1
    for n in sorted(B, key=lambda n: (-size[n][1], -size[n][0])):                    # boards keep their place for good: finished tiles point at them
        w, h = size[n]
        if n in lay: assert tuple(lay[n][2:]) == (w, h), n; continue
        a, b = -(-(h + 2 * P) // 4), -(-(w + 2 * P) // 4); I = np.zeros((occ.shape[0] + 1, occ.shape[1] + 1), np.int32); I[1:, 1:] = occ.cumsum(0).cumsum(1); q = I[a:, b:] - I[:-a, b:] - I[a:, :-b] + I[:-a, :-b]; z = np.argwhere(q == 0); assert len(z), 'no room for ' + n; y, x = z[0]; occ[y:y + a, x:x + b] = 1; lay[n] = [int(x) * 4, int(y) * 4, w, h]
    json.dump(lay, open(LF, 'w'))
    for n, (w0, h0, f) in B.items():
        x, y, w, h = lay[n]; s = C.ImageSurface(C.FORMAT_RGB24, w + 2 * P, h + 2 * P); c = C.Context(s); c.save(); c.translate(P, P); c.rectangle(0, 0, w, h); c.clip(); k = 2.; f(_sc(c, k), w / k * k, h / k * k); c.restore(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h + 2 * P, -1, 4)[:, :w + 2 * P, :3].copy(); a[P:P + h, :P] = a[P:P + h, P:P + 1]; a[P:P + h, P + w:] = a[P:P + h, P + w - 1:P + w]; a[:P] = a[P]; a[P + h:] = a[P + h - 1]
        g = a.astype(np.float32) * (1 - .06 * big[y:y + a.shape[0], x:x + a.shape[1], None] - .09 * np.maximum(0, 1 - np.linspace(0, 1, a.shape[0])[:, None, None] * 5)); img[y:y + a.shape[0], x:x + a.shape[1]] = np.clip(g, 0, 255); SG[n] = ((x + P) / W, 1 - (y + P + h) / HH, (x + P + w) / W, 1 - (y + P) / HH, w0 / h0, [round((v * .95) ** 2.2 * .92, 4) for v in hexc(BC[n])])
    o = os.environ.get('OUTD') or H + '/../out/'; cv2.imwrite(o + '/sheet3.webp', img, [cv2.IMWRITE_WEBP_QUALITY, 88]); json.dump(SG, open(T + 'signs3.json', 'w')); print(len(SG), 'boards, used to', max(v[1] + v[3] for v in lay.values()), 'of', HH, os.path.getsize(o + '/sheet3.webp') // 1024, 'KB'); return img
def _sc(c, k): return c
if __name__ == '__main__': i = make(); cv2.imwrite('/tmp/w/sheet3.jpg', i)
