// Etiketler, ölçü çizgileri, eksenler ve kanat ucu izleri.
import * as THREE from 'three';
import { Line2 } from 'three/addons/lines/Line2.js';
import { LineGeometry } from 'three/addons/lines/LineGeometry.js';
import { LineMaterial } from 'three/addons/lines/LineMaterial.js';
import { WINGS, WING_CURVES } from './params.js';
import { pointAt } from './kinematics.js';
import { teX } from './wings.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z), tr = (v, d = 2) => v.toLocaleString('tr-TR', { maximumFractionDigits: d });
export function makeAnnotations(scene, robot, camera, svg, box) {
  const v = V(0, 0, 0), items = [], NS = 'http://www.w3.org/2000/svg';
  const span = (text, cls) => { const s = document.createElement('span'); s.textContent = text; s.className = cls; s.hidden = true; box.append(s); return s; };
  // Bileşen etiketleri
  for (const c of robot.comps) if (c.etiket) { const l = document.createElementNS(NS, 'polyline'), d = document.createElementNS(NS, 'circle'); l.setAttribute('fill', 'none'); l.setAttribute('stroke', '#39e0ff'); l.setAttribute('stroke-width', '1'); d.setAttribute('r', '3'); d.setAttribute('fill', '#b8ff3c'); svg.append(l, d); items.push({ c, p: V(...c.etiket), el: span(c.ad, ''), l, d }); }
  // Ölçüler
  const dims = new THREE.Group(), dimText = [], mat = new THREE.LineBasicMaterial({ color: 0x39e0ff, transparent: true, opacity: .95, depthTest: false }); dims.renderOrder = 20;
  function dim(a, b, off, text, parent = dims) {                          // a–b arası ölçü, off yönünde kaydırılmış
    const A = V(...a), B = V(...b), o = V(...off), P = A.clone().add(o), Q = B.clone().add(o), t = Q.clone().sub(P).normalize(), n = o.clone().normalize(), k = Math.min(1.4, P.distanceTo(Q) * .16), pts = [A.clone().addScaledVector(n, .8), P.clone().addScaledVector(n, .9), B.clone().addScaledVector(n, .8), Q.clone().addScaledVector(n, .9), P, Q];
    for (const [e, s] of [[P, 1], [Q, -1]]) for (const q of [-1, 1]) pts.push(e, e.clone().addScaledVector(t, s * k).addScaledVector(n, q * k * .32));
    const L = new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(pts), mat); L.renderOrder = 20; L.frustumCulled = false; parent.add(L); const m = P.clone().add(Q).multiplyScalar(.5); dimText.push({ L, P, Q, o: A.clone().add(B).multiplyScalar(.5), m, p: m.clone().addScaledVector(n, 1.2), text, el: span(text, 'dim') });
  }
  // Aynı ölçünün iki yerleşimi varsa ekranda daha okunur olanı gösterilir
  const T1 = 'Gövde boyu 50 mm', T2 = 'Gövde eni 8 mm', T4 = 'Kök aralığı 14 mm', T5 = 'Yanal kök ofseti 6 mm';
  dim([-34, 0, -9], [16, 0, -9], [0, 0, -7], T1); dim([-34, 0, 0], [16, 0, 0], [0, -46, 0], T1); dim([13, -4, 2], [13, 4, 2], [0, 0, 8], T2); dim([14, -4, 0], [14, 4, 0], [6, 0, 0], T2);
  dim([7, -50.17, 0], [7, 50.17, 0], [21, 0, 0], 'Kanat açıklığı 100,34 mm (nötr)'); dim([-7, 6, 0], [7, 6, 0], [0, 0, 11], T4); dim([-7, 6, 0], [7, 6, 0], [0, 9, 0], T4); dim([-7, 0, 0], [-7, -6, 0], [0, 0, 18], T5); dim([7, 0, 0], [7, -6, 0], [18, 0, 0], T5);
  for (const id of ['FL', 'HL']) { const w = WINGS.find(q => q.id === id), L = WING_CURVES[w.kind].length; dim([0, 0, 0], [0, L, 0], [w.kind === 'fore' ? 9 : -20, 0, 0], `${w.kind === 'fore' ? 'Ön' : 'Arka'} kanat boyu ${tr(L)} mm`, robot.wings[id].pitch); }
  scene.add(dims);
  // Eksenler
  const axes = new THREE.Group(), axText = []; for (const [d, c, t] of [[[1, 0, 0], 0xff5a64, '+X ileri'], [[0, 1, 0], 0x8dff5a, '+Y sol'], [[0, 0, 1], 0x4aa8ff, '+Z yukarı']]) { const a = new THREE.ArrowHelper(V(...d), V(0, 0, 0), 20, c, 2.4, 1.1); a.traverse(o => { if (o.material) { o.material.depthTest = false; o.material.transparent = true; o.renderOrder = 21; o.userData.noAO = true; } }); axes.add(a); const e = span(t, 'ax'); e.style.color = '#' + c.toString(16).padStart(6, '0'); axText.push({ p: V(...d).multiplyScalar(22), el: e }); } scene.add(axes);
  // İzler: uç (kalın) ve firar kenarı ortası (ince); renk 270° geriye doğru söner
  const trails = new THREE.Group(), N = 72, TR = []; for (const w of WINGS) for (const k of [0, 1]) { const L = WING_CURVES[w.kind].length, g = new LineGeometry(), c = new THREE.Color(w.color), C = []; g.setPositions(new Float32Array((N + 1) * 3)); for (let i = 0; i <= N; i++) { const f = Math.pow(1 - i / N, 1.4) * (k ? .55 : 1.5); C.push(c.r * f, c.g * f, c.b * f); } g.setColors(C); const m = new LineMaterial({ vertexColors: true, linewidth: k ? 1.4 : 3.2, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), l = new Line2(g, m); l.frustumCulled = false; l.renderOrder = 8; trails.add(l); TR.push({ w, g, q: k ? [teX(w.kind, .6 * L), w.s * .6 * L, 0] : [0, w.s * L, 0] }); } scene.add(trails);
  // En kısa açıklık çizgisi
  const gap = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(12), 3)), new THREE.LineBasicMaterial({ color: 0xffffff, depthTest: false, transparent: true })); gap.frustumCulled = false; gap.renderOrder = 22; gap.visible = false; scene.add(gap); const gapT = span('', '');

  const show = { labels: false, dims: false, axes: false, trails: false };
  const put = (e, x, y) => { e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; };
  function update(psi, p, W, H, free, col) {
    dims.visible = show.dims; axes.visible = show.axes; trails.visible = show.trails; for (const id of ['FL', 'HL']) robot.wings[id].pitch.children.forEach(o => { if (o.isLineSegments && !show.dims) o.visible = false; });
    if (show.trails) for (const t of TR) { const a = t.g.attributes.instanceStart.data, A = a.array; let q = pointAt(t.w, t.q, psi, p); for (let i = 0; i < N; i++) { const n = pointAt(t.w, t.q, psi - (i + 1) / N * Math.PI * 1.5, p); A.set(q, i * 6); A.set(n, i * 6 + 3); q = n; } a.needsUpdate = true; }
    const pr = o => { o.project(camera); return [(o.x + 1) / 2 * W, (1 - o.y) / 2 * H, o.z < 1]; };
    if (show.dims) { const best = {}; for (const d of dimText) { const f = q => { const r = pr(d.L.localToWorld(v.copy(q))); return r; }, a = f(d.P), b = f(d.Q), o = f(d.o), m = f(d.m); d.len = Math.hypot(a[0] - b[0], a[1] - b[1]); d.sc = Math.min(1, d.len / 40) * Math.min(1, Math.hypot(o[0] - m[0], o[1] - m[1]) / 40); if (!best[d.text] || d.sc > best[d.text].sc + .02) best[d.text] = d; } for (const d of dimText) d.L.visible = best[d.text] === d && d.sc > .25; }
    for (const d of dimText) { d.el.hidden = !show.dims || !d.L.visible; if (!d.el.hidden) { const [x, y, z] = pr(d.L.localToWorld(v.copy(d.p))); d.el.hidden = !z; put(d.el, x - d.el.offsetWidth / 2, y - 12); } }
    for (const d of axText) { d.el.hidden = !show.axes; if (show.axes) { const [x, y, z] = pr(v.copy(d.p)); d.el.hidden = !z; put(d.el, x - 20, y - 12); } }
    const on = col && col.show; gap.visible = !!on; gapT.hidden = !on; if (on) { const a = gap.geometry.attributes.position; let k = 0; for (const c of col.list) { a.setXYZ(k++, ...c.a); a.setXYZ(k++, ...c.b); } a.needsUpdate = true; gap.geometry.setDrawRange(0, k); gap.material.color.set(col.hit ? 0xff4048 : 0xffffff); const m = col.list[0]; const [x, y] = pr(v.set((m.a[0] + m.b[0]) / 2, (m.a[1] + m.b[1]) / 2, (m.a[2] + m.b[2]) / 2)); gapT.className = col.hit ? 'hit' : ''; gapT.textContent = col.hit ? 'GİRİŞİM' : `${m.distance.toLocaleString('tr-TR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })} mm`; put(gapT, x + 12, y - 30); }
    svg.style.display = show.labels ? '' : 'none'; if (!show.labels) { for (const i of items) i.el.hidden = true; return; }
    const cx = free.x + free.w / 2, sides = [[], []]; for (const i of items) { const [x, y, z] = pr(i.c.group.localToWorld(v.copy(i.p))); i.x = x; i.y = y; i.on = z && x > -50 && x < W + 50; i.el.hidden = !i.on; i.l.style.display = i.d.style.display = i.on ? '' : 'none'; if (i.on) sides[x < cx ? 0 : 1].push(i); }
    sides.forEach((S, k) => { S.sort((a, b) => a.y - b.y); const h = 31, top = free.y + 8, n = S.length; let y = Math.max(top, Math.min(...S.map(i => i.y)) - n * 5); const pos = S.map(i => (y = Math.max(y, i.y - 40), y += h, y - h)), over = Math.max(0, pos.at(-1) + h - (free.y + free.h)); S.forEach((i, j) => { const Y = Math.max(top + j * h, pos[j] - over), w = i.el.offsetWidth, X = k ? free.x + free.w - w - 6 : free.x + 6, ex = k ? X : X + w; put(i.el, X, Y); i.l.setAttribute('points', `${ex},${Y + 13} ${ex + (k ? -16 : 16)},${Y + 13} ${i.x.toFixed(1)},${i.y.toFixed(1)}`); i.d.setAttribute('cx', i.x); i.d.setAttribute('cy', i.y); }); });
  }
  return { show, update };
}
