# CAD kumandası · yayın çözümü

[AJAN.txt](../AJAN.txt) görevinin SolidCraft ile yapılmış ikinci bir çözümü. [Örnek çözümden](../ornek-cozum/) bağımsız tasarlandı.

[Tam montaj (STEP)](Kumanda.step) · [Düzenlenebilir model (SolidCraft)](Kumanda.sc) · [Yalnız yerleşim (STEP)](Yerlesim.step) · [Parça listesi](Parca-listesi.csv) · [Fiş ve kablo zarfları](zarflar/)

Dış ölçü **98 × 57 × 32 mm** (sınır 100 × 58 × 34). Kaynak STEP'ler kesilmedi, ölçeklenmedi. **Üretim, elektronik bağlantı ve yazılım denenmedi.**

![Genel görünüş](gorsel/genel.png)

## Kaynak parçalardan ölçülenler

| Parça | Kendi orijininde ölçü | Montajdaki yeri |
|---|---|---|
| QT Py RP2040 | Orijin kartın sol ön alt köşesinde. 17,78 × 21,757 × 5,87 mm, 72 katı. Kart altı devreler −1,1 mm'ye iner. USB-C +Y'ye bakar | Öteleme (−23,89 / 5,83 / 5) |
| 5880 enkoder | Orijin kart köşesinde. 25,4 × 25,4 × 25,93 mm, 46 katı. **Mil −Z'ye bakar.** Mil Ø6, D yüzü eksenden 1,5 mm | X çevresinde 180° döndü, mil yukarı bakıyor. Sonra öteleme (17,3 / 13,7 / 8). Eksen (30 / 1) |
| Cherry MX (3 adet) | Orijin gövde ekseninde (0,007 mm kaçık, yerleşimde düzeltildi). 15,6 × 15,6 × 18,6 mm, 7 katı. Plaka omzu Z = 5,04 | X = −34,05 / −15 / 4,05, Y = −14, omuz Z = 15. Adım 19,05 |

Üç kaynak dosyanın birimi mm. Koordinatlar [GOREV.md](../GOREV.md) tablosundaki değerler. Tasarım sırasında `referans.step` ve `ornek-cozum` açılmadı. İş bitince yerleşim `referans.step` ile karşılaştırıldı: 139 katının sınır kutusu farkı 0 mm.

## Tasarım kararları

- **USB-C:** Pencere soket kadar değil, fişin plastik gövdesi kadar açıldı (13,4 × 7,6 mm). Üstü açık yuva, kartın dik inmesini sağlar; kalan boşluğu üst plakanın dili kapatır.
- **QT Py:** Montaj deliği yok. Kart iki yan kenardan 1,2 mm'lik kızağa oturur, köşelerden tutulur, üst plakanın iki pabucu yukarı çıkmasını önler.
- **Enkoder kartı:** 4 direk ve 4 M2 × 6. Boyun somunu kullanılmadı, böylece üst plaka enkoderi sökmeden çıkar.
- **STEMMA kablosu:** Enkoderin sol alt soketinden çıkar, iki kılavuzun arasından geçip QT Py'nin ön soketine girer. Yol 40,2 mm; 50 mm kabloda yaklaşık 10 mm pay kalır.
- **Tuş kabloları:** 6 kablo modellenmedi, yolları ve çakışmaları denetlenmedi. Üst plaka açılabilsin diye pay bırak.
- **Kart düğmeleri:** Plakadaki iki Ø2,5 delikten iğneyle basılır.

![Arka yüz, USB-C penceresi ve plaka dili](gorsel/arka-usb.png)
![X = −15 kesiti](gorsel/kesit-x-15.png)
![Y = 1 kesiti](gorsel/kesit-y-1.png)
![Kablo rotası](gorsel/kesit-z-kablo.png)

## Denetim sonuçları

| Denetim | Sonuç |
|---|---|
| `Kumanda.step` yeniden açıldı (OpenCascade) | 158 katı, hepsi kapalı ve geçerli |
| USB-C fiş yolu | Çakışma yok, en az boşluk 0,525 mm |
| Tuş başlığı, 0–4 mm basma (3 tuş) | Başlık çevresiyle çakışmıyor. 4 mm'de anahtar gövdesine en az 0,27 mm |
| Tuş başlığı, 4,4 mm basma | Başlık anahtar gövdesine değer, içine girmez |
| Kadran tam tur, 15° adımla | Çakışma yok, en az 1,0 mm |
| Kadran 0,8 mm basılı, tam tur | Çakışma yok, plakaya en az 0,2 mm; dişli boyuna 0,4 mm |
| Üst plaka, QT Py ve enkoder kartının dikey sökülmesi | Çakışma yok (0–20 mm) |
| STEMMA kablo zarfı Ø3 | Çakışma yok |

**Tasarlanmış kesişimler (15 çift):** 8 vida ve 1 setskurun dişleri (dişler modellenmedi), 3 anahtarın plakadaki geçmesi (anahtar başına 2 çift ve 0,35 mm³, üçünde toplam 1,04 mm³; kaynak modelde gövde 14,1 mm, kesim 14,05 mm).

