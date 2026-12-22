# DESIGN_SPEC · opus56-mechanical-automation · r1

- Program: SolidCraft (MCP GUI köprüsü, canlı pencere)
- Tarih: 2026-12-22
- Hazırlayan: spec-writer (ana oturum)
- Yayın arşivi [README](README.md)

## 1 · Amaç ve bağlam

Tek elektrik motoruyla çalışan, bütün hareketleri mekanik kamlarla eş zamanlı, altı istasyonlu döner tablalı
transfer ve montaj makinesi. Ø40 x 20 mm çelik parçanın Ø20 deliğine Ø20/Ø14 x 20 mm burç presler, kontrol eder ve tahliye eder.
Çevrim: ana milin 1 turu, 30 dev/dk, 2,0 s, 30 parça/dk.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Bütün hareketler tek ana mil açısından türer. | Montajda sürülen tek eklem `J_ana`; `joint.list` bağlantı ağacı | Genel, 11 |
| R2 | 6 istasyon, 60° indeks, 6 yarıklı dış Cenevre, duruşta gerçek kilit yüzeyi. | D1..D8, tabla açısı ölçümü | 02, 03 |
| R3 | Robot: dikey strok en az 50, 90° dönüş, iki çeneli paralel kavrayıcı, yatay taşıma 160 mm. | D9..D12 | 04 |
| R4 | En az 5 işlevsel, matematiksel üretilmiş kam; basınç açısı 30° altında; alt kesme yok. | hesap/ kam çizelgesi, kam ve makara arası ölçülen boşluk | 05 |
| R5 | Toggle pres 1500 N, strok 35 mm, doğrusal koç, değişir uç, ayar, aşırı yük koruması, tabla altı destek. | D13..D16, kuvvet hesabı | 06 |
| R6 | Parça magazini en az 8 parça, tek tek bırakan mekanik ayırıcı; ayrı burç magazini ve ayırıcısı. | D17, D18, sayım | 07 |
| R7 | Kamla sürülen tahliye ve çıkış oluğu. | D19, D20 | 07 |
| R8 | Ana mil, ara miller, dişli, kayış-kasnak, rulman ve yataklar, kama, segman, burç, pim, kızak, makara, yay, ayarlı motor plakası, cıvatalı gövde, servis erişimi, şeffaf muhafaza. | Bileşen listesi (BOM) | 08 |
| R9 | Zarf en çok 800 x 600 x 700 mm. | V2..V4 | 02 |
| R10 | Ana ölçüler parametreden gelir; `workpiece_diameter` 40→45→40 denemesi raporlanır. | Parametre testi | 09 |
| R11 | 0..360° zaman diyagramı; tabla dönerken takımlar güvenli. | hesap/ zaman diyagramı, D21 | 10 |
| R12 | Gerçek eklemlerle en az 6 çevrim tek girdiyle döner; tablo açısı kurama uyar. | 0..2160° sürüş, D22 | 11 |
| R13 | İlk turda en çok 2° adımla çakışma taraması; izin verilmeyen çakışma yok. | Çakışma raporu | 12 |
| R14 | Koyu gövde, parlak miller, turuncu hareketli mekanizmalar, sarı güvenlik, şeffaf muhafaza, adlandırılmış ağaç. | Görünümler | 13 |
| R15 | Kaynak .sc, STEP, alt montajlar, GIF, patlatılmış görünüm, BOM, hesaplar, raporlar. | Teslim listesi | 14 |

## 3 · Orijin ve eksenler

- Birim mm ve derece. Z yukarı, sağ el. Zemin Z=0 (ayak altı).
- Orijin: döner tabla ekseninin zemindeki izi. +X robot tarafı, +Y arka (kam mili ve pivot milleri).
- İstasyonlar tabla ekseni çevresinde +Z yönünde: S1 0°, S2 60°, S3 120°, S4 180°, S5 240°, S6 300°.
- Ana mil açısı θ, +X ekseni etrafında artı yöndedir. Bütün olaylara ortak 0,137° faz eklenmiştir (`faz`).
  Neden: SolidCraft `joint.cam` kamı tam derecelerde örnekler; profil parçalarının ek yeri tam dereceye denk gelirse çözücü temas noktasını kaybeder.

