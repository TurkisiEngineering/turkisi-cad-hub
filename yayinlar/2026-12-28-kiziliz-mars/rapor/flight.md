# D25 · Öncü R2 kısa uçuş çözümü

**Sonuç.** Sayısal kısa tur, hedef sınırlar içinde kaldı. İniş sonrası serbest uçuş kararı için gerçek rotor deneyi ve kumanda doğrulaması gerekir. 2,24216 kg, 189 g pala takımı dahil bir hesap girdisidir. Kütle ölçülmedi. D23 ile aynı 18,5 g/m³ yoğunlukta devirlenme 8 saniyeden 10 saniyeye uzatıldı.

![R2 kısa tur](../gorsel/sortie.png)

## Hareket ve güç

| Evre | Süre aralığı | Durum |
|---|---|---|
| Devirlenme | 0–10 s | Zeminde, 0–2.600 dev/dak |
| Yükseliş | 10–18 s | Ayak düzlemi 4,2 m’ye çıkar |
| Keşif | 18–28 s | Yanal en uzak nokta 1,333 m. X yarıçapı 0,444 m |
| Sabit konum | 28–30 s | Başlangıç noktasının üstü |
| İniş | 30–40 s | Düz zemine dik iniş |
| Yavaşlama | 40–44 s | Zeminde, geri kazanım yok |

D23’ün 200 radyal örnekli dört pala modeli kullanıldı. T = ‖m(a + g ez) + ρ CdA ‖v‖ v / 2‖. Her havadaki örnekte düşey hıza göre indüklenmiş akışla kolektif hatve sayısal olarak çözüldü. İki rotorun toplam pala ataleti 0,02597 kg·m². Devirlenmede şaft gücüne Jωω′ eklendi. Profil gücü devir oranının küpüyle ölçeklendi. Elektrik verimi %86, aviyonik yükü 25 W. Dururken askı hatvesi hazır bekletiliyor. Zemindeki kuvvet, askı kuvvetinin devir oranının karesiyle ölçeklenmiş temsili değeridir.

| Ölçüt | Hesap | Ön eleme |
|---|---|---|
| Tepe elektrik gücü | 465,0 W | 530 W |
| Enerji | 3,677 Wh | %25 dönüş payıyla 4,596 / 5,14 Wh |
| Statik +3° itkisinin askı ve en yüksek talebe göre payı | %36,49 ve %23,85 | %20 hedefi. Düşey hızla değişen pay için [D30](reconcile.md) |
| Askı kolektifi | -0,077° | Sıfır çevrimsel komut |
| Kolektif aralık | -0,873° … 0,923° | ±3° |
| En yüksek saf kolektif tabla hareketi | 0,129 mm | ±0,8 mm mekanik varsayım |

D12 eksenleriyle Rz(yaw) Ry(pitch) Rx(roll) kullanılır. Eğimin en büyük değeri 13,99°. Bu gövde eğimi, palaya aynı açıda çevrimsel kumanda uygulanacağı anlamına gelmez. R2’de 8 mm hatve kolları birbirinin aynasıdır. Her iki tabla +8 sin θ mm ötelenir. Hatve komutları, rotorlar arası faz ve tork farkı ile yanal kumanda otoritesini kanıtlamaz. Rotorların birbirinin akışını değiştirmesi, servo gücü ve ataletleri, irtifaya göre yoğunluk değişimi, soğuk batarya ve rüzgâr modellenmedi. Yalnız askı ve yörünge kuvvetlerine dayalı ön elemedir.

## Kontrol

25 Hz’de iki uç dahil 1.101 örnek üretildi. Devirlenme ve duruş için D23’teki sık zaman ızgarasına göre enerji farkı 0,000007 Wh, tepe güç farkı 0,0012 W. Düşey yükle açıların tutarlılığı ve pala kök çözümü denetlendi. Düşük basınçta bağlı testte güç ve kuvveti birlikte ölçmek, ardından yanal hareket, rüzgâr ve yönelim kontrolünü sınamak gerekir.

[Uçuş verisi](../sim/flight.csv) · [Kareler](../sim/flight.json) · [Kod](../src/sortie.py) · [D23 taraması](../sim/r2sortie.csv)
