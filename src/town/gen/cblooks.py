"""How each street's houses really look: wall, colours and lower storey read off some two hundred and forty estate agents' and street pictures (nothing copied from them: colours noted, then built)."""
def P(*hx):
    """a colour as it looks in a photograph on a fair day -> the paint that gives it in the game's light"""
    o = []
    for h in hx: c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; o.append(tuple(min(.64, (((v + .055) / 1.055) ** 2.4 if v > .04 else v / 12.92) / 1.42) for v in c))
    return o
p1 = lambda h: P(h)[0]
def PB(*hx):
    """the same for brickwork, whose own texture is red already"""
    o = []
    for c in P(*hx): l = .30 * c[0] + .59 * c[1] + .11 * c[2]; o.append(tuple(.92 * (.62 * v + .38 * l) for v in c))
    return o
DARKF = [(.10, .055, .035)]
GREYB, REDB_, NOB = (.17, .17, .175), (.215, .060, .045), (.20, .19, .175)
def _b(*hx, **k): return dict(dict(mat='brick', pal=PB(*hx), cm=None, cc=None, base=(.16, .085, .06), porch=.35, can=.5, nf=1), **k)          # brick
def _d(*hx, **k): return dict(dict(mat='dash', pal=P(*hx), cm='dash', cc=tuple(.7 * v for v in p1(hx[0])), base=NOB, porch=.06, can=.45), **k)      # pebbledash
def _h(*hx, **k): return dict(dict(mat='harl', pal=P(*hx), cm='harl', cc=tuple(.72 * v for v in p1(hx[0])), base=GREYB, porch=.06, can=.4), **k)    # wet harl, painted
LOWR = ('brick', PB('a3573d')[0], 2.66)
S5 = {
 # Old Kilpatrick, Mountblow, the west end
 'Skye Drive Lewis Crescent Oronsay Crescent Oronsay Gardens Bute Crescent Bute Drive Bute Place': _b('8a5f4d', '94664f', '7f5646'),
 'Islay Drive Jura Place Jura Drive Iona Crescent Colonsay Drive Mull Place Tiree Place Gigha Quadrant Western Isles Road Harris Road Barra Road Eriskay Drive Bernera Place Uist Place Coll Place Staffa Road Benbecula Road': _b('b08a63', 'a87f58', 'b8936e', can=.8, fr=DARKF),
 'Canberra Avenue Brisbane Street Adelaide Road': _h('ece7da', 'e0d8c4', 'd9d0b8', 'efede6'),
 'Durban Avenue': _h('ddd5c2', 'd0c6b4', 'e6e1d4', 'bcb6aa'),
 'Kimberley Street Salisbury Place': _d('b5b0a8', '9c8f80', 'd6d2c8', 'a89c8d', cm=None),
 'Perth Crescent Melbourne Avenue Auckland Place Wellington Place': _d('a39688', 'b0a596', 'aca59a', '9a8d7f', base=(.13, .075, .055)),
 'Mountblow Road': _d('8f7d6d', 'a08d7a', 'cfc8ba', '99897a', base=(.12, .10, .085)),
 'Lilac Avenue Laurel Avenue Cedar Avenue Myrtle Road': _h('efeee8', 'e0d8c0', 'eeeae0'),
 'Glendevon Place': _h('dedcd5', 'c5bcae', 'd8d3c9', cm=None, base=(.15, .075, .05)),
 'Singer Road': _b('b0643f', 'bf7a4f', 'c79a68', 'a85c3c', porch=.3, can=.9),
 'Gladstone Street': _b('a4553c', 'c79f6f', 'ad5f43'),
 'Benbow Road Ossian Way Agamemnon Street Jellicoe Street Aurora Avenue Beardmore Place Admiralty Grove Admiralty Gardens Tern Place Osprey Drive Cunard Street Roberts Street Canal Terrace': _h('e2ded4', 'dad5c9', 'e6e3da', cm=None, low=LOWR, porch=.45, can=.7, nf=1),
 'Jane Rae Gardens': _h('e4e0d6', 'dfdace', cm=None, low=('brick', PB('b0583a')[0], 2.66), porch=.15, can=.95, nf=1),
 'Andrew Drive Andrew Court': _h('e6dcc6', 'ded2b8', 'e9e4d6'),
 # Parkhall and its edges
 'Barrie Quadrant Dickens Avenue Byron Street Wells Street Swan Street Shelley Drive Spencer Street Irving Avenue': _d('a9a49b', 'a08878', 'b5aa98', 'c9c2b4', '97897b'),
 'Shakespeare Avenue': dict(mat='dash', pal=[(.47, .375, .305), (.45, .355, .285), (.56, .53, .475), (.49, .40, .33)], rm='tile', rc=[(.115, .085, .070), (.10, .082, .072), (.17, .085, .062)], cm='harl', cc=(.33, .29, .24), base=NOB, porch=.0, can=.7),
 'Hyslop Place': _d('b8ac9c', 'c2b8a8', 'ada091', cm=None),
 'Boquhanran Place': _b('7f4f3f', '875645', cm='brick', cc=(.15, .065, .045), fr=DARKF, porch=.0, can=.2),
 'Smith Crescent Gilmour Avenue Gavins Road Stewart Drive Fisher Crescent Irving Quadrant': _d('8d8a83', 'd6d3ca', 'b3a893', 'a39a8b', 'c4bba9'),
 'Kestrel Court Heron Court Mallard Road': dict(mat='harl', pal=P('c79c76', 'cda27c', 'c0946c'), cm=None, cc=None, base=(.17, .065, .045), porch=.65, pm=('harl', (.60, .59, .56)), can=.6, fr=DARKF),
 'Milton Mains Court Milton Mains Road': _h('e6e2d8', 'efece4', 'dcd2bd', base=REDB_),
 'Greer Quadrant': _h('b6b6b2', 'bcbab4', 'adadab', cc=(.20, .19, .18), base=(.07, .07, .075), porch=.0),
 'Barr Crescent Strathdee Avenue': _h('e9e2cf', 'efeee8', 'ddd2b8'),
 # Radnor Park, Kilbowie, Drumry
 'Mcghee Street': _h('e9dfc0', 'f0eee6', 'e4d9ba', 'efece2', cc=(.30, .27, .20), base=(.27, .06, .045)),
 'East Thomson Street Gentle Row Whitehill Road': _h('a9a9a6', 'b6b4ae', 'e6e3da', cc=(.22, .21, .20)),
 'Clarence Square Clarence Crescent': _b('a5563f', 'b0624a', 'a95a42', porch=.1, can=.8),
 'Mossgiel Drive': _d('e6d9b4', 'c9b48a', 'd9cba6', 'dfd3b2'),
 'Riddell Street': _d('d9c9a6', '6f5440', 'a9a39a', '85664e', 'c4b593', '7a5f4a'),
 'Robert Burns Avenue Onslow Road Jean Armour Drive': _d('cdb497', 'bda488', 'b0a79a', 'd6c6a8'),
 'Barns Street': _h('d9d2c0', 'e6e0d0', 'cfc6b0', 'e2d9bd'),
 'York Street': _h('e9e7e0', 'efeee8', 'd6d1c5'),
 'Queen Mary Avenue Queen Mary Crescent': _h('e8e2d2', 'ddd3bd', 'e4dcc8', cm=None, base=(.30, .24, .16)),
 # Linnvale
 'Greenwood Quadrant Morrison Quadrant Wood Quadrant': _d('94806a', 'a6978a', 'b3b0a8', '9f8a73'),
 'Cripps Avenue Bevin Avenue Dalton Avenue': _d('6a5950', '8d7d70', 'a79c8f', '7a695f', cm=None),
 'Kirkwood Avenue': _d('b5a58c', 'bcae97', 'a8977f', 'c5b9a4'),
 'Attlee Avenue Livingstone Street Symington Drive Bannerman Place Whitworth Drive': _d('b5a9a0', '9f9d99', 'bdb3a8', 'c6beb2'),
 'Westwood Quadrant': _d('a9a9a6', 'b3b1ac', '9f9c96'),
 'Strauss Avenue Crowther Place': _d('b98f52', 'c2a06a', 'a9885c', 'b5a58c'),
 # Whitecrook and Yoker
 'Boyle Street Hume Street Union Street': _d('a9a9a8', 'b5b1aa', '8f8c88'),
 'King Street': _d('b5a79c', 'bbaea3', 'ada197'),
 'Johnston Avenue': _h('ddd2ae', 'e2d9bd', 'd5c8a2', 'e6e1d0'),
 'McDonald Crescent Glen Crescent': _h('cfc193', 'd8cca5', 'ddd4b6', 'c9bb92'),
 'Sinclair Street Barclay Street Ramsay Street Park Crescent Young Street': _d('bda78a', 'c7b497', 'b09a80', 'cfc3ab'),
 'Bell Street': dict(mat='brick', pal=PB('8e4a38', '95503c'), low=('harl', p1('c9ab88'), 2.95), cm=None, cc=None, base=(.15, .075, .05), porch=.0, can=.9, fr=['UP'], nf=1, hip=1),
 'McGregor Street': _h('c4aa95', 'cbb39f', 'bea28b', cm=None, can=.8),
 'Davidson Street': _b('b5806a', 'bd8a74', 'd9d2c6', cm='brick', cc=(.24, .12, .08)),
 'Longden Street': _h('7a7b79', '848482', '72736f', low=('harl', p1('dedbd2'), 2.64), base=NOB),
 'Millburn Avenue': _b('c07850', 'c98560', 'ddd0bd', cm='brick', cc=(.25, .12, .07)),
 'Taylor Street': _h('efeee8', 'e6e0d0', 'eceadf', rm='slate', base=(.12, .12, .125)) }
