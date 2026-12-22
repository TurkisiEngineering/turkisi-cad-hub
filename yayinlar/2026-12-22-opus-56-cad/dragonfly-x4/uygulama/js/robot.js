// Mekanik montaj. Gövde ölçüleri ve hareket eksenleri şartnameden; belirtilmeyen donanım KAVRAMSALDIR.
// Çerçeve: +X ileri, +Y sol, +Z yukarı (mm).
import * as THREE from 'three';
import { mergeGeometries, toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
import { WINGS, WING_CURVES } from './params.js';
import { angles, flexState, rootOf } from './kinematics.js';
import { LK, solveFlap, solvePitch } from './linkage.js';
import { buildWing, deformWing } from './wings.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z), PI = Math.PI;

// ── Geometri yardımcıları ───────────────────────────────────────────────────
const place = (g, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => g.applyMatrix4(new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V(1, 1, 1)));
const merge = list => mergeGeometries(list.map(g => { const n = g.index ? g.toNonIndexed() : g; for (const k in n.attributes) if (!['position', 'normal', 'uv'].includes(k)) n.deleteAttribute(k); if (!n.attributes.uv) n.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(n.attributes.position.count * 2), 2)); return n; }));
const box = (w, d, h, x, y, z, r = .06) => { const s = new THREE.Shape(), a = w / 2 - r, b = d / 2 - r; s.moveTo(-a, -b); s.lineTo(a, -b); s.lineTo(a, b); s.lineTo(-a, b); s.closePath(); return place(new THREE.ExtrudeGeometry(s, { depth: Math.max(.001, h - 2 * r), bevelEnabled: true, bevelSize: r, bevelThickness: r, bevelSegments: 2 }), x, y, z - h / 2 + r); };
const cyl = (r0, r1, h, x, y, z, axis = 'z', n = 28) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); if (axis === 'z') g.rotateX(PI / 2); if (axis === 'x') g.rotateZ(-PI / 2); return place(g, x, y, z); };
const ring = (ro, ri, h, x, y, z, axis = 'z', n = 40) => { const s = new THREE.Shape(); s.absarc(0, 0, ro, 0, PI * 2); const c = new THREE.Path(); c.absarc(0, 0, ri, 0, PI * 2, true); s.holes.push(c); const b = Math.min(.06, h * .2), g = new THREE.ExtrudeGeometry(s, { depth: h - 2 * b, bevelEnabled: true, bevelSize: b * .8, bevelThickness: b, bevelSegments: 1, curveSegments: n / 2 }); g.translate(0, 0, -h / 2 + b); if (axis === 'x') g.rotateY(PI / 2); if (axis === 'y') g.rotateX(PI / 2); return place(toCreasedNormals(g, .7), x, y, z); };
const YZ = new THREE.Matrix4().makeBasis(V(0, 1, 0), V(0, 0, 1), V(1, 0, 0));      // (şekil x,y,derinlik) → (Y,Z,X)
const plateYZ = (shape, t, x, bevel = .05) => { const g = new THREE.ExtrudeGeometry(shape, { depth: t - 2 * bevel, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 1, curveSegments: 20 }); g.translate(0, 0, -t / 2 + bevel); return place(toCreasedNormals(g.applyMatrix4(YZ), .5), x); };
const poly = pts => new THREE.Shape(pts.map(p => new THREE.Vector2(...p)));
const wire = (pts, r) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V(...p)), false, 'catmullrom', .4), pts.length * 12, r, 7);

// Gövde kesiti: süper elips (yarı genişlik w, yarı yükseklik h, merkez c)
const SEC = [[-11.4, 2.3, 2.4, 0], [-9.6, 2.9, 4.3, -.45], [-7, 3.7, 6.6, -1.3], [0, 3.85, 6.9, -1.4], [7, 3.7, 6.6, -1.3], [9.6, 2.9, 4.3, -.35], [11, 2.0, 2.4, .1]];
function sec(x) {
  let i = 0; while (i < SEC.length - 2 && x > SEC[i + 1][0]) i++;
  const a = SEC[i], b = SEC[i + 1], t = THREE.MathUtils.smoothstep(x, a[0], b[0]); return { w: a[1] + (b[1] - a[1]) * t, h: a[2] + (b[2] - a[2]) * t, c: a[3] + (b[3] - a[3]) * t };
}
const EX = 2 / 2.3, sg = v => Math.sign(v) * Math.pow(Math.abs(v), EX);
const surf = (x, deg, off = 0) => { const s = sec(x), a = deg * PI / 180; return V(x, (s.w + off) * sg(Math.cos(a)), s.c + (s.h + off) * sg(Math.sin(a))); };
const halfW = (x, z, inset) => { const s = sec(x), q = Math.min(1, Math.abs(z - s.c) / (s.h - inset)); return (s.w - inset) * Math.pow(1 - Math.pow(q, 2.3), 1 / 2.3); };
function window_(x, z0, z1, inset) { const L = [], n = 26; for (let i = 0; i <= n; i++) { const z = z0 + (z1 - z0) * i / n; L.push([Math.max(.05, halfW(x, z, inset)), z]); } return [...L, ...L.slice().reverse().map(p => [-p[0], p[1]])]; }

