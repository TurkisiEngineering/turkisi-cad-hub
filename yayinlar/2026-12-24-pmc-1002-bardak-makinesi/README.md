# PMC-1002 karton bardak makinesi · r3

[← Tüm yayınlar](../README.md) · [SolidCraft modeli](pmc-1002-r3.sc) · [STEP (ZIP)](pmc-1002-r3.step.zip) · [3B görüntüleyici (ZIP)](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-24-pmc-1002-bardak-makinesi/Goruntuleyici.zip) · [Ölçüler](OLCULER.md) · [Hesaplar](HESAPLAR.md) · [Tasarım şartnamesi](DESIGN_SPEC.md)

![Makinenin bir çevrimi: besleme kafası düz karton taslağı alıyor, üç taret birer adım ilerliyor, istasyonlar işlerini yapıyor](gorsel/genel.gif)

Ana mil bir tur attığında üç taret birer adım ilerler, istasyonlar işlerini yapar ve makineden bir bardak çıkar. Hepsini tek ana mil sürer. Montajda 1566 gövde var; `J_ana` mafsalını döndürünce bütün makine birlikte çalışır.

**Bu, PMC-1002'nin mühendislik yorumudur, üreticinin çizimi değildir.** Paper Machinery Corporation (PMC) ile bir bağlantımız yok. Yayımlanmış belgelerde bulunan ölçüleri aynen kullandık, gerisini çizimden ölçekledik, hesapladık ya da varsaydık. Hangisinin hangisi olduğu [OLCULER.md](OLCULER.md) içinde satır satır yazıyor.

## Düz kartondan bardağa

![Yalnız kartonlar görünüyor: düz taslak soldan geliyor, mandrene sarılıyor, dibi takılıp kıvrılıyor, ağzı kıvrılıp makineden çıkıyor](gorsel/karton.gif)

Makine gizlenince süreç ortaya çıkıyor: taslaklar, sarılmış gövdeler ve kıvrılmış bardaklar aynı anda işleniyor, ana milin her turunda hepsi bir sonraki işe geçiyor.

1. **Besleme.** Vakumlu kafa düz gövde taslağını alır, transfer taretinin tutucusuna verir. İki ısıtıcı taslağın kenarlarını ısıtır.
2. **Dip hazırlama.** Dip bandından bir disk kesilir, eteği çekilerek mandrenin ucuna takılır.
3. **Sarma.** Alttan gelen pabuç taslağı mandrene bastırır, iki kanat iki yandan sarar, kıskaç dikişi tutar.
4. **Dip kapatma.** Gövdenin ucu ısıtılır, dibin üstüne kıvrılır ve tırtıllı merdaneyle sıkıştırılır.
5. **Ağız.** Bardak ağız taretindeki kalıba geçer, yağlanır, ağzı iki adımda kıvrılır ve hava ile dışarı atılır.

## Yakından bakın

| Sarma: pabuç, kanatlar ve dikiş kıskacı | Üç taret, üç globoid kam, tek mil |
|---|---|
| ![Turuncu kanatlar alttan kalkıp kartonu mandrenin çevresine sarıyor](gorsel/sarma.gif) | ![Ana mildeki globoid kamlar transfer, mandren ve ağız taretlerini adım adım döndürüyor](gorsel/taretler.gif) |
| **Besleme ve transfer tareti** | **Ağız kıvırma** |
| ![Besleme kafası dönüyor, transfer tareti taslakları ısıtıcılardan geçiriyor](gorsel/besleme.gif) | ![Turuncu kıvırma kafaları bardağın ağzına yanaşıp geri çekiliyor](gorsel/agiz.gif) |
| **Dip ısıtma, içe kıvırma ve dip son işlem** | **Kaidenin altı: ana mil ve kamlar** |
| ![Dip istasyonları mandrene yanaşıp geri çekiliyor](gorsel/dip.gif) | ![Kaidenin altında dönen ana mil, globoid kamlar, zincirler ve kayışlar](gorsel/anamil.gif) |

GIF'ler montajın hareketinden, 4° aralıklı 90 konumla üretildi. Bir turu 4,5 saniyede gösterir; makinenin belgelenen en yüksek hızında (300 bardak/dk) bir tur 0,2 saniyedir, yani görüntü yaklaşık 22 kat yavaştır.

## Tek milden bütün makineye

Ana mil turunun 200°'lik bölümünde taretler durur, istasyonlar çalışır. Kalan 160°'de globoid kamlar taretleri bir sonraki konuma götürür.

![Bir ana mil turunda bütün hareketlerin zamanlaması](zamanlama.png)

| Bölüm | Adım | Süren eleman |
|---|---|---|
| Transfer tareti, 5 tutucu | 72° | Globoid kam |
| Mandren tareti, 7 mandren | 360°/7 | Globoid kam |
| Ağız tareti, 7 kalıp | 360°/7 | Globoid kam |
| Sarma pabucu, kanatlar, tutucu pimleri | Her turda bir kez | Ana mildeki ve çapraz mildeki kamlar |
| Dip ve ağız istasyonları | Her turda bir kez | Ana mille 1:1 dönen dikey miller, zincir ve kayışla |

## Ne ölçüldü?

