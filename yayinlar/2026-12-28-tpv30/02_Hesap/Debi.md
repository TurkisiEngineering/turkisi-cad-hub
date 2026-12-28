# MİHENK 30 · E01 | Vida ve kafa çalışma noktası · Rev B

**Ön hesap sonucu** — 7,00 kg/sa için tahmin 75,9 dev/dk, elek öncesinde 69,3 bar(g). Bu değerler kabul ölçümü veya CFD sonucu değildir. Tahrik özgül enerji kıyası 0,25 kWh/kg ile 1,75 kW ve bu devirde 220,3 Nm verir. 250 Nm sınırı aynı devirde 1,99 kW veya 0,284 kWh/kg’a karşılık gelir. Gerçek iş gereksinimi ve kalkış torku bilinmiyor. Yalnız kafa basınç işi pQ ≈16 W ile motor boyutlandırılamaz.

## Veri ve gerekçe

[R01](../01_Arastirma/R01.md) ve [R02](../01_Arastirma/R02.md) üzerinden profil tipi Santoprene 121-67W175 seçildi. Soğuk yoğunluk 970 kg/m³, eriyik için 840 kg/m³ kabul. Eriyik hedefi 190 °C, kovan komutları 175/180/190 °C, kafa ve kalıp 195 °C. Tek sıcaklıklı akış modeli bu komutların oluşturduğu gerçek dağılımı çözmez.

Tek ağızlı sağ helis, hatve 30 mm ve eksenel tepe eni 3 mm. 6/8/14 tur ile 180 mm besleme, 240 mm doğrusal geçiş ve 420 mm ölçüm. Ø29,92 tepe ile Ø20,92 / Ø26,52 kökler çelik üzerinde 4,50 / 1,70 mm derinlik ve 2,647 derinlik oranı sağlar. Ø30 delikle radyal boşluk δ=0,040 mm, akış derinlikleri 4,54 / 1,74 mm ve oran 2,609. Kök kavisleri ihmal edildiğinde bir turdaki hacim oranı yaklaşık 2,347 olur. Referans kılavuzdaki sıkıştırma oranı kıyası derinlik esaslıdır. R1,25 dip ve sade kanal ilk prototipte temizliği kolaylaştırır. Rev B'de kök çapının artışı çekirdeğin dayanımını iyileştirir ve granül taşıma hacmini azaltır. Ölçüm bölgesi aynı kaldığından debi modelindeki devir değişmez. İlk denemede boğazın doluluk, kayma ve köprüleşme davranışını ayrıca kontrol edin. Erimemiş granül veya karışım yetersizliği sürerse önce besleme ve ısıl koşulları ayırıp bariyer vidayı karşılaştırın.

## Yük ve vida denklemleri

[R08](../01_Arastirma/R08.md) katsayıları **farklı ve daha sert 101-80 ECO-R** sınıfının 204 °C görünür viskozitesinden gelir. 121-67W175 için bu parametreler ölçülmedi. Belirsizlik taramasının orta noktası olarak 190 °C’de aynı Kapp=18 555 Pa·sⁿ ve n=0,248 kabul edildi. Bu sıcaklığa aktarım bir malzeme yasası değildir. Diğer sıcaklık senaryolarında Kapp(T)/Kapp(190)=exp[−0,025(T−190)] duyarlılık varsayımı kullanıldı. Kanalın 65 ve plakanın 24 s⁻¹ değerleri kaynak noktaları 200–1200 s⁻¹ dışında kalır.

1. 7/(3600·840)=2,3148×10⁻⁶ m³/s. [R13](../01_Arastirma/R13.md) kapiler yaklaşımıyla m paralel delik için γapp=32Q/(πmd³), Δp=4L Kapp γappⁿ/d. Ø3 × 36 mm kalıp 873 s⁻¹ ve 47,76 bar, 37 × Ø3 mm, **12 mm** plaka 23,6 s⁻¹ ve 6,50 bar. Eş akışlı delik ve tam gelişmiş akış varsayımı. Plakanın kısa giriş kayıpları belirsiz. Temiz elek, giriş, koni ve diğer geçişler için toplam ek 15·(Q/Qref)ⁿ bar ilk kabul. Qref=2,3148 cm³/s. Çıkış hızı 327,5 mm/s, şişme ve çekim hariç. Son ürünün çapı ölçülecek.
2. [R09](../01_Arastirma/R09.md) düz kanal modelinde SI birimleriyle φ=atan(P/πD)=17,66°, w=(P−b)cosφ=25,728 mm, Z=Lm/sinφ=1,3847 m. h=1,74 mm. U=πDN cosφ, N dev/s. γ=U/h=65,27 s⁻¹. Rabinowitsch dönüşümüyle K=Kapp/[(3n+1)/(4n)]ⁿ, η=Kγⁿ⁻¹=696,7 Pa·s. Bu sekant viskozite ile doğrusal süperpozisyon yaklaşık bir modeldir.
3. Yan duvar için [R09](../01_Arastirma/R09.md) serilerinin 4 000 tek terimi Fd=0,963293 ve Fp=0,957376 verir. Qvida=Fd whU(1−δ/h)/2 − Fp wh³ Δp/(12ηZ). Ölçüm girişi sıfır manometrik kabulüyle Δp=kafa basıncı. Sürükleme 2,39246 ve basınç geri akışı 0,07764 cm³/s. İkiye bölmeyle Qvida=Q sağlandı. Doluluk, erime kapasitesi, duvar kayması ve katı taşıma ayrıca sınanmalıdır.
4. δ etkisi sürükleme teriminde yer alır. Kanat üzerinden basınç kaçağı ayrıca mertebe kontrolüdür. πDN/δ≈2 980 s⁻¹, ηδ=K(πDN/δ)ⁿ⁻¹. Bir turdaki yaklaşık farkı Δp/14, aralık genişliğini πD/cosφ ve yolunu b cosφ alarak Qδ≈πDδ³(Δp/14)/(12ηδ b cos²φ)=0,00232 cm³/s. Seri turların debileri toplanmaz. Bu terim de çıkarılırsa hız tahmini 75,95 dev/dk olur. Sıcak deformasyon veya eksantriklik bu aralık tahminini geçersiz kılabilir.

