# Pnömatik mengene · r1

17 Aralık 2026 · SolidCraft 0.53.0 · [mengene-r1.sc](mengene-r1.sc) · mm

Canlı SolidCraft MCP oturumunda boş belge üzerinde kuruldu. Kamera +Y yukarıda, ön +Z. Gövdeler kapalı konumda. [Canlı görünüm](mengene.png) ve [ara aşama](linkage.png).

## Girdiler ve yöntem

Ölçü ve kabul planı [DESIGN_SPEC.md](DESIGN_SPEC.md) ve [kaynak](girdi/spec.md) §4–6. Her gövde için hesap hedefleri ilgili satırdaki net hacim, eksen aralıkları ve yüz sayısıdır. Yüz bölünmeleri çekirdeğe göre değişir. İnç girdiler kit.py ile 25,4 çarpanıyla mm birimine dönüştürüldü. P01–05 için arms.py, P06–07 için cylinder.py, diğerleri için hardware.py kullanıldı. Eğik piston ekseni iki pim merkezini bağlar. Taban yan profili dış bölgenin kesilmesiyle elde edildi. P04 alt dudağın iç yüzü düz bitirildi.

|Girdi|Değer|Kontrol|
|---|---|---|
|YatakR|0,157 in|P01 muylu deliği, R2|
|MontajR|0,17 in|P02 montaj delikleri, D92|
|P01 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D1–D7|
|P02 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D8–D14|
|P03 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D15–D21|
|P04 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D22–D28|
|P05 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D29–D35|
|P06 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D36–D42|
|P07 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D43–D49|
|H1 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D50–D55|
|H2-a profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D56–D62|
|H2-b profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D63–D69|
|H3-a profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D70–D76|
|H3-b profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D77–D83|
|H4 profil ve eksenleri|Kaynak §4 ve §5, sabit eskiz noktaları ve özellik girdileri|D84–D90|

[montaj.json](montaj.json) dosyası geometri komutlarını çalıştırma sırasıyla içerir. Boş bir oturumda geometriyi tekrar ölçmek için `solidcraft-cli eval montaj.json` kullanılabilir. [stages.jsonl](stages.jsonl) her MCP grubunu ve ham ölçümü, [mcp-full.json](mcp-full.json) son ölçümü içerir. Montaj ilişkileri statiktir. Sabit profil noktaları ana ölçü değişikliklerini izlemez.

## Sınırlamalar

Üç diş SolidCraft modeled thread ile oluşturuldu. H1 standart sağ 3/8-16 UNC, uç pahlı. Özel faz, düzlük ve çıkış biçimi kesin doğrulanmadı. Arka portlar standart 1/8-27 NPT. P07 tekil kesit örneklemesinde kök yarıçapı hedefin yaklaşık 0,23 mm altında, üst port faz farkı yaklaşık 0,37 mm. Kaynak §5.1 tanısal uyuşmazlıkları için şartnameye bakın. İlk revizyon, önceki bulgu yok.

## Canlı aşama ölçümleri

Her satırda işlem grubundan sonraki değişen gövde veya son birleştirme gövdesi gösterilir.

