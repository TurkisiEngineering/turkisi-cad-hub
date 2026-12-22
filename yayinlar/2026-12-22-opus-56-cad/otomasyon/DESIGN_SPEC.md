# DESIGN_SPEC · opus56-mechanical-automation · r6

- Program: SolidCraft (MCP GUI köprüsü, canlı pencere)
- Tarih: 2026-12-22
- Hazırlayan: spec-writer (ana oturum)
- İstek: REQUEST.md

## 1 · Amaç ve bağlam

Tek elektrik motoruyla çalışan, bütün hareketleri mekanik kamlarla eş zamanlı, altı istasyonlu döner tablalı
transfer ve montaj makinesi. Ø40 x 20 mm çelik parçanın Ø20 deliğine Ø20/Ø14 x 20 mm POM-C burç presler, burcun yüksekliğini kontrol eder ve parçayı tahliye eder.

İstasyon işlevleri: S1 yükleme, S2 merkezleme ve yuvaya bastırma, S3 burç besleme ve ön yerleştirme, S4 presleme, S5 burç yüksekliği kontrolü, S6 tahliye.
Çevrim: ana milin 1 turu, 30 dev/dk, 2,0 s, 30 parça/dk.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Bütün hareketler tek ana mil açısından türer. | Montajda sürülen tek eklem `J_ana`; `joint.list` bağlantı ağacı | Genel, 11 |
| R2 | 6 istasyon, 60° indeks, 6 yarıklı dış Cenevre, duruşta gerçek kilit yüzeyi. Kilidin tek yönde tuttuğu uçlarda tablayı yaylı mandal ortalar; yuva ağzı kalan hatayı yakalar. | D1..D8, D23..D25, tabla açısı ölçümü | 02, 03 |
| R3 | Robot: dikey strok en az 50, 90° dönüş, iki çeneli paralel kavrayıcı, yatay taşıma 160 mm. | D9..D12 | 04 |
| R4 | En az 5 işlevsel, matematiksel üretilmiş kam; basınç açısı 30° altında; alt kesme yok. | hesap/ kam çizelgesi, kam ve makara arası ölçülen boşluk | 05 |
| R5 | Toggle pres 1500 N, strok 35 mm, doğrusal koç, değişir uç, ayar, aşırı yük koruması, tabla altı destek. Pres kuvveti seçilen geçmenin en büyük ihtiyacından büyüktür. | D13..D16, D35, D36, geçme ve kuvvet hesabı | 06 |
| R6 | Parça magazini en az 8 parça, tek tek bırakan mekanik ayırıcı; ayrı burç magazini ve ayırıcısı. Burç, parçanın deliğine kılavuzlanır ve oturması zımbayla sağlanır. S2 parçayı merkezler ve bastırır; S5 eksik, alçak ya da yüksek burcu göstergede ayırır. | D17, D18, D26..D33, sayım | 07 |
| R7 | Kamla sürülen tahliye ve çıkış oluğu; parça geçişte desteksiz kalmaz. | D19, D20, D34 | 07 |
| R8 | Ana mil, ara miller, dişli, kayış-kasnak, rulman ve yataklar, kama, segman, burç, pim, kızak, makara, yay, ayarlı motor plakası, cıvatalı gövde, servis erişimi, şeffaf muhafaza. Her parça yerine vida, pim, sıkı geçme, segman ya da kaynakla bağlıdır. | Bileşen listesi (BOM), D38..D42, bağlantı ve boş delik taraması | 08 |
| R9 | Zarf en çok 800 x 600 x 700 mm. | V2..V4 | 02 |
| R10 | Ana ölçüler parametreden gelir; `workpiece_diameter` 40→45→40 denemesi raporlanır; makine 45 mm parçayla da çakışmadan döner. | Parametre testi, 45 mm'de 2° adımlı tarama | 09 |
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
| D23 | yuva ağzı giriş pahı (45°) | 1.00 | ±0.10 | mm | `Yuva` pah yüzünün yüksekliği ve yarıçap farkı | - | RV1-01 |
| D24 | robot parçayı yuvaya sokarken (θ=133°) tablanın serbest oynaması, R100'de tek yön | 0.00 | +0.60/0 | mm | ölçülen disk, çark, pim ve yarık yüzeylerinden iki boyutlu hesap; D23 + 0.05 mm yuva boşluğundan küçük olmalı | - | RV1-01 |
| D25 | oturmuş mandal pimi ile konik yuva arası | 0.00 | +0.05/0 | mm | `inspect.clearance` `Mandal_pimi_oturmus`, `Doner_tabla_plakasi`, θ=140 ve θ=200 | - | RV1-01 |
| D26 | S2 bastırma halkası serbest konumda, platform altta: alt yüz Z | 399.00 | ±0.10 | mm | `Bastirma_halkasi:1`, θ=265 (gizli gösterim; parça olmasa ineceği yer) | - | RV1-03 |
| D27 | S2 temas konumunda halka ile parça üstü arası | 0.00 | +0.05/0 | mm | `Bastirma_halkasi:2`, θ=265 | - | RV1-03 |
| D28 | S2 pilotu ile parça deliği arası radyal boşluk (yuvanın 0.05 mm'sinden küçük) | 0.02 | ±0.01 | mm | silindir çapları | `workpiece_bore` | RV1-03 |
| D29 | S5 prob ucu serbest konumda, platform altta: Z | 398.00 | ±0.10 | mm | `Olcu_probu:1`, θ=265 (gizli gösterim; burç yokken ineceği yer) | - | RV1-02 |
| D30 | S5 göstergesinin burçlu ve burçsuz parça arasındaki farkı | 2.00 | ±0.10 | mm | `Gosterge_ibresi:2` ile `:1` Z farkı, θ=265 | - | RV1-02 |
| D31 | S3'te düşen burcun parçada durduğu yer: burç üstü Z | 415.00 | ±0.10 | mm | S3 yuvasındaki burç, θ=230 | `bush_pilot_length` | RV1-04 |
| D32 | S3 zımba omzu ile burç üstü arası, platform altta | 0.00 | +0.05/0 | mm | `Burc_zimbasi`, θ=265 | - | RV1-04 |
| D33 | burç kılavuzu ile parça deliği arası radyal boşluk | 0.10 | ±0.02 | mm | burç kılavuz çapı (boy 5 mm, uçta 1 mm pah) | `workpiece_bore` | RV1-04 |
| D34 | S6: parçanın ağırlık merkezi kaldırıcı kenarındayken ön kenarının oluk ağzına binmesi | 7.20 | ±0.50 | mm | (parça yarıçapı + kaldırıcı kenarı) - oluk ağzı, x=50 | `workpiece_diameter` | RV1-07 |
| D35 | S4 yuva altı ile örs arası (yük gelince yuvanın ineceği yol) | 0.08 | ±0.03 | mm | `inspect.clearance` `Yuva`, `Ors`, θ=200 | - | RV1-08 |
| D36 | yük altında burcun parça üstünden çıkıklığı | 0.00 | ±0.10 | mm | D14 - 400.00 + D35 (yuva örse oturmuş) | - | RV1-08 |
| D37 | yedi kam kolunda makara pimi çapı (tek kol sıkışınca eğilme 300 MPa altında kalsın diye) | 12.00 | ±0.05 | mm | `*_kolu_makara_pimi` silindir çapı | `roller_pin_d` | RV1-09 |
| D38 | S5 ibresinin muylusu ile prob milindeki delik arası (ibre mile bağlı) | 0.00 | +0.02/0 | mm | `inspect.clearance` `Gosterge_ibresi`, `Olcu_probu`, θ=0 | - | üretici |
| D39 | tahliye oluğu ile iki ayağı arası (kaynak yeri), büyüğü | 0.00 | +0.02/0 | mm | `inspect.clearance` `Tahliye_olugu`, `Oluk_ayagi_1`, `Oluk_ayagi_2` | - | üretici |
| D40 | burç magazini kanalı ile iki ayağı arası, büyüğü | 0.00 | +0.02/0 | mm | `inspect.clearance` `Burc_kanali`, `Burc_ayagi_on`, `Burc_ayagi_arka` | - | üretici |
| D41 | presin çekme çubuğu ucunun (M10) çatal gövdesine girdiği boy, alt ve üst uçta küçüğü | 14.00 | ±0.10 | mm | `model.faces` `Alt_cubuk`, `Ust_cubuk` Ø10 silindirleri ile `Alt_catal`, `Ust_catal` delikleri | - | VERIFY_R5 |
| D42 | kayışı germek için motor plakasının -Y yönünde kayabildiği boy | 8.00 | +4/0 | mm | `model.faces`: dört yarık, M8 vidalar ve redüktör ayağından hesap | - | VERIFY_R5 |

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
burçlar CuSn8, dişliler 16MnCr5. Muhafaza polikarbonat, panel kalınlığı yerine göre: üst panel 4.9 mm (5 mm levha),
kapı, ön sağ ve yan paneller 4 mm, arka ve alt paneller 3 mm. Kalınlığı zarf sınırı (600 mm) belirler; darbe dayanımı hesaplanmadı.
Ürün burcu POM-C, dış çap 20 +0.090/+0.045 mm, ilk 5 mm'si Ø19.80 kılavuz; parça deliği H7. Bağlantılar ISO 4762 ve ISO 10642 vida, ISO 8734 pim, DIN 471 segman, DIN 6885 kama; tahliye oluğu iki ayağına, panel takozları profile köşe kaynaklıdır (a2). Presin çekme çubuğu çatallarına M10 dişle bağlanır, Ø3 pim çözülmesini önler. Uyarı şeridi yapıştırılır; acil stop butonu Ø22 gövdesiyle kutusuna girer ve kendi somunuyla sıkılır (somun çizilmedi). Redüktörün çıkış mili redüktörle tek ünitedir.

## 7 · Bilgi kartları

Kart sayıları kullanılmadı; hesaplar `hesap/` klasöründeki betiklerde kendi varsayımlarıyla verilir.

## 8 · Açık sorular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|
| Q1 | Burç ölçüsü ve malzemesi verilmedi | Ø20 / Ø14 x 20 mm, POM-C, sıkılık 0.024..0.090 mm. Metal burçta H7/p6 en çok 8 kN istediği için bırakıldı | hayır |
| Q2 | Pres kuvvetinin yola dağılımı | Kılavuzdan sonraki 15 mm'de doğrusal artar; hesapta en çok 1371 N (µ 0.30), presin anma kuvveti 1500 N | hayır |
| Q3 | Yaylar montajda şekil değiştirmez | Çevrimdeki en sıkışık boyda modellenir, kuvvetleri analitik hesaplanır | hayır |
| Q4 | Parçanın taşıyıcı değiştirmesi | SolidCraft bunu tek eklemle çözmez; parça örneklerinin görünürlüğü ana mil açısından hesaplanır ve böyle etiketlenir | hayır |
| Q5 | Cenevre teması | Tabla, Cenevre yasasını taşıyan bağlantı eklemiyle çözülür; pim ve yarık teması ayrıca çakışma ölçümüyle doğrulanır | hayır |
| Q6 | Yaylı parçalar (S2 halkası, S5 probu, mandal pimi) | Temas çözülmez. Serbest ve temas konumu iki örnektir; hangisinin göründüğü yalnız ana mil açısından hesaplanır. Temas konumu parçanın yüzeyinden, serbest konum platformdan gelir | hayır |

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-22 | r1 | İlk şartname |
| 2026-12-22 | r3 | İnceleme turu 1 bulguları: D23..D37 eklendi, S2, S3, S5 işlevleri ölçülür hâle geldi; burç H7/p6 bronz yerine POM-C (RV1-05); muhafaza kalınlıkları panel panel yazıldı (RV1-10); 45 mm'de tarama şartı (RV1-06) |
| 2026-12-22 | r4 | Ölçü ve gereksinim değişmedi. Burç kolunda makara pimi deliği düzeltildi (üretici bulgusu) |
| 2026-12-22 | r5 | Modelde eksik olan bağlantı elemanları eklendi: D38..D40 satırları, R8 cümlesi, bölüm 6. Q3 yay boyu modeldekiyle aynı yazıldı |
| 2026-12-22 | r6 | Çekme çubuğu bağlantısı ve kayış gergi yolu ölçülür hâle geldi: D41, D42. Bölüm 6 kullanılan bağlantıların hepsini sayar |
