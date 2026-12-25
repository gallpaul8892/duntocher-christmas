// ============================================================ the ground plan
// Street centre lines come straight from OpenStreetMap survey data, at 0.71 game units to the metre so the village is a comfortable walk.
// x runs east, z runs south, and (0,0) is where Chapel Road meets Dumbarton Road.
bar(.12, 'Laying out the streets…'); await tick();
const ROADS = [
  { n: 'Dumbarton Road', w: 8, main: 1, p: [[-282.8, 83.6], [-275.5, 57.4], [-249.7, 56.6], [-218.2, 53.4], [-172.4, 47.5], [-123.5, 38.9], [-81.8, 30.4], [-69.1, 27.4], [-41.9, 19.4], [13.2, -0.4], [28.8, -7.9], [61.7, -25.4], [116.7, -60], [167.2, -85], [198.4, -96.5], [224.7, -103.7], [310.2, -124.1], [329.3, -127.3], [342.7, -127.7], [352.9, -126.8], [417.3, -108.6], [464.7, -96.7], [521, -87.4], [580.200, -66]] },
  { n: 'Breval Crescent', w: 6.4, p: [[-4, -275.5], [45.7, -276.5], [76.7, -281.9], [103.2, -295.6], [126, -314.2], [141.1, -329.7], [183.5, -356.1], [283.1, -412.9], [303.1, -422.4], [322.2, -429.4], [337.8, -434], [365.2, -440.7], [387.9, -442.2]] },
  { n: 'Farm Road', w: 6.2, p: [[-11, -129.3], [-10.3, -211.2], [-6.3, -237.7], [-4, -275.5], [-5.7, -301.7], [-8.8, -331.5], [-12, -341.4], [-45.4, -402.8], [-55.9, -438.8], [-74.7, -510.7], [-92, -511]] },
  { n: 'Beeches Road', w: 6.4, p: [[-472.6, -157.3], [-451.5, -160.2], [-421.3, -162.6], [-346.6, -161], [-262.5, -151.1], [-201.3, -147.6], [-139.3, -141.2], [-70.7, -135.3], [-35.5, -134.5], [-11, -129.3], [67, -109.9], [79.2, -104.3], [89.5, -97.3], [97, -89.3], [104.3, -80], [116.7, -60]] },
  { n: 'Cochno Road', w: 7, p: [[521, -87.4], [535.4, -122.6], [537.6, -130.7], [537.3, -139], [517.1, -204.1], [471.3, -371.8], [464.2, -399.7], [429.2, -557.4], [426.2, -566.7], [414.8, -587.6], [401.6, -615.8], [397.8, -628.6], [395.7, -645.8], ...EAST.cochno] },
  { n: 'Chapel Road', w: 6, p: [[-46.7, -135.2], [1.3, 4.1]] },
  { n: 'Roman Road', w: 5.8, p: [[198.4, -96.5], [218.5, -51.1], [218.8, -44.8], [210.8, -13.7], [209.3, -2.5], [209.8, 2.2], [212.9, 12.8], [218.6, 24.4], [228, 38.2], [231.1, 46.9], [231.6, 51.8], [232, 115.1]] },
  { n: 'Craigielea Road', w: 6, p: [[-5.7, -301.7], [-62.9, -294.8], [-131, -290.2], [-150.6, -282.4], [-159.6, -275.7], [-182.1, -250], [-193.2, -241.1], [-205, -234.3], [-215.5, -229.8], [-228.3, -226], [-280.7, -225.2], [-295.4, -226.5], [-386.3, -240], [-423.8, -236.5], [-449.5, -219.3], [-465.7, -194.5]] },
  { n: 'Duntiglennan Road', w: 5.4, p: [[27.7, -120], [25.3, -107.8], [57.2, -34.3], [61.7, -25.4]] },
  { n: 'Great Western Road', w: 13, big: 1, p: [[-600, -5.1], [-542.4, -0.3], [-489.1, 9.9], [-435.9, 22.6], [-395.9, 33.7], [-364.9, 44], [-329.4, 59], [-289.5, 80.4], [-254, 103.4], [-169.7, 172.3]] },
  ...EAST.main,
  { n: 'Glenhead Crescent', w: 5.4, p: [[183.5, -356.1], [160.1, -395.1], [119, -371.6], [63.7, -330.5], [44.6, -328.4], [40, -336.8], [27.3, -376.2], [4.6, -416], [-5.1, -449.1]] },
  { n: 'Mirren Drive', w: 5.4, p: [[-45.4, -402.8], [-67.2, -396.4], [-88.4, -394.2], [-146, -395], [-216.2, -390.4], [-223.2, -388.1], [-232.9, -380.6], [-235.1, -364.9], [-228.8, -345.9], [-220.6, -334.8], [-199.1, -330.5], [-152.5, -337.2], [-105.6, -335.3], [-83.1, -342.5]] },
  { n: 'Mirren Drive', w: 5.4, p: [[-88.4, -394.2], [-87.7, -372.9], [-82.8, -355.3], [-83.1, -342.5], [-58.8, -339]] },
  { n: 'Hillcrest Avenue', w: 5.4, p: [[209.3, -370.5], [230.9, -333.8], [231.9, -329.8], [230.9, -325.9], [228, -323.3], [179.3, -292.6], [162.8, -277]] },
  { n: 'Greenside Road', w: 5.4, p: [[395.7, -351.3], [383.8, -397.9], [387.9, -442.2], [375.2, -500.1], [369.9, -512], [360.9, -525.2], [338.7, -549.4]] },
  { n: 'Duncombe Avenue', w: 5.4, p: [[301.9, -506.8], [316.7, -529.4], [338.7, -549.4], [352.5, -560.5], [414.8, -587.6]] },
  { n: 'Hillend Crescent', w: 5.4, p: [[-6.3, -237.7], [-68.6, -234.1], [-93.3, -228.2], [-104.4, -221.4], [-123.7, -203], [-133.6, -183.4], [-139.3, -141.2]] },
  { n: 'Braehead Crescent', w: 5.4, p: [[202.7, -307.4], [225.6, -270], [229.6, -262.8], [233.7, -253.3], [237.2, -240.4], [237.9, -231.9], [237.2, -215.2]] },
  { n: 'Braehead Road', w: 5.4, p: [[53.8, -225.5], [186.2, -218.8], [237.2, -215.2], [267.3, -213.8]] },
  { n: 'Braehead Avenue', w: 5.4, p: [[126, -314.2], [162.8, -277], [181.4, -253.5], [184.5, -245.1], [186.2, -218.8]] },
  { n: 'Antonine Gardens', w: 5.4, p: [[89.5, -97.3], [104.4, -116.9], [110.2, -122.1], [125.8, -131.5], [136.2, -134.1], [142.9, -134.7], [171.8, -134.7], [175.7, -135.3], [229.8, -155.9], [238.7, -157.7], [293.1, -163.5], [302.4, -163.5], [311.3, -162.1], [331.4, -156.9]] },
  { n: 'Morrison Street', w: 5.4, p: [[-134.1, -53.1], [-77.7, -6.7], [-74.7, -1.1], [-69.1, 27.4]] },
  { n: 'Auchentoshan Avenue', w: 5.4, p: [[-121.5, -139.7], [-121.2, -92.7], [-122, -74.2], [-134.1, -53.1], [-178.1, 11.9], [-172.4, 47.5]] },
  { n: 'Old Street', w: 5.4, p: [[-69.1, 27.4], [-56.3, 98.4], [-53, 112]] },
  { n: 'William Street', w: 5.4, p: [[62, -25], [64.5, -11.5], [65, -3], [57, 9.5], [50.5, 18], [51.3, 59.7], [56, 112]] },
  { n: 'Redmoss Road', w: 5.4, p: [[-337.8, -233.2], [-346.6, -161]] },
  { n: 'Carleith Avenue', w: 5.4, p: [[-201.3, -147.6], [-204.5, -118.3], [-217.3, -98.6], [-234, -88], [-335.7, -73.1], [-354.4, -77.4], [-365.2, -83.4], [-376.9, -93.7], [-386.7, -109.7], [-394.9, -141.5]] },
  { n: 'Roman Hill Road', w: 5.4, p: [[267, -458], [274.8, -430], [295, -394.7], [315.5, -364.8], [331, -353.7], [350.2, -342], [363.1, -339.6], [369.1, -341.1], [425.5, -362.4], [471.3, -371.8]] },
  { n: 'Westburn Crescent', w: 5.4, p: [[296.1, -511.2], [310.1, -500], [321.3, -487.6], [332.5, -460.8], [338.1, -436.7]] },
  { n: 'Craighirst Drive', w: 5.4, p: [[-52.2, -438.9], [-28.7, -446.2], [-5.2, -456.8], [24.5, -477.6]] },
  { n: 'Heather Avenue', w: 5.4, p: [[8.8, -416], [76.6, -449.6]] },
  { n: 'Birny Hill Court', w: 5.4, p: [[66.5, -393.6], [88.9, -407.6], [125.3, -426]] },
  { n: 'Cochno Brae', w: 5.4, p: [[441.7, -511.2], [517.3, -527.4], [526.8, -539.2], [531.3, -558.8], [529.6, -577.2]] },
  { n: 'Cochno Gardens', w: 5.4, p: [[458.5, -437.2], [492.1, -446.8], [507.8, -456.3], [506.1, -472], [499.9, -488.8]] },
  { n: 'Croftpark Road', w: 5.4, p: [[386, -276.6], [493, -285]] },
  { n: 'Burnside Crescent', w: 5.4, p: [[516.5, -198.8], [494.1, -191.5], [471.7, -191], [451, -199.9], [442.6, -213.9], [445.4, -230.7], [463.3, -239.1], [494.1, -245.8]] },
  { n: 'Auchinleck Road', w: 5.4, p: [[519.3, -207.2], [538.9, -220.6], [602.2, -285.6]] },
  { n: 'Waulkmill Lane', w: 5.4, p: [[398.9, -117.6], [402.2, -146.7], [410.6, -197.1], [404.5, -209.4], [391.6, -207.2]] },
  { n: 'Dalgleish Avenue', w: 5.4, p: [[-459.8, -61.6], [-397.6, -33.6], [-366.8, -26.3], [-338.8, -23.5], [-288.4, -25.2], [-232.4, -28.6], [-206.1, -35.3]] },
  { n: 'Carleith Terrace', w: 5.4, p: [[-362.3, -79.5], [-378, -57.1], [-397.6, -33.6]] },
  { n: 'Beeches Avenue', w: 5.4, p: [[-393.7, -140.6], [-268.8, -142.2], [-261.5, -149.5]] },
  { n: 'Cunningham Drive', w: 5.4, p: [[-290.6, -23.5], [-304.1, -1.1], [-313.6, 26.9]] },
  { n: 'Dunn Street', w: 5.4, p: [[-204.4, -118.2], [-180.9, -98], [-142.8, -94.6], [-122.1, -93.5]] },
  ...EAST.roads
];
function curve(pts, step = 5) {                                   // smooth line through the surveyed points (centripetal, so it never bulges off the road)
  const o = [], n = pts.length, mir = (a, b) => [2 * a[0] - b[0], 2 * a[1] - b[1]], g = i => i < 0 ? mir(pts[0], pts[1]) : i >= n ? mir(pts[n - 1], pts[n - 2]) : pts[i];
  for (let i = 0; i < n - 1; i++) {
    const a = g(i - 1), b = pts[i], c = pts[i + 1], d = g(i + 2), k = (p, q) => Math.sqrt(Math.max(.01, Math.hypot(q[0] - p[0], q[1] - p[1]))), t0 = 0, t1 = k(a, b), t2 = t1 + k(b, c), t3 = t2 + k(c, d), m = Math.max(1, Math.round(Math.hypot(c[0] - b[0], c[1] - b[1]) / step));
    const mix = (p, q, u, v, t) => [(p[0] * (v - t) + q[0] * (t - u)) / (v - u), (p[1] * (v - t) + q[1] * (t - u)) / (v - u)];
    for (let s = 0; s < m; s++) { const t = lerp(t1, t2, s / m), A = mix(a, b, t0, t1, t), B = mix(b, c, t1, t2, t), C = mix(c, d, t2, t3, t); o.push(mix(mix(A, B, t0, t2, t), mix(B, C, t1, t3, t), t1, t2, t)); }
  }
  o.push(pts[n - 1].slice()); return o;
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
const RC = 40, rcells = new Map(), NONE = []; for (const r of ROADS) { const seen = new Set(); for (const q of r.path.p) for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) { const k = (Math.floor(q[0] / RC) + a) * 1009 + Math.floor(q[1] / RC) + b; if (!seen.has(k)) { seen.add(k); let l = rcells.get(k); if (!l) rcells.set(k, l = []); l.push(r); } } }
const roadsAt = (x, z) => rcells.get(Math.floor(x / RC) * 1009 + Math.floor(z / RC)) || NONE;   // every road within 40 units
const MAIN = ROADS[0].path;
const BURN = new Path([[-103.1, -782.6], [-77.4, -734.7], [-78.6, -713.1], [-48, -681.4], [-51.6, -653.8], [-40.2, -611.9], [-22.3, -565.2], [7.1, -517.9], [19.1, -501.8], [34, -496.4], [44.2, -505.3], [50.2, -514.3], [61, -508.3], [76.5, -485], [110.1, -468.2], [141.8, -444.3], [168.2, -432.3], [190.3, -400], [212.5, -383.2], [236.7, -377.3], [262.4, -368.3], [288.2, -344.3], [300.5, -308.2], [295.8, -291.1], [301.5, -256.3], [340.5, -230.5], [398.6, -224.5], [416.7, -197.2], [419.1, -178.6], [407.2, -145.4], [403, -120.5], [387.7, -98.4], [371, -92.5], [325.3, -109.3], [272, -80.7], [228.4, -61.1], [132, -25.5], [128.2, -16], [151.1, 50.3], [131.1, 119.8], [126.7, 141.6], [124, 175]]);   // Loch Humphrey Burn, then the Duntocher Burn
const BURNS = [BURN, ...EAST.burns.map(p => new Path(p))];          // Loch Humphrey Burn, then the Cochno Burn, the Faifley Burn and their feeders
const FOOT = [                                                    // trodden paths through the parks and grounds
  [[230, -46], [248, -44], [262, -38], [282, -42], [300, -30], [312, -12], [318, 4]], [[262, -38], [286, -56], [310, -60]], [[236, -36], [232, -14]],
  [[-33, -86], [-24, -87], [-14, -89]], [[-104, -439], [-134, -454], [-164, -471], [-178, -487]], [[-61, -455], [-84, -447], [-104, -439]], [[-134, -454], [-148, -433], [-176, -427], [-194, -439]], [[309, -426], [322, -440], [330, -462]],
  [[8, 12], [18, 21]], [[42, -122], [44, -134]], [[116, -59], [122, -46], [146, -52], [176, -62], [214, -66]], [[66, -8], [96, -14], [122, -46]]
].concat(EAST.foot).map(p => new Path(p, 4));
const PADS = [                                                    // level ground: x, z, half width, half depth, turn, blend
  [3, -96, 27, 20, -1.247, 12], [-46, 6, 24, 7, .3, 6], [-20, -1, 8, 7, .3, 6], [-87, 17, 8, 8, .26, 6], [18, 22, 11, 10, 0, 8], [2, 62, 26, 17, 0, 9], [92, 50, 15, 24, 0, 9],
  [39, -150, 27, 17, -.22, 8], [-60, -78, 18, 24, -.32, 9], [60, -82, 10, 12, .35, 6], [174, -8, 15, 12, .2, 6], [240, -12, 12, 11, 0, 8], [-101, 48, 9, 9, .26, 6], [286, -58, 12, 10, 0, 7], [-118, -513, 16, 12, 0, 9], [318, 6, 10, 9, 0, 9], [99, -66, 8, 7, .55, 6],
  [537, -92, 11, 7, -.33, 5], [479, -117, 8, 11, -.18, 5], [765, -386, 13, 15, 0, 9], [1339, -459, 12, 12, -1.2, 8], [657, -31, 27, 13, 0, 9], [651, -84, 25, 9, -.22, 6], [703, -81, 26, 9, -.08, 6], [626, -16, 9, 18, 0, 6],
  [476, 52, 23, 12, -.35, 9], [950, -556, 23, 11, -.19, 10], [1306, -392, 28, 13, 2.38, 9], [890, -512, 15, 12, -1.81, 8], [905, -668, 8, 7, .5, 9], [752, -350, 12, 8, .25, 9], [958, 24, 17, 14, -.25, 9], [1437, -181, 5, 4, -.6, 5]
].map(([x, z, hw, hd, r, b]) => ({ x, z, hw, hd, c: Math.cos(r), s: Math.sin(r), b, r }));

