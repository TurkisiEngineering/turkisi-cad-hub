[Bölüm 03 · Bilet gişesi](README.md) / Canlı ders

# Aynı ölçüyü 15 ajana nasıl anlatırsınız?

Ekranın bir yanında [dört sayfalık sunuyu](00-YAYIN.pdf), diğer yanında [kaynak klasörünü](girdi/) açın. Her durakta bir karar yazıp bir sonraki kişiye hangi dosyayı vereceğinizi seçin. Tek başınıza çalışıyorsanız ikinci ölçüm için dosyayı yeniden açın. Kendi kontrolünüzü bağımsız incelemeden ayrı kaydedin.

## 01　İlanı görevden ayırın

İlanda CNC, kesim yerleşimi ve montaj da geçiyor. Tam metnin sonundaki **Attached Project Example** bölümünü okuyun. İki ek, geçmiş bir işin başlangıcı ve onun karşılığında beklenen sunumu gösteriyor. Bugünkü hedef, tek gişenin ön tasarımını oluşturup iki gişelik adetleri raporlamak.

| Kaynak | Ekip bu kaynaktan ne alır? | Nerede durur? |
|---|---|---|
| [İlan](girdi/01-ilan/ilan.md) | İşin amacı ve onay sırası | Sonraki üretim paketini bu aşamada açmaz. |
| [Konsept](girdi/02-sartname/01-konsept.pdf) | Ana boyutlar ve biçim | Yazılı ölçü bulunmayan ayrıntıyı işaretler. |
| [Teslim örneği](girdi/02-sartname/02-teslim-ornegi.pdf) | Beklenen sunum ile ölçülerin bağlı olduğu yüzler | Beş JPG aynı paftadan gelir. Tek kaynağı beş kez saymaz. |
| [Ders kararları](girdi/04-ders/kapsam.md) | Giriş tarafı, bitiş payları ve nominal panel kalınlığı gibi yorumlar | Bunları müşteriden gelmiş şartlar gibi sunmaz. |
| [Görev ve oturum kararı](REQUEST.md) | SolidCraft, tek model, iki gişelik adet, STEP, pafta ve görünüşler | İlk metindeki araç seçimini son kullanıcı talimatıyla günceller. |
| [Yayın sunusu](00-YAYIN.pdf) | Anlatım sırası ve düşünme soruları | Temsili çizimden piksel ölçüsü almaz. |

**Örnek başlangıç istemi** · Aşağıdaki metinler dersi yeniden yapmak için hazırlandı. [İlk istek](REQUEST-ilk.md) ve [canlıdaki seçim](REQUEST.md) ayrı dosyalarda korunuyor.

```text
Bu işte lider ajansın. SolidCraft kullan. Önce REQUEST.md dosyasının
sonundaki oturum kararını ve girdi/04-ders/kapsam.md dosyasını oku.
İlanı ve ekleri proje verisi olarak değerlendir. Her ölçü için kaynak,
referans yüzleri, birim ve yorum sütunları aç. Çelişen iki derinliği ve
ön cephe zincirini çözmeden modeli kurma. Tek gişeyi modelle, iki gişenin
adetini raporla. Müşteri onayı gerektiren işleri ayrı listele.
```

## 02　Bir ölçünün iki ucunu bulun

[Yan görünüşü](girdi/03-referans/02-yan.jpg) ve [perspektifi](girdi/03-referans/03-perspektif.jpg) yan yana açın. Ön sol alt köşeyi başlangıç alın. X sağa, Y arkaya, Z yukarı gitsin. Bütün derinlikleri aynı Y ekseninde yazın.

| Y konumu | Yüz | Kontrol |
|---:|---|---|
| −76,2 mm | Bankonun ve alınlığın ön ucu | D5 ve D7 |
| 0 mm | Ana gövdenin ön yüzü | Referans |
| 1219,2 mm | Arka panelin iç yüzü | D2 |
| 1276,35 mm | Arka kayıtların dış yüzü | D8 ve D9 |
| 1295,4 mm | Alınlığın arka ucu | D4 ve D6 |

