// ============================================================ places, presents and the plot
bar(.97, 'Wrapping the presents…'); await tick();
const PLACES = [
  { id: 'dunti', n: 'The Duntiglennan', x: -20, z: 2, r: 12, f: 'Known to everyone as the Dunti. It’s quiz night.', tp: [roomDoors.dunti.x + 1, roomDoors.dunti.z + 2.2, 3.4], room: 1 },
  { id: 'tavern', n: 'The Village Tavern', x: -86, z: 20, r: 13, f: 'The sandstone pub on the corner of Morrison Street. Live music tonight.', tp: [roomDoors.tavern.x + .6, roomDoors.tavern.z + 2.2, 3.4], room: 1 },
  { id: 'stmarys', n: 'St Mary’s Church', x: -12, z: -91, r: 19, f: 'There’s been a church here since 1841. This one opened in 1954.', tp: [-28.500, -85.500, 1.89], room: 1 },
  { id: 'tree', n: 'The Village Tree', x: TREE.x, z: TREE.z, r: 13, f: 'Hot chocolate on the left, tablet on the right.', tp: [9, 8, .56] },
  { id: 'west', n: 'Duntocher West Church', x: -101, z: 46, r: 13, f: 'Built in 1822, the oldest kirk in the village.', tp: [-106, 34, .1] },
  { id: 'glenhead', n: 'Glenhead Park', x: 39, z: -150, r: 24, f: 'Home of Duntocher Hibernian from 1929.', tp: [41, -136, 3.1] },
  { id: 'bridge', n: 'The Roman Bridge', x: BRIDGE.x, z: BRIDGE.z, r: 9, f: 'The Antonine Wall crossed the burn here. The bridge itself dates from the 1700s.', tp: [212, -78, .5] },
  { id: 'trinity', n: 'Duntocher Trinity Church', x: 236, z: -12, r: 13, f: 'The first church in Scotland rebuilt after the Blitz.', tp: [224, -10, 1.7] },
  { id: 'memorial', n: 'The War Memorial', x: 230, z: -45, r: 6, f: 'Put up in 1951, beside the site of the Roman bathhouse.', tp: [225, -49, .8] },
  { id: 'fort', n: 'Golden Hill', x: 318, z: 6, r: 14, f: 'A Roman fort stood up here, on the edge of the empire.', tp: [308, -6, .8] },
  { id: 'play', n: 'The Roman Playpark', x: 286, z: -58, r: 11, f: 'Centurions under 12 only.', tp: [277, -50, 2.4] },
  { id: 'fields', n: 'Duntiglennan Fields', x: -174, z: -481, r: 46, f: 'Highland cows, a long view, and the best sledging in Duntocher.', tp: [-97, -443, -1.95] },
  { id: 'goldenhill', n: 'The Goldenhill Bar', x: LE.goldenhill[0], z: LE.goldenhill[1], r: 14, f: 'Cream walls, a long black sign, and karaoke in the function suite.', tp: [roomDoors.goldenhill.x - .5, roomDoors.goldenhill.z + 1.8, 2.8], room: 1 },
  { id: 'cross', n: 'Hardgate Cross', x: 655, z: -52, r: 26, f: 'A crossroads since the monks came through in the 1200s. Now it’s the shops.', tp: [640, -46, 1.9] },
  { id: 'hall', n: 'Hardgate Hall', x: LE.hall[0], z: LE.hall[1], r: 15, f: 'Opened as the Free Church in 1845. Look for the turrets.', tp: [LE.hall[0] - 1, LE.hall[1] + 15.5, 3.1] },
  { id: 'kirk', n: 'Faifley Parish Church', x: LE.kirk[0], z: LE.kirk[1] - 8, r: 20, f: 'Known as the White Church, and you can see why.', tp: [LE.kirk[0] - 3, LE.kirk[1] - 22, .1] },
  { id: 'skate', n: 'Faifley Skate Park', x: LE.skate[0], z: LE.skate[1], r: 15, f: 'Two ramps and one very confident snowman.', tp: [LE.skate[0] + 1, LE.skate[1] + 11, 3] },
  { id: 'stone', n: 'The Cup and Ring Stone', x: LE.stone[0], z: LE.stone[1], r: 13, f: 'Carved about 5,000 years ago, up in Auchnacraig Park.', tp: [LE.stone[0] + 2, LE.stone[1] + 10, 3] },
  { id: 'joseph', n: 'St Joseph’s Church', x: LE.joseph[0], z: LE.joseph[1], r: 21, f: 'Swept roofs, tan brick, and the tallest cross in Faifley.', tp: [LE.joseph[0] - 18, LE.joseph[1] + 4, 1.9] },
  { id: 'family', n: 'The Faifley Family', x: LE.statue[0], z: LE.statue[1], r: 14, f: 'A steel family under a steel arch, where Faifley Road begins.', tp: [LE.statue[0] - 2, LE.statue[1] + 10, 2.9] },
  { id: 'golf', n: 'The Golf Course', x: LE.golf[0], z: LE.golf[1], r: 24, f: 'Every ball’s a snowball tonight.', tp: [LE.golf[0] + 4, LE.golf[1] + 24, 3.3] }
];
const COLS = ['#c3263f', '#2566b8', '#1f8a5b', '#e8a92e', '#7a4cc0', '#e8638f'];
const beamUp = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { uTime: U.uTime }, vertexShader: 'varying vec2 v; varying float d; varying float e; void main(){v=uv; vec4 m=modelViewMatrix*vec4(position,1.); d=-m.z; e=abs(normalize(normalMatrix*normal).z); gl_Position=projectionMatrix*m;}', fragmentShader: 'varying vec2 v; varying float d; varying float e; uniform float uTime; void main(){ float a=pow(clamp(1.-v.y,0.,1.),1.7)*(.75+.25*sin(uTime*2.+v.y*14.))*smoothstep(1.5,7.,d)*pow(clamp(e,0.,1.),2.2); gl_FragColor=vec4(vec3(1.,.72,.26)*a*.40,1.); }' });
const GIFTS = [
  { x: -94, z: 29 }, { x: 143, z: -66, h: 'by the burn' }, { x: 322, z: 9 }, { x: 288, z: -51.500 }, { x: 39, z: -150 }, { x: -170, z: -508 }, { x: -101, z: -497 }, { x: -72, z: -62 }, { x: 226, z: 20 },
  { room: 'tavern', x: -5.6, z: 2.2 }, { room: 'church', x: 3.4, z: -11.700, y: .48 }, { quiz: 1 }
];
GIFTS.forEach((p, i) => {
  p.i = i; if (p.quiz) return; const g = new Geo(), c = COLS[i % 6], rb = ['#ffd257', '#ffffff'][i % 2], O = { sn: 0, em: .28 }; g.box(0, -.35, 0, .72, .62, .72, c, O); g.box(0, .2, 0, .8, .18, .8, c, { sn: 0, em: .42 }); g.box(0, -.36, 0, .16, .76, .83, rb, O); g.box(0, -.36, 0, .83, .76, .16, rb, O); for (const s of [-1, 1]) { g.sph(s * .17, .5, 0, .17, .11, .07, rb, O); } g.sph(0, .46, 0, .07, .07, .07, rb, O);
  p.m = new THREE.Group(); p.m.add(mesh(g)); const rm = p.room && rooms[p.room]; p.wx = rm ? rm.x + p.x : p.x; p.wz = rm ? rm.z + p.z : p.z; p.wy = (rm ? (p.y || 0) : H(p.x, p.z)) + .85; p.m.position.set(p.wx, p.wy, p.wz); p.m.add(pointsMesh([{ x: 0, y: .1, z: 0, c: '#ffe08a', s: 3.6, halo: 1 }], { gain: .32, soft: 1, max: 300, pull: 2 }));
  if (!rm) { const b = new THREE.Mesh(new THREE.CylinderGeometry(.5, .75, 26, 14, 1, true), beamUp); b.position.y = 12; b.renderOrder = 7; p.m.add(b); } (rm ? rm.grp : outdoors).add(p.m); p.m.visible = !S.got.includes(i);
});
const TOTAL = GIFTS.length;
// presents gathered so far sit under the village tree
const under = COLS.concat(COLS).map((c, i) => { const g = new Geo(), a = i / 12 * TAU, s = .55 + (i % 3) * .16; g.box(0, 0, 0, s, s * .8, s, c, { sn: 0, em: .35 }); g.box(0, 0, 0, s * .2, s * .82, s * 1.03, '#ffd257', { sn: 0, em: .45 }); g.box(0, 0, 0, s * 1.03, s * .82, s * .2, '#ffd257', { sn: 0, em: .45 }); const m = mesh(g); m.position.set(TREE.x + Math.sin(a) * 2.6, PADS[4].y, TREE.z + Math.cos(a) * 2.6); m.rotation.y = a * 3; outdoors.add(m); return m; });
const refreshUnder = () => under.forEach((m, i) => m.visible = i < S.got.length); refreshUnder();

// ============================================================ player
const me = person({ coat: COATS[S.coat] || COATS[0], hatc: '#2566b8', scarf: '#ffd257', skin: '#f3c7a4', hair: '#6a4128' }); scene.add(me.grp);
const pl = { x: 8, y: 0, z: 9.5, vx: 0, vz: 0, vy: 0, yaw: -1.9, ground: true, room: null, throwT: 0, sled: null, warm: 0 };
const cam = { yaw: 1.32, pitch: .20, dist: 6.4, d: 6.4, held: false, keep: null, x: 0, y: 0, z: 0, shake: 0 };   // yaw = direction from player back to camera
function recolour() { const n = person({ coat: COATS[S.coat], hatc: S.coat === 1 ? '#c3263f' : '#2566b8', scarf: S.coat === 3 ? '#c3263f' : '#ffd257', skin: '#f3c7a4', hair: '#6a4128' }); for (const k of ['body', 'head', 'aL', 'aR', 'lL', 'lR']) me[k].geometry = n[k].geometry; }
if (S.coat) recolour();
const sled = (() => { const g = new Geo(), O = { sn: 0, L: L.wood }; for (const s of [-1, 1]) { g.box(s * .26, .02, 0, .05, .07, 1.4, '#c81e33', N0); g.beam([s * .26, .05, .7], [s * .26, .34, .98], .035, .035, '#c81e33', N0); for (const z of [-.45, .35]) g.box(s * .26, .06, z, .05, .2, .06, '#c81e33', N0); } for (let i = 0; i < 4; i++) g.box(-.24 + i * .16, .26, 0, .13, .05, 1.3, '#d9a05a', O); g.beam([-.26, .34, .98], [.26, .34, .98], .03, .03, '#c81e33', N0); const m = mesh(g); m.visible = false; outdoors.add(m); return { m, geo: m.geometry }; })();
{ const g = tile(0, 0); for (const [x, z, r] of [[-177, -497, .4], [-178.6, -496, .9], [-175.5, -498.5, -.2]]) { const m = new THREE.Mesh(sled.geo, M.solid); m.position.set(x, H(x, z) + .02, z); m.rotation.y = r; m.castShadow = true; outdoors.add(m); } }

const gH = (x, z) => REAL.on && !pl.room ? REAL.ground(x, z) : H(x, z), gS = (x, z) => REAL.on ? [(REAL.ground(x + .8, z, pl.y) - REAL.ground(x - .8, z, pl.y)) / 1.6, (REAL.ground(x, z + .8, pl.y) - REAL.ground(x, z - .8, pl.y)) / 1.6] : slope(x, z);   // whichever town we're standing in
function groundAt(x, z, feet) {
  if (REAL.on && !pl.room) return REAL.ground(x, z, feet);
  let y = pl.room ? 0 : H(x, z); for (const c of near(x, z)) if (!c.npc && c.y1 <= feet + .62 && c.y1 > y && inBox(c, x, z, .12)) y = c.y1; return y;
}
function pushOut(o, rad) { if (!REAL.on) carBlock(o, rad);                                        // slide round anything solid
  if (REAL.on && !pl.room) return REAL.push(o, rad * .8);
  for (let k = 0; k < 2; k++) for (const c of near(o.x, o.z)) {
    if (c.y1 <= o.y + .62 || c.y0 > o.y + 1.65 || c.off) continue;
    if (c.r !== undefined) { const dx = o.x - c.x, dz = o.z - c.z, d = Math.hypot(dx, dz), m = c.r + rad; if (d < m) { const q = d || 1e-4; o.x = c.x + dx / q * m; o.z = c.z + dz / q * m; } continue; }
    const dx = o.x - c.x, dz = o.z - c.z, lx = dx * c.c - dz * c.s, lz = dx * c.s + dz * c.c, ox = c.hw + rad - Math.abs(lx), oz = c.hd + rad - Math.abs(lz); if (ox <= 0 || oz <= 0) continue;
    let nx = lx, nz = lz; const inX = Math.abs(lx) < c.hw, inZ = Math.abs(lz) < c.hd;
    if (!inX && !inZ) { const ex = Math.abs(lx) - c.hw, ez = Math.abs(lz) - c.hd, d = Math.hypot(ex, ez); if (d >= rad) continue; const q = rad / (d || 1e-4); nx = Math.sign(lx) * (c.hw + ex * q); nz = Math.sign(lz) * (c.hd + ez * q); }
    else if (ox < oz) nx = (Math.sign(lx) || 1) * (c.hw + rad); else nz = (Math.sign(lz) || 1) * (c.hd + rad);
    o.x = c.x + nx * c.c + nz * c.s; o.z = c.z - nx * c.s + nz * c.c;
  }
}

// ============================================================ sound: everything is synthesised
const AU = { ctx: null, mode: 'out' };
const NOTE = n => { const m = /^([A-G])([#b]?)(\d)$/.exec(n), k = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[m[1]] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0); return 440 * 2 ** ((k - 9 + (m[3] - 4) * 12) / 12); };
const tune = s => s.trim().split(/\s+/).map(q => { const [n, d] = q.split(':'); return [n === '-' ? 0 : NOTE(n), +d]; });
const TUNES = {                                                   // all long out of copyright
  silent: { bpm: 84, n: tune('G4:1.5 A4:.5 G4:1 E4:3 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 B4:3 C5:2 C5:1 G4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 F5:1.5 D5:.5 B4:1 C5:3 E5:3 C5:1.5 G4:.5 E4:1 G4:1.5 F4:.5 D4:1 C4:5 -:4') },
  manger: { bpm: 80, n: tune('C5:1 C5:1.5 Bb4:.5 A4:1 A4:1.5 G4:.5 F4:1 F4:1 E4:1 D4:1 C4:2 C4:1 C4:1.5 D4:.5 C4:1 C4:1 G4:1 E4:1 D4:1 C4:1 F4:1 A4:2 C5:1 C5:1.5 Bb4:.5 A4:1 A4:1.5 G4:.5 F4:1 F4:1 E4:1 D4:1 C4:2 C4:1 Bb4:1.5 A4:.5 G4:1 A4:1 G4:1 F4:1 G4:1 D4:1 E4:1 F4:4 -:4') },
  auld: { bpm: 112, n: tune('C4:1 F4:1.5 F4:.5 F4:1 A4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 F4:.5 A4:1 C5:1 D5:3 D5:1 C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 D4:.5 D4:1 C4:1 F4:3 D5:1 C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 D5:1 C5:1.5 A4:.5 A4:1 C5:1 D5:3 D5:1 C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 D4:.5 D4:1 C4:1 F4:3 -:3') },
  jingle: { bpm: 176, n: tune('E4:1 E4:1 E4:2 E4:1 E4:1 E4:2 E4:1 G4:1 C4:1.5 D4:.5 E4:4 F4:1 F4:1 F4:1.5 F4:.5 F4:1 E4:1 E4:1 E4:.5 E4:.5 E4:1 D4:1 D4:1 E4:1 D4:2 G4:2 E4:1 E4:1 E4:2 E4:1 E4:1 E4:2 E4:1 G4:1 C4:1.5 D4:.5 E4:4 F4:1 F4:1 F4:1.5 F4:.5 F4:1 E4:1 E4:1 E4:.5 E4:.5 G4:1 G4:1 F4:1 D4:1 C4:4 -:4') },
  faithful: { bpm: 92, n: tune('G4:1 G4:2 D4:1 G4:1 A4:2 D4:2 B4:1 A4:1 B4:1 C5:1 B4:2 A4:1 G4:1 G4:2 F#4:1 E4:1 F#4:1 G4:1 A4:1 B4:1 F#4:2 E4:1.5 D4:.5 D4:4 D5:2 C5:1 B4:1 C5:2 B4:2 A4:1 B4:1 G4:1 A4:1 F#4:1.5 E4:.5 D4:1 G4:1 G4:1 F#4:1 G4:1 A4:1 G4:2 D4:1 B4:1 B4:1 A4:1 B4:1 C5:1 B4:2 A4:1 B4:1 C5:1 B4:1 A4:1 G4:1 F#4:2 G4:1 C5:1 B4:2 A4:1.5 G4:.5 G4:4 -:4') }
};
const SETS = { home0: ['silent', 'manger'], home1: ['jingle'], home2: ['jingle', 'manger'], home3: ['auld', 'silent'], home4: ['manger', 'faithful'], hush: ['silent'], goldenhill: ['jingle', 'auld'], out: ['silent', 'manger'], tavern: ['auld'], dunti: ['jingle'], church: ['faithful', 'silent'] };
function audioOn() {
  if (AU.ctx) { AU.ctx.resume?.(); return; } const C = window.AudioContext || window.webkitAudioContext; if (!C) return; const c = AU.ctx = new C(); AU.out = c.createGain(); AU.out.gain.value = .9; const cp = c.createDynamicsCompressor(); AU.out.connect(cp).connect(c.destination);
  const len = c.sampleRate * 2.6, ir = c.createBuffer(2, len, c.sampleRate); for (let ch = 0; ch < 2; ch++) { const d = ir.getChannelData(ch); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.8); } AU.rev = c.createConvolver(); AU.rev.buffer = ir; const rg = c.createGain(); rg.gain.value = .5; AU.rev.connect(rg).connect(AU.out);
  AU.mus = c.createGain(); AU.mus.gain.value = S.music ? 1 : 0; AU.mus.connect(AU.out); AU.mus.connect(AU.rev); AU.sfx = c.createGain(); AU.sfx.gain.value = S.sfx ? 1 : 0; AU.sfx.connect(AU.out); AU.sfxR = c.createGain(); AU.sfxR.gain.value = 1; AU.sfxR.connect(AU.rev); AU.sfx.connect(AU.sfxR);
  const nb = AU.noise = c.createBuffer(1, c.sampleRate * 3, c.sampleRate), nd = nb.getChannelData(0); for (let i = 0; i < nd.length; i++) nd[i] = Math.random() * 2 - 1;
  const w = c.createBufferSource(); w.buffer = nb; w.loop = true; const f = c.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 420; f.Q.value = .7; AU.wind = c.createGain(); AU.wind.gain.value = .035; const l = c.createOscillator(), lg2 = c.createGain(); l.frequency.value = .11; lg2.gain.value = 190; l.connect(lg2).connect(f.frequency); l.start(); w.connect(f).connect(AU.wind).connect(AU.out); w.start(); AU.next = c.currentTime + .6; AU.i = 0; AU.k = 0;
}
function voice(kind, f, t, d, v = 1) {
  const c = AU.ctx, g = c.createGain(); g.connect(AU.mus); const osc = (type, fr, a, det = 0) => { const o = c.createOscillator(), q = c.createGain(); o.type = type; o.frequency.value = fr; o.detune.value = det; q.gain.value = a; o.connect(q).connect(g); o.start(t); o.stop(t + d + 2.2); return o; };
  if (kind === 'box') { osc('sine', f * 2, .5); osc('sine', f * 4.01, .18); osc('sine', f * 6.02, .05); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.115 * v, t + .006); g.gain.exponentialRampToValueAtTime(.0004, t + 1.9); }
  else if (kind === 'fiddle') { const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 2600; g.disconnect(); g.connect(lp); lp.connect(AU.mus); const o = osc('sawtooth', f * 2, .34), vb = c.createOscillator(), vg = c.createGain(); vb.frequency.value = 5.6; vg.gain.value = f * .012; vb.connect(vg).connect(o.frequency); vb.start(t); vb.stop(t + d + 1); osc('sawtooth', f, .13, 5); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.085 * v, t + .05); g.gain.setValueAtTime(.075 * v, t + d * .8); g.gain.linearRampToValueAtTime(0, t + d * .99); }
  else if (kind === 'organ') { [[1, .4], [2, .3], [3, .1], [4, .12], [.5, .3]].forEach(([m, a]) => osc('sine', f * m, a, m)); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.085 * v, t + .06); g.gain.setValueAtTime(.085 * v, t + d * .92); g.gain.linearRampToValueAtTime(0, t + d + .12); }
  else { osc('triangle', f, .5); osc('sine', f * 2, .25); osc('triangle', f / 2, .3); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.12 * v, t + .01); g.gain.exponentialRampToValueAtTime(.0006, t + Math.max(.4, d * 1.3)); }
}
function musicTick() {
  if (!AU.ctx || AU.ctx.state !== 'running') return; const c = AU.ctx, mode = pl.room ? (pl.room.hush ? 'hush' : pl.room.mus || pl.room.id) : 'out'; if (mode !== AU.mode) { AU.mode = mode; AU.i = 0; AU.k = 0; AU.next = c.currentTime + .7; }
  while (AU.next < c.currentTime + .25) { const set = SETS[mode], t = TUNES[set[AU.k % set.length]]; if (AU.next < c.currentTime) AU.next = c.currentTime + .05; const [f, d] = t.n[AU.i], sec = d * 60 / t.bpm; if (f) { const kind = { out: 'box', goldenhill: 'keys', tavern: 'fiddle', dunti: 'keys', church: 'organ' }[mode] || (mode === 'hush' || mode === 'home0' ? 'box' : 'keys'), soft = mode.startsWith('home') ? .6 : mode === 'hush' ? .5 : 1; voice(kind, f, AU.next, sec, soft); if (kind === 'organ' || kind === 'keys') voice(kind, f * .5, AU.next, sec, .45 * soft); if (kind === 'box' && AU.i % 3 === 0) voice('box', f * .5, AU.next, sec, .45 * soft); } AU.next += sec; if (++AU.i >= t.n.length) { AU.i = 0; AU.k++; AU.next += mode === 'out' ? 5 : 1; } }
}
function thud(f = 1700, d = .07, v = .22, q = 1) { if (!AU.ctx || !S.sfx) return; const c = AU.ctx, s = c.createBufferSource(), b = c.createBiquadFilter(), g = c.createGain(), t = c.currentTime; s.buffer = AU.noise; b.type = 'bandpass'; b.frequency.value = f * (.85 + Math.random() * .3); b.Q.value = q; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .006); g.gain.exponentialRampToValueAtTime(.001, t + d); s.connect(b).connect(g).connect(AU.sfx); s.start(t, Math.random() * 2); s.stop(t + d + .05); }
function ding(fs, gap = .09, v = .16, d = 1.3) { if (!AU.ctx || !S.sfx) return; const c = AU.ctx; fs.forEach((f, i) => { const t = c.currentTime + i * gap, g = c.createGain(); g.connect(AU.sfx); for (const [m, a] of [[1, 1], [2, .4], [3.01, .15]]) { const o = c.createOscillator(), q = c.createGain(); o.frequency.value = f * m; q.gain.value = a; o.connect(q).connect(g); o.start(t); o.stop(t + d); } g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .008); g.gain.exponentialRampToValueAtTime(.0005, t + d); }); }
function toll(t0 = 0, v = .3, f = 196) { if (!AU.ctx || !S.sfx) return; const c = AU.ctx, t = c.currentTime + t0, g = c.createGain(); g.connect(AU.sfx); [[.5, .5, 6], [1, .9, 5], [1.19, .55, 4], [1.5, .3, 3.2], [2, .5, 3], [2.52, .22, 2], [3.01, .16, 1.4], [4.1, .1, .9]].forEach(([m, a, d]) => { const o = c.createOscillator(), q = c.createGain(); o.frequency.value = f * m; q.gain.setValueAtTime(a, t); q.gain.exponentialRampToValueAtTime(.0004, t + d); o.connect(q).connect(g); o.start(t); o.stop(t + d); }); g.gain.value = v; }