## 4 · Boyut tablosu

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | Cenevre merkez mesafesi | 100.00 | ±0.10 | mm | tabla ve dik mil silindir eksenleri arası | `geneva_center_distance` | tasarım |
| D2 | pim (makara) merkez yarıçapı | 50.00 | ±0.10 | mm | makara ekseni ile dik mil ekseni arası | `geneva_center_distance*sin(30°)` | 03, geometri |
| D3 | Cenevre makara çapı | 16.00 | ±0.10 | mm | silindir çapı | `geneva_roller` | tasarım |
| D4 | yarık genişliği | 16.10 | ±0.10 | mm | paralel yüz mesafesi | `geneva_roller+mechanical_clearance` | tasarım |
| D5 | tablo indeks açısı | 60.00 | ±0.10 | ° | θ=0 ve θ=360 arası tabla dönüşü | `station_count` | 02 |
| D6 | duruşta tabla sapması | 0.00 | ±0.10 | ° | θ=121..359 arası tabla açısı değişimi | - | 03 |
| D7 | istasyon çember çapı | 200.00 | ±0.10 | mm | yuva eksenleri | `table_pitch_diameter` | tasarım |
| D8 | istasyon sayısı | 6 | 0 | adet | yuva sayımı | `station_count` | 02 |
| D9 | robot dikey strok | 50.00 | ±0.10 | mm | kolon Z konumu, θ=0 ve θ=75 | `lift_height` | 04 |
| D10 | robot dönüşü | 90.00 | ±0.10 | ° | kolon açısı, θ=0 ve θ=130 | `transfer_angle` | 04 |
| D11 | alma ve bırakma arası yatay mesafe | 160.00 | ±0.10 | mm | parça merkezleri arası | `transfer_distance` | 04 |
| D12 | çene başına açılma | 5.00 | ±0.10 | mm | çene konumu, θ=140 ve θ=176 | `gripper_stroke` | tasarım |
| D13 | koç toplam strok | 35.00 | ±0.10 | mm | koç Z konumu, θ=0 ve θ=255 | `press_stroke` | 06 |
| D14 | koç ucu alt konum Z | 400.00 | ±0.10 | mm | uç yüzü, θ=255 | parça üst yüzü | tasarım |
| D15 | toggle kol boyu | 55.00 | ±0.10 | mm | mafsal eksenleri arası | `toggle_L` | tasarım |
| D16 | alt konumda toggle açısı | 3.00 | ±0.10 | ° | kol ekseni ile düşey arası, θ=255 | `toggle_end` | tasarım |
| D17 | magazindeki parça | 8 | +4/0 | adet | sayım | - | 07 |
| D18 | ayırıcı kızak stroku | 65.00 | ±0.10 | mm | kızak Y konumu | `mag_stroke` | tasarım |
| D19 | tahliye kaldırma stroku | 39.50 | ±0.10 | mm | kaldırıcı Z konumu | `eject_lift` | tasarım |
| D20 | tahliye itme stroku | 62.00 | ±0.10 | mm | itici Y konumu | `eject_push` | tasarım |
| D21 | tabla dönerken inen parça altı ile yuva üstü arası | 20.00 | +60/0 | mm | θ=98..120 arası ölçüm | - | 10 |
| D22 | tabla açısının kurama göre sapması | 0.00 | ±0.10 | ° | en az 24 konumda karşılaştırma | - | 12 |

## 5 · Beklenen değerler

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | iş parçası bileşenindeki katı sayısı | 1 | 0 | adet | `measure`, bileşen `IP_is_parcasi` |
| V1 | iş parçası hacmi (Ø40/Ø20 x 20) | 18849.56 | ±0.5% | mm³ | `measure`, tek örnek |
| V2 | zarf X (sınır 800) | -300.00..330.00 | ±1.0 | mm | bütün hareket konumlarında sınır kutusu |
| V3 | zarf Y (sınır 600) | -290.00..290.00 | ±1.0 | mm | aynı |
| V4 | zarf Z (sınır 700) | 0.00..690.00 | ±1.0 | mm | aynı |
| V5 | montaj geçerliliği (1 = bütün katılar kapalı, hatalı özellik ve eklem yok) | 1 | 0 | adet | `measure` closed, `document.inspect`, `joint.list` |

## 6 · Malzeme ve üretim

Gövde S235 lazer kesim ve boyalı, taşıyıcılar EN AW-6082 talaşlı, miller C45 taşlanmış, kamlar 42CrMo4 (nitrürlü),
burçlar CuSn8, dişliler 16MnCr5, muhafaza 5 mm polikarbonat. Bağlantılar ISO 4762 cıvata, DIN 471 segman, DIN 6885 kama.

## 7 · Bilgi kartları

Kart sayıları kullanılmadı; hesaplar `hesap/` klasöründeki betiklerde kendi varsayımlarıyla verilir.

## 8 · Açık sorular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|
| Q1 | Burç ölçüsü verilmedi | Ø20 / Ø14 x 20 mm, geçme H7/p6 | hayır |
| Q2 | Pres kuvvetinin yola dağılımı | Geçme boyuyla doğrusal artar, sonunda 1500 N | hayır |
| Q3 | Yaylar montajda şekil değiştirmez | Ön gerilme boyunda modellenir, kuvvetleri analitik hesaplanır | hayır |
| Q4 | Parçanın taşıyıcı değiştirmesi | SolidCraft bunu tek eklemle çözmez; parça örneklerinin görünürlüğü ana mil açısından hesaplanır ve böyle etiketlenir | hayır |
| Q5 | Cenevre teması | Tabla, Cenevre yasasını taşıyan bağlantı eklemiyle çözülür; pim ve yarık teması ayrıca çakışma ölçümüyle doğrulanır | hayır |

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-22 | r1 | İlk şartname |
