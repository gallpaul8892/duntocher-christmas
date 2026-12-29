"""Clydebank's buildings: what each one is and how it is dressed. Heights and roofs come from the laser survey, roof colours from the air, house types from street photographs looked at street by street (Dec 2026)."""
import json, pickle, sys, math, random, numpy as np
import cbmap; from cbmap import CB, S, W2, RAW
sys.path.append(CB); import lid, recon as RCN
from shapely.geometry import Polygon, Point
from shapely.strtree import STRtree
from shapely import contains_xy
RC = {}
for _o in pickle.load(open(CB + 'recon.pkl', 'rb')):
    if 'cen' in _o and (_o['id'] not in RC or RC[_o['id']]['area'] < _o['area']): RC[_o['id']] = _o
AIRC = {int(k): v for k, v in json.load(open(CB + 'roofs.json')).items()}
_lu = [(g.get('landuse') or g.get('amenity') or g.get('leisure'), Polygon(W2(p if t == 'w' else max((r for m, r in p), key=len))).buffer(0), g) for t, i, g, p in RAW if (g.get('landuse') in ('industrial', 'commercial', 'retail', 'religious') or g.get('amenity') in ('school', 'hospital', 'college', 'place_of_worship', 'kindergarten')) and (t == 'w' and len(p) > 3 or t == 'r')]
_LT = STRtree([q for _, q, _ in _lu])
def landuse(p):
    c = p.centroid; k = [i for i in _LT.query(c) if _lu[i][1].contains(c)]; return min((_lu[i] for i in k), key=lambda q: q[1].area)[0] if k else None
