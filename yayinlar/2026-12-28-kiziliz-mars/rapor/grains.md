# D29 · Manyetik mikroörnek için kuvvet eşiği

**Öneri.** Kılavuz köprüsü yerindeyken merkezleme ucunun düz yüzünü seçici bir toz toplayıcısı olarak kullanmak. Bu başlıkla içi boş oyucudan tam karot alınamaz. P0300 kodlu 4 mm çaplı, 4 mm uzunluklu 17-4 PH çelik pimin önceden mıknatıslandığı varsayıldı. Malzeme kodu tek başına kalıcı alanı veya alan gradyanını belirlemez. CAD değişmedi. Uçta kalan malzeme yalnızca kısa süreli, açıkta taşınan manyetik bir alt örnektir. Kapsülleme ve iç laboratuvara aktarım bu hesaba dahil değildir.

## CAD ile hareketin eşleştirilmesi

Beş seri mafsal için gerçek pivotlar ve eksenler `cad/scene.json` dosyasından alındı. Yüz merkezini parça ekseninde 2 mm ilerleterek `sim/arm.json` içindeki 361 duruşta yeniden hesapladık. En büyük konum farkı 0,00000182 mm. İlk ve son temas, sıfır tabanlı 158 ve 202. kayıtlar arasında, 131,667–168,333 s aralığında gerçekleşir. Küresel kaya yarıçapı 205 mm'dir.

| Koordinat | X / Y / Z |
|---|---|
| Araç referansında temas, mm | 2485,143 / -94,067 / 195,000 |
| Film sahnesinde temas, mm | 7485,143 / -94,067 / 195,000 |
| Uçtan kayaya birim normal | 0,169 / 0,039 / -0,985 |
| Kaya merkezi, araç referansı, mm | 2519,829 / -86,059 / -6,886 |

A5 temas sırasında 0° → 165° → 0° hareket eder. Bu bir bilek taramasıdır. Basınç altında ezilme ve tane yuvarlanmasını modellemedik. Bu yüzden tanelerin geri çekilmenin başında, yüz ile kaya arasında 0,718 mm açıklık olduğunda bağlandığı varsayıldı. Başlangıç kaydı 205, kol zamanı 170,833 s ve film zamanı 68,264 s. 300 saniye süren fiziksel hareket filmde 11 saniyeye sıkıştırılmıştır. Film ivmesi hesaba alınmadı. Kolun 0,5 kg taşıma yükü senaryosu, toplanmış numunenin kütlesi olarak kullanılamaz.

## Uçta tutma

Uç yüzünde merkez ve 1,8 mm yarıçaplı çember üzerinde 24 konum örneklendi. Her tanenin merkezi yüzeyden yarıçapı kadar dışarıdadır. Konumların 5/6 s aralıklı ikinci farkı, yön değiştirme ve dönme etkilerini içerir. Sınır noktalarında komşu ikinci fark kullanıldı. Dönüşteki en yüksek tanecik merkezi ivmesi 0,00249 m/s² çıktı. Bu örnekleme hızlı titreşimleri çözmez.

Uçtan dışarı birim normal **n**, etkin ivme **b = g − a**, normal bileşen bₙ = b · n ve teğetsel büyüklük bₜ = ‖b − bₙn‖ olsun. Manyetik ivme yüzeye doğrudur. Normal tepki m(aᴮ − bₙ) olur. Coulomb kayma koşulu için **aᴮ ≥ en büyük(0, bₙ + bₜ/μ)** gerekir. Yönü belirsiz ek ivmenin büyüklüğü en fazla j ise sağ tarafta bₙ + bₜ/μ terimine j√(1 + 1/μ²) eklenir. Bu ifade her yöndeki ek ivme için üst sınır verir. Hesap yuvarlanma momentini, darbeyle sıçramayı, parçacıklar arası yük aktarımını, gaz sürüklemesini ve elektrostatik etkileri içermez.

Tabloda tane çapı 200 µm, yoğunluk 3.000 kg/m³ ve tane başına kütle 12,566 µg varsayıldı. Her satır, çekilmeden katlanma sonuna kadar 25 konumdaki en zor anı gösterir. Son iki sütun, ön eleme için seçilen 2 kat yük katsayısını içerir. Bunlar hesaplanan gereksinimlerdir. Gerçek mıknatısın kuvveti ölçülmedi.

| Ortam | μ | j, m/s² | En az m/s² | En az nN | 2× m/s² | 2× nN |
|---|---:|---:|---:|---:|---:|---:|
| Mars | 0,20 | 0,00 | 6,88 | 86,40 | 13,75 | 172,81 |
| Mars | 0,40 | 0,00 | 5,27 | 66,16 | 10,53 | 132,33 |
| Mars | 0,60 | 0,00 | 4,73 | 59,42 | 9,46 | 118,84 |
| Mars | 0,40 | 1,00 | 7,96 | 100,00 | 15,92 | 200,00 |
| Mars | 0,40 | 5,00 | 18,73 | 235,34 | 37,46 | 470,69 |
| Mars | 0,40 | 20,00 | 59,12 | 742,88 | 118,23 | 1485,77 |
| Dünya | 0,40 | 0,00 | 13,92 | 174,87 | 27,83 | 349,75 |

