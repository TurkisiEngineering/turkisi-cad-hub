// Mekanizma çözümü. Kanat açıları VERİLİR (öngörülen hareket); kızak konumları çubuk boyu
// kısıtından kapalı biçimde ÇÖZÜLÜR. Ölçüler kavramsaldır.
//
// Çırpma: külbütör kolu (a) menteşeyle döner, çubuk (L) onu düşey kızağın pimine (y = b) bağlar.
//   |A − B| = L  →  z_kızak = A_z − √(L² − (A_y − b)²)
// Eğim: kanat mili üzerindeki boynuz ucu P, çubukla (Lp) x yönünde kayan kızağa bağlanır.
//   |P − C| = Lp →  x_kızak = P_x − d·√(Lp² − ΔY² − ΔZ²)
export const LK = { a: 2.8, L: 3.4, b: 3.8, horn: 1.6, railY: 3.75, railZ: -1.6, Lp: 4.6 };

export function solveFlap(phi, rootY = 6) {            // sol taraf; sağ taraf ayna
  const A = [rootY - LK.a * Math.cos(phi), -LK.a * Math.sin(phi)], dy = A[0] - LK.b, d = LK.L ** 2 - dy ** 2;
  const z = A[1] - Math.sqrt(Math.max(0, d));
  return { A, z, ok: d > 0, residual: Math.abs(Math.hypot(dy, A[1] - z) - LK.L) };
}
export function solvePitch(phi, theta, dir, rootX, rootY = 6) {
  const c = LK.horn, P = [rootX + c * Math.sin(theta), rootY + c * Math.cos(theta) * Math.sin(phi), -c * Math.cos(theta) * Math.cos(phi)];
  const dy = P[1] - LK.railY, dz = P[2] - LK.railZ, d = LK.Lp ** 2 - dy ** 2 - dz ** 2;
  const x = P[0] - dir * Math.sqrt(Math.max(0, d));
  return { P, x, ok: d > 0, residual: Math.abs(Math.hypot(P[0] - x, dy, dz) - LK.Lp) };
}
