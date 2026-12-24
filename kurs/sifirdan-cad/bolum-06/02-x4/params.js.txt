// Tasarım parametreleri. Uzunluklar mm, açılar derece; SI'ya çeviri yalnız dışa aktarımda yapılır.
export const MM = 1e-3, D2R = Math.PI / 180, TAU = Math.PI * 2;

// Kübik Bézier kontrol noktaları: yerel (x, r). r = kanat kökünden uzaklık.
export const WING_CURVES = {
  fore: {
    length: 44.17, areaRef: 371.83,
    le: [[0.925997, 0], [1.959783, 14.723333], [5.532377, 29.446667], [0, 44.17]],
    te: [[-2.777992, 0], [-5.879348, 14.723333], [-16.597131, 29.446667], [0, 44.17]]
  },
  hind: {
    length: 41.83, areaRef: 511.37,
    le: [[2.139368, 0], [5.390488, 13.943333], [4.695103, 27.886667], [0, 41.83]],
    te: [[-6.418103, 0], [-16.171463, 13.943333], [-14.085308, 27.886667], [0, 41.83]]
  }
};

export const WINGS = [
  { id: 'FL', kind: 'fore', s: 1, root: [7, 6, 0], ad: 'Sol ön kanat', color: 0x39e0ff },
  { id: 'FR', kind: 'fore', s: -1, root: [7, -6, 0], ad: 'Sağ ön kanat', color: 0x39e0ff },
  { id: 'HL', kind: 'hind', s: 1, root: [-7, 6, 0], ad: 'Sol arka kanat', color: 0xb8ff3c },
  { id: 'HR', kind: 'hind', s: -1, root: [-7, -6, 0], ad: 'Sağ arka kanat', color: 0xb8ff3c }
];

export const REF = {
  bodyLength: 50, bodyWidth: 8, span: 100.34, totalArea: 1766.40, rootSep: 14, rootOffset: 6,
  membrane: 0.010, spar: 0.30
};

export const DEFAULTS = {
  freq: 30, flapAmp: 30, pitchAmp: 20, phase: 90,
  speed: 1 / 30,          // oynatma hızı: 1 = gerçek zaman
  flex: 0, bendMax: 6, twistMax: 14,
  wingOpacity: 0.3, bodyOpacity: 1, explode: 0,
  rootSepTest: 14         // yalnız çarpışma algılayıcısını denemek için; nominal 14 mm
};

export const PHASE_PRESETS = [
  { ad: 'Eşzamanlı', deg: 0 }, { ad: 'Arka kanat önde', deg: 90 },
  { ad: 'Karşı faz', deg: 180 }, { ad: 'Ön kanat önde', deg: -90 }
];
