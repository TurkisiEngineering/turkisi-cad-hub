# Beş eksenli kol ve eğimli yüzeyden numune alma

**Ön tasarım kararı.** 54 kg kolu taşıyan omuz için 300 N·m çıkış momenti hedefleniyor. Mars’ta seçilen hareket boyunca en yüksek statik yük 147,3 N·m. Aynı yörünge Dünya’da 389,3 N·m gerektiriyor. Dünya düzeneğinde uzuvlar ve takım ayrı ayrı hafifletilmeli. Motor yeterliliği için ayrıca sürtünme ve ivme ölçümü gerekli.

![Numune hareketi ve eklem momentleri](../gorsel/arm.png)

## Geometri ve hareket

Milimetre cinsinden omuz (1160, −400, 930). X öne, Y sola ve Z yukarı yöneliyor. Yatay yön açısı ψ, omuz θ, dirsek δ, bilek β ve takım dönüşü γ sırasıyla Z, yerel −Y, −Y, −Y ve takımın +X ekseni çevresinde ölçülüyor. Beş açının mekanik sınır varsayımları derece cinsinden [−115, 115], [−80, 100], [−164, −8], [−125, 125] ve [−175, 175]. Katlı konum (90, 18, −162, 54, 0).

İleri çözümde q yükselişindeki doğrultu v(q) = (cos ψ cos q, sin ψ cos q, sin q). Uç konumu omuz + 830 v(θ) + 755 v(θ+δ) + 280 v(φ), burada φ = θ+δ+β. Takım ekseni etrafındaki dönüş ucu yerinden oynatmaz. Beş eksen, takımın bağımsız bir yanal eğim almasına izin vermez.

Ters çözümde ψ = atan2(Δy,Δx). İstenen takım eğiminden bilek koordinatları r = hypot(Δx,Δy) − 280 cos φ ve h = Δz − 280 sin φ bulunur. δ = −acos[(r²+h²−830²−755²)/(2×830×755)] ve θ = atan2(h,r) − atan2(755 sin δ,830+755 cos δ). Bilek β = φ−θ−δ. Erişim dışı kosinüs değerleri ve limit ihlalleri reddedilir. Açık zincirin toplam boyu 1865 mm’dir. Dirseğin −8° durağı tam doğrulmayı önler. 75.000 rastgele eklem örneğinde bütün link uçları X > 1000 ve Z ≥ 0 koşulunu sağladığında 100 mm kenarlı 11.262 ayrı hücreye uç erişti. Bu 11,262 m³ hücre kapsamı örnekleme yoğunluğuna bağlıdır. Hücrelerin tümü çarpışmasız çalışma alanı sayılmaz.

Önce katlı kolun yönü 90°’den 13°’ye döner. Açılan kol son 205 mm’yi −80° eğimli doğrunun üzerinde ilerler. 205 mm yarıçaplı küresel kaya modelindeki hedef (2485,14, −94,07, 195,00) mm’dir. Temas duruşu (13, 8,01, −57,59, −30,41, 0) derece. Takım 165° dönüp geri gelir. 300 s içindeki 361 kaydın 158–202 arası sıfır tabanlı karelerinde uç konumu hatası 0,000001 mm’den küçüktür. Bu yalnızca çözümün sayısal tutarlılığıdır. Görevde numune alma sırasında kaya kırılması, takımın iç beslemesi ve kapsül aktarımı modellenmedi. Uçta net 0,5 kg ilave yük taşındığı varsayıldı. Hareket interpolasyonu 10u³−15u⁴+6u⁵ kullanır.

## Çarpışma ve denge incelemesi

Kapsül yarıçapları 75, 70 ve 65 mm. Son 105 mm’de takım zarfı uca doğru sıfıra iner. Merkez çizgilerinde en çok 5 mm aralıklı örnekler alındı. Gövde kutusu 2000 × 1400 × 450 mm, alt yüzü 650 mm yüksekte. Tekerler 600 mm çaplı ve 230 mm genişlikte altı silindir. Hareket boyunca **örneklenmiş** minimum açıklıklar gövdede 85,0 mm, tekerlerde 572,6 mm, zeminde 179,6 mm ve üst kol ile takım arasında 93,3 mm. Kaya ile en küçük uzaklık temas anında sıfır. Mafsal komşuları, sabit kaide bağlantısı, hortumlar, kablo payı, ek çıkıntılar ve zaman örnekleri arasındaki olası temaslar için gerçek katı modelle süpürme testi gerekiyor.

Kütleler omuzda 10 kg, üst kol merkezinde 17 kg, ön kol merkezinde 15 kg ve takım merkezinde 12 kg. 820 kg toplamın katlı merkezi (0, 0, 820) mm kabul edildi. Bu referans ile hareket boyunca ileri kayma en çok 47,85 mm ve sağa kayma 15,44 mm. Altı teker düz zemindeyken 2200 × 2220 mm destek dikdörtgeni içinde düşey tepki bileşkesinin en yakın kenara uzaklığı en az 1052 mm çıktı. Hesap ağırlık ve dış temas momentlerini zeminde dengeledi. Eğim, tek teker yük kaybı ve kayma için bu sonuç yeterli değildir.

## Çıkış momentleri ve taşıma kapasitesi

Her eksende moment, ilgili mafsaldan sonraki kütlelerin ağırlıkları ile uç tepkilerinin moment toplamının eksene izdüşümü. Temas sırasında 30 N eksenel kaya tepkisi ve ±4 N·m takım direnci uygulandı. Kaya tepki kuvveti bu duruşta omzu kısmen boşaltır. Aşağıdaki hedefler birer boyutlandırma varsayımıdır.

| Eksen | Mars tepe N·m | Dünya tepe N·m | Aday çıkış N·m |
|---|---:|---:|---:|
| Yön | 3,94 | 3,94 | 65 |
| Omuz | 147,26 | 389,27 | 300 |
| Dirsek | 45,32 | 119,80 | 150 |
| Bilek | 1,17 | 3,10 | 55 |
| Takım | 4,00 | 4,00 | 12 |

Temassız, yatay tam uzanma üst sınırında omuz ağırlık momenti 3,71 × (17 × 0,415 + 15 × 1,2075 + 12 × 1,725) = 170,17 N·m. 1,5 yük çarpanı altında ilave yük sınırı (300/1,5 − 170,17)/(3,71 × 1,865) ≈ 4,31 kg. Aynı yöntem dirsekte yaklaşık 10,2 kg, bilekte 26 kg verir. Omuz belirleyici. En olumsuz doğrultuda 30 N yanal temas 55,95 N·m daha ekleyebilir. Bu nedenle yük sınırı temas sırasında kullanılamaz. Yük sensörü, akım limiti ve otomatik geri çekilme deneyi gerekir.

[Hesap ve üretim kodu](../src/ik.py) · [Hareket örnekleri](../sim/arm.json) · [Moment, denge ve konum kayıtları](../sim/arm.csv) · [Eklem araştırması](../arastirma/16.md) · [Numune yönetimi](../arastirma/17.md)