TAB = {n: v for k, v in S5.items() for n in __import__('re').findall(r'(?:[A-Z][a-z]+(?:[A-Z][a-z]+)? )+?(?:Drive|Crescent|Gardens|Place|Road|Street|Avenue|Court|Quadrant|Terrace|Way|Grove|Row|Square)(?= |$)', k)}
names5 = lambda t: set(t.split(', '))
TWO = ('cpost', 'cpark', 'cbrown', 'csteel', 'cnewb', 'cbuff', 'cred', 'cmcg', 'cvilla', 'cstone')
def look5(b):
    x, z = b['cen']; st = b.get('street'); k = b['kind']; d = b['d']
    if b['id'] in TAB.get('#id', {}): return TAB['#id'][b['id']]
    if k not in TWO:
        if st == 'Regent Street' and k == 'cbung': return dict(one=1, col=P('b59c78', 'bda582'), roofmat='tile', roofc=[(.10, .08, .065)], bay=0, dorm=0, low=None, dash=(.33, .28, .22))
        return {}
    if st == 'Hobart Crescent': return dict(one=1, col=P('eceae2', 'e0dacb'), roofmat='tile', roofc=[(.12, .08, .06)], bay=0, dorm=0, low=None, dash=(.5, .48, .44), q=dict(st=1, e=2.7, rise=3.1, flat=False, along=True, hip=0.))
    if -845 < x < -755 and 900 < z < 1010: return _b('8f5a45', '99624b', can=.8)                                    # Dunholm Park
    if st == 'Dumbarton Road' and -905 < x < -755 and 735 < z < 800: return _h('e6e0d2', 'ddd4c0', low=('dash', p1('8f7354'), 2.72), cm='brick', cc=(.20, .11, .07))
    if st == 'Mckenzie Avenue' or st == 'Williamson Street': return _h('ece8dc', 'e6dcc2', 'd6d0c2', 'f0eee8')
    return TAB.get(st, {})
if __name__ == '__main__': print(len(TAB), sorted(TAB)[:200])
