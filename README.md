# Duntocher: The Night Before Christmas

A 3D cartoon open-world game set in a snowy Duntocher, Hardgate and Faifley, Clydebank, at dusk on Christmas Eve. It runs in the browser on phones and computers.

**Play it:** https://gallpaul8892.github.io/duntocher-christmas/

Walk the streets, go inside the Village Tavern, the Duntiglennan, the Goldenhill Bar and St Mary's, sing the karaoke, sledge down Duntiglennan Fields, and find the twelve presents that fell off Santa's sleigh. Santa flies over once a minute.

Head east past the roundabout for Hardgate Cross and Faifley: the shops, Hardgate Hall, Faifley Parish Church, St Joseph's, the Faifley Family arch, the skate park, the golf course, and the cup and ring stone up in Auchnacraig Park.

Every house is open too. Behind the front doors are five interiors: a cosy front room, a family living room, a big kitchen, a wee stone cottage and a grand parlour. In some houses everybody's asleep and Santa comes down the chimney while you watch. He only comes to each house once.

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

## Changing the game

`index.html` is the whole game. It is put together from the files in `src/`, so edit those and then run:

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
| `src/09-game.js` | Player, quests, sound, map, controls, Santa's chimney visits |

To try it locally, run `python3 -m http.server` in this folder and open http://localhost:8000. It needs an internet connection, because three.js and the fonts load from public CDNs.

## Credits

Streets, and the building outlines in Hardgate and Faifley, are based on [OpenStreetMap](https://www.openstreetmap.org/copyright) data, © OpenStreetMap contributors, available under the Open Database Licence. Ground heights in Hardgate and Faifley come from the Copernicus DEM, through [Open-Meteo](https://open-meteo.com). Built with [three.js](https://threejs.org). The people and events in the game are made up, and so is everything inside the houses and pubs. The game isn't connected with any business or venue named in it.