|Sıra|İşlemler|Katı adedi|Gövde|Hacim mm³|En küçük XYZ mm|En büyük XYZ mm|
|---|---|---:|---|---:|---|---|
|1|P01 Taban (extrude)|1|P01|75778.6249|-36.3728, -0.0000, -107.1880|36.3728, 81.2800, 0.0000|
|2|P01 Yan kontur (extrude)|1|P01|50115.3037|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|3|P01 BoyunR (cylinder)|1|P01|50148.7347|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|4|P01 YatakR (cylinder)|1|P01|50816.6297|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|5|P01 BoyunL (cylinder)|1|P01|50850.0607|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|6|P01 YatakL (cylinder)|1|P01|51517.9556|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|7|P01 Muylu delikleri (cylinder)|1|P01|50832.7135|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|8|P01 Oval 1 -0.38 (extrude)|1|P01|50649.1609|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|9|P01 Oval 1 -1.63 (extrude)|1|P01|50465.6083|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|10|P01 Oval -1 -0.38 (extrude)|1|P01|50282.0556|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|11|P01 Oval -1 -1.63 (extrude)|1|P01|50098.5030|-36.3728, -0.0000, -107.1880|36.3728, 72.3900, 0.0000|
|12|P02 Kosebent (extrude), P02 Yanak (extrude)|2|P02|10737.4498|-32.1945, 3.0988, -49.7840|-4.0005, 64.0588, 1.0165|
|13|P02 Kose0 (extrude), P02 Kose1 (extrude), P02 Delik -0.38 (cylinder), P02 Delik -1.63 (cylinder), P02 Eksen 0.932 (cylinder), P02 Eksen 1.619 (cylinder)|2|P02|10167.0613|-32.1945, 3.0988, -49.7840|-4.0005, 64.0588, 1.0165|
|14|P02R Kosebent (extrude), P02R Yanak (extrude)|3|P02R|10730.9883|4.0005, 3.0988, -49.7840|32.1945, 64.0588, 1.0165|
|15|P02R Kose0 (extrude), P02R Kose1 (extrude), P02R Delik -0.38 (cylinder), P02R Delik -1.63 (cylinder), P02R Eksen 0.932 (cylinder), P02R Eksen 1.619 (cylinder)|3|P02R|10160.5998|4.0005, 3.0988, -49.7840|32.1945, 64.0588, 1.0165|
|16|P02R Zimba (cylinder), P02R Disk (cylinder)|3|P02R|10140.5008|4.0005, 3.0988, -49.7840|32.1945, 64.0588, 1.0165|
|17|P02 Pim 2.182 (cylinder), P02 Bas 2.182 1 (revolve), P02 Bas 2.182 -1 (revolve)|3|P02|10627.8386|-32.1945, 3.0988, -49.7840|8.0993, 64.0588, 1.0165|
|18|P02 Birlesim (combine)|2|P02|20667.8334|-32.1945, 3.0988, -49.7840|32.1945, 64.0588, 1.0165|
|19|P03 Catal (extrude)|3|P03|16072.7786|-9.1059, 45.4279, -7.6200|9.1059, 65.4177, 90.5815|
|20|P03 Mafsal basi (extrude)|3|P03|23005.8115|-9.1059, 42.7234, -49.8602|9.1059, 68.1222, 90.5815|
|21|P03 Mafsal -1.62 (cylinder)|3|P03|22428.3750|-9.1059, 42.7234, -49.8602|9.1059, 68.1222, 90.5815|
|22|P03 Mafsal -0.37 (cylinder)|3|P03|21850.9384|-9.1059, 42.7234, -49.8602|9.1059, 68.1222, 90.5815|
|23|P03 Sag kor (cylinder)|3|P03|21762.3116|-9.1059, 42.7234, -49.8602|9.1059, 68.1222, 90.5815|
|24|P03 Sol kor (cylinder)|3|P03|21749.9351|-9.1059, 42.7234, -49.8602|9.1059, 68.1222, 90.5815|
|25|P04 Kanal (extrude)|4|P04|9007.6196|-7.2771, 45.7200, -17.2720|7.2771, 99.0600, 6.4008|
|26|P04 Yan kesit (extrude)|4|P04|6154.9377|-7.2771, 47.5488, -17.2720|7.2771, 96.3168, 6.4008|
|27|P04 Alt dudak (extrude)|4|P04|6170.7042|-7.2771, 47.5488, -17.2720|7.2771, 96.3168, 6.4008|
|28|P04 Ust oyuk (cylinder)|4|P04|5792.9884|-7.2771, 47.5488, -17.2720|7.2771, 96.3168, 6.4008|
|29|P04 Pim 2.182 (cylinder)|4|P04|5591.9764|-7.2771, 47.5488, -17.2720|7.2771, 96.3168, 6.4008|
|30|P04 Pim 3.432 (cylinder)|4|P04|5148.0034|-7.2771, 47.5488, -17.2720|7.2771, 96.3168, 6.4008|
|31|P05 Yan kol (extrude), P05 Uclar (extrude)|5|P05|3827.6882|7.2644, 15.7988, -17.2720|13.4620, 95.0468, -1.5240|
|32|P05L Yan kol (extrude), P05L Uclar (extrude)|6|P05L|3827.6882|-13.4620, 15.7988, -17.2720|-7.2644, 95.0468, -1.5240|
|33|P05 Pim 3.432 (cylinder), P05 Bas 3.432 1 (revolve), P05 Bas 3.432 -1 (revolve)|6|P05|5285.0540|-11.3632, 15.7988, -17.2720|13.4620, 95.0468, -1.5240|
|34|P05 Pim 0.932 (cylinder), P05 Bas 0.932 1 (revolve), P05 Bas 0.932 -1 (revolve)|6|P05|5948.8590|-11.3640, 15.7988, -17.2720|13.4620, 95.0468, -1.5240|
|35|P05 Birlesim (combine)|5|P05|9456.4241|-13.4620, 15.7988, -17.2720|13.4620, 95.0468, -1.5240|
|36|P06 rod-and-ball (revolve)|6|P06|24454.7654|-8.0000, 46.2151, -136.7828|8.0000, 94.8116, -1.4171|
|37|P06 clevis-right (extrude)|6|P06|23664.1758|-8.0000, 46.2151, -136.7828|8.0000, 94.8116, -1.4171|
|38|P06 clevis-left (extrude)|6|P06|22873.5863|-8.0000, 46.2151, -136.7828|8.0000, 94.8116, -1.4171|
|39|P06 clevis-pin (cylinder)|6|P06|22422.3350|-8.0000, 46.2151, -136.7828|8.0000, 94.8116, -1.4171|
|40|P07 barrel (cylinder)|7|P07|214001.1213|-26.5001, 6.8658, -206.9273|26.5001, 84.6677, -99.0398|
|41|P07 groove-167 (extrude), P07 groove-193 (extrude)|7|P07|208489.8349|-26.5001, 6.8658, -206.9273|26.5001, 84.6677, -99.0398|
|42|P07 groove-10 (extrude), P07 groove-350 (extrude)|7|P07|205456.4892|-26.5001, 6.8658, -206.9273|26.5001, 84.6677, -99.0398|
|43|P07 head-block (extrude)|7|P07|279763.4682|-29.4996, 6.8658, -206.9273|29.4996, 91.3178, -75.9790|
|44|P07 flat-90 (extrude), P07 flat-135 (extrude), P07 underside (extrude), P07 rod-bore (cylinder)|7|P07|257346.3611|-29.4996, 13.5918, -206.5120|29.4996, 91.3178, -75.9790|
|45|P07 trunnion-right (revolve), P07 socket-right (extrude), P07 trunnion-left (revolve), P07 socket-left (extrude)|7|P07|258314.0757|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|46|P07 counterbore-1 (cylinder), P07 screw-1 (cylinder), P07 socket-1 (extrude), P07 counterbore-2 (cylinder), P07 screw-2 (cylinder), P07 socket-2 (extrude), P07 counterbore-3 (cylinder), P07 screw-3 (cylinder), P07 socket-3 (extrude)|7|P07|257995.5022|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|47|P07 plug-port (revolve)|7|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|48|H1 hex-head (extrude)|8|H1|1112.6225|-7.1120, 31.1277, 73.3218|7.1120, 37.4777, 89.7462|
|49|H1 shank (cylinder)|8|H1|6089.8359|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
|50|H1-unc-3-8-16 (thread)|8|H1|5145.8236|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
|51|H2-b saddle-lips (extrude)|9|H2-b|1896.0559|-11.9075, 43.0657, 66.2940|11.9075, 47.8409, 96.7740|
|52|H2-b trim (cylinder)|9|H2-b|1255.2720|-11.9075, 43.0657, 68.8340|11.9075, 47.8409, 94.2340|
|53|H2-b bore (cylinder)|9|H2-b|1053.0829|-11.9075, 43.0657, 68.8340|11.9075, 47.8409, 94.2340|
|54|H2-a saddle-lips (extrude)|10|H2-a|1896.0559|-11.9075, 63.0047, 66.2940|11.9075, 67.7799, 96.7740|
|55|H2-a trim (cylinder)|10|H2-a|1255.2720|-11.9075, 63.0047, 68.8340|11.9075, 67.7799, 94.2340|
|56|H2-a bore (cylinder)|10|H2-a|1053.0829|-11.9075, 63.0047, 68.8340|11.9075, 67.7799, 94.2340|
|57|H3-b hex-body (extrude)|11|H3-b|979.1078|-7.1120, 37.4777, 73.3218|7.1120, 43.0657, 89.7462|
|58|H3-b chamfers-and-bore (revolve)|11|H3-b|689.4841|-7.1120, 37.4777, 73.3218|7.1120, 43.0657, 89.7462|
|59|H3-a hex-body (extrude)|12|H3-a|979.1078|-7.1120, 67.7799, 73.3218|7.1120, 73.3679, 89.7462|
|60|H3-a chamfers-and-bore (revolve)|12|H3-a|689.4841|-7.1120, 67.7799, 73.3218|7.1120, 73.3679, 89.7462|
|61|H4 seven-ridges (revolve)|13|H4|522.9005|-5.2146, 79.7469, -107.2064|5.2146, 89.4373, -95.4811|
|62|H4 socket (extrude)|13|H4|486.7285|-5.2146, 79.7469, -107.2064|5.2146, 89.4373, -95.4811|
|63|P07 rear-port-90 (revolve)|13|P07|256724.8310|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|64|P07-npt-90 (thread), P07 countersink-90 (revolve)|13|P07|256673.9349|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|65|P07 rear-port-135 (revolve)|13|P07|256047.1995|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|66|P07-npt-135 (thread), P07 countersink-135 (revolve)|13|P07|255996.3033|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|

