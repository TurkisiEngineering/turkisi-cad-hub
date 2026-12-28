# KIZILİZ R2.1 · Sistem kararı

**Yer prototipi ve bağlı deney için bir aday.** Serbest drone uçuşu, bağımsız iniş ve uçuşa kabul için gerekli kanıtlar henüz yok. Model ve mekanizma çıktıları, bir görev ön tasarımına aittir.

![KIZILİZ görev duruşu](../gorsel/Mars.png)

## Bilim hedefi ve görev sırası

Damarların kaya yüzeyleri boyunca devamlılığı, geçmiş su hareketini incelemek için aday seçme ölçütüdür. Stereo başlık ve lazer tarayıcıyla farklı bakışlardan doğrulanan damarlarda yakın görüntü ve Raman taraması planlanır. Aynı konuma ait sıcaklık, açı, konum belirsizliği, kaya ve tanık görüntüleri saklanır. Manyetik toz örneği bazı mineralleri seçerek topladığı için tüm kayayı temsil etmez. Uçuş mümkün olmazsa farklı bir açıdan ikinci tarama için gezicinin konumu değiştirilir.

1. Ø20 m kanopinin ardından 1.400 m yükseklikte motorlu frenleme başlar. İlk 20 s içinde yatay hız söndürülür. Başlangıç hızları 87,433 m/s düşey ve 6,690 m/s yataydır.
2. Sekiz motorla frenleme, ardından dört etkin motorla askıda indirme uygulanır. 7 m açılım ve süspansiyon açılması sonrasında ancak çoklu izin koşulları karşılanırsa hatlar bırakılır. Temas 48,859 s ve kesme 49,45 s bulunmuştur. Bunlar motorlu fazın süreleridir.
3. Kademe uzaklaşınca direk açılır. Altı tekerlek, gövde diferansiyeli ve iki bogie, 5 m sayısal iz boyunca 501 konumda çözülür. Beş eksenli kolun 361 duruşu, kaya temasındaki uç konumu ile sınanır.
4. Taş kalkanı ayrı bir alanda bırakılır, gezici 4,15 m ilerler, hava aracı 295 mm aşağı iner. Gezici 3 m daha uzaklaşır. Rotorlar ancak iniş alanı, konum hatası ve donanım denetimleri izin verdiğinde döndürülebilir.

## Karara yön veren hesaplar

| Konu | Güncel değerlendirme | Sonraki denetim |
|---|---|---|
| Kütle | 820 kg hedef. D26 referansı 831,41 kg gezici ve 590,37 kg kuru kademe. D30 nominal hava aracıyla gezici 831,496 kg. | Donanım tartımı, kablo ve taşıyıcı payları, bağlı sistemin atalet ölçümü |
| İniş | 340 kg ilk yakıttan temasta 117,33 kg, 300 m uzaklaşmada 88,31 kg kalır. D30 kütle farkıyla son değer 88,30 kg. | Altı serbestlik dereceli dağılım deneyi, aktüatör gecikmesi, sensör arızası ve egzoz etkisi |
| Hareket | 165 mm engelde sürtünme talebi yaklaşık 0,865. Bu, zeminin sağlayabildiği çekişi göstermez. | Tek teker ve çapraz engele giriş deneyleri, deformasyon ve patinaj |
| Örnekleme | Mıknatıslanmış 4 mm uçla seçici mikroörnek incelendi. Kılavuz köprüsü tam karot geçişini engelliyor. | Kirlenme tanığı, ayırma ve tutunma kuvvetleri, geri dönüşte kayıp ölçümü |
| Hava aracı | 2,496 kg ile kısa turda yaklaşık 594 W ve dönüş payıyla 5,199 Wh gerekir. Sınırlar 530 W ve 5,14 Wh. | Ayrı R2E motor ve servo düzeninin tartımı, basınç odası ve bağlı deney |
| Filmdeki uçuş | 2,24216 kg hafif aday, 18,5 g/m³ ve 44 s için 465 W ve dönüş payıyla 4,596 Wh. | İniş günündeki 16 g/m³ yoğunluktan farklı bir hava penceresi ve hafifletme gerekir. |

