# Bölüm 4 · İyi bir CAD şartnamesi nasıl yazılır?

**Sıfırdan Yapay Zekâ ile CAD** · 17 Aralık 2026 Perşembe · 21.00 TRT

[Yayını izle](https://youtu.be/Uyi-0OIiNaU) · [Tüm bölümler](../README.md) · [Toplulukta soru sor](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions)

**Bir mengeneyi kapalı konumda doğru çizmek, kolun 95° açılacağını göstermeye yeter mi?** Bu derste aynı ölçü tarifinden önce 13 gövdeli bir SolidCraft montajı kuruyoruz. Ardından mafsalları bağlayıp piston milinin silindir içinde ne kadar yol alabildiğini ölçüyoruz.

[![SolidCraft mengenesinde kol açısı ve milin geri çekilmesi. Kol 95 dereceye giderken mil yuva dibini geçince uyarı beliriyor.](hareket/mengene-95.gif)](hareket/HAREKET.md)

[**Hareketli modeli indir · .sc**](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-04/hareket/hareket-r1.sc) · [Kapalı modeli indir · .sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-04/model/mengene-r2.sc) · [53° çevrimi](hareket/mengene-53.gif) · [Yazısız 95° GIF](hareket/mengene-sade.gif)

> **Animasyonu okurken** mavi kolun açısıyla beyaz milin geri çekilmesini birlikte takip et. Kaynak modelde mil yaklaşık 53,27°’de yuva dibine ulaşıyor. 95° konumunda dip yüzeyini 9,78 mm geçiyor. Yazısız GIF de aynı ideal mafsal hareketini gösteriyor.

## Ders dosyalarını indir

| Paket | İçerik |
|---|---|
| [**01 · Modelleme ZIP’i**](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-04/paketler/Pnomatik-mengene-r2.zip) | Ölçü tarifi, tasarım şartnamesi, 15 SolidCraft kaydı, modelleme betikleri, kesitler ve 104 kontrol |
| [**02 · Hareket ZIP’i**](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-04/paketler/mengene-hareket.zip) | Hareketli ve kapalı montaj, iki hareket çalışması, üç GIF, CSV verileri, betikler ve 19 kontrol |

Yalnızca animasyonu izlemek için kurulum gerekmez. Modeli incelemek için ZIP’i çıkarıp SolidCraft’ta `hareket-r1.sc` dosyasını aç. Bu örnekte SolidCraft 0.53.0 kullandık.

## 1 · Ölçü tarifinden şartnameye

[Kaynak metnin](model/girdi/spec.md) birim ve eksen tanımlarını [DESIGN_SPEC.md](model/DESIGN_SPEC.md) ile karşılaştır. Kaynaktaki ölçüler inç, modeldeki ölçüler milimetre. Tabanın oturduğu düzlem Y = 0. Ölçüyü dönüştürürken referans düzlemini koru.

**Kendin dene.** Kaynak metinde 95° değerinin nerede belirtildiğini bul. Aynı metinde milin izin verilen hareket mesafesi belirtiliyor mu? Bir sonraki adımda hangi iki yüzü ölçeceğine karar ver.

## 2 · Montajı 15 adımda izle

[Numaralı SolidCraft kayıtlarını](model/Adimlar/ADIMLAR.md) sırayla aç. Tek dosyada işlemleri geriye sarmak için son modeldeki **History** çubuğunu kullan. [Model günlüğü](model/MODEL_LOG.md) ilk revizyondan ikinciye nelerin değiştiğini gösterir.

| Kapalı montaj | Mil ekseninden geçen kesit |
|:---:|:---:|
| [![İzometrik görünüş](model/views/mengene-r2-izo.png)](model/MONTAJ.md) | [![Piston ve kör yuva, X eşittir sıfır kesiti](model/views/mengene-r2-kesit-x0.png)](model/views/mengene-r2-kesit-x0.png) |

[Montaj notları ve diş profili farkları](model/MONTAJ.md) · [Ölçüm raporu](model/VERIFY_R2.md) · [Tasarım incelemesi](model/REVIEW_R2.md)

## 3 · İki hareket çalışmasını karşılaştır

SolidCraft’ta **Hareket** görünümünü seç. Her iki çalışmada da 0. adımda kol kapalı, 70. adımda en açık konumda. 140. adımda tekrar kapanıyor. [Montaj tablosunda](hareket/MODEL_LOG.md) 6 döner mafsalın, 1 kızağın ve 7 rijit bağlantının hangi gövdeleri birleştirdiğini görebilirsin. Kaynakta bulunmayan P03–P04 pimi için sanal bir mafsal kullandık.

| Çalışma | Kol açıklığı | Milin geri çekilmesi | Yuva dibinde ne oluyor? |
|---|---:|---:|---|
| [Kisa cevrim 53](hareket/hareket-53.csv) | 53° | 45,458 mm | 0,079 mm boşluk kalıyor |
| [Ac - Kapat 95](hareket/hareket.csv) | 95° | 55,318 mm | 9,782 mm girişim oluşuyor |

**Hesabı kontrol et.** Milin arka ucu ile yuvanın dibi arasında başlangıçta 45,537 mm var. Bu mesafeden her satırdaki geri çekilmeyi çıkar. [Ölçüm raporunda](hareket/VERIFY_R1.md) 42. ve 43. adımlarda boşluğun nasıl işaret değiştirdiğine bak.

53° çalışması milin yuva dibine çarpmasını önlüyor. Kaynakta P04 ve P05 arasında bulunan kesişim ise korunuyor. Bu nedenle iki çalışma da üretim veya çarpışmasız çalışma onayı sağlamıyor.

[Hareket rehberi](hareket/HAREKET.md) · [Kinematik şartname](hareket/DESIGN_SPEC.md) · [Bağımsız inceleme](hareket/REVIEW_R1.md) · [GIF kontrolü](hareket/GIF_KONTROL.md)

## 4 · Aynı şartname, ikinci yol: SolidWorks

[![SolidWorks mengenesi: yan bağlantı sürülünce kol 96°'ye açılıp kapanıyor](havali-mengene/views/havali-mengene-hareket.gif)](havali-mengene/)

Aynı [ölçü tarifini](havali-mengene/DESIGN_SPEC.md) bu kez SolidWorks'e verdik. Claude, SolidWorks API üzerinden 11 parçayı, 13 gövdelik montajı ve helisel dişleri kurdu, şartnamedeki kabul tablosuyla gövde gövde karşılaştırdı, ardından 21 mate ile tek serbestlikli mekanizmayı bağladı.

| | SolidCraft (yukarıda) | SolidWorks (bu bölüm) |
|---|---|---|
| Gövde / ilişki | 13 gövde, 14 montaj ilişkisi | 13 gövde, 21 mate |
| Montaj hacmi | [Ölçüm raporu](model/VERIFY_R2.md) | 24,0755 in³ (şartname 24,0734) |
| Kabul tablosu | [104 kontrol](model/VERIFY_R2.md) | 12/13 gövde tolerans içinde ([notlar](havali-mengene/NOTLAR.md)) |
| Mil yuva dibine varır | ≈ 53,27° | ≈ 52° (tutarlı) |
| Dosyalar | `.sc`, ZIP paketleri | SLDPRT/SLDASM, STEP, `.sc`, betikler |

**Fark eden nokta:** sıkılı konumda alt pim, kol-lam mafsalı ve üst pim aynı doğruda; mafsallı kilidin ölü noktası tam bu. Kolu doğrudan döndürmek çözücüyü kilitler, mekanizmayı silindir tarafından sürmek gerekir.

[**SolidWorks projesine git →**](havali-mengene/) · [STEP](havali-mengene/havali-mengene.step) · [SolidCraft dosyası](havali-mengene/havali-mengene.sc)
