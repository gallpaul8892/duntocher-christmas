# ================================================= the east end of Montrose Street, Onslow Road, Hood Street and Vanguard Street, looked at in street pictures (exec'd after cbpaul14.py)
_h15, _d15, _p15 = cbtown.cblooks._h, cbtown.cblooks._d, cbtown.cblooks.P
cbtown.cblooks.TAB.update({'Montrose Street': _h15('dfbfae', 'e2c7b9', 'd6b6a5', rc=[(.115, .078, .058), (.10, .072, .056)], rm='tile', base=(.24, .20, .175), porch=.1, can=.8, fence=('rail', .9)),
    'Onslow Road': _h15('d9bbab', 'dec5b7', 'd3b2a2', rc=[(.115, .078, .058), (.10, .072, .056)], rm='tile', base=(.24, .20, .175), porch=.1, can=.8),
    'Vanguard Street': _d15('b9aca0', 'c0b4a7', 'b1a598', 'bcb0a2', rc=[(.115, .078, .058), (.105, .085, .07)], rm='tile', base=(.20, .18, .165), porch=.05, can=.6, fence=('brickrail', .8)),
    'Hood Street': _d15('a59d93', 'ada59a', '9c948a', rc=[(.095, .078, .066), (.11, .082, .065)], rm='tile', base=(.18, .165, .155), porch=.05, can=.6, fence=('rail', .9))})
_PK15 = _p15('dfbfae', 'e2c9bb', 'd6b6a5', 'dcc3b6')
def l_pink(c): w = _PK15[c.b['id'] % 4]; return l_four(c, w, w, (.105, .075, .058), arch=False)
def l_hoodn(c): return l_four(c, _p15('a59d93', 'ada59a', '9c948a')[c.b['id'] % 3], (.25, .068, .046), (.095, .078, .066), arch=False)
for _i in (892106296, 892106297, 892106298, 892106299, 892106300, 1368177682, 1368177683, 1368177686, 1368177687, 1368177693, 1368177694, 1368177695, 126797664, 126797672, 126797684, 126797696, 126797698, 126797692, 1368177706): LANDM[_i] = l_pink
for _i in (749500969, 749500970, 749500971, 749500972, 749500973, 749500975, 749500976, 749500977, 749500998): LANDM[_i] = l_hoodn