## Duyarlılık

| Senaryo | 7 kg/sa için dev/dk | 7 kg/sa için bar | 76 dev/dk ile kg/sa |
|---|---:|---:|---:|
| Referans | 75,87 | 69,3 | 7,012 |
| 180 °C | 75,75 | 84,7 | 7,023 |
| 200 °C | 76,03 | 57,3 | 6,997 |
| 780 kg/m³ | 81,71 | 70,6 | 6,511 |
| 900 kg/m³ | 70,82 | 68,1 | 7,512 |
| Ø3,5 mm alternatif | 75,47 | 58,0 | 7,050 |
| Kapp ×0,5 | 76,42 | 42,1 | 6,961 |
| Kapp ×2 | 75,60 | 123,5 | 7,037 |
| Sadece kanal η ×0,5 | 78,46 | 69,3 | 6,780 |
| Sürükleme ×0,90 | 84,54 | 69,3 | 6,293 |
| Sürükleme ×0,80 | 95,42 | 69,3 | 5,575 |
| Birleşik düşük debi | 99,68 | 90,9 | 5,337 |

Birleşik durum 780 kg/m³, sürükleme ×0,85, kanal viskozitesi ×0,70 ve ek kayıp 35 bar. **1440/15,3=94,1 dev/dk nominal sınırı** iki son senaryoda yetersiz. Düşük Kapp ile basınç kılavuzdaki 50 bar altına, iki katıyla proje durdurma eşiği 115 bar üstüne gider. Bu satırlar işletme talimatı değildir. Aynı katsayı hem kanalı hem kalıbı etkilediğinden modelde debi viskoziteye az duyarlıdır. Gerçekte iki bölgenin kesme ve sıcaklık geçmişleri farklıdır. Sabit geometride 60/70/80/90 dev/dk ile hesaplanan 5,54/6,46/7,38/8,30 kg/sa deneyde karşılaştırılabilir.

## Malzeme envanteri

Eksen boyunca A(x)=π[D²−d(x)²−(b/P)(Dtepe²−d(x)²)]/4 integrali besleme, geçiş ve ölçümde sırasıyla 58,90 / 56,88 / 58,55 cm³ verir. Dip radyüsü ve uç bitişi ihmal edildi. Granül yığın yoğunluğu 550 kg/m³ kabul edildi, geçişte doğrusal olarak 840’a yükseltildi. Toplam vida envanteri 120,0 g, ortalama kalış 61,7 s. Uçtan çıkışa ilave **50 cm³ varsayım** ile +21,6 s, toplam 83,3 s. Gerçek CAD boşluğu ve doluluk ölçülünce her 1 cm³ fark için yaklaşık 0,432 s düzeltin. Bu ortalama, durgun bölgelerdeki en uzun ısıl maruziyeti temsil etmez. İzleyici renk darbesiyle çıkış zaman eğrisinde t10, t50 ve t90 ölçün.

## Tekrarlama

[debi.py](debi.py) standart Python ile çalışır, [Senaryolar.csv](Senaryolar.csv) dosyasını yeniden yazar. Birimler sütunlarda, ondalık ayırıcı nokta. Her senaryo sabit hedef debi ve sabit hız için iki kez çözülür. dp_mult ölçüm boyunca net basınç farkını, drag_mult sürüklemeyi, eta_mult yalnız vida viskozitesini çarpar. gap_um aşınma senaryosunda kök ve delik sabittir. İlk deneyde lot bazında pVT, yığın yoğunluğu, kapiler akış eğrisi, elek iki tarafı basıncı ve tartımlı hız taramasıyla modeli yeniden uyarlayın. Bağımsız doğrulama koşularını uyum verisinden ayrı tutun.
