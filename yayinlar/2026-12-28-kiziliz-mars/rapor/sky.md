# D07 · İniş kademesi ve yük yolları

**Yerleşim.** Dört eğimli sehpanın her biri iki motor paketi taşır. Sehpa kuvvetleri ikişer payandadan çevre kirişlerine, üç tambur köprüsüne ve araçtaki çift kesmeli pimlere gider. İki yandaki irtifa radarları ve optik başlıklar kademe merkezinden 860 mm uzaktadır. Görüş alanının askıdaki araç tarafından kısmen kapanması ve toz gerisaçılımı ışın izleme ve uçuş deneyi gerektirir. Merkezdeki çift atalet birimi, güverte üzerindeki iki tank dış zarfından ayrı yerleştirildi.

Sekiz açık çan, ölçüm bileziği ve üst flanşlar yalnızca yerleşim modelidir. Dışa eğim 15°, çıkışların izdüşümleri x = ±890 ve ±1190 mm, y = ±1300 mm, z = 1660 mm. Dört motorlu aşamada dıştaki x = ±1190 mm grubunun açık kaldığı varsayılır. İtki ve sarf hesabı [D02](descent_R11.md) içindedir. Isıl akı, egzozun araca ve zemine etkisi, tek motor arızası, yönelim denetimi ve uçuş onayı bu geometriyle çözülemez.

## Askı yüklerinin düzeltilmesi

Araç üzerindeki üç Y doğrultulu pim ekseninin merkezleri mm cinsinden (760, −620, 1180), (760, 620, 1180), (−850, 0, 1180). Halatlar düşey ve momentler dengedeyse toplam P yükünün arka askıdaki payı (760 − xG)/1610 olur. Her ön askının payı (850 + xG)/3220 ± yG/1240. İşaret aynı taraftaki askı için artıdır. Kütle merkezinin izdüşümü bu üçgenin dışına çıkarsa askılardan biri boşalır. Bu durumda doğrusal dağılım geçersizdir.

| Durum | Ön sol | Ön sağ | Arka |
|---|---:|---:|---:|
| xG = yG = 0 için pay | %26,40 | %26,40 | %47,20 |
| 820 kg, Mars, sabit hız | 803 N | 803 N | 1.436 N |
| D02 nominal tepe toplamı 3 × 1.321 N ile yaklaşık | 1.046 N | 1.046 N | 1.871 N |

Son satır aynı ivme profilini kullanır ve halat başına eşit yük kabulünü düzeltir. Yanal salınım etkisi eklenmemiştir. D02’nin birleşik olumsuz örneğinde bir askı zaten %50 yük alır. 2.180 N yük ve 75 mm etkin yarıçapta makara üzerindeki yük momenti 163,5 N·m. Gerçek yük dağılımı katlı konumdaki kütle merkezi, şasi esnekliği, kablo boşluğu ve tambur eşzamanlama hatasıyla yeniden hesaplanmalıdır.

## Kablo düzeni ve ayrılma

DR0, DR1 ve DR2 tamburları −Y ekseninde döner. 7.000 mm açılma için θ = ℓ/75 radyan, yaklaşık 14,85 tur gerekir. 8 mm çap varsayımıyla 15 tur 120 mm yer kaplar. 124 mm net tamburda yalnız 4 mm pay kalır. Kılavuz toleransı, halatın ezilmesi ve ilk sarım ankrajı için bu pay dar olabilir. Üretim öncesi döşeme deneyi, daha geniş tambur veya ayrı ankraj oluğu gerekir. Nominal frenleme işinin 21,3 kJ oluşu ısıl çevrim testine girdidir. Sistem, [R04’teki değişken yarıçaplı fren](../arastirma/04.md) yerine ilk kinematik çözümde sabit yarıçap kullanır. Tek kat sarımda açılma ile açı doğrusal kalır.

SKY ile BODY arasındaki 0–7.000 mm kızak ilişkisi yalnız askı uzamasını temsil eder. Gerçekte bu iki araç arasında rijit ray yoktur. LINES başlangıç konumunun referansıdır. Katı çubuk gibi uzamaz. Filmin esnek hatları hareket eden kademe ile üç pim arasına yeniden çizilir. Elektrik hattı x = −850, y = 100 mm konumundadır. Araç yükünün tekerleklere geçtiği bağımsız doğrulandıktan sonra mekanik ve elektrik ayrılma geri bildirimleri birleştirilir. Kopma düzeneğinin içi, ilk rijit uçuş kilidi ve hat toplama kaseti ayrıntıları fiziksel prototipte çözülmelidir. Tek hattın takılı kalması halinde ayrılma manevrasına geçiş ayrıca sınanmalıdır.

## Tasarım değişiklikleri ve sınırlar

İlk iki tankın silindirik dış zarfı toplam 242 L idi. İki adet Ø480 × 1.080 mm gövdeyle bu değer 391 L oldu. Temsilî 1 kg/L yoğunlukta 340 kg taşıma için yalnız silindirik zarfın %87’si gerekir. İç cidar, yalıtım, boşluk ve kullanılamayan kalıntı ayrı doğrulanmalıdır. Tanklar dış örtüleriyle gösterildiği için CAD hacminden kademe kütlesi çıkarılamaz. 510 kg kuru bütçe ve 340 kg sarf bütçesi sistem girdileridir.

İlk katı denetiminde arka tambur yatağı ile göbek hattı freni 12,83 cm³ kesişti. Yatak genişliği 124 mm’den 100 mm’ye düşürüldü. Düzeltmeyle bu ikili arasında 5 mm yatay açıklık kaldı. Bu yerel kontrol, taşıyıcıların dayanımı veya hareketli düzenin tüm strokta boşluk garantisi değildir.

Son sürümde 196 parça örneğinin 51 benzersiz geometrisi OpenCascade katı geçerlilik sınamasını geçti. Nominal istasyonda üçgen ağ sınır kutuları çakışan çiftlerin BRep ortak hacmi denetlendi. Alt montaj içinde 0,01 mm³ üzeri kesişim saptanmadı. Çevreleyen kutunun yaklaşık yatay boyutu 2.644 × 2.818 mm, tavan kotu 2.726 mm’dir. Araç, dış kapsül ve açılım süpürme hacmi bu sınamanın dışında kalır.
