# Town build design (photo-real mode over all of Duntocher north of the main road, Hardgate, Faifley)
- Tiles 96x96 units, origin X0=-672 Z0=-768, 24x10. Two looks (day / snowy night), one file per tile+look: town/out/t_I_J_{d,n}.bin (geometry + webp light maps inside).
- Global steps (cached in town/tmp): base.py (osm, dem, ROAD/PAVE polygons, buildings+class, height raster), plots.py (gardens), kit.py (instanced models: windows, doors, cars, lamps, bins, fences, hedges...), houses.py, tile.py (geometry stage A -> occluders on disk; stage B bake), far.py (whole-town low detail, always loaded).
- Runtime src/08d-town.js replaces the strip-only 08c-real.js: streams tiles round the player, pools instances, LODs with dithered fades, impostor trees made at load.
- Instance lighting = baked L1 SH per instance (3 vec4), walls = light map atlas per tile, ground = 1024 light map per tile. y = (elev-57.5)*.7114.
- Old strip (real/src/street.py etc.) buildings are re-emitted into the tiles; height field equals strip land() inside its corridor.
- References: ../REFS.md.  Critic: one fresh subagent only, after first full version. Snowy cars + Christmas lights required.
## State / how to run (gen/)
- base.py bld.py hgt.py plots.py homes.py flats.py special.py(tile specials) tile.py+ground.py = stage A: `python3 genall.py night|day` -> tmp/g_I_J_{n,d}.pkl (~2.5 min, 189 tiles)
- strip.py makes strip_{d,n}.pkl from the old street. kart.py/carshape.py/kit.py -> out/kit.webp, kit.bin; treekit.py (MODE) -> out/trees_{n,d}.bin, leaf_{n,d}.webp
- bake2.py = stage B: `python3 bakeall.py night|day [fast] [I,J ...]` -> out/t_I_J_{n,d}.bin + tmp/far_I_J_*.pkl ; then far.py -> out/far_{n,d}.bin (far mesh, trees list, terrain picture). `fast` for previews (7 s/tile), full ~30 s/tile.
- instance record 64 bytes: f32 x,y,z,shear, ux,uz,w,h; u8 A rgb(sqrt)+a; u8 B rgb+b; i16x12 SH/3 (r: xyz c, g: xyz c, b: xyz c). windows: a=cell, b=pal<<4|level (night). day: b = sun visibility.
- Images inside tiles are stored bottom row first is NOT done: row 0 = min z / v=0, use flipY=false.
- Old runtime kept at town/old-08c-real.js
- signs.py -> out/sheet.webp (old street sheet in the top 1280 rows, new signs/interiors/street plates below; HH 2560) + tmp/signs.json. special.py = landmark buildings (SPEC table, s_* functions). spground.py (exec'd by ground.py) = car parks, bus stops, plates, zebra, goals, play parks, roundabout tree, lamp motifs, garage + petrol forecourts.
- v.sh COLS WIDTH 'name x z yaw pitch dist'... -> contact sheet /tmp/s.jpg ; spot.py 'Street,frac' gives x z yaw. yaw: 0 north, 3.14 south, -1.57 east, 1.57 west.
## Status 27 Dec 19:30
- gen/all.sh night|day [fast] runs geometry+light+far for everything (fast 9 min, full est ~60 min per look); progress in tmp/{gen,bake,far}_{n,d}.log, tmp/all.log
- walk.py x z yaw speed frames dt W H = consecutive frames + flicker heat map. vs.sh = street views by name.
- Critic subagent launched 19:30 on /tmp/crit frames. Then: second pass, full bake (no 'fast'), release.
- Fast travel + map work in photo mode (REAL.places / REAL.hop); Santa flyby works at night (flyStep in REAL.step).
## Second pass list (from the critic, 27 Dec 19:40) - tick when done
[ ] cars: white outline (alpha remap: glass/lights .25, paint 1), underbody box, tyre shoulder, no frost on plates/lights
[ ] jitter samples inside each texel (sun + lamps) for smooth shadow edges; density up; branches out of lamp bake
[ ] ruts stronger; lamps .62, windows x1.6, emit x1.8, bulbs pts x1.5 ; lamp column spec .19
[ ] c30 gablets: cut eave+gutter, soffits under gable overhangs (roof())
[ ] trees: smaller leaf cards; hedge leaves smaller, 3 tints ; craigielea roof TRD darker
[ ] Faifley church forecourt, shop forecourts paved ; gates at paths
[ ] pave2 (blacktop) outside old street, road chips finer + patches, covers/gullies ; dropped kerb .10 by day ; mono fade
[ ] glass: wobble .015, env blur ; pub reveals ; lean() door+window ; gable windows ; turn = juliet always ; brick macro
[ ] rail snow thinner, caps threshold ; day boards/posters not Christmas ; no xmas trees by day ; pipes to ground ; dish vs window
[ ] hills/skyline + pylons + middle distance
NOTE view.sh deletes files with the same prefix: use a new prefix per call.
# CLYDEBANK EXTENSION (29 Dec 2026) - read this first after any break
- User asked: whole of Clydebank, accurate (streets, widths, heights, styles, bus stops, landmarks), traffic (busy by day, quiet at night, high-quality cars), bug reporting system, more cars at the garage. RELEASE EACH TOWN AS IT'S READY (order promised: Parkhall+Radnor Park, Kilbowie+town centre, Dalmuir+Mountblow, Drumry+Linnvale, Whitecrook, Old Kilpatrick). "Carry on" resumes in place (done, live).
- Data in /home/claude/game: osm/cb/osm.json (current OSM, [t,id,tags,geom lat/lon]), cb/lidar.npz (Scottish LiDAR phase 5/6: nd height above ground .75-unit grid, gd ground 2-unit grid, hi hills 24-unit grid origin -3600,-3000), cb/lid.py (samplers nd_at, gd_at in metres), cb/recon.pkl (per building eaves/ridge/hip fits, recon.py), cb/roofs.json (roof colour by osm id from aerial), cb/air.webp (aerial 1 px/unit, origin x=-672-21*96, z=-768), cb/tiles.json (new tiles, old tiles, region polygon).
- y = (metres-57.5)*.7114. Old town keeps its old heights; blend to lidar at the join.
- gen/cbmap.py feeds base.py (D += cbmap.ways). ROADS have new/br/tun flags. Two-level crossings: ground raster = lower level at bridges (deck geometry + walkable deck polygon above), tunnels = low floor polygon under the ground.
- Backup of generator before this: /tmp/bak4_gen, caches in town/tmp_old.
