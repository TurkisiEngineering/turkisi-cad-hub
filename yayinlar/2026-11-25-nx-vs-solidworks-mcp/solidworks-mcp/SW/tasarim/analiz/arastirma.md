# DIY Oyuncu Faresi Kabuğu: Mühendislik Verisi Araştırması

Tarih: 2026-11-25 · Hazırlayan: araştırma alt ajanı · SolidWorks'e dokunulmadı.

**Etiketler:**
- **[DS]**: üretici veri sayfasından okunan değer (kaynak satırda belirtilir)
- **[DS-kardeş]**: aynı lensi (LM19-LSI) kullanan kardeş sensörün veri sayfasından alınan değer
- **[kaynak]**: üçüncü taraf kaynak (dağıtıcı sayfası, inceleme, wiki)
- **[tahmin]**: mühendislik bilgisi ya da genel uygulama. Ölçülmeden ya da doğrulanmadan kesin sayılmamalı.

**Girdi notu:** STEP dosyasındaki ürün adları şunlar: `SW_Tactile_SPDT_Omron_D2F`, `PixArt_PDIP-16_10.9x16.2mm_P1.78mm`, `Alps_EC10E`, `PinHeader_1x04_P2.54mm_Vertical`. GOREV.md'ye göre bu gövdeler yer tutucudur ve yükseklikleri tahmindir. Bu yüzden kabuk ölçüleri yer tutucu yüksekliğine değil, aşağıdaki veri sayfası değerlerine bağlanmalıdır.

**Kaynaklar:**
- S1: Omron D2F-AQ veri sayfası (TTI kopyası): https://www.tti.com/content/dam/ttiinc/manufacturers/omron/doc/Omron-d2f-automotive-switches-datasheet-and-specifications.pdf
- S2: Carlton Bates D2F-01-D listesi: https://www.carltonbates.com/Limit-Switches/OMRON/Subminiature-Limit-Switch-0-1A-Plunger/D2F-01-D/p/40312375563-1
- S3: PixArt PAW3395DM-T6QU veri sayfası v1.2 (LM19-LSI ile): https://atta.szlcsc.com/upload/public/pdf/source/20251201/5A54B75DA77586FABF8CEFBD8F21947D.pdf
- S4: PixArt PMW3330DM-TZQU veri sayfası (LM19-LSI ile): https://www.epsglobal.com/Media-Library/EPSGlobal/Products/files/pixart/PMW3330DM-TZQU.pdf?ext=.pdf
- S5: PixArt PMW3360DM-T2QU veri sayfası (LCSC kopyası, "LM19-LSI ile kullanılmak üzere tasarlanmıştır"): https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2404021016_PixArt-PMW3360DM-T2QU_C20612443.pdf. PDF metni alınamadı, yalnız arama özeti kullanıldı.
- S6: RS Components, Alps EC10E1220505 (3.6 mm içi boş mil, 12 ppr): https://uk.rs-online.com/web/p/mechanical-rotary-encoders/7295545
- S7: Alps EC03/EC10E katalogu (Arrow kopyası; H = 7 / 9 / 11 mm montaj yüksekliği varyantları): https://static6.arrow.com/aropdfconversion/c0511f513bf6fe7e258f152102aa5d1a1c11aa26/productcatalogec03ec10eena9ede251c7.pdf. İndirme zaman aşımına düştü, yalnız arama özeti kullanıldı.
- S8: TechPowerUp, Ploopy Mouse incelemesi: https://techpowerup.com/review/ploopy-mouse/4.html
- S9: Ploopy Mouse kit montaj wikisi: https://github-wiki-see.page/m/ploopyco/mouse/wiki/Ploopy-Mouse-Kit-Assembly
- S10: Ploopy ürün sayfası: https://www.ploopy.co/mouse
- S11: jfedor2 rp2040-pmw3360 deposu: https://github.com/jfedor2/rp2040-pmw3360
- S12: siderakb pmw3360-pcb deposu: https://github.com/siderakb/pmw3360-pcb

