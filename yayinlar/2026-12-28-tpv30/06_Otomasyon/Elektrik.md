# MİHENK 30 · Elektrik ve otomasyon · E09 + E15 / C

**Ön tasarım.** Şebeke ve saha koşulları bilinmiyor. Aşağıdaki devre, eşikler ve kablo kesitleri boyutlandırma girdileridir. Klemens numaraları mantıksaldır. Bu paketle enerji vermeyin. Yetkin tasarım sorumlusu kısa devre hesabını, kesme kapasitelerini, seçiciliği, güvenlik gereklerini, gerçek cihaz kodlarını ve terminal şemasını onaylamalıdır.

## 01   Enerji dağıtımı

```text
X0    400/230 V · 50 Hz · L1 L2 L3 N PE · varsayılan TN-S
 ├── PE ── ana eşpotansiyel bara ── pano, kapılar, motor, tabla, sıcak gruplar
 └── Q0   kilitlenebilir ayırıcı
      ├── Q1 ── K12 G120C PN ── M1 3 kW 400 V Y + PTC
      ├── Q2 ── K60 ── K61 ── kol korumaları ── K50…56 SSR ── ısıtıcılar
      ├── Q4 ── EC1 tek santrifüj fan 230 V / 0–10 V
      ├── Q5 ── LCA S 60 230 V / bağımsız güvenli ısı engeli
      └── Q3 ── K42 PELV 24 V ── seçici 24 V çıkış korumaları
                 ├── K43 emniyet denetleyicisi / bağımsız sıcaklık limitleri
                 ├── K40 PLC / K07 HMI / ölçme ve haberleşme
                 └── 3 klape sürücüsü ve alarm · ayrı sigortalar

K10 ve MP93 çift kanal ─┐
Kilitlemeli siperler ──┤
Aşırı basınç PSHH ─────┤    ┌── STO çift kanal ── K12
Bağımsız STB ve arıza ─┼ K43├── K60 + K61 seri ısı kesme / ayna kontak gözetimi
Disk olayı ────────────┤    └── besleme izni iptali / hat duruşu
K08 izlenen reset ─────┘
K40 ── PROFINET ── K07 ve K12 · işletme komutları, süreç ve tanılama
```

K62 proses kontaktörü ek besleyici arayüzü için ayrılmıştır. [F18 sürgü](../03_CAD/feed.py) elle hareket ediyor. Otomatik besleme kesimi için yay dönüşlü kapatma düzeneği, kapalı konum geri bildirimi ve sıkışma koruması veya eşdeğer çözüm eklenmeli. Sürgünün kapandığı varsayılamaz. Ayrı emniyetli hat uzlaşması olmadan bağlı besleyiciye hareket izni verilmez.

K70–72 koruma grupları ve K80–83 klemensler [modelde](../03_CAD/controls.py) yer tutucudur. Q0, dal sigortaları, sıcaklık sınırlandırıcıları, akım izleyicileri, debi cihazları, ilave güvenli girişler ve dağıtım blokları için ek yer ve pano soğutma hesabı gerekir. K11 plakası mevcut haliyle yeterli kabul edilmedi.

### Kurulu yük ve dağılım

| Faz | SSR | Yük | W | A @230 V |
|---|---|---|---:|---:|
| L1–N | K50…52 | Z1, 3 ayrı bant | 900 | 3,91 |
| L1–N | K56 | Kalıp | 300 | 1,30 |
| L2–N | K53 | Z2, 3 paralel bant | 900 | 3,91 |
| L2–N | K55 | Kafa, 4 paralel kartuş | 600 | 2,61 |
| L3–N | K54 | Z3, 3 paralel bant | 900 | 3,91 |
| L3–N | K42 | 24 V, 10 A aday, η=0,90 ve PF=0,90 kabulü | 240 çıkış | 1,29 giriş |

Rezistanslar 3,6 kW kurulu. En yüklü ısı kolu L2 toplamı 6,52 A. Motor 6,02 A, sürücü ağır yük çıkışı 7,30 A. Şebeke tarafında katalog giriş akımı, harmonikler ve ön sigorta tablosu kullanılmalı. Motor akımıyla ana sigorta seçilmez. 3/(0,877×0,96)+3,6+0,24/0,9 ≈ **7,43 kW** ilk tam yük taraması. Rev C toplam giriş gücü için buna EC1 ve entegre kurutucunun gerçek elektrik girişleri eklenir. Q4 ve Q5 faz dağılımı, korumalar ve ana giriş, yeni cihazların etiket ve ilk akımlarıyla yeniden boyutlandırılacak. Kompresör, çekici ve su tesisi tüketimini ayrıca ölçün. Kontrol beslemesi için 24 V yük çizelgesi ve ilk akım doğrulanmalı. Tek kaynak arızasının soğutmayı da kesmesi halinde bağımsız su ve artık ısı önlemi belirlenmeli.

