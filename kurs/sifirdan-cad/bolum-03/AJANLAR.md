# Bölüm 3 · Hangi ajan neyi ne zaman görmeli?

[Bölüm sayfası](README.md) · [Uygulama rehberi](UYGULAMA.md) · [Yayını izle](https://youtu.be/-xk1bCAbWKs)

**Bir ölçü okunu yanlış okuduğunu nasıl anlarsın?** Bandı yatay ve düşey ölçülerle kur. Paftadaki iki eğik uzunluğu inceleyiciye ayır. Böylece modelde bir köşe kayarsa bağımsız bir ölçüyle hatayı yakalayabilirsin.

## 1 · Başlangıç istemini dene

[Başlangıç ZIP’ini](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/paketler/bolum-03-baslangic.zip) boş bir klasöre çıkar. İçindeki `seramik-karo` klasörünü [CAD ajanı deposunun](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/ed5c911a295d1468f5161e0c9903ba4400498de2) temiz bir çalışma kopyasında `AGENTS.md` ile aynı düzeye koy. Ajanı bu deponun kökünde başlat. `out/seramik-karo/` yeni sonuçlara ayrılacak.

İlk denemede yalnız [görev metnini](seramik-karo/REQUEST.md) ve [girdileri](seramik-karo/girdi/) ver. Tam çözümü ve [sunumu](seramik-karo/00-YAYIN.pdf) ayrı tut. Aşağıdaki istemler, yayındaki yöntemi denemen için hazırlanmış örneklerdir.

```text
turkisi-cad-agent deposunda AGENTS.md ve shared/workflow.md akışını izle.
Seramik karo çalışmasını koordine et. seramik-karo/REQUEST.md ile
seramik-karo/girdi/ içindeki dosyaları oku.
Rev C paftasını görsel olarak aç. İlandaki kesin bilgiler, paftadaki tahminler
ve ders kabulleri için üç sütun oluştur. Sıfır kotunu ve arka yüzden
ölçülecek kalınlıkları açıkla. Fotoğraftaki gölgelerden ölçü çıkarma.

build123d kullan. İki eğik boyu bağımsız denetime ayır. Modelden önce
bölge alanlarını ve beklenen hacmi hesaplat. Modelleme, doğrulama ve
tasarım incelemesini ayrı oturumlara ver. Her aşamanın kaydını tut.
Onaylanan modelden STEP ve görünüşleri üret, bağımsız incelemeye gönder.
Sonuçları ve teyit bekleyen konuları Türkçe bildir. Harici gönderim yapma.
```

## 2 · Her ajana kendi görevini ver

Koordinatör, her satır tamamlanınca sıradaki ajana yalnızca gereken dosyaları iletir. Sağ sütundaki bağlantıları kendi denemenden **sonra** karşılaştırma için aç.

| Aşama ve rol | Ajana vereceğin görev | Yayındaki örnek kayıtlar |
|---|---|---|
| 1 · Kaynak analisti | İlanı, paftayı, fotoğrafı ve ders kararlarını karşılaştır. Okların uçlarını izle. İki çaprazı kontrole ayır. | [Kaynaklar](seramik-karo/RE_INTAKE.md) · [Parametreler](seramik-karo/PARAM_TABLE.md) |
| 2 · Şartname yazarı | İsteği ve kaynak analizini oku. Her ölçünün kabul sınırını ve ölçüm yöntemini yaz. Alanları birer kez say. | [Şartname](seramik-karo/DESIGN_SPEC.md) |
| 3 · Modelci | Şartnamedeki düz ölçülerle parametrik katıyı kur. Her birleşimden sonra katı sayısını, hacmi ve sınırları ölç. | [Model](seramik-karo/seramik-karo-r1.py) · [Günlük](seramik-karo/MODEL_LOG.md) |
| 4 · Doğrulayıcı | Sabit modeli yeniden aç. Şartnamedeki her boyutu ve genel kontrolü CAD'de ölç. Ölçüm yöntemini de kaydet. | [Ham değerler](seramik-karo/measured-r1.json) · [Tablo](seramik-karo/VERIFY_R1.md) |
| 5 · Tasarım inceleyicisi | Özgün girdiler, şartname ve modelle başla. Kendi ölçülerini kaydet. İki çaprazı paftayla karşılaştır. Kesitleri incele ve bir hata senaryosunu dene. | [İkinci ölçüm](seramik-karo/rechecked-r1.json) · [Sapmalar](seramik-karo/DEVIATION_R1.md) · [Karar](seramik-karo/REVIEW_R1.md) |
| 6 · STEP aktarımı | Onaylı modeli ölç, dışa aktar ve dosya başlığını oku. STEP'i yeni oturumda açıp aynı ölçüleri tekrarla. | [STEP](seramik-karo/seramik-karo-r1.step) · [Karşılaştırma](seramik-karo/EXCHANGE_R1.md) |
| 7 · Görünüşleri hazırlayan ajan | Aynı revizyondan ön, üst, sağ ve izometrik görünüşleri hazırla. Dört kotu bir kesitte göster. İncelemede kullanılan görselleri koru. | [Görünüşler ve kesitler](seramik-karo/VIEWS.md) |
| 8 · Çıktı inceleyicisi | Kaynak ve STEP'i ayrı açıp ölç. Her görseli kontrol et. Sonra üreticinin raporlarıyla karşılaştır. | [Teslim incelemesi](seramik-karo/OUTPUT_REVIEW_R1.md) |

**Bağımsızlığı koru.** Modelci, doğrulayıcı ve tasarım inceleyicisi üç ayrı oturumda çalışır. Tasarım inceleyicisi kaynak analizini veya şartnameyi hazırlamış olamaz. Kendi ölçümlerini kaydedene kadar model günlüğünü ve doğrulayıcının sonuçlarını görmemeli. Çıktı inceleyicisi de denetlediği dosyaları üretmemiş olmalı. Ayrı oturum açamıyorsan bağımsız bir kişiden ölçüm iste. O zamana kadar çalışmayı taslak olarak işaretle.

## 3 · Bir karşı test yap

> Sol şeritle eğik bandı bir çalışma kopyasında tam köşede buluştur. Katı sayısı ve hacim doğru görünüyor mu? Ortak dik kenarı kaç yüz paylaşıyor? Kesitte taban hâlâ dolu mu?

<details>
<summary>Denemeden sonra R1 sonucunu göster</summary>

İnceleyici, `make_tile(corner_trim=0, trace=True)` denemesinde tek katı ve beklenen hacmi gördü. Buna rağmen **bir kenarı dört yüz paylaşıyordu**. `is_valid` doğru döndü, `is_manifold` yanlış döndü ve betik denemeyi durdurdu.

R1'de eğik bandın alt ucu X yönünde 0,001 mm kırpıldı. Her kenara iki yüz bağlandı. İnceleyici aradaki dar bölgede 7 mm dolu taban ölçtü. Bu yerel düzeltme yalnızca ders modeline aittir.

[Büyütülmüş köşeyi incele](seramik-karo/kontrol/kose.png) · [Karşı testi oku](seramik-karo/REVIEW_R1.md#karşı-test)

</details>

## 4 · Kararı kaydet

[CAD ajanı deposunda](https://github.com/TurkisiEngineering/turkisi-cad-agent) koordinatör `reverse` rotasını ve `step views` çıktılarını seçer. Yeni işi `init` ile açar, her devri tamamlandıktan sonra `record` ile gerçek oturum kimliğini kullanarak kaydeder. [İş akışındaki komutları](https://github.com/TurkisiEngineering/turkisi-cad-agent/blob/ed5c911a295d1468f5161e0c9903ba4400498de2/shared/workflow.md) depo kökünde çalıştır. Eski onayları yeni işe taşıma.

- **KALDI** sonucunda geometri hatasını yeni revizyonda düzelt ve yeniden ölç.
- **REVISE** sonucunda önce bulgulu kararı kaydet. Geometri değişecekse `revise` ile yeni revizyon aç. Üçüncü tasarım reddinde dur ve açık bulguları bildir.
- Yalnız teslim dosyası hatalıysa `redo-outputs` ile çıktıları yenile ve tekrar bağımsız incelet.

```sh
python tools/workflow.py check out/seramik-karo
```

Teslim için **`READY` ve çıkış kodu 0** birlikte gerekir. Bu komut kayıtları denetler. CAD ölçümlerini ajanlar yapar. Dersin onayı yalnızca nominal Rev C modelini ve teslim dosyalarını kapsar.