// ============================================================ words on screen
let toastT = 0, banT = 0;
const toast = (t, s = 2.6) => { const e = $('#toast'); e.textContent = t; e.classList.add('on'); toastT = s; };
const banner = (h, p = '', s = 4.5) => { const e = $('#banner'); e.querySelector('h2').textContent = h; e.querySelector('p').textContent = p; e.classList.add('on'); banT = s; };
let talk = null, facing = null;
function say(name, lines, end, opts) { talk = { name, lines: [].concat(lines), i: 0, end, opts }; keys.clear(); stick.x = stick.y = eyes.x = eyes.y = 0; showLine(); }
function showLine() {
  const t = talk, box = $('#talk'); box.hidden = false; box.querySelector('b').textContent = t.name; box.querySelector('p').textContent = t.lines[t.i]; const last = t.i === t.lines.length - 1, o = $('#opts'); o.replaceChildren();
  if (last && t.opts) { t.opts.forEach((q, i) => { const b = document.createElement('button'); b.textContent = q; b.onclick = () => t.pick(i, b); o.append(b); }); $('#more').hidden = true; document.exitPointerLock?.(); } else { $('#more').hidden = false; $('#more').textContent = last ? 'Cheers' : 'Next'; } $('#act').hidden = true;
}
function nextLine() { const t = talk; if (!t || (t.opts && t.i === t.lines.length - 1)) return; if (++t.i < t.lines.length) showLine(); else { closeTalk(); t.end?.(); } }
const quiet = () => { if (talk) closeTalk(); facing = null; cam.t = 0; if (cam.keep) { [cam.yaw, cam.pitch] = cam.keep; cam.keep = null; } };
function closeTalk() { talk = null; $('#talk').hidden = true; }
$('#more').onclick = nextLine;
function hud() { purse(); $('#num').textContent = S.done ? 'All 12 home' : `${S.got.length} of ${TOTAL}`; }
function collect(i, quiet) { if (S.got.includes(i)) return; S.got.push(i); const p = GIFTS[i]; if (p.m) p.m.visible = false; ding([784, 988, 1175, 1568]); burst(pl.x, pl.y + 1.1, pl.z, 26, '#ffd257'); S.bag++; hud(); refreshUnder(); save(); if (S.got.length === TOTAL) { banner('That’s all twelve!', 'Go and tell Pip at the big tree.', 6); target = null; } else if (!quiet && !(S.bag >= 2 && !S.told.sell)) toast(`Present found, ${TOTAL - S.got.length} still missing. ${S.bag === 1 ? `Worth ${gbp(WORTH)}` : `${S.bag} to sell, worth ${gbp(S.bag * WORTH)}`}.`, 3); }

const QUIZ = [
  ['Which Roman wall ran through Duntocher?', ['Hadrian’s Wall', 'The Antonine Wall', 'The Gask Ridge'], 1, 'The Antonine Wall. You can still see its stone base on Golden Hill.'],
  ['What was odd about Duntocher’s Roman fort?', ['It had no south gate', 'It was built of brick', 'It was round'], 0, 'It’s the only fort on the wall without a south gate.'],
  ['What ran up from Clydebank to Duntocher from 1925 until 1949?', ['A canal boat', 'A tram', 'A cable car'], 1, 'The tram. A bus took over in 1949.'],
  ['Which hills rise to the north of the village?', ['The Campsie Fells', 'The Pentland Hills', 'The Kilpatrick Hills'], 2, 'The Kilpatricks. You can see them from Duntiglennan Fields.'],
  ['When did today’s St Mary’s Church open?', ['1841', '1954', '1978'], 1, '1954. The one before it was lost in the Blitz.']
];
function quiz() {
  if (S.got.includes(11)) return say('Quizmaster Joe', ['You’ve already cleaned me out. Go and give somebody else a chance!']);
  let q = 0, right = 0; const ask = () => { say('Quizmaster Joe', [QUIZ[q][0]], null, QUIZ[q][1]); talk.pick = (i, b) => { const ok = i === QUIZ[q][2]; [...$('#opts').children].forEach((e, k) => { e.disabled = true; if (k === QUIZ[q][2]) e.classList.add('ok'); }); if (!ok) b.classList.add('no'); else right++; ding(ok ? [880, 1175] : [220, 196], .1, .14, .5); setTimeout(() => { closeTalk(); say('Quizmaster Joe', [(ok ? 'Correct! ' : 'Not this time. ') + QUIZ[q][3]], () => { if (++q < QUIZ.length) ask(); else if (right >= 3) say('Quizmaster Joe', [`${right} out of 5. A Duntocher scholar! This parcel landed in the beer garden, so it must be for you.`], () => collect(11)); else say('Quizmaster Joe', [`${right} out of 5. You need three for the prize. Have a wander, talk to folk, and come back.`]); }); }, 850); }; };
  say('Quizmaster Joe', ['Welcome to the Dunti Christmas quiz! Five questions, all about Duntocher. Get three and there’s a prize.'], ask);
}
function karaoke() {
  if (busySong > performance.now()) return; const [n, T] = [['Jingle Bells', TUNES.jingle], ['Auld Lang Syne', TUNES.auld], ['Silent Night', TUNES.silent]][karaoke.i = ((karaoke.i ?? -1) + 1) % 3], r = pl.room, b = 60 / T.bpm; let t = 0; busySong = performance.now() + 9200; me.wave = 6; toast(`♪ You give it laldy with ${n}. ♪`, 4);
  for (const [f, d] of T.n) { if (t > 6.6) break; if (f) setTimeout(() => { if (pl.room !== r) return; ding([f / 2, f, f * 1.006], 0, .11, Math.max(.35, d * b)); burst(pl.x + (Math.random() - .5) * 1.4, pl.y + 2.1, pl.z, 2, pick(FAIRY, Math.random)); }, t * 1000); t += d * b; }
  setTimeout(() => { if (pl.room !== r) return; for (let i = 0; i < 14; i++) setTimeout(() => thud(1500 + Math.random() * 900, .05, .12), i * 70 + Math.random() * 50); ding([784, 988, 1175, 1568], .07, .1); toast(['The whole bar’s on its feet!', 'Big Davie wipes away a tear.', 'Isa puts down her steak pie to clap.'][karaoke.i], 3); for (const n of NPC) if (n.room === r) n.p.wave = 2.2; }, 7000);
}
let busySong = 0;
function darts() {
  if (busySong > performance.now()) return; busySong = performance.now() + 2600; const r = pl.room, B = r.board, k = B ? .40 : 1; let sum = 0; r.darts.forEach(m => m.visible = false);
  r.darts.forEach((m, i) => setTimeout(() => { if (pl.room !== r) return; const q = Math.random(), a = Math.random() * TAU, bull = q > .93, tre = !bull && q > .66, R1 = (bull ? .02 : tre ? .33 : .12 + Math.random() * .4) * k, s = bull ? 50 : [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5][Math.floor(((a / TAU * 20) + .5) % 20)] * (tre ? 3 : 1); sum += s; if (B) m.position.set(r.x + B[0], B[1] + Math.cos(a) * R1, r.z + B[2] - Math.sin(a) * R1); else m.position.set(r.x + r.w / 2 - .06, 2.05 + Math.cos(a) * R1, r.z - 2 + Math.sin(a) * R1); m.visible = true; thud(1300, .06, .3); if (i === 2) { toast(sum >= 100 ? `${sum}! The whole bar cheers.` : sum >= 60 ? `${sum}. Not too shabby.` : `${sum}. We’ll say the lights were in your eyes.`, 3); if (sum >= 100) { ding([784, 988, 1175, 1568]); burst(pl.x, pl.y + 1.6, pl.z, 24, '#ffd257'); } } }, 350 + i * 620));
}
const SPECIAL = {
  golden: () => say('Linda', ['Welcome to the Goldenhill! What’ll it be?'], null, ['Steak pie', 'A hot toddy', 'Can I sing?']) || (talk.pick = i => { closeTalk(); say('Linda', [['Steak pie coming up. Mind, the plate’s hot. Everything’s hot.', 'One hot toddy. That’ll put hairs on your bobble hat.', 'The stage is all yours, pal. Big Davie’s been hogging it since eight.'][i]], () => { if (i < 2) { pl.warm = 60; ding([523, 659, 784], .1, .1); toast('Warmed through! You can run faster for a while.'); } }); }),
  elf: () => {
    if (S.done) return say('Pip the elf', ['You saved Christmas in Duntocher! Santa’s still doing laps to say thank you. Look up, he’s round every minute.']);
    if (S.got.length === TOTAL) return say('Pip the elf', ['All twelve! You found every single one!', 'Stand back and look up at the sky…'], finale);
    if (!S.met) { S.met = 1; save(); return say('Pip the elf', ['Oh, thank goodness. Santa hit a bump over the Kilpatrick Hills and twelve presents fell off the sleigh!', 'That’s him going round and round up there, looking for them.', 'They’re all over Duntocher. Look for the golden light, and follow the arrow at the top of the screen.', 'Some folk have picked them up already, so have a look inside the pubs and the church too.', 'Come back and tell me when you’ve found all twelve. And hurry, it’s nearly time!', 'Hand them in to Betty at the shops across there. Santa’s paying £500 for every one that turns up!']); }
    const left = TOTAL - S.got.length; say('Pip the elf', [`${left} still missing. ${!S.got.includes(11) ? 'I heard one’s a prize at the quiz in the Duntiglennan.' : !S.got.includes(9) ? 'Try by the fire in the Village Tavern.' : !S.got.includes(10) ? 'There’s one near the big tree inside St Mary’s.' : 'Follow the arrow and look for the golden light.'}`]);
  },
  cocoa: () => say('Moira', [pick(['Hot chocolate? On the house tonight. Extra marshmallows, don’t tell Tam.', 'There you go. Careful, it’s roasting.'], Math.random)], () => { pl.warm = 75; ding([523, 659, 784], .1, .1); toast('Warmed through! You can run faster for a while.'); }),
  pint: () => say('Agnes', ['What can I get you?'], null, ['A pint of the usual', 'A mulled wine', 'A hot orange']) || (talk.pick = i => { closeTalk(); say('Agnes', [['There you are. The fiddler’s taking requests if you’re brave.', 'Good choice. Smells like Christmas, that.', 'Very sensible. It’s a long walk up to the farm.'][i]], () => { pl.warm = 60; ding([523, 659, 784], .1, .1); toast('Warmed through! You can run faster for a while.'); }); }),
  juice: () => say('Morag', ['Evening! The quiz is in the corner on the wee stage. Joe’s been waiting on somebody who knows their Duntocher.']),
  glen: () => say('Wilma', ['Evening, pal. Shut the door, you’re melting the ice. What are you having?'], null, ['A bowl of soup', 'A hot ginger cordial', 'Who plays the piano?']) || (talk.pick = i => { closeTalk(); say('Wilma', [['Lentil. There’s only ever lentil.', 'Good shout. That’ll see you up the hill.', 'Anybody who’s brave enough. On you go.'][i]], () => { if (i < 2) { pl.warm = 60; ding([523, 659, 784], .1, .1); toast('Warmed through! You can run faster for a while.'); } }); }),
  quiz, eilidh: null
};
function chat(n) { n.p.wave = 1.2; facing = n; if (SPECIAL[n.id]) return SPECIAL[n.id](); const l = n.lines[n.i % n.lines.length]; n.i++; say(n.name, [l]); }
function ringBell() { toll(0, .3); toll(1.5, .3); toll(3, .3); toast('The bell rings out over Duntocher.'); }
function lightCandle() { S.candles = (S.candles || 0) + 1; save(); ding([659, 784, 1047], .18, .1, 2); const r = pl.room; if (r.real) { const L = r.cups || [], q = L[(S.candles - 1) % Math.max(1, L.length)]; toast('You light a candle.'); if (q) { burst(r.x + q[0], q[1], r.z + q[2], 10, '#ffc23d'); const f = new THREE.Mesh(flameG, M.solid); f.scale.setScalar(.62); f.position.set(r.x + q[0], q[1] + .045, r.z + q[2]); r.grp.add(f); } return; } const k = (S.candles - 1) % 6, spots = [1, 4, 5, 2, 6, 3]; burst(r.x - 5.2, 1.2, r.z + 11.600, 10, '#ffc23d'); toast('You light a candle.'); const f = new THREE.Mesh(flameG, M.solid); f.position.set(r.x - 4.85, 1.02 + k * .0, r.z + 12.3 - spots[k] * .22); r.grp.add(f); }
const flameG = (() => { const g = new Geo(); g.cyl(0, -.14, 0, .04, .04, .12, '#fff1d8', { seg: 6, sn: 0, em: .4 }); g.sph(0, .03, 0, .026, .06, .026, '#ffc23d', { em: 4, sn: 0, seg: 6, rings: 5, ph: .4 }); return g.build(); })();

