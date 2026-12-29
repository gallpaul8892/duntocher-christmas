// ============================================================ trains on the lines through Singer and Clydebank
// The four running lines come from net.json: a height every few steps, and where the stations are.
const TRN = (() => {
  const CARS = 3, GAP = .35, FAR = 380; let L = null, on = [], G = null, wait = [], busy = false, rum = null;
  function setup(net) { L = (net.rails || []).map(r => { const P = r.p, n = P.length / 3, s = [0]; for (let i = 1; i < n; i++) s.push(s[i - 1] + Math.hypot(P[i * 3] - P[i * 3 - 3], P[i * 3 + 2] - P[i * 3 - 1])); return { P, n, s, len: s[n - 1], st: r.st, t: null }; }); wait = L.map((_, i) => 4 + i * 11 + Math.random() * 14); }
  function at(l, d, o) { d = clamp(d, 0, l.len - .01); let a = 0, b = l.n - 1; while (b - a > 1) { const m = (a + b) >> 1; l.s[m] <= d ? a = m : b = m; } const f = (d - l.s[a]) / (l.s[b] - l.s[a] || 1), P = l.P; o[0] = lerp(P[a * 3], P[b * 3], f); o[1] = lerp(P[a * 3 + 1], P[b * 3 + 1], f); o[2] = lerp(P[a * 3 + 2], P[b * 3 + 2], f); return o; }
  const nearest = (l, x, z) => { let k = 0, m = 1e9; for (let i = 0; i < l.n; i += 2) { const q = (l.P[i * 3] - x) ** 2 + (l.P[i * 3 + 2] - z) ** 2; if (q < m) { m = q; k = i; } } return [l.s[k], Math.sqrt(m)]; };
  async function start(l) { busy = true; try { const [A, B] = await Promise.all([REAL.fleet('train'), REAL.fleet('trainm')]); if (!REAL.on) return; const [d, off] = nearest(l, pl.x, pl.z); if (off > 260) return; if (!G || !G.parent) { G = new THREE.Group(); G.name = "trains"; me.grp.parent.add(G); } const C = []; for (let i = 0; i < CARS; i++) { const b = REAL.moving(i === 0 || i === CARS - 1 ? A : B); b.u.uPaint.value.set('#ffffff'); G.add(b.G); C.push(b); } const len = A.meta.L; l.t = { d: Math.max(CARS * (len + GAP), d - FAR), v: 21, C, len, ax: A.meta.ax, hold: 0, done: new Set(), age: 0, brk: 0 }; on.push(l); } catch (e) { console.warn('train', e); } finally { busy = false; } }
  function stop(l) { for (const c of l.t.C) c.dispose(); l.t = null; on = on.filter(q => q !== l); }
  const A0 = [0, 0, 0], A1 = [0, 0, 0];
  function step(dt) {
    if (!REAL.on || pl.room || !TR.net?.rails?.length || S.traf === 0) { if (on.length && !(REAL.on && pl.room)) out(); if (rum) rum.gain.value = 0; return; }
    if (!L) setup(TR.net); const D = REAL.mode === 1; let loud = 0;
    for (let i = 0; i < L.length; i++) { const l = L[i]; if (l.t) continue; if ((wait[i] -= dt) > 0 || busy) continue; const [d, off] = nearest(l, pl.x, pl.z); wait[i] = off < 230 ? (D ? 70 : 150) + Math.random() * 60 : 6 + Math.random() * 5; if (off < 230 && REAL.has(...(() => { at(l, d, A0); return [A0[0], A0[2]]; })())) start(l); }
    for (const l of [...on]) {
      const t = l.t; t.age += dt; let want = 21; for (const s of l.st) { if (t.done.has(s)) continue; const q = s + t.len * CARS / 2 - t.d; if (q < -4) { t.done.add(s); continue; } if (q < 240) want = Math.min(want, Math.sqrt(2 * 1.15 * Math.max(0, q - .05))); if (q < .5 && t.v < .5) { t.hold += dt; want = 0; if (t.hold > 13) { t.done.add(s); t.hold = 0; } } }
      const v0 = t.v; t.v = want < t.v ? Math.max(want, t.v - 2.2 * dt) : Math.min(want, t.v + 1.05 * dt); t.brk = t.v < v0 - .001 ? 1 : 0; t.d += t.v * dt; let dm = 1e9;
      for (let i = 0; i < CARS; i++) { const c = t.C[i], m = t.d - i * (t.len + GAP) - t.len / 2, flip = i === CARS - 1; at(l, m + t.ax[1], A0); at(l, m + t.ax[0], A1); const dx = A0[0] - A1[0], dy = A0[1] - A1[1], dz = A0[2] - A1[2], h = Math.hypot(dx, dz) || 1, x = (A0[0] + A1[0]) / 2, y = (A0[1] + A1[1]) / 2, z = (A0[2] + A1[2]) / 2, r = Math.hypot(x - camera.position.x, z - camera.position.z); dm = Math.min(dm, r); const g = c.G; g.rotation.order = 'YXZ'; g.position.set(x, y, z); g.rotation.set(flip ? Math.asin(clamp(dy / h, -1, 1)) : -Math.asin(clamp(dy / h, -1, 1)), Math.atan2(dx, dz) + (flip ? Math.PI : 0), 0); g.visible = r < 420; REAL.carLight(c, x, z, dx / h, dz / h, dt >= 1 ? 1 : 1 - Math.exp(-6 * dt)); c.u.uLit.value.set(i === 0 ? 1 : 0, 0, 0, D ? .10 : .55); }
      if (dm < 90) loud = Math.max(loud, (1 - dm / 90) ** 1.6 * Math.min(1, .15 + t.v / 16)); if (t.d > l.len - 4 || t.age > 12 && dm > FAR + 40) stop(l);
    }
    sound(loud);
  }
  function sound(k) { if (!AU.ctx) return; if (!rum && k > 0) { const x = AU.ctx, n = x.createBuffer(1, x.sampleRate * 2, x.sampleRate), d = n.getChannelData(0); let q = 0; for (let i = 0; i < d.length; i++) { q = q * .97 + (Math.random() * 2 - 1) * .2; const b = i % Math.floor(x.sampleRate * .5) / x.sampleRate; d[i] = q * .9 + (b < .05 || b > .09 && b < .13 ? Math.sin(b * 700) * .12 : 0); } const s = x.createBufferSource(); s.buffer = n; s.loop = true; const f = x.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 700; rum = x.createGain(); rum.gain.value = 0; s.connect(f).connect(rum).connect(AU.sfx); s.start(); } rum?.gain.setTargetAtTime(S.sfx ? k * .5 : 0, AU.ctx.currentTime, .2); }
  function out() { for (const l of [...on]) stop(l); on = []; G?.removeFromParent(); G = null; if (rum) rum.gain.value = 0; }
  return { step, out, get lines() { return L; }, call(i = 0) { if (!L && TR.net) setup(TR.net); if (L?.[i] && !L[i].t) return start(L[i]); } };
})();
