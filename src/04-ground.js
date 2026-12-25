// ============================================================ the ground plan
// Real street positions (OpenStreetMap), measured on the map and scaled by 0.56 so the village is a comfortable walk.
// x runs east, z runs south, and (0,0) is where Chapel Road meets Dumbarton Road.
bar(.12, 'Laying out the streets…'); await tick();
const ROADS = [
  { n: 'Dumbarton Road', w: 8, main: 1, p: [[-262, 82], [-232, 71], [-188, 57], [-143, 45], [-76, 27], [-40, 18], [0, 4], [28, -8], [60, -26], [104, -52], [126, -65], [160, -84], [199, -98], [260, -113], [305, -124], [362, -130]] },
  { n: 'Chapel Road', w: 6, p: [[0, 4], [-14, -39], [-31, -90], [-46, -135]] },
  { n: 'Beeches Road', w: 6.4, h: 1, p: [[-262, -156], [-232, -152], [-176, -146], [-120, -141], [-46, -135], [-8, -129], [25, -122], [70, -110], [95, -95], [111, -76], [116, -59]] },
  { n: 'Duntiglennan Road', w: 5.4, p: [[26, -122], [34, -94], [48, -58], [60, -26]] },
  { n: 'Farm Road', w: 5.8, h: 1, p: [[-10, -130], [-8, -214], [-6, -298], [-14, -343], [-34, -388], [-44, -402]] },
  { n: 'Hillend Crescent', w: 5.4, h: 1, p: [[-138, -143], [-133, -178], [-122, -206], [-87, -230], [-48, -236], [-8, -237]] },
  { n: 'Craigielea Road', w: 5.6, h: 1, p: [[-262, -222], [-232, -224], [-204, -229], [-182, -250], [-158, -272], [-109, -290], [-60, -297], [-6, -300]] },
  { n: 'Glenhead Crescent', w: 5.4, h: 1, p: [[-6, -276], [40, -279], [82, -279], [106, -293], [128, -313], [190, -350], [262, -396]] },
  { n: 'Braehead Avenue', w: 5.2, h: 1, p: [[128, -313], [152, -272], [182, -222]] },
  { n: 'Braehead Road', w: 5.4, h: 1, p: [[53, -226], [120, -224], [182, -221], [266, -213]] },
  { n: 'Antonine Gardens', w: 5.4, h: 1, p: [[95, -95], [108, -116], [128, -129], [160, -139], [244, -154], [322, -166]] },
  { n: 'Roman Road', w: 5.8, h: 2, p: [[199, -98], [210, -74], [218, -52], [213, -24], [216, 10], [230, 44], [240, 98]] },
  { n: 'Morrison Street', w: 5.4, p: [[-69, 25], [-75, -2], [-84, -13], [-110, -34], [-122, -48]] },
  { n: 'Auchentoshan Avenue', w: 5.6, h: 1, p: [[-121, -141], [-120, -90], [-122, -48], [-150, 2], [-172, 52]] },
  { n: 'Old Street', w: 5.4, h: 1, p: [[-62, 23], [-57, 58], [-50, 98]] },
  { n: 'William Street', w: 5.2, p: [[60, -26], [66, -8], [58, 12], [56, 50], [58, 98]] },
  { n: 'Redmoss Road', w: 5.2, h: 1, p: [[-204, -229], [-208, -190], [-206, -149]] },
  { n: 'Carleith Avenue', w: 5.2, h: 1, p: [[-176, -146], [-172, -112], [-190, -74], [-226, -40], [-188, 57]] }
];
function curve(pts, step = 5) {                                   // Catmull-Rom through the surveyed points
  const o = []; const g = i => pts[clamp(i, 0, pts.length - 1)];
  for (let i = 0; i < pts.length - 1; i++) {
    const a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2), n = Math.max(1, Math.round(Math.hypot(c[0] - b[0], c[1] - b[1]) / step));
    for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t, f = q => .5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t2 + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t3); o.push([f(0), f(1)]); }
  }
  o.push(pts[pts.length - 1].slice()); return o;
}
class Path {
  constructor(p, step) {
    this.p = curve(p, step); this.s = [0]; for (let i = 1; i < this.p.length; i++) this.s.push(this.s[i - 1] + Math.hypot(this.p[i][0] - this.p[i - 1][0], this.p[i][1] - this.p[i - 1][1]));
    this.len = this.s[this.s.length - 1]; const X = this.p.map(q => q[0]), Z = this.p.map(q => q[1]); this.b = [Math.min(...X), Math.max(...X), Math.min(...Z), Math.max(...Z)];
  }
  at(s) {
    s = clamp(s, 0, this.len); let i = 1; while (i < this.s.length - 1 && this.s[i] < s) i++;
    const a = this.p[i - 1], b = this.p[i], l = this.s[i] - this.s[i - 1] || 1, t = (s - this.s[i - 1]) / l, dx = (b[0] - a[0]) / l, dz = (b[1] - a[1]) / l;
    return { x: lerp(a[0], b[0], t), z: lerp(a[1], b[1], t), dx, dz, i: i - 1, t };
  }
  near(x, z, lim = 1e9) {
    if (x < this.b[0] - lim || x > this.b[1] + lim || z < this.b[2] - lim || z > this.b[3] + lim) return null;
    let bd = 1e18, bi = 0, bt = 0; const p = this.p;
    for (let i = 0; i < p.length - 1; i++) {
      const ax = p[i][0], az = p[i][1], ex = p[i + 1][0] - ax, ez = p[i + 1][1] - az, t = clamp(((x - ax) * ex + (z - az) * ez) / (ex * ex + ez * ez || 1)), qx = ax + ex * t - x, qz = az + ez * t - z, d = qx * qx + qz * qz;
      if (d < bd) { bd = d; bi = i; bt = t; }
    }
    const d = Math.sqrt(bd); return d > lim ? null : { d, i: bi, t: bt, s: lerp(this.s[bi], this.s[bi + 1], bt) };
  }
}
for (const r of ROADS) r.path = new Path(r.p);
const MAIN = ROADS[0].path;
const BURN = new Path([[372, -112], [348, -106], [318, -100], [288, -88], [256, -72], [224, -60], [180, -44], [150, -34], [133, -24], [128, -8], [138, 16], [143, 40], [136, 66], [124, 100], [120, 160]]);
const FOOT = [                                                    // trodden paths through the parks and grounds
  [[230, -46], [248, -44], [262, -38], [282, -42], [300, -30], [312, -12], [318, 4]], [[262, -38], [286, -56], [310, -60]], [[236, -36], [232, -14]],
  [[-33, -86], [-24, -87], [-14, -89]], [[-60, -330], [-90, -345], [-120, -362], [-134, -378]], [[-16, -346], [-40, -338], [-60, -330]], [[-90, -345], [-104, -324], [-132, -318], [-150, -330]],
  [[8, 12], [18, 21]], [[42, -122], [44, -134]], [[116, -59], [122, -46], [146, -52], [176, -62], [214, -66]], [[66, -8], [96, -14], [122, -46]]
].map(p => new Path(p, 4));
const PADS = [                                                    // level ground: x, z, half width, half depth, turn, blend
  [3, -96, 27, 20, -1.247, 12], [-46, 6, 24, 7, .3, 6], [-20, -1, 8, 7, .3, 6], [-87, 17, 8, 8, .26, 6], [18, 22, 11, 10, 0, 8], [2, 62, 26, 17, 0, 9], [92, 50, 15, 24, 0, 9],
  [39, -150, 27, 17, -.22, 8], [-60, -78, 18, 24, -.32, 9], [60, -82, 10, 12, .35, 6], [174, -8, 15, 12, .2, 6], [240, -12, 12, 11, 0, 8], [-101, 48, 9, 9, .26, 6], [286, -58, 12, 10, 0, 7], [-74, -404, 16, 12, 0, 9], [318, 6, 10, 9, 0, 9], [99, -66, 8, 7, .55, 6]
].map(([x, z, hw, hd, r, b]) => ({ x, z, hw, hd, c: Math.cos(r), s: Math.sin(r), b, r }));

