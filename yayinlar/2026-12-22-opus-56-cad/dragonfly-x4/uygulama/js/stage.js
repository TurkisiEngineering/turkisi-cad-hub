// Sahne: ışık, zemin, son işleme, kamera ve yerleşim.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { studioEnvironment } from './materials.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z);
class AOPass extends GTAOPass { _overrideVisibility() { super._overrideVisibility(); this.hid = []; this.scene.traverse(o => { if (o.userData.noAO && o.visible) { o.visible = false; this.hid.push(o); } }); } _restoreVisibility() { super._restoreVisibility(); for (const o of this.hid) o.visible = true; } }

export function makeStage(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  const scene = new THREE.Scene(); scene.environment = studioEnvironment(renderer); scene.environmentIntensity = 1;
  const bc = document.createElement('canvas'); bc.width = 1024; bc.height = 576; { const g = bc.getContext('2d'), q = g.createRadialGradient(512, 262, 20, 512, 288, 620); q.addColorStop(0, '#1a3158'); q.addColorStop(.5, '#0c1a36'); q.addColorStop(1, '#050a17'); g.fillStyle = q; g.fillRect(0, 0, 1024, 576); const im = g.getImageData(0, 0, 1024, 576); for (let i = 0; i < im.data.length; i += 4) { const r = (Math.random() - .5) * 3; im.data[i] += r; im.data[i + 1] += r; im.data[i + 2] += r; } g.putImageData(im, 0, 0); }
  const bg = new THREE.CanvasTexture(bc); bg.colorSpace = THREE.SRGBColorSpace; scene.background = bg;

  // Üç noktalı ışık: anahtar, dolgu, kontur
  const key = new THREE.DirectionalLight(0xfff3e2, 1.9); key.position.set(34, -46, 78); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 7; key.shadow.bias = -.0006; key.shadow.normalBias = .04; Object.assign(key.shadow.camera, { left: -64, right: 64, top: 64, bottom: -64, near: 10, far: 190 });
  const fill = new THREE.DirectionalLight(0x6fc4ff, .9); fill.position.set(40, 60, 18); const rim = new THREE.DirectionalLight(0xbfe8ff, 1.5); rim.position.set(-70, 34, 30); const kick = new THREE.DirectionalLight(0xc4ff63, .55); kick.position.set(-10, -50, -40);
  scene.add(key, fill, rim, kick);

  // Teknik ızgara ve yumuşak temas gölgesi
  const Z = -25, grid = new THREE.Mesh(new THREE.PlaneGeometry(520, 520), new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, vertexShader: 'varying vec2 p; void main(){ p = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: 'varying vec2 p; float g(float s,float w){ vec2 q=p/s, f=abs(fract(q-.5)-.5)/fwidth(q); return 1.-min(min(f.x,f.y)/w,1.); } void main(){ float r=length(p), a=(g(10.,1.)*.05+g(50.,1.)*.12)*smoothstep(200.,10.,r); gl_FragColor=vec4(.2,.55,.8,a); }'
  })); grid.position.z = Z; grid.userData.noAO = true; grid.renderOrder = -2;
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.ShadowMaterial({ opacity: .5, color: 0x01040c })); floor.position.z = Z + .02; floor.receiveShadow = true; floor.userData.noAO = true; floor.renderOrder = -1; scene.add(grid, floor);

  const camera = new THREE.PerspectiveCamera(30, 1, 1, 1500); camera.up.set(0, 0, 1); camera.position.set(100, -130, 80);
  const controls = new OrbitControls(camera, canvas); controls.enableDamping = true; controls.dampingFactor = .08; controls.minDistance = 8; controls.maxDistance = 600; controls.zoomToCursor = true;

  let W = 2, H = 2, quality = 'yuksek', comp, ao, bloom, free = { x: 0, y: 0, w: 2, h: 2 };
  const Q = { yuksek: { dpr: 2, ao: 1, post: 1, shadow: 2048 }, dengeli: { dpr: 1.25, ao: 0, post: 1, shadow: 1024 }, hizli: { dpr: 1, ao: 0, post: 0, shadow: 1024 } };
  function build() {
    comp?.dispose(); comp = null; const q = Q[quality], r = Math.min(q.dpr, devicePixelRatio || 1); renderer.setPixelRatio(r); renderer.setSize(W, H, false); if (!q.post) return;
    comp = new EffectComposer(renderer, new THREE.WebGLRenderTarget(W * r, H * r, { type: THREE.HalfFloatType, samples: 4 })); comp.setPixelRatio(r); comp.setSize(W, H); comp.addPass(new RenderPass(scene, camera));
    if (q.ao) { ao = new AOPass(scene, camera, W, H); ao.updateGtaoMaterial({ radius: 2.4, distanceExponent: 1.4, thickness: 2, scale: 1.25, samples: 12, screenSpaceRadius: false }); ao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 4, radiusExponent: 1, rings: 2, samples: 12 }); ao.blendIntensity = .9; comp.addPass(ao); }
    bloom = new UnrealBloomPass(new THREE.Vector2(W, H), .12, .4, 2.2); comp.addPass(bloom); comp.addPass(new OutputPass());
    key.shadow.mapSize.set(q.shadow, q.shadow); key.shadow.map?.dispose(); key.shadow.map = null;
  }
  // free: panellerin örtmediği alan; optik eksen bu alanın ortasına kaydırılır
  function layout(f) {
    const w = canvas.clientWidth, h = canvas.clientHeight; if (w < 2) return; const size = w !== W || h !== H; W = w; H = h; free = f ?? { x: 0, y: 0, w, h };
    camera.aspect = W / H; camera.setViewOffset(W, H, Math.round(W / 2 - free.x - free.w / 2), Math.round(H / 2 - free.y - free.h / 2), W, H); camera.updateProjectionMatrix(); if (size || (!comp && Q[quality].post)) build();
  }
  // Verilen noktaları serbest alana sığdıran uzaklık
  function fit(points, target, dir, margin = .93) {
    const z = dir.clone().normalize(), up = Math.abs(z.z) > .999 ? V(1, 0, 0) : V(0, 0, 1), x = up.clone().cross(z).normalize(), y = z.clone().cross(x), t = Math.tan(camera.fov * Math.PI / 360), ty = t * free.h / H * margin, tx = t * free.w / H * margin; let d = 10;
    for (const p of points) { const q = p.clone().sub(target); d = Math.max(d, q.dot(z) + Math.abs(q.dot(x)) / tx, q.dot(z) + Math.abs(q.dot(y)) / ty); } return d;
  }
  return { renderer, scene, camera, controls, layout, fit, get free() { return free; }, get size() { return [W, H]; }, get quality() { return quality; }, setQuality(q) { quality = q; build(); }, render() { comp ? comp.render() : renderer.render(scene, camera); } };
}