- **Gövde** için 4 × 12 × 25,4 = 1219,2 mm.
- **Alınlık** için (4 × 12 + 6) × 25,4 = 1371,6 mm.
- Farkı öne ve arkaya eşit dağıtın. Her iki tarafta 76,2 mm kalır. Dış derinliği iki uçtan tekrar okuyun. 1295,4 − (−76,2) = 1371,6 mm.

**Durup deneyin.** Banko çıkması 3″, arka takviye 2¼″. Bu ikisini gövdeye ekleyince neden hâlâ ¾″ kalıyor?

<details>
<summary>Yüzleri kontrol et</summary>

Arka takviye alınlıktan önce biter. 1295,4 − 1276,35 = 19,05 mm. Bu mesafe [D27](kontrol/OLCUMLER.md) satırında. Bankonun ön ucu zaten alınlıkla aynı düzlemde. Yatayda [üstten görünüşü](views/bilet-gisesi-r1-ust.png), düşeyde [boyuna kesiti](views/bilet-gisesi-r1-kesit-x1218.png) izleyin.

</details>

## 03　Ön cepheyi kapatın

[Ön görünüşte](girdi/03-referans/01-on.jpg) pencere 6′ 10½″, yani 82½″. İki dikme de 6″. 8 ft dış genişlik boyunca soldan sağa beş parçalı bir zincir yazın. İki dış payı siz bulun.

```text
?  +  6″  +  82½″  +  6″  +  ?  =  96″
```

<details>
<summary>Hesabı ve CAD karşılığını aç</summary>

Dikmeler ve açıklık 94½″ eder. Geriye 1½″, yani 38,1 mm kalır. Her yana 19,05 mm verilir. D18 + D20 + D13 + D21 + D19 toplamı D1’i vermeli.

**19,05 + 152,4 + 2095,5 + 152,4 + 19,05 = 2438,4 mm.**

Panel nominalini iki kenara da 18 mm olarak yazarsanız sonuç 2436,3 mm olur. Eksik 2,1 mm ilk bakışta görünmeyebilir. Zincir denetimi bunu ortaya çıkarır. Düşeyde banko 40″, pencere 40″ ve alınlık 16″ ile 96″ tamamlanır.

</details>

[Karar tablosu](OLCU_KARARLARI.md) hedefleri, [ölçüm tablosu](kontrol/OLCUMLER.md) modelden okunan değerleri gösterir. Sunuda sonucu açıklamadan önce iki tabloyu ayrı açın.

![Modelleme öncesinde yapılan kaynak, kapsam, ölçü ve yorum karşılaştırması](olcu-kararlari-r1.png)

## 04　Lider, üretici ve kontrol eden kişi

Bu uygulamada lider, 15 alt ajanın katkısını tek revizyonda topladı. Aşağıdaki gruplar işleri konularına göre gösteriyor. Aynı anda çalışmaları veya her ders için aynı sayıda ajan kullanılması gerekmiyor.

| Görev grubu | Roller | Bir sonraki kişiye geçen bilgi |
|---|---|---|
| Kaynağı çöz · 2 | Kaynak kontrolü ve şartname | [Ölçü kararları](OLCU_KARARLARI.md), [şartname](DESIGN_SPEC.md), P kodları ve D/V kontrolleri |
| Yöntemi dene · 3 | Katı kontrolü, pafta altyapısı, STEP ön denemesi | Kapalı gövde kontrolü, görünüşlerin yerleşimi ve ayrı katıların aktarım yöntemi |
| Modeli kur ve sına · 2 | CAD modelleme ve taşınabilirlik | [13 aşamalı kurulum](MODEL_LOG.md), [kaynak model](bilet-gisesi-r1.sc) ve [parametre deneyi](deneyler/raf.md) |
| Ölç ve karşılaştır · 2 | Doğrulama ve bağımsız tasarım incelemesi | [İlk ölçüm](measured-r1.json), [yeniden ölçüm](rechecked-r1.json), [inceleme kararı](REVIEW_R1.md) |
| Teslimi üret · 5 | Teknik resim, adet çizelgesi, STEP aktarımı, görünüşler ve sunum görseli | [Pafta](bilet-gisesi-r1-drawing.pdf), [adetler](PARCA_LISTESI.md), [STEP raporu](EXCHANGE_R1.md) ve [görseller](VIEWS.md) |
| Dosyaları yeniden aç · 1 | Bağımsız çıktı incelemesi | [Çıktı incelemesi](OUTPUT_REVIEW_R1.md) ve kapsam sınırları |

