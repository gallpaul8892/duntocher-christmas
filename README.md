# Bankies World

A 3D open-world game of Clydebank, street by street. It started as Duntocher on the night before Christmas and is growing to cover the whole town. It runs in the browser on phones and computers.

**Play it:** https://gallpaul8892.github.io/duntocher-christmas/

Walk the streets, go inside the Village Tavern, the Duntiglennan, the Goldenhill Bar and St Mary's, sing the karaoke, sledge down Duntiglennan Fields, and find the twelve presents that fell off Santa's sleigh. Santa flies over once a minute.

Head east past the roundabout for Hardgate Cross and Faifley: the shops, Hardgate Hall, Faifley Parish Church, St Joseph's, the Faifley Family arch, the skate park, the golf course, and the cup and ring stone up in Auchnacraig Park.

Every house is open too. Behind the front doors are five interiors: a cosy front room, a family living room, a big kitchen, a wee stone cottage and a grand parlour. In some houses everybody's asleep and Santa comes down the chimney while you watch. He only comes to each house once.

## Photo-real town

The game opens in the photo-real town: Duntocher, Hardgate, Faifley, Parkhall, Radnor Park, Kilbowie, the town centre and Queens Quay, Dalmuir, Mountblow, Drumry, Linnvale, Whitecrook, the edge of Yoker with the new Renfrew Bridge, and Old Kilpatrick under the Erskine Bridge. The Town Hall, the shopping centre, the retail parks, the bars and more than 170 shop fronts were drawn from looking at photographs of them, and so were the house styles along the main roads. It is daytime all year, and from 1 December to Boxing Day you can also pick **Snowy night** in Settings, a Christmas Eve lit by the street lamps, windows and fairy lights. **Photo-real town: Off** goes back to the original cartoon village, where it is always Christmas Eve. Walk anywhere inside that area, or use fast travel and the map to jump between places.

It loads as you walk. The first streets are about 15 to 20 MB and more follows as you go, so Wi-Fi is best. 

It is a realistic 3D model, not a set of photographs. Streets, building outlines, paths and woods come from OpenStreetMap, and the hills, roof heights and trees from the Scottish Government's laser survey (Open Government Licence). House types, shops, pubs and churches were laid out by eye from street photos. The stone, render, slate, tarmac, grass, leaves, snow and skies are scans or photographs of the real materials. The sunlight, moonlight, and the light of every lamp and window were worked out in advance. Gardens, cars, curtains and who has their lights up are made up, some shop signs are simplified, and backs and side walls that the photos don't show are filled in. Buildings south of the main road are scenery.

## Traffic

Cars, vans, taxis and buses drive the photo-real streets: busy in the **Day** look and quiet on the **Snowy night**. They keep left, give way, stop at the lights and at bus stops, and wait for you. Settings has Normal, Light and None.

## Reporting a problem

Tap the flag at the top of the screen (or **Report a problem** in Settings). It keeps a picture of what you're looking at, with the exact spot, the look and the game version. Circle what's wrong, say what kind of problem it is, and save it. Your reports stay on your own device until you copy them or send one to this repository's Issues page, which is public.

## Controls

| | Phone | Computer |
|---|---|---|
| Walk | Left thumb | W A S D |
| Run | Run button, tap on and off | Hold Shift, or R to keep running |
| Look | Right thumb | Mouse |
| Jump | Arrow button | Space |
| Snowball | Snowball button | F |
| Talk, go in | Yellow button | E |
| Fast travel | Signpost button | T |
| Map | Map button | M |
| Zoom the map | Pinch, double tap or the + and − buttons | Mouse wheel, or + and − |

## Changing the game

`index.html` is the whole game apart from the photo-real town, whose pictures and models are in `real/`. It is put together from the files in `src/`, so edit those and then run:

```sh
./build.sh
```

| File | What's in it |
|---|---|
| `src/01-page.html` | Page, styles and on-screen buttons |
| `src/02-core.js` | Helpers, geometry builder, painted textures |
| `src/03-look.js` | Lighting, sky, fog, bloom and ink lines |
| `src/03b-east.js` | Survey data for Hardgate and Faifley |
| `src/04-ground.js` | Street plan, hills and collisions |
| `src/05-build.js` | Houses, cars, snowmen, walls |
| `src/06-places.js` | Pubs, churches, bridge, fort, farm, tree |
| `src/06b-east.js` | The Goldenhill Bar, and everything else in Hardgate and Faifley |
| `src/07-dress.js` | Street lamps, trees, falling snow |
| `src/08-folk.js` | People, traffic, Santa, building interiors |
| `src/08b-homes.js` | The five house interiors |
| `src/08c-real.js` | The photo-real town: loading, drawing, walking and limits. Made by `src/town/mkreal.py` from `src/town/realtown.js`, so edit those |
| `src/09-game.js` | Player, quests, sound, map, controls, Santa's chimney visits |

The files in `real/` are made by the Python in `src/town/` and `src/real/`. The town is cut into tiles of about 135 m: `real/t_I_J_n.bin` is one tile by night and `t_I_J_d.bin` the same tile by day.

| Folder or file | What it does |
|---|---|
| `src/town/gen/base.py`, `hgt.py`, `plots.py`, `bld.py` | Read the map data: streets, ground heights, gardens, what kind of building each one is |
| `src/town/gen/homes.py`, `flats.py`, `special.py` | Houses, flats, and the shops, pubs, schools and churches |
| `src/town/gen/ground.py`, `spground.py`, `tile.py` | Roads, kerbs, car parks, hedges, fences, cars, Christmas lights |
| `src/town/gen/kit.py`, `kart.py`, `carshape.py`, `treekit.py`, `signs.py` | Windows, doors, cars, lamps, trees, shop signs |
| `src/town/gen/bake2.py`, `far.py`, `remask.py` | Work out the light, the snow and wheel ruts, and the view into the distance |
| `src/town/gen/all.sh night` or `day` | Does it all. Add `fast` for a rough preview |
| `src/real/` | The first street, Dumbarton Road, and `tex.py`, which prepares the scanned surfaces |

They need `numpy`, `scipy`, `shapely`, `triangle`, `embreex`, `opencv-python`, `cairocffi` and `Pillow`, and expect the folder layout they were written in, so paths at the top of `base.py` need changing first. `tex.py` also needs the original 2K scans in a folder named by the `RAW` setting.

To try it locally, run `python3 -m http.server` in this folder and open http://localhost:8000. It needs an internet connection, because three.js and the fonts load from public CDNs.

## Credits

Streets, and the building outlines in Hardgate and Faifley, are based on [OpenStreetMap](https://www.openstreetmap.org/copyright) data, © OpenStreetMap contributors, available under the Open Database Licence. Ground heights in Hardgate and Faifley come from the Copernicus DEM, through [Open-Meteo](https://open-meteo.com), and in the photo-real town from [EU-DEM](https://www.eea.europa.eu/), produced using Copernicus data and information funded by the European Union, through [OpenTopoData](https://www.opentopodata.org). Surfaces, bark and sky in the photo-real town are from [Poly Haven](https://polyhaven.com) and leaves, grass and roads also from [ambientCG](https://ambientcg.com), all released as CC0. Built with [three.js](https://threejs.org). The people and events in the game are made up, and so is everything inside the houses and pubs. The game isn't connected with any business or venue named in it.