## Revizyon r2 · 17 Aralık 2026

[mengene-r2.sc](mengene-r2.sc) · SolidCraft MCP 0.53.0. İlk kayıt korundu. RV1-01 için iki port ve H1 dişi üzerinde çalışıldı. Diğer parçaların girişleri ve yerleşim değişmedi.

P07 F9 için SolidCraft NPT dişinden çıkarılan kesici gövdenin yarıçapları eksenel hatve değişmeden ölçeklendi. Dip omzu, havşa ve konik tepe sınırları döndürme profiliyle kuruldu. Kesici eksen çevresinde −35,4° çevrildi ve iki ayrı düzlemde kullanıldı. İkinci başlangıç açısı kaynakta belirsiz olduğundan aynı yerel faz seçildi. Bağımsız incelemede k=22 kök merkezi ve profil kontrol edilir. R4, D43–D49, D97.

H1 için çaplar, düz dip ve kanat uçları doğrudan tariften aktarıldı. 1,5875 mm hatveli kesici başın arkasından başlayıp 45° pahı geçer. Sağ helis düz uçlu kesici ile süpürüldü. Başla sonradan birleştirildi. Özgün serbest yüzeyli diş çıkışı tam tanımlı değil. R5, D50–55. Önceki standart UNC ve NPT denemelerinin sonuçları yalnız r1 için geçerlidir.

