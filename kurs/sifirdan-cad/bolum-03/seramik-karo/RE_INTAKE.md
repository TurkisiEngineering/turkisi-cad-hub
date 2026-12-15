# Seramik karo · Rev C kaynak incelemesi · R1

| İlanın kesin değerleri | Paftadaki tahminler ve kotlar | R1 ders kabulü |
|---|---|---|
| Bitmiş karo 150 × 150 mm. Kalınlık aralığı 7–12 mm. Kabartmalı 3B STEP isteniyor. | İç yerleşim fotoğraftan tahmin edilmiş. Düz ölçüler tam mm'ye yuvarlanmış. Çizgiler, yuvarlatılmış kenarlardaki nominal yüz kesişimlerini gösteriyor. Bağıl kotlar 0, +2, +4, +5 mm olarak yazılı. | Düz arka yüz Z=0. Aralığın uçları bitmiş parçanın en ince ve kalın bölgeleri. Ön yüzler arkadan 7, 9, 11, 12 mm uzakta. Keskin kenarlar ve düşey yan yüzler esas. |

Paftadaki **0**, en alçak görünen ön yüzü tarif eder. Üç ayrı 0 bölgesinde de arka yüze kadar malzeme vardır. Sıfırdan en yüksek kabartmaya fark 5 mm olup 12 − 7 = 5 mm ile uyuşur. Buradaki sayılar kaynak değerleri ve CAD öncesi hesaplardır.

## Kaynaklar ve kapsam

| Girdi | Nasıl okundu | Kapsam ve sınır |
|---|---|---|
| [İlan](girdi/01-ilan/ilan.md) | Özgün İngilizce metin, mm | Dış ölçü, kalınlık aralığı, STEP ve görünür kabartma. Kalınlık referansı açıklanmamış. |
| [Rev C paftası](girdi/02-sartname/karo-rev-c.pdf) | A3, tek sayfa, döndürme 0°. PDF'nin görsel açılımında soldaki FACE PLAN üzerindeki uzatma çizgileri, ok uçları, kotlar ve alt notlar okundu. | Solda bitmiş yüzün düzlemsel görünüşü ve yazılı mm ölçüleri. Sağda yüzey referansı. Arka plan, profil kesitleri ve fiziksel ölçüm verisi yok. |
| [Okuma notu](girdi/02-sartname/okuma-notu.md) | Kot referansı ve tahmin niteliği paftanın alt notlarıyla karşılaştırıldı. | İkinci bir ölçüm sağlamıyor. |
| [Yüzey fotoğrafı](girdi/03-referans/karo-fotografi.png) | Ön yüze yaklaşık dik bakışta soldaki şerit, üst yatay alan, orta dikdörtgen ve sağa yükselen bant görsel olarak karşılaştırıldı. | Paftanın sağındaki fotoğrafın aynısı. İç düzeni destekliyor. Parlama, gölge, renk ve piksel boylarından kot, eğim veya radyüs çıkarılmadı. |
| [Ders kararları](girdi/04-ders/kapsam.md) | R1 eksenleri, arka yüz ve sayısal kabul koşulları incelendi. | Nominal rekonstrüksiyon. İmalat veya fiziki örnek uygunluğu değerlendirilmez. |

## Ölçek, hizalama ve ölçü zincirleri

Pafta %100 baskıda 1:1 olarak etiketlenmiş. Üst ve sol dış ölçülerin her biri 150 mm, ilandaki her iki kenar da 150 mm. Yazılı değerlerden ölçek oranı her iki yönde 150/150 = 1. Kâğıttan ya da ekran üzerinden uzunluk alınmadı.

Plan +Z tarafından −Z'ye bakılarak okunur. Başlangıç, yüz planının sol alt köşesinin arka düzleme izdüşümüdür. X sağa, Y yukarı, +Z görünen ön yüze doğrudur. XY koordinatları bu köşeye göre olduğundan dönme 0°, XY ötelemesi (0,0) mm. Kot dönüşümü Z = 7 + h mm. Fiziksel numune, tarama veya eşleşen parça sağlanmadığından oturtma kalıntısı ve fiziksel sapma ölçülemedi.