function wild(x, z) {                                             // the lie of the land before anyone built on it
  let h = 30 * smooth((-z - 10) / 430) + 2.4 * noise(x / 70 + 9, z / 70) - 1.2 + .7 * noise(x / 21, z / 21 + 5);
  const gx = (x - 318) / 58, gz = (z - 8) / 52; h += 19 * Math.exp(-(gx * gx + gz * gz));           // Golden Hill
  const sx = (x + 136) / 34, sz = (z + 392) / 30; h += 15 * Math.exp(-(sx * sx + sz * sz));         // the sledging brae
  h -= 4 * smooth((z - 20) / 100);
  const b = BURN.near(x, z, 60); if (b) h -= 2.2 * Math.exp(-(b.d * b.d) / 500);
  return h;
}
const bedAt = s => lerp(-.2, -7.4, clamp(s / BURN.len));
for (const r of ROADS) {
  const h = r.path.p.map(q => wild(q[0], q[1])), o = h.slice();
  for (let k = 0; k < 4; k++) for (let i = 1; i < h.length - 1; i++) o[i] = (o[i - 1] + o[i] * 2 + o[i + 1]) / 4;
  r.path.h = o;
}
for (const p of PADS) p.y = (wild(p.x, p.z) + wild(p.x + p.hw * .6, p.z) + wild(p.x - p.hw * .6, p.z)) / 3;
const rect = (p, x, z) => { const dx = x - p.x, dz = z - p.z, lx = dx * p.c - dz * p.s, lz = dx * p.s + dz * p.c; return Math.hypot(Math.max(0, Math.abs(lx) - p.hw), Math.max(0, Math.abs(lz) - p.hd)); };
const BRIDGE = (() => { const p = ROADS.find(r => r.n === 'Roman Road').path; let b = 1e9, bs = 0; for (let s = 0; s < p.len; s += .5) { const q = p.at(s), n = BURN.near(q.x, q.z); if (n.d < b) { b = n.d; bs = s; } } const q = p.at(bs), y = lerp(p.h[q.i], p.h[q.i + 1], q.t); return { x: q.x, z: q.z, r: Math.atan2(q.dx, q.dz), y: y + .15, hw: 3.6, hl: 8.5 }; })();
function groundPlan(x, z) {
  let h = wild(x, z);
  for (const p of PADS) { const d = rect(p, x, z); if (d < p.b) h = lerp(p.y, h, smooth(d / p.b)); }
  let sw = 0, sh = 0, mw = 0;
  for (const r of ROADS) { const n = r.path.near(x, z, r.w / 2 + 13); if (!n) continue; const w = 1 - smooth((n.d - r.w / 2 - 2.2) / 10.5); if (w <= 0) continue; const y = lerp(r.path.h[n.i], r.path.h[n.i + 1], n.t), q = w * w / (1 + n.d * n.d * .15) + 1e-6; sw += q; sh += q * y; if (w > mw) mw = w; }
  if (sw) h = lerp(h, sh / sw, mw);
  const b = BURN.near(x, z, 14); if (b) h = lerp(Math.min(h, bedAt(b.s)), h, smooth((b.d - 2.7) / 5.6));
  return h;
}
bar(.2, 'Shaping the hills…'); await tick();
const HG = new Float32Array((HN + 1) * (HN + 1));
for (let j = 0; j <= HN; j++) { for (let i = 0; i <= HN; i++) HG[j * (HN + 1) + i] = groundPlan(W.x + i * HC, W.z + j * HC); if (j % 64 === 63) { bar(.2 + .12 * j / HN); await tick(); } }
function H(x, z) {                                                // exactly the triangle the renderer draws
  const fx = clamp((x - W.x) / HC, 0, HN - .001), fz = clamp((z - W.z) / HC, 0, HN - .001), i = fx | 0, j = fz | 0, u = fx - i, v = fz - j, k = j * (HN + 1) + i;
  const a = HG[k], b = HG[k + 1], c = HG[k + HN + 1], d = HG[k + HN + 2];
  return u + v < 1 ? a + (b - a) * u + (c - a) * v : d + (c - d) * (1 - u) + (b - d) * (1 - v);
}
const slope = (x, z) => [(H(x + .8, z) - H(x - .8, z)) / 1.6, (H(x, z + .8) - H(x, z - .8)) / 1.6];
{ const d = new Uint16Array(HG.length); for (let i = 0; i < d.length; i++) d[i] = THREE.DataUtils.toHalfFloat(HG[i]);
  const t = new THREE.DataTexture(d, HN + 1, HN + 1, THREE.RedFormat, THREE.HalfFloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; U.uGH.value = t; }

{ // ground mesh in 64 tiles
  const n = 32, nx = (i, j) => { const g = (a, b) => HG[clamp(b, 0, HN) * (HN + 1) + clamp(a, 0, HN)], v = [g(i - 1, j) - g(i + 1, j), 2 * HC, g(i, j - 1) - g(i, j + 1)], l = Math.hypot(...v); return v.map(q => q / l); };
  const idx = []; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, c = a + n + 1; idx.push(a, c, a + 1, a + 1, c, c + 1); }
  for (let cj = 0; cj < HN / n; cj++) for (let ci = 0; ci < HN / n; ci++) {
    const P = [], N = []; for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) { const a = ci * n + i, b = cj * n + j; P.push(W.x + a * HC, HG[b * (HN + 1) + a], W.z + b * HC); N.push(...nx(a, b)); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(idx);
    const m = new THREE.Mesh(g, M.land); m.receiveShadow = true; m.matrixAutoUpdate = false; outdoors.add(m);
  }
}
{ // the country beyond: Kilpatrick Hills to the north, the Clyde plain to the south
  const cx = W.x + W.size / 2, cz = W.z + W.size / 2, A = 120, Rr = [300, 325, 380, 460, 560, 690, 840, 1000, 1180, 1400, 1650], P = [], I = [];
  Rr.forEach((r, j) => { for (let i = 0; i <= A; i++) {
    const a = i / A * TAU, sq = 1 / Math.max(Math.abs(Math.sin(a)), Math.abs(Math.cos(a))), rr = r * lerp(sq, 1, clamp((j - 1) / 6)), x = cx + Math.sin(a) * rr, z = cz - Math.cos(a) * rr, north = Math.cos(a);
    let y = groundPlan(clamp(x, W.x, W.x + W.size), clamp(z, W.z, W.z + W.size)); const f = smooth((rr - 330) / 620);
    const hill = (95 + 85 * noise(a * 3.2 + 20, r / 330) + 38 * noise(a * 9 + 4, r / 160)) * smooth((north + .22) / .75);
    y = lerp(y, hill + 8 * noise(a * 6, r / 200) - 10 * (north < 0 ? 1 : 0), f); if (j === 0) y -= 3; P.push(x, y, z); } });
  for (let j = 0; j < Rr.length - 1; j++) for (let i = 0; i < A; i++) { const a = j * (A + 1) + i, b = a + A + 1; I.push(a, a + 1, b, a + 1, b + 1, b); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(I); g.computeVertexNormals();
  const m = new THREE.Mesh(g, M.far); m.frustumCulled = false; outdoors.add(m);
}

// --- painted ground: roads (red), pavements and paths (green), tyre tracks and pitch lines (blue)
const mask = document.createElement('canvas'); mask.width = mask.height = 2048; const mg = mask.getContext('2d');
mg.fillStyle = '#000'; mg.fillRect(0, 0, 2048, 2048); mg.scale(2048 / W.size, 2048 / W.size); mg.translate(-W.x, -W.z); mg.lineCap = mg.lineJoin = 'round'; mg.globalCompositeOperation = 'lighter';
const line = (g, p, c, w, off = 0) => { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); p.forEach((q, i) => { let x = q[0], z = q[1]; if (off) { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; x += -(b[1] - a[1]) / l * off; z += (b[0] - a[0]) / l * off; } i ? g.lineTo(x, z) : g.moveTo(x, z); }); g.stroke(); };
for (const r of ROADS) { line(mg, r.path.p, '#0f0', r.w + 4.6); }
for (const f of FOOT) line(mg, f.p, '#0d0', 2.1);
for (const r of ROADS) { line(mg, r.path.p, '#f00', r.w); }
for (const r of ROADS) for (const o of r.main ? [-2.9, -1.25, 1.25, 2.9] : [-.95, .95]) line(mg, r.path.p, r.main ? '#00f' : '#00c', r.main ? .95 : .7, o);
const yard = (x, z, w, d, r, c) => { mg.save(); mg.translate(x, z); mg.rotate(-r); mg.fillStyle = c; mg.fillRect(-w / 2, -d / 2, w, d); mg.restore(); };
const pitch = (x, z, w, d, r) => { mg.save(); mg.translate(x, z); mg.rotate(-r); mg.strokeStyle = '#00d'; mg.lineWidth = .42; mg.strokeRect(-w / 2, -d / 2, w, d); mg.beginPath(); mg.moveTo(0, -d / 2); mg.lineTo(0, d / 2); mg.stroke(); mg.beginPath(); mg.arc(0, 0, d * .15, 0, TAU); mg.stroke(); for (const s of [-1, 1]) mg.strokeRect(s > 0 ? w / 2 - w * .15 : -w / 2, -d * .3, w * .15, d * .6); mg.restore(); };

