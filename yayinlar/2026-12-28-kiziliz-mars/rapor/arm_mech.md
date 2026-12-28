# KIZILİZ 5R · Eklem ve takım kesiti

Katlı kolun [parametrik modülü](../src/arm.py) 139 katı içerir. Beşi sabit azimut yatak grubunda, 134'ü sırasıyla 18, 40, 40, 17 ve 19 parçalı beş hareketli grupta bulunur. Kaidenin oturma yüzeyi Z = 800 mm'dedir. İlk iki eksen (1160, −400, 930) mm noktasında kesişir. 830 ve 755 mm uzunluğundaki bağlantılar, katlanırken aynı hacme girmemeleri için mafsal orta düzleminden karşılıklı 50 mm kaçık yerleştirildi. Bileğin merkezinden temas ucuna 280 mm vardır.

| Grup | İşlev | Katlı yön | Mutlak sıfıra göre katlı açı | CAD bağıl sınırı | Aday oran | Motor momenti |
|---|---|---|---:|---:|---:|---:|
| A1 | Yön | +Z | 90° | −205…25° | 100 | 1,08 N·m |
| A2 | Omuz | +X | 18° | −98…82° | 160 | 3,13 N·m |
| A3 | Dirsek | +X | −162° | −2…154° | 120 | 2,08 N·m |
| A4 | Bilek | +X | 54° | −179…71° | 80 | 1,15 N·m |
| A5 | Takım dönüşü | −Z | 0° | −175…175° | 36 | 0,44 N·m |

Motor momentleri, [kol yük hesabındaki](arm.md) aday çıkış hedeflerinin oran ve varsayılan verime bölünmesiyle bulundu. A1–A4 için dalga dişli kademesinde %60, A5 için planet kartuşta %75 verim alındı. Stator, çıkış mili, yatak, kodlayıcı ve redüktör paket geometrileridir. Diş biçimleri ve küçük iç elemanlar ayrıca tasarlanmalıdır. Soğukta kalkış, fren tutma, boşluk ve tork–hız sınırları henüz ölçülmedi.

## Yük ve kablo yolu

Takım tepkisi yük hücresinden bilek taşıyıcısına ve çapraz makaralı çıkış yataklarına, karbon tüpler üzerinden kaideye geçer. Ø44/36 mm tüpe 300 N·m saf eğilme uygulandığında π(44⁴−36⁴)/64 = 101.536 mm⁴ kesit atalet momenti ve yaklaşık 65 MPa nominal dış lif gerilmesi çıkar. Bu homojen kiriş hesabı, tabakalı malzeme dayanımına veya yapıştırma bileziğinin güvenliğine kanıt oluşturmaz. Eksen kaçıklığı nedeniyle burulma ve bağlantılarda soyulma ayrıca sınanmalıdır.

Örgü iki uç fişi arasında üç kelepçeyle taşınır. Omuz, dirsek ve bilek milindeki Ø32 mm geçiş, servis payı için ayrılmıştır. Esnek kablo halkalarının gerçek eğilme yarıçapı ve toz labirenti ömrü çevrim testinde belirlenmelidir.

## Numune ve doğrulama

Mikroskop ve Raman optikleri kesici merkezinden 43 mm uzaktadır. Merkezleme pimi, dişli oyucu ve içi boş mil tek takım halinde ±175° sınırı içinde salınır. Örnek görevde 165° ileri ve geri tarama vardır. Yaklaşık 79 mm uzunluğundaki Ø20 mm iç boşluk tek başına 24,8 cm³ brüt hacim verir. Hareket hesabındaki 0,5 kg dönüş yükü yapısal bir sınama yüküdür. Kesici ilerlemesi, çapak tutulması, kartuşa madde geçişi ve kapak sızdırmazlığı deney gerektirir.

OpenCascade ile 94 farklı geometri geçerlilik kontrolünü geçti. İlk kontrolde altı kelepçe pabucu ve dört fişin çakışması bulunup geometrileri düzeltildi. Son kontrolde üçgen sınır kutuları ile aday çiftler seçildi, katı ortak hacmi 0,001 mm³ üzerinde olan çift aranarak katlı duruşta tüm kol, sonra 50, 65, 80, 95, 110, 117, 145, 158, 169 ve 180. karelerde farklı kol grupları karşılaştırıldı. Bu örneklerde kesişim görülmedi. Araç donanımı ve sürekli hareket süpürmesi bu teste dahil değildir. [Hareket kaydındaki](../sim/arm.json) 361 konumda CAD eksen dönüşlerinden türetilen uç koordinatları ile kayıt arasındaki en büyük fark 0,00000182 mm oldu. Bu değer sayısal tutarlılığı gösterir. Gerçek konum hassasiyeti için esneme, sensörler ve mekanik boşluk değerlendirilmelidir.