İlk modelin çalışma kopyasında uygulanan [MCP komutları](r2-delta.json), [aşama kayıtları](stages-r2.jsonl), [ölçümler](mcp-r2.json) ve [baştan yapım komutları](montaj-r2.json).

|İşlemler|Katı|Ölçülen gövde|Hacim mm³|En küçük XYZ mm|En büyük XYZ mm|
|---|---:|---|---:|---|---|
|timeline.delete|13|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|timeline.delete|13|H1|1112.6225|-7.1120, 31.1277, 73.3218|7.1120, 37.4777, 89.7462|
|H1 shank|14|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|H1 shank|14|H1|1112.6225|-7.1120, 31.1277, 73.3218|7.1120, 37.4777, 89.7462|
|H1 shank|14|Vida|4957.7513|-4.7625, 37.4777, 76.7715|4.7625, 107.3277, 86.2965|
|H1-thread|14|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|H1-thread|14|H1|1112.6225|-7.1120, 31.1277, 73.3218|7.1120, 37.4777, 89.7462|
|H1-thread|14|Vida|3979.0771|-4.7625, 37.4777, 76.7715|4.7625, 107.3277, 86.2965|
|H1 tam profil|13|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|H1 tam profil|13|H1|5091.6997|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
|Neg90 sleeve, Neg90 pilot, Neg90 thread|14|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|Neg90 sleeve, Neg90 pilot, Neg90 thread|14|H1|5091.6997|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
|Neg90 sleeve, Neg90 pilot, Neg90 thread|14|Neg90|609.6146|-7.1120, -7.1120, 18.2982|7.1120, 7.1120, 25.0012|
|N90 material, N90 male, N90 profile|14|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|N90 material, N90 male, N90 profile|14|H1|5091.6997|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
|N90 material, N90 male, N90 profile|14|N90|498.6354|-5.3310, -5.3387, 18.2982|5.3464, 5.3541, 25.0012|
|N90 crest, N90 phase|14|P07|257351.5664|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|N90 crest, N90 phase|14|H1|5091.6997|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
|N90 crest, N90 phase|14|N90|854.8935|-6.7666, -6.7666, 11.0820|6.7666, 6.7666, 26.1620|
|NPT 90 tasima, P07 konik 90|14|P07|256636.6367|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|NPT 90 tasima, P07 konik 90|14|H1|5091.6997|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
|NPT 90 tasima, P07 konik 90|14|N90|854.8935|-6.7666, -6.7666, 11.0820|6.7666, 6.7666, 26.1620|
|NPT 135 tasima, P07 konik 135|13|P07|255921.7070|-40.6756, 13.5918, -206.5120|40.6756, 91.3178, -75.9790|
|NPT 135 tasima, P07 konik 135|13|H1|5091.6997|-7.1120, 31.1277, 73.3218|7.1120, 107.3277, 89.7462|
