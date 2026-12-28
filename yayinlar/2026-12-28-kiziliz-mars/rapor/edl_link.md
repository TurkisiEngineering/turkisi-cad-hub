# D22 · Paraşütten motorlu inişe devir

**Karar.** 20 m kanopiyi tasarım karşılaştırmasında tutun. [Giriş modelinin](entry.md) 1.400 m’de verdiği hızları [motorlu iniş hesabına](descent_R11.md) aktardığımızda düşey itki talebi 12 koşulun tümünde 400–3.000 N referans aralığı içinde kaldı. Yatay hızın sıfırlanması ve hedef alanın içinde kalınması ayrıca gösterilmeli. Özellikle düşük yoğunlukta yalnız düşey hıza bakarak kanopi seçmek yanıltır.

## Birleşik kütle ve hız

[Nominal donanım tahmini](budgets.md) ile araç 831,41 kg, kuru iniş kademesi 590,37 kg ve başlangıç yakıtı 340 kg. Arka askı payı 0,483. Aşağıdaki süreler motorlu iniş başlangıcından ölçülür. İlk satır 80 m/s varsayımı ile aynı kütleleri karşılaştırmak içindir. Filmdeki tahsis kütleleri ve zaman çizelgesi ayrı bir gösterim senaryosudur.

| Yüzey ρ (g/m³) | Çap (m) | Düşey / yatay (m/s) | Temas / kesme (s) | Tek motor (N) | Temasta kalan (kg) | 300 m’de kalan (kg) | Yatay pay sonrası (kg) |
|---|---|---|---|---|---|---|---|
| Referans | — | 80,00 / 0,00 | 51,74 / 52,34 | 676–1.754 | 114,99 | 86,06 | 86,06 |
| 12,0 | 20 | 93,65 / 31,59 | 46,80 / 47,39 | 680–1.757 | 118,64 | 89,57 | 61,59 |
| 12,0 | 24 | 82,37 / 14,49 | 50,77 / 51,36 | 677–1.755 | 115,98 | 87,01 | 74,18 |
| 14,5 | 20 | 90,85 / 11,90 | 47,69 / 48,29 | 680–1.757 | 118,21 | 89,15 | 78,62 |
| 16,0 | 20 | 87,43 / 6,69 | 48,86 / 49,45 | 679–1.756 | 117,52 | 88,49 | 82,57 |
| 16,0 | 22,00 | 80,00 / 3,43 | 51,74 / 52,34 | 676–1.754 | 114,99 | 86,06 | 83,03 |
| 16,0 | 24 | 73,61 / 1,66 | 54,68 / 55,28 | 673–1.750 | 111,50 | 82,72 | 81,25 |
| 18,5 | 20 | 81,64 / 2,57 | 51,06 / 51,66 | 677–1.754 | 115,66 | 86,71 | 84,44 |

Yüksek düşey hızda D02 aynı mesafeye daha kısa, daha sert bir frenleme profili sığdırır. Yerçekimine karşı harcanan itki süresi kısalınca bazı hızlı örneklerde yakıt sarfı da düşer. Bu etki sabit frenleme profiline bağlıdır. Askı açılışı her seferinde aynı hız ve yükseklikte başlatıldığından arka hattın 1.941 N tepe yükü değişmedi. Yatay manevra sırasında oluşabilecek ek halat yükleri bu hesapta yoktur.

## Yatay hareket için ek bütçe

1.761,78 kg başlangıç kütlesi ve 6,69 m/s yatay hız için yaklaşık impuls m|u| = 11,79 kN·s, giderilecek kinetik enerji mu²/2 = 39,42 kJ. D02’deki 210 s özgül itki ve 15° motor eğimiyle yatay hız için ayrıca m|u|/(9,80665 × 210 × cos 15°) kadar yakıt ayırmak 5,92 kg verir. 12 g/m³ ve 20 m kanopide bu karşılık 27,98 kg’a çıkar. Kinetik enerji, yakıtın kimyasal enerjisini veya batarya tüketimini ifade etmez.

Son sütun birinci mertebeden bütçe taramasıdır. Yatay ve düşey itkiyi birlikte vektörlemenin faydası, motorların diferansiyel kısılması, gövde dönüşleri, rüzgâr, ayrılma sapması, kaçınma ve asgari rezerv dışarıda kaldı. Sonuç ne üst sınır ne de güvenli rezerv garantisidir. 24 m çap için özellikle seyrek atmosferdeki ek yatay pay avantajını, açılma şoku ve kanopi kütlesiyle birlikte deneyde karşılaştırın. Dünya testlerinde 9,80665 m/s² ile Mars’ın 3,71 m/s² yerçekimi ve farklı atmosfer birlikte ölçeklenmelidir.

[Yeniden çalıştırma kodu](../src/edl_link.py) · [13 koşulun tam tablosu](../sim/edl_link.csv) · [Bağımsız kütle incelemesi](review_mass.md)
