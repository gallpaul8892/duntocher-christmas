// ============================================================ building kit
bar(.36, 'Building houses…'); await tick();
const smoke = [];                                                 // chimney tops
const WARM = ['#ffc56e', '#ffb552', '#ffd48c', '#ffbe5e', '#ffcf7a'];
const FAIRY = ['#ff4b5c', '#ffd24a', '#4fe07a', '#4aa8ff', '#ff7ad9', '#ffb14a'];
const SNOWC = '#f2f5ff', SLATE = '#5b6180', FRAME = '#f4f1ea';
const SIDES = { f: [0, 'd'], r: [Math.PI / 2, 'w'], b: [Math.PI, 'd'], l: [-Math.PI / 2, 'w'] };
// work on one wall of a w x d block: local x runs along the wall, z points out from it
function onWall(g, side, w, d, fn) { const s = SIDES[side]; g.push(0, 0, 0, s[0]); g.push(0, 0, (s[1] === 'd' ? d : w) / 2); fn(s[1] === 'd' ? w : d); g.pop(); g.pop(); }
function pane(g, x, y, w, h, o = {}) {
  const lit = o.lit === undefined ? R() < .74 : o.lit, fr = o.frame || FRAME, c = lit ? (o.c || pick(WARM)) : '#39457a', nx = o.nx || (w > 1.1 ? 2 : 1), ny = o.ny || 2, b = .09;
  g.box(x, y - .1, .03, w + b * 2, h + b * 2 + .1, .08, fr, { sn: 0, only: 'flrt' });
  g.face([[x - w / 2, y, .075], [x + w / 2, y, .075], [x + w / 2, y + h, .075], [x - w / 2, y + h, .075]], c, { em: lit ? (o.em || 1.35) : .10, sn: 0, ph: lit && !o.still && R() < .06 ? .35 : 0 });
  if (lit && !o.bare) { const k = pick(['#c4554d', '#8f6bb0', '#e9d8b4', '#4d7a86']), q = w * .17; for (const s of [-1, 1]) g.fine.face([[x + s * w / 2 - (s > 0 ? q : 0), y, .08], [x + s * w / 2 + (s < 0 ? q : 0), y, .08], [x + s * w / 2 + (s < 0 ? q * .7 : 0), y + h, .08], [x + s * w / 2 - (s > 0 ? q * .7 : 0), y + h, .08]], k, { em: .5, sn: 0 }); }
  if (o.tree) { const t = h * .86; for (let i = 0; i < 3; i++) g.face([[x - .34 + i * .08, y + i * t * .24, .085 + i * .003], [x + .34 - i * .08, y + i * t * .24, .085 + i * .003], [x, y + t * (.5 + i * .25), .085 + i * .003]], '#1f7a47', { em: .3, sn: 0 }); for (let i = 0; i < 7; i++) { const p = g.world(x + (R() - .5) * .36 * (1 - i / 9), y + .12 + i * t * .125, .12); lights.push({ x: p[0], y: p[1], z: p[2], c: pick(FAIRY), s: .16, p: R() }); } }
  for (let i = 1; i < nx; i++) g.fine.box(x - w / 2 + w * i / nx, y, .09, .06, h, .05, fr, { sn: 0, only: 'flr' });
  for (let i = 1; i < ny; i++) g.fine.box(x, y + h * i / ny - .03, .09, w, .06, .05, fr, { sn: 0, only: 'ft' });
  if (o.sill !== 0) { g.fine.box(x, y - .2, .12, w + .34, .1, .26, o.sillc || '#cfc9bd', { sn: 0, only: 'flr' }); g.fine.box(x, y - .1, .13, w + .28, .1, .22, SNOWC, { only: 'flrt' }); }
}
const HOUSES = []; let doorKind = null;                            // every front door on a house is noted here as it's hung
function door(g, x, y, w, h, c, o = {}) {
  if (doorKind) { const p = g.world(x, 0, .1); HOUSES.push({ x: p[0], z: p[2], ry: Math.atan2(g.t[4], g.t[3]), k: doorKind }); }
  g.box(x, y, .04, w + .34, h + .24, .1, o.sur || '#d9d2c4', { sn: 0, only: 'flrt' });
  g.box(x, y, .08, w, h, .08, c, { L: L.wood, sn: 0, only: 'f' });
  if (o.glass !== 0) g.box(x, y + h * .56, .1, w * .5, h * .3, .06, '#ffd48c', { em: 1.2, sn: 0, only: 'f' });
  g.fine.sph(x + w * .36, y + h * .45, .15, .05, .05, .05, '#ffd86b', { seg: 6, rings: 4, sn: 0, em: .3 });
  if (o.wreath) { for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; g.fine.sph(x + Math.sin(a) * .2, y + h * .72 + Math.cos(a) * .2, .2, .085, .085, .06, i % 3 ? '#2f8a4e' : '#d23a4b', { seg: 5, rings: 4, sn: 0, em: .15 }); } }
  if (o.step !== 0) { g.box(x, y - .9, .55, w + .6, .75 + .1, 1.1, '#a9a4ad', { L: L.block }); }
}
// snow lying on one roof slope between ridge r0-r1 and eave e0-e1, with a lumpy lower edge
function snowSlope(g, r0, r1, e0, e1, th = .17) {
  const l = Math.hypot(e1[0] - e0[0], e1[2] - e0[2]), n = Math.max(3, Math.round(l / .95)), mix = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
  const u = [e1[0] - e0[0], e1[1] - e0[1], e1[2] - e0[2]], v = [r0[0] - e0[0], r0[1] - e0[1], r0[2] - e0[2]]; let N = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; const nl = Math.hypot(...N) || 1; N = N.map(q => q / nl);
  const up = (p, k) => [p[0] + N[0] * k, p[1] + N[1] * k, p[2] + N[2] * k], T = [], B = [], F = [];
  for (let i = 0; i <= n; i++) { const a = mix(r0, r1, i / n), b = mix(e0, e1, i / n), c = mix(a, b, .84 + .13 * R()); T.push(up(a, th)); B.push(up(c, th * .92)); F.push(up(mix(a, b, .99), .01)); F[i] = up(c, 0); }
  for (let i = 0; i < n; i++) { g.face([B[i], B[i + 1], T[i + 1], T[i]], SNOWC); g.face([F[i], F[i + 1], B[i + 1], B[i]], '#dfe5fb'); }
  g.face([up(r0, 0), F[0], B[0], T[0]], '#e6ebfd'); g.face([F[n], up(r1, 0), T[n], B[n]], '#e6ebfd');
}
function gable(g, w, d, y, h, o = {}) {                            // ridge along local x
  const ov = o.over === undefined ? .45 : o.over, x = w / 2 + (o.side === undefined ? .3 : o.side), ez = d / 2 + ov, ey = y - ov * h / (d / 2), c = o.c || SLATE, t = .16, k = { L: o.L === undefined ? L.slate : o.L, sn: 0 }, wc = o.wall, wl = { L: o.wL || 0, sn: 1 };
  for (const s of [1, -1]) {
    const a = [-x * s, ey + t, ez * s], b = [x * s, ey + t, ez * s], r0 = [-x * s, y + h + t, 0], r1 = [x * s, y + h + t, 0];
    g.face([a, b, r1, r0], c, k); g.face([[-x * s, ey - .06, ez * s], [x * s, ey - .06, ez * s], b, a], o.trim || '#e9e5dc', { sn: 0 });
    g.face([[-x * s, ey - .06, ez * s], [-x * s, y + h - .06, 0], [x * s, y + h - .06, 0], [x * s, ey - .06, ez * s]], '#6d6884', { sn: 0 });
    if (o.snow !== 0) snowSlope(g, r0, r1, a, b);
    for (const e of [1, -1]) { const X = x * e, p = [[X, ey - .06, ez * s], [X, y + h - .06, 0], [X, y + h + t, 0], [X, ey + t, ez * s]]; g.face(e * s > 0 ? p : p.reverse(), o.trim || '#e9e5dc', { sn: 0 }); }
  }
  if (wc) for (const e of [1, -1]) { const X = w / 2 * e; g.face(e > 0 ? [[X, y, d / 2], [X, y, -d / 2], [X, y + h, 0]] : [[X, y, -d / 2], [X, y, d / 2], [X, y + h, 0]], wc, wl); }
}
function hip(g, w, d, y, h, o = {}) {
  const ov = .45, X = w / 2 + ov, Z = d / 2 + ov, rx = Math.max(0, w / 2 - d / 2 * (o.k || .9)), c = o.c || SLATE, k = { L: o.L === undefined ? L.slate : o.L, sn: 0 }, ey = y - .12, t = y + h, tr = o.trim || '#e9e5dc';
  const q = [[[-X, ey, Z], [X, ey, Z], [rx, t, 0], [-rx, t, 0]], [[X, ey, -Z], [-X, ey, -Z], [-rx, t, 0], [rx, t, 0]], [[X, ey, Z], [X, ey, -Z], [rx, t, 0], [rx, t, 0]], [[-X, ey, -Z], [-X, ey, Z], [-rx, t, 0], [-rx, t, 0]]];
  q.forEach((p, i) => { g.face(i < 2 && rx > .01 ? p : p.slice(0, 3), c, k); g.face([[p[0][0], ey - .2, p[0][2]], [p[1][0], ey - .2, p[1][2]], p[1], p[0]], tr, { sn: 0 }); if (o.snow !== 0) snowSlope(g, p[3], p[2], p[0], p[1]); });
  g.face([[-X, ey - .2, -Z], [X, ey - .2, -Z], [X, ey - .2, Z], [-X, ey - .2, Z]], '#6d6884', { sn: 0 });
}
function chimney(g, x, z, y0, y1, c, L0, pots = 2, puff = .5) {
  g.box(x, y0, z, .62 + pots * .28, y1 - y0, .72, c, { L: L0 }); g.box(x, y1, z, .8 + pots * .28, .16, .9, '#b9b2a8', { L: L.block });
  for (let i = 0; i < pots; i++) { const px = x + (i - (pots - 1) / 2) * .42; g.cyl(px, y1 + .14, z, .15, .12, .5, '#b8694a', { seg: 7, sn: .4 }); if (i === 0 && R() < puff) { const p = g.world(px, y1 + .7, z); smoke.push([p[0], p[1], p[2], R()]); } }
}
function eaveLights(g, x0, x1, y, z, mode = 0) { const n = Math.round(Math.abs(x1 - x0) / .42); for (let i = 0; i <= n; i++) { const t = i / n, p = g.world(lerp(x0, x1, t), y - .12 - Math.abs(Math.sin(i * .8)) * .12, z); lights.push({ x: p[0], y: p[1], z: p[2], c: mode === 1 ? '#ffe2a8' : mode === 2 ? '#8fd0ff' : FAIRY[i % 5], s: .2, p: mode === 1 ? 0 : R() }); } }
function spill(g, x, z, r, a = .5, c = '#ffb456') { const p = g.world(x, 0, z); glow(p[0], p[2], r, c, a); }