| Ölçü hattı | Yazılı zincir (mm) | Hedef konumlar (mm) | Dış sınır farkı (mm) |
|---|---|---|---:|
| Alt, soldan sağa | 31 + 69 + 50 = 150 | X = 0, 31, 100, 150 | 0 |
| Üst, soldan sağa | 31 + 119 = 150 | X = 0, 31, 150 | 0 |
| Sağ, alttan üste | 47 + 37 + 39 + 27 = 150 | Y = 0, 47, 84, 123, 150 | 0 |
| Sol iç, alttan üste | 55 + 50 + 18 + 27 = 150 | Y = 0, 55, 105, 123, 150 | 0 |
| Orta dikdörtgen ve bandın üstü | 31 + 48 + 43 + 28 = 150 | X = 0, 31, 79, 122, 150 | 0 |

Üstteki küçük 0 alanı X=31 ile X=52 arasındadır. 21 mm oku sol şeridin iç kenarından bu alanın sağ kenarına uzanır. 18 mm oku üst yatay alanın altı ile orta dikdörtgenin üstü arasındadır. Tüm bölge sınırları ve alan hesabı [parametre tablosunda](PARAM_TABLE.md) verildi.

## Bağımsız incelemeye ayrılan iki referans

Bu iki yazılı uzunluk modelin boyutlandırmasına ve alan hesabına katılmayacaktır. İnceleyen ajan özgün paftayı yeniden açmalı, aşağıdaki her kenarın +5 kotundaki gerçek üst sınırını CAD'de ayrı ölçmeli ve model eksi pafta farklarını DEVIATION_R1.md içinde kaydetmelidir.

| Kimlik | Pafta üzerindeki yer ve XY uçları (mm) | Pafta boyu (mm) | Sayısal eşik (mm) |
|---|---|---:|---:|
| K1 | Eğik bandın sol üst kenarı, alt kenardaki şerit bitiminden 43 ve 28 oklarının kavşağına, (31,0) → (122,84) | 123.8 | ±0.10 |
| K2 | Eğik bandın sağ alt kenarı, alttaki 69 ve 50 oklarının kavşağından sağdaki 47 ve 37 oklarının kavşağına, (100,0) → (150,47) | 68.6 | ±0.10 |

Bu karşılaştırma yalnız Rev C nominali içindir. İki doğru kendi uç çiftleriyle tanımlanır. Eş eğim, sabit bant genişliği, 45° veya simetri koşulu yoktur.

## Sınanacak noktalar

- Ders için dış sınır, iç düz ölçüler, kotlar ve eksen uçları ±0.05 mm. Bir geçerli katı, adet farkı 0. Hacim bağımsız beklentinin ±%0.1 aralığında olmalı.
- Sol şerit ile eğik bant nominal planda yalnız (31,0) köşesinde buluşur. Aralarındaki 0 alanı bu noktada daralır. Model ve STEP'te bu konumu özellikle inceleyin. Ortak dik kenarda çoklu yüz teması riski vardır. CAD kontrolü yapılmadan geçerlilik kararı verilemez.
- STEP alıcısı build123d. AP214 veya AP242 başlıktan doğrulanmalı. Yeni oturumda kaynağa göre katı sayısı farkı 0, hacim ±%0.1, eksen uçları ve kontrol boyları ±0.01 mm. Dört kot da yeniden okunmalı.
- İlan sahibinden üretim öncesi kesin iç yerleşim, arka yüz ve gövde kalınlığı, kenar profili, köşe radyüsleri, çekme açısı ve üretim toleransları istenmeli. Sır kalınlığı, pişme payı, arka kanal ve kalıba ilişkin kabul eklenmedi. R1'e verilen kapsam nominal yüz gösterimiyle sınırlı.