// ============================================================ going in and out
let busy = false; const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const fadeTo = async fn => { if (busy) return; busy = true; $('#fade').classList.add('on'); await new Promise(r => setTimeout(r, TEST ? 0 : 380)); await fn(); lastT = performance.now(); setTimeout(() => { $('#fade').classList.remove('on'); busy = false; }, TEST ? 0 : 120); };
const MOOD = { out: ['#8f95ec', '#6d5a94', 1.55, '#c3ceff', 1.75, 1.35], in: ['#ffe2c8', '#75525c', 1.4, '#ffe3c0', .95, 1.02], hush: ['#c2b9ee', '#40335a', 1.15, '#c9bfff', .7, .78] };
function mood(k) { const m = MOOD[k]; hemi.color.set(m[0]); hemi.groundColor.set(m[1]); hemi.intensity = m[2]; moon.color.set(m[3]); moon.intensity = m[4]; U.uLocal.value = m[5]; }
function enter(id, d, at) { if (busy) return; fadeTo(() => inside(id, d, at)); }
async function inside(id, d, at) { { if (REAL.on) id = LIFE.roomFor(id) || id; let r = rooms[id]; quiet(); dismount(); const back = d || at ? [pl.x, pl.z] : null; if (r.real) { $('#fade').classList.add('wait'); try { await ROOM.enter(r); } catch (e) { console.warn(e); r = rooms[r.alias] || rooms[r.mus] || rooms['home' + r.home % 5]; id = r.id; } $('#fade').classList.remove('wait'); } r.back = back; if (d) moveIn(r, d); if (REAL.on) REAL.indoors(true, r.real); pl.room = r; outdoors.visible = false; r.grp.visible = true; if (!r.real) { U.uInside.value = 1; U.uFogK.value = 0; U.uLM.value = r.lm; U.uLMr.value.set(r.x - 22, r.z - 22, 1 / 44, 1 / 44); } mood(r.hush ? 'hush' : 'in'); const s = r.spawn; Object.assign(pl, { x: r.x + s[0], z: r.z + s[1], y: 0, vx: 0, vz: 0, vy: 0, yaw: s[2] }); cam.yaw = 0; cam.d = 5; if (AU.wind) AU.wind.gain.value = .006; thud(300, .25, .3); banner(r.name || ROOMNAME[r.alias || id], r.sub || '', r.sub ? 3.4 : 2.5); } }
const ROOMNAME = { goldenhill: 'The Goldenhill Bar', tavern: 'The Village Tavern', dunti: 'The Duntiglennan', glenhead: 'The Glenhead Tavern', church: 'St Mary’s Church', trinity: 'Duntocher Trinity Church', kirk: 'Faifley Parish Church', joseph: 'St Joseph’s Church', club: 'The Drumchapel Amateurs club' };
function leave() { fadeTo(async () => { quiet(); const r = pl.room, d = roomDoors[r.id]; if (REAL.on) await REAL.settle(...(r.back || [d.x, d.z])); r.grp.visible = false; outside(); if (REAL.on) { REAL.indoors(false, r.real); if (r.back && d.ry !== undefined) r.back = [d.x + Math.sin(d.ry) * .9, d.z + Math.cos(d.ry) * .9]; } Object.assign(pl, { x: r.back ? r.back[0] : d.x + Math.sin(d.ry) * 1.1, z: r.back ? r.back[1] : d.z + Math.cos(d.ry) * 1.1, yaw: d.ry, vx: 0, vz: 0, vy: 0 }); if (REAL.on) { REAL.free(pl); cam.keep = null; } pl.y = gH(pl.x, pl.z); cam.yaw = d.ry + Math.PI - (REAL.on ? 1 : 0); cam.d = 3; thud(300, .25, .3); banT = .01; }); }
// Every house shares one of five interiors. What changes from door to door is the wallpaper, who's in, and whether Santa is due.
// S.homes: 1 = the family's still up, 2 = all asleep and Santa's on his way, 3 = he's been. He comes to a house once.
function moveIn(r, d) {
  roomDoors[r.id] = d; const hv = n => hash2(Math.round(d.x * 3) + n * 7, Math.round(d.z * 3) - n * 13); let st = S.homes[d.key];
  if (!st) { const p = [.34, .55, 1][S.dry] ?? 1; if (Math.random() < p) { st = 2; S.dry = 0; } else { st = 1; S.dry++; } S.homes[d.key] = st; save(); }
  const up = st === 1, n = r.folk.length, k = up ? 1 + Math.floor(hv(1) * n) : 0, f0 = Math.floor(hv(2) * n), sk = Math.floor(hv(3) * r.skins.length); r.hush = st === 2; r.sub = st === 2 ? 'Everybody’s in bed.' : st === 3 ? 'Santa’s been here already.' : '';
  r.skins.forEach((m, i) => m.visible = i === sk); r.folk.forEach((q, i) => { const on = (i - f0 + n) % n < k; q.away = !on; q.p.grp.visible = on; q.c.off = on ? 0 : 1; q.i = Math.floor(hv(4 + i) * 9); });
  r.fire.visible = st !== 2; r.snack.visible = st !== 3; r.gifts.forEach(m => { m.visible = st === 3; m.scale.setScalar(1); }); if (r.go !== undefined) r.go = up ? 1 : 0; if (st === 2) startVisit(r, d);
}
// ---- Santa comes down the chimney
const nick = (() => {
  const P = person({ coat: '#c81e33', trim: '#ffffff', hat: 'santa', beard: '#ffffff', hair: '#ffffff', legs: '#c81e33', scarf: '#c81e33', skin: '#f3c7a4' }), b = new Geo(), s = new Geo(), O = { sn: 0 }; b.sph(0, .72, .05, .37, .31, .33, '#c81e33', { ...O, seg: 14, rings: 9 }); b.cyl(0, .6, .045, .372, .37, .09, '#26202e', { seg: 16, ...O, open: 1 }); b.box(0, .585, .395, .15, .12, .04, '#ffd257', { sn: 0, em: .4 }); b.sph(0, 1.16, .16, .22, .15, .14, '#ffffff', { ...O, seg: 10, rings: 7 });
  s.sph(0, .36, 0, .42, .4, .4, '#a9713f', { sn: 0, L: L.harl, seg: 13, rings: 9 }); s.cyl(0, .68, 0, .2, .13, .1, '#a9713f', { sn: 0, L: L.harl, seg: 9 }); s.cyl(0, .76, 0, .14, .24, .14, '#c08a54', { sn: 0, L: L.harl, seg: 9 }); s.cyl(0, .735, 0, .16, .16, .05, '#c3263f', { sn: 0, seg: 9 });
  const grp = new THREE.Group(), sack = mesh(s); P.grp.add(mesh(b)); grp.add(P.grp, sack); grp.visible = false; scene.add(grp); return { P, sack, grp, x: 0, z: 0, yaw: 0 };
})();
let eve = null;
function startVisit(r, d) { eve = { r, d, t: 0, done: {}, bell: 0 }; if (fly) land(); lap = Math.max(lap, 5); nick.grp.visible = true; nick.P.grp.visible = nick.sack.visible = false; }
function endVisit() { eve = null; nick.grp.visible = false; }
function hoho() { if (!AU.ctx || !S.sfx) return; const c = AU.ctx; for (let i = 0; i < 3; i++) { const t = c.currentTime + i * .34, o = c.createOscillator(), f = c.createBiquadFilter(), f2 = c.createBiquadFilter(), g = c.createGain(), g2 = c.createGain(); o.type = 'sawtooth'; o.frequency.setValueAtTime(128 - i * 7, t); o.frequency.linearRampToValueAtTime(96 - i * 6, t + .26); f.type = f2.type = 'bandpass'; f.frequency.value = 430; f.Q.value = 5; f2.frequency.value = 820; f2.Q.value = 7; g2.gain.value = .45; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.62, t + .045); g.gain.exponentialRampToValueAtTime(.001, t + .3); o.connect(f).connect(g); o.connect(f2).connect(g2).connect(g); g.connect(AU.sfx); o.start(t); o.stop(t + .34); thud(620, .06, .1, 2); } }
function eveStep(dt) {
  const E = eve, r = E.r, t = E.t += dt, P = nick.P, hx = r.x + r.fx, hz = r.z - r.d / 2 + .5, on = (at, k, fn) => { if (t >= at && !E.done[k]) { E.done[k] = 1; fn(); } }, soot = (n, y = .3) => { burst(hx, y, hz + .45, n, '#6d6480'); burst(hx, y, hz + .35, Math.ceil(n / 3), '#b8b0cc'); };
  const tx = r.x + r.gx - .15, tz = r.z + r.gz - .62, sx = r.x + r.sx - .12, sz = r.z + r.sz + .72, fz = hz + 1.15, bells = (a, b, v) => { if (t > a && t < b && (E.bell -= dt) <= 0) { E.bell = .165; jingle(v, 0); } };
  let y = 0, sq = 1, v = 0, yaw = 0, x = hx, z = hz, o = {}, lean = 0; const go = (a, b, ax, az, bx, bz) => { const q = clamp((t - a) / (b - a)); x = lerp(ax, bx, q); z = lerp(az, bz, q); yaw = Math.atan2(bx - ax, bz - az); v = q > 0 && q < 1 ? Math.hypot(bx - ax, bz - az) / (b - a) * 1.6 : 0; };
  bells(.7, 2.3, .55); on(.6, 1, () => toast('Listen…', 1.6)); on(2.1, 2, () => { thud(110, .3, .6); cam.shake = .18; toast('Something’s landed on the roof!', 2.2); }); [2.5, 2.72, 2.94, 3.2].forEach((a, i) => on(a, 'c' + i, () => thud(700, .06, .28, 3)));
  [3.3, 3.6, 3.85].forEach((a, i) => on(a, 's' + i, () => { soot(5, 1.4); thud(2400, .12, .08); }));
  const sk = nick.sack, held = t > 9.1 && t < 15.7; if (t > 4) { sk.visible = t < 19.5; let a = clamp((t - 4) / .3), b = smooth((t - 4.36) / .45); sk.position.set(hx + b * .72, (1 - a * a) * 2.6 + Math.sin(b * Math.PI) * .35, hz + b * 1.02); sk.rotation.set(0, b * 2, 0); sk.scale.setScalar(.9); }
  on(4.28, 5, () => { thud(190, .2, .5); soot(16); cam.shake = .12; });
  const T0 = 4.95, T1 = 6.7; if (t > T0) {
    P.grp.visible = true;
    if (t < T1 + .22) { const a = clamp((t - T0) / .3); y = t < T1 ? lerp(3, .78, 1 - (1 - a) * (1 - a)) : lerp(.78, 0, clamp((t - T1) / .2) ** 2); o.air = 1; if (a >= 1 && t < T1) { lean = Math.sin(t * 15) * .09; y += Math.sin(t * 19) * .025; } }
    else if (t < 7.7) { const q = t - T1 - .22; sq = .72 - Math.sin(clamp(q / .5) * Math.PI) * .12; }
    else if (t < 8.4) { go(7.7, 8.4, hx, hz, hx, fz); sq = lerp(.72, 1, smooth((t - 7.95) / .4)); }
    else if (t < 9.1) { z = fz; lean = Math.sin(t * 34) * .07 * (1 - clamp((t - 8.9) / .2)); yaw = Math.sin(t * 20) * .16; }
    else if (t < 10.7) go(9.1, 10.7, hx, fz, tx, tz + .95);
    else if (t < 13.7) { x = tx; z = tz + .95; yaw = Math.atan2(r.x + r.gx - x, r.z + r.gz - z); o.stoop = Math.abs(Math.sin((t - 10.7) * Math.PI / .5)); }
    else if (t < 14.9) go(13.7, 14.9, tx, tz + .95, sx, sz);
    else if (t < 16.2) { x = sx; z = sz; yaw = Math.PI + Math.atan2(sx - r.x - r.sx, sz - r.z - r.sz); o.eat = 1; }
    else if (t < 17) go(16.2, 17, sx, sz, hx, fz);
    else if (t < 19.3) { z = fz; yaw = Math.atan2(pl.x - x, pl.z - z); o.wave = t > 17.2 && t < 19.1; }
    else if (t < 20) { go(19.3, 20, hx, fz, hx, hz); sq = lerp(1, .72, smooth((t - 19.4) / .35)); }
    else { yaw = 0; sq = lerp(.72, 1, clamp((t - 21) / .2)); y = t < 21 ? 0 : Math.pow((t - 21) / .75, 2) * 3; o.air = t > 21; if (y > 2.4) P.grp.visible = false; }
  }
  on(5.3, 6, () => { thud(300, .16, .5); soot(10, 1.1); }); on(5.6, 7, () => toast('“Oof! One too many mince pies.”', 2.2)); [5.75, 6.05, 6.35].forEach((a, i) => on(a, 'w' + i, () => { thud(900, .08, .14, 4); soot(4, 1); }));
  on(T1 + .2, 8, () => { thud(130, .35, .6); soot(40); cam.shake = .3; S.homes[E.d.key] = 3; save(); });
  on(8.45, 9, () => { for (let i = 0; i < 3; i++) burst(hx, .6 + i * .5, fz, 8, '#8f86a8'); thud(1600, .25, .12); });
  r.gifts.forEach((m, i) => { const a = 10.95 + i * .46; on(a, 'g' + i, () => { m.visible = true; ding([[659, 784, 880, 988, 1175, 1319][i]], 0, .12, .7); burst(m.position.x, m.position.y + .3, m.position.z, 6, '#ffd98a'); }); if (t >= a) { const q = clamp((t - a) / .3); m.scale.setScalar(q < 1 ? q * (1 + Math.sin(q * Math.PI) * .35) + .001 : 1); } });
  [15.2, 15.45, 15.7].forEach((a, i) => on(a, 'm' + i, () => thud(1500, .05, .16))); on(15.6, 10, () => { r.snack.visible = false; toast('“Mmm. That’s what I came for.”', 2); });
  on(17.1, 11, () => { hoho(); toast('“Ho ho ho! You never saw me.”', 3); }); on(20.2, 12, () => { ding([1047, 1319, 1568, 2093], .06, .1); for (let i = 0; i < 3; i++) burst(hx, .5 + i * .4, hz + .5, 9, '#ffe28a'); }); bells(21, 23.4, .4);
  on(21.9, 13, () => { r.fire.visible = true; r.hush = false; mood('in'); burst(hx, .5, hz + .4, 20, '#ffb14a'); thud(420, .4, .2); }); on(22.3, 14, () => toast('And away up the chimney. There are new presents under the tree!', 4));
  nick.x = x; nick.z = z; nick.yaw += angDiff(nick.yaw, yaw) * (1 - Math.exp(-11 * dt)); const G = P.grp; G.position.set(x, y + .04, z); G.rotation.set(0, nick.yaw, lean); const fat = 1.16 * (2 - sq) ** .3 * (o.air ? .8 : 1); if (o.air) G.position.z -= .06; G.scale.set(fat, 1.08 * sq, fat); pose(P, dt, v, { air: o.air, wave: o.wave });
  if (o.air && t < 7) { P.lL.rotation.x = Math.sin(t * 17) * .5; P.lR.rotation.x = -Math.sin(t * 17) * .5; } if (o.stoop !== undefined) { P.body.rotation.x = .12 + o.stoop * .22; P.head.rotation.x = .2; P.aL.rotation.x = P.aR.rotation.x = -.7 - o.stoop * .5; } if (o.eat) { P.aR.rotation.x = -2.1 + Math.sin(t * 13) * .16; P.head.rotation.x = Math.sin(t * 13) * .07; }
  if (held) { const c = Math.cos(nick.yaw), s = Math.sin(nick.yaw), b = smooth((t - 9.1) / .35), e = smooth((t - 10.6) / .25); sk.rotation.set(0, nick.yaw, 0); const bx = x - s * .5 - c * .1, bz = z - c * .5 + s * .1; if (t < 10.6) sk.position.set(lerp(hx + .72, bx, b), b * .62, lerp(hz + 1.02, bz, b)); else { const gx = tx - .62, gz = tz + .62; sk.position.set(lerp(bx, gx, e), .62 * (1 - e), lerp(bz, gz, e)); sk.scale.setScalar(.9 - clamp((t - 11) / 3) * .42); } if (t > 13.7) sk.visible = false; } else if (t >= 15.7) sk.visible = false;
  if (P.grp.visible && t > 7.7 && t < 20) { const dx = pl.x - x, dz = pl.z - z, d = Math.hypot(dx, dz); if (d < .85) { pl.x += (dx / (d || 1) || 1) * (.85 - d); pl.z += (dz / (d || 1)) * (.85 - d); pushOut(pl, .3); } }
  if (t > 23.6) { endVisit(); lap = 3; }
}
function outside() { if (pl.room) pl.room.grp.visible = false; if (eve) endVisit(); pl.room = null; outdoors.visible = true; U.uInside.value = 0; U.uFogK.value = 1; U.uLM.value = LMout; U.uLMr.value.set(W.x, W.z, 1 / W.w, 1 / W.h); mood('out'); if (AU.wind) AU.wind.gain.value = .035; }
const LMout = U.uLM.value; renderer.setClearColor('#1a0f1c', 1);
for (const [id, l] of [['dunti', 'Go into the Dunti'], ['tavern', 'Go into the Tavern'], ['church', 'Go into St Mary’s'], ['goldenhill', 'Go into the Goldenhill']]) interact.push({ x: roomDoors[id].x, z: roomDoors[id].z, r: 2.7, label: l, fn: () => enter(id) });
interact.push({ x: -177, z: -497, r: 3.6, label: 'Grab a sledge', fn: () => mount(), when: () => !pl.sled });

// ---- sledging
function mount() { pl.sled = { v: 1.5, t: 0, top: 0 }; const s = gS(pl.x, pl.z); pl.yaw = Math.hypot(...s) > .05 ? Math.atan2(-s[0], -s[1]) : pl.yaw; cam.yaw = pl.yaw + Math.PI; sled.m.visible = true; toast(touch ? 'Steer with the left stick. Jump to get off.' : 'Steer with A and D. Space to get off.', 3.5); ding([392, 523], .1, .1); }
function dismount() { if (!pl.sled) return; const s = pl.sled; pl.sled = null; sled.m.visible = false; me.grp.rotation.x = 0; if (s.top > 9) { const k = Math.round(s.top * 2.237); toast(`Top speed ${k} mph${k > (S.best || 0) ? '. Your best yet!' : '.'}`, 3.5); if (k > (S.best || 0)) { S.best = k; save(); } } }