---

## 1) Omron D2F mikro anahtar

| Parametre | Değer | Etiket / kaynak |
|---|---|---|
| Model ailesi | D2F (3 A, gümüş kontak), D2F-01 (0.1 A, altın kontak, MCU girişi için uygun), D2F-F / D2F-01F (düşük kuvvet) | [DS] S1; D2F-F için [tahmin] |
| Gövde boyu × eni | 12.8 × 5.8 (±0.15 en) mm | [DS] S1 (çizimden "12.7 / 12.8", "5.8±0.15") |
| Gövde yüksekliği (piston hariç) | yaklaşık 5.0–5.2 mm | [tahmin] (çizim metni bozuk) |
| Montaj delikleri | 2 × Ø1.2 (+0.12), aralık yaklaşık 6.5 mm | [DS-kısmi] S1 / aralık [tahmin] |
| Genel ölçü toleransı | ±0.4 mm (aksi belirtilmedikçe) | [DS] S1 |
| Piston (plunger) yeri | gövdenin uzun ekseninde, bir uçtan yaklaşık 5.2 mm (gövde ortasına yakın değil). Footprint'ten alınmalı. | [tahmin] (S1 çizimindeki "5.2" değeri) |
| Çalışma noktası OP | 5.5 ± 0.3 mm, montaj yüzeyinden (gövde altı = PCB üstü) | [DS] S1 (datum [tahmin]) |
| Serbest konum FP | yaklaşık OP + PT ≈ 5.8–6.0 mm, PCB üstünden | [tahmin] |
| Ön hareket PT | en çok 0.5 mm | [DS] S1, S2 |
| Aşırı hareket OT | en az 0.25 mm | [DS] S1, S2 (bir bayi 0.5 mm yazıyor, Omron değeri esas alındı) |
| Histerezis MD | en çok 0.12 mm | [DS] S1 |
| Basma kuvveti OF | D2F / D2F-01: en çok 1.47 N (150 gf). D2F-F: en çok 0.74 N (75 gf). | [DS] S1 / D2F-F [tahmin] |
| Bırakma kuvveti RF | en az 0.20 N | [DS] S1 |
| Mekanik ömür | 1 000 000 basma (pin pistonlu) | [DS] S1 |

**PCB'ye dik montajda tuş altı boşluğu:**
- Tuşun altındaki "nub" (çıkıntı) serbest konumda pistona temas etmemeli, yani ön yük sıfır olmalı. Bunun için nub ucu FP + 0.2 mm yukarıda durmalıdır. 0.1 mm, FDM toleransıyla temasa dönüşebilir. 0.3 mm üstü boş vuruş ("pre-travel hissi") verir. [tahmin]
- Toplam tuş stroku = boşluk 0.2 + PT 0.5 + OT payı 0.3 ≈ 1.0 mm. Tuş en fazla 1.2 mm inebilecek şekilde bir dur (stop) ile sınırlanmalı. OT 0.25 mm minimumu aşılırsa anahtar zorlanır. [tahmin]
- Piston kafası küçüktür (yaklaşık Ø1.2–1.5 mm). Nub ucu Ø2.5–3 mm düz yapılmalı, böylece ±0.5 mm yanal hizasızlık tolere edilir. [tahmin]

## 2) PixArt PMW3360 + LM19-LSI lens

