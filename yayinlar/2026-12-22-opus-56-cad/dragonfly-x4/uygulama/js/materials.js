// Fiziksel tabanlı malzemeler. Dokular tarayıcıda üretilir, dışarıdan dosya yüklenmez.
import * as THREE from 'three';

const canvas = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return c; };
const tex = (c, srgb, rx = 1, ry = 1) => { const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };

const twill = (dark, light) => canvas(128, 128, (g, W) => {          // 2×2 dimi karbon dokuma
  const n = 8, s = W / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const warp = ((i + j) % 4) < 2, q = warp ? g.createLinearGradient(i * s, 0, (i + 1) * s, 0) : g.createLinearGradient(0, j * s, 0, (j + 1) * s);
    const a = warp ? light : dark; q.addColorStop(0, a[0]); q.addColorStop(.5, a[1]); q.addColorStop(1, a[0]); g.fillStyle = q; g.fillRect(i * s, j * s, s, s);
  }
});
const brushed = () => canvas(256, 256, (g, W) => { g.fillStyle = '#9a9a9a'; g.fillRect(0, 0, W, W); for (let i = 0; i < 2600; i++) { const v = 110 + Math.random() * 90 | 0; g.strokeStyle = `rgba(${v},${v},${v},.35)`; g.beginPath(); const y = Math.random() * W, x = Math.random() * W, l = 20 + Math.random() * 110; g.moveTo(x, y); g.lineTo(x + l, y); g.stroke(); } });