// ---- the electric scooter: left thumb (or W and S) is the throttle and the brake, and it steers to wherever you look
const RIDE = { on: false, v: 0, was: 0, turn: 0, lean: 0, bar: 0, pit: 0, wait: 0, x: 0, z: 0, trail: 0, said: 0, slow: 0, deck: .155, brk: 0 };
{
  // one ring, lying on its side like a wheel: across the axle is x
  const ring = (g, R, r, col, o, n = 22, m = 7) => { const k = lin(col), b = g.P.length / 3; for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const a = i / n * TAU, c = j / m * TAU, q = R + r * Math.cos(c); g.v([r * 1.15 * Math.sin(c), q * Math.cos(a), q * Math.sin(a)], [Math.sin(c), Math.cos(c) * Math.cos(a), Math.cos(c) * Math.sin(a)], i / n * 8, j / m, k, o); } for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const p = b + i * (m + 1) + j, q = p + m + 1; g.I.push(p, p + 1, q, p + 1, q + 1, q); } };
  const INK = '#2b2f39', FR = '#238a68', DARK = '#343944', RED = '#d8432c', ALU = '#aeb6c2', P = { sn: 0 }, R12 = { sn: 0, seg: 12 }, tilt = .19;         // the stem leans back by this much
  const wheel = () => { const g = new Geo(); ring(g, .100, .030, '#16181d', P); ring(g, .074, .010, RED, P, 18, 5); for (const s of [-1, 1]) { g.beam([s * .018, 0, 0], [s * .026, 0, 0], .070, .001, DARK, R12); g.beam([s * .020, 0, 0], [s * .036, 0, 0], .024, .018, ALU, R12); g.beam([s * .036, 0, 0], [s * .037, 0, 0], .018, .001, ALU, R12); } for (let i = 0; i < 5; i++) { const a = i / 5 * TAU; g.beam([0, Math.cos(a) * .02, Math.sin(a) * .02], [0, Math.cos(a) * .072, Math.sin(a) * .072], .016, .011, ALU, { sn: 0, seg: 6 }); } return mesh(g); };
  const G0 = new THREE.Group(), steer = new THREE.Group(), body = new Geo(), bar = new Geo(), f = wheel(), r = wheel();
  // the deck: a rounded plank with grip tape on top, the battery under it
  const slab = (y, h, w, z0, z1, col, o) => { const n = 7, E = w / 2, p = []; for (let i = 0; i <= n; i++) { const a = i / n * Math.PI; p.push([Math.cos(a) * E, z1 - E + Math.sin(a) * E]); } for (let i = 0; i <= n; i++) { const a = Math.PI + i / n * Math.PI; p.push([Math.cos(a) * E, z0 + E + Math.sin(a) * E]); } body.face(p.map(([x, z]) => [x, y + h, z]).reverse(), o.top || col, o); body.face(p.map(([x, z]) => [x, y, z]), col, o); for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; body.face([[a[0], y, a[1]], [a[0], y + h, a[1]], [b[0], y + h, b[1]], [b[0], y, b[1]]], col, o); } };
  slab(.100, .046, .30, -.46, .40, FR, { sn: 0 }); slab(.146, .008, .265, -.43, .375, '#3d434f', { sn: 0 }); slab(.078, .024, .20, -.38, .33, DARK, P); for (const s of [-1, 1]) body.box(s * .149, .112, -.03, .008, .018, .62, RED, P);
  body.beam([0, .118, .34], [0, .225, .50], .050, .040, FR, R12); body.beam([0, .155, .485], [0, .315, .455], .040, .036, FR, R12);                                                      // the neck, and the tube the stem turns in
  for (const s of [-1, 1]) { body.beam([s * .055, .125, -.40], [s * .055, .130, -.58], .018, .016, INK, R12); body.beam([s * .055, .130, -.58], [s * .066, .130, -.58], .024, .020, ALU, R12); }
  { const q = (i, e) => { const v = -.45 + i * .235; return [.130 + Math.cos(v) * e, -.58 - Math.sin(v) * e]; }, O = { sn: 0 }; for (let i = 0; i < 9; i++) { const [y0, z0] = q(i, .158), [y1, z1] = q(i + 1, .158), [a0, b0] = q(i, .144), [a1, b1] = q(i + 1, .144); body.face([[-.040, y0, z0], [.040, y0, z0], [.040, y1, z1], [-.040, y1, z1]], FR, O); body.face([[-.040, a1, b1], [.040, a1, b1], [.040, a0, b0], [-.040, a0, b0]], DARK, O); body.face([[.040, y0, z0], [.040, a0, b0], [.040, a1, b1], [.040, y1, z1]], FR, O); body.face([[-.040, y1, z1], [-.040, a1, b1], [-.040, a0, b0], [-.040, y0, z0]], FR, O); } body.beam([0, .235, -.44], [0, .272, -.53], .014, .014, INK, { sn: 0, seg: 7 }); body.beam([0, .140, -.40], [0, .240, -.45], .018, .014, INK, { sn: 0, seg: 7 }); }      // the mudguard and its stay
  body.box(0, .196, -.732, .058, .030, .014, '#ff3a28', { sn: 0, em: 3 });
  // everything that turns with the bars; its own origin is on the ground under the head tube
  const up = (y, x = 0, o = 0) => [x, y, .03 - (y - .13) * tilt + o];
  for (const s of [-1, 1]) { bar.beam([s * .052, .130, .06], up(.27, s * .040, .035), .015, .017, INK, R12); bar.beam([s * .052, .130, .06], [s * .064, .130, .06], .022, .018, ALU, R12); }
  bar.beam(up(.265, -.055, .034), up(.265, .055, .034), .020, .020, INK, R12); bar.beam(up(.26, 0, .02), up(1.03), .030, .024, FR, R12); bar.beam(up(.40), up(.425), .034, .034, RED, R12); bar.sph(...up(1.045), .034, .030, .034, INK, { seg: 10, rings: 6, sn: 0 });
  for (const s of [-1, 1]) { bar.beam(up(1.035, s * .02), up(1.055, s * .20, -.005), .016, .016, INK, R12); bar.beam(up(1.055, s * .18, -.005), up(1.055, s * .335, -.02), .025, .025, '#4a505c', R12); bar.sph(...up(1.055, s * .335, -.02), .026, .026, .026, RED, { seg: 8, rings: 6, sn: 0 }); bar.beam(up(1.045, s * .15, .02), up(1.030, s * .28, .055), .008, .006, ALU, { sn: 0, seg: 6 }); }
  bar.push(0, 0, 0); bar.box(0, 1.062, -.150, .085, .016, .055, INK, P); bar.box(0, 1.079, -.150, .060, .002, .034, '#8fe3ff', { sn: 0, em: 1.2 }); bar.pop();
  bar.beam(up(.93, 0, .02), up(.93, 0, .075), .036, .046, INK, R12); bar.beam(up(.93, 0, .075), up(.93, 0, .080), .040, .001, '#fff3d6', { sn: 0, seg: 14, em: 4 });                                      // the headlight
  for (let i = 0; i < 13; i++) { const a = i * 1.35, y = .46 + i * .034; bar.sph(...(([x, Y, z]) => [x + Math.sin(a) * .034, Y, z + Math.cos(a) * .034])(up(y)), .012, .012, .012, FAIRY[i % FAIRY.length], { seg: 6, rings: 5, sn: 0, em: 3, ph: (i % 5) / 5 }); }   // fairy lights, since it's Christmas
  steer.position.set(0, 0, .50); f.position.set(0, .130, .06); r.position.set(0, .130, -.58); steer.add(mesh(bar), f); G0.add(mesh(body), steer, r); G0.position.y = -RIDE.deck; G0.visible = false; me.grp.add(G0); Object.assign(RIDE, { m: G0, steer, f, r });
  const sh = new THREE.Group(); G0.add(sh); sh.scale.set(.56, 1, 1.52); sh.position.z = -.02; RIDE.under = sh;                 // the dark under it, where the street lamps don't reach
}
// two thin lines pressed into the snow behind it
const TN = 420, track = new THREE.InstancedMesh(new THREE.PlaneGeometry(.075, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#4c5596', transparent: true, opacity: .40, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 }), TN); track.frustumCulled = false; track.renderOrder = 1; outdoors.add(track); { const z = new THREE.Matrix4().makeScale(0, 0, 0); for (let i = 0; i < TN; i++) track.setMatrixAt(i, z); } let trI = 0; const tm = new THREE.Matrix4(), tx3 = new THREE.Vector3(), ty3 = new THREE.Vector3(), tz3 = new THREE.Vector3();
function layTrack(x0, z0, x1, z1, w = .8) { const y0 = gH(x0, z0) + .018, y1 = gH(x1, z1) + .018, mx = (x0 + x1) / 2, mz = (z0 + z1) / 2, s = gS(mx, mz); tz3.set(x1 - x0, y1 - y0, z1 - z0); ty3.set(-s[0], 1, -s[1]).normalize(); tx3.crossVectors(ty3, tz3).normalize(); if (REAL.on || w > 1) tx3.multiplyScalar(w); tm.makeBasis(tx3, ty3, tz3); tm.setPosition(mx, Math.max((y0 + y1) / 2, gH(mx, mz) + .018), mz); track.setMatrixAt(trI = (trI + 1) % TN, tm); track.instanceMatrix.needsUpdate = true; }
const riding = () => S.ride === 'scooter' && !pl.room && !pl.sled;
function rideStep() {                                             // getting on and off: indoors and on the sledge it waits for you
  const on = riding(), R = RIDE; if (on === R.on) return; R.on = on; R.v = R.turn = R.lean = R.bar = R.pit = 0; R.x = pl.x; R.z = pl.z; R.trail = 0; R.last = null; R.m.visible = on; if (on && !R.under.children.length) LIFE.shade(R.under); R.under.visible = REAL.on; me.grp.rotation.set(0, pl.yaw, 0); if (on) pl.vx = pl.vz = 0; lit(); if (!on) motor(0, 0);
}
function scooter(dt, iy, kx) {
  const R = RIDE, real = REAL.on, still = !!(talk || show || sheet || busy || REAL.busy), k = real ? .8 : 1, top = (real ? 13.5 : 19) * (pl.warm > 0 ? 1.12 : 1);
  if (Math.hypot(pl.x - R.x, pl.z - R.z) > 2) { R.v = R.turn = 0; R.last = null; pl.y = groundAt(pl.x, pl.z, 99); pl.ground = true; }                                        // travelled: start again from standing
  // steering: the bars go where the eyes go
  if (kx && !still) cam.yaw -= kx * dt * 2.2; const free = !still && !cam.keep && !((cam.t || 0) > .01), err = free ? angDiff(pl.yaw, cam.yaw + Math.PI) : 0; let dy = clamp(err * 9, -5.2, 5.2) * dt; if (Math.abs(dy) > Math.abs(err)) dy = err; pl.yaw += dy; R.turn = lerp(R.turn, dy / dt, 1 - Math.exp(-11 * dt));
  const hx = Math.sin(pl.yaw), hz = Math.cos(pl.yaw), wb = .55 * k, foot = pl.ground ? pl.y : pl.y - .2, gf = groundAt(pl.x + hx * wb, pl.z + hz * wb, foot), gb = groundAt(pl.x - hx * wb, pl.z - hz * wb, foot), grade = clamp((gf - gb) / (2 * wb), -.8, .8);
  // throttle, brake, reverse
  const th = still ? 0 : Math.abs(iy) < .12 ? 0 : clamp(-iy * 1.15, -1, 1), v0 = R.v; let v = R.v; R.brk = 0;
  if (still) { v -= Math.sign(v) * Math.min(Math.abs(v), 22 * dt); R.wait = 0; }
  else if (th > 0) { R.wait = 0; const want = th * top * clamp(1 - grade * 1.1, .62, 1.08); if (v < 0) v = Math.min(0, v + 14 * dt); else if (v < want) v = Math.min(want, v + (real ? 7.2 : 9.5) * (1 - .62 * v / top) * dt); else v = Math.max(want, v - 4.5 * dt); }
  else if (th < 0) { if (v > .05) { R.brk = -th; v = Math.max(0, v + th * (real ? 15 : 20) * dt); R.wait = .16; } else if ((R.wait -= dt) <= 0) v = v < th * 3.2 ? Math.min(th * 3.2, v + 5 * dt) : Math.max(th * 3.2, v - 5 * dt); else v = 0; }
  else { R.wait = 0; v -= Math.sign(v) * Math.min(Math.abs(v), (1.7 + Math.abs(v) * .16) * dt); }
  if (pl.ground) v *= Math.exp(-Math.max(0, Math.abs(R.turn) * Math.abs(v) - 14) * .045 * dt);                                                                                  // hard corners scrub speed off
  if (real) { const lim = REAL.ahead(pl.x, pl.z, hx * Math.sign(v || 1), hz * Math.sign(v || 1)); if (Math.abs(v) > lim) { v = Math.sign(v) * Math.max(lim, Math.abs(v) - 30 * dt); if (lim < 1 && (R.slow += dt) > 1.2) { R.slow = -9; toast('The next street’s still loading. One second.', 2.2); } } }
  // move in short hops, so nothing thin gets jumped over; a front wheel and a back wheel get stopped by walls too
  let near2 = 0; const ox = pl.x, oz = pl.z, n = Math.max(1, Math.ceil(Math.abs(v) * dt / .16)); for (let i = 0; i < n; i++) { pl.x += hx * v * dt / n; pl.z += hz * v * dt / n; pushOut(pl, .34); if (pl.ground) for (const s of [.52, -.5]) { const e = { x: pl.x + hx * s * k, z: pl.z + hz * s * k, y: pl.y }, ex = e.x, ez = e.z; pushOut(e, .15); pl.x += e.x - ex; pl.z += e.z - ez; } if (real) { const ex = pl.x, ez = pl.z; LIFE.bump(pl); near2 += Math.hypot(pl.x - ex, pl.z - ez); } }
  if (real ? REAL.fence() : false) v *= Math.exp(-9 * dt); if (!real) { const nx = clamp(pl.x, W.x + 11, W.x + W.w - 12), nz = clamp(pl.z, W.z + 20, 118); if (Math.abs(nx - pl.x) + Math.abs(nz - pl.z) > .001) { v *= Math.exp(-9 * dt); wayOut(nx, nz); } }
  const gone = (pl.x - ox) * hx + (pl.z - oz) * hz, lost = Math.abs(v) > .4 ? clamp(1 - gone / (v * dt)) : 0;
  const oi = () => { const who = R.said <= 0 && NPC.find(q => !q.room && !q.away && Math.hypot(q.x - pl.x, q.z - pl.z) < 1.5); if (who) { R.said = 6; who.p.wave = 1; toast(`${who.name}: “${pick(MIND, Math.random)}”`); } };
  if (near2 > 1e-3 && Math.abs(v) > 4) { oi(); v *= Math.exp(-6 * dt); }
  if (lost > .55 && Math.abs(v) > 3.2) { const hard = clamp(Math.abs(v) / 13); thud(260, .22, .15 + .4 * hard); thud(1300, .1, .2 * hard); spray(6 + hard * 12, 1.6); cam.shake = calm ? 0 : .12 + .2 * hard; if (Math.abs(v) > 5) oi(); v *= -.12; }
  else if (lost > .02) v *= Math.exp(-lost * 7 * dt); R.said -= dt; if (R.slow < 0) R.slow = Math.min(0, R.slow + dt); if (Math.abs(v) < .02 && !th) v = 0;
  // height: carried along the slope, so it never sinks into a hill, and it can leave the ground
  const gy = Math.max((gf + gb) / 2, groundAt(pl.x, pl.z, foot) - .03); if (wantJump > 0 && pl.ground && !still) { pl.vy = real ? 4.8 : 6.2; pl.ground = false; thud(600, .08, .12); wantJump = 0; } wantJump -= dt;
  if (pl.ground) { if (gy < pl.y - .5) { pl.ground = false; pl.vy = clamp(R.up || 0, -3, 3); } else { const y0 = pl.y; pl.y = lerp(pl.y + grade * v * dt, gy, 1 - Math.exp(-26 * dt)); R.up = lerp(R.up || 0, (pl.y - y0) / dt, .3); } }
  if (!pl.ground) { pl.vy -= (real ? 16 : 18.5) * dt; pl.y += pl.vy * dt; if (pl.y <= gy && pl.vy < 0) { pl.y = gy; pl.ground = true; thud(700, .12, .28); spray(8, 1.2); R.dip = 1; pl.vy = 0; } }
  R.v = v; pl.vx = hx * v; pl.vz = hz * v; R.x = pl.x; R.z = pl.z; const acc = clamp((v - v0) / dt, -16, 9);
  // tracks, a little snow off the back wheel, and the motor
  const bx = pl.x - hx * .58 * k, bz = pl.z - hz * .58 * k; if (!pl.ground || !snowy() || (!real && Math.abs(gy - H(pl.x, pl.z)) > .25)) R.last = null; else if (!R.last) R.last = [bx, bz]; else if (Math.hypot(bx - R.last[0], bz - R.last[1]) > .55) { layTrack(...R.last, bx, bz); R.last = [bx, bz]; }
  if (pl.ground && !calm && Math.abs(v) > 4 && Math.random() < dt * (Math.abs(v) * 3 + R.brk * 70 + Math.abs(R.turn) * 12)) spray(2, .4); motor(Math.abs(v) / top, th > 0 ? th : 0);
  if (R.brk > .5 && Math.abs(v) > 5 && Math.random() < dt * 16) thud(1500, .09, .07);
  // how it sits: leaning into corners, nose up on a hill, rider braced against the push
  const tl = pl.ground ? -clamp(R.turn * v * .0115, -.40, .40) : 0; R.lean = lerp(R.lean, tl, 1 - Math.exp(-9 * dt)); R.bar = lerp(R.bar, clamp(R.turn * Math.sign(v || 1) * .30 / (1 + Math.abs(v) * .16), -.55, .55), 1 - Math.exp(-14 * dt)); R.pit = lerp(R.pit, pl.ground ? -Math.atan(grade) : clamp(-pl.vy * .035, -.2, .2), 1 - Math.exp(-13 * dt)); R.push = lerp(R.push || 0, acc, 1 - Math.exp(-7 * dt)); R.dip = Math.max(0, (R.dip || 0) - dt * 4); R.roll = (R.roll || 0) + v * dt / (.13 * k); R.f.rotation.x = R.r.rotation.x = R.roll % TAU; R.steer.rotation.y = R.bar;
  pl.throwT = Math.max(0, pl.throwT - dt); pose(me, dt, 0, { scoot: 1, bar: R.bar, push: R.push + (R.dip ? -6 * R.dip : 0), fast: Math.abs(v) / top, lean: R.lean, throwing: pl.throwT > 0 ? 1 - pl.throwT / .45 : 0, nod: talk ? .05 : 0 });
  const g = me.grp; g.rotation.order = 'YXZ'; g.rotation.set(R.pit, pl.yaw, R.lean); g.position.set(0, RIDE.deck * k, 0).applyEuler(g.rotation); g.position.x += pl.x; g.position.y += pl.y + (real ? .012 : .05); g.position.z += pl.z;
  R.under.visible = real && pl.ground; const L = REAL.head; if (L) { const q = R.steer.rotation.y + pl.yaw, s = Math.sin(q), c = Math.cos(q), t = -R.pit - .10; L.p.set(pl.x + s * .62 * k, pl.y + .95 * k, pl.z + c * .62 * k); L.d.set(s * Math.cos(t), Math.sin(t), c * Math.cos(t)); }
}
const MIND = ['Haw! Watch where you’re going!', 'Slow down, there’s ice under that!', 'This is a pavement, pal.', 'Mind my toes!', 'You’ll have somebody’s eye out on that thing.'];
const snowy = () => !(REAL.on && REAL.mode === 1);
function spray(n, e) { if (!snowy()) return; const R = RIDE, k = REAL.on ? .8 : 1, s = R.v < 0 ? 1 : -1; burst(pl.x + Math.sin(pl.yaw) * s * .62 * k, pl.y + .05, pl.z + Math.cos(pl.yaw) * s * .62 * k, n, '#e6ecff', [pl.vx * .45, pl.vz * .45, e]); }
// the motor: a hum that climbs with the speed, and the tyres hissing through the snow
function motor(v, th) {
  if (!AU.ctx) return; const c = AU.ctx, t = c.currentTime; let m = AU.motor; if (!m) { if (!v && !th) return; m = AU.motor = { a: c.createOscillator(), b: c.createOscillator(), f: c.createBiquadFilter(), g: c.createGain(), n: c.createBufferSource(), nf: c.createBiquadFilter(), ng: c.createGain() }; m.a.type = 'sawtooth'; m.b.type = 'triangle'; m.f.type = 'lowpass'; m.f.Q.value = 2; m.g.gain.value = m.ng.gain.value = 0; m.a.connect(m.f); m.b.connect(m.f); m.f.connect(m.g).connect(AU.sfx); m.n.buffer = AU.noise; m.n.loop = true; m.nf.type = 'bandpass'; m.nf.Q.value = .6; m.n.connect(m.nf).connect(m.ng).connect(AU.sfx); m.a.start(); m.b.start(); m.n.start(); }
  const hz = 70 + v * 300; m.a.frequency.setTargetAtTime(hz, t, .05); m.b.frequency.setTargetAtTime(hz * 3.01, t, .05); m.f.frequency.setTargetAtTime(260 + v * 900 + th * 500, t, .06); m.g.gain.setTargetAtTime(v < .01 && !th ? 0 : .010 + .016 * v + .012 * th, t, .07); m.nf.frequency.setTargetAtTime(700 + v * 1500, t, .1); m.ng.gain.setTargetAtTime(v * .085, t, .08);
}

// ---- snowballs and sparkles
const balls = [], ballG = (() => { const g = new Geo(); g.sph(0, 0, 0, .12, .12, .12, SNOWC, { seg: 8, rings: 6, sn: 0, em: .15 }); return g.build(); })(); for (let i = 0; i < 10; i++) { const m = new THREE.Mesh(ballG, M.solid); m.visible = false; m.castShadow = true; scene.add(m); balls.push({ m, t: 0 }); }
const BN = 220, bp = { p: new Float32Array(BN * 3), k: new Float32Array(BN * 3), s: new Float32Array(BN).fill(1), v: [], i: 0 }; for (let i = 0; i < BN; i++) bp.v.push([0, 0, 0, 0, 1]); const bGeo = new THREE.BufferGeometry(); bGeo.setAttribute('position', new THREE.BufferAttribute(bp.p, 3)); bGeo.setAttribute('aC', new THREE.BufferAttribute(bp.k, 3)); bGeo.setAttribute('aS', new THREE.BufferAttribute(bp.s, 1)); const bMesh = new THREE.Points(bGeo, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uPx }, vertexShader: 'attribute vec3 aC; attribute float aS; varying vec3 c; uniform float uPx; void main(){c=aC; vec4 m=viewMatrix*vec4(position,1.); gl_Position=projectionMatrix*m; gl_PointSize=min(.13*aS*uPx/max(-m.z,.4),40.);}', fragmentShader: 'varying vec3 c; void main(){float r=length(gl_PointCoord-.5)*2.; if(r>1.||c.r+c.g+c.b<.01) discard; gl_FragColor=vec4(c,smoothstep(1.,.3,r));}' })); bMesh.frustumCulled = false; bMesh.renderOrder = 9; scene.add(bMesh);
const kc = new THREE.Color(); const SNOWY = new Set(['#dfe6ff', '#eef2ff', '#e6ecff', '#eef3ff', '#e6ecff']);
function burst(x, y, z, n, c, o) { kc.set(c); if (REAL.on && !pl.room && SNOWY.has(c)) { const e = REAL.me?.e; kc.multiplyScalar((e ? .05 + .28 * (e[0] + e[1] + e[2]) / 3 : .5) * (o ? 1.9 : 1)); } for (let j = 0; j < n; j++) { const i = bp.i = (bp.i + 1) % BN, a = Math.random() * TAU, e = Math.random() * 2.6; bp.p.set([x, y, z], i * 3); bp.k.set([kc.r * 1.6, kc.g * 1.6, kc.b * 1.6], i * 3); bp.s[i] = o ? .22 + Math.random() * .30 : 1; bp.v[i] = o ? [o[0] + Math.sin(a) * e * o[2], .6 + Math.random() * 1.8 * (.5 + o[2]), o[1] + Math.cos(a) * e * o[2], .3 + Math.random() * .35, 1] : [Math.sin(a) * e, 1 + Math.random() * 3, Math.cos(a) * e, .5 + Math.random() * .5, 1]; } }
function throwBall() { if (talk || pl.throwT > .05 || pl.sled) return; pl.throwT = .45; const b = balls.find(q => q.t <= 0) || balls[0], a = cam.yaw + Math.PI; pl.yaw = a; const p = .30 - cam.pitch * .45, v = 17; b.t = 3; b.x = pl.x + Math.cos(a) * -.0 + Math.sin(a) * .5; b.y = pl.y + 1.5; b.z = pl.z + Math.cos(a) * .5; b.vx = Math.sin(a) * v * Math.cos(p) + pl.vx * .5; b.vy = Math.sin(p) * v; b.vz = Math.cos(a) * v * Math.cos(p) + pl.vz * .5; b.m.visible = true; thud(900, .12, .12); }
const OUCH = ['Hoi! Right in the hat!', 'Right, you’ve started it now.', 'Good shot, to be fair.', 'My good scarf!', 'I’m telling Santa.'];
function ballStep(dt) { for (const b of balls) if (b.t > 0) { b.t -= dt; b.vy -= 13 * dt; const n = 2; let hit = null; for (let i = 0; i < n && !hit; i++) { b.x += b.vx * dt / n; b.y += b.vy * dt / n; b.z += b.vz * dt / n; for (const q of NPC) if (q.p.grp.visible && !q.away && q.room === (pl.room || undefined) && Math.hypot(q.p.grp.position.x - b.x, q.p.grp.position.z - b.z) < .5 && b.y > q.p.grp.position.y && b.y < q.p.grp.position.y + 1.95 * (q.p.grp.scale.y)) hit = q; if (!hit) { if (REAL.on && !pl.room) { if (REAL.hits(b.x, b.y, b.z)) hit = 1; } else for (const c of near(b.x, b.z)) if (!c.npc && b.y > c.y0 && b.y < c.y1 && inBox(c, b.x, b.z, .05)) hit = 1; } if (!hit && b.y < (pl.room ? 0 : gH(b.x, b.z))) hit = 1; } b.m.position.set(b.x, b.y, b.z); if (hit || b.t <= 0) { b.t = 0; b.m.visible = false; burst(b.x, b.y, b.z, 14, '#dfe6ff'); thud(700, .12, .2); if (hit.p) { hit.p.wave = 1; toast(`${hit.name}: “${pick(OUCH, Math.random)}”`); } } } let live = false; for (let i = 0; i < BN; i++) { const v = bp.v[i]; if (v[3] > 0) { live = true; v[3] -= dt; v[1] -= 7 * dt; bp.p[i * 3] += v[0] * dt; bp.p[i * 3 + 1] += v[1] * dt; bp.p[i * 3 + 2] += v[2] * dt; if (v[3] <= 0) bp.k.fill(0, i * 3, i * 3 + 3); } } if (live || bp.dirty) { bGeo.attributes.aS.needsUpdate = bGeo.attributes.position.needsUpdate = bGeo.attributes.aC.needsUpdate = true; bp.dirty = live; } }

