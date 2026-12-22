# ÇAKIŞMA RAPORU

Yöntem: kaydedilmiş `.sc` dosyasının kopyasında `J_ana` sürüldü, her konumda `inspect.interference` çalıştı (salt okunur). Hacim eşiği programın temas sınırı 0,01 mm³ altındaki izleri de listeler.

| ölçüt | istenen | yapılan |
|---|---|---|
| ilk tur | 0–360°, en çok 2° adım | 180 konum, 2° adım (0..358°), 100,0 % |
| sonraki beş çevrim | kritik konumlar | 75 konum (her turda 15: indeks ortası, yerleştirme, pres girişi, alt konum, tahliye, dönüş) |
| programın hesaplayamadığı çift | 0 | 12 kayıt, hepsi makara–kam teğet teması. Aynı 12 konumda ölçülen uzaklık 0,001–0,007 mm; ±0,25° yanındaki 24 konumun 19 tanesi hesaplandı, en büyük ortak hacim 0,000 mm³ (`raporlar/teget.json`) |
| hangi çiftler | hareketli gövdeler ile görünen bütün gövdeler | aynı katı grubun içi ve sabit–sabit çiftler açıyla değişmez; onlar θ = 0'da bir kez tam tarandı (sonuç: makara–kam teğeti dışında kayıt yok) |
| 2,0 mm³ üstü izinsiz çakışma | 0 | **0** |

## Bulunan bütün kayıtlar

| gövde çifti | en büyük hacim [mm³] | θ | konum sayısı | açıklama | sınıf |
|---|---|---|---|---|---|
| Magazin_yatagi:1 ↔ robot_p | 1,971 | 2° | 21 | parça kızak yatağında | kayma teması |
| Yuva:6 ↔ robot_p | 1,446 | 150° | 7 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:5 ↔ robot_p | 1,446 | 510° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:4 ↔ robot_p | 1,446 | 870° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:3 ↔ robot_p | 1,446 | 1230° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:2 ↔ robot_p | 1,446 | 1590° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:1 ↔ robot_p | 1,446 | 1950° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| koc_b ↔ yuva2_p | 0,196 | 248° | 33 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva1_p | 0,170 | 604° | 5 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva0_p | 0,170 | 964° | 5 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva5_p | 0,170 | 1324° | 5 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva4_p | 0,170 | 1684° | 5 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva3_p | 0,170 | 2044° | 5 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| Kaldirici_basi:1 ↔ bicak_p | 0,105 | 198° | 29 | kaldırıcı başı parçanın altına değiyor | taşıma teması |
| Burc_zimbasi:1 ↔ yuva1_yuk | 0,056 | 274° | 2 | burcun omzu parçanın üst yüzünde | oturma teması |
| Kaldirici_basi:1 ↔ bicak_b | 0,046 | 192° | 21 | kaldırıcı başı parçanın altına değiyor | taşıma teması |
| Parca_surgusu:1 ↔ alma_p | 0,039 | 170° | 1 | sürgü parçayı itiyor | itme teması |
| Magazin_yatagi:1 ↔ surgu_p | 0,012 | 150° | 6 | parça kızak yatağında | kayma teması |
| M6x20_bas:1 ↔ bicak_p | 0,011 | 206° | 6 | kaldırıcı vidası parça altında | taşıma teması |
| M6x20_bas:1 ↔ bicak_b | 0,004 | 198° | 5 | kaldırıcı vidası parça altında | taşıma teması |
| Koc_ucu:1 ↔ yuva2_p | 0,004 | 252° | 2 | koç ucu parça üst yüzünde (Z 400) | pres teması |
| Koc_ucu:1 ↔ yuva2_tam | 0,003 | 252° | 2 | koç ucu parça üst yüzünde (Z 400) | pres teması |
| Kavrayici_cene_1:1 ↔ robot_p | 0,002 | 98° | 2 | aynı yüzde duran parçalar | temas izi |
| Kavrayici_cene_2:1 ↔ robot_p | 0,002 | 98° | 2 | aynı yüzde duran parçalar | temas izi |
| Kaldirma_kolu_makarasi:1 ↔ Kam_kaldirma:1 | 0,000 | 0° | 238 | makara kam profiline teğet | kam teması |
| Kam_platform:1 ↔ Platform_kolu_makarasi:1 | 0,000 | 4° | 171 | makara kam profiline teğet | kam teması |
| Kam_magazin:1 ↔ Magazin_itme_cubugu_makarasi:1 | 0,000 | 8° | 173 | makara kam profiline teğet | kam teması |
| Burc_kolu_makarasi:1 ↔ Kam_burc_itici:1 | 0,000 | 8° | 145 | makara kam profiline teğet | kam teması |
| Kam_pres:1 ↔ Pres_kolu_makarasi:1 | 0,000 | 24° | 5 | makara kam profiline teğet | kam teması |
| Kam_salinim:1 ↔ Salinim_kolu_makarasi:1 | 0,000 | 64° | 10 | makara kam profiline teğet | kam teması |
| Itici_cubugu_makarasi:1 ↔ Kam_tahliye_itici:1 | 0,000 | 268° | 2 | makara kam profiline teğet | kam teması |