function pcbTexture() {
  return canvas(1024, 256, (g, W, H) => {
    g.fillStyle = '#0b3b33'; g.fillRect(0, 0, W, H);
    let s = 7; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
    g.lineWidth = 2.2; g.strokeStyle = '#1f7a62';
    for (let i = 0; i < 130; i++) { let x = R() * W, y = R() * H; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 3; k++) { const d = 20 + R() * 90; if (R() < .5) x += R() < .5 ? d : -d; else { const e = d * .4 * (R() < .5 ? 1 : -1); x += Math.abs(e); y += e; } g.lineTo(x, y); } g.stroke(); }
    g.fillStyle = '#e0b04a'; for (let i = 0; i < 170; i++) { g.beginPath(); g.arc(R() * W, R() * H, 2.6, 0, 7); g.fill(); }
    g.fillStyle = '#d9efe6'; g.font = '600 22px sans-serif'; g.fillText('DRAGONFLY X4', 330, 30); g.font = '16px sans-serif'; g.fillText('KAVRAMSAL', 30, 244);
  });
}
const battery = () => canvas(512, 256, (g, W, H) => {
  const q = g.createLinearGradient(0, 0, 0, H); q.addColorStop(0, '#c9d3dd'); q.addColorStop(.5, '#8e9aa8'); q.addColorStop(1, '#b8c3cf'); g.fillStyle = q; g.fillRect(0, 0, W, H);
  g.fillStyle = '#0d2347'; g.fillRect(0, 60, W, 136); g.fillStyle = '#b8ff3c'; g.fillRect(0, 60, 14, 136); g.fillStyle = '#eaf6ff'; g.font = '700 60px sans-serif'; g.fillText('Li-Po', 40, 130); g.font = '30px sans-serif'; g.fillText('KAVRAMSAL HÜCRE', 40, 174);
});
const film = () => canvas(256, 256, (g, W) => {                       // yanardöner film kalınlığı haritası
  const im = g.createImageData(W, W); for (let y = 0; y < W; y++) for (let x = 0; x < W; x++) { const u = x / W, v = y / W, h = .5 + .22 * Math.sin(9 * v + 4 * u) + .16 * Math.sin(17 * v - 9 * u + 1) + .12 * Math.sin(31 * u + 13 * v), i = (y * W + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = 255 * Math.min(1, Math.max(0, h)); im.data[i + 3] = 255; } g.putImageData(im, 0, 0);
});

export function makeMaterials() {
  const M = {}, S = (o) => new THREE.MeshStandardMaterial(o), P = (o) => new THREE.MeshPhysicalMaterial(o);
  const cMap = twill(['#0c0f14', '#1a1f28'], ['#1d232d', '#3a4452']), cRough = twill(['#5a5a5a', '#7a7a7a'], ['#444444', '#5a5a5a']), br = brushed();
  const carbon = o => P({ color: 0xffffff, map: tex(cMap, true, .9, .9), roughnessMap: tex(cRough, false, .9, .9), roughness: .8, metalness: .35, clearcoat: 1, clearcoatRoughness: .12, ...o });
  M.karbon = carbon();
  M.karbonKabuk = carbon({ side: THREE.DoubleSide });
  M.titan = S({ color: 0xb4bcc7, metalness: 1, roughness: .74, roughnessMap: tex(br, false, .3, .3) });
  M.titanKoyu = S({ color: 0x7d8795, metalness: 1, roughness: .55, roughnessMap: tex(br, false, .5, .5) });
  M.altin = S({ color: 0xf2bf54, metalness: 1, roughness: .28 });
  M.bakir = S({ color: 0xd9824a, metalness: 1, roughness: .34 });
  M.lime = P({ color: 0xa6f02c, metalness: .7, roughness: .32, clearcoat: .6, emissive: 0x3d6600, emissiveIntensity: .5 });
  M.celik = S({ color: 0x9aa5b4, metalness: 1, roughness: .3 });
  M.siyah = P({ color: 0x14181f, roughness: .5, metalness: .1, clearcoat: .3 });
  M.kapton = P({ color: 0xe58a1f, roughness: .3, metalness: .1, clearcoat: .8, side: THREE.DoubleSide, emissive: 0x4a1e00, emissiveIntensity: .5 });
  M.pcb = P({ map: tex(pcbTexture(), true), roughness: .42, metalness: .15, clearcoat: .7, clearcoatRoughness: .2 });
  M.pil = S({ map: tex(battery(), true), roughness: .38, metalness: .45 });
  M.cam = P({ color: 0x0a1a2a, roughness: .04, metalness: .2, clearcoat: 1, iridescence: 1, iridescenceIOR: 1.8, envMapIntensity: 1.6 });
  M.gozIc = S({ color: 0x0c1a08, roughness: .6, metalness: .3 });
  M.goz = P({ color: 0x4c9a12, roughness: .22, metalness: .75, clearcoat: 1, clearcoatRoughness: .08, iridescence: 1, iridescenceIOR: 2.1, iridescenceThicknessRange: [260, 420], emissive: 0x0d2400, emissiveIntensity: .5 });
  M.kabloAltin = S({ color: 0xe8b24a, metalness: .9, roughness: .35 });
  M.kabloKirmizi = P({ color: 0xc8283a, roughness: .45, clearcoat: .5 });
  M.kabloSiyah = P({ color: 0x20262f, roughness: .45, clearcoat: .5 });
  // Kanat
  const seen = film();
  M.zar = P({
    color: 0x5fa8d8, transparent: true, opacity: .3, side: THREE.DoubleSide, depthWrite: false, roughness: .13, metalness: 0,
    iridescence: 1, iridescenceIOR: 1.55, iridescenceThicknessRange: [190, 560], iridescenceThicknessMap: tex(seen), specularIntensity: 1, envMapIntensity: 1.5
  });
  M.zar.onBeforeCompile = sh => {                                     // ince film girişimi: 2·n·d·cosθ / λ (gösterim amaçlı renk)
    sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>',
      `float cv = abs(dot(normal, normalize(vViewPosition))), fr = pow(1. - cv, 2.2), ct = sqrt(1. - (1. - cv * cv) / 2.4);
       vec3 film = .5 + .5 * cos(6.28318 * (2. * 1.55 * material.iridescenceThickness * ct / vec3(650., 540., 450.)) + 3.14159);
       float a0 = diffuseColor.a; vec3 sp = totalSpecular / (1. + .9 * dot(totalSpecular, vec3(.33))); float sL = dot(sp, vec3(.3, .55, .15));
       outgoingLight = (totalDiffuse + totalEmissiveRadiance) * .55 + sp * .75 + film * vec3(.55, .8, 1.) * (.13 + .62 * fr);
       diffuseColor.a = clamp(a0 * (.55 + 1.1 * fr) + sL * .9 * smoothstep(0., .25, a0), 0., .9);
       #include <opaque_fragment>`);
  };
  M.kanatKiris = carbon({ metalness: .5 });
  M.damar = S({ color: 0x8b98a8, roughness: .42, metalness: .55 });
  M.hucre = S({ color: 0x9db0c2, roughness: .5, metalness: .35 });
  M.stigma = P({ color: 0xffa31f, roughness: .3, metalness: 0, transparent: true, opacity: .92, clearcoat: 1, emissive: 0xb85a00, emissiveIntensity: .55 });
  for (const k in M) M[k].name = k;
  return M;
}

// Stüdyo yansıma ortamı: lacivert boşlukta yumuşak ışık kutuları
export function studioEnvironment(renderer) {
  const s = new THREE.Scene();
  s.add(new THREE.Mesh(new THREE.SphereGeometry(40, 32, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'varying vec3 d; void main(){ d = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: 'varying vec3 d; void main(){ float h = normalize(d).z; vec3 c = mix(vec3(.018,.035,.075), vec3(.20,.28,.40), smoothstep(-.35,.75,h)); gl_FragColor = vec4(c, 1.); }' })));
  const box = (w, h, x, y, z, c, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  box(12, 9, 5, -7, 9, 0xfff6ea, 3.0); box(4, 11, 11, 3, 4, 0xdcecff, 2.2); box(4, 12, -11, 2, 3, 0x7fd4ff, 2.4); box(12, 3, 0, 12, 3, 0xffffff, 2.2); box(12, 1.6, 0, -12, 1, 0xcfeaff, 1.8); box(2.4, 2.4, -7, -8, 6, 0xc6ff5a, 1.8);
  const g = new THREE.PMREMGenerator(renderer), t = g.fromScene(s, .025).texture; g.dispose(); return t;
}
