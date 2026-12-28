# D05 · Askıdan zemine hareket zinciri

**Yerleşim kararı.** İki yandaki rocker kollarını ve aralarındaki diferansiyeli tek köprüyle 100 mm aşağı taşıyoruz. Birbirinden bağımsız altı açılma hareketine gerek kalmıyor. Zemine temasın ardından kızak durdurucularına oturuyor. Hareketli köprü, kendi içinde altı tekerin pasif arazi uyumunu koruyor. İki vida somununun senkronu bozulursa köprünün sıkışma riski var. Kilit ve iki uçtaki konum sensörü doğrulanmadan iniş askısı ayrılmamalı.

## Mafsallar ve yük yolu

| Montaj | İşlev | Sınır veya ölçü |
|---|---|---|
| BODY → LIFT | İki kılavuz takımı ve iki döner somunlu kartuş, ortak düşey hareket | Z boyunca 100 mm seyir, açık konum 0 mm |
| LIFT → L ve R | Her yanda iki yatak ve içi boş tork mili | +Y çevresinde ±20°, mil Ø46/32 mm |
| LIFT → D_PIN | Sabit eksenli ara konik pinyon | +X çevresinde ±20° |
| L/R → B_L/B_R | Çift açılı temas yatağı ve ara bilezikli boji | +Y çevresinde ±25°, mil Ø36/20 mm |
| Dört köşe | Kral pim, redüktör ve konum halkası | Yerel +Z çevresinde ±12° |
| Altı poyra | Sabit muylu içinden geçen tork şaftı ve iki yatak | Ø84 mm teker yuvası, tahrik şaftı Ø28 mm |

Ön teker kuvveti dümen çatalından ana kola, diğer iki yük boji üzerinden ana kola geçer. Ana milde ön tekerin yatay moment kolu 1,10 m, boji merkezinin 0,55 m. Boji iki eş koluyla orta ve arka teker arasında yükü böler. Düz zeminde dengeli yük paylaşımı için 820 × 3,71 / 6 ≈ 507 N elde edilir. [D01 arazi çözümü](terrain.md) 501 duruşta gövde ve teker yüklerini inceler. Bağıl en büyük rocker açısı 2,84°, boji açısı 10,48°. İkisi de nominal durdurucu açıları içindedir.

Dişliler aynı hatve açısına ve 1 oranına sahip. Sol ana milin gövdeye göre hareketi q ise sağ ana mil ve ara pinyon −q döner. Böylece gövdenin yunuslaması iki mutlak rocker açısının ortalamasına eşittir. [R07 araştırma notu](../arastirma/07.md) diferansiyel ilkesinin kaynağını ve ölçüm önerilerini içerir. CAD'de konik dişliler diş dibi zarfıyla gösterilir. Diş profili, yuvarlanma elemanları, sargı içi ve vidaların helisi sonraki üretim tasarımına kalır. Hareketi açısal oran bağıntısı sağlar.

## Boyutlandırma kontrolü

Nominal düz sürüş için varsayımsal çekiş katsayısı 0,5 seçildiğinde teker başına üst tork 0,5 × 507 × 0,3 = 76,1 N·m olur. Bu koşulda 28 mm dolu dairesel tahrik şaftında ideal burulma gerilmesi 16 T / (π d³) ≈ 17,6 MPa. Dünya'da aynı kütle ve katsayıyla yaklaşık 201 N·m ve 46,7 MPa elde edilir. Tahrik, zemin ve malzeme sınırlarının en düşüğü gerçek torku belirler. Redüktör verimi, uç yükleri, darbe büyütmesi, çentik ve sıcaklık etkisi ayrıca ölçülmelidir.

Köşeler ±12° dümen açısı ve 1,10 m boyuna mesafe ile düz zeminde eşmerkezli dönüşte yaklaşık 1,11 + 1,10 / tan(12°) ≈ 6,29 m en düşük gövde merkez yarıçapı verir. İç ve dış açıların ayrı sürülmesi ve altı tekerin iz yarıçaplarına göre hızlandırılması gerekir. Yerinde dönüş için yeterli açı yoktur. Büyük kaya çevresinde geri manevra ve çok noktalı dönüş planlanmalıdır.

## Doğrulama kapsamı

Süspansiyon modülü 205 parça örneği, 70 farklı geometri ve 10 hareket tanımı üretir. Teker dönüşleri ayrıca teker modülünde tanımlıdır. İlk ortak hacim taramasında dört ray dudağı ana kolla 3 mm çakıştı. Dudak boyunu 36 mm'den 29 mm'ye düşürdük. Yanal boşluk 4 mm'ye çıktı.

Açık konumda gövde, teker ve süspansiyon modelinde süspansiyona ait 422 aday katı çifti ortak hacim taramasından geçti. Toplanmış konumda 426 adayın dördü iki güç ve veri demetinin mil ile boruya girdiğini gösterdi. BODY modülünde yalnız iki demetin güzergâhı değişti. Orta hat yüksekliği 979 mm'den 1017 mm'ye çıktı. 16 × 16 mm yassı kılıfın alt yüzü 1009 mm, tam yukarıdaki boru üstü 993 mm. Bu kesitte hesaplanan düşey açıklık 16 mm. Özgün konnektör merkezleri yerinde kaldı.

Değişiklikten sonra OpenCascade ile iç bölgedeki 21 süspansiyon katısı ve iki kılıf yeniden kontrol edildi. Açık konumda sınırlayıcı kutular kesişmedi. Toplanmış konumdaki dört aday çiftin ortak hacmi sıfırdı. Bu uç konum denetimi sürekli hareket boyunca tam bir çarpışma testi değildir.

Hareketli durumlarda geçme toleransı, bükülme, toz sıkışması, vida kilitlenmesi ve açılma darbesi için termal vakumda tam ölçekli çevrim gerekir. Mil ve conta kalifikasyonu için [R26 toz ve yağlama notu](../arastirma/26.md) esas alınabilir.
