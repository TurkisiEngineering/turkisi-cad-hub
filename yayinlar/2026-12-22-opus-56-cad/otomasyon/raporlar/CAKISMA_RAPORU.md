# ÇAKIŞMA RAPORU

Yöntem: kaydedilmiş `.sc` dosyasının kopyasında `J_ana` sürüldü, her konumda `inspect.interference` çalıştı (salt okunur). Hacim eşiği programın temas sınırı 0,01 mm³ altındaki izleri de listeler.

| ölçüt | istenen | yapılan |
|---|---|---|
| ilk tur | 0–360°, en çok 2° adım | 180 konum, 2° adım (0..358°), 100,0 % |
| sonraki beş çevrim | kritik konumlar | 55 konum (her turda 11: indeks ortası, yerleştirme, pres girişi, alt konum, tahliye, dönüş) |
| programın hesaplayamadığı çift | 0 | 12 kayıt, hepsi makara–kam teğet teması; boşluk ölçümünde aralık 0,001–0,007 mm |
| hangi çiftler | hareketli gövdeler ile görünen bütün gövdeler | aynı katı grubun içi ve sabit–sabit çiftler açıyla değişmez; onlar θ = 0'da bir kez tam tarandı (sonuç: makara–kam teğeti dışında kayıt yok) |
| 2,0 mm³ üstü izinsiz çakışma | 0 | **0** |

## Bulunan bütün kayıtlar

| gövde çifti | en büyük hacim [mm³] | θ | konum sayısı | açıklama | sınıf |
|---|---|---|---|---|---|
| Doner_tabla_plakasi:1 ↔ Mandal_bilyasi:1 | 15,525 | 30° | 67 | Taranan dosyada bilya dışarıda sabitti. Son dosyada geri çekilmiş konuma alındı ve yeniden ölçüldü: 0 kayıt (raporlar/son_kontrol.json) | düzeltildi |
| Magazin_yatagi:1 ↔ robot_p | 1,971 | 2° | 16 | parça kızak yatağında | kayma teması |
| Yuva:6 ↔ robot_p | 1,446 | 150° | 7 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:5 ↔ robot_p | 1,446 | 510° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:4 ↔ robot_p | 1,446 | 870° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:3 ↔ robot_p | 1,446 | 1230° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:2 ↔ robot_p | 1,446 | 1590° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| Yuva:1 ↔ robot_p | 1,446 | 1950° | 1 | parça yuvanın dayama yüzüne oturuyor | oturma teması |
| koc_b ↔ yuva2_p | 0,261 | 248° | 33 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva1_p | 0,191 | 610° | 3 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva0_p | 0,191 | 970° | 3 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva5_p | 0,191 | 1330° | 3 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva4_p | 0,191 | 1690° | 3 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| koc_b ↔ yuva3_p | 0,191 | 2050° | 3 | burç parçanın deliğine giriyor (nominal Ø20 / Ø20) | geçme teması |
| Kaldirici_basi:1 ↔ bicak_p | 0,105 | 198° | 24 | kaldırıcı başı parçanın altına değiyor | taşıma teması |
| Kaldirici_basi:1 ↔ bicak_b | 0,078 | 192° | 16 | kaldırıcı başı parçanın altına değiyor | taşıma teması |
| yuva1_p ↔ zimba_b | 0,059 | 248° | 9 | burç parçanın pahına oturuyor | oturma teması |
| Burc_zimbasi:1 ↔ yuva1_yuk | 0,056 | 274° | 2 | aynı yüzde duran parçalar | temas izi |
| yuva0_p ↔ zimba_b | 0,046 | 610° | 1 | burç parçanın pahına oturuyor | oturma teması |
| yuva5_p ↔ zimba_b | 0,046 | 970° | 1 | burç parçanın pahına oturuyor | oturma teması |
| yuva4_p ↔ zimba_b | 0,046 | 1330° | 1 | burç parçanın pahına oturuyor | oturma teması |
| yuva3_p ↔ zimba_b | 0,046 | 1690° | 1 | burç parçanın pahına oturuyor | oturma teması |
| yuva2_p ↔ zimba_b | 0,046 | 2050° | 1 | burç parçanın pahına oturuyor | oturma teması |
| Parca_surgusu:1 ↔ alma_p | 0,039 | 170° | 1 | sürgü parçayı itiyor | itme teması |
| Olcu_probu:1 ↔ yuva3_tam | 0,028 | 274° | 2 | aynı yüzde duran parçalar | temas izi |
| Magazin_yatagi:1 ↔ surgu_p | 0,012 | 150° | 6 | parça kızak yatağında | kayma teması |
| M6x20_bas:1 ↔ bicak_p | 0,011 | 206° | 6 | kaldırıcı vidası parça altında | taşıma teması |
| M6x20_bas:1 ↔ bicak_b | 0,009 | 198° | 5 | kaldırıcı vidası parça altında | taşıma teması |
| Koc_ucu:1 ↔ yuva2_p | 0,004 | 252° | 2 | koç ucu parça üst yüzünde (Z 400) | pres teması |
| Koc_ucu:1 ↔ yuva2_tam | 0,003 | 252° | 2 | koç ucu parça üst yüzünde (Z 400) | pres teması |
| Kavrayici_cene_1:1 ↔ robot_p | 0,002 | 98° | 2 | aynı yüzde duran parçalar | temas izi |
| Kavrayici_cene_2:1 ↔ robot_p | 0,002 | 98° | 2 | aynı yüzde duran parçalar | temas izi |
| Kaldirma_kolu_makarasi:1 ↔ Kam_kaldirma:1 | 0,000 | 0° | 223 | makara kam profiline teğet | kam teması |
| Kam_platform:1 ↔ Platform_kolu_makarasi:1 | 0,000 | 4° | 161 | makara kam profiline teğet | kam teması |
| Kam_magazin:1 ↔ Magazin_itme_cubugu_makarasi:1 | 0,000 | 8° | 153 | makara kam profiline teğet | kam teması |
| Burc_kolu_makarasi:1 ↔ Kam_burc_itici:1 | 0,000 | 8° | 130 | makara kam profiline teğet | kam teması |
| Kam_pres:1 ↔ Pres_kolu_makarasi:1 | 0,000 | 24° | 5 | makara kam profiline teğet | kam teması |
| Kam_salinim:1 ↔ Salinim_kolu_makarasi:1 | 0,000 | 64° | 10 | makara kam profiline teğet | kam teması |
| Itici_cubugu_makarasi:1 ↔ Kam_tahliye_itici:1 | 0,000 | 268° | 2 | makara kam profiline teğet | kam teması |

