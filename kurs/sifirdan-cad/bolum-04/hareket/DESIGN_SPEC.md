# DESIGN_SPEC · Pnömatik mengene hareketi · SolidCraft · r1

17 Aralık 2026 · spec-writer · [İstek](REQUEST.md) · [Kaynak model](girdi/mengene-r2.sc) · [Geometri](girdi/spec.md)

## 1 · Amaç ve bağlam

SolidCraft MCP ile mevcut mengenenin bir kopyasına hareket ilişkileri ekle. Kaynağı ve gövdelerin yerel geometrisini koru. Kapalı konumda kaydedilmiş hareketli montajı `hareket-r1.sc` adıyla teslim et. Kullanıcı ayrıca açma ve kapama çevrimini GIF olarak istiyor. GIF için depo akışında ayrı bir çıktı kodu yoktur. Dosyayı ayrıca açıp kare sırasını ve oynatmayı kontrol et.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Kapalı konumda montaj ve 13 gövdenin yerel geometrisi korunur. Her gövde bir bileşende yer alır. | Kaynakla özellikleri ve gövde eşlemesini karşılaştır. Kapalı konumda V0–V5 ölç. | REQUEST.md, girdi/mengene-r2.sc, girdi/spec.md §3–6 |
| R2 | Taban sabit, donanım kilitli, dört çubuk ve silindir tek girişle bağlıdır. | §3 bağlantı haritasını, D4–D10 değerlerini ve ara pozlarda karşılıklı mafsal merkezlerini denetle. | REQUEST.md, girdi/spec.md §2, §5 |
| R3 | P05 sürülür. Kol açılıp aynı dal üzerinden kapanır. | D1–D3 ve D11–D13 için bağımsız hareket deneyi yap. §5.1 uyarınca mil ucunun sınırlamasını ölç ve bildir. | girdi/spec.md §5 ve §7, kin.py, REQUEST.md |

## 3 · Orijin, eksenler ve bağlantılar

Koordinatlar mm, açılar derece. Kaynaktaki inçler 25.4 ile çarpılır. Y yukarı, +Z kapalı kol yönü, X enine eksendir. Y=0 montaj yüzeyi, Z=0 tabanın ön yüzüdür. Kapalı referans noktaları aşağıdadır. X yönündeki altı döner ilişkide beş ayrı uzaysal eksen vardır. C'deki iki ilişki aynı pimi paylaşır.

| Bağlantı | Bileşenler | Referans (X, Y, Z) mm | İşlev |
|---|---|---|---|
| A | P02–P03 | (0, 55.4228, −41.148) | Kolun tabana göre dönüşü |
| B | P03–P04 | (0, 55.4228, −9.398) | Kaynakta pimi bulunmayan deliklerin ortak ekseni |
| C1 | P04–P05 | (0, 87.1728, −9.398) | Bağ kolunun üst mafsalı |
| C2 | P05–P06 | (0, 87.1728, −9.398) | Milin aynı üst pimde dönüşü |
| D | P02–P05 | (0, 23.6728, −9.398) | Tek bağımsız giriş, yan kollar |
| T | P01–P07 | (0, 61.976, −96.774) | İki muyluda ortak dönüş |
| TC | P07–P06 | T'den C'ye | Silindirle dönen doğrultuda tek eksenli öteleme, göreli dönme yok |

P01 yere bağlıdır. P02 tabana sabittir. H1, H2-a, H2-b, H3-a, H3-b kapalı durumdaki ayarlarıyla P03'e, H4 P07'ye sabittir. Aynı rijit bileşen, rijit grup veya eşdeğer ayrı sabitlemeler kabul edilir. İlişkilerde bileşen temsilcisi kullanılabilir. Kapalı konumdan açılma, +Z'den +Y'ye doğru, sağ el kuralıyla −X çevresinde pozitiftir.

## 4 · Hareket ve çözüm denetimleri

Aşağıdaki ±0.05° ve ±0.05 mm bu hareket çalışması için seçilen sayısal çözüm eşikleridir. Bunlar katalog veya imalat toleransı olarak kullanılmaz. Adetler tam sayıdır. Ölçümleri modelin kopyasında çözülmüş bileşen dönüşümlerinden ve bağlantı durumundan al. Sürücüye komut olarak verilen değeri ölçüm yerine koyma.

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | Açık P03 açısı | 95 | ±0.05 | derece | Sabit A'dan hareketli B'ye doğrultunun atan2(ΔY, ΔZ) açısı | `arm_open` | §5 katalog, sayısal eşik |
| D2 | Geri dönüş P03 açısı | 0 | ±0.05 | derece | Açtıktan sonra yeniden çöz ve AB açısını ölç | `arm_return` | §5 kapalı poz, sayısal eşik |
| D3 | Başlangıç P03 açısı | 0 | ±0.05 | derece | Kaydedilen montajı açıp AB açısını ölç | `arm_closed` | §5 kapalı poz, sayısal eşik |
| D4 | Döner ilişki | 6 | 0 | adet | Etkin bağlantıları A, B, C1, C2, D, T eşlemesiyle say | `revolute_count` | §3 bağlantı haritası |
| D5 | Kızak ilişkisi | 1 | 0 | adet | P06 ve P07 arasındaki öteleme eklemini say | `slider_count` | §3 bağlantı haritası |
| D6 | Bağımsız giriş | 1 | 0 | adet | Yalnız P05 girişini değiştirerek tüm bağlı hareketi çöz | `drive_count` | §3 ve dört çubuk hesabı |
| D7 | Serbest zincir | 0 | 0 | adet | Giriş belirlendiğinde örneklenmiş pozlarda bağlantısız veya serbest zincirlerin en büyük sayısı | `free_chains` | §3 işlev koşulu |
| D8 | Çelişkili ilişki | 0 | 0 | adet | Tüm örneklenen pozlarda çözücünün çelişki sayısının en büyüğü | `conflicts` | §3 işlev koşulu |
| D9 | Rijit bağlı ikincil gövdeler | 7 | 0 | adet | P02 ve altı donanımın taşıyıcısına göre sabit kaldığını bileşen veya grup bağlarından say | `rigid_followers` | §3 bağlantı haritası |
| D10 | Sabit taban grubu | 1 | 0 | adet | P01 ve P02'nin zemine göre sabit olduğu eşdeğer taban grubunu say | `ground_group` | §3 bağlantı haritası |
| D11 | Açık pozda P05 açısı | 54.6489958 | ±0.05 | derece | DC doğrultusunun kapalı +Y'ye göre atan2(−ΔZ, ΔY) açısı | `driver_open` | §5 hesap, sayısal eşik |
| D12 | Açık pozda mil yer değiştirmesi | -55.3182201 | ±0.05 | mm | Açık TC uzunluğundan başlangıç TC uzunluğunu çıkar | `rod_travel` | §5 hesap, sayısal eşik |
| D13 | Geri dönüşte mil yer değiştirmesi | 0 | ±0.05 | mm | Son TC uzunluğundan başlangıç TC uzunluğunu çıkar | `rod_return` | §5 hesap, sayısal eşik |