Ana mil 0'dan 360°'ye döndürüldü, parçaların konumu 361 açıda SolidCraft'tan okundu.

| Denetim | Sonuç (r3) |
|---|---|
| Gövdeler | 1566 katı, hepsi kapalı |
| Senkron hareket | 68 hareketin hepsi zamanlama yasasına uyuyor; en büyük sapma 0,021 mm, sınır 0,05 mm |
| Mafsallar | 241 mafsalın hiçbiri açılmıyor |
| Yaylı izleyiciler | Hesaba göre 300 bardak/dk hızda bütün yaylar makarayı kamda tutuyor; en düşük sınır 305 bardak/dk ile transfer tutucusunda ([HESAPLAR.md](HESAPLAR.md)) |

**r3'te yinelenmeyenler.** Tam çevrim çakışma taraması en son r2'de yapıldı: 1.026.106 konum denetiminde istenmeyen girişim çıkmadı. r3'te eklenen yaylar yalnız sarma istasyonunda tarandı; çıkan tek çarpma, yay tablasının cıvata başlarına değmesi, giderildi. Bütün makine yeni parçalarla baştan taranmadı. STEP dosyası da ikinci bir CAD programında açılmadı.

## Bağımsız inceleme ne buldu?

r2'yi, modeli yapmayan iki ajan denetledi. [Ölçümde](gecmis/r2/VERIFY_R2.md) 69 satırın hepsi geçti, ama [tasarım incelemesi](gecmis/r2/REVIEW_R1.md) modeli geri çevirdi. Sarma pabucunu ve iki kanadı kama geri bastıran yay yoktu, dip son işlem yayı da üretim hızında zayıftı. Hareket yine de doğru görünüyordu, çünkü montajda teması kam bağlantısı sağlıyor. Aynı parçalar üretilse makara kamdan ayrılırdı.

r3 bu incelemenin yedi bulgusunu ele aldı: eksik yaylar eklendi, zayıflar kalınlaştırıldı, sarma çubuklarına kardan mafsal, redüktöre çıkış göbeği çizildi. Değişikliklerin tamamı [model günlüğünde](MODEL_LOG.md). **r3 bağımsız olarak yeniden ölçülmedi ve incelenmedi,** yani onaylanmış bir sürüm değil.

## Bilinen sınırlar

- **Zamanlama varsayımdır.** Kam açıları kaynaklarda yok. Çakışmadan çalışan bir düzen seçtik; gerçek zamanlama kartı bulunursa yasalar değiştirilip model yeniden kurulabilir.
- **Karton montajda rijittir.** Sarılırken ve kıvrılırken biçim değiştirmesi yalnız GIF'lerde ve görüntüleyicide canlandırıldı, ölçü kanıtı değildir.
- **Yalnız mekanizma var.** Elektrik, vakum ve hava tesisatı, ısıtıcı kontrolü, koruma kapakları ve bardak istifleyici yok.
- **Transfer kamı zorlanıyor.** Basınç açısı makaranın dış ucunda 49°, pratik sınır 45°.
- **Zincir ve kayışlar tam diş sayısına yuvarlanmadı,** gergi makaraları çizilmedi.
- **Prototip, sonlu elemanlar analizi ve imalat resmi yok.** Kuvvet, gerilme ve yay sonuçları hesaptır.

## Dosyalar

| İnceleme | Dosyalar |
|---|---|
| Model | [SolidCraft kaynağı](pmc-1002-r3.sc) · [STEP (ZIP)](pmc-1002-r3.step.zip) · [Model günlüğü](MODEL_LOG.md) |
| Görüntüleyici | [Goruntuleyici.zip](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-24-pmc-1002-bardak-makinesi/Goruntuleyici.zip): indirin, ZIP'i açın, içindeki HTML dosyasını tarayıcıda açın. Makineyi döndürür, bölümleri gizler, tıklanan parçanın adını gösterir. İnternet gerekmez |
| Ölçüler | [Okunur liste](OLCULER.md) · [CSV](olculer.csv) |
| Hareket ve hesap | [Zamanlama diyagramı](zamanlama.svg) · [Hesaplar](HESAPLAR.md) |
| Denetim | [r2 ölçüm raporu](gecmis/r2/VERIFY_R2.md) · [r2 tasarım incelemesi](gecmis/r2/REVIEW_R1.md) · [r2 şartnamesi](gecmis/r2/DESIGN_SPEC.md) |
| Kaynak | [Kurulum kılavuzu](kaynak/KILAVUZ.md) · [Python betikleri](kaynak/) |

SolidCraft 0.59.0'da `J_ana` mafsalını en çok 10° adımlarla sürün; tek seferde büyük bir açıya atlanınca çözücü yolda durabiliyor. STEP geometriyi ve montaj ağacını taşır, hareketi taşımaz.

Model elle çizilmedi: [turkisi-cad-agent](https://github.com/TurkisiEngineering/turkisi-cad-agent) iş akışında Claude Opus 5.6'nın yazdığı Python betikleri SolidCraft komutlarını üretiyor. PMC'nin bültenleri ve çizimleri telif nedeniyle burada yok, belgelerde yalnız numaraları geçiyor. İstek metni, kaynak dosya özetleri ve iş akışı kayıtları da bu klasöre alınmadı.
