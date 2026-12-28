# E11 · Statik montaj incelemesi

**Kapsam Rev B ve üç geometrik düzeltmedir.** Bu rapor 308 kayıtlı parça ile kayar yatak ayağı, dış şerit ve dokuz rezistans klemensindeki düzeltmeleri ele alır. Rev C'deki ayrı fan modülü, hava klapeleri ve servo tahrikleri için yeni bir montaj taraması gerekir. Tablolar Rev C uygunluğu göstermez.

## Revizyon sonrası sonuç

492 aday çiftin 488 adedinde, en son kontrol edilen geometrilerde 0,001 mm³ üzerinde örtüşme saptanmadı. Dört bağlantıda M12 diş temsili kaynaklı örtüşme duruyor. Her birinde 16 mm kavrama boyunca Ø12 dış zarf ile Ø10,2 ön delik kesişimi π × (6² − 5,1²) × 16 = 502,1522 mm³. Bu eşleşme dişin varlığını, gerçek kavrama boyunu veya sıcak dayanımı doğrulamaz. Diş ve alın ölçüleri mastar ile kontrol edilmeli.

İlk taramadaki 15 kaydın 11'i yeniden incelendi. B02 kızak ayağı ve H06 tahliye kabı arasında 4 mm açıklık elde edildi. MP02 ile MP03 yüzeyleri temas ediyor. Dokuz rezistansın güç çıkış zarfları dairesel gövdeye uyarlandı. Bu 11 çiftte güncel kaynak katılarından ortak hacim hesaplandı. [Değişiklik kontrolü](Revizyon.md) ile [nihai çift cetveli](Carpisma_sonuc.csv) birlikte okunmalıdır. Önceki taramaya göre sadece malzeme çıkaran bu değişiklikler ilk taramadaki diğer çiftlerde yeni çakışma oluşturmaz.

Bu çalışma sabit modelin geometrik incelemesidir. Sapmalar, sıcaklık ve hareket kaynaklı risklerle birlikte SolidCraft’a aktarımın geometrik doğruluğu ayrıca doğrulanmalıdır. 455 doğrudan katı karşılaştırması ve 37 vida zarfı karşılaştırması yapıldı. Yeniden üretmek için aynı klasörde carpisma.py, vida_zarf.py, revizyon.py ve sonuc.py sırasını izleyin. Yeni geometriyle ilk tarama sonuçları değişebilir.

## İlk tarama

03_CAD içindeki konumlandırılmış kayıtlar ve 04_STEP/Parca altındaki katılar kullanıldı. Birimler mm. Çizim konumunda ve nominal oda sıcaklığı ölçülerinde hesaplanmıştır.

* 308 parça ve 47.278 olası ikili. Her eksende 0,0001 mm üzerinde ortak sınırlayıcı kutusu olan 492 aday bulundu.
* CadQuery ve OCCT ile 455 çiftte ortak katı hacmi hesaplandı. Bunların 267 adedi farklı CAD grupları arasındadır. 0 işlem hatası. 15 sonuç 0,001 mm³ rapor eşiğini aştı. Eşik yalnız hesap gürültüsü filtresidir.
* [Aday çiftler](Carpisma.csv) ve [denetim betiği](carpisma.py) bağımsız kontrolü tekrarlar. Temas eden yüzeyler hacim çakışması sayılmaz. Montaj sırası, kablolar, toleranslar, basınç, sıcaklık ve kesintisiz hareket bu taramada sınanmadı.

## Vida arayüzü

Vida içeren 37 çift, [dönme zarfı denetiminde](Vida_zarflari.md) ayrıca sınandı. Eksenle eş merkezli STEP silindir yarıçapları S01 için [2.1, 14.95, 14.96], B01 için [15.0, 32.0, 35.0, 65.0]. Ölçülen yarıçap farkı 0,0400 mm. Kovan Ø30,000…30,010 ve tepe Ø29,920 ±0,005 için minimum soğuk radyal açıklık 0,0375 mm, en büyük 0,0475 mm. Bu değerden eş eksenlilik hatası, geometrik sapma, yatak salınımı, dönme sırasında eğilme ve farklı genleşme etkileri düşülmelidir. +40 K vida sıcaklık farkı 12,7 µm/(m·K) ile yaklaşık 0,0076 mm kaybettirir. Boşluk, temas olmayacağını kanıtlamaz.

D16 altıgen yuvanın AF24,05, S01 kuyruğunun AF24 ve her iki parçada başlangıcın X−100 olması nominal olarak yanlarda 0,025 mm ve dipte sıfır mesafe verir. Uçta X−45'te vida omzu ve mil yüzü de çakışan düzlemlerdir. İki eş zamanlı eksenel dayanak öngörülmemeli. Tolerans zincirine göre biri serbest bırakılmalı, öncelikli dayanak için yüzey basıncı ve ön yük doğrulanmalıdır. Bu kıyas modellerin üretim betiklerine dayanır. 

## İlk taramada eşik üstü ortak hacimler

| A | B | Ortak katı mm³ | Parçalar |
|---|---|---:|---|
| MP02 | MP03 | 180789.7694 | Kapı çerçevesi ve Anodize omuz şeridi |
| B02 | H06 | 1646.4030 | Kayar yatak ve Açık tahliye kabı |
| B01 | HB2 | 502.1522 | Monoblok kovan ve ISO 4762 M12×80 |
| B01 | HB3 | 502.1522 | Monoblok kovan ve ISO 4762 M12×80 |
| B01 | HB4 | 502.1522 | Monoblok kovan ve ISO 4762 M12×80 |
| B01 | HB1 | 502.1522 | Monoblok kovan ve ISO 4762 M12×80 |
| Z2_R3 | Z2_E3 | 137.9082 | Z2 · 4040.81 · 300 W ve Z2 · PE ve güç çıkışı |
| Z3_R1 | Z3_E1 | 137.9082 | Z3 · 4040.81 · 300 W ve Z3 · PE ve güç çıkışı |
| Z3_R2 | Z3_E2 | 137.9082 | Z3 · 4040.81 · 300 W ve Z3 · PE ve güç çıkışı |
| Z3_R3 | Z3_E3 | 137.9082 | Z3 · 4040.81 · 300 W ve Z3 · PE ve güç çıkışı |
| Z1_R3 | Z1_E3 | 137.9082 | Z1 · 4040.81 · 300 W ve Z1 · PE ve güç çıkışı |
| Z2_R1 | Z2_E1 | 137.9082 | Z2 · 4040.81 · 300 W ve Z2 · PE ve güç çıkışı |
| Z2_R2 | Z2_E2 | 137.9082 | Z2 · 4040.81 · 300 W ve Z2 · PE ve güç çıkışı |
| Z1_R2 | Z1_E2 | 137.9082 | Z1 · 4040.81 · 300 W ve Z1 · PE ve güç çıkışı |
| Z1_R1 | Z1_E1 | 137.9082 | Z1 · 4040.81 · 300 W ve Z1 · PE ve güç çıkışı |
