# Bölüm 3 · Bağlam yönetimi ve çok ajanlı orkestrasyon

**Sıfırdan Yapay Zekâ ile CAD** · 15 Aralık 2026 Salı · 21.00 TRT

[Canlı yayını izle](https://youtu.be/-xk1bCAbWKs) · [Yayın sunumunu aç](seramik-karo/00-YAYIN.pdf) · [Serinin tüm bölümleri](../README.md)

**Paftada 0 yazan bir bölgenin kalınlığı kaç milimetredir?** Bu bölümde bir seramik karo ilanından yola çıkıyoruz. İlanı, çizimi ve fotoğrafı birlikte okuyup her bilginin hangi karara dayanak olduğunu belirliyoruz. Ardından farklı ajanlar aynı parçayı kuruyor, ölçüyor ve teslim edilen STEP’i yeniden açıyor.

| Paftadaki referans fotoğrafı | Yayında oluşturulan parametrik model |
|:---:|:---:|
| [![Kabartmalı seramik karonun referans fotoğrafı](seramik-karo/girdi/03-referans/karo-fotografi.png)](seramik-karo/girdi/02-sartname/karo-rev-c.pdf) | [![R1 modelinin izometrik görünüşü](seramik-karo/views/seramik-karo-r1-izo.png)](seramik-karo/views/seramik-karo-r1-izo.png) |

## Nereden başlamak istersin?

| Amacın | İlk adım | Sonra |
|---|---|---|
| Yayınla birlikte sıfırdan yapmak | **[Başlangıç paketini indir · ZIP](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/paketler/bolum-03-baslangic.zip)** | [Görevi oku](seramik-karo/REQUEST.md) ve [başlangıç istemini](AJANLAR.md) dene. |
| Modeli çalıştırıp ölçüleri karşılaştırmak | **[Tam projeyi indir · ZIP](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/paketler/bolum-03-tam.zip)** | [Adım adım uygulamayı](UYGULAMA.md) takip et. Python 3.12 ve build123d ile STEP’i ölç. |
| Kurulum yapmadan incelemek | **[Üç sayfalık Türkçe raporu aç](seramik-karo/seramik-karo-r1-rapor.pdf)** | [Dört görünüş ve üç kesiti](seramik-karo/VIEWS.md) karşılaştır. |
| Yalnızca CAD dosyasını almak | **[STEP AP214 dosyasını indir](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/seramik-karo/seramik-karo-r1.step)** | Parametreleri değiştirmek için [Python kaynağını](seramik-karo/seramik-karo-r1.py) aç. |

Başlangıç paketinde görev metni ve beş girdi var. Sunum cevapları gösterdiği için ayrıca bağlantısını verdik. Tam pakette bunların yanında sunum, çözüm, betikler ve bağımsız kontrol kayıtları bulunuyor. İki paketi ayrı klasörlere çıkar.

## Yayınla birlikte ilerle

### 1 · Ölçülerin kaynağını ayır

[İlan metnini](seramik-karo/girdi/01-ilan/ilan.md) oku. [Rev C paftasının](seramik-karo/girdi/02-sartname/karo-rev-c.pdf) solundaki ölçü oklarını takip et. Ardından [okuma notuna](seramik-karo/girdi/02-sartname/okuma-notu.md) ve [R1 ders kararlarına](seramik-karo/girdi/04-ders/kapsam.md) bak. [Fotoğraf](seramik-karo/girdi/03-referans/karo-fotografi.png) aynı paftadan çıkarıldığı için ikinci bir bağımsız ölçüm sağlamıyor.

| İlanda kesin olanlar | Paftada tahmin edilenler | R1 için alınan ders kararları |
|---|---|---|
| Dış boyut 150 × 150 mm. Kalınlık 7–12 mm. Kabartmalar 3B STEP’te gösterilecek. | İç ölçüler fotoğraftan tahmin edilip tam milimetreye yuvarlanmış. Çizgiler yuvarlatılmış kenarlardaki nominal yüz kesişimlerini gösteriyor. | Arka yüz düz. Kalınlık aralığının uçları en ince ve en kalın yerler. Yan yüzler düşey, kenarlar keskin. |

**Burada durup dene.** Karonun alt ve sağ kenarındaki ölçüleri ayrı ayrı topla. Sıfır kotlu üç bölgeyi işaretle. Dört kalınlığı yazdıktan sonra aşağıdaki kesiti aç.

<details>
<summary>Çözümü göster · Tek kesitte dört kot</summary>

Paftadaki **0**, görünen en alçak ön yüzü gösterir. Düz arka yüzü Z = 0 kabul edince bu üç bölgede 7 mm dolu malzeme kalır. 0, +2, +4 ve +5 mm kotlarının toplam kalınlıkları sırasıyla **7, 9, 11 ve 12 mm** olur.

![X = 110 mm kesitinde C, H, B, D ve E bölgelerinin kalınlıkları](seramik-karo/views/seramik-karo-r1-kesit-x110.png)

[Üstten kot haritası](seramik-karo/views/seramik-karo-r1-ust.png) · [Ölçüleri okuma özeti](seramik-karo/kontrol/kotlar.png) · [Alan ve hacim hesabı](UYGULAMA.md)

</details>

### 2 · Her ajana doğru bilgiyi ver

Modelci eğik bandı yatay ve düşey ölçülerden kurar. İnceleyici iki eğik uzunluğu paftadan kendi okur. Böylece modelci bir ölçü okunu yanlış kenara bağlarsa inceleyici hatayı bağımsız bir yoldan yakalayabilir.

**[Sekiz aşamayı ve kopyalanabilir istemleri aç](AJANLAR.md)** · [Ajan altyapısını incele](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/ed5c911a295d1468f5161e0c9903ba4400498de2)

| Aşama | İzleyicinin kontrol sorusu | Çalışma kaydı |
|---|---|---|
| Kaynak analizi | Hangi ölçü yazılı, hangisi tahmin? | [Girdi incelemesi](seramik-karo/RE_INTAKE.md) · [Sekiz bölgenin hesabı](seramik-karo/PARAM_TABLE.md) |
| Şartname ve model | Her gereksinimi nasıl sınayacağız? | [Şartname](seramik-karo/DESIGN_SPEC.md) · [Kaynak](seramik-karo/seramik-karo-r1.py) · [Model günlüğü](seramik-karo/MODEL_LOG.md) |
| Ölçüm ve inceleme | İki oturum aynı değerleri buldu mu? | [45 kontrol](seramik-karo/VERIFY_R1.md) · [İnceleme](seramik-karo/REVIEW_R1.md) · [Çapraz sapmaları](seramik-karo/DEVIATION_R1.md) |
| Teslim | Yeni oturumda açılan STEP modeli korudu mu? | [22 aktarım kontrolü](seramik-karo/EXCHANGE_R1.md) · [Bağımsız çıktı incelemesi](seramik-karo/OUTPUT_REVIEW_R1.md) |

### 3 · Tek katı görünen modeldeki hatayı bul

İlk denemede katı sayısı ve hacim beklenen değerleri verdi. Sol şeritle çapraz bandın birleştiği yerde ise tek dik kenarı dört yüz paylaşıyordu. Bu yüzden her kenarın kaç yüze bağlandığını ayrıca kontrol ettik.

![Eğik bandın alt ucundaki yerel düzeltmenin büyütülmüş görünüşü](seramik-karo/kontrol/kose.png)

R1’de yalnızca bant ucunu X yönünde **0,001 mm** kırptık. Eğim ve dolu taban korundu. Son modelde 65 kenarın her biri iki yüze bağlanıyor. [Karşı testte](seramik-karo/REVIEW_R1.md#karşı-test) düzeltmeyi kaldırınca hatanın nasıl geri geldiğini görebilirsin.

### 4 · STEP’i yeniden aç ve ölç

[Uygulama rehberindeki](UYGULAMA.md) komutları çalıştır. [Atölye betiği](atolye.py) STEP’in sekiz bölgesine düşey kesitler atar. Kendi sonuçlarını [kaynak ölçümü](seramik-karo/measured-r1.json), [ikinci ölçüm](seramik-karo/rechecked-r1.json) ve [STEP verileri](seramik-karo/kontrol/step.json) ile karşılaştır.

| Kontrol | R1 sonucu |
|---|---|
| STEP şeması ve katı | AP214, mm, tek geçerli ve kapalı katı |
| Dış sınır ve hacim | 150 × 150 × 12 mm · yaklaşık 234 707 mm³ |
| İki eğik kenar | 123,8413 ve 68,6222 mm · paftaya göre +0,0413 ve +0,0222 mm |
| Bağımsız denetim | 45/45 model kontrolü ve 22/22 aktarım karşılaştırması uygun |

**Üretim sınırı.** Bu çalışma Rev C yüz planının ders modelidir. İç yerleşim, alt birleşim, arka yüz, gövde kalınlığı, radyüsler, kalıptan çıkma açısı, sır ve pişme payları ile imalat toleransları ilan sahibinin teyidini bekliyor. Kalıp ve seri üretim onayı verilmedi.

[Teslim dosyaları](seramik-karo/TESLIM.md) · [Kontrol betikleri](seramik-karo/kontrol/) · [Anonimleştirilmiş iş akışı](seramik-karo/WORKFLOW.json) · [Soru sor](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions)

---

[← Bölüm 2 · Yazıyla CAD](../bolum-02/) · [Kurs takvimi](../README.md) · [Bölüm 4 · Tasarım şartnamesi →](../bolum-04/)
