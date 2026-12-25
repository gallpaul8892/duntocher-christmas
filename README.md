# Duntocher: The Night Before Christmas

A 3D cartoon open-world game set in a snowy Duntocher, Clydebank, at dusk on Christmas Eve. It runs in the browser on phones and computers.

**Play it:** https://gallpaul8892.github.io/duntocher-christmas/

Walk the streets, go inside the Village Tavern, the Duntiglennan and St Mary's, sledge down Duntiglennan Fields, and find the twelve presents that fell off Santa's sleigh. Santa flies over once a minute.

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
| `src/04-ground.js` | Street plan, hills and collisions |
| `src/05-build.js` | Houses, cars, snowmen, walls |
| `src/06-places.js` | Pubs, churches, bridge, fort, farm, tree |
| `src/07-dress.js` | Street lamps, trees, falling snow |
| `src/08-folk.js` | People, traffic, Santa, building interiors |
| `src/08b-homes.js` | The five house interiors |
| `src/09-game.js` | Player, quests, sound, map, controls, Santa's chimney visits |

To try it locally, run `python3 -m http.server` in this folder and open http://localhost:8000. It needs an internet connection, because three.js and the fonts load from public CDNs.

## Credits

Streets are based on [OpenStreetMap](https://www.openstreetmap.org/copyright) data, © OpenStreetMap contributors. Built with [three.js](https://threejs.org). The people, shops and events in the game are made up, and so is everything inside the houses.
