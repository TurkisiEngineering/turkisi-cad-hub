# D23 · R2 kısa uçuş deneyi

**Ana araçta kalkış kilidi sürüyor.** 72 koşulun 12’si yalnızca sayısal ön elemeden geçti. Tam rota hiçbirinde enerji bütçesine sığmadı. 18,5 g/m³ yoğunlukta hafif palalarla, önce bağlı ve ardından emniyet ağı içinde kısa bir tur sınanabilir.

## Kütle ve model

[D17](review_mass.md) hafifletme önerisindeki 2,143 kg’a [D19](pitch.md) rotor kafasının 99,16 g katı zarf eşdeğeri eklendi. Çıkan 2,24216 kg bir duyarlılık girdisidir. Eski kafa sökümü, servoların gerçek ağırlığı ve kablo donanımı tartılmayı bekliyor. [D11](budgets.md) nominal pala takımına dönünce 87 g eklenerek 2,32916 kg elde ediliyor. İki rotorun pala ataletleri sırasıyla 0,0260 ve 0,0379 kg·m². Göbek ve servo yükleri dışarıda.

[D12](flight_R11.md) katsayılarıyla 2.600 dev/dak, ±3° kolektif, 530 W tepe, 5,14 Wh kullanılabilir sorti enerjisi, %25 ek dönüş payı ve en az %20 askı itki fazlası uygulandı. Aynı 4,2 m irtifaya çıkış, duruş, iniş ve dört saniyelik rotor duruşu korundu. Kısa turda 30 saniyelik yatay kısım 10 saniyeye, yatay boyutlar dokuzda bire indirildi. Böylece yatay ivme korunuyor. En uzak yanal nokta 1,33 m. İvmelenme süreleri 8–16 saniye arasında birer saniye aralıkla tarandı.

| Pala | Yoğunluk | Askı payı | En yüksek kuvvette pay | Kısa turda uygun rampa |
|---|---|---|---|---|
|189 g|16 g/m³|%18,05|%7,11|Yok|
|276 g|16 g/m³|%13,64|%3,11|Yok|
|189 g|18,5 g/m³|%36,49|%23,85|8–16 s|
|276 g|18,5 g/m³|%31,40|%19,22|12–14 s|

**Deneme adayı.** Hafif pala, 18,5 g/m³ ve 8 s rampa ile toplam 42 s, tepe 522 W, tüketim 3,604 Wh ve dönüş payıyla 4,505 Wh bulundu. Aynı koşulda tam rota 5,513 Wh, payla 6,892 Wh istiyor. Kısa turda 8 W tepe boşluğu dar olduğu için daha uzun rampalar ayrıca sınanmalı. %20 marjın manevra sırasında da korunması istenirse ağır palalı seçenekler elenir. Kuvvet payı durağan +3° itkisinin ilgili yüke oranından hesaplandı. Siklik hareket, kumanda gecikmesi, düşük sıcaklıkta gerilim çökmesi, rüzgâr ve gerçek göbek ataleti doğrulanmadan serbest uçuş önerilmiyor.

[Sayısal sonuçlar](../sim/r2sortie.csv) · [Bağımsız hesap](../src/r2sortie.py)
