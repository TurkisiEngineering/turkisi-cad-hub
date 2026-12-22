// Kanat geometrisi: Bézier sınırları, zar, kirişler, dallanan damarlar ve düzensiz hücre ağı.
// Her şey yerel q = (x, s·r, z) çerçevesinde üretilir; yer değiştirme mm'dir.
import * as THREE from 'three';
import { WING_CURVES } from './params.js';
import { flexPoint } from './kinematics.js';

const bez = (c, t) => { const u = 1 - t; return u * u * u * c[0][0] + 3 * u * u * t * c[1][0] + 3 * u * t * t * c[2][0] + t * t * t * c[3][0]; };
const dbez = (c, t) => { const u = 1 - t; return 3 * (u * u * (c[1][0] - c[0][0]) + 2 * u * t * (c[2][0] - c[1][0]) + t * t * (c[3][0] - c[2][0])); };
export const leX = (k, r) => bez(WING_CURVES[k].le, r / WING_CURVES[k].length);   // r, t ile doğrusal
export const teX = (k, r) => bez(WING_CURVES[k].te, r / WING_CURVES[k].length);
const slope = (k, e, r) => Math.hypot(1, dbez(WING_CURVES[k][e], r / WING_CURVES[k].length) / WING_CURVES[k].length);

const rng = seed => () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const xAt = (k, r, u) => { const a = leX(k, r); return a + (teX(k, r) - a) * u; };  // u: hücum 0 → firar 1

// ── Orta yüzey ağı (çözücü ve çarpışma için de bu kullanılır) ────────────────
export function midSurface(kind, s, nr = 48, nc = 10) {
  const L = WING_CURVES[kind].length, V = [], T = [], UV = [];
  for (let i = 0; i < nr; i++) {
    const f = i / nr, r = L * (0.55 * f + 0.45 * Math.sin(f * Math.PI / 2));
    for (let j = 0; j <= nc; j++) { V.push([xAt(kind, r, j / nc), s * r, 0]); UV.push(j / nc, r / L); }
  }
  V.push([0, s * L, 0]); UV.push(0.5, 1);
  const tri = (a, b, c) => T.push(s > 0 ? [a, b, c] : [a, c, b]);
  const w = nc + 1;
  for (let i = 0; i < nr - 1; i++) for (let j = 0; j < nc; j++) { const a = i * w + j; tri(a, a + w, a + 1); tri(a + 1, a + w, a + w + 1); }
  for (let j = 0; j < nc; j++) { const a = (nr - 1) * w + j; tri(a, nr * w, a + 1); }
  return { V, T, UV, nr, nc };
}
export function meshArea({ V, T }) {
  let A = 0;
  for (const [a, b, c] of T) A += Math.abs((V[b][0] - V[a][0]) * (V[c][1] - V[a][1]) - (V[c][0] - V[a][0]) * (V[b][1] - V[a][1])) / 2;
  return A;
}
// 10 µm kalınlıkta kapalı katı (STL için)
export function solidWing(kind, s, h = 0.010) {
  const m = midSurface(kind, s, 72, 12), n = m.V.length, w = m.nc + 1, V = [], T = [];
  for (const z of [h / 2, -h / 2]) for (const v of m.V) V.push([v[0], v[1], z]);
  for (const [a, b, c] of m.T) { T.push([a, b, c], [a + n, c + n, b + n]); }
  const rim = []; for (let i = 0; i < m.nr; i++) rim.push(i * w); rim.push(m.nr * w);
  for (let i = m.nr - 1; i >= 0; i--) rim.push(i * w + m.nc); for (let j = m.nc - 1; j > 0; j--) rim.push(j);
  for (let i = 0; i < rim.length; i++) {
    const a = rim[i], b = rim[(i + 1) % rim.length];
    if (s > 0) T.push([a, a + n, b], [b, a + n, b + n]); else T.push([a, b, a + n], [b, b + n, a + n]);
  }
  return { V, T };
}

// ── Damar ağı ───────────────────────────────────────────────────────────────
const RV = { fore: 0.15, hind: 0.13 };                // radius damarının kiriş (chord) oranı
const MAIN = {                                         // [başlangıç oranı, firar kenarına vardığı t, eğri kuvveti, yarıçap]
  fore: [[0.30, 0.93, 2.6, 0.085], [0.42, 0.76, 2.2, 0.08], [0.56, 0.56, 1.8, 0.075], [0.72, 0.34, 1.5, 0.07]],
  hind: [[0.22, 0.93, 2.8, 0.085], [0.33, 0.78, 2.2, 0.08], [0.46, 0.60, 1.8, 0.075], [0.60, 0.42, 1.6, 0.07], [0.76, 0.24, 1.4, 0.065]]
};
const mainU = ([u0, t1, pw], t) => u0 + (0.985 - u0) * Math.pow(Math.min(1, t / t1), pw);

