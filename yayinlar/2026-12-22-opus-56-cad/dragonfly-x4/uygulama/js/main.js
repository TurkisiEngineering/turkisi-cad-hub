// Uygulama: durum, arayüz, etkileşim ve döngü.
import * as THREE from 'three';
import { WINGS, WING_CURVES, REF, DEFAULTS, PHASE_PRESETS, D2R, TAU } from './params.js';
import { angles, tipAt, tipSpeed, flexState } from './kinematics.js';
import { makeMaterials } from './materials.js';
import { buildRobot } from './robot.js';
import { makeStage } from './stage.js';
import { makePlots } from './plots.js';
import { makeAnnotations } from './annotate.js';
import { wingPair } from './collision.js';
import { midSurface, meshArea, veinsInside } from './wings.js';
import { cameraAt, stageAt, CHAPTERS } from './cinema.js';
import { makeSolverPort } from './solver.js';
import * as X from './exports.js';

const $ = i => document.getElementById(i), V = (x, y, z) => new THREE.Vector3(x, y, z), el = (t, o = {}, ...c) => { const e = Object.assign(document.createElement(t), o); e.append(...c); return e; };
const nf = (v, d = 2) => (Math.abs(v) < .5 * 10 ** -d ? 0 : v).toLocaleString('tr-TR', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−');
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const tick = () => new Promise(r => setTimeout(r, 0)), prog = v => { $('load').querySelector('b').style.width = v + '%'; };

async function boot(saved = {}) {
  prog(15); await tick();
  const p = { ...DEFAULTS, ...saved.p }, st = { psi: saved.psi ?? .9, t: saved.t ?? 0, playing: saved.playing ?? !calm, slow: saved.slow ?? true, neutral: false, tab: saved.tab ?? 'State', cine: false, ct: 0 };
  const flags = { exploded: false, inner: false, ghost: false, wire: false, trails: true, dims: false, axes: false, labels: false, collide: false, auto: false, ...saved.flags };
  const stage = makeStage($('gl')), { scene, camera, controls, renderer } = stage; prog(35); await tick();
  const M = makeMaterials(); prog(45); await tick();
  const bot = buildRobot(M); scene.add(bot.robot); prog(75); await tick();
  const ann = makeAnnotations(scene, bot, camera, $('ann'), $('labels')), plots = makePlots($('plots')), solver = makeSolverPort(); X.initSave();

  // ── Doğrulama: beklenen, hesaplanan ve 3B modelden okunan değerler ──
  const tipMesh = id => { const r = bot.wings[id], a = r.meshes.zar.geometry.attributes.position; return V(0, 0, 0).fromBufferAttribute(a, a.count - 1).applyMatrix4(r.meshes.zar.matrixWorld); };
  const readAngles = id => { const e = bot.wings[id].pitch.matrixWorld.elements, s = bot.wings[id].w.s; return { phi: s * Math.atan2(e[6], e[5]) / D2R, theta: -Math.atan2(e[8], e[0]) / D2R }; };
  function validate() {
    const n = { ...DEFAULTS }, rows = [], F = WINGS[0], H = WINGS[2], pose = psi => { bot.explode(0); bot.update(psi, n); bot.robot.updateMatrixWorld(true); };
    const add = (ad, ref, calc, model, u) => rows.push({ ad, ref, calc, model, u, diff: model - ref, ok: Math.abs(model - ref) < 1e-3 && Math.abs(calc - ref) < 1e-3 });
    pose(0); let f = readAngles('FL'), h = readAngles('HL'), cf = angles(F, 0, n), ch = angles(H, 0, n);
    add('Ön φ, t = 0', 0, cf.phi / D2R, f.phi, '°'); add('Ön θ, t = 0', 20, cf.theta / D2R, f.theta, '°'); add('Arka φ, t = 0', 30, ch.phi / D2R, h.phi, '°'); add('Arka θ, t = 0', 0, ch.theta / D2R, h.theta, '°'); add('Arka uç z, t = 0', 20.915, tipAt(H, 0, n)[2], tipMesh('HL').z, 'mm');
    pose(Math.PI / 2); add('Ön uç z, t = T/4', 22.085, tipAt(F, Math.PI / 2, n)[2], tipMesh('FL').z, 'mm');
    let sym = 0; for (let k = 0; k < 24; k++) { pose(k / 24 * TAU); for (const [a, b] of [['FL', 'FR'], ['HL', 'HR']]) { const x = tipMesh(a), y = tipMesh(b); sym = Math.max(sym, Math.abs(x.x - y.x), Math.abs(x.y + y.y), Math.abs(x.z - y.z)); } } add('Sol–sağ ayna farkı', 0, 0, sym, 'mm');
    const geo = [], G = (ad, ref, model, tol, d = 2) => geo.push({ ad, ref, model, diff: model - ref, ok: Math.abs(model - ref) <= tol, d });
    const zero = { ...n, flapAmp: 0, pitchAmp: 0 }; bot.update(0, zero); bot.robot.updateMatrixWorld(true);
    const A = k => meshArea(midSurface(k, 1, 220, 8)); G('Ön kanat alanı (mm²)', 371.83, A('fore'), .02); G('Arka kanat alanı (mm²)', 511.37, A('hind'), .02); G('Toplam alan (mm²)', 1766.40, 2 * A('fore') + 2 * A('hind'), .06); G('Kanat açıklığı (mm)', 100.34, tipMesh('FL').y - tipMesh('FR').y, .001);
    const body = new THREE.Box3(), wid = new THREE.Box3(); for (const c of bot.comps) if (c.kabuk || ['goz', 'tof'].includes(c.id)) { body.expandByObject(c.group, true); } for (const id of ['goz', 'iskelet', 'karin', 'bas']) wid.expandByObject(bot.comps.find(c => c.id === id).group, true);
    G('Gövde boyu (mm)', 50, body.max.x - body.min.x, .05); G('Gövde eni, braketsiz (mm)', 8, wid.max.y - wid.min.y, .05);
    let out = 0, N = 0; for (const w of WINGS) { const v = veinsInside(bot.wings[w.id].geo, w.kind); out += v.out; N += v.n; } G('Sınır dışı damar köşesi', 0, out, 0, 0);
    let res = 0; for (let k = 0; k < 90; k++) res = Math.max(res, bot.update(k / 90 * TAU, n).residual); G('Çubuk kapanış artığı (mm)', 0, res, 1e-9, 4);
    bot.explode(p.explode); bot.update(st.psi, p); return { rows, geo };
  }
  const cells = (tr, a) => a.forEach(x => tr.append(x instanceof Node ? x : el('td', { textContent: x }))), mark = ok => el('td', { className: ok ? 'ok' : 'no', textContent: ok ? 'Geçti' : 'Kaldı' });
  const val = validate(); for (const r of val.rows) { const tr = el('tr'); cells(tr, [`${r.ad} (${r.u})`, nf(r.calc, 3), nf(r.model, 3), nf(r.diff, 3), mark(r.ok)]); tr.title = `Beklenen ${nf(r.ref, 3)} ${r.u}`; $('tVal').append(tr); } for (const r of val.geo) { const tr = el('tr'); cells(tr, [r.ad, nf(r.ref, r.d), nf(r.model, r.d), nf(r.diff, r.d), mark(r.ok)]); $('tGeo').append(tr); }

  // ── Kaydırıcılar ──
  const sliders = {}, fHz = v => `${nf(v, v < 10 ? 1 : 0)} Hz`, deg = v => `${nf(v, 0)}°`, pct = v => `%${nf(v, 0)}`;
  const SL = [
    ['sSpeed', 'speed', 'Oynatma hızı', -3, 0, .01, v => { const s = 10 ** v; return s > .995 ? 'gerçek zaman' : `${nf(1 / s, 1 / s < 10 ? 1 : 0)}× yavaş`; }, () => Math.log10(p.speed), v => { p.speed = 10 ** v; st.slow = false; }],
    ['sMotion', 'freq', 'Çırpma frekansı', 1, 100, 1, fHz, () => p.freq, v => { p.freq = v; if (st.slow) p.speed = 1 / v; }], ['sMotion', 'flapAmp', 'Çırpma genliği', 0, 75, 1, v => `±${deg(v)}`, () => p.flapAmp, v => { p.flapAmp = v; st.neutral = false; }],
    ['sMotion', 'pitchAmp', 'Kanat eğimi genliği', 0, 60, 1, v => `±${deg(v)}`, () => p.pitchAmp, v => { p.pitchAmp = v; st.neutral = false; }], ['sMotion', 'phase', 'Ön/arka faz farkı', -180, 180, 1, v => (v > 0 ? '+' : '') + deg(v), () => p.phase, v => { p.phase = v; }],
    ['sView', 'explode', 'Patlatma mesafesi', 0, 100, 1, pct, () => p.explode * 100, v => { p.explode = v / 100; flags.exploded = v > 0; }], ['sView', 'wing', 'Kanat saydamlığı', 0, 95, 1, pct, () => (1 - p.wingOpacity) * 100, v => { p.wingOpacity = 1 - v / 100; }], ['sView', 'body', 'Gövde saydamlığı', 0, 95, 1, pct, () => (1 - p.bodyOpacity) * 100, v => { p.bodyOpacity = 1 - v / 100; flags.ghost = v > 50; flags.inner = false; }],
    ['sFlex', 'flex', 'Kanat esnekliği', 0, 100, 1, v => v ? pct(v) : 'rijit', () => p.flex * 100, v => { p.flex = v / 100; }], ['sFlex', 'bendMax', 'Uç eğilmesi, en çok', 0, 12, .5, v => `${nf(v, 1)} mm`, () => p.bendMax, v => { p.bendMax = v; }], ['sFlex', 'twistMax', 'Uç burulması, en çok', 0, 35, 1, deg, () => p.twistMax, v => { p.twistMax = v; }],
    ['sCol', 'sep', 'Kök aralığı (yalnız deneme)', 8, 14, .1, v => `${nf(v, 1)} mm`, () => p.rootSepTest, v => { p.rootSepTest = v; }]
  ];
  for (const [box, id, ad, a, b, s, fmt, get, set] of SL) { const o = el('output'), i = el('input', { type: 'range', id: 'r-' + id, min: a, max: b, step: s }), sync = () => { const v = get(); if (document.activeElement !== i || Math.abs(+i.value - v) > s) i.value = v; o.textContent = fmt(v); i.style.setProperty('--f', (v - a) / (b - a) * 100 + '%'); }; i.addEventListener('input', () => { stopCine(); set(+i.value); apply(); }); i.setAttribute('aria-label', ad); $(box).append(el('label', { className: 'sl' }, ad, o, i)); sliders[id] = sync; }

  // ── Düğmeler ──
  const press = (b, v) => b.setAttribute('aria-pressed', !!v);
  $('bPlay').onclick = () => { stopCine(); st.playing = !st.playing; st.neutral = false; apply(); };
  $('bStep').onclick = () => { stopCine(); st.playing = false; st.neutral = false; advance(5 / 360 / p.freq); apply(); };          // 5° faz
  $('bSlow').onclick = () => { stopCine(); st.slow = true; p.speed = 1 / p.freq; st.playing = true; st.neutral = false; apply(); };
  $('bReset').onclick = () => { stopCine(); Object.assign(p, DEFAULTS); Object.assign(st, { psi: 0, t: 0, playing: true, slow: true, neutral: false }); for (const k in flags) flags[k] = k === 'trails'; pick(null); apply(); view('iso'); };
  const presetB = PHASE_PRESETS.map(q => { const b = el('button', { textContent: `${q.ad} ${q.deg > 0 && q.deg < 180 ? '+' : ''}${String(q.deg).replace('-', '−')}°` }); b.onclick = () => { stopCine(); p.phase = q.deg; apply(); }; $('presets').append(b); return [b, q.deg]; });
  const TG = [['neutral', 'Nötr geometri'], ['exploded', 'Patlatılmış montaj'], ['inner', 'İç mekanizma'], ['ghost', 'Saydam gövde'], ['wire', 'Tel kafes'], ['trails', 'Kanat izleri'], ['dims', 'Mühendislik ölçüleri'], ['axes', 'Koordinat eksenleri'], ['labels', 'Bileşen etiketleri'], ['collide', 'Çarpışma denetimi']], tgB = {};
  let anim = null;
  for (const [k, ad] of TG) { const b = tgB[k] = el('button', { textContent: ad }); b.onclick = () => { stopCine(); if (k === 'neutral') { st.neutral = !st.neutral; st.playing = !st.neutral; } else flags[k] = !flags[k];
      if (k === 'exploded') { const a = p.explode, z = flags.exploded ? 1 : 0; anim = { t: 0, d: 1.4, f: u => { p.explode = a + (z - a) * u; } }; view('iso', z ? 1.2 : 1); }
      if (k === 'inner') { p.bodyOpacity = flags.inner ? .08 : 1; flags.ghost = false; view(flags.inner ? 'mech' : 'iso'); } if (k === 'ghost') { p.bodyOpacity = flags.ghost ? .18 : 1; flags.inner = false; }
      if (k === 'collide') { if (flags.collide) { tab('State'); open_('right'); } else p.rootSepTest = 14; } apply(); }; $('toggles').append(b); }
  function apply() {
    M.zar.opacity = p.wingOpacity; for (const m of tints.values()) if (m.userData.zar) m.opacity = Math.max(.35, p.wingOpacity); bot.bodyOpacity(p.bodyOpacity); ann.show.trails = flags.trails; ann.show.dims = flags.dims; ann.show.axes = flags.axes; ann.show.labels = flags.labels;
    for (const k in M) M[k].wireframe = flags.wire; for (const k in sliders) sliders[k](); for (const [k] of TG) press(tgB[k], k === 'neutral' ? st.neutral : flags[k]); for (const [b, d] of presetB) press(b, p.phase === d); $('bPlay').textContent = st.playing ? 'Duraklat' : 'Oynat'; press($('bSlow'), st.slow); $('colBox').hidden = !flags.collide;
    const vf = p.freq * p.speed; $('nSpeed').textContent = vf > 12 ? `Görsel frekans ${nf(vf, 1)} Hz. Ekran tazelemesi bu hızda yanıltıcı görünebilir.` : `Görsel frekans ${nf(vf, 2)} Hz, fiziksel ${nf(p.freq, 0)} Hz.`; $('nSpeed').className = 'note' + (vf > 12 ? ' w' : ''); controls.autoRotate = flags.auto; controls.autoRotateSpeed = .9; if (camB) press(camB.orbit, flags.auto);
  }

  // ── Kamera ──
  const pts = [...WINGS.flatMap(w => { const L = WING_CURVES[w.kind].length; return [V(w.root[0], w.s * (6 + L * .9), 20), V(w.root[0], w.s * (6 + L), 0), V(w.root[0], w.s * (6 + L * .9), -18)]; }), V(16, 0, 0), V(-34, 0, 0), V(0, 0, 6)], flat = pts.filter(q => q.z === 0);
  const CAM = { iso: ['İzometrik', [-2, 0, 0], [.76, -.5, .42]], top: ['Üst', [-6, 0, 0], [-.002, 0, 1]], front: ['Ön', [0, 0, 0], [1, 0, .05]], side: ['Yan', [-9, 0, 0], [0, -1, .06]], rear: ['Arka', [0, 0, 0], [-1, 0, .22]], root: ['Kanat kökü', [7, -6, -.2], [.62, -.78, .5], 24], mech: ['İç aktarım', [7, -1.8, -2.2], [.95, -.6, .16], 27] };
  let fly = null, camB = {};
  function view(k, mul = 1) { const [, t, d, D] = CAM[k], tg = V(...t), dir = V(...d).normalize(), P = k === 'side' ? [V(16, 0, 8), V(-34, 0, -10)] : k === 'top' ? flat : pts; flyTo(tg, dir, (D ?? stage.fit(P, tg, dir, k === 'iso' ? 1.03 : .93)) * mul); }
  function flyTo(tg, dir, d, T = 1.15) { const o = camera.position.clone().sub(controls.target), s0 = new THREE.Spherical().setFromVector3(V(o.x, o.z, -o.y)), s1 = new THREE.Spherical().setFromVector3(V(dir.x, dir.z, -dir.y)); let dt = s1.theta - s0.theta; dt = Math.atan2(Math.sin(dt), Math.cos(dt)); fly = { t: 0, T: calm ? .01 : T, a: controls.target.clone(), b: tg, s0, dt, dp: s1.phi - s0.phi, r: Math.log(d / s0.radius) }; }
  const setCam = (tg, th, ph, r) => { const q = V(0, 0, 0).setFromSphericalCoords(r, Math.max(.0015, ph), th); controls.target.copy(tg); camera.position.set(tg.x + q.x, tg.y - q.z, tg.z + q.y); camera.lookAt(tg); };
  for (const k in CAM) { const b = camB[k] = el('button', { textContent: CAM[k][0] }); b.onclick = () => { stopCine(); flags.auto = false; if (k === 'mech' && p.bodyOpacity > .5) { p.bodyOpacity = .08; flags.inner = true; } apply(); view(k); }; $('cams').append(b); }
  camB.orbit = el('button', { textContent: 'Sinematik kamera' }); camB.orbit.onclick = () => { stopCine(); flags.auto = !flags.auto; apply(); }; $('cams').append(camB.orbit);
  controls.addEventListener('start', () => { fly = null; stopCine(); });

  // ── Sunum ──
  const cine = $('cine'), bars = CHAPTERS.map((c, i) => { const li = el('li', {}, el('i')); li.style.flex = (CHAPTERS[i + 1]?.[0] ?? 60) - c[0]; cine.querySelector('ol').append(li); return li.firstChild; }); let keep, chap = -1, isoFit = 170;
  function startCine() { keep = { p: { ...p }, flags: { ...flags }, playing: st.playing, slow: st.slow }; st.cine = true; st.ct = 0; st.playing = true; st.neutral = false; Object.assign(p, DEFAULTS); for (const k in flags) flags[k] = false; pick(null); chap = -1; fly = null; document.body.classList.add('cine'); cine.hidden = false; $('bCine').textContent = 'Sunumu durdur'; relayout(); }
  function stopCine() { if (!st.cine) return; st.cine = false; Object.assign(p, keep.p); Object.assign(flags, keep.flags); st.playing = keep.playing; st.slow = keep.slow; document.body.classList.remove('cine', 'grafik'); cine.hidden = true; $('bCine').textContent = 'Sunumu başlat'; relayout(); apply(); }
  function runCine(dt) {
    st.ct = (st.ct + dt) % 60; const s = stageAt(st.ct), c = cameraAt(st.ct, isoFit); p.explode = s.explode; p.phase = s.phase; if (Math.abs(p.bodyOpacity - s.body) > .004 || (s.body === 1 && p.bodyOpacity !== 1)) { p.bodyOpacity = s.body; bot.bodyOpacity(s.body); } ann.show.trails = s.trail; ann.show.dims = ann.show.axes = ann.show.labels = false; document.body.classList.toggle('grafik', s.graph);
    setCam(V(...c.tg), c.az + Math.PI / 2, Math.PI / 2 - c.el, c.d); const [t0, h, t] = CHAPTERS[s.chapter]; if (chap !== s.chapter + s.sub) { chap = s.chapter + s.sub; cine.querySelector('h2').textContent = h; cine.querySelector('p').textContent = t || s.sub; } bars.forEach((b, i) => { b.style.width = i < s.chapter ? '100%' : i > s.chapter ? '0' : (st.ct - t0) / ((CHAPTERS[i + 1]?.[0] ?? 60) - t0) * 100 + '%'; });
  }
  $('bCine').onclick = () => st.cine ? stopCine() : startCine();
  $('bFull').onclick = async () => { try { document.fullscreenElement ? await document.exitFullscreen() : await document.documentElement.requestFullscreen(); } catch { document.body.classList.add('clean'); press($('bHide'), true); toast('Tarayıcı tam ekrana izin vermedi; paneller gizlendi.'); relayout(); } };
  document.addEventListener('fullscreenchange', () => { $('bFull').textContent = document.fullscreenElement ? 'Tam ekrandan çık' : 'Tam ekran'; });
  $('bHide').onclick = () => { press($('bHide'), document.body.classList.toggle('clean')); relayout(); };
  let tt; function toast(s) { $('toast').textContent = s; $('toast').hidden = false; clearTimeout(tt); tt = setTimeout(() => { $('toast').hidden = true; }, 3800); }

  // ── Sekmeler, mobil çubuk ──
  const TB = { State: 'Durum', Part: 'Parça', Val: 'Doğrulama', Exp: 'Dışa aktar' }, tbB = {}; function tab(k) { st.tab = k; for (const q in TB) { $('p' + q).hidden = q !== k; tbB[q].setAttribute('aria-selected', q === k); press(tbB[q], q === k); } }
  for (const k in TB) { tbB[k] = el('button', { textContent: TB[k] }); tbB[k].setAttribute('role', 'tab'); tbB[k].onclick = () => tab(k); $('tabs').append(tbB[k]); } tab(st.tab);
  const dock = { left: 'Kontrol', right: 'Analiz', plots: 'Grafik' }; function open_(k) { if (innerWidth > 1279) return; for (const q in dock) document.body.classList.toggle('o-' + q, q === k); for (const b of $('dock').children) press(b, b.dataset.k === k); relayout(); }
  for (const k in dock) { const b = el('button', { textContent: dock[k] }); b.dataset.k = k; b.onclick = () => open_(document.body.classList.contains('o-' + k) ? null : k); $('dock').append(b); } { const b = el('button', { textContent: 'Kapat' }); b.onclick = () => open_(null); $('dock').append(b); }

  // ── Dışa aktarma ──
  const sel = el('select', { id: 'selWing' }, ...WINGS.map(w => el('option', { value: w.id, textContent: `${w.id} · ${w.ad}` }))); sel.style.cssText = 'width:100%;min-height:34px;background:#0d2040;border:1px solid var(--line);border-radius:5px;padding:4px 8px;margin-top:4px'; const cw = () => WINGS.find(w => w.id === sel.value), inC = !!window.claude?.use;
  const EXP = [['Montaj modeli, GLB', `metre, +Y yukarı${inC ? '; ZIP içinde' : ''}`, async () => { const e = p.explode; bot.explode(0); clearTint(); const d = await X.assemblyGLB(bot.robot); bot.explode(e); return [[{ name: 'dragonfly_x4_montaj.glb', data: d }], 'dragonfly_x4_montaj_glb.zip']; }],
    ['Kanat katısı, STL', 'mm, 0,010 mm kalınlıkta kapalı katı', async () => [[{ name: `kanat_${sel.value}_mm.stl`, data: X.wingSTL(cw()) }]]], ['Kanat yüzeyi, OBJ', `metre, orta yüzey${inC ? '; ZIP içinde' : ''}`, async () => [[{ name: `kanat_${sel.value}_m.obj`, data: X.wingOBJ(cw()) }], `kanat_${sel.value}_obj.zip`]],
    ['Kanat ağı, CSV', 'dört kanat; düğümler ve üçgenler, metre; ZIP', async () => { const [a, b] = X.meshCSV(); return [[{ name: 'kanat_dugumleri_m.csv', data: a }, { name: 'kanat_ucgenleri.csv', data: b }], 'kanat_agi_csv.zip']; }], ['Hareket verisi, CSV', '361 örnek × 4 kanat, 1° adım, SI', async () => [[{ name: 'hareket_361_si.csv', data: X.motionCSV(p) }]]], ['Tasarım parametreleri, JSON', 'SI, güncel ayarlarla', async () => [[{ name: 'dragonfly_x4_parametreler.json', data: X.paramsJSON(p) }]]]];
  $('exp').append(el('h2', { textContent: 'Tek kanat için seçim' }), sel); EXP.forEach(([a, b, f], i) => { const q = el('button', {}, a, el('small', { textContent: b })); q.onclick = async () => { q.disabled = true; try { const r = await f(); await X.save(...r); toast(`${a}: dosya hazır.`); } catch (e) { toast(e.message); } q.disabled = false; }; if (i === 0) $('exp').prepend(q); else $('exp').append(q); if (i === 2) $('exp').append(el('h2', { textContent: 'Çözücü verisi', style: 'margin-top:12px' })); });
  $('exp').append(el('p', { className: 'note', textContent: 'Aerodinamik çözücü bağlı değil. Uygulama kaldırma, itki veya akış değeri üretmez. Hareket verisi güncel ayarları kullanır.' }));

  // ── Seçim ve vurgulama ──
  var tints = new Map(); let picked = null, hot = new Set();
  const tintMat = (m, kind) => { const k = m.uuid + kind; if (!tints.has(k)) { const c = m.clone(); c.onBeforeCompile = m.onBeforeCompile; c.userData = { zar: m === M.zar }; if (kind === 'hit') { c.color?.set(0xff2a34); c.map = null; } c.emissive?.set(kind === 'hit' ? 0xff1020 : 0x1fd0ff); c.emissiveIntensity = kind === 'hit' ? 1.1 : .3; if (c.userData.zar) { c.emissiveIntensity *= .6; c.opacity = Math.max(.35, p.wingOpacity); } tints.set(k, c); } const c = tints.get(k); c.wireframe = m.wireframe; if (m === M.karbonKabuk) { c.transparent = m.transparent; c.opacity = Math.max(m.opacity, .35); } return c; };
  const tint = (g, kind) => g.traverse(o => { if (!o.isMesh) return; o.userData.mat0 ??= o.material; o.material = kind ? tintMat(o.userData.mat0, kind) : o.userData.mat0; });
  function retint() { for (const c of bot.comps) if (c.dirty) { tint(c.group, null); c.dirty = false; } if (picked) { tint(picked.group, 'sel'); picked.dirty = true; } for (const id of hot) { const c = bot.comps.find(q => q.id === 'kanat_' + id); tint(c.group, 'hit'); c.dirty = true; } }
  function clearTint() { const a = picked, h = hot; picked = null; hot = new Set(); retint(); picked = a; hot = h; queueMicrotask(retint); }
  function pick(c) { picked = c; retint(); const b = $('part'); if (!c) { b.replaceChildren(el('p', { textContent: 'Bilgisini görmek için modelde bir parçaya tıklayın.' })); return; } const dl = el('dl'); for (const [k, v] of [['Ölçü', c.boyut], ['Malzeme', c.malzeme], ['Mekanik rol', c.rol]]) dl.append(el('dt', { textContent: k }), el('dd', { textContent: v })); b.replaceChildren(el('span', { className: 'tag' + (c.kavramsal ? '' : ' r'), textContent: c.kavramsal ? 'Kavramsal donanım' : 'Referans geometri' }), el('h3', { textContent: c.ad }), el('p', { textContent: c.islev }), dl); tab('Part'); }
  const ray = new THREE.Raycaster(); let down; $('gl').addEventListener('pointerdown', e => { down = [e.clientX, e.clientY]; });
  $('gl').addEventListener('pointerup', e => { if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 5) return; const [W, H] = stage.size; ray.setFromCamera(new THREE.Vector2(e.offsetX / W * 2 - 1, 1 - e.offsetY / H * 2), camera); const of = o => { while (o && !o.userData.c) o = o.parent; return o?.userData.c; }; const h = ray.intersectObject(bot.robot, true).filter(q => q.object.isMesh).map(q => of(q.object)).filter(c => c && !(c.kabuk && p.bodyOpacity < .5)), c = h.find(q => !q.id.startsWith('zar_')) ?? h[0] ?? null; pick(c); if (c) open_('right'); });
  addEventListener('keydown', e => { if (/INPUT|SELECT|BUTTON/.test(document.activeElement?.tagName) && e.code !== 'Escape') return; if (e.code === 'Space') { e.preventDefault(); $('bPlay').click(); } else if (e.code === 'ArrowRight') $('bStep').click(); else if (e.code === 'Escape') { stopCine(); pick(null); } });
  $('gl').addEventListener('wheel', () => { fly = null; stopCine(); }, { passive: true });

  // ── Yerleşim ──
  function relayout() {
    const b = $('stage').getBoundingClientRect(), wide = innerWidth > 1279, R = i => { const e = $(i), r = e.getBoundingClientRect(); return r.width && getComputedStyle(e).display !== 'none' ? r : null; }, f = { x: 0, y: 0, w: b.width, h: b.height };
    if (st.cine) f.h -= 90; else if (wide) { const l = R('left'), r = R('right'), q = R('plots'); if (l) { f.x = l.right + 6; f.w -= f.x; } if (r) f.w -= b.width - r.left + 6; if (q) f.h = q.top; f.y = 50; f.h -= 50; } else { const s = R('left') ?? R('right') ?? R('plots'); f.y = 96; f.h = (s ? s.top : b.height - 108) - 96; }
    f.h = Math.max(120, f.h); stage.layout(f); isoFit = stage.fit(pts, V(-2, 0, 0), V(.55, -.8, .42));
  }
  new ResizeObserver(relayout).observe($('stage')); const redo = () => { relayout(); if (!st.cine && !moved) view('iso'); }; let moved = false; controls.addEventListener('start', () => { moved = true; });

  // ── Durum göstergeleri ──
  const RD = {}, rd = (k, ad, c) => { const d = el('dd', { className: c ?? '' }); $('readout').append(el('dt', { textContent: ad }), d); RD[k] = d; }, hr = () => $('readout').append(el('hr'));
  rd('t', 'Fiziksel süre'); rd('n', 'Çırpma çevrimi'); hr(); rd('pf', 'Ön φ', 'f'); rd('tf', 'Ön θ', 'f'); rd('ph', 'Arka φ', 'h'); rd('th', 'Arka θ', 'h'); hr(); rd('vf', 'Ön uç hızı', 'f'); rd('vh', 'Arka uç hızı', 'h'); rd('zf', 'Ön uç z', 'f'); rd('zh', 'Arka uç z', 'h'); hr(); rd('ar', 'İzdüşüm kanat alanı'); rd('sp', 'Anlık kanat açıklığı'); rd('sep', 'Ön–arka en küçük ara'); hr(); rd('kz', 'Kızak z, ön / arka'); rd('sol', 'Aerodinamik çözücü');
  const AF = 2 * WING_CURVES.fore.areaRef, AH = 2 * WING_CURVES.hind.areaRef; let col = null, lastHud = 0, frames = 0, slowN = 0, acc = 0, auto = !saved.q;
  function hud(ms) {
    const F = WINGS[0], H = WINGS[2], a = angles(F, st.psi, q()), b = angles(H, st.psi, q()), tf = tipAt(F, st.psi, q()), th = tipAt(H, st.psi, q());
    RD.t.textContent = `${nf(st.t * 1000, 2)} ms`; RD.n.textContent = nf(st.psi / TAU, 2); RD.pf.textContent = `${nf(a.phi / D2R, 1)}°`; RD.tf.textContent = `${nf(a.theta / D2R, 1)}°`; RD.ph.textContent = `${nf(b.phi / D2R, 1)}°`; RD.th.textContent = `${nf(b.theta / D2R, 1)}°`; RD.vf.textContent = `${nf(tipSpeed(F, st.psi, q()) / 1000)} m/s`; RD.vh.textContent = `${nf(tipSpeed(H, st.psi, q()) / 1000)} m/s`; RD.zf.textContent = `${nf(tf[2])} mm`; RD.zh.textContent = `${nf(th[2])} mm`;
    RD.ar.textContent = `${nf(AF * Math.abs(Math.cos(a.phi) * Math.cos(a.theta)) + AH * Math.abs(Math.cos(b.phi) * Math.cos(b.theta)), 1)} mm²`; RD.sp.textContent = `${nf(2 * Math.max(Math.abs(tf[1]), Math.abs(th[1])))} mm`; RD.sep.textContent = p.explode > .001 ? 'patlatılmış' : col?.hit ? 'GİRİŞİM' : `${nf(col?.d ?? 0)} mm`; RD.sep.className = col?.hit && p.explode < .001 ? 'no' : ''; const S = bot.state; RD.kz.textContent = `${nf(S.flap.FL.z)} / ${nf(S.flap.HL.z)} mm`; RD.sol.textContent = solver.name ?? 'bağlı değil';
    const mx = p.flapAmp; $('nMech').className = 'note' + (mx > 66 || !S.ok ? ' w' : ''); $('nMech').textContent = !S.ok ? 'Mekanizma bu genlikte kapanmıyor.' : mx > 66 ? 'Uyarı: ±66° üzerinde külbütör ölü noktaya yaklaşır; bu mekanizma o genliği güvenilir süremez.' : 'Kanat açıları öngörülür; kızak ve çubuk konumları çubuk boyu kısıtından çözülür.';
    if (flags.collide) { $('nCol').className = 'note' + (col?.hit ? ' no' : ''); $('nCol').textContent = p.explode > .001 ? 'Denetim için patlatmayı kapatın.' : col?.hit ? 'Girişim bulundu: ön ve arka kanat birbirini kesiyor.' : `Girişim yok. En küçük açıklık ${nf(col?.d ?? 0)} mm. Bu çevrimde görülen en küçük değer ${nf(minSep)} mm.`; }
  }
  const zeroP = { ...p }; const q = () => { if (!st.neutral) return p; Object.assign(zeroP, p, { flapAmp: 0, pitchAmp: 0, flex: 0 }); return zeroP; };
  function advance(dtPhys) { st.t += dtPhys; st.psi += TAU * p.freq * dtPhys; }
  let minSep = 99, sepKey = '', sepPsi = 0;
  function collide() {
    if (p.explode > .001) { col = null; if (hot.size) { hot = new Set(); retint(); } return; } const pp = q(), fs = id => pp.flex > 0 ? flexState(bot.wings[id].w, st.psi, pp) : null, list = (flags.collide ? [['FL', 'HL'], ['FR', 'HR']] : [['FL', 'HL']]).map(([a, b]) => ({ ids: [a, b], ...wingPair(bot.wings[a], bot.wings[b], fs(a), fs(b)) })), d = Math.min(...list.map(c => c.distance)); col = { list, d, hit: d === 0, show: flags.collide };
    const k = [pp.flapAmp, pp.pitchAmp, pp.phase, pp.flex, pp.rootSepTest].join(); if (k !== sepKey || st.psi - sepPsi > TAU) { sepKey = k; sepPsi = st.psi; minSep = d; } minSep = Math.min(minSep, d);
    const h = new Set(); for (const c of list) if (c.distance === 0) c.ids.forEach(i => h.add(i)); if ([...h].join() !== [...hot].join()) { hot = h; retint(); }
  }

  apply(); relayout(); { const [, t, d] = CAM.iso, tg = V(...t), dir = V(...d).normalize(), r = stage.fit(pts, tg, dir); camera.position.copy(tg).addScaledVector(dir, r * 1.5); controls.target.copy(tg); camera.lookAt(tg); view('iso'); if (fly) fly.T = calm ? .01 : 2.4; }
  let last = performance.now(); const modelPhase = () => { const a = readAngles('FL'), b = readAngles('HL'), P = q(), A = P.flapAmp || 1, B = P.pitchAmp || 1; let d = (Math.atan2(b.phi / A, b.theta / B) - Math.atan2(a.phi / A, a.theta / B)) / D2R; d = ((d + 540) % 360) - 180; return P.flapAmp && P.pitchAmp ? (d < -179.99 ? 180 : d) : P.phase; };
  function frame(now) {
    const ms = now - last, dt = Math.min(.05, ms / 1000); last = now;
    if (st.cine) runCine(dt); if (st.playing && !st.neutral) advance(dt * p.speed);
    if (anim) { anim.t += dt / anim.d; const u = Math.min(1, anim.t); anim.f(u * u * (3 - 2 * u)); sliders.explode(); if (u >= 1) anim = null; }
    bot.explode(p.explode); bot.update(st.psi, q()); solver.step(st.t, st.psi, q());
    if (!st.cine) { if (fly) { fly.t += dt / fly.T; const u = Math.min(1, fly.t), e = u * u * u * (u * (6 * u - 15) + 10); setCam(fly.a.clone().lerp(fly.b, e), fly.s0.theta + fly.dt * e, fly.s0.phi + fly.dp * e, fly.s0.radius * Math.exp(fly.r * e)); if (u >= 1) fly = null; } else controls.update(dt); }
    camera.updateMatrixWorld(); bot.robot.updateMatrixWorld(true); if (flags.collide || frames % 3 === 0) collide();
    const [W, H] = stage.size; ann.update(st.psi, q(), W, H, stage.free, col); plots(st.psi, q(), modelPhase()); if (now - lastHud > 90) { lastHud = now; hud(); } stage.render(); frames++;
    if (auto && document.visibilityState === 'visible' && frames > 20 && ms < 400) { acc += ms; if (++slowN === 50) { if (acc / 50 > 27 && stage.quality !== 'hizli') { stage.setQuality(stage.quality === 'yuksek' ? 'dengeli' : 'hizli'); } acc = slowN = 0; } }
  }
  $('load').remove(); renderer.setAnimationLoop(frame); addEventListener('resize', redo);
  window.claude?.hot?.snapshot?.(() => ({ p: st.cine ? keep.p : { ...p }, flags: st.cine ? keep.flags : { ...flags }, psi: st.psi, t: st.t, playing: st.playing, slow: st.slow, tab: st.tab }));
  return window.X4 = { p, st, flags, bot, stage, solver, validation: val, apply, view, startCine, stopCine, pick, frame, setAuto: v => { auto = v; }, get col() { return col; }, exports: X, seek: t => { st.ct = t; } };
}
const start = d => boot(d ?? {}).catch(e => { console.error(e); const l = $('load'); if (l) l.firstChild.textContent = 'Model açılamadı. Tarayıcınızda WebGL 2 açık olmalı.'; });
const hot = window.claude?.hot; hot?.ready ? hot.ready(start) : start(hot?.data);