Örnekleme başlangıcı, en az bir ara pozu, 95° durumunu ve geri dönüşü içersin. Çözücünün işaret yönünü §3 ile eşleştir. Ara durumda her mafsalın iki taşıyıcısındaki ortak merkezleri karşılaştır. Eksenel mil hareketini ve gövdeye bağlı donanımın birlikte hareketini kontrol et.

## 5 · Beklenen değerler (model öncesi hesap)

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | katı sayısı | 13 | 0 | adet | Kapalı konumda gövde örneklerini say |
| V1 | hacim | 394492.6 | ±2108.583 | mm³ | 13 katının hacimlerini birleştirmeden topla |
| V2 | sınır kutusu X | -40.67556..40.67556 | ±0.127 | mm | Kapalı montaj X uçları |
| V3 | sınır kutusu Y | 0..107.3277 | ±0.127 | mm | Kapalı montaj Y uçları |
| V4 | sınır kutusu Z | -206.51216..94.234 | ±0.127 | mm | Kapalı montaj Z uçları |
| V5 | katı geçerliliği | 1 | 0 | adet | Tüm katılar CAD çekirdeğinde geçerliyse 1, aksi halde 0 |

Kaynak §6'da özel parçaların net toplamı 385417.8, donanım örneklerinin toplamı 9074.7 mm³. Yuvarlama farkı 0.1 mm³ olduğundan kaynak toplamı esas alınır. Birleşik eşik 385417.8 × 0.005 + 9074.7 × 0.02 = 2108.583 mm³. Her bir kutu ucu için 0.005 × 25.4 = 0.127 mm. X uçları P07, Y uçları P01 ve H1, Z uçları P07 ve H2 tarafından belirlenir. Gövdelerin özgün yerel şekilleri kilitlidir.

Sabit grup dahil altı rijit bağlantı grubu, altı dönme ve bir kayma çiftiyle düzlemsel hareketlilik 3 × (6 − 1) − 2 × 7 = 1. AB ve BC uzunlukları 31.75 mm, DC uzunluğu 63.5 mm'dir. (Z,Y) düzleminde B = A + 31.75 × (cos q, sin q). C, D merkezli 63.5 ve B merkezli 31.75 mm yarıçaplı çemberlerin kapalı durumdan sürekli izlenen, açılırken −Z'ye giden kesişimidir. Kapalı noktadaki tekilliği aşmak için D'deki dönüşü sür. q = 95° için bu kesişimden DC dönüşü 54.6489958°, TC uzunluk değişimi −55.3182201 mm beklenir. Bu bağımsız hesap [kin.py](kin.py) ile tekrarlanabilir.

### 5.1 · Fiziksel sınır

95° yalnızca katalog açısına kadar ideal mafsal hareketinin gösterimidir. Kaynakta piston, odacık ve strok sınırları modellenmemiştir. P06 arka ucu ile P07 kör yuva dibi için işaretli eksenel aralık hedef hesabı TC − (5.1732 − 3.3858) × 25.4 mm'dir. Öngörü kapalıyken +45.54 mm, yaklaşık 53.27° kol açısında sıfır ve 95°'de −9.78 mm'dir. Bu hesabı açılan modelde uç ve dip düzlemlerinden kontrol et. Eksi sonucu geometrik girişim olarak bildir. Diğer temaslar ve gerçek çalışma stroku için de çarpışmasızlık güvencesi verilmez. Gösterimi sağlamak için katıları kesme veya gizleme.

## 6 · Malzeme ve üretim

Yalnız hareket ilişkileri düzenlenir. Üretim, yük, basınç, fiziksel strok doğrulaması ve malzeme değişikliği kapsam dışıdır.

## 7 · İlgili bilgi kartları

Bağlantı merkezleri ve boyutlar özgün montaj tarifinden alınır. Dışarıdan standart parça veya üretim değeri seçilmedi.

## 8 · Açık sorular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-17 | r1 | Kaynak mengene r2 üzerine tek girişli hareket ve GIF çevrimi için ilk şartname. |
