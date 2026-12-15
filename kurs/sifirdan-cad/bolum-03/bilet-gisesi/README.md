[Sıfırdan Yapay Zekâ ile CAD](../../README.md)　/　[Bölüm 03](../README.md)　/　Bilet gişesi

# Bir gişe, iki PDF ve 15 ajan

**Bağlam yönetimi ve çok ajanlı orkestrasyon** · 15 Aralık 2026 · [Canlı yayını izle](https://youtu.be/-xk1bCAbWKs)

Bir çizimde gişe **4 ft**, başka bir görünüşte **4 ft 6 inç** derinliğinde. Ekibin yarısı birini, yarısı diğerini kullanırsa bütün parçalar doğru ölçüde görünüp birbirine uymayabilir. Bu derste önce ölçülerin hangi yüzlere ait olduğunu bulacak, sonra tek bir kararı kaynak belgeden SolidCraft modeline ve teslim paftasına kadar izleyeceksiniz.

[**Girdileri indir · ZIP**](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1-baslangic.zip)　·　[**Tam dersi indir · ZIP**](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1-ders.zip)　·　[**Yalnız teslimi indir · ZIP**](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1-teslim.zip)　·　[**Paftayı aç · PDF**](bilet-gisesi-r1-drawing.pdf)

<a href="views/bilet-gisesi-r1-sunum.png"><img src="views/bilet-gisesi-r1-sunum.png" width="640" alt="Ön soldan görünüşte ahşap gişenin açık girişi, bankosu ve üst alınlığı"></a>

*R1 · Önden bakıldığında sol giriş açık. Renkler ve yüzeyler sunum amaçlı.*

## Yayını izlerken

1. **Tam ders ZIP’ini** bir klasöre çıkarın. `bilet-gisesi/ders.html` dosyasını tarayıcıda açın. Beş durakta kaynak seçin, ölçü hesaplayın ve cevaplarınızı sınayın. Ders dosyaları çevrimdışı çalışır. Video için internet gerekir.
2. **Yalnız sonucu görmek için** teslim ZIP’ini çıkarıp `bilet-gisesi-r1-incele.html` dosyasını açın. Modeli sürükleyin. Listede `P12` aratıp rafı seçin. **Sıfırla** düğmesine basıp **Giriş** ve **Sağ** görünümlerini karşılaştırın. Tarayıcı yeterli.
3. **Kendi modelinizi kurmak için** [SolidCraft atölyesini](UYGULAMA.md) açın. Giriş tarafını değiştirin, rafı indirin ve eski konumuna döndüğünü yeniden ölçün.

> GitHub HTML dosyalarının kaynak kodunu gösterir. Etkileşim için ZIP’i tamamen çıkarın ve dosyaları aynı klasör düzeninde tutun.

## Dört sayfada canlı ders

[Sunuyu](00-YAYIN.pdf) açık tutun. Soldaki soruyu yanıtlamadan önce sağdaki çözümü açmamayı deneyin.

| Sunu | Önce neye bakmalı? | Kararınızı nerede sınayabilirsiniz? |
|---|---|---|
| 01 · Hangi PDF ne işe yarıyor? | [İlan](girdi/01-ilan/ilan.md) ve [ilk görev](REQUEST-ilk.md) | [Konsept](girdi/02-sartname/01-konsept.pdf) ile [örnek teslim](girdi/02-sartname/02-teslim-ornegi.pdf) |
| 02 · Gişe ne kadar derin? | [Yan](girdi/03-referans/02-yan.jpg) ve [perspektif](girdi/03-referans/03-perspektif.jpg) | [Karar tablosu](OLCU_KARARLARI.md) ve [D2, D4–D9](kontrol/OLCUMLER.md) |
| 03 · Ön cephede 38,1 mm nereye gitti? | [Ön görünüş](girdi/03-referans/01-on.jpg) | [Ölçü zinciri](olcu-kararlari-r1.png) ve [D13, D18–D21](kontrol/OLCUMLER.md) |
| 04 · Lider ajan neyi devredecek? | [Giriş](girdi/03-referans/04-giris.jpg), [arka](girdi/03-referans/05-arka.jpg), [ders kapsamı](girdi/04-ders/kapsam.md) | [Oturum kararı](REQUEST.md) ve [görev dağılımı](CANLI-DERS.md) |

**İlk görevde ve sunuda build123d yazıyor.** Canlı uygulamada kullanıcı SolidCraft’ı seçti. Düzenlenebilir kaynak `.sc`, STEP dosyasını bağımsız açan araç ise build123d. İlk metin ile güncel talimatı karşılaştırarak ekibin hangi kararı devraldığını görebilirsiniz.

## Bir çizgiden 53 parçaya

| [Ön görünüş](views/bilet-gisesi-r1-on.png) | [Giriş ve perde](views/bilet-gisesi-r1-giris-perde.png) | [Kapalı yan ve afiş](views/bilet-gisesi-r1-sag-afis.png) |
|:---:|:---:|:---:|
| ![Ön banko ve servis açıklığı](views/bilet-gisesi-r1-on.png) | ![Sol geçiş ve perde notu](views/bilet-gisesi-r1-giris-perde.png) | ![Sağ panelde ayrılan boş afiş alanı](views/bilet-gisesi-r1-sag-afis.png) |

[Görünüş dizini](VIEWS.md) · [Arka](views/bilet-gisesi-r1-arka.png) · [Üst](views/bilet-gisesi-r1-ust.png) · [İzometri](views/bilet-gisesi-r1-izo.png) · [Boyuna kesit](views/bilet-gisesi-r1-kesit-x1218.png) · [Enine kesit](views/bilet-gisesi-r1-kesit-y70.png) · [Yatay kesit](views/bilet-gisesi-r1-kesit-z1524.png)

| İzlemek istediğiniz karar | R1’de ölçülen sonuç |
|---|---|
| Gövde ve dış sınır | En ve yükseklik 2438,4 mm. Gövde derinliği 1219,2 mm, alınlıkla birlikte dış derinlik 1371,6 mm. |
| Net geçişler | Servis açıklığı 2095,5 × 1016 mm. Giriş 838,2 × 2014 mm. |
| Model ve proje miktarı | Tek gişede 53 ayrı katı. Aynı gişeden iki adet için toplam 106 parça. |
| Bağımsız kontrol | İki ölçümde 205/205 kontrol geçti. 1378 parça çiftinde hacimsel çakışma bulunmadı. |

## Kaynaktan teslim dosyasına

| İş | Dosyalar |
|---|---|
| Ekip kurmak | [Canlı ders, örnek istemler ve alıştırmalar](CANLI-DERS.md) · [Teknik şartname](DESIGN_SPEC.md) · [Model günlüğü](MODEL_LOG.md) |
| Parametre değiştirmek | [SolidCraft modeli](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1.sc) · [Python betiği](bilet-gisesi-r1.py) · [Hedef değerler](nominals.json) · [Atölye](UYGULAMA.md) |
| Deneyi yorumlamak | [Giriş yönlerini karşılaştır](views/bilet-gisesi-r1-yonler.png) · [Rafın üç ölçümünü karşılaştır](deneyler/raf.md) |
| Tasarımı incelemek | [Teslim notu](OKU.md) · [Etkileşimli modelin kaynak kodu](bilet-gisesi-r1-incele.html) · [STEP AP242](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1.step) · [İki sayfalık A2 pafta](bilet-gisesi-r1-drawing.pdf) |
| Parça saymak | [Parça tablosu](PARCA_LISTESI.md) · [Excel için CSV](bilet-gisesi-r1-adet.csv) |
| Modeli doğrulamak | [Ölçü özeti](kontrol/OLCUMLER.md) · [İlk rapor](VERIFY_R1.md) ve [ilk ölçüm](measured-r1.json) · [Bağımsız inceleme](REVIEW_R1.md) ve [ikinci ölçüm](rechecked-r1.json) |
| Çıktıları kontrol etmek | [Pafta tablosu](kontrol/PAFTA_KONTROLU.md) · [Çizim incelemesi](DRAWING_CHECK.md) · [STEP eşleştirmesi](kontrol/STEP_ESLESTIRME.md) · [Aktarım raporu](EXCHANGE_R1.md) · [Son inceleme](OUTPUT_REVIEW_R1.md) |
| Arşivi doğrulamak | [Yayın notları](YAYIN.md) · [İş akışı özeti](IS_AKISI.json) · [Dosya sağlama değerleri](SHA256.txt) |

**Teslim sınırı** · Bu çalışma eğitim amaçlı bir ön tasarım. Müşteri, imalat ve kullanım onayı yok. CNC kesim, levha yerleşimi, bağlantı detayları ve montaj talimatları bu aşamanın dışında.

[Kurs takvimine dön](../../README.md) · [Sorunu veya denemeni paylaş](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions)
