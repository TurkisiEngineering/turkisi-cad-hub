// Dışa aktarma. Çözücü dosyaları SI birimlerindedir; STL, CAD alışkanlığına uygun olarak mm'dir (dosya adında yazar).
import * as THREE from 'three';
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js';
import { WINGS, WING_CURVES, REF, MM, TAU, D2R, DEFAULTS } from './params.js';
import { angles, rotation, angularVelocity, tipAt, rootOf } from './kinematics.js';
import { LK } from './linkage.js';
import { midSurface, solidWing } from './wings.js';

const n = v => { const s = (Math.abs(v) < 1e-15 ? 0 : v).toPrecision(9); return String(+s); };

export function motionCSV(p) {                                            // 361 örnek × 4 kanat, 1° faz adımı
  const h = ['time_s', 'wing_id', 'flapping_angle_rad', 'pitch_angle_rad', 'root_x_m', 'root_y_m', 'root_z_m', 'r11', 'r12', 'r13', 'r21', 'r22', 'r23', 'r31', 'r32', 'r33', 'omega_x_rad_s', 'omega_y_rad_s', 'omega_z_rad_s', 'tip_x_m', 'tip_y_m', 'tip_z_m', 'phase_deg'], out = [h.join(',')];
  for (let k = 0; k <= 360; k++) for (const w of WINGS) {
    const psi = k * D2R, { phi, theta } = angles(w, psi, p);
    out.push([n(k / 360 / p.freq), w.id, n(phi), n(theta), ...rootOf(w, p).map(v => n(v * MM)), ...rotation(phi, theta, w.s).map(n), ...angularVelocity(w, psi, p).map(n), ...tipAt(w, psi, p).map(v => n(v * MM)), k].join(','));
  }
  return out.join('\n') + '\n';
}
export function meshCSV() {
  const v = ['wing_id,vertex_id,x_m,y_m,z_m'], t = ['wing_id,triangle_id,v0,v1,v2'];
  for (const w of WINGS) { const m = midSurface(w.kind, w.s, 48, 10); m.V.forEach((q, i) => v.push([w.id, i, ...q.map(c => n(c * MM))].join(','))); m.T.forEach((q, i) => t.push([w.id, i, ...q].join(','))); }
  return [v.join('\n') + '\n', t.join('\n') + '\n'];
}
export function wingSTL(w) {                                              // 10 µm kapalı katı, mm
  const { V, T } = solidWing(w.kind, w.s), b = new ArrayBuffer(84 + T.length * 50), d = new DataView(b); let o = 84;
  [...`Dragonfly X4 ${w.id} wing, units mm, closed 0.010 mm solid`].forEach((c, i) => d.setUint8(i, c.charCodeAt(0))); d.setUint32(80, T.length, true);
  for (const f of T) { const [A, B, C] = f.map(i => V[i]), u = [0, 1, 2].map(k => B[k] - A[k]), q = [0, 1, 2].map(k => C[k] - A[k]), c = [u[1] * q[2] - u[2] * q[1], u[2] * q[0] - u[0] * q[2], u[0] * q[1] - u[1] * q[0]], l = Math.hypot(...c) || 1; for (const x of [c.map(v => v / l), A, B, C]) for (const v of x) { d.setFloat32(o, v, true); o += 4; } o += 2; }
  return b;
}
export function wingOBJ(w) {
  const m = midSurface(w.kind, w.s, 48, 10);
  return [`# Dragonfly X4 ${w.id} kanat orta yüzeyi, birim: metre, yerel q = (x, s*r, 0)`, `o ${w.id}`, ...m.V.map(q => `v ${q.map(c => n(c * MM)).join(' ')}`), ...m.T.map(t => `f ${t.map(i => i + 1).join(' ')}`)].join('\n') + '\n';
}
export function paramsJSON(p) {
  const m = a => a.map(q => q.map(v => +(v * MM).toPrecision(9)));
  return JSON.stringify({
    project: 'TURKISI ENGINEERING — DRAGONFLY X4', units: 'SI (m, s, rad, Hz)',
    conventions: { axes: '+X ileri, +Y sol, +Z yukari', rotation: 'R = Rx(s*phi) * Ry(-theta)', position: 'p = root + R*q, q = (x, s*r, 0), sutun vektorleri', phase: 'psi = 2*pi*f*t; on kanat psi, arka kanat psi + delta', angles: 'phi = A*sin(psi_i), theta = B*cos(psi_i)', side: 's = +1 sol, -1 sag' },
    motion: { frequency_Hz: p.freq, flapping_amplitude_rad: p.flapAmp * D2R, pitch_amplitude_rad: p.pitchAmp * D2R, hindwing_phase_offset_rad: p.phase * D2R, playback_speed: p.speed },
    geometry: { body_length_m: REF.bodyLength * MM, body_max_width_m: REF.bodyWidth * MM, wingspan_m: REF.span * MM, total_wing_area_m2: +(REF.totalArea * 1e-6).toPrecision(8), membrane_thickness_m: REF.membrane * MM, primary_spar_diameter_m: REF.spar * MM, roots_m: Object.fromEntries(WINGS.map(w => [w.id, rootOf(w, p).map(v => +(v * MM).toPrecision(8))])) },
    wings: Object.fromEntries(Object.entries(WING_CURVES).map(([k, c]) => [k, { length_m: c.length * MM, area_m2: +(c.areaRef * 1e-6).toPrecision(8), leading_edge_bezier_xr_m: m(c.le), trailing_edge_bezier_xr_m: m(c.te) }])),
    linkage_conceptual_m: Object.fromEntries(Object.entries(LK).map(([k, v]) => [k, +(v * MM).toPrecision(8)])),
    flexible_wing: { active: p.flex > 0, note: 'Yalniz gosterim; yapisal denklem cozulmez', scale: p.flex, tip_bend_m: p.bendMax * MM, tip_twist_rad: p.twistMax * D2R },
    root_separation_is_nominal: p.rootSepTest === DEFAULTS.rootSepTest,
    provenance: { reference: 'https://www.mdpi.com/2075-4450/17/5/529 (Table 1), proje tanimindan', conceptual: 'Aktuator, kart, pil, kablo, sensor ve baglanti elemanlari kavramsaldir; dogrulanmis degerler degildir', aerodynamics: 'Hesaplanmadi' }
  }, null, 2) + '\n';
}
export async function assemblyGLB(robot) {                                // glTF: metre, +Y yukarı
  robot.updateMatrixWorld(true); const root = new THREE.Group(); root.name = 'Dragonfly_X4'; root.scale.setScalar(MM); root.rotation.x = -Math.PI / 2; const inv = robot.matrixWorld.clone().invert(), M = new THREE.Matrix4();
  robot.traverse(o => {
    if (!o.isMesh) return; const c = o.parent, name = (function f(q) { return q?.userData.c?.id ?? (q?.parent ? f(q.parent) : 'parca'); })(c), mat = o.userData.mat0 ?? o.material; let g = o.geometry;
    if (o.isInstancedMesh) {                                              // örneklenmiş ağları her görüntüleyicinin açabilmesi için birleştir
      const s = g.index ? g.toNonIndexed() : g, k = s.attributes.position.count, P = new Float32Array(k * 3 * o.count), N = new Float32Array(k * 3 * o.count), v = new THREE.Vector3(), nm = new THREE.Matrix3(); g = new THREE.BufferGeometry();
      for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, M); nm.getNormalMatrix(M); for (let j = 0; j < k; j++) { v.fromBufferAttribute(s.attributes.position, j).applyMatrix4(M).toArray(P, (i * k + j) * 3); v.fromBufferAttribute(s.attributes.normal, j).applyMatrix3(nm).normalize().toArray(N, (i * k + j) * 3); } }
      g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3));
    }
    const m = new THREE.Mesh(g, mat); m.name = name; m.applyMatrix4(M.multiplyMatrices(inv, o.matrixWorld)); root.add(m);
  });
  const s = new THREE.Scene(); s.add(root); return new GLTFExporter().parseAsync(s, { binary: true, onlyVisible: false });
}