// ---------------- houses, modelled on what lines the streets here
const HARL = ['#f6ddA6', '#efcf98', '#fbeccb', '#f0dcc0', '#f3d9b0', '#ecc9a4'], DOORS = ['#b3293e', '#2c5b8f', '#2f7a55', '#f0ece2', '#5c3f86', '#c9642f', '#334067'];
function house(g, kind, y) {      // origin at the middle of the plot frontage side, ground level y already pushed
  const c = pick(HARL), roof = pick(['#5b6180', '#676079', '#6f5a62', '#545d74']), lightsOn = R() < .5, dc = pick(DOORS); let w, d;
  const base = (W0, D0, h, col, La) => { g.box(0, -2, 0, W0, h + 2, D0, col, { L: La, only: 'frbl' }); g.box(0, -2, 0, W0 + .14, 2.35, D0 + .14, '#8d8798', { L: L.block, sn: .5 }); wall(g, 0, 0, W0, D0, -3, h + 2); };
  if (kind === 'flats') {           // four-in-a-block, harled, hipped slate roof
    w = 11.5; d = 8; const h = 5.6; base(w, d, h, c, L.harl); hip(g, w, d, h, 2.9, { c: roof }); chimney(g, 0, 0, h + 2, h + 4.2, '#a08e80', L.brick, 4, .7);
    onWall(g, 'f', w, d, () => { for (const s of [-1, 1]) { pane(g, s * 4.1, .95, 1.7, 1.35, { tree: R() < .4 }); pane(g, s * 4.1, 3.75, 1.7, 1.25); pane(g, s * 1.3, 3.75, .9, 1.1); door(g, s * 1.3, .3, .95, 2, pick(DOORS), { sur: pick(['#a8333f', '#7d8595', '#d9d2c4', '#4c6a8a']), wreath: R() < .5 }); } });
    onWall(g, 'l', w, d, () => { pane(g, 1.4, 3.75, 1.1, 1.2); pane(g, -1.6, .95, 1.1, 1.2); }); onWall(g, 'r', w, d, () => { pane(g, -1.4, 3.75, 1.1, 1.2); }); onWall(g, 'b', w, d, () => { for (const s of [-3.6, 3.6]) { pane(g, s, 1, 1.4, 1.2); pane(g, s, 3.75, 1.4, 1.2); } });
    if (lightsOn) eaveLights(g, -w / 2 - .3, w / 2 + .3, h - .15, d / 2 + .5, pick([0, 0, 1, 2]));
  } else if (kind === 'semi') {     // 1970s semi, brick below and render above
    w = 12; d = 7.6; const h = 5.3; g.box(0, 2.7, 0, w, 2.6, d, '#cfc9bf', { L: L.harl, only: 'frbl' }); base(w, d, 2.7, pick(['#c9977a', '#b98568', '#c7a183']), L.brick); wall(g, 0, 0, w, d, 0, h + 1);
    gable(g, w, d, h, 2.5, { c: roof, wall: '#cfc9bf', wL: L.harl }); chimney(g, 0, -.4, h + 1.4, h + 3.7, '#b7aea6', L.harl, 2, .5);
    onWall(g, 'f', w, d, () => { for (const s of [-1, 1]) { pane(g, s * 3.7, .85, 2.3, 1.4, { nx: 3, tree: R() < .45 }); pane(g, s * 4.1, 3.45, 1.7, 1.15); pane(g, s * 1.5, 3.45, 1.3, 1.15); door(g, s * 1.3, .3, .95, 2, pick(DOORS), { wreath: R() < .5 }); g.box(s * 1.3, 2.65, .5, 1.7, .14, 1.1, '#e9e5dc'); } });
    onWall(g, 'b', w, d, () => { for (const s of [-3.4, 3.4]) { pane(g, s, 1, 1.6, 1.3); pane(g, s, 3.45, 1.4, 1.15); } }); onWall(g, 'l', w, d, () => pane(g, .8, 3.45, .8, 1.1)); onWall(g, 'r', w, d, () => pane(g, -.8, 3.45, .8, 1.1));
    if (lightsOn) eaveLights(g, -w / 2, w / 2, h - .25, d / 2 + .52, pick([0, 1, 2]));
  } else if (kind === 'terrace') {
    w = 18; d = 7.4; const h = 5.4; base(w, d, h, c, L.harl); gable(g, w, d, h, 2.7, { c: roof, wall: c, wL: L.harl }); chimney(g, -4.500, 0, h + 1.8, h + 3.9, '#a08e80', L.brick, 3, .6); chimney(g, 4.500, 0, h + 1.8, h + 3.9, '#a08e80', L.brick, 3, .6);
    onWall(g, 'f', w, d, () => { for (let i = 0; i < 4; i++) { const x = -6.75 + i * 4.500, s = i % 2 ? -1 : 1; pane(g, x - s * .7, .9, 1.6, 1.35, { tree: R() < .35 }); pane(g, x - s * .7, 3.6, 1.5, 1.2); door(g, x + s * 1.3, .3, .9, 2, pick(DOORS), { wreath: R() < .5 }); pane(g, x + s * 1.2, 3.6, .8, 1.1); } });
    onWall(g, 'b', w, d, () => { for (let i = 0; i < 4; i++) { pane(g, -6.75 + i * 4.500, 1, 1.4, 1.3); pane(g, -6.75 + i * 4.500, 3.6, 1.4, 1.2); } });
    if (lightsOn) eaveLights(g, -w / 2, w / 2, h - .25, d / 2 + .52, pick([0, 1]));
  } else if (kind === 'bungalow') {
    w = 10.500; d = 8.2; const h = 2.8; base(w, d, h, c, L.harl); hip(g, w, d, h, 3, { c: roof }); chimney(g, -2.6, .3, h + 1.2, h + 3.7, '#b7aea6', L.harl, 1, .7);
    onWall(g, 'f', w, d, () => { for (const s of [-1, 1]) pane(g, s * 3.2, .8, 2.3, 1.4, { nx: 3, tree: R() < .5 }); door(g, 0, .3, 1, 2, dc, { wreath: true }); }); onWall(g, 'l', w, d, () => pane(g, 0, .95, 1.4, 1.2)); onWall(g, 'r', w, d, () => pane(g, 0, .95, 1.4, 1.2)); onWall(g, 'b', w, d, () => { pane(g, -2.6, .95, 1.6, 1.2); pane(g, 2.6, .95, 1.6, 1.2); });
    if (lightsOn) eaveLights(g, -w / 2 - .3, w / 2 + .3, h - .15, d / 2 + .52, pick([0, 1, 2]));
  } else {                          // tenement block, three storeys
    w = 17; d = 9; const h = 8.7, k = pick(['#f0d194', '#f5dca2', '#e9c78c']); base(w, d, h, k, L.harl); gable(g, w, d, h, 3, { c: roof, wall: k, wL: L.harl }); for (const x of [-5, 5]) chimney(g, x, 0, h + 2.2, h + 4.3, '#a08e80', L.brick, 4, .5);
    for (const f of ['f', 'b']) onWall(g, f, w, d, () => { for (let j = 0; j < 3; j++) for (const x of [-7, -4.700, 4.700, 7]) pane(g, x, .95 + j * 2.85, 1.5, 1.35, { tree: j === 0 && R() < .4 }); for (let j = 1; j < 3; j++) for (const x of [-2.2, 2.2]) pane(g, x, .95 + j * 2.85, 1, 1.3); if (f === 'f') door(g, 0, .3, 1.3, 2.3, dc, { wreath: true }); }); for (const f of ['l', 'r']) onWall(g, f, w, d, () => { for (let j = 0; j < 3; j++) for (const x of [-1.9, 1.9]) pane(g, x, .95 + j * 2.85, 1, 1.3); });
  }
  return { w, d };
}
function snowman(g, x, y, z, o = {}) {
  g.sph(x, y + .5, z, .62, .56, .62, SNOWC, { rings: 8, seg: 12 }); g.sph(x, y + 1.28, z, .44, .42, .44, SNOWC, { rings: 8, seg: 12 }); g.sph(x, y + 1.88, z, .32, .31, .32, SNOWC, { rings: 8, seg: 12 });
  g.push(x, y, z, o.r || 0); for (const s of [-1, 1]) g.sph(s * .11, 1.95, .29, .042, .05, .03, '#1c1a30', { seg: 6, rings: 4, sn: 0 }); g.beam([0, 1.87, .28], [0, 1.84, .66], .06, .008, '#ff8a2a', { sn: 0, em: .2 });
  for (let i = 0; i < 3; i++) g.sph(0, 1.1 + i * .16, .43 - Math.abs(i - 1) * .02, .035, .035, .03, '#1c1a30', { seg: 5, rings: 4, sn: 0 });
  for (const s of [-1, 1]) { g.beam([s * .36, 1.36, 0], [s * .98, 1.72, .1], .035, .02, '#5a3c2c', { sn: .5 }); g.beam([s * .78, 1.6, .06], [s * .92, 1.9, .02], .02, .012, '#5a3c2c', { sn: .5 }); }
  const sc = o.scarf || pick(['#d2364b', '#2f8a5a', '#3567b5', '#e0912f']); g.cyl(0, 1.56, 0, .34, .3, .16, sc, { seg: 12, sn: 0, L: L.knit }); g.box(.2, 1.12, .33, .15, .5, .07, sc, { sn: 0, L: L.knit });
  if (o.hat === 'roman') { g.sph(0, 2.0, 0, .36, .33, .36, '#d9a441', { p1: 1.7, sn: 0, em: .15 }); g.box(0, 2.22, 0, .1, .42, .74, '#c8283c', { sn: 0 }); for (const s of [-1, 1]) g.box(s * .3, 1.72, .1, .05, .34, .2, '#d9a441', { sn: 0 }); }
  else { g.cyl(0, 2.1, 0, .42, .42, .05, '#26233f', { seg: 12, sn: .3 }); g.cyl(0, 2.14, 0, .27, .25, .42, '#26233f', { seg: 12, sn: .6 }); g.cyl(0, 2.17, 0, .28, .275, .09, '#d2364b', { seg: 12, sn: 0 }); }
  g.pop(); const p = g.world(x, y, z); post(p[0], p[2], .6, p[1] + 2.2);
}
function car(g, c) {                                               // parked and snowed in; faces local +z
  const b = { sn: .8 }; g.box(0, .34, 0, 1.76, .56, 4.1, c, b); g.box(0, .5, 2.02, 1.6, .34, .16, c, b);
  const y = .9, h = .62, z0 = -1.55, z1 = 1.0, t0 = -1.15, t1 = .35, w = .84, v = .66;
  g.face([[-w, y, z1], [w, y, z1], [v, y + h, t1], [-v, y + h, t1]], '#46568c', { sn: .15, em: .1 }); g.face([[w, y, z0], [-w, y, z0], [-v, y + h, t0], [v, y + h, t0]], '#46568c', { sn: .15, em: .1 });
  g.face([[w, y, z1], [w, y, z0], [v, y + h, t0], [v, y + h, t1]], '#3b4779', { sn: 0, em: .1 }); g.face([[-w, y, z0], [-w, y, z1], [-v, y + h, t1], [-v, y + h, t0]], '#3b4779', { sn: 0, em: .1 });
  g.box(0, y + h, (t0 + t1) / 2, v * 2 + .06, .17, t1 - t0 + .1, SNOWC); g.box(0, .9, 1.55, 1.5, .1, .95, SNOWC);
  for (const s of [-1, 1]) for (const z of [-1.28, 1.3]) { g.push(s * .84, .34, z, s > 0 ? Math.PI / 2 : -Math.PI / 2); for (let i = 0; i < 1; i++) { const p = []; for (let k = 0; k < 12; k++) { const a = -k / 12 * TAU; p.push([Math.sin(a) * .34, Math.cos(a) * .34, .07]); } g.face(p, '#23223a', { sn: 0 }); g.face(p.map(q => [q[0] * .55, q[1] * .55, .08]), '#a9b0cc', { sn: 0 }); } g.pop(); }
  for (const s of [-1, 1]) { g.sph(s * .62, .66, 2.08, .16, .12, .05, '#f4f0dd', { seg: 8, rings: 5, sn: 0, em: .25 }); g.box(s * .7, .6, -2.06, .26, .18, .05, '#c42739', { sn: 0, em: .3 }); }
  wall(g, 0, 0, 1.8, 4.2, -.5, 1.5);
}
const BINS = ['#2f4ba0', '#7a4a2c', '#2f7a46', '#4d5168'];
function bins(g0, x, z, n) { const g = g0.fine; for (let i = 0; i < n; i++) { const X = x + i * .72; g.box(X, 0, z, .56, .95, .6, BINS[(i + Math.floor(R() * 4)) % 4], { sn: .3 }); g.box(X, .95, z + .02, .62, .14, .68, SNOWC); } }
// low garden wall or hedge along local x, dipping with the ground
function edge(g, x0, x1, z, kind) {
  const n = Math.max(1, Math.round(Math.abs(x1 - x0) / 3)); if (Math.abs(x1 - x0) < .5) return;
  for (let i = 0; i < n; i++) {
    const a = lerp(x0, x1, i / n), b = lerp(x0, x1, (i + 1) / n), m = (a + b) / 2, p = g.world(m, 0, z), y = H(p[0], p[2]) - p[1], w = b - a;
    if (kind === 'wall') { g.box(m, y - 1.4, z, w + .02, 2.15, .26, '#a5876f', { L: L.brick }); g.box(m, y + .75, z, w + .08, .13, .4, SNOWC); }
    else if (kind === 'hedge') { g.box(m, y - 1.2, z, w + .02, 2.1, .7, '#2c5f4a', { sn: .5, L: L.harl }); for (let k = 0; k < 3; k++) g.fine.sph(lerp(a, b, (k + .5) / 3), y + .9, z, w / 5, .2 + R() * .1, .46, SNOWC, { seg: 7, rings: 4, p1: 1.7 }); }
    else { for (let k = 0; k < 4; k++) g.fine.box(lerp(a, b, k / 4), y - 1.4, z, .08, 2.4, .08, '#3a4163', { sn: .3, only: 'flrt' }); g.box(m, y + .85, z, w, .07, .07, '#3a4163', { sn: .9 }); g.box(m, y + .35, z, w, .05, .05, '#3a4163', { sn: .9 }); }
    wall(g, m, z, w, kind === 'hedge' ? .8 : .34, y - .5, y + (kind === 'hedge' ? 1.1 : .92));
  }
}
const homes = [];
function plot(road, s, side, kind) {
  const q = road.path.at(s), nx = -q.dz * side, nz = q.dx * side, dep = kind === 'bungalow' ? 8.2 : kind === 'tenement' ? 9 : 7.8, wid = { flats: 11.5, semi: 12, terrace: 18, bungalow: 10.500, tenement: 17 }[kind];
  const set = kind === 'tenement' ? 5.5 : 7.2, off = road.w / 2 + 2.2 + set + dep / 2, x = q.x + nx * off, z = q.z + nz * off, rad = Math.max(wid, dep) / 2 + .8;
  if (x > 545 || (x > 404 && z > 30) || x < W.x + 14 || z < -610 || z > 112 || (road.n === 'Farm Road' && z < -466)) return false;
  if (!free(x, z, rad)) return false;
  for (const p of PADS) if (rect(p, x, z) < rad + .5) return false;
  if (roadGap(x, z, road) < rad * .82 + 2.4) return false; const own = road.path.near(x, z); if (own.d < off - 1.2) return false;
  const b = BURN.near(x, z, 40); if (b && b.d < rad + 6) return false;
  const ry = Math.atan2(-nx, -nz), cr = Math.cos(ry), sr = Math.sin(ry); let y = -1e9, lo = 1e9; for (const [a, c] of [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, 0]]) { const h = H(x + a * wid / 2 * cr + c * dep / 2 * sr, z - a * wid / 2 * sr + c * dep / 2 * cr); y = Math.max(y, h); lo = Math.min(lo, h); }
  y = Math.max(lo + (y - lo) * .55, H(x + sr * dep / 2, z + cr * dep / 2) - .15);
  taken.push([x, z, rad]); const g = tile(x, z); g.push(x, y, z, ry); doorKind = kind; house(g, kind, y); doorKind = null;
  // garden: path to the door, wall along the pavement
  const fz = dep / 2 + set, half = Math.min(wid / 2 + 1.4, 9.4), kindE = pick(['wall', 'wall', 'hedge', 'fence']), dx = kind === 'terrace' || kind === 'bungalow' || kind === 'tenement' ? 0 : pick([-1.3, 1.3]);
  const a = g.world(dx, 0, dep / 2), b2 = g.world(dx, 0, fz + 1); line(mg, [[a[0], a[2]], [b2[0], b2[2]]], '#0c0', 1.5);
  edge(g, -half, dx - .9, fz, kindE); edge(g, dx + .9, half, fz, kindE);
  const gy = (lx, lz) => { const p = g.world(lx, 0, lz); return H(p[0], p[2]) - p[1]; };
  if (R() < .2) { const X = (dx > 0 ? -1 : 1) * 3.6, Z = dep / 2 + set * .55; snowman(g, X, gy(X, Z) - .05, Z, { r: R() - .5 }); }
  if (R() < .45) { g.push(0, gy(half - 1.5, dep / 2 + .8), 0); bins(g, half - 2.4, dep / 2 + .7, 1 + Math.floor(R() * 3)); g.pop(); }
  spill(g, 0, dep / 2 + 1.5, 8.5, .32); spill(g, 0, -dep / 2 - 1, 5.5, .14); g.pop();
  if (R() < .3) { const o2 = road.w / 2 - .2, s2 = s + 4, q2 = road.path.at(s2), X = q2.x + -q2.dz * side * o2, Z = q2.z + q2.dx * side * o2; if (roadGap(X, Z, road) > 6 && s2 < road.path.len - 8) { const g2 = tile(X, Z); g2.push(X, H(X, Z) - .03, Z, Math.atan2(q2.dx, q2.dz) + (R() < .5 ? Math.PI : 0)); car(g2, pick(['#b3293e', '#2c5b8f', '#d9dde8', '#38405e', '#5f8f7a', '#e3b23c'])); g2.pop(); } }
  homes.push([x, z]); return true;
}