// ---- footprints
const FP = 170, foot = new THREE.InstancedMesh((() => { const g = new THREE.CircleGeometry(.13, 9); g.scale(.72, 1.25, 1); g.rotateX(-Math.PI / 2); return g; })(), new THREE.MeshBasicMaterial({ color: '#4c5596', transparent: true, opacity: .42, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 }), FP); foot.frustumCulled = false; foot.renderOrder = 1; outdoors.add(foot); { const z = new THREE.Matrix4().makeScale(0, 0, 0); for (let i = 0; i < FP; i++) foot.setMatrixAt(i, z); } let fpI = 0; const fm = new THREE.Matrix4(), fq = new THREE.Quaternion(), fq2 = new THREE.Quaternion(), fv = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), ONE = new THREE.Vector3(1, 1, 1);
const SMALL = new THREE.Vector3(.8, .8, .8);
function print(side) { const x = pl.x + Math.cos(pl.yaw) * .13 * side, z = pl.z - Math.sin(pl.yaw) * .13 * side, s = gS(x, z); fv.set(-s[0], 1, -s[1]).normalize(); fq.setFromUnitVectors(UP, fv); fq2.setFromAxisAngle(UP, pl.yaw); fq.multiply(fq2); fm.compose(fv.set(x, gH(x, z) + .025, z), fq, REAL.on ? SMALL : ONE); foot.setMatrixAt(fpI = (fpI + 1) % FP, fm); foot.instanceMatrix.needsUpdate = true; }

// ============================================================ controls
const thumb = q => { const el = $(q); return { x: 0, y: 0, id: null, ox: 0, oy: 0, el, knob: el.querySelector('i') }; }, keys = new Set(), stick = thumb('#stick'), eyes = thumb('#eyes'), sticks = [stick, eyes], look = { id: null, x: 0, y: 0 }; let playing = false, wantJump = 0, sheet = null, target = null;
const canvas = $('#c');
// Two thumbsticks that work the same way: the circle comes to wherever the thumb lands on its side. The left one goes, the right one looks.
// Fingers are read from touch events, because each one lists every finger really on the glass. If iOS drops the
// "lifted" event (a system swipe, a call, a notification), the next event shows the finger is gone and we let go.
function dropStick(s) { s.id = null; s.x = s.y = 0; s.knob.style.transform = ''; s.el.style.cssText = ''; }
function letGo() { sticks.forEach(dropStick); look.id = null; keys.clear(); }
function holdStick(s, id, x, y) { s.id = id; s.ox = clamp(x, 66, innerWidth - 66); s.oy = clamp(y, 66, innerHeight - 66); const r = s.el.offsetWidth / 2; s.el.style.cssText = `left:${s.ox - r}px;top:${s.oy - r}px;right:auto;bottom:auto`; moveStick(s, x, y); }
function moveStick(s, cx, cy) { const r = 48, dx = cx - s.ox, dy = cy - s.oy, l = Math.hypot(dx, dy), k = l > r ? r / l : 1; s.x = dx * k / r; s.y = dy * k / r; s.knob.style.transform = `translate(${dx * k}px,${dy * k}px)`; }
const turn = (dx, dy, k) => { cam.yaw -= dx * k * S.look; cam.pitch = clamp(cam.pitch + dy * k * .8 * S.look, -.28, 1.15); cam.held = true; };
const gaze = { x: 0, y: 0 };                                       // the right stick: hold it over to keep turning, further over turns faster
function eyeStep(dt) {
  const m = Math.hypot(eyes.x, eyes.y), g = m < .12 || sheet || show || busy ? 0 : ((m - .12) / .88) ** 1.5 / m, k = 1 - Math.exp(-15 * dt); gaze.x = lerp(gaze.x, eyes.x * g, k); gaze.y = lerp(gaze.y, eyes.y * g, k); if (!g && Math.abs(gaze.x) + Math.abs(gaze.y) < .004) { gaze.x = gaze.y = 0; return; }
  cam.yaw -= gaze.x * (CAR.on ? 2.1 : RIDE.on ? 2.3 : 2.9) * S.look * dt; cam.pitch = clamp(cam.pitch + gaze.y * 1.5 * S.look * dt, -.28, 1.15); cam.held = true;
}
function fingers(e) { const on = new Set([...e.touches].map(t => t.identifier)); for (const s of sticks) if (s.id !== null && !on.has(s.id)) dropStick(s); if (look.id !== null && look.id !== 'mouse' && !on.has(look.id)) look.id = null; }
canvas.addEventListener('touchstart', e => {
  if (!playing) return; e.preventDefault(); fingers(e); canvas.focus({ preventScroll: true }); if (talk && !talk.opts) return nextLine();
  for (const t of e.changedTouches) {
    const low = t.clientY > innerHeight * .34, s = !low ? null : t.clientX < innerWidth * .46 ? stick : t.clientX > innerWidth * .54 ? eyes : null; if (s && s.id === null) holdStick(s, t.identifier, t.clientX, t.clientY);
    else if (look.id === null) { look.id = t.identifier; look.x = t.clientX; look.y = t.clientY; }
  }
}, { passive: false });
canvas.addEventListener('touchmove', e => { if (!playing) return; e.preventDefault(); fingers(e); for (const t of e.changedTouches) { const s = sticks.find(q => q.id === t.identifier); if (s) moveStick(s, t.clientX, t.clientY); else if (t.identifier === look.id) { turn(t.clientX - look.x, t.clientY - look.y, .0062); look.x = t.clientX; look.y = t.clientY; } } }, { passive: false });
for (const n of ['touchstart', 'touchend', 'touchcancel']) addEventListener(n, fingers, { capture: true, passive: true });
for (const n of ['blur', 'pagehide', 'orientationchange']) addEventListener(n, letGo); document.addEventListener('visibilitychange', letGo); document.addEventListener('gesturestart', e => e.preventDefault());
// the mouse
canvas.addEventListener('pointerdown', e => { if (!playing || e.pointerType === 'touch') return; canvas.focus({ preventScroll: true }); e.preventDefault(); if (talk && !talk.opts) return nextLine(); look.id = 'mouse'; look.x = e.clientX; look.y = e.clientY; try { canvas.requestPointerLock?.()?.catch?.(() => { }); } catch (q) { } });
addEventListener('pointermove', e => { if (e.pointerType === 'touch' || !playing) return; if (document.pointerLockElement === canvas) return turn(e.movementX, e.movementY, .0026); if (look.id === 'mouse') { turn(e.clientX - look.x, e.clientY - look.y, .0062); look.x = e.clientX; look.y = e.clientY; } });
for (const n of ['pointerup', 'pointercancel']) addEventListener(n, e => { if (e.pointerType !== 'touch' && look.id === 'mouse') look.id = null; });
canvas.addEventListener('wheel', e => { cam.dist = clamp(cam.dist + Math.sign(e.deltaY) * .6, 3, 12); }, { passive: true }); canvas.addEventListener('contextmenu', e => e.preventDefault());
const press = (el, fn) => el.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); fn(); });
const lit = () => { $('#ride').setAttribute('aria-pressed', String(!!S.ride)); $('#run').setAttribute('aria-pressed', String(!!S.run && !onWheels())); const k = S.ride || (KINDS.filter(owns).pop() ?? 'hatch'); if (lit.k !== k) { lit.k = k; $('#ride svg').outerHTML = icon(k); } };                        // only one of the two is ever lit outdoors
const setRun = v => { S.run = v; save(); lit(); }; setRun(S.run ? 1 : 0); let runAt = 0; const flipRun = () => { if (performance.now() - runAt < 250 && !TEST) return; runAt = performance.now(); if (riding() || CAR.on) { if (busy || show) return; setRide(0); wheelStep(0); setRun(1); } else setRun(S.run ? 0 : 1); ding(S.run ? [523, 784] : [523, 392], .07, .08); }; press($('#run'), flipRun); $('#run').onclick = e => { if (e.detail === 0) flipRun(); };
const setRide = v => { S.ride = v; save(); lit(); }; lit(); let rideAt = 0;
press($('#ride'), () => { if (performance.now() - rideAt < 250 && !TEST) return; rideAt = performance.now(); openPick(); }); $('#ride').onclick = e => { if (e.detail === 0) openPick(); };
press($('#jump'), () => wantJump = .15); press($('#ball'), throwBall); $('#horn').innerHTML = icon('horn'); $('#out').innerHTML = icon('out') + 'Get out'; press($('#horn'), honk); press($('#out'), () => { if (!busy && !show && CAR.on) choose(0); }); $('#horn').onclick = e => { if (e.detail === 0) honk(); }; $('#out').onclick = e => { if (e.detail === 0) choose(0); }; for (const q of ['#pick', '#pop']) $(q).addEventListener('pointerdown', e => { if (e.target === $(q) && q === '#pick') closeSheet(); }); $('#pickx').onclick = $('#dealx').onclick = closeSheet; let near1 = null; let actAt = 0; const doAct = () => { if (performance.now() - actAt < 350 && !TEST) return; actAt = performance.now(); if (near1 && !talk && !busy && !$('#act').hidden) near1.fn(); canvas.focus({ preventScroll: true }); }; press($('#act'), doAct); $('#act').onclick = doAct;
addEventListener('keydown', e => {
  if (!playing || e.ctrlKey || e.metaKey) return; const k = e.code; if (sheet) { if (k === 'Escape' || k === 'KeyM' || k === 'KeyT' || (k === 'KeyC' && sheet.id === 'pick')) closeSheet(); return; }
  if (talk) { if (['Enter', 'Space', 'KeyE'].includes(k) && document.activeElement?.parentElement?.id !== 'opts') { e.preventDefault(); if (!e.repeat) nextLine(); } if (talk.opts && /^Digit[1-3]$/.test(k)) $('#opts').children[+k[5] - 1]?.click(); return; }
  if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(k)) e.preventDefault(); keys.add(k); if (e.repeat) return;
  if (CAR.on && k === 'Space') { choose(0); return; } if (CAR.on && k === 'KeyF') { honk(); return; }
  if (k === 'Space') wantJump = .15; if (k === 'KeyF') throwBall(); if (k === 'KeyE' || k === 'Enter') { e.preventDefault(); doAct(); } if (k === 'KeyM') openMap(); if (k === 'KeyT') openTravel(); if (k === 'KeyC') openPick(); if (k === 'KeyR') { flipRun(); toast(S.run ? 'Running. Press R to walk.' : 'Walking. Press R to run.', 2); }
});
addEventListener('keyup', e => keys.delete(e.code)); 