const demG = (i, j) => EAST.dem[clamp(j, 0, 11) * 21 + clamp(i, 0, 20)] * .7114, crm = (a, b, c, d, t) => b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)));
function survey(x, z) {                                           // real hills east of Cochno Road, set so they meet the village at the roundabout
  const u = (x + 460) / 100, v = (z + 730) / 80, i = Math.floor(u), j = Math.floor(v), q = [0, 0, 0, 0]; for (let k = 0; k < 4; k++) q[k] = crm(demG(i - 1, j + k - 1), demG(i, j + k - 1), demG(i + 1, j + k - 1), demG(i + 2, j + k - 1), u - i);
  return crm(q[0], q[1], q[2], q[3], v - j) - 49.6 + 1.6 * noise(x / 60 + 3, z / 60) - .8 + .5 * noise(x / 21, z / 21 + 5) - .25;
}
function wild(x, z) {                                             // the lie of the land before anyone built on it
  let h = 44 * smooth((-z - 10) / 700) + 2.4 * noise(x / 70 + 9, z / 70) - 1.2 + .7 * noise(x / 21, z / 21 + 5);
  const gx = (x - 318) / 58, gz = (z - 8) / 52; h += 19 * Math.exp(-(gx * gx + gz * gz));           // Golden Hill
  const sx = (x + 180) / 34, sz = (z + 501) / 30; h += 15 * Math.exp(-(sx * sx + sz * sz));         // the sledging brae
  h -= 4 * smooth((z - 20) / 100);
  const e = smooth((x - 545) / 150); if (e > 0) h = lerp(h, survey(x, z), e);
  for (const B of BURNS) { const b = B.near(x, z, 60); if (b) h -= 2.2 * Math.exp(-(b.d * b.d) / 500); }
  return h;
}
for (const B of BURNS) {                                          // always runs downhill, whichever way it was surveyed
  if (wild(...B.p[0]) < wild(...B.p[B.p.length - 1])) { B.p.reverse(); const L0 = B.len; B.s = B.s.map(v => L0 - v).reverse(); }
  B.bed = []; for (let i = 0, y = 1e9; i < B.p.length; i++) B.bed.push(y = Math.min(y - .01, wild(...B.p[i]) - 1.9)); for (let k = 0; k < 3; k++) B.bed = B.bed.map((v, i, a) => (a[Math.max(0, i - 1)] + v * 2 + a[Math.min(a.length - 1, i + 1)]) / 4);
}
const bedAt = (s, B = BURN) => { const q = B.at(s); return lerp(B.bed[q.i], B.bed[q.i + 1], q.t); };
for (const r of ROADS) {
  const h = r.path.p.map(q => wild(q[0], q[1])), o = h.slice();
  for (let k = 0; k < 4; k++) for (let i = 1; i < h.length - 1; i++) o[i] = (o[i - 1] + o[i] * 2 + o[i + 1]) / 4;
  r.path.h = o;
}
for (const p of PADS) p.y = (wild(p.x, p.z) + wild(p.x + p.hw * .6, p.z) + wild(p.x - p.hw * .6, p.z)) / 3;
const rect = (p, x, z) => { const dx = x - p.x, dz = z - p.z, lx = dx * p.c - dz * p.s, lz = dx * p.s + dz * p.c; return Math.hypot(Math.max(0, Math.abs(lx) - p.hw), Math.max(0, Math.abs(lz) - p.hd)); };
const BRIDGE = (() => { const p = ROADS.find(r => r.n === 'Roman Road').path; let b = 1e9, bs = 0; for (let s = 0; s < p.len; s += .5) { const q = p.at(s), n = BURN.near(q.x, q.z); if (n.d < b) { b = n.d; bs = s; } } const q = p.at(bs), y = lerp(p.h[q.i], p.h[q.i + 1], q.t); return { x: q.x, z: q.z, r: Math.atan2(q.dx, q.dz), y: y + .15, hw: 3.6, hl: 8.5 }; })();
// where a road crosses the burn it runs over the top on a bank (the Roman Bridge is a proper arch)
const CROSS = []; for (const B of BURNS) for (const r of ROADS) { if (r.n === 'Roman Road') continue; let b = 1e9, bs = 0; if (!(r.path.b[0] < B.b[1] + 9 && r.path.b[1] > B.b[0] - 9 && r.path.b[2] < B.b[3] + 9 && r.path.b[3] > B.b[2] - 9)) continue; for (let s = 0; s < r.path.len; s += 1) { const q = r.path.at(s), n = B.near(q.x, q.z, 30); if (n && n.d < b) { b = n.d; bs = s; } } if (b < 2) { const q = r.path.at(bs); CROSS.push({ r, s: bs, x: q.x, z: q.z, dx: q.dx, dz: q.dz }); } }
function groundPlan(x, z) {
  let h = wild(x, z);
  for (const p of PADS) { const d = rect(p, x, z); if (d < p.b) h = lerp(p.y, h, smooth(d / p.b)); }
  let sw = 0, sh = 0, mw = 0;
  for (const r of roadsAt(x, z)) { const n = r.path.near(x, z, r.w / 2 + 13); if (!n) continue; const w = 1 - smooth((n.d - r.w / 2 - 2.2) / 10.5); if (w <= 0) continue; const y = lerp(r.path.h[n.i], r.path.h[n.i + 1], n.t), q = w * w / (1 + n.d * n.d * .15) + 1e-6; sw += q; sh += q * y; if (w > mw) mw = w; }
  if (sw) h = lerp(h, sh / sw, mw);
  for (const B of BURNS) { const b = B.near(x, z, 14); if (!b) continue; let k = smooth((b.d - 2.7) / 5.6); for (const c of CROSS) if (Math.hypot(c.x - x, c.z - z) < 20) { const n = c.r.path.near(x, z); k = Math.max(k, 1 - smooth((n.d - c.r.w / 2 - 2.6) / 3.4)); } h = lerp(Math.min(h, bedAt(b.s, B)), h, k); }
  return h;
}
bar(.2, 'Shaping the hills…'); await tick();
const HG = new Float32Array((HX + 1) * (HZ + 1));
for (let j = 0; j <= HZ; j++) { for (let i = 0; i <= HX; i++) HG[j * (HX + 1) + i] = groundPlan(W.x + i * HC, W.z + j * HC); if (j % 32 === 31) { bar(.2 + .12 * j / HZ); await tick(); } }
function H(x, z) {                                                // exactly the triangle the renderer draws
  const fx = clamp((x - W.x) / HC, 0, HX - .001), fz = clamp((z - W.z) / HC, 0, HZ - .001), i = fx | 0, j = fz | 0, u = fx - i, v = fz - j, k = j * (HX + 1) + i;
  const a = HG[k], b = HG[k + 1], c = HG[k + HX + 1], d = HG[k + HX + 2];
  return u + v < 1 ? a + (b - a) * u + (c - a) * v : d + (c - d) * (1 - u) + (b - d) * (1 - v);
}
const slope = (x, z) => [(H(x + .8, z) - H(x - .8, z)) / 1.6, (H(x, z + .8) - H(x, z - .8)) / 1.6];
{ const d = new Uint16Array(HG.length); for (let i = 0; i < d.length; i++) d[i] = THREE.DataUtils.toHalfFloat(HG[i]);
  const t = new THREE.DataTexture(d, HX + 1, HZ + 1, THREE.RedFormat, THREE.HalfFloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; U.uGH.value = t; }

{ // ground mesh in tiles
  const n = 32, nx = (i, j) => { const g = (a, b) => HG[clamp(b, 0, HZ) * (HX + 1) + clamp(a, 0, HX)], v = [g(i - 1, j) - g(i + 1, j), 2 * HC, g(i, j - 1) - g(i, j + 1)], l = Math.hypot(...v); return v.map(q => q / l); };
  const idx = []; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, c = a + n + 1; idx.push(a, c, a + 1, a + 1, c, c + 1); }
  for (let cj = 0; cj < HZ / n; cj++) for (let ci = 0; ci < HX / n; ci++) {
    const P = [], N = []; for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) { const a = ci * n + i, b = cj * n + j; P.push(W.x + a * HC, HG[b * (HX + 1) + a], W.z + b * HC); N.push(...nx(a, b)); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(idx);
    const m = new THREE.Mesh(g, M.land); m.receiveShadow = true; m.matrixAutoUpdate = false; outdoors.add(m);
  }
}
{ // the country beyond: Kilpatrick Hills to the north, the Clyde plain to the south
  const cx = W.x + W.w / 2, cz = W.z + W.h / 2, A = 320, Rr = [-14, 5, 50, 130, 240, 370, 520, 690, 880, 1100], P = [], I = [];
  Rr.forEach((e, j) => { for (let i = 0; i <= A; i++) {
    const a = i / A * TAU, sa = Math.sin(a), ca = Math.cos(a), m = Math.min(W.w / 2 / Math.max(1e-6, Math.abs(sa)), W.h / 2 / Math.max(1e-6, Math.abs(ca))), k = j < 2 ? 0 : clamp((j - 1) / 5), rr = lerp(m, Math.max(m, 760), k) + e, x = cx + sa * rr, z = cz - ca * rr;
    let y = groundPlan(clamp(x, W.x, W.x + W.w), clamp(z, W.z, W.z + W.h)); const f = smooth((rr - m - 15) / 560);
    const hill = 30 + (95 + 85 * noise(a * 3.2 + 20, rr / 330) + 38 * noise(a * 9 + 4, rr / 160)) * smooth((ca + .22) / .75);
    y = lerp(y, hill + 8 * noise(a * 6, rr / 200) - 40 * smooth(.2 - ca), f); if (j === 0) y -= 3; P.push(x, y, z); } });
  for (let j = 0; j < Rr.length - 1; j++) for (let i = 0; i < A; i++) { const a = j * (A + 1) + i, b = a + A + 1; I.push(a, a + 1, b, a + 1, b + 1, b); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(I); g.computeVertexNormals();
  const m = new THREE.Mesh(g, M.far); m.frustumCulled = false; outdoors.add(m);
}

// --- painted ground: roads (red), pavements and paths (green), tyre tracks and pitch lines (blue)
const MS = 2.5, mask = document.createElement('canvas'); mask.width = Math.round(W.w * MS); mask.height = Math.round(W.h * MS); const mg = mask.getContext('2d');
mg.fillStyle = '#000'; mg.fillRect(0, 0, mask.width, mask.height); mg.scale(MS, MS); mg.translate(-W.x, -W.z); mg.lineCap = mg.lineJoin = 'round'; mg.globalCompositeOperation = 'lighter';
const line = (g, p, c, w, off = 0) => { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); p.forEach((q, i) => { let x = q[0], z = q[1]; if (off) { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; x += -(b[1] - a[1]) / l * off; z += (b[0] - a[0]) / l * off; } i ? g.lineTo(x, z) : g.moveTo(x, z); }); g.stroke(); };
for (const r of ROADS) { line(mg, r.path.p, '#0f0', r.w + 4.6); }
for (const f of FOOT) line(mg, f.p, '#0d0', 2.1);
for (const r of ROADS) { line(mg, r.path.p, '#f00', r.w); }
for (const r of ROADS) { const wide = r.w > 7.2; for (const o of r.big ? [-5.1, -3.5, -1.9, 1.9, 3.5, 5.1] : wide ? [-2.9, -1.25, 1.25, 2.9] : r.w > 6.1 ? [-2.2, -.9, .9, 2.2] : [-.95, .95]) line(mg, r.path.p, wide ? '#00f' : '#00c', wide ? .95 : .7, o); }
const yard = (x, z, w, d, r, c) => { mg.save(); mg.translate(x, z); mg.rotate(-r); mg.fillStyle = c; mg.fillRect(-w / 2, -d / 2, w, d); mg.restore(); };
const pitch = (x, z, w, d, r) => { mg.save(); mg.translate(x, z); mg.rotate(-r); mg.strokeStyle = '#00d'; mg.lineWidth = .42; mg.strokeRect(-w / 2, -d / 2, w, d); mg.beginPath(); mg.moveTo(0, -d / 2); mg.lineTo(0, d / 2); mg.stroke(); mg.beginPath(); mg.arc(0, 0, d * .15, 0, TAU); mg.stroke(); for (const s of [-1, 1]) mg.strokeRect(s > 0 ? w / 2 - w * .15 : -w / 2, -d * .3, w * .15, d * .6); mg.restore(); };

// --- lamplight painted from above; every surface in the village reads it
const lmC = document.createElement('canvas'); lmC.width = Math.round(W.w * 1.5); lmC.height = Math.round(W.h * 1.5); const lg = lmC.getContext('2d');
lg.fillStyle = '#000'; lg.fillRect(0, 0, lmC.width, lmC.height); lg.scale(1.5, 1.5); lg.translate(-W.x, -W.z); lg.globalCompositeOperation = 'lighter';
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
const roadGap = (x, z, skip) => { let m = 1e9; for (const r of roadsAt(x, z)) if (r !== skip) { const n = r.path.near(x, z, 40); if (n) m = Math.min(m, n.d - r.w / 2); } return m; };