// --- lamplight painted from above; every surface in the village reads it
const lmC = document.createElement('canvas'); lmC.width = lmC.height = 1024; const lg = lmC.getContext('2d');
lg.fillStyle = '#000'; lg.fillRect(0, 0, 1024, 1024); lg.scale(1024 / W.size, 1024 / W.size); lg.translate(-W.x, -W.z); lg.globalCompositeOperation = 'lighter';
function glow(x, z, r, c, a = 1, g = lg) { const q = g.createRadialGradient(x, z, 0, x, z, r), k = new THREE.Color(c), h = f => `rgba(${k.clone().convertLinearToSRGB().toArray().map(v => Math.round(v * 255)).join()},${f * a})`; q.addColorStop(0, h(.95)); q.addColorStop(.22, h(.66)); q.addColorStop(.5, h(.28)); q.addColorStop(.78, h(.07)); q.addColorStop(1, h(0)); g.fillStyle = q; g.fillRect(x - r, z - r, r * 2, r * 2); }

// ============================================================ things you can bump into
const grid = new Map(); const GS = 8, gk = (i, j) => i * 100003 + j;
function solid(c) { const e = c.r !== undefined ? c.r : Math.hypot(c.hw, c.hd); for (let i = Math.floor((c.x - e) / GS); i <= Math.floor((c.x + e) / GS); i++) for (let j = Math.floor((c.z - e) / GS); j <= Math.floor((c.z + e) / GS); j++) { const k = gk(i, j); let a = grid.get(k); if (!a) grid.set(k, a = []); a.push(c); } return c; }
const near = (x, z) => grid.get(gk(Math.floor(x / GS), Math.floor(z / GS))) || [];
// box collider in the builder's current space
function wall(g, x, z, w, d, y0, y1, r = 0) { const p = g.world(x, 0, z), a = Math.atan2(g.t[4], g.t[3]) + r; return solid({ x: p[0], z: p[2], hw: w / 2, hd: d / 2, c: Math.cos(a), s: Math.sin(a), y0: p[1] + y0, y1: p[1] + y1 }); }
const post = (x, z, r, y1) => solid({ x, z, r, y0: -50, y1 });
function inBox(c, x, z, pad) { if (c.r !== undefined) return Math.hypot(x - c.x, z - c.z) < c.r + pad; const dx = x - c.x, dz = z - c.z; return Math.abs(dx * c.c - dz * c.s) < c.hw + pad && Math.abs(dx * c.s + dz * c.c) < c.hd + pad; }

// static scenery is gathered into 80-unit tiles so whatever is off screen is skipped
const tiles = new Map();
const tile = (x, z) => { const k = Math.floor((x - W.x) / 80) * 100 + Math.floor((z - W.z) / 80); let t = tiles.get(k); if (!t) tiles.set(k, t = new Geo()); return t; };
const taken = [];                                                 // circles already built on
const free = (x, z, r) => taken.every(t => Math.hypot(t[0] - x, t[1] - z) > t[2] + r);
const roadGap = (x, z, skip) => { let m = 1e9; for (const r of ROADS) if (r !== skip) { const n = r.path.near(x, z, 40); if (n) m = Math.min(m, n.d - r.w / 2); } return m; };
