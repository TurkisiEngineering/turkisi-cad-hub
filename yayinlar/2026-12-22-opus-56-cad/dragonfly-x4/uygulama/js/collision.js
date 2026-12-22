// Kanat–kanat açıklığı ve girişim. Güncel dönüşümler ve (varsa) esnek köşeler kullanılır.
// Kenar parçası–kenar parçası ve kenar noktası–üçgen uzaklığı en küçük açıklığı verir;
// bir kanadın kenarları öteki kanadın üçgenlerini deliyorsa girişim vardır.
import * as THREE from 'three';
import { WING_CURVES } from './params.js';
import { midSurface } from './wings.js';
import { flexPoint } from './kinematics.js';

const NR = 26, NC = 4, cache = {};
function template(kind, s) {
  return cache[kind + s] ??= (() => {
    const m = midSurface(kind, s, NR, NC), w = NC + 1, rim = []; for (let i = 0; i < NR; i++) rim.push(i * w); rim.push(NR * w); for (let i = NR - 1; i >= 0; i--) rim.push(i * w + NC); rim.push(0);
    return { m, rim, P: new Float64Array(m.V.length * 3) };
  })();
}
function world(rig, fs) {
  const { w } = rig, t = template(w.kind, w.s), e = rig.pitch.matrixWorld.elements, L = WING_CURVES[w.kind].length;
  t.m.V.forEach((q0, i) => { const q = fs ? flexPoint(q0, L, fs) : q0; for (let k = 0; k < 3; k++) t.P[i * 3 + k] = e[k] * q[0] + e[4 + k] * q[1] + e[8 + k] * q[2] + e[12 + k]; }); return t;
}
const clamp = v => v < 0 ? 0 : v > 1 ? 1 : v, best = { d: 1e9, a: [0, 0, 0], b: [0, 0, 0] };
function segSeg(P, a, b, Q, c, d) {
  const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = Q[d] - Q[c], vy = Q[d + 1] - Q[c + 1], vz = Q[d + 2] - Q[c + 2], rx = P[a] - Q[c], ry = P[a + 1] - Q[c + 1], rz = P[a + 2] - Q[c + 2];
  const A = ux * ux + uy * uy + uz * uz, E = vx * vx + vy * vy + vz * vz, f = vx * rx + vy * ry + vz * rz, C = ux * rx + uy * ry + uz * rz, B = ux * vx + uy * vy + uz * vz, D = A * E - B * B;
  let s = D > 1e-12 ? clamp((B * f - C * E) / D) : 0, t = (B * s + f) / E; if (t < 0) { t = 0; s = clamp(-C / A); } else if (t > 1) { t = 1; s = clamp((B - C) / A); }
  const dx = rx + ux * s - vx * t, dy = ry + uy * s - vy * t, dz = rz + uz * s - vz * t, q = dx * dx + dy * dy + dz * dz;
  if (q < best.d) { best.d = q; best.a = [P[a] + ux * s, P[a + 1] + uy * s, P[a + 2] + uz * s]; best.b = [Q[c] + vx * t, Q[c + 1] + vy * t, Q[c + 2] + vz * t]; }
}
const tri = new THREE.Triangle(), pv = new THREE.Vector3(), cv = new THREE.Vector3(), A3 = tri.a, B3 = tri.b, C3 = tri.c;
function sweep(X, Y, hits) {                                              // X'in kenarı, Y'nin yüzeyi
  const P = X.P, Q = Y.P;
  for (const [a, b, c] of Y.m.T) {
    A3.fromArray(Q, a * 3); B3.fromArray(Q, b * 3); C3.fromArray(Q, c * 3);
    const x0 = Math.min(A3.x, B3.x, C3.x), x1 = Math.max(A3.x, B3.x, C3.x), y0 = Math.min(A3.y, B3.y, C3.y), y1 = Math.max(A3.y, B3.y, C3.y), z0 = Math.min(A3.z, B3.z, C3.z), z1 = Math.max(A3.z, B3.z, C3.z);
    for (let i = 0; i < X.rim.length - 1; i++) {
      const p = X.rim[i] * 3, q = X.rim[i + 1] * 3, lim = Math.sqrt(best.d);
      const gx = Math.max(x0 - P[p], P[p] - x1, 0), gy = Math.max(y0 - P[p + 1], P[p + 1] - y1, 0), gz = Math.max(z0 - P[p + 2], P[p + 2] - z1, 0);
      if (gx * gx + gy * gy + gz * gz < lim * lim) { pv.fromArray(P, p); tri.closestPointToPoint(pv, cv); const d = cv.distanceToSquared(pv); if (d < best.d) { best.d = d; best.a = [pv.x, pv.y, pv.z]; best.b = [cv.x, cv.y, cv.z]; } }
      if (Math.min(P[p], P[q]) > x1 || Math.max(P[p], P[q]) < x0 || Math.min(P[p + 1], P[q + 1]) > y1 || Math.max(P[p + 1], P[q + 1]) < y0 || Math.min(P[p + 2], P[q + 2]) > z1 || Math.max(P[p + 2], P[q + 2]) < z0) continue;
      const dx = P[q] - P[p], dy = P[q + 1] - P[p + 1], dz = P[q + 2] - P[p + 2], e1x = B3.x - A3.x, e1y = B3.y - A3.y, e1z = B3.z - A3.z, e2x = C3.x - A3.x, e2y = C3.y - A3.y, e2z = C3.z - A3.z;
      const hx = dy * e2z - dz * e2y, hy = dz * e2x - dx * e2z, hz = dx * e2y - dy * e2x, det = e1x * hx + e1y * hy + e1z * hz; if (Math.abs(det) < 1e-12) continue;
      const sx = P[p] - A3.x, sy = P[p + 1] - A3.y, sz = P[p + 2] - A3.z, u = (sx * hx + sy * hy + sz * hz) / det; if (u < 0 || u > 1) continue;
      const qx = sy * e1z - sz * e1y, qy = sz * e1x - sx * e1z, qz = sx * e1y - sy * e1x, v = (dx * qx + dy * qy + dz * qz) / det; if (v < 0 || u + v > 1) continue;
      const t = (e2x * qx + e2y * qy + e2z * qz) / det; if (t >= 0 && t <= 1) hits.push([P[p] + dx * t, P[p + 1] + dy * t, P[p + 2] + dz * t]);
    }
  }
}
export function wingPair(f, h, ff, fh) {
  const X = world(f, ff), Y = world(h, fh), hits = []; best.d = 1e9;
  for (let i = 0; i < X.rim.length - 1; i++) for (let j = 0; j < Y.rim.length - 1; j++) segSeg(X.P, X.rim[i] * 3, X.rim[i + 1] * 3, Y.P, Y.rim[j] * 3, Y.rim[j + 1] * 3);
  sweep(X, Y, hits); sweep(Y, X, hits);
  return { distance: hits.length ? 0 : Math.sqrt(best.d), a: hits[0] ?? best.a, b: hits[0] ?? best.b, hits };
}
