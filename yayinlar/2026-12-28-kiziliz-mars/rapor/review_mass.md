# D17 · Kütle artışının bağımsız incelemesi

**Öneri — Drone kalkışını kilitli tutun.** [D11](budgets.md) nominal modül tahmini olan 2,41 kg ile, 16 g/m³ yoğunlukta ve 2.600 dev/dak hızda mevcut sabit hatvenin üretebildiği itki ağırlıktan %18,8 düşük. Tasarımda henüz bulunmayan +3° kolektif hareketi varsaysak dahi pay %9,8. [D12](flight_R11.md) tarafından önerilen %20 eşiği karşılanmıyor. İniş için ters dinamik hesap daha yüksek kütlede çekiş ve yakıt açısından umut veriyor. Duruş kararlılığı ile hatların taşıma yeterliliği açık kalıyor.

![Kütleye bağlı yakıt ve rotor payı](../gorsel/review_mass.png)

## Arka askı yükü ve yakıt

[D02](descent_R11.md) komut profilini 2 ms adımla ayrı bir çözücüde yeniden kurdum. İtki değişirken toplam kademe kütlesi M için M′ = −k[(g + a)M + P] denklemini her aralıkta sabit orta nokta katsayılarıyla üstel olarak çözdüm. k = 1 / (cos 15° cos θ × 9,80665 × Isp). Başlangıçta 340 kg akışkan var. Temas sonrası 100 Hz ölçümde ilk ve son geçerli örnek arasında en az 450 ms bekleniyor. Standart kesme anı 52,34 s. Yatay 300 m’ye kadar sarf hesaplandı. Tahsis senaryosundaki 239,37 kg sarf D02 ile 0,1 kg içinde uyuştu.

| Senaryo | Araç / kuru kademe, kg | İlk kütle, kg | Temasa dek sarf, kg | 300 m’de kalan, kg | Motor başına aralık, N | Arka / tek ön tepe, N |
|---|---:|---:|---:|---:|---:|---:|
| Tahsis | 820 / 510 | 1.670 | 213,27 | 100,63 | 611–1.672 | 1.914 / 1.024 |
| Nominal | 831,41 / 590,37 | 1.761,78 | 224,99 | 86,10 | 677–1.754 | 1.940 / 1.039 |
| 45 kg büyüme payıyla | 876,41 / 590,37 | 1.806,78 | 230,73 | 80,58 | 671–1.805 | 2.043 / 1.096 |
| Aynı kütle, olumsuz | 876,41 / 590,37 | 1.806,78 | 238,17 | 71,28 | 663–1.800 | 2.043 / 1.096 |

Olumsuz koşulda başlangıç hızı 80’den 90 m/s’ye, Isp 210’dan 200 s’ye, sensör gecikmesi 0’dan 0,75 s’ye değişti. Askı açılma profili aynı tutuldu. En yüksek motor komutunun biraz azalması, dört motorlu evrede daha az yakıt kalmasından kaynaklanıyor. Kapanışta kalan yakıta yanal kaçınma, hız hatası ve hatlarda kullanılamayan miktar dahil edilmedi. [R03](../arastirma/03.md) referans bandına uyum tek başına uçuş onayı vermez.

Katlı direğin 23 kg’lık hareketli kısmı 630 mm geriye gidiyor. Diğer kütle değişikliklerini merkezde kabul ettim. xG = −23 × 630 / m ile nominal −17,43 mm, büyüme payıyla −16,53 mm. [D07](sky.md) arka oranı (760 − xG)/1610, nominalde %48,29. Askı açılmasında tepe toplam kuvvet m × (3,71 + 7 × 10 / (36√3)). Paylı durumda 75 mm tamburda 153,2 N·m bulunuyor. Yalnızca statik moment paylaşımı kullanıldı. Aynı araçta xG’nin 50 mm daha geriye kayması arka hatta yaklaşık 132 N daha bindirir. Üçlü yük hücresi deneyi ve asimetrik açılma ölçümü yapılmalı. Gerilim kaybında, tek hat sıkışmasında veya eksik pim ayrılmasında uzaklaşma komutu engellenmeli.