def names(s): return set(s.split(', '))
PARK = names('Birch Road, Elm Road, Ash Road, Chestnut Drive, Beech Drive, Alder Road, Cherry Crescent, Holly Street, Whin Street, Briar Drive, Broom Drive, Hawthorn Street, Rowan Drive, Sycamore Drive, Limetree Drive, Poplar Drive, Planetree Road, Hornbeam Drive, Maple Drive, Braemar Avenue, Betula Drive, Oak Road, Golf View, Parkhall Terrace, Glenhead Road, Lilac Avenue, Laurel Avenue, Cedar Avenue, Granville Terrace, Brown Avenue, Fleming Avenue, Clarence Street, Gordon Street, Cochno Street, Abbott Crescent, Scott Street, Cornock Street, Williamson Street, Clarence Crescent, Riddell Street, Clarence Drive, Low Crescent, McDonald Crescent, Johnston Avenue, East Barns Street, Boquhanran Place, Bell Street, McGregor Street, Glen Crescent, John Knox Street, Barclay Street, Park Crescent, Ramsay Street, Young Street, Erskine View, Dunclutha Drive')
POST = names('Dickens Avenue, Shakespeare Avenue, Barrie Quadrant, Byron Street, Kirkoswald Drive, Ellisland Avenue, Greer Quadrant, Swan Street, Wells Street, Hyslop Place, Mossgiel Drive, Shelley Drive, Irving Avenue, Spencer Street, Robert Burns Avenue, Jean Armour Drive, Onslow Road, Alsatian Avenue, Vanguard Street, Perth Crescent, Melbourne Avenue, Kimberley Street, Salisbury Place, Hobart Crescent, Durban Avenue, Canberra Avenue, Auckland Place, North Elgin Street, North Elgin Place, Tarbolton Drive, Vanguard Way, Halgreen Avenue, Heathcot Avenue, Montrose Street, Gran Street')
LINN = names('Livingstone Street, Kirkwood Avenue, Attlee Avenue, Bevin Avenue, Dalton Avenue, Whitworth Drive, Allerdyce Road, Allerdyce Court, Greenwood Quadrant, Morrison Quadrant, Strauss Avenue, Westwood Quadrant, Wood Quadrant, Symington Drive, Bannerman Place, Crowther Place')
BROWN = names('Gilmour Avenue, Gavins Road, Smith Crescent, Stewart Drive, Fisher Crescent, Irving Quadrant, Barr Crescent, Southend Road, Boyle Street, Braes Avenue, Hume Street, Union Street, Alisa Road, Old Dalnottar Road, Station Road')
NEWB = names('Morar Avenue, Morar Drive, Morar Crescent, Morar Place, Morar Court, Morar Road, Oceanfield, Mallard Road, Kestrel Court, Heron Court, Braemar View, Strathdee Avenue, Old Mill Road, Milton Mains Road, Linden Drive, Lady Anne Crescent, Perch Drive, Craigton Crescent, Dalnottar Hill Road, Mount Pleasant Drive, Thistle Neuk, Portpatrick Road, Roman Crescent, Saltings, Bradan Avenue, Reelick Avenue')
BUFF = names('Western Isles Road, Bute Crescent, Bute Drive, Bute Place, Lewis Crescent, Oronsay Crescent, Oronsay Gardens, Islay Drive, Harris Road, Barra Road, Eriskay Drive, Bernera Place, Arran Place, Colonsay Drive, Jura Drive, Skye Drive, Tiree Place, Mull Place, Gigha Quadrant, Iona Crescent, Glen Road, Fairways View, Uist Place, Coll Place, Staffa Road, Benbecula Road')
REDB = names('Roberts Street, Beardmore Place, Beardmore Street, Canal Terrace, Caledonia Street, Agamemnon Street, Shaftesbury Street, Adelaide Road, Jellicoe Street, Ossian Way, Benbow Road, St Stephens Court, Aurora Avenue, Littleholm Place, Admiralty Grove, Freelands Road, Admiralty Gardens, Jane Rae Gardens, Cunard Street, Andrew Drive, Andrew Court, Tern Place, Osprey Drive, Yoker Wharf, Cooperage Court, Hawick Court, Kelso Place')
BUNG60 = names('Cleddans Crescent, Cleddans Road, Etive Court, Orchy Court, Ailsa Drive, Braidfield Road, Braidfield Grove, Stark Avenue, Overtoun Court, Queen Mary Avenue, Queen Mary Crescent')
JAN = names('Janetta Street, Boquhanran Road, Risk Street, Windsor Crescent, Drumry Road, Melfort Avenue, Melfort Gardens, Park Road, Stevenson Street, Brook Street, Gladstone Street, Clark Street, Swindon Street, Albert Road, Stewart Street, Radnor Street')
STEEL = names('Overtoun Road, Mckenzie Avenue')
MCG = names('Mcghee Street, East Thomson Street, Gentle Row, Whitehill Road')
STONE = names('Dumbarton Road, Glasgow Road, Whitecrook Street, Barns Street, Kilbowie Road, Cunard Street, Alexander Street, Hume Street, Miller Street, Hamilton Terrace, Bannerman Street, Second Avenue, Belmont Street, Montrose Street, Stanford Street, Burns Street, Trafalgar Street, Nairn Street, Dunn Street, Swindon Street, Regent Street, Duntocher Road, Hill Street, Brown Street, South Bank Street')
def lin(c, k=.92): return tuple(float(min(.62, k * ((v / 255 + .055) / 1.055) ** 2.4)) for v in c)
def roofcol(i):
    v = AIRC.get(i)
    if not v or sum(v[:3]) < 60: return None
    r, g, b = v[:3]; m = (r + g + b) / 3
    if g > r * 1.06 and g > b * 1.1: return None                                # a tree over it
    k = .92 if m > 90 else .92 * (90 / m) ** .8; return lin((r, g, b), k)
def summ(o):
    """storeys, flat?, ridge along the longer side?, eaves, rise, hip"""
    if 'along' not in o or o['med'] < 1.7: return None
    a, b = o['along'], o['across']; al = a[0] <= b[0] + .04 or o['L'] > 1.6 * o['W']; t = a if al else b; rise = t[2] - t[1]; fl = (o['flat'] <= t[0] + .10 and rise < 1.0) or rise < .5; e = o['med'] if fl else t[1]; return dict(st=storeys(e), flat=bool(fl), al=bool(al), e=float(e), rise=float(rise), hip=float(t[4]), med=o['med'], p90=o['p90'])
