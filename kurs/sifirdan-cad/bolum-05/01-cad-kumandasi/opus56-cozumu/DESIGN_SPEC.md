# DESIGN_SPEC · opus56-cad-kumandasi · r2

- Program: SolidCraft 0.59.0
- Tarih: 2026-12-22
- İstek: [AJAN.txt](../AJAN.txt) ve canlı yayındaki görev metni

## 1 · Amaç ve bağlam

Sol elle kullanılan masaüstü CAD kısayol kumandası: üç mekanik tuş (izometrik, kesit, ekrana sığdır) ve bas-çevir kadran (yakınlaştır, uzaklaştır, görünümü sıfırla). Gövde, gerçek QT Py RP2040, Adafruit 5880 enkoder kartı ve üç Cherry MX anahtarının STEP dosyaları çevresinde özgün olarak tasarlandı. `ornek-cozum` klasörü açılmadı.

Şartname canlı yayın akışı nedeniyle modelle birlikte olgunlaştı; 5. bölümdeki hacimler CAD'den bağımsız betikle (ayrı bir dilim hesabı) hesaplandı.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Tuş kapakları ve kadran dahil dış ölçü en çok 100 × 58 × 34 mm, masa Z=0 | V2, V3, V4 | istek |
| R2 | Kaynak STEP geometrileri ve konumları değişmeyecek | D1, D2, D3, D4, D5, D6, D7 ve referans.step ile gövde gövde karşılaştırma | istek |
| R3 | Alt gövde: kontrollü et, kart destekleri, enkoder ayakları, vida kuleleri, kaymaz ayak yuvaları | D8, D9, D16, D17 ve X=-15 ile Y=1 kesitleri | istek |
| R4 | Üst plaka çıkarılabilir, MX tırnaklarına uygun yerel kalınlık, gizli vida | D10, D11, D12 ve plakanın dikey çıkış yolu | istek |
| R5 | USB-C fişi (en büyük kılıf 12,35 × 6,5 mm) gövdeye değmeden takılır | D13, D14, D15 ve fiş zarfı denemesi | istek, USB-IF |
| R6 | STEMMA QT soketlerine ve kabloya yer kalır | D16, D17 ve kesitler | istek |
| R7 | Üç tuş 4 mm strokta bağımsız ve serbest çalışır | D18, D19, D20, D21 ve 0..4 mm hareket taraması | istek, Cherry |
| R8 | Kadran 360° döner, 0,8 mm basılır, D mile oturur | D22, D23, D24, D25, D26 ve dönme taraması | istek, Bourns |
| R9 | İstenmeyen girişim yok; tasarlanmış temaslar ayrı yazılır | D27 | istek |
| R10 | Parametrik model, tam kısıtlı eskizler, geçerli katılar | D28, D29, V0, V1, V5 | istek |
| R11 | FDM prototip kurallarına uygunluk | üretilebilirlik incelemesi ve deneme baskısı | istek |
| R12 | Elektronik ve plaka verilen sırayla takılabilir | QT Py eğik, enkoder dikey, plaka dikey montaj yolu taraması | istek |
| R14 | Tuş kapaklarında hafif konkav üst yüz ve parmağa uygun kenar kavisi | D30, D31 | istek 5.C |
| R13 | Antrasit gövde, grafit plaka, turuncu vurgu, metal kadran, tuşlarda ayırt edilir simgeler, TÜRKİŞİ işareti | izometrik görsel | istek |

Tasarlanmış temaslar: kapak yuvasındaki sıkma çıkıntılarının MX miline baskısı (kapak başına yaklaşık 0,26 mm³), M2 vidaların 1,6 mm kılavuz deliğine diş tutunması (4 adet, yaklaşık 3,7 mm³), M3 setskurun 2,5 mm deliğe diş tutunması (yaklaşık 9,9 mm³), kartların desteklere, plakanın rafa, kapakların mile, kadranın mil ucuna oturması. Switch yayı STEP'te rijittir; tuş basılıyken kapak göbeğiyle görünen örtüşme (en çok 0,71 mm³) fiziksel çakışma değildir.

## 3 · Orijin ve eksenler

- Birim mm. Z yukarı, masa Z=0, +Y arka (USB-C), +X sağ (kadran).
- Orijin gövde dış hattının merkezinde.