İş parçası ve burç kopyaları için kısa adlar: `robot_p` kavrayıcıdaki parça, `surgu_p` sürgüdeki, `yuvaN_p` N numaralı yuvadaki, `koc_b` koç ucundaki burç, `kaldirici_*` ve `bicak_*` tahliyedeki, `oluk_*` oluktaki, `dusen_b` S3'te düşen (ara konum), `alma_p` alma noktasında bekleyen. Sonek `_p` parça, `_b` burç, `_yuk` yuvadaki ön yerleşmiş burç, `_tam` preslenmiş burç.

## En küçük boşluklar (hareketli mekanizma ile çevresi)

`inspect.clearance`, 18 konum (20° adım), r6 dosyası, o açıda görünen gövdeler, salt okunur. Çalışırken bilerek temas eden çiftler (koç–parça, zımba–parça, kavrayıcıdaki parça–yuva) yalnız tabla dönerken verilir. 60 mm'den büyük boşluklar listeye girmez.

| çift | en küçük boşluk [mm] | θ |
|---|---|---|
| kavrayıcı ve robottaki parça ↔ parça kulesi | 4,76 | 260° |
| tahliye kaldırıcı ↔ döner tabla ve yuvalar | 1,00 | 280° |
| tahliye bıçağı ↔ robot kolu ve parça | 2,86 | 80° |
| kavrayıcı ve robottaki parça ↔ üst platform | 28,56 | 220° |
| kavrayıcı ve robottaki parça (tabla dönerken, θ 20–100°) ↔ parça kulesi | 5,94 | 60° |
| koç ucu (tabla dönerken, θ 20–100°) ↔ tabladaki parçalar | 20,00 | 80° |
| platform takımları (tabla dönerken, θ 20–100°) ↔ tabladaki parçalar | 25,00 | 20° |
| tahliye kaldırıcı (tabla dönerken, θ 20–100°) ↔ döner tabla ve yuvalar | 3,00 | 40° |
| tahliye bıçağı (tabla dönerken, θ 20–100°) ↔ robot kolu ve parça | 2,86 | 80° |
| kavrayıcı ve robottaki parça (tabla dönerken, θ 20–100°) ↔ döner tabla ve yuvalar | 39,98 | 100° |
| kavrayıcı ve robottaki parça (tabla dönerken, θ 20–100°) ↔ üst platform | 29,95 | 100° |

## İstekte özellikle sorulan on durum ve bir ek