// Yüzey boyunca süpürülen dikdörtgen kesitli karbon şerit
function strip(pts, w, t) {
  const p = [], n = [], uv = [], ix = [], m = pts.length; let len = 0;
  for (let i = 0; i < m; i++) {
    const a = pts[Math.max(0, i - 1)], b = pts[Math.min(m - 1, i + 1)], T = b.clone().sub(a).normalize(), s = sec(pts[i].x), N = V(0, pts[i].y / (s.w * s.w), (pts[i].z - s.c) / (s.h * s.h)).normalize();
    N.addScaledVector(T, -N.dot(T)).normalize(); const B = T.clone().cross(N); if (i) len += pts[i].distanceTo(pts[i - 1]);
    const c = [[w / 2, t / 2], [-w / 2, t / 2], [-w / 2, -t / 2], [w / 2, -t / 2]], fn = [N, B.clone().negate(), N.clone().negate(), B];
    for (let k = 0; k < 4; k++) for (const e of [k, (k + 1) % 4]) { const q = pts[i].clone().addScaledVector(B, c[e][0]).addScaledVector(N, c[e][1]); p.push(q.x, q.y, q.z); n.push(fn[k].x, fn[k].y, fn[k].z); uv.push(e === k ? 0 : (k % 2 ? t : w), len); }
  }
  for (let i = 0; i < m - 1; i++) for (let k = 0; k < 4; k++) { const a = i * 8 + k * 2; ix.push(a, a + 1, a + 8, a + 1, a + 9, a + 8); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); return g;
}
const along = (x0, d0, x1, d1, n = 26) => Array.from({ length: n }, (_, i) => surf(x0 + (x1 - x0) * i / (n - 1), d0 + (d1 - d0) * i / (n - 1)));
function skin(x0, x1, d0, d1, t) {                       // kalınlıklı kabuk paneli
  const nx = 40, na = 16, out = [];
  for (const o of [0, -t]) { const g = new THREE.PlaneGeometry(1, 1, nx, na), P = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < P.count; i++) { const fx = u.getX(i), fa = u.getY(i), v = surf(x0 + (x1 - x0) * fx, d0 + (d1 - d0) * fa, o); P.setXYZ(i, v.x, v.y, v.z); u.setXY(i, fx * (x1 - x0), fa * 9); } g.computeVertexNormals(); out.push(g); }
  return merge(out);
}