// Sıkıştırmasız ZIP (CRC-32)
const T32 = Uint32Array.from({ length: 256 }, (_, i) => { for (let k = 0; k < 8; k++) i = i & 1 ? 0xEDB88320 ^ (i >>> 1) : i >>> 1; return i >>> 0; });
const crc = b => { let c = ~0; for (const v of b) c = T32[(c ^ v) & 255] ^ (c >>> 8); return ~c >>> 0; };
export function zip(files) {
  const E = new TextEncoder(), parts = [], dir = []; let off = 0, cd = 0;
  for (const f of files) {
    const d = typeof f.data === 'string' ? E.encode(f.data) : new Uint8Array(f.data), nm = E.encode(f.name), c = crc(d);
    const rec = (sig, len, extra) => { const v = new DataView(new ArrayBuffer(len)); v.setUint32(0, sig, true); let o = 4; if (extra) { v.setUint16(o, 20, true); o += 2; } v.setUint16(o, 20, true); v.setUint16(o + 2, 0x800, true); v.setUint16(o + 6, 0, true); v.setUint16(o + 8, 0x5C21, true); v.setUint32(o + 10, c, true); v.setUint32(o + 14, d.length, true); v.setUint32(o + 18, d.length, true); v.setUint16(o + 22, nm.length, true); return v; };
    const l = rec(0x04034b50, 30), q = rec(0x02014b50, 46, true); q.setUint32(42, off, true); parts.push(l.buffer, nm, d); dir.push(q.buffer, nm); off += 30 + nm.length + d.length; cd += 46 + nm.length;
  }
  const e = new DataView(new ArrayBuffer(22)); e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, cd, true); e.setUint32(16, off, true);
  return new Blob([...parts, ...dir, e.buffer], { type: 'application/zip' });
}
const DIRECT = /\.(csv|json|stl|txt)$/i;
let api; export const initSave = async () => { try { api = window.claude?.use ? await window.claude.use('downloads') : undefined; } catch { api = null; } };
// files: [{name, data}]; platform .glb/.obj uzantısını kabul etmediği için bunlar ZIP içinde verilir
export async function save(files, zipName) {
  const one = files.length === 1 && (DIRECT.test(files[0].name) || !window.claude?.use), name = one ? files[0].name : zipName, data = one ? files[0].data : zip(files);
  if (window.claude?.use) {
    if (!api) throw new Error('Bu görünümde dosya indirme kapalı. Sayfayı Claude içinde açın.');
    try { await api.save({ filename: name, data: typeof data === 'string' ? data : data instanceof Blob ? data : new Blob([data]) }); } catch (e) { throw new Error({ declined: 'İndirme iptal edildi.', rate_limited: 'Açık bir indirme penceresi var; birkaç saniye sonra yeniden deneyin.' }[e?.code] ?? 'Dosya kaydedilemedi. Yeniden deneyin.'); }
  } else { const a = document.createElement('a'), u = URL.createObjectURL(data instanceof Blob ? data : new Blob([data])); a.href = u; a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(u), 5000); }
  return name;
}