// ============================================================ map and settings
const VMAP = { x: -452, z: -722, w: 1984, h: 848 }; let MB = VMAP, mapReady = null, picked = null; const mapPlaces = () => REAL.on ? LIFE.places : PLACES;
function paintVillage(w) {
  const s = 2, c = document.createElement('canvas'); c.width = MB.w * s; c.height = MB.h * s; const g = c.getContext('2d'); g.scale(s, s); g.translate(-MB.x, -MB.z); g.lineCap = g.lineJoin = 'round'; g.fillStyle = '#e6ecfc'; g.fillRect(MB.x, MB.z, MB.w, MB.h);
  g.fillStyle = '#cfe3da'; g.beginPath(); g.ellipse(362, -10, 112, 74, 0, 0, TAU); g.fill(); g.fillStyle = '#dbe9dd'; g.beginPath(); g.roundRect(-278, -536, 176, 106, 14); g.fill(); g.fillStyle = '#bfd9cf'; for (const [x, z, w, h, r] of [[39, -150, 46, 28, -.22], [2, 62, 48, 30, 0], [92, 50, 26, 44, 0]]) { g.save(); g.translate(x, z); g.rotate(-r); g.fillRect(-w / 2, -h / 2, w, h); g.restore(); }
  for (const B of BURNS) line(g, B.p, '#86a6ea', B === BURN ? 6 : 4.500); g.fillStyle = '#d3e8dc'; g.beginPath(); g.ellipse(1190, 45, 330, 66, .02, 0, TAU); g.fill(); g.beginPath(); g.ellipse(1150, -140, 190, 78, .1, 0, TAU); g.fill(); for (const r of ROADS) line(g, r.path.p, '#aab4dc', r.w + 3); for (const r of ROADS) line(g, r.path.p, r.w > 7.2 ? '#ffd98a' : r.w > 6.1 ? '#fff0c9' : '#ffffff', r.w); for (const f of FOOT) { g.setLineDash([2, 3.5]); line(g, f.p, '#a08bb8', 1.4); g.setLineDash([]); }
  g.fillStyle = '#b9a9c8'; for (const [x, z, w = 10, d = 8, r = 0] of homes) { g.save(); g.translate(x, z); g.rotate(-r); g.fillRect(-w / 2, -d / 2, w, d); g.restore(); } g.fillStyle = '#8d1737'; for (const [x, z, w, h, r] of [[-20, -1, 14, 10, .3], [-46, 7, 38, 9, .3], [-87, 17, 13, 10, .26], [3, -96, 14, 32, -1.247], [241, -14, 11, 24, -1.57], [-101, 48, 12, 11, .26], ...Object.values(LE).filter(q => q.length > 2)]) { g.save(); g.translate(x, z); g.rotate(-r); g.fillRect(-w / 2, -h / 2, w, h); g.restore(); } for (const t of trees) if (t.s > .6) { g.fillStyle = '#7fae9c'; g.beginPath(); g.arc(t.x, t.z, 1.9 * t.s, 0, TAU); g.fill(); }
  g.fillStyle = '#4b5590'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '700 7px ' + SANS; const named = new Set(); for (const r of ROADS) { if (r.ring || !r.n || r.path.len < 58 || named.has(r.n)) continue; named.add(r.n); g.font = (r.w > 6.1 ? '800 8px ' : '700 6.5px ') + SANS; const q = r.path.at(r.path.len * ({ 'Dumbarton Road': .62, 'Beeches Road': .42, 'Farm Road': .3, 'Breval Crescent': .4, 'Chapel Road': .5 }[r.n] || .5)); g.save(); g.translate(q.x, q.z); let a = Math.atan2(q.dz, q.dx); if (Math.abs(a) > Math.PI / 2) a += Math.PI; g.rotate(a); g.strokeStyle = '#ffffffe0'; g.lineWidth = 2; g.strokeText(r.n, 0, 0); g.fillText(r.n, 0, 0); g.restore(); }
  w.append(c);
}
function paintMap() {                                             // the village's own drawing, or the photo-real town's plan; tap a name, or anywhere at all
  const w = $('#mapin'), real = REAL.on; w.replaceChildren(); mapReady = real ? 'real' : 'village'; if (real) { const [x, z, W1, H1] = REAL.town.map; MB = { x, z, w: W1, h: H1 }; const [nx, ny] = REAL.town.mapn || [1, 1]; w.style.setProperty('--ar', W1 / H1); for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const m = new Image(); m.alt = ''; m.draggable = false; m.decoding = 'async'; m.src = REAL.base + `map_${i}_${j}.webp`; m.style.cssText = `position:absolute;left:${i / nx * 100}%;top:${j / ny * 100}%;width:${100.05 / nx}%;height:${100.05 / ny}%`; w.append(m); } } else { MB = VMAP; paintVillage(w); }
  const bump = real ? { stmarys: [9, -1], chapel: [-8, 1], bridge: [-9, -3], trinity: [2, 4], memorial: [9, -1], round: [-9, -4], tree: [-9, 0], cross: [8, 1], goldenhill: [-6, 3], stone: [0, -2], dunti: [5, 3], tavern: [-3, 3], west: [-5, -2], hall: [0, -3] } : { memorial: [-2, 3.200], bridge: [-8, -2.4], trinity: [1, 3.4], play: [2, -3], fort: [2, 2], tree: [6, 3.6], dunti: [6, -3.200], tavern: [-6, -3], west: [-4, 3] };
  for (const p of mapPlaces()) { const b = document.createElement('button'); b.textContent = p.n.replace(/^The /, '').replace('Duntocher ', '').replace('Faifley Parish', 'Parish'); b.style.left = (p.x - MB.x) / MB.w * 100 + '%'; b.style.top = (p.z - MB.z) / MB.h * 100 + '%'; b.onclick = () => pickPlace(p); p.b = b; w.append(b); const q = bump[p.id]; if (q) { b.style.marginLeft = q[0] * 5 + 'px'; b.style.marginTop = q[1] * 7 + 'px'; } }
  for (const [id, h] of [['pin', '<svg viewBox="0 0 24 32"><path d="M12 31C5 21 1.500 16 1.500 11a10.500 10.500 0 0 1 21 0C22.500 16 19 21 12 31z" fill="#ffc862" stroke="#3a1204" stroke-width="2"/><circle cx="12" cy="11" r="4" fill="#3a1204"/></svg>'], ['me', '<svg viewBox="0 0 22 22"><path d="M11 1l8 19-8-4.500L3 20z" fill="#d8365c" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>']]) { const m = document.createElement('div'); m.id = id; m.innerHTML = h; w.append(m); } $('#pin').hidden = true;
}
$('#mapin').addEventListener('click', e => {                      // anywhere on the map will do
  if (e.target.closest('button')) return; const r = $('#mapin').getBoundingClientRect(); let x = MB.x + (e.clientX - r.left) / r.width * MB.w, z = MB.z + (e.clientY - r.top) / r.height * MB.h, n; const a = pl.yaw + Math.PI;
  if (REAL.on) { const q = REAL.reach(x, z); x = q[0]; z = q[1]; n = REAL.near(x, z); } else { x = clamp(x, W.x + 14, W.x + W.w - 14); z = clamp(z, W.z + 24, 114); let b = 26; for (const r of ROADS) if (r.n) { const q = r.path.near(x, z, b); if (q && q.d < b) { b = q.d; n = r.n; } } }
  const p = $('#pin'); p.hidden = false; p.style.left = (x - MB.x) / MB.w * 100 + '%'; p.style.top = (z - MB.z) / MB.h * 100 + '%'; pickPlace({ pin: 1, x, z, r: 5, n: n ? `the spot on ${n}` : 'the spot you picked', f: n ? `${n}. Travel here, or follow the arrow.` : 'Travel here, or follow the arrow.', real: [x, z, a], tp: [x, z, pl.yaw] });
});
function pickPlace(p) { picked = p; mapPlaces().forEach(q => q.b?.classList.toggle('pick', q === p)); if (!p.pin) $('#pin').hidden = true; $('#mapfoot p').textContent = p.f; $('#mapfoot div').hidden = false; $('#goin').hidden = !roomOf(p); }
const roomOf = p => { const id = { stmarys: 'church', glenhead: 'park', glenheadt: 'glenhead' }[p.id] || p.id; return !p.pin && (REAL.on ? LIFE.roomFor(id) : rooms[id]) && roomDoors[id] && !rooms[id]?.home ? id : null; };      // the room behind a place's door, if there is one
function openMap() {
  if (REAL.busy) return;
  if (show || busy) return; if (talk) closeTalk(); if (mapReady !== (REAL.on ? 'real' : 'village')) { paintMap(); picked = null; $('#mapfoot div').hidden = true; }
  sheet = $('#map'); sheet.hidden = false; keys.clear(); document.exitPointerLock?.(); const PL = mapPlaces(); PL.forEach(p => p.b.classList.toggle('seen', S.seen.includes(p.id))); const wr = $('#mapwrap'), w = Math.max(wr.clientWidth, Math.min(wr.clientHeight * MB.w / MB.h, 3000), 2700); $('#mapin').style.cssText = `width:${w}px;height:${w * MB.h / MB.w}px`;
  const p = pl.room ? roomDoors[pl.room.id] : pl, u = (p.x - MB.x) / MB.w, v = (p.z - MB.z) / MB.h; $('#me').style.cssText = `left:${u * 100}%;top:${v * 100}%;transform:rotate(${Math.PI - pl.yaw}rad)`; wr.scrollLeft = u * w - wr.clientWidth / 2; wr.scrollTop = v * w * MB.h / MB.w - wr.clientHeight / 2; if (!picked) $('#mapfoot p').textContent = `Tap anywhere to travel there, or a name to see more. You’ve visited ${PL.filter(p => S.seen.includes(p.id)).length} of ${PL.length}.`; $('#mapx').focus();
}
function closeSheet() { if (sheet) sheet.hidden = true; sheet = null; canvas.focus({ preventScroll: true }); lastT = performance.now(); }
const AREAS = ['Duntocher', 'Hardgate', 'Faifley', 'Parkhall', 'Radnor Park', 'Braidfield', 'Kilbowie', 'Clydebank', 'Dalmuir', 'Mountblow', 'Drumry', 'Linnvale', 'Whitecrook', 'Yoker', 'Old Kilpatrick'], areaOf = p => p.real ? REAL.areaOf(p) : ['goldenhill', 'cross', 'hall', 'golf'].includes(p.id) ? 'Hardgate' : ['kirk', 'skate', 'stone', 'joseph', 'family'].includes(p.id) ? 'Faifley' : 'Duntocher';
function openTravel() {
  if (show || busy || REAL.busy) return; if (talk) closeTalk(); sheet = $('#trav'); sheet.hidden = false; keys.clear(); document.exitPointerLock?.();
  const me0 = pl.room ? roomDoors[pl.room.id] : pl, L = $('#trav .list'), el = (t, x) => { const e = document.createElement(t); if (x !== undefined) e.textContent = x; return e; }; L.textContent = ''; const any = el('button'); any.className = 'any'; any.append(el('b', 'Anywhere on the map'), el('i', 'Open'), el('span', 'Tap any spot in town and go straight there.')); any.onclick = () => { closeSheet(); openMap(); }; L.append(any);
  const row = (n, i, f, fn, id, inside) => { const d = el('div'), b = el('button'); d.className = 'place'; b.append(el('b', n), el('i', i), el('span', f)); if (!fn) b.setAttribute('aria-disabled', 'true'); else b.onclick = () => { closeSheet(); fn(); }; d.append(b); if (id) { const q = el('button', 'Go in'); q.className = 'in'; q.setAttribute('aria-label', 'Go inside ' + n); q.onclick = () => { closeSheet(); inside(); }; d.append(q); } L.append(d); };
  let area = ''; for (const p of [...mapPlaces()].sort((a, b) => AREAS.indexOf(areaOf(a)) - AREAS.indexOf(areaOf(b)))) { if (areaOf(p) !== area) L.append(el('h3', area = areaOf(p))); const d = Math.hypot(p.x - me0.x, p.z - me0.z), id = roomOf(p), here = pl.room ? (pl.room.alias || pl.room.id) === id : d < (REAL.on ? 5 : p.r * .8); row(p.n, here ? 'You’re here' : `${Math.max(10, Math.round(d / 10) * 10)} m`, p.f, here ? null : () => hop(p), id && (pl.room?.alias || pl.room?.id) !== id, () => goIn(id)); }
  L.append(el('h3', 'Step inside a house')); for (const k in rooms) { const r = rooms[k]; if (r.home === undefined || !!r.real !== homesReal()) continue; const here = pl.room === r; row(r.name, here ? 'You’re here' : 'Go in', r.about || 'Somebody’s front room on Christmas Eve.', here ? null : () => goHome(r)); } L.scrollTop = 0; $('#travx').focus();
}
const homesReal = () => REAL.on && !ROOM.off;
// straight through a door from anywhere: you come back out at that same door
function through(id, d, at) { if (busy || REAL.busy) return; fadeTo(() => { quiet(); dismount(); if (pl.room) { const rl = pl.room.real; outside(); if (REAL.on) REAL.indoors(false, rl); } Object.assign(pl, { x: d.x, z: d.z, vx: 0, vz: 0, vy: 0, ground: true }); if (dog.follow) { dog.x = d.x + 1.2; dog.z = d.z + 1; } return inside(id, at ? null : d, d); }); }
const goIn = id => through(id, roomDoors[id], 1), goHome = r => { const L = (REAL.on ? LIFE.homes : HOMES).filter(d => (REAL.on ? LIFE.homeRoom(d) : 'home' + d.room) === r.id), N = L.filter(d => !S.homes[d.key]); through(r.id, pick(N.length ? N : L, Math.random)); };
$('#btrav').onclick = openTravel; $('#bmap').onclick = openMap; $('#mapx').onclick = $('#setx').onclick = $('#travx').onclick = closeSheet;
$('#guide').onclick = () => { target = picked; closeSheet(); toast(`Follow the arrow to ${picked.n.replace(/^The /, 'the ')}.`); };
$('#hop').onclick = () => { const p = picked; closeSheet(); hop(p); }; $('#goin').onclick = () => { const id = roomOf(picked); closeSheet(); goIn(id); };
function hop(p) { if (REAL.on) return REAL.hop(p); fadeTo(() => { quiet(); dismount(); outside(); let [x, z, a] = p.tp; if (p.pin) { const o = { x, z, y: H(x, z) }; for (let i = 0; i < 6; i++) pushOut(o, .5); x = o.x; z = o.z; } Object.assign(pl, { x, z, yaw: a, vx: 0, vz: 0, vy: 0 }); pl.y = groundAt(x, z, 99); cam.yaw = a + Math.PI; banT = .01; lod(x, z); placeNow = null; ding([784, 988, 1319], .07, .08); for (let i = 0; i < 3; i++) burst(x, pl.y + .4 + i * .5, z, 9, i % 2 ? '#ffd98a' : '#eef3ff'); if (dog.follow) { dog.x = x + 1.4; dog.z = z + 1; } }); }
$('#bset').onclick = () => { sheet = $('#set'); sheet.hidden = false; keys.clear(); document.exitPointerLock?.(); syncSet(); $('#setx').focus(); };
$('#scoat').innerHTML = COATS.map((c, i) => `<button class="sw" data-v="${i}" style="background:${c}" aria-label="Coat colour ${i + 1}"></button>`).join('');
const segs = { smus: 'music', ssfx: 'sfx', sq: 'q', slook: 'look', straf: 'traf', scoat: 'coat' };
function syncSet() { syncReal(); for (const id in segs) for (const b of $('#' + id).children) b.setAttribute('aria-pressed', String(S[segs[id]]) === b.dataset.v); }
for (const id in segs) $('#' + id).addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const k = segs[id]; S[k] = k === 'q' ? b.dataset.v : +b.dataset.v; save(); syncSet(); if (AU.ctx) { AU.mus.gain.value = S.music ? 1 : 0; AU.sfx.gain.value = S.sfx ? 1 : 0; } if (k === 'q') { Q.tier = S.q === 'low' ? 'low' : 'high'; Q.scale = 1; resize(); } if (k === 'coat') recolour(); });
const realNote = $('#realnote'), REALTXT = realNote.textContent;
async function setReal(m) {                                       // 0 off, 1 day, 2 snowy night
  if (REAL.busy || busy || m === REAL.mode) return; if (show || eve) { toast('Try again in a moment.', 2.5); return; } const b = [...$('#sreal').children].find(q => +q.dataset.v === m), name = b.textContent; if (m) b.textContent = 'Loading'; let live = 1;
  try { await REAL.set(m, f => { if (live) realNote.textContent = `Getting the town ready: ${Math.round(f * 100)}%`; }); near1 = null; closeSheet(); realNote.textContent = REALTXT; } catch (e) { live = 0; console.warn(e); S.real = 0; save(); realNote.textContent = 'The photo-real town couldn’t load. Check your connection and try again.'; toast('The photo-real town couldn’t load.', 3.5); }
  b.textContent = name; syncReal();
}
const syncReal = () => { for (const b of $('#sreal').children) b.setAttribute('aria-pressed', String(+b.dataset.v === REAL.mode)); };
$('#sreal').onclick = e => { const b = e.target.closest('button'); if (b) setReal(+b.dataset.v); };
$('#keyhelp').textContent = touch ? 'The left stick walks and the right stick looks around. Hold the right one over to keep turning, or swipe the top of the screen. Run keeps you running until you tap it again. Vehicle lets you choose what to travel in: push the left stick up to go and down to brake or reverse, and steer with the right stick. The signpost at the top takes you straight to any place.' : 'W A S D to walk, hold Shift to run or press R to keep running, mouse to look, Space to jump, E to talk or go in, F to throw a snowball, T for fast travel, M for the map. C chooses a vehicle: W to go, S to brake or reverse, and it steers where you look. In a car, F is the horn and Space gets you out.';

// ============================================================ finale
let show = null;
function finale() { $('#act').hidden = true; fly = null; sleigh.scale.setScalar(1.5); show = { t: 0 }; S.done = true; save(); hud(); sleigh.visible = true; for (let i = 0; i < 7; i++) toll(1 + i * 1.6, .22, i % 2 ? 247 : 196); $('#hud').classList.remove('on'); }
const SP = new THREE.CatmullRomCurve3([[-260, 60, 130], [-150, 48, 60], [-70, 34, 20], [-10, 30, -10], [60, 40, -30], [170, 70, -120], [330, 130, -330]].map(p => new THREE.Vector3(...p))), sv = new THREE.Vector3();
const stage = () => REAL.on ? LIFE.tree : { x: TREE.x, y: PADS[4].y, z: TREE.z };                  // the tree everyone gathers at
function sleighAt(t) { SP.getPointAt(clamp(t), sv); sleigh.position.copy(sv); if (REAL.on) { const T = stage(); sleigh.position.x += T.x - TREE.x; sleigh.position.y += T.y; sleigh.position.z += T.z - TREE.z; } sleigh.position.y += Math.sin(U.uTime.value * 3) * .5; SP.getTangentAt(clamp(t), sv); sleigh.lookAt(sleigh.position.x + sv.x, sleigh.position.y + sv.y, sleigh.position.z + sv.z); }
function gallop() { const t = U.uTime.value * 9; sleigh.team.forEach((q, i) => { const a = t - i * .9; q.pair.position.y = Math.sin(a) * .16; q.pair.rotation.x = Math.cos(a) * .07; q.F.rotation.x = Math.sin(a) * .75; q.B.rotation.x = -Math.sin(a + .5) * .75; }); sleigh.arm.rotation.z = Math.sin(U.uTime.value * 7) * .38; }
// Santa flies over once a minute, crossing the sky in front of wherever the player is looking
const LAP = 60, FLY = 17; let lap = 10, fly = null, flySide = 1, bellT = 0;
function takeOff() {
  const fx = -Math.sin(cam.yaw), fz = -Math.cos(cam.yaw), rx = Math.cos(cam.yaw) * (flySide = -flySide), rz = -Math.sin(cam.yaw) * flySide;
  const P = [[210, -190, 60], [120, -80, 35], [62, -6, 26], [-4, 58, 31], [-90, 190, 78]].map(([f, r, h]) => new THREE.Vector3(pl.x + fx * f + rx * r, h, pl.z + fz * f + rz * r));
  let base = pl.y; for (const p of P.slice(1, 4)) base = Math.max(base, Math.min(gH(p.x, p.z), pl.y + 14)); for (const p of P) p.y += base;
  fly = { t: 0, x: pl.x, z: pl.z, c: new THREE.CatmullRomCurve3(P) }; lap = LAP; bellT = 0; sleigh.visible = true; if (!takeOff.told) { takeOff.told = 1; toast('Sleigh bells! Look up!', 3.5); }
}
function land() { fly = null; sleigh.visible = false; sleigh.scale.setScalar(1.5); }
function flyStep(dt) {
  if (!fly) { if (pl.room) { lap = Math.max(lap - dt, 3); return; } if ((lap -= dt) <= 0) takeOff(); return; }      // if he's due while you're indoors, he waits till you come out
  lap -= dt; fly.t += dt; const t = fly.t / FLY; if (t >= 1) return land(); if (!pl.room && Math.hypot(pl.x - fly.x, pl.z - fly.z) > 150) { land(); lap = 4; return; }
  fly.c.getPointAt(t, sv); sleigh.position.copy(sv); sleigh.position.y += Math.sin(U.uTime.value * 2.2) * .7; fly.c.getTangentAt(t, sv); sleigh.lookAt(sleigh.position.x + sv.x, sleigh.position.y + sv.y, sleigh.position.z + sv.z); sleigh.scale.setScalar(1.7 * smooth(t / .06) * smooth((1 - t) / .06) + .001); gallop();
  if ((bellT -= dt) <= 0) { bellT = .165; const dx = sleigh.position.x - camera.position.x, dz = sleigh.position.z - camera.position.z, d = Math.hypot(dx, dz, sleigh.position.y - camera.position.y); jingle(clamp(1.25 - d / 210, 0, 1) * (pl.room ? .25 : 1), clamp((dx * Math.cos(cam.yaw) - dz * Math.sin(cam.yaw)) / d, -1, 1)); }
}
function jingle(v, pan) {                                         // one shake of the harness bells
  if (v < .02 || !AU.ctx || !S.sfx) return; const c = AU.ctx, t = c.currentTime, g = c.createGain(), k = .75 + Math.random() * .5; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.075 * v * k, t + .004); g.gain.exponentialRampToValueAtTime(.0004, t + .26);
  if (c.createStereoPanner) { const p = c.createStereoPanner(); p.pan.value = pan * .8; g.connect(p).connect(AU.sfx); } else g.connect(AU.sfx); for (const [f, a] of [[2637, .5], [3520, .4], [4186, .3], [5588, .22]]) { const o = c.createOscillator(), q = c.createGain(); o.frequency.value = f * (1 + (Math.random() - .5) * .012); q.gain.value = a; o.connect(q).connect(g); o.start(t); o.stop(t + .3); }
}

