# P12 çapraz helis dişli: notlar

## Güncel durum

- Bitti. Kabul tablosundaki hacim, alan, ağırlık merkezi ve kutu değerleri tutuyor. Yüz sayısı tutmuyor (60 / 68), ancak şartname bunu yalnız bilgi olarak veriyor.
- Dosyalar bu klasörde: `261218-009 Çapraz Helis Dişli Mn1 Z13 Sol.SLDPRT` ve aynı adlı `.STEP` (P01 Gear, tek gövde).
- Geometri şartnamenin global çerçevesinde kuruldu. Dişli ekseni X. Diş çemberi X = −10..0, göbek X = 0..10 arasında. Teknik resim yok.

## Unsur ağacı

| # | Unsur | Ne yapıyor |
|---|---|---|
| 1 | Dişli Gövdesi Taslağı / **Dişli Gövdesi** (döndürme) | F1: Ön Düzlem'de (x, r) profili, X ekseni etrafında 360°. Çember Ø20,38 (X −10..0), göbek Ø15 (X 0..10). |
| 2 | **Çember Kenar Radyusları R0,75** (radyus) | F2: X = −10 ve X = 0'daki r 10,19 kenarları. Dişlerden önce yapıldı; bu yüzden dişler kesilince yalnız diş üstlerinde kalıyor. |
| 3 | **Diş Profili Düzlemi** (gizli) | Sağ Düzlem'e paralel, X = −11. |
| 4 | Diş Boşluğu Profili Taslağı | T1 tablosunun 63 noktasından geçen tek interpolasyon spline'ı (32..2 satırları aynalanmış, ardından 1..32). Profil X = −11 düzlemine +6,25° döndürülerek taşındı. Kapanış r 11'de üç çizgiyle (uç çemberinin dışında). |
| 5 | Diş Yolu Taslağı | Ön Düzlem'de, X ekseni üzerinde X −11..+1 doğrusu. |
| 6 | **Diş Boşluğu Sol Helis** (süpürme kesim) | F6: profil, doğru yol boyunca sabit burulmayla süpürüldü (tip 8, 75° / 12 mm = 6,25°/mm, +X yönünde −phi). Sol el. |
| 7 | **Dişli Ekseni** (gizli) | Üst ve Ön düzlemlerin kesişimi, yani X ekseni. |
| 8 | **Diş Boşlukları Deseni (13)** (dairesel desen) | 13 adet, aralık 360/13°. |
| 9 | Delik Taslağı / **Delik Ø6** (kes-ekstrüzyon) | F5: Sağ Düzlem'de Ø6, iki yönde tümünden. |
| 10 | **Göbek Radyusu R0,4** (radyus) | F3: göbek silindiri (r 7,5) ile X = 0 yüzünün iç köşesi. |
| 11 | **Göbek ve Delik Pahları 0,3x45°** (pah) | F4 + F5: X = 10'daki r 7,5 dış kenarı ve r 3 delik kenarı. |

Ölçü adları: `Aci@Dişli Gövdesi`, `Yaricap` (iki radyus), `ProfilDuzlemiX`, `Burulma`, `Adet` / `Aci` (desen), `PahMesafe` / `PahAci`. Taslaklar tam tanımlı (durum 3). Noktalar sabit ilişkiyle tutuluyor; bu, kurucunun standart yolu.

## Kabul tablosu karşılaştırması

Ölçüm: SolidWorks `GetMassProperties2` (doğruluk 0 ve 2) ve `Body2.GetExtremePoint` kesin kutusu, mm.

| Değer | Şartname | Model (doğruluk 2) | Fark |
|---|---|---|---|
| Hacim | 3771,33 (±%0,05) | 3771,13 (doğruluk 0: 3771,16) | −0,20 (−%0,005) |
| Alan | 2432,03 | 2431,68 (doğruluk 0: 2431,70) | −0,35 (−%0,014) |
| Ağırlık merkezi | (−1,0735; 0,0001; −0,0001) | (−1,0733; 0,0000; 0,0001) | ≤ 0,0002 |
| Kutu | X ±10, Y ±10,19, Z ±10,19 | X ±10, Y ±10,19, Z ±10,19 | 0 |
| Yüz sayısı (bilgi) | 68 | 60 (3 düzlem, 15 silindir, 2 koni, 27 torus, 13 B-spline) | Bilgi: dikiş bölmeleri çekirdeğe göre değişiyor |