| durum | sonuç | dayanak |
|---|---|---|
| Cenevre piminin yarığa girişi ve çıkışı | çakışma yok; pim–yarık boşluğu 0,049–0,050 mm; kurama göre giriş teğetsel | CAD ölçümü, 2° adım; giriş açısı sonraki beş turda da (tur + 2°) ölçüldü. Temas çözülmedi |
| Kilitleme diski | çakışma yok; duruşta kilit yüzeyi boşluğu 0,099–0,100 mm | CAD ölçümü. Kilit yayının uçlarında tablayı mandal pimi ve yuva pahı karşılar (`EKSIKLER.md` E7) |
| Burç itici ve yeni burç ile yerleştirme zımbası | itici–zımba en az 2,43 mm (210°); yeni burç–zımba en az 2,00 mm (160°); ölçüt 2,0 mm | CAD ölçümü, 28 konum |
| Robot ile döner tabla arası | tabla dönerken en az 39,98 mm (100°) | CAD ölçümü, 20° adım |
| Kavrayıcı–iş parçası teması | V yüzleri parçaya teğet, kayıt en çok 0,002 mm³; çene kuvveti 35 N, kayma emniyeti 5,5 | temas CAD ölçümü, kuvvet analitik |
| Kam takipçisinin temas kaybı | makara bütün konumlarda profile teğet; yay kuvveti dokuz kamda da ataletten büyük | temas CAD ölçümü, kuvvet analitik. Makara sıçraması için dinamik benzetim yapılmadı |
| Pres koçunun sınırları | strok 35,00 mm, alt konum Z 400; strok sonu koç ucunun dişiyle ayarlanır | CAD ölçümü. Kurs aşımı dayaması yok |
| Toggle tekilliği | alt konumda kol düşeyle 3° yapar, ölü noktayı geçmez | CAD ölçümü ve analitik |
| Magazin ve tahliye sıkışması | riskler ve önlemler `MAGAZIN_SIKISMA.md` dosyasında | değerlendirme; deney yok |
| Hareketli parça–şase | taranan konumlarda izinsiz çakışma yok | CAD ölçümü |
| Montaj ve bakım erişimi | yöntem ve açıklıklar `MONTAJ_BAKIM.md` dosyasında | değerlendirme; takım gövdesiyle ölçüm yapılmadı |

## Taranan dosya

Tarama teslim dosyasının kendisinde yapıldı (sha256 ilk 16: `eb47f60b0381d767`).

## Taramalarda bulunup düzeltilenler

Muhafaza dikmesi ve kapı ile M8 cıvata başları, arka panel ile pres yay kutusu, kaldırıcı çatalı ile Cenevre çarkı, tahliye bıçağı ile robotun taşıdığı parça ve oluk, burç kulesi çıkışı, burç itici yarığı, salınım makara pimi ile kavrama yay tablası, platform kolu ile pivot mili, tabla dönerken mandal bilyası, Ø45 denemesinde kule vidaları. r2'de yanlış açıda yerleşen kama ve pimler. r3'te Ø45 parçayla bıçak, kule vidaları ve oluk ağzı. Hepsi modelde düzeltildi ve yeniden tarandı.

## Uzak açılarda ölçüm yöntemi

İlk denemede 0°'dan 1020°'ye tek komutla gidilince eklem çözücüsü yanlış konumda kaldı ve sahte çakışmalar çıktı. Sonraki beş çevrim bu yüzden en çok 24° adımlarla yürünerek ölçüldü ve her konumda on bir eklem kuramla karşılaştırıldı: en büyük fark 0,025 (mm ya da °).

## Eşik

2 mm³ altındaki kayıtlar yok sayılmadı, yukarıda tek tek listelendi. Eşik, nominal ölçüde birbirine oturan yüzeylerin (parça–yuva, burç–delik) sayısal temas izlerini gerçek girişimden ayırmak için seçildi.

## Sınırlar

- 2° adımların arasındaki konumlar ölçülmedi. En hızlı uçta 2° adım en çok yaklaşık 4,3 mm yol eder.
- Yaylar en sıkışık boyda ve sabit; açılan yayın hareketli parçayla ilişkisi denetlenmedi.
- Parça el değiştirirken iki taşıyıcıdaki kopya aynı anda gösterilmez; geçiş açısı kuramdan gelir.
- Burcun S3'te düşmesi (θ = 185–199°) tek ara konumla tarandı; ara yolun tamamı taranmadı. Kanal ve parça deliği aynı eksendedir.
- Yaylı takımların (S2 halkası, S5 probu, mandal pimi) serbest ve temas konumu tarandı, ikisinin arası taranmadı.
- Tamamlanan parça olukta tek ara konumda gösterilir ve taranır (θ = 262–345°); kayarken geçtiği yol taranmadı.