// ============================================================ every frame
let lastT = 0, stepT = 0, placeNow = null, hintT = 0, frame = 0, ft = 16, slow = 0, qT = 0;
const v3 = new THREE.Vector3(), camP = new THREE.Vector3(), edgeMsg = { t: 0 };
const keyX = () => (keys.has('KeyD') || keys.has('ArrowRight') ? 1 : 0) - (keys.has('KeyA') || keys.has('ArrowLeft') ? 1 : 0);
function wayOut(nx, nz) { if (edgeMsg.t <= 0) { edgeMsg.t = 8; toast(pl.x > nx ? 'That way’s Drumchapel. Save it for Boxing Day.' : pl.x < nx ? 'That way’s Old Kilpatrick. Too far on a night like this.' : pl.z > nz ? 'That way’s Clydebank. Stay up here where the snow is.' : 'The Kilpatrick Hills are no place to be after dark.', 3.5); } pl.x = nx; pl.z = nz; }
function movePlayer(dt) {
  let ix = stick.x, iy = stick.y; const kx = keyX(); ix += kx; if (keys.has('KeyS') || keys.has('ArrowDown')) iy += 1; if (keys.has('KeyW') || keys.has('ArrowUp')) iy -= 1; let m = Math.hypot(ix, iy); if (m > 1) { ix /= m; iy /= m; m = 1; } if (talk || show || sheet || busy) { ix = iy = m = 0; }
  if (pl.sled) return sledge(dt, ix); if (CAR.on) return drive(dt, iy, kx); if (RIDE.on) return scooter(dt, iy, kx);
  const run = S.run || keys.has('ShiftLeft') || keys.has('ShiftRight'), sp = m < .12 ? 0 : (run ? (pl.warm > 0 ? 13 : 11) : 5) * Math.max(.4, m) * (pl.room ? .55 : 1), a = cam.yaw, fx = -Math.sin(a), fz = -Math.cos(a), rx = Math.cos(a), rz = -Math.sin(a);
  let wx = 0, wz = 0; if (sp) { wx = (fx * -iy + rx * ix) / (m || 1) * sp; wz = (fz * -iy + rz * ix) / (m || 1) * sp; pl.yaw += angDiff(pl.yaw, Math.atan2(wx, wz)) * (1 - Math.exp(-13 * dt)); }
  const k = 1 - Math.exp(-(pl.ground ? 11 : 3) * dt); pl.vx = lerp(pl.vx, wx, k); pl.vz = lerp(pl.vz, wz, k); pl.x += pl.vx * dt; pl.z += pl.vz * dt; pushOut(pl, .36);
  const nx = clamp(pl.x, W.x + 11, W.x + W.w - 12), nz = clamp(pl.z, W.z + 20, 118); if (!pl.room && Math.abs(nx - pl.x) + Math.abs(nz - pl.z) > .001) wayOut(nx, nz);
  const gy = groundAt(pl.x, pl.z, pl.y); if (wantJump > 0 && pl.ground && !talk && !show) { pl.vy = 6.7; pl.ground = false; wantJump = 0; thud(600, .08, .12); } wantJump -= dt;
  if (pl.ground) { if (gy < pl.y - .7) pl.ground = false; else pl.y = lerp(pl.y, gy, 1 - Math.exp(-22 * dt)); } if (!pl.ground) { pl.vy -= 18.500 * dt; pl.y += pl.vy * dt; if (pl.y <= gy && pl.vy < 0) { pl.y = gy; pl.ground = true; thud(900, .1, .25); if (!pl.room) burst(pl.x, pl.y + .1, pl.z, 7, '#dfe6ff'); pl.vy = 0; } }
  const v = Math.hypot(pl.vx, pl.vz); if (pl.ground && v > .8) { stepT += v * dt; if (stepT > (v > 8 ? 1.9 : v > 6 ? 1.45 : .95)) { stepT = 0; pl.foot = -(pl.foot || 1); if (pl.room) thud(420, .05, .12, 2); else { thud(2100, .055, .13); setTimeout(() => thud(1500, .05, .09), 45); if (Math.abs(pl.y - H(pl.x, pl.z)) < .2) print(pl.foot); if (v > 8) burst(pl.x - Math.sin(pl.yaw) * .35, pl.y + .06, pl.z - Math.cos(pl.yaw) * .35, 3, '#e6ecff'); } } }
  pl.throwT = Math.max(0, pl.throwT - dt); pose(me, dt, v, { air: !pl.ground && pl.vy !== 0, throwing: pl.throwT > 0 ? 1 - pl.throwT / .45 : 0, nod: talk ? .05 : 0 }); me.grp.position.set(pl.x, pl.y + .06, pl.z); me.grp.rotation.set(0, pl.yaw, 0);
}
function sledge(dt, ix) {
  const s = pl.sled, g = gS(pl.x, pl.z), hx = Math.sin(pl.yaw), hz = Math.cos(pl.yaw), down = -(g[0] * hx + g[1] * hz); const tw = ix * dt * clamp(1.9 - s.v * .05, .9, 2); pl.yaw -= tw; cam.yaw -= tw; s.v += (down * 16 - .35 - s.v * s.v * .010 - Math.abs(ix) * s.v * .10) * dt; s.v = clamp(s.v, 0, 24); s.top = Math.max(s.top, s.v); s.t += dt;
  const ox = pl.x, oz = pl.z; pl.x += hx * s.v * dt; pl.z += hz * s.v * dt; const ex = pl.x, ez = pl.z; pushOut(pl, .5); if (Math.hypot(pl.x - ex, pl.z - ez) > .02) { if (s.v > 5) { burst(pl.x, pl.y + .5, pl.z, 24, '#eef2ff'); thud(300, .3, .5); cam.shake = calm ? 0 : .3; } s.v *= .25; } if (!REAL.on) { pl.x = clamp(pl.x, W.x + 16, W.x + W.w - 14); pl.z = clamp(pl.z, W.z + 46, 118); }
  const y = groundAt(pl.x, pl.z, pl.y); if (pl.y > y + .06 && pl.vy > -30) { pl.vy -= 18 * dt; pl.y = Math.max(y, pl.y + pl.vy * dt); if (pl.y === y) { if (pl.vy < -5) { thud(300, .2, .4); burst(pl.x, y, pl.z, 12, '#eef2ff'); } pl.vy = 0; } } else { pl.vy = clamp((y - pl.y) / Math.max(dt, .001), -9, 9); pl.y = y; }
  if (Math.random() < s.v * dt * 1.6) burst(pl.x - hx * .6, pl.y + .08, pl.z - hz * .6, 1, '#dfe6ff'); if (AU.ctx && Math.random() < dt * 14) thud(1100 + s.v * 60, .12, clamp(s.v * .012, 0, .16)); pl.vx = hx * s.v; pl.vz = hz * s.v;
  const pit = Math.atan(-(g[0] * hx + g[1] * hz)); sled.m.position.set(pl.x, pl.y + .03, pl.z); sled.m.rotation.set(0, 0, 0); sled.m.rotation.order = 'YXZ'; sled.m.rotation.y = pl.yaw; sled.m.rotation.x = pit; sled.m.rotation.z = -ix * .16; pose(me, dt, 0, { sit: 1 }); me.grp.rotation.order = 'YXZ'; me.grp.position.set(pl.x, pl.y - .16, pl.z); me.grp.rotation.set(pit, pl.yaw, -ix * .2);
  if (wantJump > 0 || (s.t > 1.5 && s.v < .35)) { wantJump = 0; dismount(); }
}
let rush = 0; const rideBack = () => CAR.on ? (2.2 + Math.min(1.5, Math.abs(CAR.v) * .07)) * (REAL.on ? 1 : 1.2) : RIDE.on ? .5 + Math.min(1.3, Math.abs(RIDE.v) * .075) : 0;
function talkCam(dt) {
  const rw = calm || pl.room || pl.sled ? 0 : CAR.on ? clamp(Math.abs(CAR.v) / (REAL.on ? 20 : 28)) * 1.7 : RIDE.on ? clamp(Math.abs(RIDE.v) / (REAL.on ? 13.5 : 19)) * 1.6 : clamp((Math.hypot(pl.vx, pl.vz) - 6) / 5); if (Math.abs(rw - rush) > .003) { rush = lerp(rush, rw, 1 - Math.exp(-4 * dt)); camera.fov = (innerWidth < innerHeight ? 68 : 55) + rush * 6; camera.updateProjectionMatrix(); }
  if (talk && facing) {                                           // step round to see both faces
    const n = facing, a = Math.atan2(n.x - pl.x, n.z - pl.z), side = cam.side || (cam.side = angDiff(a + Math.PI, cam.yaw) >= 0 ? 1 : -1), k = 1 - Math.exp(-4.5 * dt); if (!cam.keep) { cam.keep = [cam.yaw, cam.pitch]; cam.held = false; } if (!cam.held) { cam.yaw += angDiff(cam.yaw, a + Math.PI + side * .95) * k; cam.pitch = lerp(cam.pitch, .10, k); } pl.yaw += angDiff(pl.yaw, a) * k; cam.t = lerp(cam.t || 0, 1, k);
  } else {                                                        // and put the camera back where the player had it, unless they've moved it since
    cam.side = 0; cam.t = lerp(cam.t || 0, 0, 1 - Math.exp(-6 * dt)); if (cam.t < .01) facing = null;
    if (cam.keep) { const k = 1 - Math.exp(-6 * dt), d = angDiff(cam.yaw, cam.keep[0]); if (cam.held) cam.keep = null; else { cam.yaw += d * k; cam.pitch = lerp(cam.pitch, cam.keep[1], k); if (Math.abs(d) < .004) { cam.pitch = cam.keep[1]; cam.keep = null; } } }
  }
}
function moveCamera(dt) {
  talkCam(dt);
  const want = lerp(pl.room ? (pl.room.real ? pl.room.far || 3.5 : pl.room.id === 'church' ? 6 : 5.4) : pl.sled ? 7 : cam.dist + rideBack(), 4.4, cam.t), hy = pl.y + (pl.sled ? 1.15 : CAR.on ? 1.75 : RIDE.on ? 1.55 : 1.42), cp = Math.cos(cam.pitch), sy = Math.sin(cam.pitch), dx = Math.sin(cam.yaw) * cp, dz = Math.cos(cam.yaw) * cp; let d = want;
  for (let t = .7; t < want; t += .3) { const x = pl.x + dx * t, y = hy + sy * t, z = pl.z + dz * t; if (!pl.room && y < H(x, z) + .35) { d = t - .3; break; } let b = false; for (const c of near(x, z)) { if (c.npc || (c.r !== undefined && c.r < .9) || c.y1 - Math.max(c.y0, pl.y) < 1.9 || y > c.y1 || y < c.y0) continue; if (pl.room && (Math.abs(c.x - pl.room.x) > pl.room.w / 2 || Math.abs(c.z - pl.room.z) > pl.room.d / 2)) continue; if (inBox(c, x, z, .22)) { b = true; break; } } if (b) { d = t - .35; break; } }
  if (pl.room?.real) d = ROOM.inside(pl.room, pl.x, hy + .1, pl.z, dx, sy, dz, d); else d = Math.max(.9, d); cam.d = d < cam.d ? lerp(cam.d, d, 1 - Math.exp(-18 * dt)) : lerp(cam.d, d, 1 - Math.exp(-3.5 * dt)); camP.set(pl.x + dx * cam.d, hy + sy * cam.d + .1, pl.z + dz * cam.d); if (!pl.room) camP.y = Math.max(camP.y, H(camP.x, camP.z) + .3); if (cam.shake > 0) { cam.shake -= dt; camP.y += Math.sin(U.uTime.value * 60) * cam.shake * .25; }
  me.grp.visible = cam.d > (pl.room?.real ? .95 : 1.25); const ox = facing ? (facing.x - pl.x) * .5 * cam.t : 0, oz = facing ? (facing.z - pl.z) * .5 * cam.t : 0; camera.position.copy(camP); camera.position.x += ox; camera.position.z += oz; camera.lookAt(pl.x - dx * 2 + ox, hy - sy * 2 + (innerHeight > innerWidth ? .1 : .25) - cam.t * (innerHeight > innerWidth ? 1.1 : 1.25), pl.z - dz * 2 + oz);
}
function folkStep(dt) {
  for (const n of NPC) {
    if (n.away || (n.room ? n.room !== pl.room : pl.room)) { continue; } const g = n.p.grp; let v = 0;
    if (n.walk) { const w = n.walk, q = w.path.at(w.s), sx = q.x - q.dz * w.off, sz = q.z + q.dx * w.off; const dp = Math.hypot(sx - pl.x, sz - pl.z); if (dp > 1.9 && !(talk && talk.name === n.name)) { w.s += w.dir * w.v * dt; if (w.s > w.a1) w.dir = -1; if (w.s < w.a0) w.dir = 1; v = w.v; n.yaw = Math.atan2(q.dx * w.dir, q.dz * w.dir); } else n.yaw = Math.atan2(pl.x - sx, pl.z - sz); n.x = sx; n.z = sz; }
    const d = Math.hypot(n.x - pl.x, n.z - pl.z); g.visible = d < (REAL.on ? 74 : 120); if (!g.visible) continue; let yaw = n.yaw; if (!n.walk && !n.sit && !n.fiddle && d < 4.5) yaw = Math.atan2(pl.x - n.x, pl.z - n.z); g.rotation.y += angDiff(g.rotation.y, yaw) * (1 - Math.exp(-6 * dt)); g.position.set(n.x, (n.y !== undefined ? n.y : groundAt2(n)) + (LIFE.on && !n.room ? .01 : .06), n.z); if (n.p.wave > 0) n.p.wave -= dt; if (d < 60) pose(n.p, dt, v, { sing: n.sing && !(n.p.wave > 0), fiddle: n.fiddle, sit: n.sit, wave: n.p.wave > 0 });
  }
}
const groundAt2 = n => { if (REAL.on) return REAL.ground(n.x, n.z); const f = n.fy; if (f !== undefined && !n.walk) return f; let y = H(n.x, n.z); if (!n.walk) { for (const c of near(n.x, n.z)) if (!c.npc && c.y1 < y + .9 && c.y1 > y && inBox(c, n.x, n.z, 0)) y = c.y1; n.fy = y; } return y; };
function dogStep(dt) {
  if (pl.room) return; const D = dog; if (CAR.on && D.follow) return; if (D.seated) { D.seated = 0; D.grp.scale.setScalar(REAL.on ? .8 : 1); D.grp.rotation.set(0, D.yaw, 0); D.x = pl.x - Math.sin(pl.yaw + .6) * .9; D.z = pl.z - Math.cos(pl.yaw + .6) * .9; } let v = 0; if (D.follow) { const a = pl.yaw + 2.5, tx = pl.x + Math.sin(a) * 1.6, tz = pl.z + Math.cos(a) * 1.6, dx = tx - D.x, dz = tz - D.z, d = Math.hypot(dx, dz); if (d > 60) { D.x = tx; D.z = tz; } else if (d > .5) { v = clamp(d * 2.2, 0, RIDE.on ? 22 : 10); D.x += dx / d * v * dt; D.z += dz / d * v * dt; D.yaw += angDiff(D.yaw, Math.atan2(dx, dz)) * (1 - Math.exp(-9 * dt)); const o = { x: D.x, z: D.z, y: gH(D.x, D.z) }; pushOut(o, .25); D.x = o.x; D.z = o.z; } }
  D.phase += dt * (v > .2 ? 6 + Math.min(v, 11) * 2.2 : 3); D.grp.position.set(D.x, groundAt(D.x, D.z, gH(D.x, D.z) + .3) + .02 + (v > 3 ? Math.abs(Math.sin(D.phase)) * .09 : 0), D.z); D.grp.rotation.y = D.yaw; D.legs.forEach((l, i) => l.rotation.x = v > .2 ? Math.sin(D.phase + (i === 0 || i === 3 ? 0 : Math.PI)) * .7 : 0); D.head.rotation.z = Math.sin(D.phase * .3) * .1; D.body.rotation.z = v < .2 ? Math.sin(U.uTime.value * 14) * .02 : 0;
}
const [EASTB, WESTB] = (() => {
  const by = n => ROADS.find(r => r.n === n).path.p, ring = by('Hardgate Roundabout'), xs = ring.map(p => p[0]), zs = ring.map(p => p[1]), cx = (Math.min(...xs) + Math.max(...xs)) / 2, cz = (Math.min(...zs) + Math.max(...zs)) / 2;
  const arc = s => { const o = []; for (let i = 0; i <= 8; i++) { const a = -Math.PI / 2 + s * i / 8 * Math.PI; o.push([cx + Math.sin(a) * 20, cz - Math.cos(a) * 20]); } return o; }, m = MAIN.p.filter(p => (p[1] < 77 || p[0] > -270) && p[0] < cx - 25), gw = by('Great Western Road').filter(p => p[0] < -295), gr = by('Glasgow Road').filter(p => p[0] > cx + 25), gl = [...gr, ...by('Duntocher Road').filter(p => p[0] > gr[gr.length - 1][0] + 1 && p[0] < W.x + W.w - 4)];
  return [1, -1].map(s => new Path([...gw, ...m, ...arc(s), ...gl], 6));
})();
// the Faifley circle: up Glasgow Road, round by the arch, and back down Faifley Road
const LOOP = (() => {
  const by = n => ROADS.find(r => r.n === n).path.p, ring = by('Hardgate Roundabout'), cx = 600, cz = -64, away = p => Math.hypot(p[0] - cx, p[1] - cz) > 25, gr = by('Glasgow Road').filter(away), fr = by('Faifley Road').filter(away), f2 = fr.slice(); if (Math.hypot(f2[0][0] - cx, f2[0][1] - cz) < Math.hypot(f2[f2.length - 1][0] - cx, f2[f2.length - 1][1] - cz)) f2.reverse();
  const arc = (a0, a1) => { const o = [], n = Math.max(3, Math.round(Math.abs(a1 - a0) / .35)); for (let i = 0; i <= n; i++) { const a = lerp(a0, a1, i / n); o.push([cx + Math.sin(a) * 20, cz - Math.cos(a) * 20]); } return o; };
  return [new Path([...gr, ...f2, ...arc(.12, Math.PI / 2 - .1)], 6), new Path([...gr, ...f2, ...arc(-.12, -Math.PI * 1.5 + .1)], 6)];
})();
function trafficStep(dt) {
  if (pl.room) return; for (const T of traffic) {
    const p = T.path || (T.path = T.loop ? LOOP[T.dir > 0 ? 0 : 1] : T.dir > 0 ? EASTB : WESTB); let stop = false; const q0 = p.at(T.s), hx = q0.dx * T.dir, hz = q0.dz * T.dir, ox = hz * 1.95, oz = -hx * 1.95, x = q0.x + ox, z = q0.z + oz; const rx = pl.x - x, rz = pl.z - z, f = rx * hx + rz * hz, sd = Math.abs(rx * hz - rz * hx); if (f > 0 && f < T.len / 2 + 8 && sd < T.hw + 1.1 && pl.y < H(pl.x, pl.z) + 2) stop = true; for (const O of traffic) if (O !== T && O.path !== p && O.path) { const ex = O.grp.position.x - x, ez = O.grp.position.z - z, a = ex * hx + ez * hz; if (a > 0 && a < (O.len + T.len) / 2 + 5 && Math.abs(ex * hz - ez * hx) < 2.2) stop = true; } else if (O !== T && O.dir === T.dir) { const g = (O.s - T.s) * T.dir; if (g > 0 && g < (O.len + T.len) / 2 + 5) stop = true; }
    T.v = lerp(T.v, stop ? 0 : T.v0, 1 - Math.exp(-(stop ? 5 : .9) * dt)); if (stop && T.v < .5 && !T.horn && f > 0) { T.horn = 5; if (AU.ctx && S.sfx) ding([392, 330], .02, .1, .35); } T.horn = Math.max(0, (T.horn || 0) - dt) || 0; T.s += T.dir * T.v * dt; if (T.loop) T.s = (T.s + p.len) % p.len; else { if (T.s > p.len - 6) T.s = 6; if (T.s < 6) T.s = p.len - 6; }
    if (Math.abs(f) < T.len / 2 + .35 && sd < T.hw + .35 && pl.y < H(pl.x, pl.z) + 2.5) { const side = (rx * hz - rz * hx) >= 0 ? 1 : -1, k = T.hw + .37 - sd; pl.x += hz * side * k; pl.z -= hx * side * k; }
    const y = H(x, z), y2 = H(x + hx * 2, z + hz * 2), g = T.grp; g.position.set(x, y + .02, z); g.rotation.order = 'YXZ'; g.rotation.y += angDiff(g.rotation.y, Math.atan2(hx, hz)) * (T.init ? 1 - Math.exp(-6 * dt) : 1); T.init = 1; g.rotation.x = -Math.atan2(y2 - y, 2); g.visible = Math.hypot(x - camera.position.x, z - camera.position.z) < 330;
  }
}
function interactStep() {
  let best = null, bd = 1e9; const tryIt = (x, z, r, label, fn) => { const d = Math.hypot(x - pl.x, z - pl.z); if (d < r && d < bd) { bd = d; best = { label, fn }; } };
  if (!talk && !show && !sheet && !pl.sled && !busy && !(RIDE.on && Math.abs(RIDE.v) > 4.5) && !(CAR.on && Math.abs(CAR.v) > 3)) {
    if (pl.room) { for (const a of pl.room.act) tryIt(a.x, a.z, a.r, a.label, a.fn); } else { if (REAL.on) LIFE.near(tryIt); else for (const a of interact) if (!a.when || a.when()) tryIt(a.x, a.z, a.r, a.label, a.fn); if (!dog.follow) tryIt(dog.x, dog.z, 2.2, 'Pet Haggis', () => { dog.follow = true; ding([880, 1175], .08, .1, .4); toast('Haggis wants to come with you.'); }); }
    if (!pl.room && !REAL.on) for (const d of HOMES) { const a = d.x - pl.x, b = d.z - pl.z; if (a < 2 && a > -2 && b < 2 && b > -2) tryIt(d.x, d.z, 1.9, 'Go inside', () => enter('home' + d.room, d)); }
    if (CAR.parked && !pl.room) tryIt(CAR.x, CAR.z, 2.6, `Get in the ${WHEELS[CAR.kind].s.toLowerCase().replace('suv', 'SUV')}`, () => choose(CAR.kind));
    for (const n of NPC) if (n.id === 'shop' || n.id === 'lot') { if (!n.away && !pl.room) tryIt(n.x, n.z, CAR.on ? 7.5 : 4.8, n.id === 'lot' ? 'Look at the cars' : S.bag ? `Sell ${S.bag === 1 ? 'your present' : S.bag + ' presents'} for ${gbp(S.bag * WORTH)}` : 'Talk to Betty', () => { n.p.wave = 1.2; if (n.id === 'lot') openShowroom(); else { facing = CAR.on ? null : n; sell(); } }); } else if (!n.away && n.room === (pl.room || undefined)) tryIt(n.x, n.z, CAR.on ? 4.6 : n.id === 'cocoa' || n.name === 'Big Tam' || n.id === 'pint' || n.id === 'juice' || n.id === 'glen' || n.id === 'golden' || n.id === 'quiz' ? 3.7 : 2.8, `Talk to ${n.name === 'Choir' ? 'the choir' : n.name === 'Carol singer' ? 'the carol singers' : n.name.replace(/^The /, 'the ')}`, () => chat(n));
  } near1 = best; const a = $('#act'); if (best) { const t = best.label + (touch ? '' : '  (E)'); if (a.textContent !== t) a.textContent = t; } if (a.hidden === !!best) a.hidden = !best;
}
function questStep(dt) {
  for (const p of GIFTS) if (p.m && p.m.visible && (p.room ? (pl.room?.alias || pl.room?.id) === p.room : !pl.room)) { p.m.children[0].rotation.y += dt * 1.4; p.m.children[0].position.y = Math.sin(U.uTime.value * 2 + p.i) * .12; if (Math.hypot(p.wx - pl.x, p.wz - pl.z) < (CAR.on ? 2.3 : 1.5) && Math.abs(p.wy - pl.y) < 2.4) collect(p.i); } dropStep(dt); moneyStep();
  if (!pl.room && (hintT -= dt) < 0) { hintT = .4; let b = null, bd = 1e9; const PL = REAL.on ? LIFE.places : PLACES; for (const p of PL) { const d = Math.hypot(p.x - pl.x, p.z - pl.z); if (d < p.r && d < bd) { bd = d; b = p; } } if (target?.pin && Math.hypot(target.x - pl.x, target.z - pl.z) < (CAR.on ? 8 : 5)) { const w = target.spot; target = null; if (!w) toast('Here you are.'); } if (b !== placeNow) { placeNow = b; if (b && !show && !talk) { if (REAL.on) REAL.hush = 4; const first = !S.seen.includes(b.id); if (first) { S.seen.push(b.id); save(); ding([659, 988], .12, .08, 1); } banner(b.n, first ? b.f : '', first ? 5.5 : 2.6); if (target?.id === b.id) target = null; if (first && PL.every(p => S.seen.includes(p.id))) setTimeout(() => toast('You’ve visited every place in Duntocher!', 4), 3500); } } S.cam = cam.keep ? [...cam.keep, cam.dist] : [cam.yaw, cam.pitch, cam.dist]; if (frame % 5 === 0) save(); }
  // arrow: chosen place, else nearest present, else the tree
  let tx, tz, lab = ''; if (target) { tx = target.x; tz = target.z; } else if (S.done) { } else if (S.got.length === TOTAL) { const e = NPC[0]; tx = e.x; tz = e.z; } else { let bd = 1e9; for (const p of GIFTS) { if (S.got.includes(p.i)) continue; const q = p.quiz ? roomDoors.dunti : p.room ? roomDoors[p.room] : { x: p.wx, z: p.wz }, X = q.x, Z = q.z, d = pl.room ? 1 : Math.hypot(X - pl.x, Z - pl.z); if (d < bd) { bd = d; tx = X; tz = Z; } } }
  if (!target && !pl.room && (S.done || S.got.length < TOTAL)) { let bd = tx === undefined ? 1e9 : Math.hypot(tx - pl.x, tz - pl.z); for (const p of DROPS) { const d = Math.hypot(p.x - pl.x, p.z - pl.z); if (d < bd) { bd = d; tx = p.x; tz = p.z; } } }
  const ar = $('#arrow'), show1 = tx !== undefined && !pl.room; ar.style.display = $('#dist').style.display = show1 ? '' : 'none'; if (show1) { const a = Math.atan2(tx - pl.x, tz - pl.z), rel = angDiff(cam.yaw + Math.PI, a); ar.style.transform = `rotate(${-rel}rad)`; const d = Math.round(Math.hypot(tx - pl.x, tz - pl.z) / 5) * 5, t = d < 6 ? 'here' : `${d} m`; if ($('#dist').textContent !== t) $('#dist').textContent = t; }
}
function showStep(dt) {
  if (show) { const T = stage(), kS = REAL.on ? .55 : 1;
    show.t += dt; const t = show.t; U.uAurora.value = smooth((t - 2) / 6); sleighAt(clamp((t - 2) / 15)); gallop(); const a = .9 + t * .035, P0 = v3.set(T.x - 17 * kS * Math.sin(a) * .8 - 3 * kS, T.y + 3 * kS + t * .12, T.z + 13 * kS * Math.cos(a) * .4 + 13 * kS); P0.y = Math.max(P0.y, gH(P0.x, P0.z) + 1.4); camera.position.lerp(P0, 1 - Math.exp(-2 * dt)); const k = smooth((t - 1.5) / 3) * (1 - smooth((t - 16) / 2)), lx = lerp(T.x, sleigh.position.x, k), ly = lerp(T.y + 7 * kS, sleigh.position.y, k), lz = lerp(T.z, sleigh.position.z, k); show.l = show.l || new THREE.Vector3(T.x, T.y + 3, T.z); show.l.lerp(v3.set(lx, ly, lz), 1 - Math.exp(-3 * dt)); camera.lookAt(show.l);
    if (t > 5 && !show.b) { show.b = 1; banner('Merry Christmas, Duntocher', 'Every present is home.', 11); } if (Math.random() < dt * 6) burst(T.x + (Math.random() - .5) * 9 * kS, T.y + 2 + Math.random() * 12 * kS, T.z + (Math.random() - .5) * 9 * kS, 3, pick(FAIRY, Math.random)); if (t > 19) { show = null; sleigh.visible = false; $('#hud').classList.add('on'); toast('The village is yours. Keep exploring!', 4); lap = 45; } return true;
  }
  U.uAurora.value = S.done ? .8 : 0; flyStep(dt); return false;
}
function titleCam(t) { const a = t * .03 - .1; v3.set(-6 + Math.sin(a) * 6, 0, 26 + Math.cos(a) * 3); const tall = innerHeight > innerWidth; if (tall) { camera.position.set(51 + Math.sin(a) * 2, H(51, 21) + 5, 21 + Math.cos(a) * 1.5); camera.lookAt(-10, H(0, 14) + 6.6, 14.5 + Math.sin(a) * 3); } else { camera.position.set(39 + Math.sin(a) * 4, H(39, 12) + 4.6, 9 + Math.cos(a) * 2); camera.lookAt(-10, H(0, 14) + 5.6, 15 + Math.sin(a) * 4); } }
function lightsAndSnow() {
  if (!pl.room && frame % 6 === 1) lod(camera.position.x, camera.position.z);
  const f = playing ? pl : { x: 0, y: H(0, 6), z: 8 }, k = pl.room ? v3.set(.22, 1, .3).normalize() : v3.copy(moonDir), tx = SH * 2 / 2048 * 4; let fx = f.x, fz = f.z; if (playing && !pl.room) { fx -= Math.sin(cam.yaw) * 14; fz -= Math.cos(cam.yaw) * 14; } const x = Math.round(fx / tx) * tx, z = Math.round(fz / tx) * tx, y = Math.round(f.y / 2) * 2; moon.target.position.set(x, y, z); moon.position.set(x + k.x * 120, y + k.y * 120, z + k.z * 120); sky.position.copy(camera.position); sky.stars.position.copy(camera.position); snowU.uC.value.copy(camera.position); foot.visible = true;
}
function perf(dt) {
  if (S.q !== 'auto' || TEST) return; ft = lerp(ft, dt * 1000, .05); qT += dt; if (qT < 3) return; if (ft > 23) { qT = 0; if (Q.scale > .62) Q.scale *= .85; else if (Q.tier === 'high') { Q.tier = 'low'; Q.scale = 1; } else return; ft = 16; resize(); } else if (ft < 12 && Q.scale < 1 && qT > 14) { qT = 0; Q.scale = Math.min(1, Q.scale * 1.12); resize(); }
}
function step(dt) {
  U.uTime.value += dt; frame++; if (toastT > 0 && (toastT -= dt) <= 0) $('#toast').classList.remove('on'); if (banT > 0 && (banT -= dt) <= 0) $('#banner').classList.remove('on'); pl.warm = Math.max(0, pl.warm - dt); edgeMsg.t -= dt;
  if (playing) { wheelStep(dt); eyeStep(dt); } if (REAL.on && !playing) { REAL.title(dt); return; }
  if (REAL.on && !pl.room) { REAL.step(dt); musicTick(); return; }
  if (!playing) { titleCam(U.uTime.value); folkStep(dt); trafficStep(dt); dogStep(dt); lightsAndSnow(); return; }
  if (!sheet) { movePlayer(dt); folkStep(dt); dogStep(dt); trafficStep(dt); ballStep(dt); interactStep(); questStep(dt); pl.room?.tick?.(dt); if (eve) eveStep(dt); if (!showStep(dt)) moveCamera(dt); if (REAL.on && pl.room) REAL.keep(dt); if (pl.room?.real) ROOM.step(dt); } musicTick(); lightsAndSnow();
}
function loop(t) { requestAnimationFrame(loop); if (document.hidden) { lastT = t; return; } const raw = (t - lastT) / 1000, dt = clamp(raw, .001, .05); lastT = t; if (sheet && frame % 6) { frame++; musicTick(); return; } step(dt); if (raw < .2) perf(raw); renderer.shadowMap.needsUpdate = Q.tier === 'high' || frame % 2 === 0; draw(); }