function buildNet(kind) {
  const L = WING_CURVES[kind].length, rand = rng(kind === 'fore' ? 11 : 29), fR = RV[kind];
  const edges = [], main = [], pt = (t, u) => [xAt(kind, t * L, u), t * L];
  const inTE = r => teX(kind, r) + 0.13 * slope(kind, 'te', r), rX = r => xAt(kind, r, fR);
  // Ana damarlar
  main.push({ pts: Array.from({ length: 60 }, (_, i) => pt(0.02 + 0.955 * i / 59, fR)), r0: 0.10, r1: 0.04, ad: 'R' });
  main.push({ pts: Array.from({ length: 34 }, (_, i) => pt(0.02 + 0.50 * i / 33, fR * (0.55 - 0.3 * i / 33))), r0: 0.07, r1: 0.05, ad: 'Sc' });
  for (const m of MAIN[kind]) main.push({ pts: Array.from({ length: 46 }, (_, i) => { const t = 0.03 + (m[1] - 0.035) * i / 45; return pt(t, Math.min(0.975, mainU(m, t))); }), r0: m[3], r1: 0.035, ad: 'M' });
  // Hücum kenarı–R arasında enine damarlar
  for (let t = 0.045; t < 0.955; t += (0.020 + 0.014 * rand())) if (t < 0.835 || t > 0.905) edges.push([pt(t, 0.02), pt(t + 0.004 * (rand() - .5), fR)]);
  // Hücre çekirdekleri: ana damarların iki yanında ayna çiftler, sonra değişken yoğunlukta Poisson
  const seeds = [], inside = (x, r) => r > 0.4 && r < L * 0.985 && x < rX(r) - 0.15 && x > inTE(r) + 0.15;
  const size = (x, r) => { const u = (leX(kind, r) - x) / (leX(kind, r) - teX(kind, r)); return (kind === 'fore' ? 1.34 : 1.50) - 0.52 * u; };
  for (const v of main.slice(2)) for (let i = 1; i < v.pts.length; i++) {
    const a = v.pts[i - 1], b = v.pts[i], d = Math.hypot(b[0] - a[0], b[1] - a[1]); v.acc = (v.acc ?? 0) + d;
    if (v.acc < 1.25) continue; v.acc = 0;
    const nx = -(b[1] - a[1]) / d, nr = (b[0] - a[0]) / d, o = 0.6;
    const p = [[b[0] + nx * o, b[1] + nr * o], [b[0] - nx * o, b[1] - nr * o]];
    if (p.every(q => inside(q[0], q[1]) && seeds.every(z => Math.hypot(z[0] - q[0], z[1] - q[1]) > 0.8))) seeds.push(...p);
  }
  let x0 = 1e9, x1 = -1e9; for (let r = 0; r <= L; r += .5) { x0 = Math.min(x0, teX(kind, r)); x1 = Math.max(x1, leX(kind, r)); }
  for (let n = 0, miss = 0; miss < 2600 && n < 40000; n++) {
    const x = x0 + (x1 - x0) * rand(), r = L * rand();
    if (!inside(x, r)) continue;
    const d = size(x, r); if (seeds.every(z => (z[0] - x) ** 2 + (z[1] - r) ** 2 > d * d * 0.78)) { seeds.push([x, r]); miss = 0; } else miss++;
  }
  // Voronoi: bölge çokgenini komşu orta dikmeleriyle kırp
  const region = []; const N = 70;
  for (let i = 0; i <= N; i++) { const r = L * (0.012 + 0.972 * i / N); region.push([rX(r), r]); }
  for (let i = N; i >= 0; i--) { const r = L * (0.012 + 0.972 * i / N); region.push([Math.min(inTE(r), rX(r) - 0.01), r]); }
  let cells = 0;
  seeds.forEach((a, i) => {
    let P = region.map(v => ({ p: v, e: -1 }));
    const near = seeds.map((b, j) => [j, (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2]).filter(v => v[0] !== i && v[1] < 49).sort((p, q) => p[1] - q[1]);
    for (const [j] of near) {
      const b = seeds[j], mx = (a[0] + b[0]) / 2, mr = (a[1] + b[1]) / 2, dx = b[0] - a[0], dr = b[1] - a[1];
      const side = v => (v[0] - mx) * dx + (v[1] - mr) * dr, Q = [];
      for (let k = 0; k < P.length; k++) {
        const A = P[k], B = P[(k + 1) % P.length], sa = side(A.p), sb = side(B.p), cut = () => { const t = sa / (sa - sb); return [A.p[0] + (B.p[0] - A.p[0]) * t, A.p[1] + (B.p[1] - A.p[1]) * t]; };
        if (sa <= 0) { Q.push(A); if (sb > 0) Q.push({ p: cut(), e: j }); } else if (sb <= 0) Q.push({ p: cut(), e: A.e });
      }
      P = Q; if (P.length < 3) break;
    }
    if (P.length > 2) cells++;
    P.forEach((v, k) => { if (v.e > i) { const q = P[(k + 1) % P.length].p; if (Math.hypot(q[0] - v.p[0], q[1] - v.p[1]) > 0.08) edges.push([v.p, q]); } });
  });
  return { edges, main, cells };
}

// ── Boru üretimi ────────────────────────────────────────────────────────────
class Buf {
  constructor(s) { this.s = s; this.p = []; this.n = []; this.i = []; }
  tube(pts, rad, sides = 5) {
    const base = this.p.length / 3, m = pts.length, s = this.s;
    for (let k = 0; k < m; k++) {
      const a = pts[Math.max(0, k - 1)], b = pts[Math.min(m - 1, k + 1)], d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = (b[1] - a[1]) / d, nr = -(b[0] - a[0]) / d, R = typeof rad === 'function' ? rad(k / (m - 1), pts[k]) : rad;
      for (let j = 0; j < sides; j++) { const w = j / sides * Math.PI * 2 + Math.PI / sides, c = Math.cos(w), z = Math.sin(w); this.p.push(pts[k][0] + nx * c * R, s * (pts[k][1] + nr * c * R), z * R); this.n.push(nx * c, s * nr * c, z); }
    }
    for (let k = 0; k < m - 1; k++) for (let j = 0; j < sides; j++) { const a = base + k * sides + j, b = base + k * sides + (j + 1) % sides, c = a + sides, d = b + sides; s > 0 ? this.i.push(a, c, b, b, c, d) : this.i.push(a, b, c, b, d, c); }
  }
  slab(poly, h) {                                       // düzlemsel çokgeni ±h kalınlığında katıya çevirir
    const c = THREE.ShapeUtils.triangulateShape(poly.map(v => new THREE.Vector2(...v)), []), s = this.s, ccw = THREE.ShapeUtils.area(poly.map(v => ({ x: v[0], y: v[1] }))) > 0;
    for (const z of [h, -h]) { const b = this.p.length / 3; for (const v of poly) { this.p.push(v[0], s * v[1], z); this.n.push(0, 0, Math.sign(z)); } for (const [x, y, w] of c) ((s > 0) === (z > 0)) ? this.i.push(b + x, b + y, b + w) : this.i.push(b + x, b + w, b + y); }
    poly.forEach((a, k) => {
      const d = poly[(k + 1) % poly.length], b = this.p.length / 3, l = Math.hypot(d[0] - a[0], d[1] - a[1]) || 1, g = ccw ? 1 : -1, n = [(d[1] - a[1]) / l * g, -(d[0] - a[0]) / l * g];
      for (const [v, z] of [[a, h], [a, -h], [d, h], [d, -h]]) { this.p.push(v[0], s * v[1], z); this.n.push(n[0], s * n[1], 0); }
      (s > 0) === ccw ? this.i.push(b, b + 1, b + 2, b + 2, b + 1, b + 3) : this.i.push(b, b + 2, b + 1, b + 2, b + 3, b + 1);
    });
  }
  geom() { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setIndex(this.i); return g; }
}

const nets = {};
export function buildWing(wing) {
  const { kind, s } = wing, L = WING_CURVES[kind].length, net = nets[kind] ??= buildNet(kind);
  const chord = r => leX(kind, r) - teX(kind, r), parts = {};
  // Zar
  const m = midSurface(kind, s, 64, 14), g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(m.V.flat(), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(m.UV, 2));
  g.setIndex(m.T.flat()); g.computeVertexNormals(); parts.zar = g;
  // Hücum kenarı kirişi: kökte Ø0,30, uca doğru incelir; sınırın içinde kalır
  const cap = (r, w) => Math.min(w, chord(r) * 0.22), spR = r => cap(r, 0.15 - 0.10 * Math.pow(r / L, 0.9));
  let b = new Buf(s);
  b.tube(Array.from({ length: 90 }, (_, i) => { const r = L * 0.9965 * i / 89; return [leX(kind, r) - spR(r) * 1.02 * slope(kind, 'le', r), r]; }), (t, p) => spR(p[1]), 8);
  parts.kiris = b.geom();
  // Damarlar: firar kenarı çevresi, ana damarlar, hücre ağı
  b = new Buf(s); const teR = r => cap(r, 0.055);
  b.tube(Array.from({ length: 110 }, (_, i) => { const r = L * 0.9965 * i / 109; return [teX(kind, r) + teR(r) * 1.04 * slope(kind, 'te', r), r]; }), (t, p) => teR(p[1]), 5);
  for (const v of net.main) b.tube(v.pts, t => v.r0 + (v.r1 - v.r0) * t, 6);
  parts.damar = b.geom();
  b = new Buf(s); for (const e of net.edges) b.tube(e, 0.032, 4); parts.hucre = b.geom();
  // Pterostigma: uçta kiriş ile R damarı arasındaki kehribar hücre
  b = new Buf(s); const ps = []; for (let i = 0; i <= 10; i++) ps.push([xAt(kind, L * (0.84 + 0.06 * i / 10), 0.03) - 0.1, L * (0.84 + 0.06 * i / 10)]); for (let i = 10; i >= 0; i--) ps.push([xAt(kind, L * (0.84 + 0.06 * i / 10), RV[kind] * 1.02), L * (0.84 + 0.06 * i / 10)]);
  b.slab(ps, 0.05); parts.stigma = b.geom();
  // Kök takviyesi: karbon plaka
  b = new Buf(s); const rp = [], rl = 2.9; for (let i = 0; i <= 10; i++) { const r = 0.05 + rl * i / 10; rp.push([xAt(kind, r, 0.03 + 0.20 * (i / 10) ** 2), r]); } for (let i = 10; i >= 0; i--) { const r = 0.05 + rl * i / 10; rp.push([xAt(kind, r, 0.97 - 0.52 * Math.pow(i / 10, 0.7)), r]); }
  b.slab(rp, 0.11); parts.kok = b.geom();
  const base = {}; for (const k in parts) base[k] = parts[k].attributes.position.array.slice();
  return { parts, base, cells: net.cells, edges: net.edges.length, deformed: false };
}

// Esnek kipte gerçek köşe konumlarını günceller (çarpışma, seçim ve gölge aynı geometriyi görür)
export function deformWing(w, kind, fs) {
  const on = Math.abs(fs.bend) + Math.abs(fs.twist) > 1e-9; if (!on && !w.deformed) return;
  const L = WING_CURVES[kind].length;
  for (const k in w.parts) {
    const a = w.parts[k].attributes.position, A = a.array, B = w.base[k];
    if (!on) A.set(B); else for (let i = 0; i < A.length; i += 3) {
      const xi = Math.abs(B[i + 1]) / L, t = fs.twist * xi * Math.sqrt(xi), c = Math.cos(t), s = Math.sin(t);
      A[i] = B[i] * c - B[i + 2] * s; A[i + 2] = B[i] * s + B[i + 2] * c + fs.bend * xi * xi;
    }
    a.needsUpdate = true;
  }
  if (on || w.deformed) w.parts.zar.computeVertexNormals();
  w.deformed = on;
}

// Damar köşelerinin tamamı kanat sınırının içinde mi?
export function veinsInside(w, kind) {
  const L = WING_CURVES[kind].length; let out = 0, n = 0, worst = 0;
  for (const k of ['kiris', 'damar', 'hucre', 'stigma', 'kok']) { const B = w.base[k]; for (let i = 0; i < B.length; i += 3) { const r = Math.abs(B[i + 1]), d = Math.max(B[i] - leX(kind, Math.min(L, r)), teX(kind, Math.min(L, r)) - B[i], r - L); n++; if (d > 1e-4) { out++; worst = Math.max(worst, d); } } }
  return { n, out, worst };
}