def storeys(e): return 1 if e < 4.3 else 2 if e < 7.4 else 3 if e < 10.3 else 4 if e < 13.9 else int(round((e - .4) / 2.75))
def info(i, tg, p, n, L, Wd, a):
    """i the map's id, p the footprint, n the street it stands on, L W a in metres"""
    o = RC.get(i) or RCN.recon(p) or {}; q = summ(o); c = p.centroid; bt = tg.get('building', 'yes'); lu = landuse(p); nm = tg.get('name', ''); q = dict(q) if q else None; res = bt in ('house', 'semidetached_house', 'detached', 'residential', 'terrace', 'bungalow', 'apartments')
    if q is None: q = dict(st=1 if a < 45 else 4 if bt == 'apartments' else 2, flat=False, al=True, e=2.6 if a < 45 else 11.2 if bt == 'apartments' else 5.2, rise=2.0, hip=0., new=1)
    if tg.get('building:levels', '').isdigit() and q.get('new'): q['st'] = int(tg['building:levels']); q['e'] = q['st'] * 2.75 + .3
    st = q['st']; k = None; q['name'] = nm
    if bt == 'storage_tank': k = 'ctank'
    elif bt == 'roof' or tg.get('building') == 'service' and a < 40: k = 'croof' if bt == 'roof' else 'shed'
    elif a < 13 or min(L, Wd) < 2.6: k = 'shed'
    elif bt in ('garage', 'garages') or a < 42 and st == 1: k = 'clock' if a > 60 and L / Wd > 2.4 else 'shed'
    elif bt == 'church' or tg.get('amenity') == 'place_of_worship': k = 'cchurch'
    elif st >= 9: k = 'ctower'
    elif lu in ('school', 'college', 'hospital', 'kindergarten') or bt in ('school', 'college', 'kindergarten', 'hospital', 'sports_centre', 'civic', 'train_station', 'pavilion') or tg.get('amenity') in ('community_centre', 'library', 'townhall', 'police', 'social_facility', 'nursing_home', 'doctors'): k = 'cblock'; q['use'] = 'civic'
    elif (lu == 'industrial' and not res) or bt in ('industrial', 'warehouse', 'manufacture'): k = 'cwork'; q['use'] = 'work'
    elif (lu in ('retail', 'commercial') and not res) or bt in ('retail', 'commercial') or tg.get('shop'): k = 'cretail' if (a > 700 or st == 1 or tg.get('shop')) and st <= 3 and n not in () else 'cblock'; q['use'] = 'shop' if k == 'cretail' else 'office'
    if k is None and a > 500 and not res and (Wd > 17 or o.get('fill', 1) < .6): k = 'cblock'; q['use'] = 'civic' if a > 900 else 'flats'
    if k is None:
        old = n in STONE and c.y > 700; rc = roofcol(i) or (.1, .1, .1); dark = max(rc) < .115 and rc[0] < rc[2] * 1.5
        if st >= 3: k = 'ctene' if old and dark and Wd > 9.5 and not q['flat'] and bt != 'apartments' else 'cflat' if (n in POST or n in LINN or Wd < 9.6) else 'cmod'
        elif st == 2: k = 'csteel' if n in STEEL else 'cpark' if n in PARK else 'cbrown' if n in BROWN else 'cpost' if n in POST or n in LINN else 'cnewb' if n in NEWB else 'cbuff' if n in BUFF else 'cred' if n in REDB else 'cmcg' if n in MCG else 'cvilla' if n in JAN or n in BUNG60 else 'cstone' if old and dark and q['rise'] > 2.2 else 'cpark' if q['rise'] > 2.3 else 'cpost' if L / Wd > 1.8 else 'cnewb'
        else: k = 'cjan' if n in JAN or n in STONE and q['rise'] > 2.2 else 'cbung'
    return k, q, roofcol(i)
if __name__ == '__main__':
    from collections import Counter
    print(len(RC), Counter(o['tag'].get('building') for o in RC.values()).most_common(5))
