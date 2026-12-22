# Marvin Bot Max · Kaynak ve ölçüm notu

**22 Aralık 2026** · [GitHub](https://github.com/kranthie/marvin-bot) · [STEP sürümü](https://github.com/kranthie/marvin-bot/releases/tag/cad-latest) · [İncelenen kaynak ağacı](https://github.com/kranthie/marvin-bot/tree/e03c4c4f9f91ff11727429f84e99ba5094f5a030)

**Yayın kredisi** Marvin Bot Max © 2026 The Marvin Bot contributors, CERN-OHL-S-2.0. AmazingHand © Pollen Robotics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Türkişi Engineering, ölçüm, alt montaj seçimi ve görselleştirme, 22.12.2026.

## Dosyalar

- Arşiv içindeki `marvin_bot_max.step` özgün 241.671.917 baytlık dosya. [GitHub indirme bağlantısı](https://github.com/kranthie/marvin-bot/releases/download/cad-latest/marvin_bot_max.step.zip) değişken bir etikete bağlıdır. Bu kopya 6 Aralık 2026 tarihli 840365702 numaralı sürüm ekidir. GitHub'ın yayımladığı SHA-256 ile ZIP birebir eşleşti. Commit ve iki özet [kaynak.json](kaynak.json) içinde. [İndirilen arşiv](marvin_bot_max.step.zip) korunmuştur.
- [Ayaklar.step](Ayaklar.step) ders için hazırlanan 8.089.036 baytlık türev. Her iki ayak ile iki bilek artısına ait dört alt montajın BREP geometrisi ve yerleşimleri korundu. Diğer modüller, renk ve sunum kayıtları çıkarıldı, kök etiketi değiştirildi. Katı ölçüleri ve konumları tekrar yüklenerek doğrulandı. Donanım türevi CERN-OHL-S-2.0 koşullarıyla sunulur. SHA-256 `63874fa6730090f90bdd12509ecb027844a14e57afd64a2a6cfa571534969a56`.
- [Tam robot resmi](Marvin-Max.png) ile [açılmış sol ayak](Ayak-Modulu.png) bu STEP kopyasından OCP ile oluşturulan üçgenler kullanılarak Blender Cycles'ta render edildi. Malzemeler anlatım için yeniden renklendirildi. Sol ayak görselinde düşey konumlar ayrıştırıldı. Dokunulmamış montaj konumlarını STEP içinde inceleyin.
- [Tasarım görevi](GOREV.md) canlı derste uygulanacak değişikliği tarif eder. İki STEP dosyası başlangıç geometrisidir.

## Kaynak sürümünün kapsamı

[Donanım kaynağı](https://github.com/kranthie/marvin-bot/tree/e03c4c4f9f91ff11727429f84e99ba5094f5a030/cad) ve [tasarım tanımı](https://github.com/kranthie/marvin-bot/tree/e03c4c4f9f91ff11727429f84e99ba5094f5a030/description) için ana lisans [CERN-OHL-S-2.0](lisans/LICENSES/CERN-OHL-S-2.0.txt). [Lisans ayrımı](lisans/LICENSES/README.md), [NOTICE](lisans/NOTICE) ve [üçüncü taraf el bildirimi](lisans/description/third_party/amazing_hand/LICENSE) bu klasörde. [AmazingHand](https://github.com/pollen-robotics/AmazingHand) mekanik tasarımının atfı korunmuştur. Depo yazılımının genel Apache-2.0 lisansı ile donanım lisansı ayrıdır.

Seçilen [kaynak sürümündeki STEP dışa aktarımı](https://github.com/kranthie/marvin-bot/blob/e03c4c4f9f91ff11727429f84e99ba5094f5a030/tools/export_step.py) analitik CAD parçalarını basitleştirilmiş çok yüzlü kabuklar, motor temsilleri ve eller ile birlikte içeriyor. İndirilen depodan kod çalıştırılmadı. Sürümün [README](https://github.com/kranthie/marvin-bot/blob/e03c4c4f9f91ff11727429f84e99ba5094f5a030/README.md) belgesinde tasarım simülasyon aşamasında. Ana dalın daha yeni sürümleri farklı boyda olabilir.

## Ölçüm sonuçları

- Kaynak metinde AP214, 28 ana modül, 448 alt bileşen ilişkisi ve 435 katı BREP kaydı var. OCP 8.0.1.1 bütün modülleri ayrı ayrı, montaj koordinatlarında okudu. 420 yaprak bileşen, 434 katı ve toplam 78.981 yüz bulundu. Malzeme zarfı X × Y × Z yönlerinde yaklaşık 318,802 × 535,433 × 1.429,827 mm.
- [Tam veri](olcumler.json) bileşen bazında yönlü hacimleri, yüzleri, isimleri, hiyerarşiyi ve sınır kutularını içerir. Katı içeren bileşenlerin mutlak hacim toplamı yaklaşık 16,683 litre. Kesişimler düşülmedi ve kusurlu kayıtlar var. Bu toplamdan fiziksel kütle veya dolu malzeme hacmi çıkarılmamalı.
- Kaynak kusurları arasında `left_forearm_cover` bileşeninin katı olarak okunamaması, `head_shell_back` ve `right_shoe_cover` için ters işaretli hacimler, ellerde ve bazı kablo temsillerinde çok küçük ya da sıfır hacim var. Sağ ayakkabı arka kapağı mutlak 0,354 mm³ iken sol kapak 10.723,788 mm³. Sağ kapak bu nedenle simetri referansı olamaz. Özellikle el ve kapakların görselde eksik görünmesi bu sürümden kaynaklanır.
- [Ayakların kabul testi](ayak-test.json) her iki tarafta BRepCheck doğrulamasından geçen 26 katı gösteriyor. Tam montajdaki 26 parça ile sınır kutuları ve hacimleri karşılaştırıldı. İki tarafta taban-şasi, şasi-bilek ve taban-bilek en yakın mesafeleri 0,50 / 37,50 / 42,00 mm. Altı geometrik kesişim testi sıfır hacim verdi. Bütün olası parça çiftleri taranmadı.

## Yeniden üretme

İşlemleri bu dizinde ve sırasıyla çalıştırın. [incele.py](incele.py) özgün STEP özetini doğrular, ara klasöründe modülleri, adlandırılmış STL dosyalarını ve ölçüm tablolarını üretir. [ayak.py](ayak.py) çalışma montajını türetir ve doğrular. [cekim.py](cekim.py) yalnız yerel üçgenleri kullanır. Önce tam robot ZIP dosyasını bu dizine açın. Python ortamında OCP 8 ve NumPy bulunmalıdır.

```powershell
python -B -X utf8 incele.py
python -B -X utf8 ayak.py
& 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' -b --factory-startup -t 6 --python-exit-code 1 -P cekim.py
```
