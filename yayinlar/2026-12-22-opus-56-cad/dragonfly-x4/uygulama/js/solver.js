// Aerodinamik çözücü bağlantı noktası. Çözücü bağlanana kadar hiçbir kuvvet, itki veya akış değeri üretilmez.
//   X4.solver.connect({ name, step(frame) { return { ... } } })
// frame SI birimlerindedir: { t, wings: [{ id, phi, theta, root, R, omega, tip }] }
import { WINGS, MM } from './params.js';
import { angles, rotation, angularVelocity, tipAt, rootOf } from './kinematics.js';
export function makeSolverPort() {
  let s = null;
  return {
    connect(x) { if (typeof x?.step !== 'function') throw new TypeError('step(frame) gerekli'); s = x; }, disconnect() { s = null; }, get name() { return s?.name ?? null; }, last: null,
    frame: (t, psi, p) => ({ t, wings: WINGS.map(w => { const { phi, theta } = angles(w, psi, p); return { id: w.id, phi, theta, root: rootOf(w, p).map(v => v * MM), R: rotation(phi, theta, w.s), omega: angularVelocity(w, psi, p), tip: tipAt(w, psi, p).map(v => v * MM) }; }) }),
    step(t, psi, p) { if (s) this.last = s.step(this.frame(t, psi, p)); }
  };
}