| Parametre | Değer | Etiket / kaynak |
|---|---|---|
| Sensör paketi | 16 pin DIP, 10.9 × 16.2 mm, pin aralığı 1.78 mm. STEP'teki ad: `PixArt_PDIP-16_10.9x16.2mm_P1.78mm`. | STEP + [DS] S5 |
| Lens | LM19-LSI ("Round Lens"). Sensörle birleşik çözüm ölçüsü 18.85 × 21.15 × 9.81 mm (paket + lens). | [DS-kardeş] S3 |
| Montaj düzeni | Sensör PCB'nin **üst** yüzüne lehimlenir ve optik açıklıklar aşağı bakar. Lens PCB'nin **altında** durur, kılavuz pimleri PCB deliklerinden geçip sensör paketine oturur. Lens taban plakasına (alt kabuğa) oturur. PCB lensin üzerinden taban plakasındaki hizalama pimlerine geçirilir. "Kartın optik referansını taban plakası ve lens belirler." | [DS-kardeş] S3 §3.5 |
| Trackball istisnası | jfedor2 kartında sensör altta, lens üstte (yukarı bakar). Fare için bunun tersi geçerli. | [kaynak] S11 |
| Z: lens referans düzlemi → izleme yüzeyi | min 2.2 / nominal 2.4 / maks 2.6 mm | [DS-kardeş] S3, S4 (aynı lens). PMW3360 v1.30'da da "Z" tanımlı. [DS] S5 |
| İzleme yüzeyi → PCB üstü | yaklaşık 7.45 mm (PixArt lens veri sayfası tablosunda Z'nin yanında geçiyor) | [tahmin-güçlü]: metin bozuk, etiket doğrulanamadı |
| İzleme yüzeyi → PCB altı (1.6 mm kart) | yaklaşık 5.85 mm (7.45 − 1.6). Lens referans düzlemi → PCB altı yaklaşık 3.45 mm. | [tahmin] (yukarıdakinden türetildi) |
| Önerilen PCB kalınlığı | 1.6 mm (girdi kartı da 1.6 mm) | [kaynak] S12 + GOREV |
| Lift-off | 1 / 2 mm seçilebilir (kardeş sensör). PMW3360'ta LOD ayarlıdır. | [DS-kardeş] S3 |
| Kabuk üst baskısı | "Üst kasada PCB'yi aşağı bastıran bir unsur olmalı." Tuş basışında kartın oynaması en aza indirilmeli. | [DS-kardeş] S3 §3.5 madde 6 ve 8 |
| Ayaklar | "Taban plakası açıklığının çevresine fare ayağı yerleştirilmesi önerilir." | [DS-kardeş] S3 §3.5 madde 9 |
| Lens tutma (Ploopy) | Lens sensöre gevşek bir geçmeyle tutunur ve tabandaki yuvaya oturur. PCB sökülünce düşer. | [kaynak] S8 |
| Lens dış ölçüsü (taban flanşı) | yaklaşık 21.2 × 18.9 mm (birleşik çözüm izdüşümü) | [DS-kardeş] S3, flanş yorumu [tahmin] |
| Alt kabuk optik penceresi | Lens burnu için yaklaşık 12 × 10 mm geçiş penceresi. Çevresinde lens flanşı için 0.15 mm boşluklu cep. | [tahmin]: LM19-LSI çizimiyle doğrulanmalı |
| Lens hizalama pimleri | LM19'un üstünde sensöre giren 2 kılavuz pim var (sıcak perçinlenebilir). Taban plakasında PCB'yi tutan hizalama pimleri bulunur. | [DS-kardeş] S3 §3.5 madde 6 ve 7 |
| PTFE ayak (skate) kalınlığı | Ticari: 0.6–0.8 mm (yaygın 0.65 mm, 0.28 mm yapışkan dahil) | [tahmin] (piyasa bilgisi) |

**Yükseklik zinciri (masa Z = 0):**
1. Ayak alt yüzü 0. Ayak kalınlığı 0.65 mm, 0.25 mm cebe gömülü olduğu için kabuk alt yüzü 0.40 mm'de.
2. Lens referans düzlemi 2.4 mm'de (2.2–2.6 aralığı).
3. PCB alt yüzü yaklaşık 5.85 mm'de [tahmin], PCB üstü yaklaşık 7.45 mm'de.

PCB yüksekliği kabukta **ayarlanabilir** olmalı: vida başlıklı direkler arasına 0.2 mm'lik pul ya da ara parça konabilmeli. Böylece LM19 çizimi doğrulanamazsa ±0.3 mm düzeltme yapılabilir.

## 3) Alps EC10E encoder ve tekerlek

| Parametre | Değer | Etiket / kaynak |
|---|---|---|
| Tip | 10 mm boyutlu, içi boş milli (hollow shaft), artımsal mekanik encoder. Fare tekerleği uygulamasına uygun yatay tip. | [kaynak] S6, S7 |
| Örnek parça | EC10E1220505: 12 ppr, içi boş mil Ø3.6 mm (nominal), mil uzunluğu 10 mm | [kaynak] S6 |
| Montaj yüksekliği varyantları | H = 7 / 9 / 11 mm. H'nin mil ekseni mi yoksa gövde üstü mü olduğu doğrulanmadı. | [kaynak] S7 / yorum [tahmin] |
| Mil ekseni PCB üstünden | H = 7 varyantı için yaklaşık 5–7 mm. STEP footprint/yer tutucu ve gerçek parça ölçülmeli. | [tahmin] |
| Delik şekli | İçi boş mil, D-kesik ya da düz kenarlı yuva. Tekerlek aksı bu yuvaya geçer. | [tahmin] (kalibreyle ölç) |
| Gövde | yaklaşık 12–13 (L) × 10 (W) mm, PCB'ye 2 tutucu ayak + 3 pin | [tahmin], footprint'ten al |
| Elektrik | 5 V DC 1 mA, ömür 100 000 tur, −30…+85 °C | [kaynak] S7 özeti |
| Tekerlek çapı | 22–25 mm (ticari oyun farelerinde yaygın yaklaşık 24 mm) | [tahmin] |
| Tekerlek genişliği | 6–8 mm. Kauçuk ya da TPU bant için 7 mm. | [tahmin] |
| Tekerlek–kabuk yarığı | Her yanda 0.5–0.8 mm, ön/arka uçlarda 1.0 mm. Tekerlek kabuk üstünden 2.5–4 mm taşar. | [tahmin] |
| Orta tık düzeni (ticari) | Encoder PCB'ye sabittir. Tekerlek aksının karşı ucu, encoder ekseni etrafında hafifçe dönen yaylı bir taşıyıcıda (yoke) durur. Tekerlek basılınca taşıyıcı orta tuştaki anahtara basar. Geri dönüşü anahtarın kendi yayı ve/veya bir tel yay sağlar. | [tahmin] (genel söküm bilgisi) |
| DIY çözümleri | (a) Basılı taşıyıcı: encoder tarafında aks yuvası, karşı tarafta 1.0–1.5 mm düşey oluklu yatak ve altında D2F'ye basan nub. (b) Aks ucunu doğrudan D2F pistonu üstünde yüzdürmek. (c) Kartta encoder bir yanda, orta D2F diğer uçta ise aks yatağı D2F'nin üstünde olur. | [tahmin] |

## 4) Ergonomi

| Fare (bilinen ölçüler) | Boy × en × yükseklik (mm) | Şekil | Etiket |
|---|---|---|---|
| Logitech G Pro X Superlight | 125 × 63.5 × 40 | simetrik | [tahmin] (üretici verisinden hatırlanan) |
| Razer Viper | yaklaşık 127 × 58 × 38 | simetrik | [tahmin] |
| Zowie EC2 | yaklaşık 120 × 64 × 40 | sağ el | [tahmin] |
| Razer DeathAdder V3 | yaklaşık 128 × 68 × 44 | sağ el | [tahmin] |
| Hedef aralık | 115–130 × 60–70 × 37–43 | n/a | görev |

**Notlar:**
- **Kart boyutu:** Kart 49.8 × 61.7 mm. 63–66 mm iç genişliğe rahat sığar. Kartın 61.7 mm'lik kenarı boyuna gelirse arkada avuç bölgesi için 50–60 mm boş hacim kalır.
- **Şekil seçimi:**
  - Simetrik şekil sol/sağ kullanıma uygundur. Kabuk için ayna simetrisi kullanılır, yan tuşlar tek tarafa konur.
  - Sağ el şekli daha iyi kavrar ama baskısı daha zordur, çünkü eğik yan yüzeyler destek ister.
  - Karar: tek baskıda desteksiz kalabilecek **hafif sağ el eğimli (en çok 8–10° yan eğim)** ya da **simetrik** şekil. [tahmin]
- **Sağ el baş parmak yan tuşları:**
  - Yer: sol yan yüz, masadan 18–24 mm yukarıda (tuş merkezi). [tahmin]
  - Konum: ön tuş merkezi önden yaklaşık 40–50 mm geride, arka tuş ondan 15–20 mm geride. [tahmin]
  - Tuş ölçüsü: her biri 14–20 mm boy, 5–7 mm yükseklik. Yüzeyden 0.8–1.5 mm taşar. [tahmin]
- **Ana tuş boyu:** 55–70 mm (ön uç → menteşe). Basılan nokta, anahtar menteşeden 40–55 mm uzakta olacak şekilde seçilir. Böylece 1 mm strok, ön uçta yaklaşık 1.2–1.5 mm olur. [tahmin]
- **Menteşe seçenekleri:**
  - **Üst kabukla tek parça esnek dil.** Az parça gerektirir, boşluk tutarlıdır. PLA'da yorulma/sünme (creep) yapar, zamanla tuş "oturur". PETG daha iyidir. Dil kalınlığı 1.0–1.4 mm, esneme boyu en az 15–25 mm. Dil basma düzlemine paralel basılmalıdır (katmanlar eğilme düzlemine paralel). [tahmin]
  - **Ayrı tuş + pim menteşe.** Arka uçta Ø2 mm pim kullanılır: çelik pim ya da 1.75 mm filament parçası. Delik pim için Ø2.2 (serbest), kabuk tarafında Ø1.9 (sıkı) yapılır. Tuşlar ayrı basılır, en iyi yüzey kalitesi verir. Ploopy'de ana tuşlar ayrı parçadır ve üstten tek vidayla bağlanır [kaynak] S8. Ploopy Adept'te tuş–anahtar mesafesi ayar gerektirebiliyor [kaynak] S9.
  - **Öneri:** Ayrı tuş + pim menteşe ya da ayrı basılan esnek dilli tuş plakası (PETG, 1.2 mm dil). Tuş plakası ayrı olunca baskı yönü tuşa göre seçilebilir. [tahmin]

## 5) FDM baskı kuralları

| Konu | Değer | Etiket |
|---|---|---|
| Et kalınlığı | 1.6–2.4 mm. Kabukta 2.0 mm (0.4 nozul × 5 çevre). Ayak ve lens bölgesinde taban 2.0–2.4 mm. | [tahmin] |
| Hareketli parça boşluğu | Tuş–kabuk yan boşluğu 0.3–0.4 mm, kayar geçme 0.2 mm, sıkı geçme 0.0–0.1 mm | [tahmin] |
| Tekerlek–yarık | ≥ 0.5 mm her yanda | [tahmin] |
| M2 kendinden kılavuzlu (plastik) vida | Pilot delik Ø1.6–1.7 (PLA/PETG). Boss dış çapı ≥ Ø5.0 (yaklaşık 2.5 × d). Vida girişi ≥ 5 mm (2.5 × d). Boss tabanında 0.5 mm radyüs ve 2 × 1 mm destek nervürü. | [tahmin] (yaygın FDM kuralı) |
| M2 geçiş deliği | Ø2.4. Silindir baş (DIN 912) havşası Ø4.2 × 2.2 derinlik. Yassı başlı (ISO 7380) vida için Ø4.0. | [tahmin] |
| M2 × 3 ısıl insert | Delik Ø3.2 (yaygın insert dış çapı yaklaşık 3.5–3.6). Delik derinliği 3.5–4 mm (insert + 0.5). Boss dış çapı ≥ Ø6.0. | [tahmin] (üretici tablolarına göre doğrula) |
| Çıkıntı (overhang) | Yatayla en az 45° desteksiz. 0.2 mm katmanda 50–55°'ye kadar sınırda. Köprü ≤ 10 mm. | [tahmin] |
| Delik yönü | Yatay delikler ≤ Ø6 desteksiz olur. Daha büyük delikte üstü damla (teardrop) ya da 45° sivri yapılır. | [tahmin] |
| Yönlendirme | Üst kabuk açık ağız tablaya gelecek şekilde (kubbe yukarı) basılır. Kubbenin düz tepesi içten köprü/ağaç desteği ister. Bunu azaltmak için iç tavana ≤ 45° kaburgalar ya da tepe bölgesinde kısa açıklıklar konur. Alt kabukta düz taban tablaya gelir. Tuşlar dış yüz yukarı basılır. Tekerlek yan yatırılır (aks ekseni Z yönünde). | [tahmin] |
| Esnek dil kalınlığı | PLA: 0.8–1.2 mm (kısa ömür, sünme). PETG: 1.0–1.4 mm (önerilen). Esneme boyu ≥ 15 mm. Kök köşesinde ≥ R1 radyüs. | [tahmin] |
| Küçük detay | Minimum duvar 0.8 mm (2 çevre). Nub ve pim için ≥ Ø2.0. | [tahmin] |

## 6) Açık kaynak / DIY örneklerinden fikirler (yalnız fikir)

| Proje | Çözüm | Etiket |
|---|---|---|
| Ploopy Mouse (PMW3360, açık kaynak) | PCB'ye ayrı vida yok, kart üst ve alt kabuk arasında sıkışıyor. Üst–alt kabuk alttan 2 altıgen başlı vidayla bağlanıyor. Ana tuş parçası üstten tek vidayla bağlanıyor. Vidalar doğrudan plastiğe giriyor ve fazla sıkılırsa plastik ayrılıyor. Ana tuşlarda Omron D2LS-21 kullanılıyor. Lens tabandaki yuvaya gevşek oturuyor. Arka tuş bilerek içeri gömük. | [kaynak] S8, S9, S10 |
| jfedor2 rp2040-pmw3360 | PMW3360 + RP2040 breakout kartı, Printables'ta basılı fare/trackball örnekleri var. Ayrı bir "mouse-switch-mount-pcb" deposu, anahtarların kasaya bağlanmasını çözüyor. | [kaynak] S11 |
| siderakb pmw3360-pcb | LM19-LSI ile 1.6 mm PMW3360 kartı | [kaynak] S12 |
| wareya DIY-Gaming-Mouse | Sayfa erişilemedi (HTTP 429), içerik doğrulanmadı | n/a |
| "riskable mouse" | Güvenilir kaynak bulunamadı, kullanılmadı | n/a |

**Bu projeye aktarılabilecek fikirler:**
- PCB'yi alt kabuktaki 4 × M2 direğe vidala ve üst kabuktan bir baskı ayağıyla sabitle. Bu, PixArt'ın "üst kasa kartı bastırmalı" notunu karşılar.
- Lensi alt kabuktaki cebe oturt ve PCB'yi lens pimleriyle hizala.
- Tuşları ayrı parça yap. Arka menteşe pimi kullan.
- Tekerleği encoder ve basılı yataklı bir taşıyıcı üzerine kur.

---

## Önerilen Değerler (kabuk tasarımına doğrudan girecek)

| # | Parametre | Önerilen değer | Dayanak |
|---|---|---|---|
| 1 | D2F piston serbest yüksekliği (PCB üstünden) | 5.9 mm. Gerçek anahtar ölçülene kadar FP = OP 5.5 + 0.4. | [DS]+[tahmin] |
| 2 | Tuş nub ucu (serbest konum, PCB üstünden) | 6.1 mm (FP + 0.2 boşluk) | [tahmin] |
| 3 | Tuş–piston boşluğu | 0.2 mm (izin verilen aralık 0.1–0.3) | [tahmin] |
| 4 | Tuş toplam stroku / mekanik dur | 1.0 mm / dur 1.2 mm'de | [DS] PT 0.5 + OT 0.25 |
| 5 | Nub ucu | Ø2.5 düz, yükseklik ≥ 1.5 | [tahmin] |
| 6 | Lens referans düzlemi (masadan) | 2.4 mm (2.2–2.6) | [DS-kardeş] |
| 7 | PCB alt yüzü (masadan) | 5.85 mm, ±0.3 ayar payı (pul) | [tahmin-güçlü] |
| 8 | PTFE ayak kalınlığı / cep derinliği | 0.65 mm / 0.25 mm. Kabuk alt yüzü masadan 0.40 mm'de. | [tahmin] |
| 9 | Ayak yerleşimi | Lens penceresi çevresinde halka/U ayak + ön ve arkada 2 şerit | [DS-kardeş] |
| 10 | Lens cebi / optik pencere | Cep 21.4 × 19.1 mm (izdüşüm + 0.15 boşluk), geçiş penceresi 12 × 10 mm. LM19 çizimiyle doğrulanmalı. | [tahmin] |
| 11 | Et kalınlığı | Kabuk 2.0 mm, taban 2.0 mm, tuş plakası 1.6 mm | [tahmin] |
| 12 | Hareketli boşluk | Tuş yanları 0.35 mm, tekerlek–yarık 0.6 mm/yan, kayar geçme 0.2 mm | [tahmin] |
| 13 | M2 kılavuzlu vida | Pilot Ø1.7, boss Ø5.0, giriş derinliği 5 mm | [tahmin] |
| 14 | M2 geçiş + havşa | Ø2.4 / Ø4.2 × 2.2 | [tahmin] |
| 15 | M2 × 3 ısıl insert | Delik Ø3.2 × 4.0, boss Ø6.0 | [tahmin] |
| 16 | Çıkıntı / köprü | ≤ 45° desteksiz, köprü ≤ 10 mm | [tahmin] |
| 17 | Tekerlek | Ø24 × 7 mm, üstten 3 mm taşma, aks encoder deliğine D-kesik geçme (ölçüye göre −0.05) | [tahmin] |
| 18 | Tekerlek yarığı | 8.2 × 26 mm (tekerlek + 0.6/yan, + 1.0/uç) | [tahmin] |
| 19 | Orta tık | Basılı taşıyıcı: encoder ucu sabit, karşı uç 1.2 mm düşey oluklu yatak + D2F nub (boşluk 0.2) | [tahmin] |
| 20 | Kabuk dış ölçüsü | 122 × 64 × 39 mm, simetrik ya da hafif sağ el | [tahmin] |
| 21 | Yan tuşlar (sağ el, sol yüz) | Masadan 21 mm (merkez), 2 × 16 × 6 mm, 1.0 mm taşma | [tahmin] |
| 22 | Ana tuş menteşesi | Ayrı tuş + Ø2 pim (delik Ø2.2 serbest / Ø1.9 sıkı). Alternatif: PETG esnek dil 1.2 mm, boy ≥ 20 mm. | [tahmin] |
| 23 | PCB tutma | 4 × M2 direk + üst kabukta kartı bastıran ayak (0.1 mm ön baskı) | [DS-kardeş] + [tahmin] |
| 24 | Malzeme | Kabuk PLA ya da PETG. Esnek dil ve menteşe için PETG. Tekerlek bandı TPU. | [tahmin] |

**Doğrulanması gerekenler (öncelik sırasıyla):**
1. LM19-LSI çizimi: lens flanş ölçüsü, burun penceresi ve PCB altı → referans düzlemi mesafesi (5.85 mm varsayımı).
2. EC10E mil ekseni yüksekliği ve delik şekli (kalibre ya da Alps çizimi).
3. D2F gövde yüksekliği ve FP'nin gerçek parçada ölçülmesi.
4. STEP'teki D2F piston XY konumu ve orta tuş D2F'sinin tekerleğe göre yeri (STEP analizi alt ajanı).