| Hat | Ön keşif için Cu kesit | Seçim koşulu |
|---|---|---|
| X0 | 5G4 mm² | Giriş uzunluğu, döşeme ve kısa devre hesabı bekleniyor. PE sürekliliği ve sürücü kaçak akımının gerektirdiği artırılmış koruyucu iletken ayrıca kontrol edilecek. |
| M1 | simetrik ekranlı 3×2,5 + PE | Ekran kelepçeleri, PE kesiti, EMC filtresi, izinli uzunluk ve termik düzeltme sürücü talimatıyla doğrulanacak. |
| Isıtıcı çıkışları | kol başına 3G1,5 mm² | Sıcak bölgede üretici sıcak uç bağlantısı, uygun sınıfta yüksek sıcaklık kablosu, seramik geçiş ve ayrı PE. |
| EC1 ve LCA S 60 | 2 ayrı L/N/PE | Etiket akımı ve yerel kesici ile belirlenecek. Isı artışı, ilk akım ve ilave PE koşullarını kontrol edin. |
| 24 V alan | 0,75 mm² başlangıç | Hat sonu gerilimi, hata akımında açma ve klape kalkış akımları kontrol edilecek. |
| Ölçüm | 2×0,5 ekranlı çift veya KX/JX uzatma | Sinyal türüne uygun klemens, polarite, izolasyon, soğuk uç kompanzasyonu ve eşpotansiyel bağlantı. |

Q1 ve Q2 ayrı kol korumaları, kısa devre dayanımı, SSR için üretici I²t verisine göre hızlı sigorta ve her dalda iletken aşırı akım koruması gerektirir. N tam kesit tutulur. PE anahtarlanmaz. Şebeke, motor, TC ve emniyet hatları ayrı kanallarda yürütülür. K04 kolonu üzerinden HMI beslemesi, ağ ve güvenlik devrelerinin ayrımı doğrulanmalı. Kafa bağlantıları sıcak genleşmeye ve kalıp değişimine pay bırakır. HMI'da ayrı başlatma, K09 fiziksel normal duruş ve K08 yerel sıfırlama kullanılır. Ana kumanda dışındaki erişim noktaları için ilave acil durdurmalar risk haritasıyla yerleştirilir.

## 02   Kontrol ve koruma

[Isıl model](../02_Hesap/Isil.md) üç ayrı PID ile 175 / 180 / 190 °C metal hedefi verir. Kafa ve kalıp iki ek PID ile 195 / 195 °C. Z1 için toplam ısı talebi P, 0…454,5 W ile sınırlandırılır. K50/K51/K52 görev oranları sırasıyla 0,66P/300, 0,22P/300, 0,12P/300. Örneğin P=325 W için %71,5 / %23,83 / %13. Gerilim ve direnç kalibrasyonuyla düzeltin. Sıfır geçişli SSR, tam periyotlu zaman oransal kontrol, integral doyum koruması ve ısıtma/soğutma arasında ölü bant öngörülür. SSR kapalıyken akım geçişi veya komutlu bir dalda akım eksikliği kilitli arıza verir. Z1 X205–290 sıcak noktası için ilave bağımsız limit gerekir.

Z2 ve Z3'te gerçek ısı atımı 500 / 750 W doğrulanmadan sürekli 220 Nm izni verilmez. Su dönüşünde başlangıç izni >1,2 L/dk, kesme <1,0 L/dk adaydır. [R15](../01_Arastirma/R15.md) koşullarında su kaybını, düşük iletkenliği, çiy noktasını ve boğaz sıcaklığını ayrı denetleyin. Eriyik TT-M, J tipi ölçümdür. 177–204 °C reçine penceresi bağımsız metal limitini belirlemez. Her bağımsız metal limitini sensör toplam hatası + gecikme + kesme sonrası sıcaklık artışı ile sıcak parça ve proses sınırının altında belirleyin. Limitler atanıp ölçülmeden ısıtmayı kilitli tutun.

