// 60 saniyelik döngüsel sunum. Kamera anahtarları küresel koordinatta: hedef, azimut, yükseliş, uzaklık.
// uzaklık < 10 ise "robotu ekrana sığdıran uzaklığın katı", değilse mm.
const K = [
  [0, [6, 0, 0], -28, 7, 46], [3, [3, 0, 0], -40, 16, .72], [6, [-2, 0, 0], -56, 26, .9],
  [9, [-2, 0, 0], -88, 22, .74], [12, [-2, 0, 0], -128, 16, .74],
  [13.6, [-2, -5, 0], -112, 22, 40], [15.6, [7, -5, -.5], -72, 24, 25], [18, [7, -3, -2], -42, 14, 27],
  [20.2, [0, 0, 0], -50, 24, 1.04], [25, [-2, 0, 0], -74, 20, 1.02],
  [28, [-2, 0, 0], -88, 24, .92], [31, [0, 0, -1], -80, 16, 58],
  [34.5, [0, 0, -1.5], -58, 9, 40], [38, [0, 0, -1], -84, 34, 60],
  [39.2, [-3, 0, 0], -179.5, 88.6, .86], [46, [-3, 0, 0], -179.5, 88.6, .88],
  [47.6, [-2, 0, 0], -232, 26, .98], [53, [-2, 0, 0], -262, 15, .96],
  [56.5, [-1, 0, 0], -320, 20, .82], [60, [6, 0, 0], -388, 7, 46]
];
export const CHAPTERS = [
  [0, 'DRAGONFLY X4', 'Yusufçuktan esinlenen dört kanatlı mikro robot. Kavramsal tasarım.'],
  [6, 'Dört kanat, iki bağımsız çift', 'Ön ve arka kanat çiftleri aralarındaki faz farkıyla çırpar.'],
  [12, 'Kanat kökü ve aktüatörler', 'Kanat açıları öngörülür; kızak ve çubuk konumları kısıttan çözülür.'],
  [18, 'Patlatılmış montaj', 'İskelet, çerçeve, aktüatörler, pil, kart, kuyruk ve kanatlar.'],
  [25, 'Yeniden montaj', 'Bütün parçalar yerine oturur.'],
  [31, 'İç mekanizma', 'Kızak, bağlantı çubuğu ve külbütör, saydam gövdenin içinde çalışır.'],
  [38, 'Faz düzenleri', ''],
  [46, 'Kanat ucu izleri', 'İzler ve grafikler aynı denklemlerden, aynı anda çizilir.'],
  [53, 'DRAGONFLY X4', 'TÜRKİŞİ ENGINEERING']
];
const S = (t, a, b) => { const x = Math.min(1, Math.max(0, (t - a) / (b - a))); return x * x * x * (x * (6 * x - 15) + 10); };
const PH = [[38.2, 'Eşzamanlı · 0°'], [40, 'Arka kanat önde · +90°'], [42, 'Karşı faz · 180°'], [44, 'Ön kanat önde · −90°']];
export function cameraAt(t, fit) {
  let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++;
  const D = v => v < 10 ? v * fit : v, F = [k => k[1][0], k => k[1][1], k => k[1][2], k => k[2], k => k[3], k => Math.log(D(k[4]))];
  const a = K[i], b = K[i + 1], h = b[0] - a[0], u = Math.min(1, Math.max(0, (t - a[0]) / h)), n = K.length;
  const tan = (j, f) => { if (j === 0 || j === n - 1) { const p = K[1], q = K[n - 2]; const lf = f === F[3] ? -360 : 0; return (f(p) + lf - f(q)) / (p[0] + 60 - q[0]); } const p = K[j - 1], c = K[j], q = K[j + 1], l = (f(c) - f(p)) / (c[0] - p[0]), r = (f(q) - f(c)) / (q[0] - c[0]); return l * r <= 0 ? 0 : 2 * l * r / (l + r); };
  const [x, y, z, az, el, d] = F.map(f => { const p = f(a), q = f(b), m = tan(i, f) * h, w = tan(i + 1, f) * h, u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * p + (u3 - 2 * u2 + u) * m + (3 * u2 - 2 * u3) * q + (u3 - u2) * w; });
  return { tg: [x, y, z], az: az * Math.PI / 180, el: el * Math.PI / 180, d: Math.exp(d) };
}
export function stageAt(t) {
  const phase = 90 - 90 * S(t, 37.6, 38.4) + 90 * S(t, 39.8, 40.3) + 90 * S(t, 41.8, 42.3) + 90 * S(t, 43.8, 44.3) - 180 * S(t, 45.8, 46.6);
  let sub = ''; for (const [a, s] of PH) if (t >= a) sub = s;
  return { explode: S(t, 18.2, 21.5) - S(t, 25, 30.2), body: 1 - .93 * S(t, 31, 32.6) + .93 * S(t, 36.6, 38.4), phase: phase > 180 ? phase - 360 : phase, trail: t > 44 && t < 54.5, graph: t > 38 && t < 53, chapter: CHAPTERS.findLastIndex(c => t >= c[0]), sub };
}
