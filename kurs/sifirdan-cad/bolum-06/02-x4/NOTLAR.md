# Dragonfly X4: yapım notları

## Hareket modeli
- Çerçeve: +X ileri, +Y sol, +Z yukarı. Kökler: FL (7; 6; 0), FR (7; −6; 0), HL (−7; 6; 0), HR (−7; −6; 0) mm.
- φ = A·sin ψᵢ, θ = B·cos ψᵢ. Ön kanatta ψᵢ = ψ, arka kanatta ψᵢ = ψ + Δ.
- R = Rx(s·φ)·Ry(−θ), p = kök + R·q, q = (x; s·r; 0). Solda s = +1, sağda s = −1.
- Açısal hız dünya eksenlerinde: ω = (s·φ̇; −θ̇·cos φ; −θ̇·sin(s·φ)). Sonlu farkla karşılaştırıldı.
- Frekans değiştirildiğinde faz sürekli kalır: ψ her karede 2πf·dt kadar biriktirilir.

## İki ayrı mekanizma
Prompt aktarma mekanizmasını belirtmiyor. İki çıktı ayrı hazırlandı ve farklı çözümler kullanıyor.

| | Uygulama | CAD modeli |
|---|---|---|
| Tahrik | sabit bobin, düşey kızak | iki motor, dört krank dişlisi |
| Çırpma | kanat açısı verilir, kızak konumu çubuk boyundan çözülür | krank döner, kanat açısı mekanizmadan çıkar |
| Eğri | tam sinüs, genlik 0–75° ayarlanır | ±30° sabit, ideal sinüsten en çok 4,4° sapar |
| Kanat eğimi | çubuk ve kızakla, konumu çözülür | dört ayrı eklemle elle verilir |

Uygulamadaki külbütör ±66° üzerinde ölü noktaya yaklaşır; arayüz bu durumda uyarır.

## Kanatlar
- Kenarlar promptta verilen kübik Bézier noktalarından. r, eğri parametresiyle doğrusal değiştiği için alan kapalı biçimde bulunur: 371,83 ve 511,37 mm².
- Hücre ağı: ana damarların iki yanına yerleştirilen tohumlarla Voronoi. Her hücre kanat bölgesine kırpılır, damar köşelerinin tamamı sınır içinde.
- Zardaki yanardöner renk ince film formülünden gelir, görsel amaçlıdır.

## Çarpışma denetimi
- Ön ve arka kanadın güncel üçgen ağları karşılaştırılır: kenar–kenar ve nokta–üçgen uzaklığı, kenar–üçgen kesişimi.
- 14 mm kök aralığında rijit kanatlar birbirine değmez, çünkü kanatların x yönündeki uzantıları hiç örtüşmez. Algılayıcı, kök aralığı 9 mm'ye indirilerek denendi ve girişimi buldu.
- CAD modelinde +90° fazda bir tam tur 15 adımda tarandı, çarpışma çıkmadı. Adımların arası kesin denetlenmedi.

## CAD kaynakları
3D Builds dosyaları (Partdown) `.txt` uzantılı kaydedildi. Kullanmak için bir kopyada yalnız sondaki `.txt` uzantısını kaldırın: `main.asm.txt` → `main.asm`. Montajın kullandığı parçaları aynı klasörde tutun. STEP dosyası OpenCascade ile açıldı: 161 geçerli katı, X −34…16, Y ±50,17 mm.

## Çözücü bağlantısı
`uygulama/js/solver.js` aerodinamik çözücü için bağlantı noktasıdır. Çözücü bağlanana kadar hiçbir kuvvet değeri üretilmez.

```js
X4.solver.connect({ name: 'Benim çözücüm', step(frame) { /* frame: SI, dört kanat */ return {}; } });
```

## Açık kalanlar
- Kaldırma, itki, dayanım, enerji ve kontrol hesabı yok.
- Promptun dayandığı [makale](https://www.mdpi.com/2075-4450/17/5/529) *Pantala flavescens* üzerine; ancak Tablo 1 sayfada görsel olduğu için sayılar makaleden ayrıca kontrol edilmedi, prompttaki gibi kullanıldı.
- Ağ çözünürlüğü: dışa aktarılan orta yüzey ağı kanat alanını yaklaşık %0,03 eksik gösterir.

## Lisanslar
three.js r186 (MIT) ve Saira Semi Condensed (SIL OFL 1.1). Metinleri `uygulama/vendor/` içinde.