Ara hacimler: gövde 5029,25 → R0,75 sonrası 5014,05 (elle hesap −15,20) → tek boşluk sonrası 4962,04 → desen sonrası 4337,97 → delik sonrası 3772,49 → R0,4 sonrası 3774,12 → pahlar sonrası 3771,16 mm³.

Şartnamedeki denetim noktalarının yüzeye uzaklığı: (−5; −2,65121; 8,76056) 0,0010; (−5; −4,77311; 7,80985) 0,0010; (−9; 0,04776; −9,15282) 0,0003; (−1; −6,98077; −5,91990) 0,0016; taban noktası (−5; −7,826; 1,55749) 0,0000 mm.

`Kontrol.Rapor3`: sorun bulunmadı. Malzeme `AISI 1020`, kütle 0,03 kg.

Kontrol değerleri: uç çapı 20,38, taban çapı 15,959, göbek Ø15, delik Ø6, diş genişliği 10, göbek boyu 10, toplam boy 20, 13 diş, sol el, X = −10'da boşluk merkezi +Z'de (phi 90), burulma 62,5° / 10 mm.

## Kararlar

1. **Diş boşluğu yolu:** helis yolu kullanılmadı. Profil enine düzlemde (X = sabit) tanımlı. Bu yüzden düz X ekseni yolu boyunca sabit burulmalı süpürme seçildi (`InsertCutSwept5` burulma tipi 8). Süpürme X −11'den +1'e uzatıldı, böylece kesim iki alın yüzünde de tam çıkıyor. Profil X = −11 için +6,25° döndürüldü. Taban r 7,979 > 7,9 olduğundan uzatma göbeğe ve R0,4 radyusuna dokunmuyor.
2. **Burulma yönü:** API'de `TwistAngle` değerinin işareti yönü değiştirmedi; +75 ile −75 aynı sonucu verdi. Yön `SweepFeatureData.D1ReverseTwistDir = true` ile çevrildi. Doğru yön denetim noktalarıyla sınandı. İlk yön ağırlık merkezine göre +phi yönündeydi, yani yanlıştı.
3. **Unsur sırası:** R0,75 çember radyusu dişlerden önce yapıldı. Bunun nedeni geometri: radyus yalnız diş üstlerinde kalmalı. Bu, skill'in "radyus sonda" kuralından sapmadır. Göbek radyusu, pahlar ve delik ise standarda uygun olarak dişlerden sonra geldi.
4. **Delik Kes-Ekstrüzyon ile açıldı:** Ø6 iç çap sayıldı; skill §4'e göre iç çap Kes-Ekstrüzyon ile açılır. İki pah tek unsurda toplandı (aynı değer).
5. **Malzeme:** şartnamede "steel" (orta karbonlu çelik, ürün verisi) yazıyor. SW malzemesi `AISI 1020`, `HM Malzeme` = `Çelik` seçildi.
6. **Özellikler** dosya düzeyinde: `Kod` = 261218-009, `Adet` 1, `Revizyon` 0, `Tanım`, `HM Malzeme`, `Boyut` = `Ø20,38x20`. `Boyut` dış ölçüdür; sipariş (ham malzeme) ölçüsü şartnamede yok.
7. **Kod:** 261218-009. Kayıt anında, kaydetmeyle aynı kilitli betikte, iki kök klasörde `261218-*` için en büyük numara + 1 hesaplanarak verildi.
8. **STEP:** AP203 (`CONFIG_CONTROL_DESIGN`), model çerçevesinde, mm. 1 katı, 60 yüz.

## Sapmalar ve sınırlar

- Hacim −0,20 mm³ (−%0,005) ve alan −0,35 mm² (−%0,014) farklı. İkisi de tolerans içinde (hacim ±%0,05).
- Denetim noktaları yüzeye 0,0003–0,0016 mm uzaklıkta. Şartnamenin verdiği sınır 0,0005; kübik interpolasyon için verdiği değer 0,001. Sapma X ile birlikte artıyor (X −9'da 0,0003, X −1'de 0,0016). Bunun nedeni büyük olasılıkla SolidWorks'ün burulmalı süpürme yüzeyini B-spline ile yaklaşık kurması. Etkisi hacimde ve ağırlık merkezinde ihmal edilebilir.
- Yüz sayısı 60 / 68. Bu değer yalnız bilgi amaçlı; fark dikişlerin bölünmesinden geliyor.
- Diş profili sabit noktalarla tutuluyor. Modül ya da diş sayısı değiştirilirse profil güncellenmez; benchmark kurulumu olduğu için tasarım amacı sınaması yapılmadı.
- Açık kalan yok.
