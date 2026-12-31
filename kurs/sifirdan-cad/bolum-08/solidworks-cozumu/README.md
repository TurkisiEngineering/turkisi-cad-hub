# ESP32 Feather V2 kutusu · SolidWorks çözümü

[AJAN.txt](../AJAN.txt) görevinin SolidWorks 2024 ile yapılmış çözümü. Yayında hazırlanan [SolidCraft kutusundan](../esp32-kutu/) bağımsız tasarlandı: o kutu dört vidayla alttan sökülüyor, buradaki iki vida ve bir plastik kancayla üstten.

[Kartlı montaj (STEP)](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/solidworks-cozumu/ESP32-Kutu.step) · [Alt gövde (STL)](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/solidworks-cozumu/ESP32-Kutu-Alt-Govde.stl) · [Kapak (STL)](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/solidworks-cozumu/ESP32-Kutu-Kapak.stl) · [Düzenlenebilir SolidWorks dosyaları](solidworks/)

Dış ölçü **55,8 × 27,86 × 14,6 mm**. PETG, 0,4 mm nozul, desteksiz baskı hedeflendi. STL'ler baskı yönünde kaydedildi.

**Üretim denenmedi.** Baskı, vida tutuşu, gerçek kablo ve kablosuz bağlantı sınanmadı. Aşağıdaki sonuçların hepsi CAD ölçümüdür.

![İki vida, kapak, kart ve alt gövdenin patlatılmış görünüşü](gorsel/patlatilmis.png)

![Kapalı kutu, USB-C açıklığı ve düğme delikleri](gorsel/montaj.png)

## Tasarım kararları

- **Kapak bağlantısı:** USB-C tarafında 2 adet M2 × 12 havşa başlı vida (ISO 7046), anten tarafında 8 mm genişliğinde plastik kanca. Anten bölgesinde metal yok; vidalar ondan yaklaşık 41 mm uzakta.
- **Kart desteği:** Kart dört köşede Ø4 mm ayaklara oturur. Anten tarafındaki iki ayakta Ø2,1 mm konum pimi, USB-C tarafındakilerde vida deliği var. Altında 3 mm boşluk kalır.
- **USB-C penceresi:** Soket ağzı dış duvardan 1,405 mm içeride. 12 × 7 mm örnek fiş oraya ulaşmak için duvarın içine girmek zorunda, bu yüzden açıklık 13 × 8 mm. Yarısı gövdede, yarısı kapakta olduğu için köprüsüz basılır.
- **Düğmeler:** RESET ve SW38 için iki ayrı Ø2,4 mm delik. Altlarındaki kılavuzlar çubuğu düğmeye götürür.