**Yörünge boyunca itki payı.** 18,5 g/m³ koşulunda 751 hava örneğinin her birinde düşey hıza bağlı azami itkiyi o andaki yükle karşılaştırdık. En küçük pay 11,88 s'de hafif aday için %22,55 ve nominal aday için %10,09 bulundu. En az %20 pay için kütle sınırı 2,28990 kg. Hafif tasarımın yalnızca 47,7 g büyüme payı var. Önceki 2,31407 kg sınırı statik itki kıyasına ait. [Hesap ayrıntıları](reconcile.md)

## Nominal kütle için daha kısa deney

D30 sonucunun ardından 2,496 kg ve 276 g pala takımı için **yalnız düşey, bağlı bir deneme** hesaplandı. 14 s devirlenme, 9 s yükseliş, 4 s gözlem, 9 s iniş ve 4 s duruş öneriliyor. 18,5 g/m³ yoğunlukta 0,8 m yüksekliğe kadar olan 40 s deneyde hesaplanan tepe güç 499 W, %25 payla enerji 4,341 Wh ve düşey akış dahil en düşük itki fazlası %20,54. 2,54 kg'da aynı ölçüt %18,46'ya düşüyor. Yalnız 44 g fark, önerilen sınırın aşılmasına yetiyor.

D25 pala elemanı hesabı ve 25 Hz örnekleme kullanıldı. Askı düzeneğinin kuvveti, duvar ve yer etkisi, asimetrik rotor etkileşimi, kontrol gecikmeleri ve soğuk batarya bu yaklaşıma dahil değil. Deney düzeneğinde Dünya ağırlığı ile Mars ağırlığı arasındaki fark ayrıca alınmalıdır. Bu, kısa bir yer deneyi için başlangıç hesabıdır. [Düşey profil](../sim/vertical.csv) · [18 koşul](../sim/vertical_sweep.csv) · [Kod](../src/vertical.py)

## Teslim kapsamı

[Yedi bağımsız SolidCraft belgesini aç](../MONTAJ.html) · [Hareket ve ölçüm tutanağı](belgeler.md)

- [Görev filmi](../film/KIZILIZ.mp4) ve [3B hareket inceleyicisi](../app/index.html) aynı R2 bileşenleriyle çalışır. Filmdeki yörünge ve kuvvetler farklı hızlarda görselleştirilir. Parlak tarama ışığı, gaz izleri, toz, mikroörnek tutunması ve ses efektleri açıklayıcıdır.
- [Ana SolidCraft belgesi](../cad/KIZILIZ.sc), [tek STEP](../cad/KIZILIZ.step) ve [R2E seçeneği](../cad/variant/ONCU_R2E.sc) düzenleme ve karşılaştırma içindir. [R2E](yerlesim.md) daha geniş motor yerleşimini sınar. Ana montaj ve film R2 tabanını kullanır.
- PDR kapsamındaki motorlar, rulman kartuşları, elektronikler ve bazı bağlantılar sadeleştirilmiş hacimlerdir. Katı modellerdeki hacimlerden araç ağırlığı çıkarılmamalıdır. Parametrik aileler kaynak kodunda, yerel katı düzenleme ve hareketler SolidCraft'tadır. Giriş kabuğu ve kanopi görev görselleştirmesine aittir.
- Son güncel kabul sırası D30 kütlesi, D28 hareket kontrolü, D26 inişi, D25 hafif turu ve D24 göbek geometrisidir. Önceki uçuş ve iniş hesapları karşılaştırma içindir. [İş bölümü](takim.md) ve [araştırma notları](Arastirma.html) yöntemlerin nereden geldiğini gösterir.