İş parçası ve burç kopyaları için kısa adlar: `robot_p` kavrayıcıdaki parça, `surgu_p` sürgüdeki, `yuvaN_p` N numaralı yuvadaki, `koc_b` koç ucundaki burç, `zimba_b` yerleştirme zımbasındaki, `kaldirici_*` ve `bicak_*` tahliyedeki.

## En küçük boşluklar (hareketli mekanizma ile çevresi)

`inspect.clearance`, 18 konum (20° adım), son dosya, salt okunur. Çalışırken bilerek temas eden çiftler (koç–parça, zımba–parça, kavrayıcıdaki parça–yuva) yalnız tabla dönerken verilir. Robot kolu ile muhafaza arası bütün konumlarda 60 mm'den büyük çıktı.

| çift | en küçük boşluk [mm] | θ |
|---|---|---|
| kavrayıcı ve robottaki parça ↔ parça kulesi | 4,76 | 260° |
| tahliye kaldırıcı ↔ döner tabla ve yuvalar | 1,00 | 280° |
| tahliye bıçağı ↔ robot kolu ve parça | 2,86 | 80° |
| kavrayıcı ve robottaki parça ↔ üst platform | 28,56 | 220° |
| kavrayıcı ve robottaki parça (tabla dönerken, θ 20–100°) ↔ parça kulesi | 5,94 | 60° |
| koç ucu (tabla dönerken, θ 20–100°) ↔ tabladaki parçalar | 20,00 | 80° |
| platform takımları (tabla dönerken, θ 20–100°) ↔ tabladaki parçalar | 25,00 | 100° |
| tahliye kaldırıcı (tabla dönerken, θ 20–100°) ↔ döner tabla ve yuvalar | 3,00 | 40° |
| tahliye bıçağı (tabla dönerken, θ 20–100°) ↔ robot kolu ve parça | 2,86 | 80° |
| kavrayıcı ve robottaki parça (tabla dönerken, θ 20–100°) ↔ döner tabla ve yuvalar | 39,98 | 100° |
| kavrayıcı ve robottaki parça (tabla dönerken, θ 20–100°) ↔ üst platform | 29,95 | 100° |

## Bu tarama sırasında bulunup düzeltilenler

Muhafaza dikmesi ve kapı ile M8 cıvata başları, arka panel ile pres yay kutusu, kaldırıcı çatalı ile Cenevre çarkı, tahliye bıçağı ile robotun taşıdığı parça ve oluk, burç kulesi çıkışı, burç itici yarığı, salınım makara pimi ile kavrama yay tablası, platform kolu ile pivot mili, Ø45 denemesinde kule vidaları. Hepsi modelde düzeltildi ve yeniden tarandı.

## Son dosya ile taranan dosya

Taranan dosya ile teslim dosyasının 511 gövdesi hacim, sınır kutusu ve ağırlık merkeziyle karşılaştırıldı (`raporlar/tarama_esdegerlik.json`). Yalnız mandal bilyası ve yayı farklıdır; ikisi son dosyada ayrıca ölçüldü.

## Uzak açılarda ölçüm yöntemi

İlk denemede 0°'dan 1020°'ye tek komutla gidilince eklem çözücüsü yanlış konumda kaldı ve sahte çakışmalar çıktı. Sonraki beş çevrim bu yüzden en çok 24° adımlarla yürünerek ölçüldü ve her konumda on bir eklem kuramla karşılaştırıldı: en büyük fark 0,025 mm.

## Sınırlar

- 2° adımların arasındaki konumlar ölçülmedi. En hızlı uçta 2° adım en çok yaklaşık 4,3 mm yol eder.
- Yaylar en sıkışık boyda ve sabit; açılan yayın hareketli parçayla ilişkisi denetlenmedi.
- Parça el değiştirirken iki taşıyıcıdaki kopya aynı anda gösterilmez; geçiş açısı kuramdan gelir.