RESET, USB-C'ye yakın olan düğme. STEP'te ikisi de aynı adı taşıyor; ayrım [Adafruit'in PCB dosyasındaki](https://github.com/adafruit/Adafruit-ESP32-Feather-V2-PCB) yazılardan ve bağlantılardan yapıldı.

**USB-C ekseninden kesit**

![USB-C ekseninden kesit: solda soket, sağda plastik kanca](gorsel/kesit-usb-ekseni.png)

**Fiş yolu, düğme çubukları ve vida**

![Örnek fiş soket ağzına kadar giriyor](gorsel/kontrol-usb-fisi.png)

![İki çubuk RESET ve SW38 düğmelerine değiyor](gorsel/kontrol-dugme-cubuklari.png)

![Havşa başlı vida ve konum pimi kesitte](gorsel/kontrol-vida.png)

**Boş kalan bölgeler**

![Kartın üst görünüşünde konektör, anten ve destek bölgeleri](gorsel/ust-gorunus-bos-bolgeler.png)

## Denetim sonuçları

| Denetim | Sonuç |
|---|---|
| `ESP32-Kutu.step` yeniden açıldı | 152 kapalı katı: 148 kart, gövde, kapak ve 2 vida |
| İstenmeyen kesişim | 0 mm³ (gövde, kapak, vidalar ve kart arasında) |
| Fişin yolu | Soket ağzına kadar çarpma yok, her yanda 0,50 mm |
| Ø1,5 mm çubuk | İki düğmeye de değiyor, kapağa 0,45 mm |
| Kapağın takılması, 15 konum | Çarpma yok. 4° eğik girip 0,8 mm kayıyor |
| Vidasız kapağı düz yukarı çekmek | Kanca tutuyor |
| Kartın düz indirilmesi, 8 konum | Çarpma yok |
| STL dosyaları | İkisi de kapalı, tek parça |

| En küçük boşluklar | mm |
|---|---:|
| Kapak direği – PCB üstü (bilerek) | 0,10 |
| Konum pimi – PCB deliği, yarıçapta | 0,22 |
| Kapak – gövde dudağı | 0,25 |
| Destek ayağı – en yakın PCB deliğinin kenarı | 0,41 |
| Kapak – ESP32 modülü | 0,43 |
| PCB kenarı – iç duvar | 0,50 |

**Paylaşmadan önce düzeltilen hata:** Ayaklar önce Ø5 mm'ydi. Pil soketi tarafındaki ayak, küçük bir GND deliğinin (0,762; 18,415) kenarına 0,09 mm biniyordu. Ayaklar Ø4 mm yapıldı, model ve çıktılar yeniden denetlendi.

**Kaynak kartın kendi kusurları:** Kart değiştirilmedi. Bileşenleri arasında 2 yerde toplam 0,0004 mm³ kesişim var. USB çipinin bir gövdesi SolidWorks'ün geometri denetiminden geçmiyor; özgün STEP'te de aynı.

**Vidalar sade çizildi:** Gövdeleri diş dibi çapında (Ø1,6 mm). Gerçek M2 diş, Ø1,7 mm deliğe kendi dişini açarak girer.

## Takma ve sökme

1. Kartı düz aşağı indir. Pimler anten tarafındaki deliklere girer.
2. Kapağın USB-C tarafını biraz yukarıda tut, kancayı yuvasına sok, ileri it ve kapağı indir.
3. İki vidayı hafifçe sık. Havşa baş plastiği yarabilir.

Sökerken vidaları çıkar, kapağın USB-C tarafını kaldır ve geri çek.

## Baskıdan önce

- Kablonun plastik başlığını ölç. 12 × 7 mm görevdeki varsayımdır.
- Dudaklar 0,875 mm, yani yaklaşık iki çizgi kalınlığında. Dilimleyicide dolu göründüğüne bak.
- Önce kancayı, dudağı ve Ø1,7 mm deliği içeren küçük bir parça bas.
- Kutulu ve kutusuz Wi-Fi çekimini aynı yerde karşılaştır. Havalandırma deliği yok, sıcaklığı da ölç.

## Modeli düzenlemek

SolidWorks 2024 gerekir. `solidworks` klasörünü `kart` alt klasörüyle birlikte indir ve `261231-010 ESP32 Kutu Montajı.SLDASM` dosyasını aç. Ölçüler *Denklemler* penceresindeki değişkenlere bağlı. **Gövde ve kapaktaki değişkenler ayrıdır: birini değiştirirsen ötekinde de değiştir.**

| Değişken | Değer (mm) | Etkisi |
|---|---:|---|
| `Duvar`, `KenarPayi`, `GecmePayi` | 2 · 0,5 · 0,25 | Et kalınlığı ve boşluklar |
| `KartAltBosluk` | 3 | Kartın yüksekliği |
| `EnYuksekBilesen`, `UstPay` | 6,37 · 1,23 | Tavan yüksekliği |
| `FisEn`, `FisYukseklik`, `FisPay` | 12 · 7 · 0,5 | USB-C penceresi |
| `ResetX`, `Sw38X`, `DugmeY` | 11,748 · 26,226 · 6,35 | Düğme delikleri |
| `DelikX1`, `DelikX2`, `DelikY1`, `DelikY2` | 2,54 · 48,26 · 2,54 · 20,32 | Destek, pim ve vida yerleri |

## Kaynak ve lisans

Montaj, Adafruit'in [ESP32 Feather V2 modelini](../ESP32-Feather-V2.step) içerir. Geometrisi değiştirilmedi, SolidWorks biçimine çevrildi. [Adafruit MIT lisansı](../Adafruit-MIT.txt)