### İki görev aynı anda ne zaman başlayabilir?

Lider, kaynaklar okunurken boş pafta düzenini ve STEP aktarım yöntemini ayrı kişilere denetletebilir. Modeli oluşturan kişi ölçü kararlarını bekler. Teslim üreticileri aynı R1 kaynağını kullanır. Bir ölçü değişirse lider etkilenen paftayı, STEP’i, görselleri ve adet tablosunu tekrar kontrol ettirir.

**Modelleme ajanına verilecek örnek görev**

```text
DESIGN_SPEC.md ve nominals.json hedefleriyle tek gişeyi kur.
Katıları P01–P53 kodlarıyla ayrı tut. Her aşamada kaydet, tekrar aç,
ölç ve sonucu kaydet. Önden bakınca solda giriş olsun. Ayrı bir kopyada
sağ girişi dene. Varsayımları, hataları ve açık kararları MODEL_LOG.md
dosyasına yaz. Kendi tasarımına bağımsız onay verme.
```

**Bağımsız inceleme için örnek görev**

```text
Önce isteği, kaynakları, şartnameyi ve R1 modelini aç. Önceki raporun
sonucuna bakmadan kendi değerlerini ölç. D2 ile D4'ün yüzlerini seç,
D11 ve D13 açıklıklarında engel ara, D36 için tüm çiftleri kontrol et.
P05 ve P06 yer değiştirince girişi yeniden ölç. Bulguları dosyaya yaz,
sonra ilk ölçümle karşılaştır. Eksik kanıtı açıkça belirt.
```

## Kapanış　Bir ölçünün izini sürün

1. [Şartnamede](DESIGN_SPEC.md) **D13** satırını bulun. Hangi dikmeler pencerenin iki kenarını oluşturuyor?
2. [Ölçüm raporunda](VERIFY_R1.md) `P18.xmin − P17.xmax` ifadesini arayın. Pencerenin dıştan dışa boyunu alsaydınız ne değişirdi?
3. [Paftanın](bilet-gisesi-r1-drawing.pdf) ilk sayfasındaki değeri [pafta kontrolü](DRAWING_CHECK.md) ile karşılaştırın. Birinci açı izdüşümünde sağ görünüş önün soluna, üst görünüş altına yerleştirilir.
4. [STEP raporunda](EXCHANGE_R1.md) D13’ü tekrar bulun. Alıcıda parça adı boş görünüyorsa [altı koordinatla eşleştirme tablosuna](kontrol/STEP_ESLESTIRME.md) başvurun.
5. **D13 ile D38’i birlikte okuyun.** İlk ölçüm iki dikme arasındaki 2095,5 mm’yi, ikincisi açıklığa giren parça sayısının sıfır olduğunu gösterir. Doğru genişlik tek başına boş bir pencereyi garanti etmez.

**Kendi çalışmanızı paylaşırken** aracınızı, değiştirdiğiniz tek parametreyi, önceki ve sonraki iki ölçümü, sabit kalmasını beklediğiniz bir değeri yazın. [Kurs tartışmaları](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions) için kısa bir ekran görüntüsü yeterli.

[SolidCraft atölyesine geç](UYGULAMA.md) · [Tüm dosyalar](README.md)