[Gefran IE](https://www.gefran.com/products/pressure-sensors/melt-high-temperature/ie-plc-impact-fluid-free-output-420ma/) PT 0–350 bar, ayrı PS 0–200 bar A rölesi. İki ayrı giriş elekten önce. 100 bar uyarı, 115 bar proses duruşu ve bağımsız 140 bar aday kesme [R21](../01_Arastirma/R21.md). PS'nin analog ve röle çıkışları tek algılayıcıdır. 140 bar + toplam ölçüm hatası + en hızlı basınç artışı × toplam algılama ve duruş süresi < 163,8 bar olmalı. 181 bar + karşı basınç + tahliye sırasında ek yükselme, en zayıf sıcak bileşenin belgeli sınırından küçük olmalı. [Disk örneği](../01_Arastirma/R25.md) 195 °C için sertifika, gerçek geçiş kapasitesi ve güvenli toplama hacmi gerektirir. 200 bar yalnız inceleme yüküdür.

[Siemens STO işlevi](https://support.industry.siemens.com/cs/attachments/70235827/Safety_Integrated_Function_Manual_en-US.pdf#page=17) moment üretimini engeller. Motor serbest durabilir. Ölçülen durma süresi erişimden uzunsa kapağı duruşa kadar kilitleyin. Basınç ve sıcaklık bağımsız olarak güvenli hale gelmeden sıcak kısma erişim vermeyin. [HSE koruma tablosu](https://www.hse.gov.uk/pubns/ppis7.pdf) ve [enerji izolasyonu](https://www.osha.gov/control-hazardous-energy) esas alınmalı. İki sensör sıfır okusa bile tıkalı eleğin diğer yanında basınç kalabilir. Serviste kilitleme, etiketleme, depolanmış enerjinin giderilmesi ve bağımsız kontrol gerekir.

[R22](../01_Arastirma/R22.md) ve [R23](../01_Arastirma/R23.md) cihaz adaylarını verir. Gerçek donanım ve firmware için terminal, akım ve izolasyon uygunluğunu kontrol edin. [R24](../01_Arastirma/R24.md) kapsamında her işlevin gerekli PLr düzeyi, mimari, güvenilirlik verileri, teşhis ve ortak neden analizi ile durma kategorisi belirlenmeli. PL, SIL veya CE uygunluğu bu taslakla doğrulanmadı.

[IO tablosu](IO.csv) · [Kilitleme ve hata deneyleri](Kilit_test.csv) · [Durumlar](Durum.md)

## 03   Rev C · Tek fan ve hazne kurutucusu

Kalıp tarafı arkasında tek EC1 santrifüj fan ve üç bağımsız 24 V oransal klape yer alır. **200 m³/h ve 450 Pa** birlikte sağlanması istenen teklif noktasıdır. Üretici eğrisi ve kurulu sistemin kayıp eğrisi bekleniyor. 0–10 V hız komutu, kapalı çevrim ortak kanal basıncını düzenler. Negatif PID talebi her zonun kendi debi hedefine dönüştürülür. İlgili klape, ölçülen dal debisiyle kumanda edilir. Açılma komutu, konum ve debi ayrı kaydedilir. Her dalı tek başına ve birlikte tarayın. Ölü bant, izinli en düşük akış, klape arıza konumu ve varsa asgari hava baypası, tedarikçi ve sıcaklık testleriyle kesinleşir. Tam kapalı kanala sürekli üfleme komutu verilmez. Genel fan arızası üç zonu birden etkiler.

[Motan LCA S 60, teknik tablo s. 11](https://www.motan.com/fileadmin/data/products/pdf/drying/luxor-ca-s/tr_LUXOR-CA-S.pdf#page=11) ile 60 L hazne, 230 V 50 Hz besleme, 5–7 bar yağsız ve susuz sıkıştırılmış hava, 10–25 m³/h proses havası öngörülüyor. Kurutucu kovan fanına bağlanmaz. Debinin referans koşulunu tedarikçiye teyit ettirin. [121-67W175 malzeme föyü](../01_Arastirma/R02.md) 82 °C ve 3 saat nem alıcılı kurutma ister. Sıkıştırılmış havalı çözümde eşdeğer kurutmayı granül nemi ve gerçek bekleme süresi dağılımı ile ayrıca kanıtlayın.

K414–417 mantıksal genişleme, kuru hava ölçümleri, emniyet röleleri ve kurutucu sinyalleri **tasarım isteğidir**. Kurutucunun bu harici kontakları sunduğu doğrulanmadı. Üretici onaylı arayüz ve gerektiğinde bağımsız algılayıcılar temin edilene kadar uzaktan çalışmayı kilitleyin. K60/K61 ekstrüder ısıtmasını keser. Kurutucu için ek ısı kesme ve yerel koruma zinciri ayrıca gerekir. [Bağımsız inceleme](../08_Dogrulama/Emniyet.md)
