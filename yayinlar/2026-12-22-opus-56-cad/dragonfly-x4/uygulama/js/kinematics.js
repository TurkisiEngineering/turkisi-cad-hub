// Kinematik çekirdek. Three.js'e bağlı değildir; çözücü tarafında da aynen kullanılabilir.
// Sütun vektörleri, q = (x, s·r, 0),  R = Rx(s·φ)·Ry(−θ),  p = kök + R·q
import { D2R, TAU, WING_CURVES } from './params.js';

export const wingPhase = (wing, psi, p) => psi + (wing.kind === 'hind' ? p.phase * D2R : 0);

export function angles(wing, psi, p) {
  const a = wingPhase(wing, psi, p), A = p.flapAmp * D2R, B = p.pitchAmp * D2R;
  return { phi: A * Math.sin(a), theta: B * Math.cos(a), dphi: A * Math.cos(a), dtheta: -B * Math.sin(a) }; // d/dψ
}

// Satır öncelikli 3×3
export function rotation(phi, theta, s) {
  const a = s * phi, b = -theta, ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
  return [cb, 0, sb, sa * sb, ca, -sa * cb, -ca * sb, sa, ca * cb];
}
export const apply = (R, q) => [
  R[0] * q[0] + R[1] * q[1] + R[2] * q[2],
  R[3] * q[0] + R[4] * q[1] + R[5] * q[2],
  R[6] * q[0] + R[7] * q[1] + R[8] * q[2]
];

// ω (dünya eksenleri) = s·φ̇·x̂ − θ̇·Rx(s·φ)·ŷ ,  zaman türevi = d/dψ · 2πf
export function angularVelocity(wing, psi, p) {
  const { phi, dphi, dtheta } = angles(wing, psi, p), w = TAU * p.freq, a = wing.s * phi;
  return [wing.s * dphi * w, -dtheta * w * Math.cos(a), -dtheta * w * Math.sin(a)];
}

// ── Esnek kanat: YALNIZ GÖSTERİM. Yapısal denklem çözülmez. ─────────────────
// Eğilme ve burulma, uçta en büyük olacak şekilde ξ = r/L ile büyütülür; 45° gecikme seçilmiş bir değerdir.
export function flexState(wing, psi, p) {
  const a = wingPhase(wing, psi, p);
  return { bend: p.flex * p.bendMax * Math.sin(a - Math.PI / 4), twist: p.flex * p.twistMax * D2R * Math.cos(a - Math.PI / 8) };
}
export function flexPoint(q, L, fs) {
  const xi = Math.min(1, Math.abs(q[1]) / L), t = fs.twist * Math.pow(xi, 1.5), c = Math.cos(t), s = Math.sin(t);
  return [q[0] * c - q[2] * s, q[1], q[0] * s + q[2] * c + fs.bend * xi * xi];
}

export const rootOf = (wing, p) => [Math.sign(wing.root[0]) * p.rootSepTest / 2, wing.root[1], wing.root[2]];

export function pointAt(wing, q, psi, p) {
  const { phi, theta } = angles(wing, psi, p), L = WING_CURVES[wing.kind].length;
  const v = apply(rotation(phi, theta, wing.s), p.flex > 0 ? flexPoint(q, L, flexState(wing, psi, p)) : q), o = rootOf(wing, p);
  return [o[0] + v[0], o[1] + v[1], o[2] + v[2]];
}
export const tipAt = (wing, psi, p) => pointAt(wing, [0, wing.s * WING_CURVES[wing.kind].length, 0], psi, p);

// mm/s; rijitte ω×(p−kök), esnekte merkezi fark
export function tipSpeed(wing, psi, p) {
  const w = TAU * p.freq;
  if (p.flex > 0) {
    const h = 1e-4, a = tipAt(wing, psi + h, p), b = tipAt(wing, psi - h, p);
    return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) / (2 * h) * w;
  }
  const o = angularVelocity(wing, psi, p), t = tipAt(wing, psi, p), r0 = rootOf(wing, p), r = [t[0] - r0[0], t[1] - r0[1], t[2] - r0[2]];
  return Math.hypot(o[1] * r[2] - o[2] * r[1], o[2] * r[0] - o[0] * r[2], o[0] * r[1] - o[1] * r[0]);
}