## Rotor itki ve atalet incelemesi

D12 katsayılarıyla her pala kesitinde 16 düğümlü Gauss integrasyonu ve indüklenmiş hız için bağımsız kök çözümü kullandım. Bu, sayısal uygulamayı denetler. Aynı aerodinamik varsayımları doğrulamak için düşük basınçlı döner deney gerekir.

| Yoğunluk, g/m³ | Sabit / +3° itki, N | 1,95 kg sabit / +3° payı | 2,41 kg sabit / +3° payı | +3° ve %20 payla üst kütle, kg |
|---|---:|---:|---:|---:|
| 12,0 | 5,44 / 7,36 | −%24,8 / %1,8 | −%39,1 / −%17,6 | 1,65 |
| 14,5 | 6,58 / 8,90 | −%9,1 / %23,0 | −%26,4 / −%0,5 | 2,00 |
| 16,0 | 7,26 / 9,82 | %0,3 / %35,7 | −%18,8 / %9,8 | 2,21 |
| 18,5 | 8,39 / 11,35 | %16,0 / %56,9 | −%6,1 / %27,0 | 2,55 |

16 g/m³’te 2,41 kg için askıda yaklaşık +1,99° ve 366 W gerekli. 36 Wh paketten D12 gece, bekleme ve emniyet payları ayrılınca 5,14 Wh kalıyor. Bu değer, hızlanma ve manevralardan önce, yaklaşık 51 saniyelik eşdeğer askıya izin veriyor. Bir dakikalık sorti tekrar boyutlandırılmalı.

**Atalet düzeltmesi.** D11’deki 189 ve 276 g toplam pala kütlelerini yerel veterle orantılı dağıttım. J = mₚ ∫r²c(r)dr / ∫c(r)dr ile iki rotor birlikte 0,0260 ve 0,0379 kg·m². Göbek ataleti ayrıca ölçülmeli. D12’deki 0,018 kg·m² tahminine duyarlılık yüksek. Aynı beşinci derece hız rampasında şaft gücünü devir oranının küpüyle, ivmelenme gücünü Jωω′ ile ölçekledim.

| Araç / pala kütlesi | 6 s tepe güç | 530 W için en kısa hesap süresi | Denenecek süre / tepe |
|---|---:|---:|---:|
| 1,95 kg / 189 g | 600 W | 7,21 s | 8 s / 496 W |
| 2,41 kg / 276 g | 832 W | 12,02 s | 13 s / 509 W |

Uzun rampa enerji ihtiyacını artırabilir. 16 g/m³’te +3° ile %20 pay için **en az 204 g** net azaltım gerek. Örnek bir hafifletme çalışmasında pala grubundan 87 g, iniş takımı ve gövdeden 90 g, elektroniğin birleştirilmesinden 90 g hedeflenebilir. Böylece 2,143 kg’a inilir ve yeni hatve mekanizmasıyla kabloları için yalnızca 63 g kalır. Bu dar marj, daha küçük aviyonik ya da daha büyük rotor zarfı seçeneğini karşılaştırmayı gerektirir. Mevcut CAD’de bu değişiklikler uygulanmadı.

**Kabul sırası.** Önce uçan donanımı tartın ve iki rotor ataletini ölçün. Ardından eş eksenli rotorların kolektif, siklik ve karşı tork kapasitesini, tam yükte pala açıklığını ve soğuk paket gücünü doğrulayın. Ölçülen itki payı %20’den azsa, dönüş ve gece enerjisi yetersizse veya hatve kumandası doğrulanmadıysa kalkış engeli kalmalı. Filmdeki uçuş, tahsis kütlesindeki görev hedefinin canlandırmasıdır.

[Hesap kodu](../src/review_mass.py) · [Sayısal sonuçlar](../sim/review_mass.csv)