## 4 · Boyut tablosu

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | MX sol anahtar merkezi X | -34.05 | ±0.01 | mm | anahtar gövdesinin kutu merkezi | `mx_x`, `adim` | istek, referans.step |
| D2 | MX orta anahtar merkezi X | -15.00 | ±0.01 | mm | anahtar gövdesinin kutu merkezi | `mx_x` | istek, referans.step |
| D3 | MX sağ anahtar merkezi X | 4.05 | ±0.01 | mm | anahtar gövdesinin kutu merkezi | `mx_x`, `adim` | istek, referans.step |
| D4 | MX anahtar merkezi Y | -14.00 | ±0.01 | mm | üç anahtar gövdesinin kutu merkezi | `mx_y` | istek, referans.step |
| D5 | USB-C ağız düzlemi Y | 27.50 | ±0.01 | mm | USB soketinin en büyük Y değeri | kaynak | istek, referans.step |
| D6 | enkoder mil ekseni X | 30.00 | ±0.01 | mm | mil silindirinin ekseni | `en_x` | istek, referans.step |
| D7 | enkoder mil ekseni Y | 1.00 | ±0.01 | mm | mil silindirinin ekseni | `en_y` | istek, referans.step |
| D8 | yan duvar kalınlığı | 2.40 | ±0.05 | mm | Z=7'de sol dış ve iç duvar arası X | `t_duvar` | tasarım, FDM kartı en az 2 |
| D9 | taban kalınlığı | 2.20 | ±0.05 | mm | alt yüz Z=0,6 ile iç taban arası | `t_taban` | tasarım, FDM kartı en az 2 |
| D10 | MX tırnak bölgesinde plaka kalınlığı | 1.45 | ±0.05 | mm | üst yüz Z=15 ile cep tabanı arası | `t_mx` | Cherry 1,5 ±0,1 |
| D11 | MX kare yuva genişliği | 14.15 | ±0.05 | mm | karşılıklı yuva yüzleri | `a_mx` | Cherry 14,0, FDM payı tasarım |
| D12 | plaka ile gövde dudağı arası çevre boşluğu | 0.30 | ±0.05 | mm | sol kenarda plaka ile cep duvarı arası | `b_plaka` | UF Makerspace 0,30 ile 0,40 |
| D13 | USB açıklığı genişliği | 13.20 | ±0.05 | mm | karşılıklı açıklık yüzleri | `usb_w` | tasarım, USB-IF kılıf 12,35 |
| D14 | USB açıklığı yüksekliği | 7.40 | ±0.05 | mm | karşılıklı açıklık yüzleri | `usb_h` | tasarım, USB-IF kılıf 6,5 |
| D15 | USB açıklığı merkezi Z | 8.165 | ±0.05 | mm | üst ve alt açıklık yüzünün ortası | `usb_z` | istek |
| D16 | QT Py altı ile iç taban arası boşluk | 1.10 | ±0.05 | mm | QT Py en alçak nokta ile iç taban arası Z | `Z_pcb` | tasarım |
| D17 | enkoder alt soketi ile iç taban arası boşluk | 0.67 | ±0.05 | mm | JST_SH4 en alçak nokta ile iç taban arası Z | `Z_enk` | tasarım |
| D18 | kapak artı yuvası uzun kol | 4.10 | ±0.02 | mm | karşılıklı yuva yüzleri | `arti_l`, `b_arti` | STEP mil 4,00 |
| D19 | komşu kapaklar arası boşluk, dinlenmede | 1.05 | ±0.05 | mm | kapaklar arası en kısa mesafe | `adim`, `tus_w` | tasarım |
| D20 | 4 mm basılı kapak ile MX üst gövdesi arası en az boşluk | 0.33 | ±0.10 | mm | kapak 4 mm aşağıda, en kısa mesafe | `kap_ic_r`, `Z_tus_alt` | tasarım, Cherry strok 4,0 |
| D21 | 4 mm basılı kapak alt kenarı ile gövde kenarı arası Z farkı | 1.40 | ±0.05 | mm | kapak alt kenarı Z eksi gövde üst kenarı Z | `Z_tus_alt`, `Z_kenar` | tasarım |
| D22 | kadran çapı | 30.00 | ±0.05 | mm | tırtıl üstü düz bandın çapı | `d_kadran` | tasarım |
| D23 | kadran delik çapı (yuvarlak kısım) | 6.20 | ±0.05 | mm | D delik silindirinin çapı | `d_mil`, `b_mil` | STEP mil 6,00 |
| D24 | D deliğin düz yüzünün eksene uzaklığı | 1.60 | ±0.05 | mm | düz yüz ile mil ekseni arası | `mil_duz`, `b_mil` | STEP mil 1,50 |
| D25 | 0,8 mm basılı kadran ile vurgu halkası arası boşluk | 0.50 | ±0.05 | mm | kadran 0,8 mm aşağıda, en kısa mesafe | `Z_kad_alt`, `Z_hale_ust`, `itme` | Bourns basma 0,5 ±0,3 |
| D26 | tırtıl sayısı | 40 | 0 | adet | kadran çevresindeki yarım silindir oluklar | `n_tirtil` | tasarım |
| D27 | tasarlanmamış girişim sayısı | 0 | 0 | adet | tasarlanan 47 gövde, 186 gövdenin tamamına karşı; bölüm 2'deki temaslar hariç | yok | istek |
| D28 | tam kısıtlı olmayan eskiz sayısı | 0 | 0 | adet | eskiz serbestlik dereceleri | yok | istek |
| D29 | hatalı özellik sayısı | 0 | 0 | adet | zaman çizelgesindeki hata alanı | yok | istek |
| D30 | kapak üst kenar kavisi, dört kenarda | 0.60 | ±0.05 | mm | kavis yüzü yarıçapı, üç kapakta | `r_kap_kavis` | tasarım, istek 5.C |
| D31 | parmak çanağı derinliği | 0.70 | ±0.05 | mm | kapak ortasında, çanaksız üst kottan aşağı | `h_canak` | tasarım, istek 5.C |