Mars'ta μ = 0,4 ve j = 0 için en yüksek gereksinim 175,833 s anındadır. Temas sırasındaki bilek dönüşünde sırf yerçekimi ve atalet nedeniyle hesaplanan eşik 5,265 m/s² olur. Kayaya bastırılmış tozun kesme kuvveti ve ezilmesi bu sayıya dahil değildir.

## Yüzeyden ayırma

Alanla hizalı tek tanenin birim kütle başına manyetik momenti σ, tanedeki yerel normal alan gradyanı G ise **aᴮ ≈ σG**. Yataktan çekip koparmanın yalnızca normal yöndeki alt sınırı g cos(10°) + Fᵧ/m olarak alındı. Fᵧ zemine tutunma kuvvetidir. Her tanenin serbestçe ulaşılabilir olduğu varsayılır. 200 µm tanede 2 kat katsayıyla, Fᵧ = 0 için 7,307 m/s², Fᵧ = 100 nN için 23,223 m/s² gerekir. Aynı 100 nN değerini 20 µm taneye uygulamak 15922,802 m/s² verir. Bu karşılaştırma boyut duyarlılığını gösterir. Yapışmanın çaptan bağımsız kaldığına ilişkin ölçüm yoktur.

Örnek olarak σ = 0,5 A·m²/kg, G = 50 T/m seçilirse 25 m/s² elde edilir. Bu değerin bütün yörünge ve yakalama aralığında korunması şarttır. Mars, μ = 0,4, j = 0 ve 100 nN yatak kuvveti ile birleşik 2 kat eşik 23,223 m/s² olur. j = 5 m/s² senaryosunda tutma gereksinimi 25 m/s²'yi geçer. σ = 0 olan tane için bu yöntem çekim sağlamaz. 25 alan ve mıknatıslanma çifti, 72 tutma senaryosu ve 24 kopma senaryosu `sim/grains.json` içindedir. Buradan toplanan miktar ya da başarı olasılığı çıkarılamaz.

## Görev deneyimi ve doğrulama

[NASA'nın Spirit ve Opportunity bilim yükü özeti](https://science.nasa.gov/mission/mars-exploration-rovers-spirit-and-opportunity/science-instruments/) dört ayrı mıknatısın kaya aşındırma takımına takıldığını açıklar. [Goetz ve çalışma arkadaşları, JGR Planets, 2008, §5–9 ve Ek E](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2006JE002819) güçlü RAT mıknatısındaki 1–2 mm birikim içinde en az 0,05 T alan ve 50 T/m gradyan bildirdi. Çalışmada samaryum-kobalt mıknatıslar kullanıldı. Bu değerler KIZILİZ çelik piminin performansına aktarılamaz. Aynı çalışmadaki birikimlerin farklı kayaç ve atmosfer tozlarıyla karışması, seçicilik ve kirlenme riski açısından önemlidir.

1. Montajdan sonra uç, çelik köprü ve çevresindeki geri dönüş yolları birlikte ölçülmeli. Üç eksenli manyetik alan haritası yüzeyden 0–1 mm aralıkta ve sıcaklık çevriminden sonra yeniden alınmalı. Her tane sınıfında σ(B,T), sürtünme ve kopma dağılımları ayrıca ölçülmeli.
2. Düşük basınçlı CO₂ haznesinde manyetik ve manyetik olmayan bilinen karışımlarla kör deney yapılmalı. Mıknatıslanmamış kontrol ucu ve temas etmeyen tanık yüzey kullanılmalı. Dünya'daki ağırlık farkı için uygun çekim koşullarında ek ölçüm gerekli.
3. Aynı A5 hareketi tekrarlanıp titreşim, durma darbesi ve rüzgâr altında tane kaybı mikroskop ve mikroterazi ile ölçülmeli. A5 yuvarlanma deneyi ve çevresel optiklere dökülme testi başarısızsa toplama modu devre dışı bırakılmalı.
4. Demir içeren takım aşınması yalancı pozitif oluşturabilir. Her temas öncesi ve sonrası boş alan görüntüsü, tanık yüzey ve uç aşınma kaydı tutulmalı. Temas öncesi kayanın Raman gözlemi bağımsız saklanmalı. Birikim, bütün kayaçtaki mineral oranını veya hidratasyon derecesini temsil etmez. Önceki numune giderilmeden yeni hedefe geçilirse karışım etiketi zorunlu tutulmalı.

Fiziksel ayırma, toplama verimi, örneğin uçta korunması, numuneyi geri bırakma ve bilimsel saflık henüz doğrulanmadı. Bu çalışma bir ön tasarım hesabıdır.
