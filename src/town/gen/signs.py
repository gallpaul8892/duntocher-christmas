"""The sign sheet: the old street's sheet with the rest of the town's signs, shop interiors and street name plates added below it.
All lettering is set in free fonts; no company logos are drawn. SG[name] = (u0, v0, u1, v1, aspect)."""
import sys, os, json, math, random, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.append(H + '/../../real/src'); T = H + '/../tmp/'; H0, HH, SZ = 1280, 2560, 2048
import art, cairocffi as cairo
from art import bg, text, edge, hexc
from base import ROADS, FULL
art.items.clear(); item = art.item
def rect(c, x, y, w, h, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.arc(x, y, r, 0, 6.2832); c.fill()
def pol(c, p, col, a=1): c.set_source_rgba(*(hexc(col) if isinstance(col, str) else col), a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def simple(n, w, h, a, b, s, col, font, size, sub=None, subcol=None, subfont='Poppins', ed=None, x=None, it=False, bold=False):
    def f(c, w, h):
        bg(c, w, h, a, b); ed and edge(c, w, h, ed, 4); text(c, s, w / 2, h * (.40 if sub else .5), size, col, font, w * .9, it=it, bold=bold); sub and text(c, sub, w / 2, h * .80, h * .20, subcol or col, subfont, w * .8)
    art.items.append((n, w, h, f))
@item('tesco', 640, 84)
def f(c, w, h): bg(c, w, h, '#f1f2f3', '#e4e6e8'); text(c, 'TESCO', 30, h / 2, 62, '#d2202c', 'Archivo Black', align='l'); text(c, 'Express', 300, h / 2, 58, '#1d3c78', 'Archivo Black', align='l')
@item('tescosq', 170, 170)
def f(c, w, h): bg(c, w, h, '#f1f2f3', '#e4e6e8'); text(c, 'TESCO', w / 2, 52, 46, '#d2202c', 'Archivo Black', 150); text(c, 'Express', w / 2, 98, 36, '#1d3c78', 'Archivo Black', 140); text(c, 'Open 6am - 11pm', w / 2, 142, 17, '#1d3c78', 'Poppins', 150)
simple('empire', 380, 76, '#a8161e', '#8d1118', 'EMPIRE', '#f0c65a', 'Playfair Display Black' if 0 else 'Lora', 50, bold=True, ed='#d9a94a')
simple('fox', 440, 76, '#c4222b', '#a91a22', 'FOX  NEWSAGENTS', '#ffffff', 'Oswald SemiBold', 50)
simple('perfect', 440, 76, '#17262b', '#101a1e', 'PERFECT CATCH', '#5fd0c4', 'Archivo Black', 38, 'fish  &  chicken', '#d8e6e4')
simple('sams', 400, 76, '#33211a', '#251712', "Sam's", '#d6ab5a', 'Pacifico', 44, )
simple('greggs', 400, 76, '#20303d', '#182530', 'GREGGS', '#f4f4f0', 'Archivo Black', 48)
simple('hcafe', 380, 76, '#e9e3d2', '#dcd4c0', 'Hardgate Cafe', '#46352a', 'Lora', 44, bold=True)
simple('kurdish', 380, 76, '#141414', '#0c0c0c', 'KURDISH BARBERS', '#e9e6df', 'Oswald SemiBold', 42)
simple('india', 380, 76, '#5c1522', '#4a0f1a', 'Little India', '#eec469', 'Lora', 46, bold=True, it=True)
simple('hill', 380, 70, '#142a55', '#0f2145', 'William Hill', '#f2df4b', 'Archivo Black', 44)
simple('hot', 380, 76, '#e2591e', '#c94612', 'HOT Tanning Salon', '#fff3d8', 'Archivo Black', 36)
simple('hour', 440, 76, '#f0f3ea', '#e0e6d8', "Children's Hour Nursery", '#2f7fb0', 'Comic Relief', 34, bold=True)
simple('enterprise', 380, 76, '#1f7a4d', '#19653f', 'enterprise', '#f4f6f2', 'Poppins', 44, 'rent-a-car')
simple('ladbrokes', 380, 70, '#c4151f', '#a81019', 'Ladbrokes', '#ffffff', 'Archivo Black', 42)
simple('quoiters', 380, 70, '#1a2420', '#121a17', 'Quoiters Bar', '#d9b45c', 'Lora', 42, bold=True)
simple('dryclean', 380, 70, '#2a6fb0', '#215c94', 'Hardgate Dry Cleaners', '#ffffff', 'Poppins', 32)
simple('hair', 300, 70, '#2b2430', '#1f1a24', 'Hair & Beauty', '#e8c7d4', 'Great Vibes', 46)
simple('three', 340, 70, '#d8a01c', '#c08c12', 'Three in One', '#3a120c', 'Archivo Black', 36)
simple('lillys', 300, 70, '#0f3f3a', '#0a2f2b', "Lilly's", '#f4e6c0', 'Pacifico', 42)
simple('cycle', 340, 70, '#e8e8e4', '#dadad5', 'Cycle Form', '#d2401c', 'Archivo Black', 38)
simple('dental', 440, 70, '#eef3f4', '#dfe7e9', 'Redmond & Rennison  Dental Care', '#1d5f78', 'Poppins', 26)
simple('mclaren', 440, 70, '#1d2b45', '#152036', 'McLaren & McKechnie  Optometrists', '#f0ece0', 'Lora', 25, bold=True)
simple('keystore', 440, 70, '#c5281f', '#aa1f18', 'KeyStore more', '#ffffff', 'Poppins', 44, bold=True)
simple('mchugh', 300, 70, '#23402f', '#1a3124', 'McHugh', '#efe3c0', 'Lora', 42, bold=True)
simple('dublet', 420, 70, '#6a1420', '#560f19', 'THE  DUBLET', '#ecd08a', 'Lora', 44, bold=True, ed='#c9a24a')
simple('spharm', 380, 70, '#f1f5f2', '#e0e8e3', 'Hardgate Pharmacy', '#0d7a5a', 'Poppins', 36, bold=True)
simple('hotel', 560, 60, '#c9c5bb', '#bbb7ad', 'HARDGATE  HOUSE  HOTEL', '#2b2a29', 'Oswald SemiBold', 42)
simple('hotelv', 150, 90, '#d8d4c8', '#cbc7bb', 'HOTEL', '#3a2a22', 'Oswald SemiBold', 42)
simple('bombay', 400, 76, '#b5202a', '#971720', 'Bombay Grill', '#ffe6b0', 'Lora', 44, bold=True)
simple('drummond', 420, 66, '#0f1012', '#0a0b0c', 'J Drummond  Funeral Directors', '#d6b566', 'Lora', 28)
simple('vets', 560, 64, '#4a2038', '#3c182d', 'BOYCE & HOUSTON  VETERINARY SURGERY', '#f1ece8', 'Oswald SemiBold', 34)
simple('vetsq', 180, 150, '#4a2038', '#3c182d', 'VETS', '#f1ece8', 'Archivo Black', 48, 'B & H', '#e6c9d8')
simple('peugeot', 640, 84, '#111418', '#0b0d10', 'PEUGEOT', '#f3f4f5', 'Montserrat', 56, bold=True)
simple('clydebank', 400, 60, '#111418', '#0b0d10', 'CLYDEBANK', '#d8dadc', 'Montserrat', 34)
@item('ptotem', 170, 420)
def f(c, w, h): bg(c, w, h, '#15191e', '#0b0d10'); text(c, 'PEUGEOT', w / 2, 86, 40, '#f3f4f5', 'Montserrat', 140, bold=True); rect(c, 20, 124, w - 40, 2, '#5a6068'); [text(c, s, w / 2, 170 + i * 44, 20, '#cfd3d7', 'Poppins', 130) for i, s in enumerate(['New cars', 'Used cars', 'Vans', 'Service', 'MOT'])]
simple('goldenhill', 560, 80, '#1c3527', '#142a1e', 'THE  GOLDENHILL', '#e3c26a', 'Lora', 50, bold=True, ed='#b8954a')
@item('goldpic', 150, 200)
def f(c, w, h):
    bg(c, w, h, '#2b4a6a', '#a9b9b4'); disc(c, 108, 52, 20, '#f6e3a0'); pol(c, [(0, 150), (34, 112), (70, 92), (104, 108), (150, 134), (150, 200), (0, 200)], '#c79a3a'); pol(c, [(0, 160), (50, 134), (100, 146), (150, 140), (150, 200), (0, 200)], '#a87c28'); rect(c, 0, 158, w, 42, '#1c3527'); text(c, 'The Goldenhill', w / 2, 179, 22, '#e3c26a', 'Lora', 130, bold=True); edge(c, w, h, '#c9a650', 6)
simple('spring', 440, 80, '#a3141c', '#86101a', 'SPRING GARDEN', '#f5cf66', 'Lora', 42, 'Chinese restaurant', '#f8e4b4', bold=True)
simple('esso', 420, 84, '#f4f4f1', '#e6e6e2', 'Esso', '#cf1f2b', 'Fira Sans SemiBold', 66, bold=True)
@item('price', 190, 420)
def f(c, w, h):
    bg(c, w, h, '#1b2a55', '#142044'); rect(c, 10, 10, w - 20, 110, '#f4f4f1'); text(c, 'Esso', w / 2, 65, 66, '#cf1f2b', 'Fira Sans', 160, bold=True)
    for i, (a, b) in enumerate((('Unleaded', '134.9'), ('Diesel', '141.9'), ('Supreme+', '149.9'))): text(c, a, w / 2, 150 + i * 90, 20, '#e8ecf4', 'Poppins'); rect(c, 28, 166 + i * 90, w - 56, 46, '#0a0d14'); text(c, b, w / 2, 189 + i * 90, 38, '#ffc24a', 'Anonymous Pro', bold=True)
simple('coop', 420, 80, '#0d95b3', '#0a7f9a', 'co-op  food', '#ffffff', 'Poppins', 52, bold=True)
simple('lifestyle', 440, 80, '#5b2a86', '#4a2170', 'Lifestyle Express', '#ffd84a', 'Archivo Black', 38, 'news  ·  off licence  ·  grocer', '#f1e9f8')
simple('faifleynews', 440, 80, '#1f4f9a', '#183f7e', 'Faifley Convenience Store', '#ffffff', 'Archivo Black', 32, 'milk · rolls · papers · top-up', '#d9e6fb')
simple('hgpost', 440, 80, '#c8202c', '#ac1a25', 'Hardgate Post Office', '#ffe35c', 'Gillius ADF', 40, bold=True)
simple('library', 420, 50, '#23507a', '#1c4266', 'Duntocher Library', '#ffffff', 'Poppins', 30)
simple('commcen', 460, 50, '#e8e6de', '#dad8cf', 'Glenhead Community Centre', '#1d4a3a', 'Poppins', 30)
simple('stmaryps', 460, 50, '#1d3c78', '#172f60', "St Mary's Primary School", '#f2e8b8', 'Poppins', 30)
simple('carleith', 460, 50, '#7a1f2e', '#641826', 'Carleith Primary School', '#ffffff', 'Poppins', 30)
simple('edin', 460, 50, '#1f6a78', '#185562', 'Edinbarnet Primary School', '#ffffff', 'Poppins', 30)
simple('nursery', 460, 50, '#e8f0dc', '#d9e4ca', 'Auchnacraig Early Learning Centre', '#2f6a34', 'Comic Relief', 26, bold=True)
simple('exchange', 300, 40, '#dfe1e2', '#cfd2d3', 'Telephone Exchange', '#29323a', 'Poppins', 22)
def board(n, title, a, col):
    def f(c, w, h):
        bg(c, w, h, a); text(c, title, w / 2, 26, 22, col, 'Lora', w * .92, bold=True); rect(c, 12, 46, w - 24, h - 58, '#f3efe2'); text(c, 'Sunday 11 am', w / 2, 70, 22, '#2a2a2a', 'Lora', w * .8, bold=True); rect(c, 60, 86, w - 120, 1.5, '#b8ad92'); text(c, 'Wednesday', w / 2, 106, 21, '#8a1420', 'Lora', w * .8, bold=True); text(c, 'Coffee from 10 am', w / 2, 131, 17, '#2a2a2a', 'Lora', w * .8); text(c, 'All welcome', w / 2, 160, 17, '#1d5a34', 'Lora', w * .8, it=True)
    art.items.append((n, 240, 184, f))
board('bstmary', "St Mary's RC Church", '#3a1420', '#f1dfae'); board('bpfc', 'Faifley Parish Church', '#17305a', '#e9eef8'); board('bstj', "St Joseph's RC Church", '#4a2a1c', '#f1dfae')
@item('dirs', 330, 190)
def f(c, w, h):
    bg(c, w, h, '#f5f5f2'); edge(c, w, h, '#1a1a1a', 6); c.set_line_width(13); c.set_source_rgb(.08, .08, .08); c.arc(80, 100, 25, 0, 6.29); c.stroke(); c.move_to(80, 168); c.line_to(80, 126); c.move_to(80, 74); c.line_to(80, 30); c.move_to(54, 100); c.line_to(24, 100); c.move_to(106, 100); c.line_to(134, 100); c.stroke(); [pol(c, p, '#141414') for p in ([(66, 32), (94, 32), (80, 10)], [(26, 86), (26, 114), (8, 100)], [(132, 86), (132, 114), (150, 100)])]
    text(c, 'Faifley', 170, 36, 28, '#141414', 'Fira Sans SemiBold', align='l', bold=True); text(c, 'Glasgow', 170, 90, 28, '#141414', 'Fira Sans SemiBold', align='l', bold=True); text(c, 'Duntocher', 170, 142, 28, '#141414', 'Fira Sans SemiBold', align='l', bold=True)
@item('chevb', 200, 60)
def f(c, w, h):
    bg(c, w, h, '#101010')
    for i in range(4): x = i * 52 - 4; pol(c, [(x, 0), (x + 26, 0), (x + 48, 30), (x + 26, 60), (x, 60), (x + 22, 30)], '#f2f2ee')
@item('busflag', 90, 120)
def f(c, w, h): bg(c, w, h, '#f3f3ef'); disc(c, 45, 38, 28, '#c4222b'); text(c, 'BUS', 45, 38, 20, '#fff', 'Archivo Black'); text(c, 'Bus Stop', 45, 82, 15, '#222', 'Poppins'); text(c, '1B · 1C · 118', 45, 102, 12, '#222', 'Poppins')
@item('busposter', 180, 260)
def f(c, w, h): bg(c, w, h, '#8cc4e0', '#dcecf0'); disc(c, 132, 58, 20, '#fbe08a'); pol(c, [(0, 150), (34, 118), (70, 134), (112, 96), (150, 122), (180, 104), (180, 260), (0, 260)], '#6f9a6a'); pol(c, [(0, 178), (60, 150), (120, 172), (180, 146), (180, 260), (0, 260)], '#4d8452'); pol(c, [(70, 260), (84, 200), (96, 170), (104, 170), (104, 200), (112, 260)], '#d9c79a'); rect(c, 0, 206, w, 54, '#1f3b2c'); text(c, 'Walk the Wall', 90, 224, 22, '#f7efd2', 'Poppins', 160, bold=True); text(c, 'The Antonine Wall, right here', 90, 246, 11, '#cfe0c8', 'Poppins', 160); text(c, 'Get out', 90, 28, 22, '#1f3b2c', 'Poppins', 160, bold=True)
@item('timetable', 60, 90)
def f(c, w, h): bg(c, w, h, '#f4f3ee'); rect(c, 0, 0, w, 14, '#24508c'); [rect(c, 5, 20 + i * 6, 50 - (i * 7) % 16, 2, '#666666') for i in range(11)]
# -------------------------------------------------- what is behind the glass
def strip_l(c, w, h, n, y, a=.95):
    for i in range(n): x = w * (i + .5) / n; pol(c, [(x - w * .09, y), (x + w * .09, y), (x + w * .075, y + h * .03), (x - w * .075, y + h * .03)], '#fffdf2', a)
@item('imkt', 420, 230)
def f(c, w, h):
    rr = random.Random(4); bg(c, w, h, '#d9dcda', '#8f8f8a'); strip_l(c, w, h, 5, h * .04); strip_l(c, w, h, 7, h * .13, .8); cols = ['#c23b34', '#e0b13c', '#3f8f56', '#3e6fb0', '#e8e4d8', '#d8742c', '#8a4a86', '#5db0c0']
    for k, (x0, x1, y0, y1) in enumerate(((0, w, h * .26, h * .70),)):
        for r in range(4):
            y = y0 + (y1 - y0) * r / 4; rect(c, x0, y, x1 - x0, 3, '#f2f2ee'); x = x0
            while x < x1: ww = rr.uniform(5, 17); hh = (y1 - y0) / 4 * rr.uniform(.5, .82); rect(c, x, y + (y1 - y0) / 4 - hh, ww - 1.2, hh, rr.choice(cols)); x += ww
    for i in range(5):                                                      # tills, trolleys and a promotion or two
        x = 24 + i * 86; rect(c, x, h * .66, 60, h * .26, ['#c9302c', '#eceae4', '#2c5aa0'][i % 3]); rect(c, x + 5, h * .63, 50, 7, '#f7f5ee')
    rect(c, 0, h * .92, w, h * .08, '#7c7a74')
@item('ibake', 320, 230)
def f(c, w, h):
    rr = random.Random(9); bg(c, w, h, '#c8a878', '#6b4e36'); strip_l(c, w, h, 3, h * .05); rect(c, 0, h * .16, w, h * .16, '#26323c'); [rect(c, 14 + i * 104, h * .185, 90, h * .11, '#e9e2cf') for i in range(3)]; rect(c, 0, h * .52, w, h * .48, '#dfe2e2'); rect(c, 8, h * .56, w - 16, h * .26, '#5a4030')
    for i in range(46): x, y = rr.uniform(14, w - 24), h * rr.choice([.60, .69, .77]); c.save(); c.translate(x, y); c.scale(1, .55); disc(c, 0, 0, rr.uniform(8, 13), rr.choice(['#d79a4a', '#c5823a', '#e4b468', '#b9702e'])); c.restore()
@item('icafe', 320, 230)
def f(c, w, h):
    bg(c, w, h, '#a8885e', '#4a3526')
    back(c, w, h, '#a07f55', '#6b543c', '#4c3828', .14, .74); [(rect(c, x - 1, 0, 2, h * .17, '#1a1512'), disc(c, x, h * .21, 22, '#ffdf9a', .28), pol(c, [(x - 11, h * .22), (x + 11, h * .22), (x + 5, h * .165), (x - 5, h * .165)], '#2a211a'), disc(c, x, h * .225, 6, '#fff3cf')) for x in (46, 122, 198, 274)]
    rect(c, 10, h * .30, 130, h * .18, '#241c17'); [rect(c, 16 + (i % 3) * 42, h * (.315 + .08 * (i // 3)), 36, h * .06, '#e9e2cf', .85) for i in range(6)]; [rect(c, 170 + i * 44, h * .30, 34, h * .20, q) for i, q in enumerate(('#6b3a2a', '#3a5a4a', '#7a6a3a'))]; rect(c, 0, h * .56, w * .52, h * .20, '#5d3f27'); rect(c, 0, h * .55, w * .52, 5, '#c79a62')
    for i in range(3): x = 50 + i * 105; rect(c, x - 34, h * .72, 68, 7, '#7a5433'); rect(c, x - 3, h * .74, 6, h * .22, '#2a211a'); rect(c, x - 52, h * .62, 13, h * .34, '#33271f'); rect(c, x + 39, h * .62, 13, h * .34, '#33271f'); disc(c, x, h * .69, 6, '#f2e9d6')
@item('ibarber', 320, 230)
def f(c, w, h):
    bg(c, w, h, '#d6d8d8', '#83868a'); strip_l(c, w, h, 4, h * .05)
    for i in range(3): x = 58 + i * 102; rect(c, x - 34, h * .24, 68, h * .36, '#aac0cc'); rect(c, x - 34, h * .24, 68, 4, '#fffbe8'); rect(c, x - 24, h * .66, 48, h * .20, '#1c1c1f'); rect(c, x - 20, h * .50, 40, h * .20, '#26262a'); rect(c, x - 4, h * .86, 8, h * .10, '#b9bcc0')
@item('icars', 560, 230)
def f(c, w, h):
    bg(c, w, h, '#eef0f1', '#a7abae'); strip_l(c, w, h, 6, h * .03); strip_l(c, w, h, 8, h * .12, .85); rect(c, 0, h * .30, w, h * .34, '#d9dcdf'); rect(c, 0, h * .80, w, h * .2, '#8f9499')
    for i, col in enumerate(('#2b3f63', '#c9ccd0', '#a81f28', '#23262a')):
        x = 12 + i * 138; y = h * .80; pol(c, [(x, y), (x + 2, y - 34), (x + 24, y - 40), (x + 44, y - 66), (x + 86, y - 66), (x + 108, y - 40), (x + 122, y - 32), (x + 124, y)], col); pol(c, [(x + 32, y - 40), (x + 48, y - 61), (x + 82, y - 61), (x + 99, y - 40)], '#1a222b'); [(disc(c, x + q, y, 14, '#141414'), disc(c, x + q, y, 8, '#b9bdc1')) for q in (26, 98)]; rect(c, x, y + 12, 126, 5, '#5a5e62', .5)
    [rect(c, 30 + i * 190, h * .34, 110, h * .22, q) for i, q in enumerate(('#1d2a44', '#3a4654', '#1d2a44'))]
@item('ipub', 320, 230)
def f(c, w, h):
    rr = random.Random(2); bg(c, w, h, '#7a4a26', '#2c1a10'); rect(c, 0, h * .30, w, h * .26, '#3d2415'); [rect(c, 10 + i * 13, h * .34, 7, h * rr.uniform(.10, .17), rr.choice(['#3f7a4a', '#b9793a', '#d8d2bc', '#7a2a22', '#c9a24a'])) for i in range(23)]; rect(c, 0, h * .60, w, h * .30, '#54311a'); rect(c, 0, h * .585, w, 6, '#9a6432')
    for x in (48, 160, 272): disc(c, x, h * .19, 32, '#ffd58a', .30); pol(c, [(x - 16, h * .20), (x + 16, h * .20), (x + 9, h * .12), (x - 9, h * .12)], '#ffe3a6')
    for i in range(26): disc(c, 8 + i * 12.2, h * .05 + 7 * math.sin(i * .9), 3.2, ['#ff6a4a', '#ffd45a', '#6ad48a', '#6aa8ff'][i % 4])
def back(c, w, h, wall, ceil, floor, y0=.17, y1=.70):
    """a room seen in shallow perspective: ceiling, back wall, floor"""
    bg(c, w, h, wall); g = cairo.LinearGradient(0, 0, 0, h * y0); g.add_color_stop_rgb(0, *hexc(ceil)); g.add_color_stop_rgb(1, *[v * .82 for v in hexc(ceil)]); c.set_source(g); c.rectangle(0, 0, w, h * y0); c.fill(); g = cairo.LinearGradient(0, h * y1, 0, h); g.add_color_stop_rgb(0, *[v * .62 for v in hexc(floor)]); g.add_color_stop_rgb(1, *hexc(floor)); c.set_source(g); c.rectangle(0, h * y1, w, h); c.fill()
    g = cairo.LinearGradient(0, 0, w, 0); [g.add_color_stop_rgba(q, 0, 0, 0, a) for q, a in ((0, .30), (.18, 0), (.82, 0), (1, .30))]; c.set_source(g); c.rectangle(0, 0, w, h); c.fill()
@item('iclass', 320, 230)
def f(c, w, h):
    rr = random.Random(5); back(c, w, h, '#cfc6ae', '#ece8dc', '#7d6a50'); [pol(c, [(w * x - 30, h * .035), (w * x + 30, h * .035), (w * x + 24, h * .075), (w * x - 24, h * .075)], '#fffdf0') for x in (.2, .5, .8)]
    rect(c, 18, h * .24, 88, h * .24, '#8a6a48'); [rect(c, 22 + (i % 5) * 17, h * (.255 + .115 * (i // 5)), 14, h * .09, rr.choice(['#e8b84a', '#6aa8c8', '#d86a5a', '#7ab86a', '#eeeade', '#b88ac8'])) for i in range(10)]; rect(c, 128, h * .22, 84, h * .25, '#f2f2ee'); rect(c, 128, h * .22, 84, 3, '#8d9092'); rect(c, 232, h * .30, 70, h * .38, '#6d5338'); [rect(c, 236 + (i % 4) * 16, h * (.32 + .12 * (i // 4)), 13, h * .09, rr.choice(['#c94a3a', '#3a78b8', '#e0b040', '#4a9a5a', '#e9e4d6'])) for i in range(12)]
    for i in range(4): x = 26 + i * 78; pol(c, [(x, h * .76), (x + 52, h * .76), (x + 58, h * .81), (x - 6, h * .81)], '#c79a5a'); rect(c, x, h * .81, 3, h * .15, '#55585c'); rect(c, x + 49, h * .81, 3, h * .15, '#55585c'); rect(c, x + 14, h * .84, 22, h * .10, rr.choice(['#2f5f9a', '#a83a34', '#3a7a4a']))
    c.set_line_width(1.6); c.set_source_rgba(1, 1, 1, .92)
    for i in range(6):
        x, y, q = 34 + i * 50, h * (.13 + .07 * (i % 2)), 8; c.move_to(x, 0); c.line_to(x, y - q)
        for a in range(3): t = a * math.pi / 3 + .2; c.move_to(x - q * math.cos(t), y - q * math.sin(t)); c.line_to(x + q * math.cos(t), y + q * math.sin(t))
    c.stroke()
@item('ilib', 320, 230)
def f(c, w, h):
    rr = random.Random(15); back(c, w, h, '#b9a888', '#e9e4d6', '#6a5a48'); [pol(c, [(w * x - 34, h * .04), (w * x + 34, h * .04), (w * x + 27, h * .08), (w * x - 27, h * .08)], '#fffbe9') for x in (.25, .75)]
    for k, (x0, x1, y0, y1, n) in enumerate(((8, 150, .24, .70, 4), (170, 312, .24, .70, 4), (60, 260, .62, .95, 2))):
        rect(c, x0 - 4, h * y0 - 4, x1 - x0 + 8, h * (y1 - y0) + 4, '#6b4a2c')
        for r in range(n):
            t0, t1 = h * (y0 + (y1 - y0) * r / n), h * (y0 + (y1 - y0) * (r + 1) / n); rect(c, x0, t0, x1 - x0, t1 - t0 - 3, '#33261a'); x = x0 + 1
            while x < x1 - 4: q = rr.uniform(3, 7.5); hh = (t1 - t0 - 4) * rr.uniform(.62, .92); rect(c, x, t1 - 3 - hh, q - .8, hh, rr.choice(['#8a2f2a', '#2f4f7a', '#d9cfae', '#3f6a4a', '#b98a3a', '#5a3a5f', '#c9c4b6', '#1f2f3f'])); x += q
@item('ioff', 320, 230)
def f(c, w, h):
    rr = random.Random(25); back(c, w, h, '#b8b2a2', '#e4e2da', '#5f5a52', .20, .78); [pol(c, [(w * x - 26, h * .05), (w * x + 26, h * .05), (w * x + 21, h * .10), (w * x - 21, h * .10)], '#fffdf2') for x in (.17, .5, .83)]; rect(c, 0, 0, w, h * .10, '#d9d6cc', .5); rect(c, 30, h * .30, 60, h * .30, '#7f8a90'); rect(c, 120, h * .34, 46, h * .20, '#54606a'); rect(c, 210, h * .28, 80, h * .50, '#8b7a62')
    for i in range(3): x = 20 + i * 104; rect(c, x, h * .74, 78, 5, '#9a7a52'); rect(c, x + 20, h * .57, 30, h * .15, '#22262b'); rect(c, x + 56, h * .62, 14, h * .12, '#e8e4d8')
    [rect(c, x, 0, 11, h, '#cfc9ba', .85) for x in list(range(0, 60, 13)) + list(range(262, 320, 13))]
@item('inight', 320, 230)
def f(c, w, h):
    rr = random.Random(12); bg(c, w, h, '#25282b', '#121314'); [rect(c, 8 + i * 52, h * .46, 40, h * .44, '#2f3236') for i in range(6)]; rect(c, w * .72, h * .16, 36, 14, '#3bd06a', .8)
@item('istain', 160, 400)
def f(c, w, h):
    rr = random.Random(31); bg(c, w, h, '#20242c'); cols = ['#1f4ea8', '#2c6ac8', '#9a1f2a', '#c8902c', '#2f8a5a', '#6a3a8a', '#1a3a80', '#d8b24a']
    for i in range(6):
        for j in range(15): x, y = i * w / 6, j * h / 15; k = .75 + .25 * rr.random(); q = hexc(rr.choice(cols)); pol(c, [(x + 1.6, y + 1.6 + 3 * (i % 2)), (x + w / 6 - 1.6, y + 1.6 + 3 * (1 - i % 2)), (x + w / 6 - 1.6, y + h / 15 - 1.6 + 3 * (1 - i % 2)), (x + 1.6, y + h / 15 - 1.6 + 3 * (i % 2))], [z * k for z in q])
    disc(c, w / 2, h * .30, 44, '#e6c05a', .9); disc(c, w / 2, h * .30, 34, '#20468c'); disc(c, w / 2, h * .25, 13, '#e8c9a0'); pol(c, [(w / 2 - 26, h * .62), (w / 2 - 15, h * .29), (w / 2 + 15, h * .29), (w / 2 + 26, h * .62)], '#2a5ab8'); pol(c, [(w / 2 - 10, h * .62), (w / 2 - 6, h * .33), (w / 2 + 6, h * .33), (w / 2 + 10, h * .62)], '#e8e2d0')
# -------------------------------------------------- a name plate for every street
STREETS = sorted({r['name'] for r in ROADS if r['name'] and r['name'] not in ('Great Western Road', 'Hardgate Roundabout') and FULL.intersects(r['line'])})
for s in STREETS:
    def f(c, w, h, s=s): bg(c, w, h, '#eeeeea'); c.set_source_rgb(.06, .06, .06); c.set_line_width(2); c.rectangle(2, 2, w - 4, h - 4); c.stroke(); text(c, s.upper(), w / 2, h / 2 + .5, 19, '#101010', 'Fira Sans SemiBold', w - 16, bold=True)
    art.items.append(('st:' + s, 196, 32, f))
# ---- Glasgow Road. These go in after everything else so that no sign already in use moves on the sheet
NEW = {'ghname', 'ghlounge', 'ghwest', 'ghgable', 'ghfunc', 'ghboard', 'vicplace', 'ghhang', 'ghround', 'ghoval', 'gtyres', 'gmot', 'gparts', 'gtake', 'hallplate', 'hillplate', 'dallife', 'dalpost', 'dalstev', 'dalsky', 'dalcamp'}
NK = dict(dallife=.62, dalstev=.377, dalsky=.295, dalcamp=.279, dalpost=.42, gtake=.4, gmot=.45, gparts=.45, hallplate=.5, vicplace=.5, hillplate=.45, ghname=.68, ghlounge=.53, ghwest=.42, ghgable=.5, gtyres=.45, ghfunc=.6, ghboard=.55, ghhang=.55, ghround=.55); OLD = ('tescosq', 'hotel', 'exchange', 'goldenhill', 'goldpic')      # no longer drawn anywhere: their places are used again
def silver(c, w, h, s, size, y=.5, a='#5d6573', b='#4c5461', lw=.94):
    bg(c, w, h, a, b); text(c, s, w / 2 + 2, h * y + 2.5, size, '#20242b', 'Uncial Antiqua', w * lw); text(c, s, w / 2, h * y, size, '#dcdcd6', 'Uncial Antiqua', w * lw)
@item('ghname', 620, 76)
def f(c, w, h): silver(c, w, h, 'The Goldenhill', 60)
@item('ghlounge', 420, 76)
def f(c, w, h): silver(c, w, h, 'Lounge Bar', 56)
@item('ghwest', 620, 66)
def f(c, w, h): silver(c, w, h, 'The Goldenhill', 50, a='#1a1c20', b='#121417')
@item('ghgable', 300, 210)
def f(c, w, h): bg(c, w, h, '#878d95', '#767c84'); edge(c, w, h, '#30343a', 5); [text(c, s, w / 2, h * y, z, k, 'Uncial Antiqua', w * .86) for s, y, z, k in (('The', .16, 26, '#1b1e22'), ('Goldenhill', .36, 46, '#1b1e22'), ('Lounge Bar', .64, 28, '#1b1e22'), ('& Function Suite', .82, 24, '#1b1e22'))]; rect(c, w * .25, h * .50, w * .5, 2, '#1b1e22')
@item('ghfunc', 300, 44)
def f(c, w, h): bg(c, w, h, '#16171a', '#0e0f11'); edge(c, w, h, '#74573a', 3); text(c, 'FUNCTION SUITE', w / 2, h / 2, 26, '#e8e6de', 'Oswald SemiBold', w * .88)
@item('ghboard', 90, 220)
def f(c, w, h):
    rr = random.Random(4); bg(c, w, h, '#17191a', '#101213'); edge(c, w, h, '#3a3f45', 4); text(c, 'Tonight', w / 2, 24, 17, '#e9e6da', 'Comic Relief', w * .86); text(c, 'at the Hill', w / 2, 44, 14, '#e8c45a', 'Comic Relief', w * .8)
    for i, t in enumerate(('Hot pies', 'Pie & pint', 'Quiz 7pm', 'Karaoke', 'Darts', 'All welcome')): text(c, t, w / 2, 70 + i * 24, 13, ['#e9e6da', '#9fd0c0', '#e8a0a0'][i % 3], 'Comic Relief', w * .84)
@item('vicplace', 190, 30)
def f(c, w, h): bg(c, w, h, '#23262c', '#1b1e23'); edge(c, w, h, '#c9cbd0', 2); text(c, 'VICTORIA PLACE', w / 2, h / 2, 17, '#e6e6e2', 'Fira Sans SemiBold', w * .88)
@item('ghhang', 120, 170)
def f(c, w, h): bg(c, w, h, '#141619', '#0d0e10'); edge(c, w, h, '#8f7a45', 4); pol(c, [(10, 112), (38, 74), (56, 90), (82, 58), (110, 104), (110, 118), (10, 118)], '#c99a34'); disc(c, 84, 40, 12, '#e8cf7a'); text(c, 'The', w / 2, 128, 13, '#e6dcc0', 'Uncial Antiqua'); text(c, 'Goldenhill', w / 2, 148, 19, '#e6dcc0', 'Uncial Antiqua', w * .86)
@item('ghround', 130, 130)
def f(c, w, h): disc(c, 65, 65, 66, '#d9dade'); disc(c, 65, 65, 60, '#27325c'); disc(c, 65, 65, 40, '#d9dade'); disc(c, 65, 65, 36, '#27325c'); text(c, 'COLD', 65, 56, 17, '#f0f0ee', 'Oswald SemiBold'); text(c, 'LAGER', 65, 77, 17, '#f0f0ee', 'Oswald SemiBold')
@item('ghoval', 170, 110)
def f(c, w, h): c.save(); c.translate(w / 2, h / 2); c.scale(1, h / w); disc(c, 0, 0, w / 2 + 2, '#b08c3c'); disc(c, 0, 0, w / 2 - 6, '#0e0d0d'); c.restore(); text(c, 'STOUT', w / 2, h / 2 + 2, 32, '#e2c06a', 'Lora', w * .72, bold=True)
simple('gtyres', 420, 66, '#141414', '#0c0c0c', 'BRIDGE  TYRES', '#f2c21a', 'Archivo Black', 40)
simple('gmot', 340, 60, '#2f9a3a', '#24802f', 'MOT & SERVICE', '#ffffff', 'Archivo Black', 34)
simple('gparts', 340, 60, '#1f3f86', '#18336e', 'MOTOR SPARES', '#ffffff', 'Archivo Black', 34)
simple('gtake', 320, 60, '#17181a', '#101113', 'BURNSIDE TAKEAWAY', '#f0ede4', 'Oswald SemiBold', 32)
simple('hillplate', 220, 34, '#e9e8e2', '#dcdbd4', 'HILLSIDE PARK', '#16181b', 'Fira Sans SemiBold', 22)
simple('hallplate', 200, 60, '#1d2320', '#141916', 'HARDGATE HALL', '#d9c48a', 'Lora', 24, bold=True, ed='#d9c48a')
simple('dallife', 560, 56, '#e8eae9', '#d6d9d8', 'Lifestyle Express', '#43306e', 'Poppins', 34, bold=True)
simple('dalpost', 120, 190, '#b3141c', '#8f0f16', 'PLAY', '#ffffff', 'Archivo Black', 34, 'HERE', '#ffe9a8', 'Archivo Black')
simple('dalstev', 560, 56, '#1d2c5c', '#152148', "Stevie's Supersave", '#f4f5f7', 'Poppins', 34, bold=True)
simple('dalsky', 480, 56, '#e9ebee', '#d5d9de', 'SKYPOINT', '#12426b', 'Poppins', 34, bold=True)
simple('dalcamp', 560, 54, '#2a2d30', '#212426', 'FAIFLEY CAMPUS', '#eceeef', 'Poppins', 30)
def make():
    old = cv2.imread(H + '/../../real/tmp/sheet.png'); assert old.shape[:2] == (H0, SZ); img = np.full((HH, SZ, 3), 128, np.uint8); img[:H0] = old; P = 6; occ = np.zeros((HH // 4, SZ // 4), np.int32); occ[:H0 // 4] = (np.abs(old.astype(int) - 128).max(2) > 1).reshape(H0 // 4, 4, SZ // 4, 4).any((1, 3)); SG = {}; rng = np.random.default_rng(4); big = cv2.resize(rng.random((128, 128)).astype(np.float32), (SZ, SZ), interpolation=cv2.INTER_CUBIC)
    for n, w0, h0, fn in sorted(art.items, key=lambda i: ((i[0] in NEW) + i[0].startswith('dal'), -i[2], -i[1])):
        if n in NEW and OLD:
            for o in OLD: q = SG.pop(o); occ[int((1 - q[3]) * HH - P + 2) // 4:int(np.ceil(((1 - q[1]) * HH + P - 1) / 4)), int(q[0] * SZ - P + 2) // 4:int(np.ceil((q[2] * SZ + P - 1) / 4))] = 0
            globals()['OLD'] = ()
        k = NK.get(n, .56) if n in NEW else .86 if n.startswith('st:') else .80 if n[0] == 'i' and n != 'india' else .76; w, h = round(w0 * k), round(h0 * k)
        a, b = -(-(h + 2 * P) // 4), -(-(w + 2 * P) // 4); I = np.zeros((occ.shape[0] + 1, occ.shape[1] + 1), np.int32); I[1:, 1:] = occ.cumsum(0).cumsum(1); q = I[a:, b:] - I[:-a, b:] - I[a:, :-b] + I[:-a, :-b]; z = np.argwhere(q == 0); assert len(z), n; y, x = z[0]; occ[y:y + a, x:x + b] = 1; x, y = int(x) * 4, int(y) * 4
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, w + 2 * P, h + 2 * P); c = cairo.Context(s); c.save(); c.translate(P, P); c.rectangle(0, 0, w, h); c.clip(); c.scale(w / w0, h / h0); fn(c, w0, h0); c.restore(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h + 2 * P, -1, 4)[:, :w + 2 * P, :3].copy(); a[P:P+h, :P] = a[P:P+h, P:P+1]; a[P:P+h, P+w:] = a[P:P+h, P+w-1:P+w]; a[:P] = a[P]; a[P+h:] = a[P+h-1]; f = a.astype(np.float32); yy = y % 1400
        if not n.startswith('i') or n == 'india': f *= 1 - .07 * big[yy:yy+f.shape[0], x:x+f.shape[1], None] - (.10 * np.maximum(0, 1 - np.linspace(0, 1, f.shape[0])[:, None, None] * 5))
        elif n != 'istain': f = cv2.GaussianBlur(f, (0, 0), 1.7)
        assert y + f.shape[0] <= HH, (n, y); img[y:y+f.shape[0], x:x+f.shape[1]] = np.clip(f, 0, 255); SG[n] = ((x + P) / SZ, 1 - (y + P + h) / HH, (x + P + w) / SZ, 1 - (y + P) / HH, w / h)
    print('signs end at', np.nonzero(occ.any(1))[0].max() * 4, 'of', HH, len(SG)); cv2.imwrite(H + '/../out/sheet.webp', img, [cv2.IMWRITE_WEBP_QUALITY, 88]); json.dump(SG, open(T + 'signs.json', 'w')); return img
if __name__ == '__main__': i = make(); cv2.imwrite('/tmp/s.jpg', cv2.resize(i[H0:], None, fx=.55, fy=.55, interpolation=cv2.INTER_AREA))