export function buildRobot(M) {
  const robot = new THREE.Group(), comps = [], shell = new Set([M.karbonKabuk]); robot.name = 'Dragonfly_X4';
  // Bileşen kaydı: ad, işlev, ölçü, malzeme, mekanik rol
  function comp(d, parts = [], parent = robot) {
    const g = new THREE.Group(); g.name = d.id; g.userData.c = d; d.group = g; d.explode = V(...(d.ex ?? [0, 0, 0])); parent.add(g); comps.push(d);
    for (const [geo, mat, o] of parts) { const m = geo.isObject3D ? geo : new THREE.Mesh(geo, mat); m.castShadow = o?.shadow ?? true; m.receiveShadow = true; g.add(m); }
    return g;
  }
  const inst = (geo, mat, mats) => { const m = new THREE.InstancedMesh(geo, mat, mats.length); mats.forEach((q, i) => m.setMatrixAt(i, q)); m.computeBoundingSphere(); return m; };
  const orient = (p, n, s = 1, spin = 0) => new THREE.Matrix4().compose(V(...p), new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), V(...n).normalize()).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 0, 1), spin)), V(s, s, s));

  // ── Karbon dış iskelet ──
  const bars = [strip(along(-9.7, 90, 9.7, 90, 44), 1.05, .34), strip(along(-9.7, -90, 9.7, -90, 44), 1.3, .34)];
  for (const d of [52, 128]) bars.push(strip(along(-9.7, d, 9.7, d, 44), .55, .32));
  for (const d of [-54, -126]) bars.push(strip(along(-9.7, d, 9.7, d, 44), .5, .32));
  const hoop = (x, a, b) => bars.push(strip(Array.from({ length: 22 }, (_, i) => surf(x, a + (b - a) * i / 21)), .5, .3));
  for (const x of [-8.2, -2.4, 0, 2.4, 8.2]) { hoop(x, 52, 128); hoop(x, -126, -54); }
  hoop(0, -54, 52); hoop(0, 128, 234);
  const X = [-9.6, -8.2, -5.3, -2.4, 0, 2.4, 5.3, 8.2, 9.6];
  for (let i = 0; i < X.length - 1; i++) for (const [a, b] of [[52, 88], [128, 92]]) bars.push(strip(along(X[i], i % 2 ? b : a, X[i + 1], i % 2 ? a : b, 9), .32, .24));
  comp({ id: 'iskelet', ad: 'Karbon dış iskelet', islev: 'Gövde yüklerini taşıyan kafes yapı; mekanizma yandan açık kalır.', boyut: '20,8 × 7,7 × 13,8 mm', malzeme: 'Karbon fiber (2×2 dimi)', rol: 'Ana taşıyıcı', kabuk: 1, ex: [0, 0, 23], etiket: [2.4, 2.2, 4.3] }, [[merge(bars), M.karbonKabuk]]);
  comp({ id: 'karin', ad: 'Karın paneli', islev: 'Alt kabuk; aktüatör tabanlarını ve pil tepsisini kapatır.', boyut: '19 × 5,2 mm, et 0,25 mm', malzeme: 'Karbon fiber', rol: 'Kabuk ve taban', kabuk: 1, kavramsal: 1, ex: [0, 0, -15] }, [[skin(-9.5, 9.5, -122, -58, .25), M.karbonKabuk]]);

  // ── Titanyum göğüs çerçevesi ──
  const fr = [];
  for (const x of [-9.6, -4.6, 4.6, 9.6]) {
    const s = sec(x), top = s.c + s.h, bot = s.c - s.h, sh = poly(window_(x, bot + .14, top - .14, .12)), big = Math.abs(x) < 6;
    const spans = big ? [[bot + .75, -3.25], [-2.75, 3.25], [3.75, top - .6]] : [[bot + .7, -.9], [-.35, top - .65]];
    for (const [a, b] of spans) if (b - a > .4) sh.holes.push(new THREE.Path(window_(x, a, b, .62).map(p => new THREE.Vector2(...p))));
    fr.push(plateYZ(sh, .5, x));
  }
  for (const y of [-1, 1]) { fr.push(box(5.6, .62, .55, 7, y * 3.05, 3.05), box(5.6, .62, .55, -7, y * 3.05, 3.05), cyl(.24, .24, 19.6, 0, y * 1.9, -6.3, 'x', 14), cyl(.2, .2, 19.6, 0, y * 2.25, 3.35, 'x', 14)); }
  const brk = [[2.95, 3.3], [3.5, 3.3], [5.45, 1.05], [5.72, .78], [5.72, -.78], [5.25, -.78], [5.05, .1], [3.0, 2.55]];
  for (const w of WINGS) for (const dx of [-1.12, 1.12]) { const h = new THREE.Path(); h.absarc(w.s * 4.42, 1.55, .3, 0, PI * 2); const s = poly(w.s > 0 ? brk : brk.map(p => [-p[0], p[1]]).reverse()); s.holes.push(h); fr.push(plateYZ(s, .32, w.root[0] + dx)); }
  comp({ id: 'cerceve', ad: 'Titanyum göğüs çerçevesi', islev: 'Dört perde, boyuna çubuklar ve menteşe braketleri. Menteşe merkezlerini x = ±7, y = ±6 mm’de tutar.', boyut: '19,7 × 11,4 × 13,5 mm', malzeme: 'Ti-6Al-4V görünümlü', rol: 'Referans yapı, menteşe yatağı', ex: [0, 0, 0], etiket: [9.6, -2, 2.6] }, [[merge(fr), M.titan]]);

  // ── Kuyruk ──
  const tR = x => { const t = (-10.8 - x) / 22.2; return 2.35 - 1.05 * THREE.MathUtils.smoothstep(t, 0, .22) + .3 * Math.sin(PI * Math.min(1, Math.max(0, (t - .2) / .75))) - .55 * THREE.MathUtils.smoothstep(t, .72, 1); };
  const segs = 9, segG = [], ringT = [], ringL = []; let x0 = -10.8;
  for (let i = 0; i < segs; i++) {
    const l = [2.5, 2.7, 2.8, 2.8, 2.7, 2.6, 2.4, 2.0, 1.7][i], x1 = x0 - l, pts = [];
    for (let k = 0; k <= 12; k++) { const x = x0 - .12 - (l - .24) * k / 12, bead = .12 * Math.pow(Math.abs(k / 6 - 1), 6); pts.push(new THREE.Vector2(tR(x) - .16 + bead, x)); }
    const g = new THREE.LatheGeometry(pts, 40); g.rotateZ(-PI / 2); const u = g.attributes.uv; for (let q = 0; q < u.count; q++) u.setXY(q, u.getX(q) * 9, u.getY(q) * l);
    segG.push(g); (i % 3 === 2 ? ringL : ringT).push(ring(tR(x1) + .02, tR(x1) - .4, .24, x1, 0, 0, 'x')); x0 = x1;
  }
  const tail = comp({ id: 'kuyruk', ad: 'Bölmeli konik kuyruk', islev: 'Dokuz bölmeli ince cidarlı koni; kütleyi menteşe eksenlerinin arkasına dağıtır.', boyut: '23,2 mm boy, Ø4,7 → Ø1,5 mm', malzeme: 'Karbon fiber, titanyum halka', rol: 'Kuyruk bomu', kabuk: 1, ex: [-17, 0, 0], etiket: [-24, 0, 1.5] }, [[merge(segG), M.karbonKabuk], [merge(ringT), M.titan], [merge(ringL), M.lime]]);
  const cer = []; for (const y of [-1, 1]) cer.push(wire([[-32.8, y * .3, 0], [-33.4, y * .62, .1], [-33.98, y * .75, .22]], .1)); cer.push(cyl(.62, .3, .7, -33.2, 0, 0, 'x', 20));
  tail.add(Object.assign(new THREE.Mesh(merge(cer), M.titanKoyu), { castShadow: true }));
  comp({ id: 'kuyrukic', ad: 'Kuyruk kirişi ve sensörü', islev: 'İç karbon boru ve uçta manyetometre yeri.', boyut: 'Ø0,7 × 21 mm', malzeme: 'Karbon boru, sensör paketi', rol: 'İç takviye, algılama', kavramsal: 1, ex: [-17, 0, 7] }, [[cyl(.35, .3, 20.5, -21.4, 0, 0, 'x', 16), M.titanKoyu], [box(1.6, .9, .35, -30.4, 0, .5), M.siyah], [cyl(1.5, 1.5, .3, -11.6, 0, 0, 'x'), M.titan]]);

  // ── Baş ve optik sensörler ──
  const headG = new THREE.SphereGeometry(1, 36, 24); headG.scale(1.95, 1.5, 2.15); headG.translate(12.75, 0, .3); const chin = new THREE.SphereGeometry(1, 24, 16); chin.scale(1.3, 1.2, 1.0); chin.translate(13.4, 0, -1.35);
  for (const g of [headG, chin]) { const u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * 9, u.getY(i) * 5); }
  comp({ id: 'bas', ad: 'Baş gövdesi', islev: 'Optik sensörleri ve ön mesafe sensörünü taşır.', boyut: '3,9 × 3,0 × 4,3 mm', malzeme: 'Karbon fiber', rol: 'Sensör gövdesi', kabuk: 1, ex: [11, 0, 0] }, [[merge([headG, chin]), M.karbonKabuk]]);
  comp({ id: 'boyun', ad: 'Boyun braketi', islev: 'Baş gövdesini ön perdeye bağlar.', boyut: 'Ø2,6 × 1,8 mm', malzeme: 'Titanyum', rol: 'Bağlantı braketi', kavramsal: 1, ex: [6, 0, 0] }, [[merge([cyl(1.3, .95, 1.1, 10.4, 0, .1, 'x'), ring(1.55, .8, .35, 9.95, 0, .1, 'x'), cyl(.6, .6, 1.2, 11.2, 0, .1, 'x')]), M.titan]]);
  const eyes = [], eyeIn = [], golden = PI * (3 - Math.sqrt(5));
  for (const y of [-1, 1]) {
    const c = [12.95, y * 1.98, .85], R = 1.9; eyeIn.push(place(new THREE.SphereGeometry(R, 32, 22), ...c));
    for (let i = 0; i < 900; i++) { const z = 1 - 2 * (i + .5) / 900, q = Math.sqrt(1 - z * z), n = [q * Math.cos(i * golden), z * y, q * Math.sin(i * golden)]; if (n[1] * y < -.32) continue; eyes.push(orient([c[0] + n[0] * R, c[1] + n[1] * R, c[2] + n[2] * R], n, 1, i)); }
  }
  const lens = new THREE.SphereGeometry(.135, 6, 3, 0, PI * 2, 0, PI / 2); lens.rotateX(PI / 2); lens.scale(1, 1, .5);
  comp({ id: 'goz', ad: 'Bileşik göz optik sensörleri', islev: `Yarım küreye dizilmiş ${eyes.length} mikro mercek; geniş açılı optik akış algılama fikrini gösterir.`, boyut: '2 × Ø4,0 mm', malzeme: 'Optik polimer', rol: 'Optik algılama', kavramsal: 1, ex: [15, 0, 4], etiket: [13.4, 3.4, 2] }, [[merge(eyeIn), M.gozIc], [inst(lens, M.goz, eyes)]]);
  comp({ id: 'tof', ad: 'Ön mesafe sensörü', islev: 'İleri bakan mesafe ölçer yeri.', boyut: 'Ø1,5 × 1,6 mm', malzeme: 'Titanyum gövde, cam', rol: 'Algılama', kavramsal: 1, ex: [19, 0, -2] }, [[merge([ring(.75, .5, 1.5, 15.25, 0, -.55, 'x'), cyl(.6, .6, .8, 14.7, 0, -.55, 'x')]), M.titan], [place(new THREE.SphereGeometry(.5, 20, 12).scale(.4, 1, 1), 15.7, 0, -.55), M.cam]]);

  // ── Pil, sürücü, kart ──
  const bat = box(7.6, 4.7, 3.3, 0, 0, -5.05, .28), bu = bat.attributes.uv, bp = bat.attributes.position; for (let i = 0; i < bu.count; i++) bu.setXY(i, (bp.getX(i) + 3.8) / 7.6, (bp.getZ(i) + 6.7) / 3.3);
  comp({ id: 'pil', ad: 'Pil bölmesi', islev: 'Tek hücre için ayrılan hacim; ağırlık merkezinin altında.', boyut: '7,6 × 4,7 × 3,3 mm', malzeme: 'Li-Po hücre (yer tutucu)', rol: 'Enerji kaynağı yeri', kavramsal: 1, ex: [0, 0, -9], etiket: [2, -2.4, -5] }, [[bat, M.pil], [merge([strip2(-2.6), strip2(2.6)]), M.karbon], [merge([box(.5, .8, .3, 3.95, .8, -4.2), box(.5, .8, .3, 3.95, -.8, -4.2)]), M.altin]]);
  function strip2(x) { return merge([box(.5, 5.1, .16, x, 0, -3.32, .03), box(.5, 5.1, .16, x, 0, -6.8, .03), box(.5, .16, 3.6, x, 2.47, -5.05, .03), box(.5, .16, 3.6, x, -2.47, -5.05, .03)]); }
  const fins = [box(5.2, 3.6, .45, 0, 0, -1.9)]; for (let i = 0; i < 9; i++) fins.push(box(.22, 3.4, .8, -2.2 + i * .55, 0, -1.35, .03));
  comp({ id: 'surucu', ad: 'Aktüatör sürücü modülü', islev: 'Pil gerilimini aktüatör akımına çeviren güç katı için ayrılan hacim.', boyut: '5,2 × 3,6 × 2,6 mm', malzeme: 'Alüminyum soğutucu, bakır bobin', rol: 'Güç elektroniği', kavramsal: 1, ex: [0, 0, -3.5] }, [[merge(fins), M.titanKoyu], [merge([-1.4, 0, 1.4].map(x => merge([0, .16, .32, .48].map(h => place(new THREE.TorusGeometry(.42, .09, 8, 22), x, .9, -.78 + h))))), M.bakir], [merge([box(1.1, .9, .4, -1.4, -.8, -.75), box(1.1, .9, .4, .4, -.8, -.75)]), M.siyah]]);

  const pg = box(16.6, 4.1, .24, 0, 0, 3.98, .04), pu = pg.attributes.uv, pp = pg.attributes.position; for (let i = 0; i < pu.count; i++) pu.setXY(i, (pp.getX(i) + 8.3) / 16.6, (pp.getY(i) + 2.05) / 4.1);
  const chips = [box(2.5, 2.5, .36, 1.6, 0, 4.28, .05), box(1.3, 1.3, .32, -1.6, .8, 4.26, .04), box(1.5, 1.1, .3, -3.9, -.6, 4.25, .04), box(.9, .7, .3, 4.2, 1.1, 4.25, .04), box(1.2, 1.2, .3, 6.4, 0, 4.25, .04), box(1.2, 1.2, .3, -6.6, 0, 4.25, .04)], pins = [];
  for (let i = 0; i < 9; i++) for (const k of [-1, 1]) pins.push([1.6 - 1.0 + i * .25, k * 1.32], [1.6 + k * 1.32, -1 + i * .25]);
  const smd = []; let sd = 5; const rnd = () => (sd = sd * 16807 % 2147483647) / 2147483647;
  for (let i = 0; i < 400 && smd.length < 74; i++) { const x = -7.8 + 15.6 * rnd(), y = -1.8 + 3.6 * rnd(); if ([[1.6, 0, 1.6], [-1.6, .8, .95], [-3.9, -.6, 1], [4.2, 1.1, .7], [6.4, 0, .9], [-6.6, 0, .9]].some(c => Math.abs(x - c[0]) < c[2] && Math.abs(y - c[1]) < c[2]) || smd.some(q => Math.hypot(q[0] - x, q[1] - y) < .42) || Math.abs(y) < .2) continue; smd.push([x, y, rnd() < .5]); }
  const mt = (x, y, z, r) => new THREE.Matrix4().makeRotationZ(r ? PI / 2 : 0).setPosition(x, y, z);
  comp({ id: 'pcb', ad: 'Uçuş denetleyici kartı', islev: 'Mikrodenetleyici, ataletsel ölçüm birimi, güç anahtarları ve pasif elemanlar için yerleşim önerisi.', boyut: '16,6 × 4,1 × 0,24 mm', malzeme: 'FR-4, altın kaplama', rol: 'Elektronik', kavramsal: 1, ex: [0, 0, 10], etiket: [-4, -1.8, 4.2] }, [[pg, M.pcb], [merge(chips), M.siyah], [inst(box(.13, .3, .06, 0, 0, 0, .01), M.altin, pins.map(([x, y], i) => mt(x, y, 4.14, i % 2)))], [inst(box(.3, .16, .16, 0, 0, 0, .02), M.siyah, smd.map(q => mt(q[0], q[1], 4.18, q[2])))], [inst(merge([box(.08, .17, .17, -.15, 0, 0, .01), box(.08, .17, .17, .15, 0, 0, .01)]), M.celik, smd.map(q => mt(q[0], q[1], 4.18, q[2])))], [merge([box(1.1, .5, .4, 7.4, 1.2, 4.3, .05), box(1.1, .5, .4, -7.5, 1.2, 4.3, .05), box(.7, .35, .25, -.2, -1.5, 4.22, .08)]), M.altin]]);

  // ── İki aktüatör modülü: sabit bobin + düşey kızak ──
  const shuttles = {};
  for (const [k, x, ad] of [['on', 7, 'Ön'], ['arka', -7, 'Arka']]) {
    const e = x > 0 ? 1 : -1;
    comp({ id: `akt_${k}`, ad: `${ad} aktüatör modülü`, islev: 'Sabit çekirdek üzerindeki bobin, düşey kızağı iter. Doğrusal tip seçildi; genlik 0–75° arasında böyle ayarlanabilir.', boyut: 'Ø2,5 × 9,6 mm', malzeme: 'Bakır sargı, yumuşak demir, titanyum', rol: `${ad} kanat çiftinin çırpma tahriki`, kavramsal: 1, ex: [e * 5, 0, -8], etiket: x > 0 ? [7, 0, -6.5] : [-7, 0, -6.5] }, [
      [merge([cyl(1.0, 1.0, 9.2, x, 0, -3.3), cyl(1.25, 1.25, .35, x, 0, 1.35), cyl(1.7, 1.7, .4, x, 0, -7.55), cyl(.4, .4, .5, x, 0, 1.75)]), M.titanKoyu],
      [inst(new THREE.TorusGeometry(1.03, .105, 8, 40), M.bakir, Array.from({ length: 38 }, (_, i) => new THREE.Matrix4().makeTranslation(x, 0, -7.1 + i * .212)))]]);
    const g = comp({ id: `kizak_${k}`, ad: `${ad} düşey kızak`, islev: 'İki bağlantı çubuğunu birlikte sürer. Konumu çubuk boyu kısıtından çözülür.', boyut: '8,0 × 3,7 × 1,5 mm', malzeme: 'Titanyum, mıknatıs halka', rol: 'Tahrik uzvu (çözülen)', kavramsal: 1, ex: [e * 5, 0, -3] }), sh = new THREE.Group();
    const arm = poly([[1.5, .42], [3.35, .3], [3.95, .3], [3.95, -.3], [3.35, -.3], [1.5, -.42]]), cheek = o => [plateYZ(arm, .2, x + o), plateYZ(poly([[1.5, .42], [3.35, .3], [3.95, .3], [3.95, -.3], [3.35, -.3], [1.5, -.42]].map(p => [-p[0], p[1]]).reverse()), .2, x + o)];
    for (const [geo, mat] of [[merge([ring(1.85, 1.2, 1.35, x, 0, 0), ...cheek(-.34), ...cheek(.34), cyl(.15, .15, 1.0, x, LK.b, 0, 'x', 14), cyl(.15, .15, 1.0, x, -LK.b, 0, 'x', 14)]), M.titan], [ring(1.9, 1.7, .22, x, 0, .35), M.lime], [ring(1.88, 1.7, .5, x, 0, -.2), M.siyah]]) sh.add(Object.assign(new THREE.Mesh(geo, mat), { castShadow: true, receiveShadow: true }));
    g.add(sh); shuttles[x > 0 ? 'fore' : 'hind'] = sh;
  }
  // Eğim sürücüleri (yan başına bir ray, iki kızak)
  for (const s of [1, -1]) comp({ id: `egim_${s > 0 ? 'sol' : 'sag'}`, ad: `${s > 0 ? 'Sol' : 'Sağ'} eğim sürücüsü`, islev: 'Ön ve arka eğim kızaklarını x yönünde bağımsız süren mini doğrusal sürücü yeri.', boyut: '8,8 × 1,0 × 1,3 mm', malzeme: 'Titanyum ray, sürücü bloğu', rol: 'Kanat eğim tahriki', kavramsal: 1, ex: [0, s * 7, -2] }, [[merge([cyl(.13, .13, 8.8, 0, s * LK.railY, LK.railZ, 'x', 12), box(.24, .5, .7, 4.3, s * 3.6, LK.railZ), box(.24, .5, .7, -4.3, s * 3.6, LK.railZ)]), M.celik], [box(1.9, .95, 1.25, 0, s * 3.3, LK.railZ, .1), M.siyah], [box(1.95, .3, .16, 0, s * 3.66, LK.railZ + .5, .03), M.altin]]);

  // ── Kanat başına: menteşe, külbütör, çubuklar, kanat ──
  const rodGeo = (L, r, eye) => merge([cyl(r, r, L - eye * 1.6, 0, 0, L / 2, 'z', 12), ring(eye, eye * .5, .26, 0, 0, 0, 'x', 22), ring(eye, eye * .5, .26, 0, 0, L, 'x', 22), cyl(r * 1.45, r * 1.45, .5, 0, 0, L / 2, 'z', 12)]);
  const rg = rodGeo(LK.L, .13, .3), pgeo = rodGeo(LK.Lp, .09, .2), wingRigs = {};
  for (const w of WINGS) {
    const { id, s, kind } = w, L = WING_CURVES[kind].length, tr = L.toFixed(2).replace('.', ','), e = Math.sign(w.root[0]), kisa = w.ad.replace(' kanat', ''), r = { w };
    const hold = (d, parts) => { const g = comp(d), b = new THREE.Group(); g.add(b); for (const [geo, mat] of parts) b.add(Object.assign(new THREE.Mesh(geo, mat), { castShadow: true, receiveShadow: true })); return b; };
    // Külbütör: menteşe ekseninde (yerel başlangıç) x etrafında döner
    const rk = [[.95, .3], [.2, .34], [-1.2, .26], [-LK.a - .3, .24], [-LK.a - .3, -.24], [-1.2, -.26], [.2, -.34], [.95, -.3]], ro = s > 0 ? rk.slice().reverse() : rk.map(p => [-p[0], p[1]]);
    r.rocker = hold({ id: `kulbutor_${id}`, ad: `${kisa} külbütör kolu`, islev: 'Menteşe ekseninde döner, kızağın düşey hareketini çırpma açısına çevirir.', boyut: `Kol ${String(LK.a).replace('.', ',')} mm`, malzeme: 'Titanyum', rol: 'Çırpma aktarımı', kavramsal: 1, ex: [e * 3, s * 7, 2], etiket: id === 'FR' ? [7, -4, .4] : null }, [
      [merge([plateYZ(poly(ro), .16, -.42), plateYZ(poly(ro), .16, .42), cyl(.14, .14, 1.1, 0, -s * LK.a, 0, 'x', 14), box(1.1, .55, .66, 0, s * .92, 0, .08)]), M.titan], [ring(.4, .2, .22, 0, s * 1.28, 0, 'y'), M.lime]]);
    // Esnek menteşe: çapraz iki yaprak
    r.leaf = [0, 1].map(k => { const g = new THREE.PlaneGeometry(1, 1, 1, 8); g.attributes.position.setUsage(THREE.DynamicDrawUsage); return Object.assign(new THREE.Mesh(g, M.kapton), { frustumCulled: false, castShadow: true, userData: { dx: k ? .72 : -.72, sg: k ? 1 : -1 } }); });
    const hg = comp({ id: `mentese_${id}`, ad: `${kisa} esnek menteşesi`, islev: `Çapraz yapraklı esnek pivot. Dönme merkezi (${w.root[0] > 0 ? '+' : '−'}7, ${s > 0 ? '+' : '−'}6, 0) mm.`, boyut: '1,8 × 1,1 × 0,05 mm yaprak', malzeme: 'Poliimid film, titanyum sıkma', rol: 'Çırpma ekseni', kavramsal: 1, ex: [e * 2, s * 4, 0], etiket: id === 'FL' ? [7, 6, .3] : null });
    r.hinge = new THREE.Group(); r.hinge.add(...r.leaf, Object.assign(new THREE.Mesh(merge([box(2.0, .16, .3, 0, -s * .62, .62, .04), box(2.0, .16, .3, 0, -s * .62, -.62, .04)]), M.titanKoyu), { castShadow: true })); hg.add(r.hinge);
    r.rod = hold({ id: `cubuk_${id}`, ad: `${kisa} bağlantı çubuğu`, islev: 'Düşey kızağı külbütöre bağlar. Boyu sabittir; kızak konumu bu kısıttan bulunur.', boyut: 'Ø0,26 × 3,4 mm', malzeme: 'Titanyum', rol: 'Bağlantı uzvu (çözülen)', kavramsal: 1, ex: [e * 4, s * 3.5, -1], etiket: id === 'FR' ? [7, -3.6, -2] : null }, [[rg, M.titan]]);
    r.link = hold({ id: `egimcubuk_${id}`, ad: `${kisa} eğim çubuğu`, islev: 'Eğim kızağını kanat milindeki boynuza bağlar.', boyut: 'Ø0,18 × 4,6 mm', malzeme: 'Titanyum', rol: 'Eğim aktarımı (çözülen)', kavramsal: 1, ex: [e * 1, s * 7, -3] }, [[pgeo, M.celik]]);
    r.slider = hold({ id: `egimkizak_${id}`, ad: `${kisa} eğim kızağı`, islev: 'Ray üzerinde kayar. Konumu çubuk boyu kısıtından çözülür.', boyut: '0,6 × 0,5 × 0,6 mm', malzeme: 'Titanyum', rol: 'Tahrik uzvu (çözülen)', kavramsal: 1, ex: [0, s * 7, -2] }, [[box(.62, .46, .62, 0, 0, 0, .06), M.lime]]);
    // Kanat
    const g = comp({ id: `kanat_${id}`, ad: w.ad, islev: 'Çırpma ve eğim hareketini yapan kaldırma yüzeyi.', boyut: `Boy ${tr} mm`, malzeme: 'Polimer zar, karbon kiriş', rol: 'Kanat', ex: [e * 6, s * 9, 1], kanat: 1 });
    r.root = new THREE.Group(); r.flap = new THREE.Group(); r.pitch = new THREE.Group(); g.add(r.root); r.root.add(r.flap); r.flap.add(r.pitch);
    r.geo = buildWing(w); r.meshes = {};
    const A = kind === 'fore' ? '371,83' : '511,37';
    const sub = (k, mat, d) => { const c = { kanat: 1, group: null, ex: [0, 0, 0], explode: V(0, 0, 0), ...d, id: `${k}_${id}` }, gr = new THREE.Group(); gr.name = c.id; gr.userData.c = c; c.group = gr; r.pitch.add(gr); comps.push(c); const m = new THREE.Mesh(r.geo.parts[k], mat); m.castShadow = k !== 'zar'; m.receiveShadow = false; gr.add(m); r.meshes[k] = m; return gr; };
    sub('zar', M.zar, { ad: `${w.ad} zarı`, islev: 'Saydam, yanardöner polimer yüzey.', boyut: `${tr} mm boy, ${A} mm², 0,010 mm kalın`, malzeme: 'Polimer film', rol: 'Aerodinamik yüzey', etiket: id === 'HL' ? [-6, 24, 0] : null });
    r.meshes.zar.userData.noAO = true; r.meshes.zar.renderOrder = 5;
    sub('kiris', M.kanatKiris, { ad: `${w.ad} ana kirişi`, islev: 'Hücum kenarını taşıyan, uca doğru incelen kiriş.', boyut: `Kökte Ø0,30 mm, boy ${tr} mm`, malzeme: 'Karbon fiber', rol: 'Birincil taşıyıcı', etiket: id === 'FL' ? [4, 26, .1] : null });
    sub('damar', M.damar, { ad: `${w.ad} ana damarları`, islev: 'Kökten dallanan boyuna damarlar ve firar kenarı çevresi.', boyut: 'Ø0,20 → Ø0,07 mm', malzeme: 'Karbon katkılı polimer', rol: 'İkincil taşıyıcı' });
    const hc = sub('hucre', M.hucre, { ad: `${w.ad} hücre damar ağı`, islev: `${r.geo.cells} düzensiz çokgen hücre, ${r.geo.edges} ince damar. Tamamı kanat sınırının içindedir.`, boyut: 'Ø0,064 mm', malzeme: 'Polimer', rol: 'Zar gerginliği ve burulma direnci' }); void hc;
    sub('stigma', M.stigma, { ad: `${w.ad} pterostigması`, islev: 'Hücum kenarında, uca yakın kehribar hücre. Biyolojik ayrıntının görsel karşılığı.', boyut: '2,6 × 0,9 × 0,1 mm', malzeme: 'Kehribar polimer', rol: 'Uç kütlesi (biyolojik esin)' }); r.meshes.stigma.renderOrder = 6;
    const kg = sub('kok', M.karbon, { ad: `${kisa} kök bağlantısı`, islev: 'Kanat kökünü eğim miline sıkan karbon plaka, titanyum pabuç ve iki vida.', boyut: '2,9 mm boy', malzeme: 'Karbon plaka, titanyum pabuç', rol: 'Bağlantı arayüzü' });
    const cx = kind === 'fore' ? -.55 : -.9, cw = kind === 'fore' ? 1.35 : 2.3; const cl = merge([box(cw, 1.25, .14, cx, s * 1.95, .19, .04), box(cw, 1.25, .14, cx, s * 1.95, -.19, .04), cyl(.2, .2, 2.4, 0, s * .9, 0, 'y', 14)]);
    const bolts = []; for (const q of [-1, 1]) for (const z of [-1, 1]) bolts.push(place(new THREE.CylinderGeometry(.17, .17, .12, 6).rotateX(PI / 2), cx + q * cw * .3, s * 1.95, z * .3));
    for (const [a, b] of [[cl, M.titan], [merge(bolts), M.altin]]) kg.add(Object.assign(new THREE.Mesh(a, b), { castShadow: true }));
    const horn = comp({ id: `boynuz_${id}`, ad: `${kisa} eğim boynuzu`, islev: 'Kanat miline bağlı kol; eğim çubuğunun itmesini θ dönmesine çevirir.', boyut: `Kol ${String(LK.horn).replace('.', ',')} mm`, malzeme: 'Titanyum', rol: 'Eğim aktarımı', kavramsal: 1 }, [[merge([plateHorn(), ring(.27, .13, .3, 0, 0, -LK.horn, 'y')]), M.titan]], r.pitch); void horn;
    wingRigs[id] = r;
  }
  function plateHorn() { return merge([box(.42, .3, LK.horn - .15, 0, 0, -LK.horn / 2 + .02, .05), cyl(.3, .3, .5, 0, 0, 0, 'y', 18)]); }

  // ── Kablolar, alt sensör, bağlantı elemanları ──
  const au = [], rd = [], bk = [];
  for (const x of [7, -7]) { const e = Math.sign(x); for (const y of [-1, 1]) { au.push(wire([[x * .93, y * 1.2, 4.1], [x * .78, y * 2.3, 3.3], [x * .72, y * 2.5, .3], [x * .74, y * 2.0, -4.6], [x * .86, y * 1.2, -7.1]], .09)); } rd.push(wire([[e * 4, .8, -4.2], [e * 4.05, 1.5, -2.5], [e * 3.6, 1.9, 1], [e * 3.2, 1.6, 3.9]], .13)); bk.push(wire([[e * 4, -.8, -4.2], [e * 4.05, -1.5, -2.5], [e * 3.6, -1.9, 1], [e * 3.2, -1.6, 3.9]], .13)); }
  for (const y of [-1, 1]) { au.push(wire([[7.6, y * 1.1, 4.2], [9.2, y * 1.0, 3.2], [10.4, y * .9, 1.6], [11.6, y * 1.0, 1.0]], .08), wire([[0, y * 3.2, -1.0], [.4, y * 2.9, 1.2], [.2, y * 2.4, 3.2], [0, y * 1.8, 4.1]], .08)); }
  au.push(wire([[-7.6, 1.1, 4.2], [-9.4, .9, 2.6], [-11, .5, .9], [-16, .45, .5], [-24, .4, .45], [-30, .2, .55]], .08));
  comp({ id: 'kablo', ad: 'Kablo demeti', islev: 'Kart, pil, aktüatörler ve sensörler arasındaki bağlantı yolu.', boyut: 'Ø0,16–0,26 mm', malzeme: 'Altın kaplı bakır, yalıtımlı tel', rol: 'Elektrik bağlantısı', kavramsal: 1, ex: [0, 0, 5] }, [[merge(au), M.kabloAltin], [merge(rd), M.kabloKirmizi], [merge(bk), M.kabloSiyah]]);
  comp({ id: 'akis', ad: 'Alt optik akış sensörü', islev: 'Aşağı bakan kamera yeri.', boyut: 'Ø1,7 × 0,7 mm', malzeme: 'Cam, titanyum çerçeve', rol: 'Algılama', kavramsal: 1, ex: [0, 0, -19] }, [[ring(.85, .5, .6, 0, 0, -8.45), M.titan], [place(new THREE.SphereGeometry(.52, 20, 12).scale(1, 1, .45), 0, 0, -8.55), M.cam]]);
  const S = [], add = (p, n) => S.push(orient(p, n, 1, S.length));
  for (const x of [-9.6, -4.6, 4.6, 9.6]) { const e = Math.sign(x); for (const y of [-1, 1]) { add([x + (Math.abs(x) > 6 ? .28 * e : -.28 * e), y * halfW(x, 1.6, .36), 1.6], [Math.abs(x) > 6 ? e : -e, 0, 0]); add([x + (Math.abs(x) > 6 ? .28 * e : -.28 * e), y * halfW(x, -2, .36), -2], [Math.abs(x) > 6 ? e : -e, 0, 0]); } }
  for (const w of WINGS) for (const dx of [-1.6, 1.6]) add([w.root[0] + dx * 1.35, w.s * 3.05, 3.36], [0, 0, 1]);
  for (const x of [-7.9, 7.9]) for (const y of [-1.65, 1.65]) add([x, y, 4.14], [0, 0, 1]);
  for (const x of [-8.2, -2.4, 2.4, 8.2]) for (const d of [52, 128, -54, -126]) { const p = surf(x, d, .2), c = sec(x); add([p.x, p.y, p.z], [0, p.y / c.w ** 2, (p.z - c.c) / c.h ** 2]); }
  for (let i = 0; i < 6; i++) { const a = i * PI / 3; add([-11.45 + .05, 2.05 * Math.cos(a), 2.05 * Math.sin(a)], [0, Math.cos(a), Math.sin(a)]); }
  const hd = merge([cyl(.24, .22, .18, 0, 0, .09, 'z', 18)]), hx = place(new THREE.CylinderGeometry(.115, .115, .02, 6).rotateX(PI / 2), 0, 0, .178);
  comp({ id: 'vida', ad: 'Mikro bağlantı elemanları', islev: `${S.length} adet altıgen yuvalı mikro vida.`, boyut: 'Baş Ø0,48 mm', malzeme: 'Paslanmaz çelik', rol: 'Söküle bilir bağlantı'.replace('Söküle bilir', 'Sökülebilir'), kavramsal: 1, ex: [0, 0, 13] }, [[inst(hd, M.celik, S)], [inst(hx, M.siyah, S)]]);

  // ── Hareket güncellemesi ──────────────────────────────────────────────────
  const q0 = V(0, 0, 1), ta = V(0, 0, 0), tb = V(0, 0, 0), state = { flap: {}, pitch: {} };
  const aim = (o, a, b) => { o.position.copy(a); o.quaternion.setFromUnitVectors(q0, tb.copy(b).sub(a).normalize()); };
  function update(psi, p) {
    let res = 0, ok = true;
    for (const w of WINGS) {
      const r = wingRigs[w.id], { phi, theta } = angles(w, psi, p), o = rootOf(w, p), s = w.s, e = Math.sign(w.root[0]);
      r.root.position.set(...o); r.flap.rotation.set(s * phi, 0, 0); r.pitch.rotation.set(0, -theta, 0);          // R = Rx(sφ)·Ry(−θ)
      deformWing(r.geo, w.kind, p.flex > 0 ? flexState(w, psi, p) : { bend: 0, twist: 0 });
      r.rocker.position.set(...o); r.rocker.rotation.x = s * phi; r.hinge.position.set(...o);
      const f = solveFlap(phi), g = solvePitch(phi, theta, e, w.root[0]); res = Math.max(res, f.residual, g.residual); ok &&= f.ok && g.ok; state.flap[w.id] = f; state.pitch[w.id] = g;
      if (s > 0) shuttles[w.kind].position.z = f.z;
      aim(r.rod, ta.set(w.root[0], s * f.A[0], f.A[1]), V(w.root[0], s * LK.b, f.z));
      aim(r.link, ta.set(g.P[0], s * g.P[1], g.P[2]), V(g.x, s * LK.railY, LK.railZ));
      r.slider.position.set(g.x, s * LK.railY, LK.railZ);
      const c = Math.cos(s * phi), n = Math.sin(s * phi);
      for (const lf of r.leaf) {                                                                                  // yaprak: sabit uç → menteşe merkezi → dönen uç
        const P = lf.geometry.attributes.position, { dx, sg: k } = lf.userData, F = [-s * .55, k * .55], my = s * .55, mz = -k * .5, E = [my * c - mz * n, my * n + mz * c];
        for (let i = 0; i <= 8; i++) { const t = i / 8, u = 1 - t, y = u * u * F[0] + t * t * E[0], z = u * u * F[1] + t * t * E[1]; P.setXYZ(i * 2, dx - .2, y, z); P.setXYZ(i * 2 + 1, dx + .2, y, z); }
        P.needsUpdate = true; lf.geometry.computeVertexNormals();
      }
    }
    state.residual = res; state.ok = ok; return state;
  }
  function explode(k) { for (const c of comps) if (!c.kanat || c.id.startsWith('kanat_')) c.group.position.copy(c.explode).multiplyScalar(k); }
  const shellMats = [M.karbonKabuk];
  function bodyOpacity(v) { for (const m of shellMats) { m.transparent = v < .995; m.opacity = v; m.depthWrite = v > .6; m.needsUpdate = true; } for (const c of comps) if (c.kabuk) c.group.traverse(o => { if (o.isMesh && o.material === M.karbonKabuk) { o.castShadow = v > .4; o.userData.noAO = v < .8; o.renderOrder = v < .995 ? 3 : 0; } }); }
  return { robot, comps, wings: wingRigs, shuttles, update, explode, bodyOpacity, state };
}
