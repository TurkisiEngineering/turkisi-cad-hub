# D26 · İki eksenli devir hesabı

**Sonuç.** 20 m kanopi ve 16 g/m³ yüzey yoğunluğu için 1.400 m irtifadaki düşey 87.433 m/s ve yatay 6.690 m/s hızlarını aynı itki vektörü ile frenledik. 831,41 kg araç, 590,37 kg kuru kademe, 340 kg ilk yakıt ve 0,483 arka yük payı kullanıldı. Kütleler modül tahminidir. D20 atmosfer kabulü iniş gününe aittir. Hava aracının 18,5 g/m³ koşulu için ayrı bir uçuş penceresi aranır.

![Fren, itki ve yakıt](../gorsel/terminal.png)

## Model ve sonuçlar

Motorlu fazın ilk 20 saniyesinde yatay hız, başlangıç değerinden sıfıra beşinci derece yumuşak bir geçişle azalır. Konum bu hızın tümlevi, ivme türevidir. Başlangıç ötelemesi -66.898 m, tepe fren ivmesi 0.627 m/s² ve en büyük eğim -5.531° oldu. Düşey yavaşlama 18,6 m irtifada sonlanır. İlk evrede birleşik kütle ile yatay kuvvet M·aₓ, düşey kuvvet M·(3,71+a_z) hesaplanır. Eğim bu iki bileşenin açısıdır. Motor başı itki bileşke kuvvetin etkin motor sayısına ve 15° sabit dış açının kosinüsüne bölünmesinden gelir. 210 s özgül itki ve 9,80665 m/s² Dünya referansı ile anlık yakıt akışı bulunur.

| Olay veya büyüklük | Sayısal sonuç |
|---|---:|
| Askı açılışı ve sonu | 31.330 / 37.330 s |
| Temas ve kesme | 48.859 / 49.450 s |
| Etkin motor başına itki | 678.7 – 1756.0 N |
| Arka hat tepe yükü | 1940.6 N |
| Temasta kalan yakıt | 117.327 kg |
| 300 m uzaklaşma sonunda kalan | 88.308 kg |
| Düşey çözümle karşılaştırılan ek sarf | 0.183 kg |

D22’deki ayrı yatay impuls karşılığı 5,92 kg idi. Burada düşey fren sürerken aynı anda küçük bir yatay bileşen istendiği için ek maliyet düşer. İki hesabın payları üst üste çıkarılmamalıdır. Düşük yoğunlukta 12 g/m³ için ilk yatay hız 31.59 m/s, eğim -23.28° ve son yakıt 85.85 kg bulundu. Bu durumda yatay hareket alanının ve yönelim yetkisinin yeterli olup olmadığı ayrıca sınanmalıdır.

## Sayısal denetim ve sınırlar

İlk itki aralığında yön ve kuvvet denklemleri her adımda kontrol edildi. 10 ms kayıtların yatay kuvvetinden tekrar tümlemede artık hız 4.16e-13 m/s, konum farkı 33.4 mm bulundu. 5 ms ile 10 ms çözümlerin toplam yakıt farkı 0.0171 kg. Yatay hız ve öteleme, askıdan önce sıfıra iner. Kesme için 100 Hz'de ilk geçerli damgadan itibaren en az 450 ms beklenir. İki yan teker yükleri ideal ve simetrik kabul edildi.

Bu bir ters dinamik senaryodur. Rüzgâr, kapalı çevrim hedefleme, ağırlık merkezi hareketi, motor geçiş süreleri, eğim momentleri, çalkantı, egzoz etkisi, engebe ve arıza durumlarıyla uçuşa uygunluk kanıtlanmadı. Sayısal 400–3.000 N bandı referans performanstır. Donanım ve kalıntı yakıt marjı deneyle belirlenmelidir.

CSV ve JSON içindeki dx, frenlemede rover ile kademenin ortak yatay konumudur. Uzaklaşma sırasında yalnızca kademenin konumu değişir. pitch, +Y etrafında derece olarak aynı kuralı izler. z açık teker referansının düşey ötelemesi, stage ise kademe referansının 2,15 m üzerinden düşey ötelemesidir. JSON olay zamanları tam çözümden gelir. Görsel kareler 25 Hz örnekli, son kayıt 300 m geçişine yuvarlanır.

[Ana seri](../sim/descent.csv) · [Kareler](../sim/descent.json) · [Kaynak](../src/terminal.py) · [D20](entry.md) · [D22](edl_link.md) · [D02](descent_R11.md)
