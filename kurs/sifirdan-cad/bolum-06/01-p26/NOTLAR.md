# P26 İğne valf (panel montajlı, 90° dirsek, beş loblu topuz): notlar

## Güncel durum
- Yedi gövdenin yedisi de şartname konumunda kuruldu. Dört helisel dişin dördü de modellendi.
- Bütün gövdeler kabul tablosunu tutuyor: hacim, alan, ağırlık merkezi ve kutu. Yüz sayısı tutmuyor (şartnamede yalnız bilgi).
- Tek kesişim mil ile gövde arasında: 107,73 mm³. Bu kaynağın kendi durumu, şartname korunmasını istiyor.
- Topuz, mil ve set vidası birlikte dönen bir mafsala bağlı. Mil yükselmiyor, çünkü şartnamede mil dişi yok.

## Kabul tablosu karşılaştırması
Hacim ve ağırlık merkezi: STEP → OpenCascade, ince ağ (0,0005 mm). Alan ve kutu: aynı çekirdeğin yüzey ölçümü.

| Gövde | Hacim model / hedef (mm³) | Fark | Alan model / hedef (mm²) | Ağırlık merkezi farkı, en çok (in) | Yüz (model / kaynak) |
|---|---|---|---|---|---|
| P01 Valf gövdesi | 12404,41 / 12405,43 | −%0,008 | 5874,11 / 5874,60 | 0,0000 | 57 / 112 |
| P02 Kovan | 398,01 / 397,94 | +%0,017 | 1141,95 / 1141,98 | 0,0002 | 21 / 43 |
| P03 Salmastra somunu | 822,91 / 822,55 | +%0,044 | 1211,67 / 1211,68 | 0,0000 | 36 / 50 |
| P04 Mil | 1029,37 / 1029,39 | −%0,002 | 713,87 / 713,87 | 0,0000 | 3 / 4 |
| P05 Topuz | 9088,95 / 9089,03 | −%0,001 | 6538,11 / 6538,08 | 0,0000 | 224 / 255 |
| H1 Panel somunu | 259,75 / 259,71 | +%0,014 | 470,62 / 470,61 | 0,0000 | 32 / 41 |
| H2 Set vidası | 45,60 / 45,60 | −%0,002 | 84,59 / 84,59 | 0,0001 | 18 / 21 |
| Toplam | 24048,99 / 24049,65 | −%0,003 | 16034,92 / 16035,41 | 0,0000 | 391 / 526 |

Kutu ölçüleri bütün gövdelerde tablodaki dört haneyle aynı.

## Kararlar
1. **T4 diş konumu (şartnamede çelişki).** Formül `0.05292 + n·p` ilk listelenen dış düz için 0,21959 veriyor, şartname ise 0,22014 yazıyor. Listelenen bütün T4 konumları formülden yaklaşık 0,0006 in yukarıda. Kovanda ve panel somununda formül kullanıldı, ikisi birbirine oturuyor. Kabul tablosu hangisinin doğru olduğunu ayırt edemiyor.
2. **Gövde küresi R0,5253** (şartname R0,52538). Verilen değerde yan düzler tek noktada birbirine değiyor; bazı CAD programları bunu geçersiz katı sayabilir.
3. **Kovan iç dişinin kökü 0,00005 in daha derin.** Şartnameye göre alt duvar helis boyunca sıfır kalınlıkta. Bu pay yarığın temiz açılmasını sağlıyor.
4. **Renkler** görünüş için seçildi; topuzun rengi şartnamede yok.

## Ölçerken dikkat
- **Hacim yöntemi sonucu değiştiriyor.** OpenCascade'in ağ kullanmayan hacim hesabı (`BRepGProp`) helisel yüzlerde sapıyor: aynı dosyalarda P03 −%0,49, P02 −%0,30, P01 +%0,13 çıkıyor. İnce ağla en büyük fark %0,044.
- **Kovan ile panel somunu:** aynı çekirdeğin kesişim işlemi 2,15 mm³ gösteriyor. İki diş aynı yüzeyleri paylaştığı için bu bir hesap hatası. 200 000 noktalı örneklemede ortak derinlik en fazla 0,003 mm (ağ hassasiyeti), 3D Builds'in kesin denetimi de kesişim bulmuyor.

## Üretmek isteyene
- Dişlerde boşluk yok; dosyadan birebir işlenen parçalar sıkışır. Standart kılavuz ve pafta gerekir: 1/4-18 NPT, 7/16-20 UNF, 9/16-18 UNF (ölçülerden eşleştirildi, şartnamede adları yok).
- Mil gövdenin içine giriyor ve alt ucundaki kapalı boşluk işlenemez.
- Set vidası ve deliği düz; dişsiz haliyle tutmaz.

## Açık kalanlar
- T4'ün doğru konumu.
- Akış yolu, yuva, iğne ucu ve salmastra kaynakta yok.
- Ligin değerlendirme kodu (`olc.py`) çalıştırılmadı.
