// Eşzamanlı grafikler: bir çevrimin (ψ = 0…360°) eğrileri ve hareketli zaman imleci.
import { WINGS, D2R, TAU } from './params.js';
import { angles, angularVelocity, tipAt, tipSpeed } from './kinematics.js';

const F = WINGS[0], H = WINGS[2], CY = '#39e0ff', LI = '#b8ff3c', N = 180;
const nf = (v, d) => (Math.abs(v) < .5 * 10 ** -d ? 0 : v).toLocaleString('tr-TR', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−');
const mag = (w, a, p) => Math.hypot(...angularVelocity(w, a, p));
const DEF = [
  { t: 'Ön kanat çırpma φ', u: '°', d: 1, f: [(a, p) => angles(F, a, p).phi / D2R], sym: 1 },
  { t: 'Arka kanat çırpma φ', u: '°', d: 1, f: [null, (a, p) => angles(H, a, p).phi / D2R], sym: 1 },
  { t: 'Kanat eğimi θ', u: '°', d: 1, f: [(a, p) => angles(F, a, p).theta / D2R, (a, p) => angles(H, a, p).theta / D2R], sym: 1 },
  { t: 'Açısal hız |ω|', u: 'rad/s', d: 0, f: [(a, p) => mag(F, a, p), (a, p) => mag(H, a, p)] },
  { t: 'Kanat ucu z', u: 'mm', d: 1, f: [(a, p) => tipAt(F, a, p)[2], (a, p) => tipAt(H, a, p)[2]], sym: 1 },
  { t: 'Kanat ucu hızı', u: 'm/s', d: 2, f: [(a, p) => tipSpeed(F, a, p) / 1000, (a, p) => tipSpeed(H, a, p) / 1000] },
  { t: 'Faz farkı Δ', u: '°', d: 0, hist: 1 }
];

export function makePlots(root) {
  const cell = (t, legend) => { const f = document.createElement('figure'), c = document.createElement('figcaption'), s = document.createElement('span'), b = document.createElement('b'), v = document.createElement('canvas'); s.textContent = t; if (legend) b.append(...legend); c.append(s, b); f.append(c, v); root.append(f); return { v, b, g: v.getContext('2d') }; };
  const sp = c => { const e = document.createElement('i'); e.className = c; e.style.fontStyle = 'normal'; e.style.display = 'block'; return e; };
  const dia = cell('Faz diyagramı', [sp('f'), sp('h')]), P = DEF.map(d => ({ d, ...cell(`${d.t} (${d.u})`, [sp('f'), sp('h')]), back: document.createElement('canvas') }));
  const hist = new Float32Array(200).fill(90); let key = '';
  const fit = o => { const r = Math.min(2, devicePixelRatio || 1), w = Math.round(o.v.clientWidth * r), h = Math.round(o.v.clientHeight * r); if (o.v.width !== w || o.v.height !== h) { o.v.width = w; o.v.height = h; o.dirty = true; } return [w, h, r]; };
  function curves(o, w, h, r, p) {
    const c = o.back, g = c.getContext('2d'); c.width = w; c.height = h; const { d } = o;
    const Y = d.f.map(f => f && Float64Array.from({ length: N + 1 }, (_, i) => f(i / N * TAU, p))); let m = 1e-6, lo = 0; for (const y of Y) if (y) for (const v of y) m = Math.max(m, Math.abs(v)); if (d.sym) lo = -m;
    const py = v => h - 3 * r - (v - lo) / (m - lo) * (h - 8 * r); o.py = py; o.Y = Y;
    g.strokeStyle = 'rgba(120,175,225,.2)'; g.lineWidth = r; g.beginPath(); for (let k = 0; k <= 4; k++) { const x = Math.round(k / 4 * (w - 1)) + .5; g.moveTo(x, 0); g.lineTo(x, h); } g.moveTo(0, py(0)); g.lineTo(w, py(0)); g.stroke();
    Y.forEach((y, k) => { if (!y) return; g.strokeStyle = k ? LI : CY; g.lineWidth = 1.8 * r; g.beginPath(); y.forEach((v, i) => g[i ? 'lineTo' : 'moveTo'](i / N * w, py(v))); g.stroke(); });
    if (m < 1e-4) return; g.fillStyle = '#8fa8c2'; g.font = `500 ${12 * r}px "Saira Semi Condensed",sans-serif`; g.textBaseline = 'top'; g.fillText(nf(m, m < 10 ? 1 : 0), 3 * r, 1 * r); if (d.sym) { g.textBaseline = 'bottom'; g.fillText(nf(-m, m < 10 ? 1 : 0), 3 * r, h - 1 * r); }
  }
  // meas: 3B modelin matrislerinden ölçülen faz farkı (derece)
  return function draw(psi, p, meas) {
    if (!root.offsetWidth) return;
    const k = [p.freq, p.flapAmp, p.pitchAmp, p.phase, p.flex, p.bendMax, p.twistMax, p.rootSepTest].join(), ch = k !== key; key = k;
    const u = ((psi / TAU) % 1 + 1) % 1;
    for (const o of P) {
      const [w, h, r] = fit(o); if (!w) continue; const { g, d } = o; g.clearRect(0, 0, w, h);
      if (d.hist) {
        hist.copyWithin(0, 1); hist[hist.length - 1] = meas; const y = v => h / 2 - v / 180 * (h / 2 - 5 * r);
        g.strokeStyle = 'rgba(120,175,225,.2)'; g.lineWidth = r; g.beginPath(); for (const v of [-180, -90, 0, 90, 180]) { g.moveTo(0, y(v)); g.lineTo(w, y(v)); } g.stroke();
        g.strokeStyle = LI; g.lineWidth = 1.8 * r; g.beginPath(); hist.forEach((v, i) => g[i && Math.abs(v - hist[i - 1]) < 180 ? 'lineTo' : 'moveTo'](i / (hist.length - 1) * (w - 6 * r), y(v))); g.stroke(); g.fillStyle = '#fff'; g.beginPath(); g.arc(w - 6 * r, y(meas), 3 * r, 0, 7); g.fill();
        o.b.lastChild.textContent = nf(meas, d.d); continue;
      }
      if (ch || o.dirty) { curves(o, w, h, r, p); o.dirty = false; }
      g.drawImage(o.back, 0, 0); const x = u * w; g.strokeStyle = 'rgba(255,255,255,.75)'; g.lineWidth = r; g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke();
      d.f.forEach((f, i) => { if (!f) return; const v = f(psi, p); g.fillStyle = i ? LI : CY; g.beginPath(); g.arc(x, o.py(v), 3.4 * r, 0, 7); g.fill(); g.strokeStyle = '#061022'; g.stroke(); o.b.children[i].textContent = nf(v, d.d); });
    }
    const [w, h, r] = fit(dia), { g } = dia; if (!w) return; g.clearRect(0, 0, w, h); const R = Math.min(w, h) / 2 - 5 * r, cx = w / 2, cy = h / 2, a = psi, b = psi + p.phase * D2R;
    g.lineWidth = r; g.strokeStyle = 'rgba(120,175,225,.4)'; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.moveTo(cx - R, cy); g.lineTo(cx + R, cy); g.moveTo(cx, cy - R); g.lineTo(cx, cy + R); g.stroke();
    g.fillStyle = 'rgba(184,255,60,.22)'; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, R * .55, -a, -b, p.phase > 0); g.closePath(); g.fill();
    for (const [q, c] of [[a, CY], [b, LI]]) { const X = cx + Math.cos(q) * R, Y = cy - Math.sin(q) * R; g.strokeStyle = g.fillStyle = c; g.lineWidth = 2.2 * r; g.beginPath(); g.moveTo(cx, cy); g.lineTo(X, Y); g.stroke(); g.beginPath(); g.arc(X, Y, 3.6 * r, 0, 7); g.fill(); }
    dia.b.children[0].textContent = 'ön'; dia.b.children[1].textContent = 'arka';
  };
}