Kaynak modellerin kendi içinde de 16 çift kesişiyor: Cherry MX 9, enkoder 6, QT Py 1. **Cherry modelinin iç geometrisi tam stroka uymuyor:** sap ve kızak 4 mm inince anahtarın kendi gövdesiyle yaklaşık 15 mm³ kesişiyor. Kadran 0,8 mm basılınca mil omzu da enkoderin kendi boynuna 0,2 mm giriyor. Bunlar kasadan kaynaklanmıyor; özgün modellere dokunulmadı.

SolidCraft, dışa aktarılan STEP'i yeniden okurken QT Py üzerindeki iki minik düğmeyi "açık katı" sayıyor. OpenCascade aynı katıları kapalı ve geçerli buluyor.

## Verilerin kaynağı

| Değer | Kaynak |
|---|---|
| Tuş stroku 4 mm | [Cherry MX2A Red belgesi](https://cdn.sparkfun.com/assets/a/9/b/6/2/MX2A_RED-Datasheet-EN_US.pdf) |
| Kesim 14 mm, plaka 1,5 ± 0,1 mm | [Cherry MX Series belgesi](https://cdn.sparkfun.com/datasheets/Components/Switches/MX%20Series.pdf), s. 10-4 (0,551 ± 0,002 inç ve 0,06 ± 0,004 inç) |
| Kadran basma yolu 0,5 ± 0,3 mm | [Bourns PEC11R belgesi](https://www.farnell.com/datasheets/3449647.pdf) |
| Fiş gövdesi 12,35 × 6,5 mm | **Varsayım.** Belgeyle doğrulanamadı |
| Takılı fiş gövdesi soketten 0,5 mm önde durur | **Varsayım** |
| Kablo Ø3 mm, en küçük büküm yarıçapı 6 mm, boy 50 mm | **Varsayım** |

## Seçilen boşluklar

Kart yuvası 0,2 mm/kenar · pabuçlar 0,2 mm · artı yuva 0,05 mm/kenar · D mil 0,05 mm · enkoder boynu 0,6 mm/kenar (delik Ø8, modelde boyun Ø6,8) · M2 kılavuz delik Ø1,7 · M3 setskur kılavuz delik Ø2,5. Bunlar baskı denemesi yapılmadan seçildi; ilk baskıda önce artı yuvayı ve D mili sına.

**İnce yerler:** Alt köşelerde vida başı yuvası ile taban pahı arası 0,63 mm, tuş başlığının artı göbeği 0,63 mm, üst plakadaki pilot deliklerin tavanı 0,8 mm. Plakada M2 × 10'dan uzun vida kullanma, üst yüzü deler.

## Montaj sırası

1. STEMMA kablosunu enkoderin sol alt soketine tak. Kartı direklere oturtup 4 M2 × 6 ile sık.
2. Kabloyu iki kılavuzun arasından geçir.
3. Anahtarları üst plakaya yukarıdan geçir. Tuş kablolarını anahtarlara ve QT Py'nin üst yüzüne lehimle. **Kartın alt yüzünde ve yan kenarlarında tel ucu ya da lehim çıkıntısı bırakma:** delikler kızağın üstüne geliyor, kart düz oturmazsa üst plaka kapanmaz.
4. QT Py'yi yuvasına dik indir, STEMMA kablosunu ön soketine tak.
5. Üst plakayı milin üzerinden indir, alttan 4 M2 × 10 ile sık.
6. Kadranı tak, setskuru D yüzüne sık. Tuş başlıklarını ve ayakları tak.

![Patlatılmış görünüm](gorsel/patlatilmis.png)

## Yeniden üretim

`Kumanda.sc` SolidCraft'ta düzenlenebilir. Ana ölçüler parametrelere bağlı, ama özgün bileşenler ve üst plakanın merkezleme dilleri sabit konumda. `tus_*`, `kart_*` veya `enk_*` değişirse ilgili bileşeni, `kasa_x`, `kasa_y` veya `duvar` değişirse merkezleme dillerini de elle taşı. Program bu durumda hata vermez; her değişiklikten sonra kesişim denetimini yinele.

Windows, SolidCraft ve Python gerekir. Betikle kurmak için:

```powershell
python .\betik\kur.py ..\kaynak .\cikti
```

Denetimler için aşağıdaki komutları kullan. `occ_denet.py`, `cadquery-ocp` paketini ister.

```powershell
python .\betik\hareket.py .\Kumanda.sc usb        # kadran, kadran-basili, montaj, kablo, aralik
python .\betik\occ_denet.py ozet .\Kumanda.step
python .\betik\occ_denet.py tus .\Kumanda.step 0  # 0, 1 veya 2
python .\betik\occ_denet.py kadran .\Kumanda.step
```

## Kaynak ve lisans

Montaj, Adafruit (MIT) ve KiSwitch (MIT veya CC BY-SA 4.0) modellerini değiştirilmeden içerir. Sürümler ve lisans metinleri: [KAYNAKLAR.md](../KAYNAKLAR.md) · [kaynak klasörü](../kaynak/).