Bu toleranslar CAD modeli içindir. Masaüstü FDM baskı bunu tutmaz; bilgi kartı ±0,5 mm verir.

## 5 · Beklenen değerler

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | katı sayısı | 186 | 0 | adet | tüm gövdeler: 139 kaynak, 47 tasarlanan ve standart |
| V1 | Govde + Ust_plaka + Vurgu_halkasi toplam hacmi | 35362.8 | ±0.5% | mm³ | üç gövdenin hacim toplamı |
| V2 | sınır kutusu X | -50.00..50.00 | ±0.05 | mm | tüm montaj xmin..xmax |
| V3 | sınır kutusu Y | -29.00..29.00 | ±0.05 | mm | tüm montaj ymin..ymax |
| V4 | sınır kutusu Z | 0.00..32.00 | ±0.05 | mm | tüm montaj zmin..zmax |
| V5 | katı geçerliliği | 1 | 0 | adet | bütün gövdeler kapalı katıysa 1 |

```
Govde          22002,5 mm³   dilim hesabı, 0,1 mm ızgara ve 0,05 mm dilim
Ust_plaka      12372,0 mm³   aynı yöntem, 144,98 mm³ dolgu yuvası düşülmüş
Vurgu_halkasi    988,2 mm³   π/4·(32,8²-13²)·1,2 - pah + π/4·(20²-17,6²)·2
toplam         35362.8 mm³
Z üst          mil ucu 29,4 + kadran tavanı 2,6 = 32,0
```

## 6 · Malzeme ve üretim

- Yöntem: FDM prototip, 0,4 mm nozul, 0,2 mm katman, 1 adet.
- Gövde ve plaka: PETG ya da ASA. Isıl insert sıcaklığına ve el sıcaklığına PLA'dan uygun. Seçim tasarım kararıdır, dayanım testi yapılmadı.
- Tuş kapakları ve kadran: reçine (SLA). MJF bu boşluklarla uygun değil. FDM'de kapak göbeği 1,3 mm havada başladığı için destek ister.
- Gövde tabanı tablada, plaka üst yüzü tablada basılır. Birleştirme: alttan 4 adet M3×8 ve ısıl insert, enkoder için 4 adet M2×5.

## 7 · İlgili bilgi kartları

| kart | durum | Sayılar satırı | değer ve birim | satırın kaynağı | bağlı R/D | CAD'de doğrula |
|---|---|---|---|---|---|---|
| fdm-dfm | draft | genel geometri en az kalınlık | 2 mm | Univ. of Melbourne Fab Lab | R11, D8, D9 | duvar ve taban mesafesi |
| fdm-dfm | draft | desteksiz çıkıntı açısı | 45° | Hubs | R11 | iç raf ve alt faset kesiti |
| fdm-dfm | draft | desteksiz köprü | 20 mm'ye kadar | Univ. of Melbourne Fab Lab | R11, D13 | USB açıklığı 13,2 mm |
| printed-tolerances-and-clearances | draft | ayrı basılıp takılan parçalar | 0.30 ile 0.40 mm | UF Libraries Makerspace | D12 | plaka çevre boşluğu |
| threaded-inserts-and-bosses | draft | M3x5.7 insert deliği | 4.0 mm | CK, QD | R4 | insert deliği çapı |
| threaded-inserts-and-bosses | draft | M3x5.7 en az et | 1.6 mm | CK | R4 | kule 8 mm, et 2 mm |
| fasteners-and-threads | draft | M3 orta geçiş deliği | 3.4 mm | ETB, OPT, ACF | R4 | geçiş deliği çapı |

Dış kaynaklar: Cherry MX veri sayfası (strok 4,0 -0,4; plaka 1,5 ±0,1), Bourns PEC11R veri sayfası (basma 0,5 ±0,3), USB-IF Type-C uyumluluk belgesi (kılıf en çok 12,35 × 6,5).

## 8 · Açık sorular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|
| Q1 | Kablo kesiti nedir? | dört telli demet Ø3,2 mm | hayır |
| Q2 | Setskur için dişli insert istenir mi? | plastiğe doğrudan M3 diş | hayır |

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-22 | r1 | İlk şartname |
| 2026-12-22 | r2 | İnceleme sonrası: kapak kavisi ve çanak satırları, sıkma çıkıntıları, kadran boşluğu 0,50, SLA seçimi |
