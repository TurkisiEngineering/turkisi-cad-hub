# Hareketli mengene · r1

SolidCraft 0.53.0 · 17 Aralık 2026 · [hareket-r1.sc](hareket-r1.sc)

Girdi mengene-r2.sc kapalı durumda kopyalandı. Parçaların katı geometrisi değişmedi. Bileşen, mafsal ve hareket çalışmaları SolidCraft MCP üzerinden açık belgede oluşturuldu. Dosya kapalı konumda kaydedildi. P05 tek sürücü, eksen −X. P01 zemine sabit. Ayar vidası ve bağlantı elemanları sıkılmış konumda. P03 ile P04 arasındaki eksen sanal, kaynakta eksik olan pim eklenmedi.

## Montaj ilişkileri

|Ad|Tür|A|B|Orijin XYZ (mm)|Eksen|
|---|---|---|---|---|---|
|G1 Tasiyici|rigid|P01|P02|0.00000, 3.09880, -9.65200|—|
|G2 Tapa|rigid|P07|H4|0.00000, 87.99210, -102.19588|—|
|G3 Ust rondela|rigid|P03|H2-a|0.00000, 65.41770, 81.53400|—|
|G4 Alt rondela|rigid|P03|H2-b|0.00000, 45.42790, 81.53400|—|
|G5 Ust somun|rigid|H2-a|H3-a|0.00000, 67.77990, 81.53400|—|
|G6 Alt somun|rigid|H2-b|H3-b|0.00000, 43.06570, 81.53400|—|
|G7 Baski vidasi|rigid|H3-b|H1|0.00000, 37.47770, 81.53400|—|
|J1 Yan kol|revolute|P02|P05|0.00000, 23.67280, -9.39800|-1.00000, 0.00000, 0.00000|
|J2 Catal|revolute|P02|P03|0.00000, 55.42280, -41.14800|-1.00000, 0.00000, 0.00000|
|J3 Sanal pim|revolute|P03|P04|0.00000, 55.42280, -9.39800|-1.00000, 0.00000, 0.00000|
|J4 Muylu|revolute|P01|P07|0.00000, 61.97600, -96.77400|-1.00000, 0.00000, 0.00000|
|J5 Mil|slider|P07|P06|0.00000, 61.97600, -96.77400|0.00000, 0.27708, 0.96085|
|J6 Ust pim|revolute|P05|P04|0.00000, 87.17280, -9.39800|-1.00000, 0.00000, 0.00000|
|J7 Mil ucu|revolute|P05|P06|0.00000, 87.17280, -9.39800|-1.00000, 0.00000, 0.00000|

## Aşama kontrolü

|Aşama|Katı|Hacim mm³|En küçük XYZ mm|En büyük XYZ mm|Çelişki|
|---|---:|---:|---|---|---:|
|Bileşenler|13|394528.30323|-40.67556, -0.00000, -206.51198|40.67556, 107.32770, 94.23400|0|
|Açık zincir|13|394528.30323|-40.67556, -0.00000, -206.51198|40.67556, 107.32770, 94.23400|0|
|Dört çubuk|13|394528.30323|-40.67556, -0.00000, -206.51198|40.67556, 107.32770, 94.23400|0|
|Piston halkası|13|394528.30323|-40.67556, -0.00000, -206.51198|40.67556, 107.32770, 94.23400|0|
|Çevrim sonu|13|394528.30323|-40.67556, -0.00000, -206.51198|40.67556, 107.32770, 94.23400|0|

## Hareket ve sınırlar

|Çalışma|Adım|Kol açısı °|Giriş °|Mil mm|
|---|---:|---:|---:|---:|
|Ac - Kapat 95|0|0.000000|0.000000|0.000000|
|Ac - Kapat 95|25|13.912428|25.198376|-27.628727|
|Ac - Kapat 95|40|47.500000|40.557130|-43.788538|
|Ac - Kapat 95|55|81.087572|50.503260|-52.504346|
|Ac - Kapat 95|70|95.000000|54.648996|-55.318220|
|Ac - Kapat 95|100|71.250000|47.667790|-50.257846|
|Ac - Kapat 95|140|0.000000|0.000000|0.000000|
|Kisa cevrim 53|0|0.000000|0.000000|0.000000|
|Kisa cevrim 53|25|7.761670|19.638609|-21.489092|
|Kisa cevrim 53|40|26.500000|32.544151|-35.584951|
|Kisa cevrim 53|55|45.238330|39.814941|-43.060802|
|Kisa cevrim 53|70|53.000000|42.293743|-45.457959|
|Kisa cevrim 53|100|39.750000|37.924563|-41.173008|
|Kisa cevrim 53|140|0.000000|0.000000|0.000000|

D1–D3 ve D11–D13 için dönüşüm matrisleri [tam çevrim](motion.export.json) ve [kısa çevrim](motion.export53.json) dosyalarında bulunur. D4–D10 için [eklem listesi](end-joints.json) ve [sürücü değerleri](studies.json) kaydedildi. 141 tam çevrim örneğinde aynı pimin iki bağlantı noktası arasındaki en büyük fark 0,000001 mm altında.

Milin arka ucu ve kör yuva dibi için eksenel koordinatlar −40,46280 ve −85,99932 mm. Kapalı durumda kullanılabilen mesafe 45,53652 mm. 53° çalışmasında en az 0,07856 mm eksenel boşluk kaldı. 95° katalog hareketinde [SolidCraft taraması](rod-contact.json) 9,78 mm girişim ve 755,77 mm³ kesişim buldu. [Bağlantı grubu taraması](bars-contact.json) 25 konumda P04 ve P05 arasında kaynakta da bulunan 6,04 mm³ kesişimi gösterdi. Bu taramalar tam fiziksel çalışma onayı sağlamaz.

Komutlar ve işlemler [assembly.py](assembly.py), [motion.py](motion.py), [show.py](show.py) ve [actual.py](actual.py) içinde. Geometri korunduğu için ölçü parametreleri aynıdır. Bu ilk hareket revizyonudur.
