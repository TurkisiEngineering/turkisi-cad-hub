# EKSİK VE DOĞRULANAMAYAN ÖZELLİKLER

Bu liste bilerek ayrıntılıdır. Buradaki hiçbir madde "yapıldı" sayılmamalıdır.

## Tasarımda açık kalanlar

| no | konu | durum | etkisi |
|---|---|---|---|
| E1 | Burç geçmesi (K4) | Model nominal Ø20 / Ø20. H7/p6 geçme 2 756–4 133 N ister, pres 1 500 N verir. | İmalat resmi H7/m6 ve 2–6 µm sıkılık eşleştirmesiyle çıkmalı. |
| E2 | Tek kol sıkışması (K9) | Salınım, üst platform, tahliye kaldırıcı ve burç itici tek başına sıkışırsa makara pimi 364–507 MPa görür (sınır 300). Sınırlayıcı bunu önlemez. | Kollara yaylı kaçma ya da kesme pimi eklenmeli. |
| E3 | Magazin boş algılama | Yok. Sekiz parçadan sonra makine boş çevrim yapar. | Mekanik bayrak önerilir. |
| E4 | Frenli motor | Yalnız satın alma notu; modelde fren yok. | Güç kesilince yaylar mili döndürebilir (en çok 29 N·m). |
| E5 | Muhafaza kalınlığı | 3, 4 ve 5 mm; şartname bölüm 6 hepsi için 5 mm der. | Darbe dayanımı hesaplanmadı. |
| E6 | Yağlama, kablo, elektrik panosu | Modelde yok. | Ayrıntı tasarımı gerekir. |

## Modelde gerçekte olduğu gibi çözülmeyenler

| no | konu | nasıl gösterildi |
|---|---|---|
| E7 | Cenevre pim–yarık teması | Tabla, Cenevre yasasını taşıyan eşdeğer kam eğrisiyle döner. Temas çözülmez; pim ile çark ayrıca çakışma taramasıyla denetlendi. |
| E8 | Parçanın el değiştirmesi | Her taşıyıcıda ayrı kopya; hangisinin göründüğü ana mil açısından hesaplanır. Kavrama sürtünmesi çözülmez. |
| E9 | Yaylar | Şekil değiştirmez, çevrimdeki en sıkışık boyda sabit. Açıldığında görüntüde boşluk kalır. |
| E10 | Mandal bilyası | Geri çekilmiş konumda sabit. |
| E11 | Kasnak dişleri | Sadeleştirilmiş trapez; gerçek HTD8M profili değil. Kayış yekpare, dişsizdir. |
| E12 | Motor ve redüktör | Zarf modeli, içi yok. |

## Doğrulanamayanlar

- Dinamik: titreşim, darbe, kayış esnemesi, kol esnekliği ve makara sıçraması hesaplanmadı. Sonlu elemanlar analizi yok.
- Motor gücü, tork, Hertz, kesme ve yay sonuçları **analitik hesaptır**, sürtünme ve verim değerleri tahmindir. CAD kütleleriyle yapılan kontrol tepe torku % 1 değiştirdi.
- Rulman, kayış, yay, motor ve sınırlayıcı değerleri tipik değerdir; katalogdan doğrulanmadı.
- Tolerans zinciri, civata ön yükü ve rulman geçmeleri çıkarılmadı.
- 2° adımların arasındaki konumlar taranmadı.
- Canlı oynatma gerçek zamanlı değildir: bir çevrim gerçekte 2 s, uygulamada yaklaşık 44 s sürdü.
- Prototip yok; sıkışma ve besleme güvenilirliği denenmedi.
