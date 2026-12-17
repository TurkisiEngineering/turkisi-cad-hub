# Pnömatik mengene · Açma ve kapama

[SolidCraft montajını aç](hareket-r1.sc) · [95° animasyonu](mengene-95.gif) · [53° animasyonu](mengene-53.gif) · [Yazısız 95° animasyonu](mengene-sade.gif)

## SolidCraft’ta izleme

Montaj kapalı konumda açılır. Kaydedilmiş görünümün adı **Hareket**. Hareket çalışmalarından birini seçip 0–140 arasında ilerleyin. 0 ve 140 kapalı konumu, 70 en açık konumu gösterir.

| Dosyadaki çalışma adı | Kol açıklığı | Yan kol dönüşü | Milin geri çekilmesi | Yuva dibindeki durum |
|---|---:|---:|---:|---|
| Kisa cevrim 53 | 53° | 42,294° | 45,458 mm | 0,079 mm kalır |
| Ac - Kapat 95 | 95° | 54,649° | 55,318 mm | Mil, yuva dibini 9,782 mm geçer |

**95° katalog açısıdır.** Kaynak modeldeki kör yuvada milin geri çekilebildiği mesafe 45,537 mm. Kol yaklaşık 53,27° açıldığında mil dip yüzeye ulaşıyor. Göstergeli 95° GIF’inde uyarı bu sınır aşılınca görünür. Yazısız 95° sürümünde aynı girişim vardır ve uyarı görünmez. 53° çevrimi milin bu sınıra ulaşmasını önler. Kaynakta P04 ve P05 arasındaki 6,04 mm³ kesişim her iki çalışmada da korunur. İki çevrim de yalnızca kinematiği gösterir. Gerçek çalışma boşlukları ve yük altında davranış için ayrı inceleme gerekir.

## Bağlantılar

P01 tabanı sabit. Tek giriş **J1 Yan kol**. Bu eksen P05’i döndürür. P04 bağlantısı P03 baskı kolunu açarken P06 mili P07 içinde kayar ve silindir muylusunda döner. P03 ile P04 arasındaki **J3 Sanal pim**, kaynakta fiziksel pimi bulunmayan delikleri eş eksenli tutar. Ayar vidası, rondelalar, somunlar ve tapa sıkılı kabul edildi.

[14 ilişkinin bileşenleri, eksenleri ve merkezleri](MODEL_LOG.md) · [Ölçümler](VERIFY_R1.md) · [Tasarım incelemesi](REVIEW_R1.md) · [GIF kontrolü](GIF_KONTROL.md)

## Animasyon ve sayısal veriler

GIF’ler SolidCraft’ın çözdüğü konumlardan üç boyutlu olarak işlendi. Mavi baskı kolunu, turuncu bağlantı kollarını gösterir. 6,36 saniyelik döngü izleme kolaylığı için seçildi. Gerçek pnömatik çevrim süresi ölçülmedi.

[95° verileri](hareket.csv) ve [53° verileri](hareket-53.csv) her biri 141 SolidCraft konumu içerir. Nokta ondalık ayırıcıdır. arm_deg baskı kolu açısı, input_deg yan kol açısıdır. stroke_mm alanında eksi işareti geri çekilmeyi gösterir. GIF üzerindeki göstergede çekilme mesafesi pozitif yazılır.

SolidCraft dosyası ve GIF’ler doğrudan açılabilir. Arşivdeki Python betikleri ve JSON verileri üretim kaydıdır. Betikler SolidCraft CLI, NumPy, VTK, OpenCV, Pillow ve Windows yazı tipleri kullanılan ortam için hazırlandı. Montajı izlemek için betik çalıştırmak gerekmez.