// ============================================================ off we go
if (S.q === 'low') Q.tier = 'low'; resize(); addEventListener('resize', resize); new ResizeObserver(resize).observe(document.documentElement); hud(); $('#hud').classList.toggle('keys', !touch);
// a new game opens at Hardgate Cross, an old one where you left it; what you've found, seen and done is kept (localStorage, in 02-core)
const opening = () => { const [x, z, a] = PLACES.find(p => p.id === 'cross').tp; Object.assign(pl, { x, z, yaw: a, vx: 0, vz: 0, vy: 0 }); cam.yaw = a + Math.PI; pl.y = groundAt(x, z, 99); }; delete S.pos; opening();
if (S.at && !S.at.r && isFinite(S.at.x) && isFinite(S.at.z)) { Object.assign(pl, { x: S.at.x, z: S.at.z, yaw: S.at.y }); cam.yaw = S.at.c; }      // carry on from where you stopped
const whereAmI = () => { const d = pl.room && roomDoors[pl.room.id], b = pl.room ? pl.room.back || (d && [d.x, d.z]) : null; if (pl.room && !b) return; S.at = { r: REAL.on ? 1 : 0, x: +(b ? b[0] : pl.x).toFixed(2), z: +(b ? b[1] : pl.z).toFixed(2), y: +(b ? b[2] ?? pl.yaw : pl.yaw).toFixed(3), c: +(b ? (b[2] ?? pl.yaw) + Math.PI : cam.yaw).toFixed(3), h: +(b ? 99 : pl.y + .3).toFixed(1) }; }, putDown = () => { if (playing && ready && !show && !REAL.busy) { whereAmI(); store.set(S); } };
addEventListener('pagehide', putDown); document.addEventListener('visibilitychange', () => { if (document.hidden) putDown(); }); setInterval(putDown, 2500);
if (S.cam?.every(isFinite)) { cam.pitch = clamp(S.cam[1], -.28, 1.15); cam.dist = clamp(S.cam[2], 3, 12); }
pl.y = groundAt(pl.x, pl.z, 99); pushOut(pl, .4); mood('out');
canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); $('#title').hidden = false; $('#title').classList.add('solid'); $('#loading').hidden = false; oops('The graphics stopped. Reload the page to carry on. Your presents are saved.'); });
for (const q of Object.values(rooms)) q.grp.visible = false; step(.016); lod(camera.position.x, camera.position.z); renderer.shadowMap.needsUpdate = true; draw();
if (S.real && !TEST) {                                           // the photo-real town is the way in, so fetch it before the title clears
  const m = S.real === 2 ? 1 : 2; try { await Promise.race([REAL.set(m, f => bar(.98 + .02 * f, `Bringing the town in: ${Math.round(f * 100)}%`)), new Promise((ok, no) => setTimeout(() => no(new Error('slow')), 90000))]); } catch (e) { console.warn(e); S.real = 0; REAL.missed = 1; }
}
bar(1, 'Ready'); await tick(); ready = true;
function start() {
  if (playing) return; if (!S.tip) { S.tip = 1; setTimeout(() => toast(touch ? 'Presents are worth £500 each at the shops here in Hardgate. Follow the arrow to the nearest.' : 'Presents are worth £500 each at the shops here in Hardgate. Follow the arrow to the nearest.', 5.5), TEST ? 0 : 9500); } audioOn(); playing = true; $('#title').style.opacity = 0; $('#title').style.pointerEvents = 'none'; setTimeout(() => $('#title').hidden = true, 700); $('#hud').classList.add('on'); canvas.focus({ preventScroll: true }); ft = 16; qT = -2;
  const back = S.at && !!S.at.r === !!REAL.on; if (REAL.on) REAL.begin(); if (!back) { placeNow = (REAL.on ? LIFE.places : PLACES).find(p => p.id === 'cross'); if (!S.seen.includes('cross')) S.seen.push('cross'); }
  setTimeout(() => { if (talk || pl.room || busy) return; if (REAL.missed) return toast('The photo-real town couldn’t load, so here’s the storybook one. Try again in Settings.', 6); if (back) banner('Welcome back', S.done ? 'Every present is home. Merry Christmas!' : `${S.got.length} of ${TOTAL} presents found.`, 4); else if (!S.met) banner('Christmas Eve, Hardgate Cross', REAL.on ? 'Pip the elf is by the big tree. He looks worried.' : 'Pip the elf is by the village tree in Duntocher. He looks worried.', 6); else banner('Hardgate Cross', S.done ? 'Every present is home. Merry Christmas!' : `${S.got.length} of ${TOTAL} presents found.`, 4); }, TEST ? 0 : 900);
}
$('#start').onclick = start; $('#fresh').onclick = () => { S.at = null; S.got = []; S.seen = []; S.done = false; S.met = 0; S.homes = {}; S.dry = 0; S.candles = 0; S.cash = 0; S.bag = 0; S.sold = 0; S.own = []; S.told = {}; S.ride = 0; lit(); clearDrops(); S.real ||= 0; store.set(S); GIFTS.forEach(p => p.m && (p.m.visible = true)); refreshUnder(); hud(); S.at = null; const go = () => { cam.pitch = .12; start(); }; if (REAL.on) { $('#fresh').disabled = true; $('#fresh').textContent = 'Back to Hardgate Cross…'; REAL.afresh().then(() => { $('#fresh').disabled = false; go(); }); } else { opening(); go(); } };
$('#title').classList.remove('solid'); $('#loading').hidden = true; $('#startrow').hidden = false; $('#howto').hidden = false; $('#howto').textContent = touch ? 'Left stick to walk, right stick to look around. Find presents, sell them at the Hardgate shops, and buy yourself a scooter, then a car. Sound on is best.' : 'W A S D to walk, mouse to look, Shift to run, E to talk and go in. Find presents, sell them at the Hardgate shops, and buy yourself a scooter, then a car. Sound on is best.'; if (S.got.length || S.done || S.met) { $('#start').textContent = S.done ? 'Carry on' : `Carry on (${S.got.length} of ${TOTAL} found)`; $('#fresh').hidden = false; }
window.claude?.hot?.snapshot?.(() => ({ s: S }));
if (TEST) window.__G = { REAL, TR, TRN, LIFE, ROOM, rooms, setReal, roomDoors, goIn, goHome, through, questStep, interactStep, get near1() { return near1; }, folkStep,  openTravel, setRun, setRide, CAR, DROPS, WHEELS, SPOT, choose, openPick, openShowroom, buy, sell, gain, fits, getOut, wheelStep, kerbside, dropCar, fetchCar, clearDrops, get sheet() { return sheet; }, closeSheet, hud,  RIDE, riding, track, HOMES, nick, get eve() { return eve; }, sleigh, get fly() { return fly; }, stick, eyes, look, get lap() { return lap; }, set lap(v) { lap = v; }, THREE, ROADS, BRIDGE, S, pl, cam, camera, scene, renderer, step, draw, start, enter, leave, hop, PLACES, NPC, GIFTS, BURNS, LE, HOMES_E, slope, karaoke, darts, survey, rooms, U, Q, resize, H, solid, near, inBox, talk: () => talk, finale, tiles, lights, trees, homes, traffic, moon, quiz, collect, openMap, mount, keys, dog, roomGap: roadGap, get show() { return show; }, set play(v) { playing = v; }, me, pushOut, groundAt, view: () => view };
else { lastT = performance.now(); requestAnimationFrame(loop); }
