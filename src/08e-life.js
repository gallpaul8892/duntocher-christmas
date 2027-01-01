// ============================================================ the story, carried into the photo-real town
// People, presents, places, the dog and the way indoors all exist once. When the photo-real town is on they move to where they belong in it
// (town.json, worked out from the finished tiles), and move back when it's switched off.
const LIFE = { on: false, places: [], stage: null };
{
  const KEYS = { 'Pip the elf': ['pip'], Moira: ['cocoa', null], 'Big Tam': ['tablet'], 'Wee Jamie': ['jamie'], Davie: ['davie'], Isla: ['isla'], 'Mr Murray': ['murray'], Eilidh: ['eilidh'], Rab: ['rab'], Skye: ['skye', 'skye2'], Finn: ['finn'], Callum: ['callum'], 'Mrs Docherty': ['docherty'], Senga: ['senga'], Archie: ['archie', 'archie2'], 'Big Rab': ['bigrab'], Jeanette: ['jeanette'], Betty: ['betty'], Gordon: ['gordon'], 'Father Pat': ['pat'], 'Professor Laird': ['laird'], 'Carol singer': ['carol0', 'carol1', 'carol2', 'carol3', 'carol4', 'choir0', 'choir1', 'choir2', 'choir3'] };
  const STREETS = ['Dumbarton Road', 'Glasgow Road', 'Dumbarton Road', 'Chapel Road', 'Beeches Road', 'Faifley Road', 'Kilbowie Road', 'Duntiglennan Road', 'Craigielea Road', 'Faifley Road', 'Dumbarton Road', 'Roman Road', 'Breval Crescent', 'Beeches Avenue', 'Cochno Road', 'Glasgow Road', 'Faifley Road', 'Abbeylands Road', 'Lennox Drive', 'Swallow Road', 'Langfaulds Crescent', 'Watchmeal Crescent', 'Craigs Avenue', 'Farm Road'];
  const LABEL = { dunti: 'Go into the Dunti', tavern: 'Go into the Tavern', glenhead: 'Go into the Glenhead', goldenhill: 'Go into the Goldenhill', church: 'Go into St Mary’s', trinity: 'Go into the church', kirk: 'Go into the church', joseph: 'Go into St Joseph’s', club: 'Go into the club' };
  let T = null, doors = null, own = null, shadeM = null; const cell = (x, z) => Math.floor(x / 8) * 8192 + Math.floor(z / 8);
  LIFE.doorOf = {}; LIFE.homes = [];
  function build() {
    if (T === REAL.town) return; T = REAL.town; doors = new Map(); LIFE.homes = []; const D = T.doors; for (let i = 0; i < D.length; i += 4) { const x = D[i] / 10, z = D[i + 1] / 10, k = D[i + 3], id = k ? T.rooms[k - 1] : null, d = { x, z, ry: D[i + 2] / 100, id, key: `t${Math.round(x)},${Math.round(z)}` }; if (id) LIFE.doorOf[id] ??= d; else LIFE.homes.push(d); const c = cell(x, z); (doors.get(c) || doors.set(c, []).get(c)).push(d); }
    for (const d of LIFE.homes) d.pick = hash2(Math.round(d.x * 3) + 11, Math.round(d.z * 3) - 5);
  }
  LIFE.roomFor = id => !ROOM.off && rooms['r' + id] ? 'r' + id : rooms[id] ? id : null;                          // which of the public rooms are ready to walk into
  LIFE.homeRoom = d => LIFE.realN && !ROOM.off ? 'real' + Math.floor(d.pick * LIFE.realN) : 'home' + Math.floor(d.pick * LIFE.homeN); LIFE.homeN = 5;
  // ---- each person carries their own share of the light, because the nearest lamp to you isn't always the nearest lamp to them
  function tint(P) { if (P.tint) return; P.tint = new THREE.Vector3(1, 1, 1); const m = dress(new THREE.MeshToonMaterial({ vertexColors: true }), 'solid', { uTint: { value: P.tint } }); let c; P.grp.traverse(o => { if (o.material === M.solid) o.material = m; else if (o.material === M.cloth) { if (!c) { c = dress(new THREE.MeshLambertMaterial({ vertexColors: true }), 'solid', { uTint: { value: P.tint } }); c.customProgramCacheKey = M.cloth.customProgramCacheKey; } o.material = c; } }); }
  function light(P, x, z, k) {
    const l = REAL.lightAt(x, z), t = P.tint; if (!t || l === null) return; if (typeof l === 'number') { const v = (.45 + .75 * l) / (.45 + .75 * (REAL.lit ?? 1)); t.lerp(v3.set(v, v, v), k); return; }
    const m = REAL.me || l, f = (a, i) => a.e[i] * 1.15 + [.030, .042, .07][i] * 1.4; t.lerp(v3.set(...[0, 1, 2].map(i => clamp(f(l, i) / f(m, i), .12, 9))), k);
  }
  const shade = p => { shadeM ??= new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.MultiplyBlending, premultipliedAlpha: true, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -6, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying vec2 v; void main(){ float r=length(v-.5)*2.; float a=smoothstep(1.,.15,r)*.62; gl_FragColor=vec4(vec3(1.-a),1.); }' }); const m = new THREE.Mesh(new THREE.PlaneGeometry(1.15, 1.15).rotateX(-Math.PI / 2), shadeM); m.position.y = .015; m.renderOrder = 2; p.add(m); return m; };
  LIFE.tint = tint; LIFE.shade = shade;
  const extras = () => [bMesh, foot, track, sled.m, ...balls.map(b => b.m)];
  // the mark a boot leaves: a sole and a heel pressed into the snow, darker at the edge that's out of the light
  function bootprint() {
    const c = document.createElement('canvas'), W = 64, H = 128, x = c.getContext('2d'); c.width = W; c.height = H; x.fillStyle = '#fff'; x.fillRect(0, 0, W, H); const sole = (o, col, b) => { x.filter = b ? `blur(${b}px)` : 'none'; x.fillStyle = col; x.beginPath(); x.ellipse(W / 2 + o, 40 + o, 17, 27, 0, 0, TAU); x.fill(); x.beginPath(); x.ellipse(W / 2 + o * .8, 100 + o, 13, 15, 0, 0, TAU); x.fill(); };
    sole(1, '#dfe4ef', 5); sole(-1, '#9fabc6', 2.6); sole(1.6, '#b9c3d8', 2.2); x.filter = 'blur(.8px)'; x.strokeStyle = 'rgba(150,162,190,.5)'; x.lineWidth = 2; for (let i = 0; i < 6; i++) { const y = 20 + i * 8, w = 13 * Math.sqrt(Math.max(0, 1 - ((y - 40) / 27) ** 2)); x.beginPath(); x.moveTo(W / 2 - w, y); x.lineTo(W / 2 + w, y); x.stroke(); } for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(W / 2 - 8, 93 + i * 7); x.lineTo(W / 2 + 8, 93 + i * 7); x.stroke(); }
    const t = new THREE.CanvasTexture(c); t.anisotropy = 8; t.colorSpace = THREE.NoColorSpace; return t;
  }
  // and a tyre's: a groove with a chevron tread, soft at the sides
  function tyreprint() { const c = document.createElement('canvas'), W = 32, H = 256, x = c.getContext('2d'); c.width = W; c.height = H; const g = x.createLinearGradient(0, 0, W, 0); for (const [o, k] of [[0, '#fff'], [.16, '#e4e9f3'], [.3, '#a7b2cb'], [.5, '#97a3c0'], [.7, '#adb8d0'], [.84, '#e4e9f3'], [1, '#fff']]) g.addColorStop(o, k); x.fillStyle = g; x.fillRect(0, 0, W, H); x.strokeStyle = 'rgba(205,213,230,.75)'; x.lineWidth = 3; for (let y = -8; y < H + 16; y += 16) { x.beginPath(); x.moveTo(8, y + 8); x.lineTo(16, y); x.lineTo(24, y + 8); x.stroke(); } const t = new THREE.CanvasTexture(c); t.anisotropy = 8; t.colorSpace = THREE.NoColorSpace; return t; }
  let prints, footG, treads; LIFE.scene = s => { extras().forEach(o => s.add(o)); const out = s !== scene; prints ??= [foot.material, new THREE.MeshBasicMaterial({ map: bootprint(), blending: THREE.MultiplyBlending, premultipliedAlpha: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 })]; footG ??= [foot.geometry, new THREE.PlaneGeometry(.19, .38).rotateX(-Math.PI / 2).rotateY(Math.PI)]; treads ??= [track.material, new THREE.MeshBasicMaterial({ map: tyreprint(), blending: THREE.MultiplyBlending, premultipliedAlpha: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 })]; track.material = treads[+out]; track.visible = out; foot.geometry = footG[+out]; foot.material = prints[+out]; foot.visible = out; sled.m.scale.setScalar(out ? .8 : 1); };
  const limbo = new THREE.Group(); LIFE.out = () => { if (own) for (const o of own.moved) limbo.add(o); LIFE.scene(scene); };            // out of the way before a look is thrown out, so nothing of ours goes with it
  function paths(name, i) { const L = T.walk.filter(w => w[0] === name); if (!L.length) return T.walk[(i * 37) % T.walk.length][1]; return L.sort((a, b) => b[1].length - a[1].length)[i % Math.min(L.length, 4)][1]; }
  LIFE.enter = RS => {
    if (LIFE.on) { for (const o of own.moved) RS.add(o); LIFE.scene(RS); return; } build(); LIFE.on = true; const P = T.pts, keys = Object.fromEntries(Object.entries(KEYS).map(([k, v]) => [k, [...v]])); own = { moved: [], npc: [], door: {} }; let w = 0;
    for (const n of NPC) {
      if (n.room) continue; const g = n.p.grp; own.npc.push([n, { x: n.x, z: n.z, yaw: n.yaw, walk: n.walk, fy: n.fy, away: n.away, sc: g.scale.x, parent: g.parent }]); n.fy = undefined;
      if (n.walk) { const c = paths(STREETS[w % STREETS.length], w), pts = []; for (let i = 0; i < c.length; i += 2) pts.push([c[i], c[i + 1]]); const p = new Path(pts, 3), len = p.len; n.walk = { path: p, off: 0, a0: .5, a1: len - .5, v: n.walk.v * .78, s: len * (.15 + .7 * hash2(w, 7)), dir: w % 2 ? 1 : -1 }; w++; }
      else { const k = keys[n.key]?.shift(), q = k && P[k]; if (!q || n.gone) { n.away = true; g.visible = false; continue; } n.x = q[0]; n.z = q[1]; n.yaw = n.home = q[2]; g.rotation.y = q[2]; }
      g.scale.setScalar(g.scale.x * .8); tint(n.p); n.p.sh ??= shade(g); n.p.sh.visible = true; RS.add(g); own.moved.push(g);
    }
    for (const p of GIFTS) if (p.m && !p.room) { const q = P['g' + p.i]; own['g' + p.i] = [p.wx, p.wy, p.wz]; p.wx = q[0]; p.wz = q[1]; p.wy = REAL.ground(q[0], q[1]) + .72; p.m.position.set(p.wx, p.wy, p.wz); p.m.scale.setScalar(.8); RS.add(p.m); own.moved.push(p.m); }
    { const q = P.dog, d = dog; own.dog = [d.x, d.z, d.yaw]; d.follow = false; Object.assign(d, { x: q[0], z: q[1], yaw: q[2] }); d.grp.scale.setScalar(.8); tint(d); shade(d.grp); RS.add(d.grp); own.moved.push(d.grp); }
    { const q = P.sled; own.sleds ??= [[0, 0, .3], [1.3, .5, 1.1], [-1.1, .7, -.4]].map(([a, b, r]) => { const m = new THREE.Mesh(sled.geo, M.solid); m.position.set(q[0] + a, REAL.ground(q[0] + a, q[1] + b) + .02, q[1] + b); m.rotation.y = r; m.scale.setScalar(.8); return m; }); for (const m of own.sleds) { m.visible = fest; RS.add(m); own.moved.push(m); } }
    const t = LIFE.tree = { x: P.tree?.[0] ?? P.pip[0] - 2, z: P.tree?.[1] ?? P.pip[1] - 2 }; t.y = REAL.ground(t.x, t.z);
    under.forEach((m, i) => { const a = i / 12 * TAU, r = 1.15 + (i % 3) * .22, x = t.x + Math.sin(a) * r, z = t.z + Math.cos(a) * r; m.userData.at ??= m.position.clone(); m.scale.setScalar(.62); m.position.set(x, REAL.ground(x, z) + .02, z); RS.add(m); own.moved.push(m); });
    for (const id in LIFE.doorOf) { own.door[id] = roomDoors[id]; roomDoors[id] = LIFE.doorOf[id]; if (rooms['r' + id]) roomDoors['r' + id] = LIFE.doorOf[id]; }
    for (const p of GIFTS) if (p.m && p.room && !ROOM.off && ROOM.gift?.[p.room]) { const r = rooms['r' + p.room], q = ROOM.gift[p.room]; own['g' + p.i] = [p.wx, p.wy, p.wz]; p.wx = r.x + q[0]; p.wz = r.z + q[2]; p.wy = q[1] + .72; p.m.position.set(p.wx, p.wy, p.wz); p.m.scale.setScalar(.8); r.grp.add(p.m); }
    LIFE.places = REAL.places().map(p => ({ ...p, x: p.real[0], z: p.real[1], r: Math.min(p.r ?? 8, 13) })); LIFE.scene(RS); target = null; placeNow = null;
  };
  LIFE.leave = () => {
    if (!LIFE.on) return; LIFE.on = false; for (const [n, o] of own.npc) { const g = n.p.grp; o.parent.add(g); g.scale.setScalar(o.sc); if (n.p.sh) n.p.sh.visible = false; n.p.tint?.set(1, 1, 1); Object.assign(n, { x: o.x, z: o.z, yaw: o.yaw, walk: o.walk, fy: o.fy, away: o.away }); g.visible = true; }
    for (const p of GIFTS) if (p.m && !p.room) { [p.wx, p.wy, p.wz] = own['g' + p.i]; p.m.position.set(p.wx, p.wy, p.wz); p.m.scale.setScalar(1); outdoors.add(p.m); }
    for (const p of GIFTS) if (p.m && p.room && own['g' + p.i]) { [p.wx, p.wy, p.wz] = own['g' + p.i]; p.m.position.set(p.wx, p.wy, p.wz); p.m.scale.setScalar(1); rooms[p.room].grp.add(p.m); }
    [dog.x, dog.z, dog.yaw] = own.dog; dog.follow = false; dog.grp.scale.setScalar(1); dog.tint?.set(1, 1, 1); outdoors.add(dog.grp); under.forEach(m => { m.position.copy(m.userData.at); m.scale.setScalar(1); outdoors.add(m); });
    for (const id in own.door) if (own.door[id]) roomDoors[id] = own.door[id]; else delete roomDoors[id]; own.sleds.forEach(m => m.removeFromParent()); LIFE.scene(scene); foot.visible = true; outdoors.add(foot, sled.m); target = null; placeNow = null;
  };
  LIFE.near = tryIt => {                                                // doors, and the few things to do outside
    const x = pl.x, z = pl.z; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (const d of doors.get(cell(x + i * 8, z + j * 8)) || []) { if (d.id) { if (LIFE.roomFor(d.id)) tryIt(d.x, d.z, 2.1, LABEL[d.id], () => enter(d.id, null, d)); } else tryIt(d.x, d.z, 1.35, 'Go inside', () => enter(LIFE.homeRoom(d), d)); }
    const s = fest && T.pts.sled; if (s && !pl.sled) tryIt(s[0], s[1], 2.6, 'Grab a sledge', () => mount()); const b = T.pts.bell; if (b) tryIt(b[0], b[1], 1.8, 'Ring the bell', () => ringBell());
  };
  LIFE.bump = o => { for (const n of NPC) if (!n.room && !n.away) { const dx = o.x - n.x, dz = o.z - n.z, d = Math.hypot(dx, dz); if (d < .62 && d > 1e-4) { o.x = n.x + dx / d * .62; o.z = n.z + dz / d * .62; } } };
  let lt = 0; LIFE.light = dt => { lt -= dt; if (lt > 0) return; lt = .12; for (const n of NPC) if (!n.room && !n.away && n.p.grp.visible) light(n.p, n.x, n.z, n.lit ? .3 : (n.lit = 1)); light(dog, dog.x, dog.z, .3); };
}
