# VERIFY · opus56-mechanical-automation · r6

- Program: SolidCraft 0.59.0 (program kartı durumu: draft)
- Model: opus56-mechanical-automation-r6.sc (sha256 eb47f60b0381d767…, ölçümden önce ve sonra aynı)
- Şartname: DESIGN_SPEC.md (r6, 2026-12-22, sha256 e80c0218f8b52e1d…)
- Tarih: 2026-12-22
- Hazırlayan: verifier (modeli kuran oturumdan ayrı)
- Araç: `solidcraft-cli run`, dosyanın ayrı bir kopyasında, salt okunur, kaydedilmedi. Komutlar: `joint.drive`, `joint.list`, `inspect.measure`, `model.faces`, `model.edges`, `component.list`, `document.inspect`, `parameters.list`, `inspect.interference`, `inspect.clearance`, `inspect.hole_stacks`.
- Sürüş: yalnız `J_ana`, en büyük adım 24°. İlk tur 217 konum (2° adım, θ=96..122 arası 1° adım ve şartnamedeki özel açılar), her konumda 711 gövde. Ayrıca altı tur, 156 konum. Hiçbir sürüşte hata, çelişki ya da döngü durması yok.
- Bütün satırlar r6 dosyasından yeniden ölçüldü; önceki revizyonların değeri taşınmadı.

Bütün satırlar geçiyor. r5'te bulunan yedi sorunun hepsi giderilmiş. Çekme çubuğu artık iki çatalına da M10 uç ve Ø3 pimle bağlı.

## Ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Cenevre merkez mesafesi | 100.00 | ±0.10 | 100.00 | 0.00 | mm | GEÇTİ | model.faces: Tabla_mili ve Dik_mil silindir eksenlerinin XY uzaklığı, θ=0 |
| D2 | pim (makara) merkez yarıçapı | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | model.faces: Cenevre_makarasi ve Dik_mil silindir eksenlerinin XY uzaklığı, θ=0 |
| D3 | Cenevre makara çapı | 16.00 | ±0.10 | 16.00 | 0.00 | mm | GEÇTİ | model.faces: Cenevre_makarasi dış silindir yarıçapı x 2 |
| D4 | yarık genişliği | 16.10 | ±0.10 | 16.10 | 0.00 | mm | GEÇTİ | model.faces: Cenevre_carki karşılıklı yarık yan düzlemlerinin normal boyunca uzaklığı; 6 yarık, zıt yarık yüzleri dahil 12 düzlem çifti 16.100000..16.100000 |
| D5 | tablo indeks açısı | 60.00 | ±0.10 | 60.00 | 0.00 | ° | GEÇTİ | Yuva ağırlık merkezinin tabla ekseni çevresindeki açısı, θ=360 eksi θ=0; altı turun her birinde 60.000000..60.000000 |
| D6 | duruşta tabla sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | Yuva merkez açısının en büyük eksi en küçük değeri, θ=121..359 arası 140 konum; 60°'den en büyük sapma 0.000505° |
| D7 | istasyon çember çapı | 200.00 | ±0.10 | 200.00 | 0.00 | mm | GEÇTİ | model.faces: karşılıklı yuva deliği (R20.05) eksenleri arası uzaklık, θ=0..360 yürüyüşünün sonunda; 3 çift 200.000000..200.000000 |
| D8 | istasyon sayısı | 6 | 0 | 6 | 0 | adet | GEÇTİ | inspect.measure: Yuva gövdeleri sayıldı; merkezleri 60° aralıklı |
| D9 | robot dikey strok | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | inspect.measure: Kolon ağırlık merkezi Z, θ=75 eksi θ=0 |
| D10 | robot dönüşü | 90.00 | ±0.10 | 90.00 | 0.00 | ° | GEÇTİ | Robot_kolu ağırlık merkezinin kolon ekseni çevresindeki açısı, θ=0 ve θ=130 farkının büyüklüğü (yön: saat yönü) |
| D11 | alma ve bırakma arası yatay mesafe | 160.00 | ±0.10 | 160.00 | 0.00 | mm | GEÇTİ | inspect.measure: alma istasyonundaki parça merkezi ile robotun taşıdığı parçanın θ=162 (çene açılmadan önce) merkezi arası XY uzaklığı |
| D12 | çene başına açılma | 5.00 | ±0.10 | 5.00 | 0.00 | mm | GEÇTİ | çene ağırlık merkezinin kol eksen takımındaki yanal yer değişimi, θ=140 ile θ=176; çene 1 5.000351, çene 2 5.000351 |
| D13 | koç toplam strok | 35.00 | ±0.10 | 35.00 | 0.00 | mm | GEÇTİ | inspect.measure: Koc ağırlık merkezi Z, θ=0 eksi θ=255 |
| D14 | koç ucu alt konum Z | 400.00 | ±0.10 | 400.00 | 0.00 | mm | GEÇTİ | inspect.measure: Koc_ucu sınır kutusu zmin (alt yüz düzlem), θ=255 |
| D15 | toggle kol boyu | 55.00 | ±0.10 | 55.00 | 0.00 | mm | GEÇTİ | model.faces: Ust_toggle_kolu delik eksenleri arası; Alt_toggle_kolu 55.000000 |
| D16 | alt konumda toggle açısı | 3.00 | ±0.10 | 3.00 | 0.00 | ° | GEÇTİ | model.faces: θ=255'te Ust_toggle_kolu delik eksenlerini birleştiren doğrunun düşeyle açısı; alt kol 2.999803° |
| D17 | magazindeki parça | 8 | +4/0 | 8 | 0 | adet | GEÇTİ | θ=0'da kule ekseninde (213.137, -177.137) duran ve gorunen(0) içinde olan IP_is_parcasi gövdeleri sayıldı; merkez Z 390..530, adım 20 |
| D18 | ayırıcı kızak stroku | 65.00 | ±0.10 | 65.01 | 0.01 | mm | GEÇTİ | inspect.measure: Parca_surgusu ağırlık merkezi Y, 1 turda 217 konumun en büyük eksi en küçük değeri |
| D19 | tahliye kaldırma stroku | 39.50 | ±0.10 | 39.51 | 0.01 | mm | GEÇTİ | inspect.measure: Kaldirici_mili ağırlık merkezi Z, 1 turda 217 konumun en büyük eksi en küçük değeri |
| D20 | tahliye itme stroku | 62.00 | ±0.10 | 62.01 | 0.01 | mm | GEÇTİ | inspect.measure: Itici_arabasi ağırlık merkezi Y, 1 turda 217 konumun en büyük eksi en küçük değeri |
| D21 | tabla dönerken inen parça altı ile yuva üstü arası | 20.00 | +60/0 | 22.35 | 2.35 | mm | GEÇTİ | taşınan parça zmin eksi Yuva zmax; θ=98..120 arası 1° adımla 23 konumun en küçüğü, θ=120 |
| D22 | tabla açısının kurama göre sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | ölçülen Yuva açısı ile dış Cenevre kuramı (C=100, r=50, faz 0.137°) arasındaki en büyük mutlak fark; 1. turda 217 konum (74 tanesi indekslemede), 0..2160° yürüyüşünde 156 konum |
| D23 | yuva ağzı giriş pahı (45°) | 1.00 | ±0.10 | 1.00 | 0.00 | mm | GEÇTİ | model.edges: Yuva pah konisinin iki daire kenarı; Z 389.0000 ve 390.0000, yarıçap 20.0500 ve 21.0500; yarıçap farkı 1.0000, koni yarım açısı 45.0° |
| D24 | robot parçayı yuvaya sokarken (θ=133°) tablanın serbest oynaması, R100'de tek yön | 0.00 | +0.60/0 | 0.44 | 0.44 | mm | GEÇTİ | model.faces'ten iki boyutlu hesap: disk R37.900 (boşaltma R87.4025), çark R86.6025, kilit yayı R38.000, yarık 16.100, pim Ø16.000; θ=133'te disk ve pim sabitken çark iki yönde değene kadar döndürüldü: +0.0670° ve -0.2524°; büyük yön x R100; sınır D23 + 0.05 = 1.050 mm |
| D25 | oturmuş mandal pimi ile konik yuva arası | 0.00 | +0.05/0 | 0.00 | 0.00 | mm | GEÇTİ | inspect.clearance: Mandal_pimi_oturmus ile Doner_tabla_plakasi; θ=140 0.002388, θ=200 0.002397, büyüğü yazıldı; ek olarak θ=0, 124, 255, 265, 300, 355'te 0.002363..0.003014; örtüşme yok |
| D26 | S2 bastırma halkası serbest konumda, platform altta: alt yüz Z | 399.00 | ±0.10 | 399.00 | 0.00 | mm | GEÇTİ | inspect.measure: Bastirma_halkasi:1 sınır kutusu zmin (alt yüz düzlem), θ=265 |
| D27 | S2 temas konumunda halka ile parça üstü arası | 0.00 | +0.05/0 | 0.00 | 0.00 | mm | GEÇTİ | inspect.clearance: Bastirma_halkasi:2 ile S2 yuvasındaki IP_is_parcasi, θ=265; halka altı Z 400.000000, parça üstü Z 400.000000 |
| D28 | S2 pilotu ile parça deliği arası radyal boşluk (yuvanın 0.05 mm'sinden küçük) | 0.02 | ±0.01 | 0.02 | 0.00 | mm | GEÇTİ | model.faces: IP_is_parcasi delik yarıçapı 10.0000 eksi Merkezleme_pilotu yarıçapı 9.9800 |
| D29 | S5 prob ucu serbest konumda, platform altta: Z | 398.00 | ±0.10 | 398.00 | 0.00 | mm | GEÇTİ | inspect.measure: Olcu_probu:1 sınır kutusu zmin (uç yüzü düzlem), θ=265 |
| D30 | S5 göstergesinin burçlu ve burçsuz parça arasındaki farkı | 2.00 | ±0.10 | 2.00 | 0.00 | mm | GEÇTİ | inspect.measure: Gosterge_ibresi:2 ile Gosterge_ibresi:1 ağırlık merkezi Z farkı, θ=265 |
| D31 | S3'te düşen burcun parçada durduğu yer: burç üstü Z | 415.00 | ±0.10 | 415.00 | 0.00 | mm | GEÇTİ | inspect.measure: S3'teki yuvada duran Burc_parcasi sınır kutusu zmax, θ=230; parça üstü Z 400.000000 |
| D32 | S3 zımba omzu ile burç üstü arası, platform altta | 0.00 | +0.05/0 | 0.00 | 0.00 | mm | GEÇTİ | inspect.clearance: Burc_zimbasi ile S3'teki Burc_parcasi, θ=265; en yakın yer zımba omzu ile burç üstü (Z 415) |
| D33 | burç kılavuzu ile parça deliği arası radyal boşluk | 0.10 | ±0.02 | 0.10 | 0.00 | mm | GEÇTİ | model.faces: IP_is_parcasi delik yarıçapı 10.0000 eksi Burc_parcasi kılavuz yarıçapı 9.9000; model.edges: kılavuz boyu 5.000, uç pahı 1.000 x 1.000 |
| D34 | S6: parçanın ağırlık merkezi kaldırıcı kenarındayken ön kenarının oluk ağzına binmesi | 7.20 | ±0.50 | 7.21 | 0.01 | mm | GEÇTİ | model.faces, θ=200, x=50 kesiti: kaldırıcı başının ön kenarı y=-98.6025, parça yarıçapı 20.000, oluk ağzı (R122.100 yayı) y=-111.3930; ağız eksi (kaldırıcı kenarı - parça yarıçapı) |
| D35 | S4 yuva altı ile örs arası (yük gelince yuvanın ineceği yol) | 0.08 | ±0.03 | 0.08 | 0.00 | mm | GEÇTİ | inspect.clearance: Ors ile S4'teki Yuva, θ=200; Ors üstü Z 356.9200, Yuva altı Z 357.0000 |
| D36 | yük altında burcun parça üstünden çıkıklığı | 0.00 | ±0.10 | 0.08 | 0.08 | mm | GEÇTİ | hesap: ölçülen D14 (399.999980) - 400.00 + ölçülen D35 (0.080000) |
| D37 | yedi kam kolunda makara pimi çapı (tek kol sıkışınca eğilme 300 MPa altında kalsın diye) | 12.00 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | model.faces: yedi pimin gövde silindiri yarıçapı x 2; Kaldirma 12.0000, Kavrama 12.0000, Salinim 12.0000, Pres 12.0000, Platform 12.0000, Burc 12.0000, Kaldirici 12.0000; en küçüğü yazıldı |
| D38 | S5 ibresinin muylusu ile prob milindeki delik arası (ibre mile bağlı) | 0.00 | +0.02/0 | 0.00 | 0.00 | mm | GEÇTİ | inspect.clearance: Gosterge_ibresi ile Olcu_probu (serbest kopyalar), θ=0; temas kopyalarında 0.000000; model.faces: ibre muylusu Ø2.800, mildeki delik Ø2.800 |
| D39 | tahliye oluğu ile iki ayağı arası (kaynak yeri), büyüğü | 0.00 | +0.02/0 | 0.00 | 0.00 | mm | GEÇTİ | inspect.clearance, θ=0: Tahliye_olugu ile Oluk_ayagi_1 0.000508, Oluk_ayagi_2 0.000279; büyüğü yazıldı |
| D40 | burç magazini kanalı ile iki ayağı arası, büyüğü | 0.00 | +0.02/0 | 0.00 | 0.00 | mm | GEÇTİ | inspect.clearance, θ=0: Burc_kanali ile Burc_ayagi_on 0.000000, Burc_ayagi_arka 0.000000; büyüğü yazıldı |
| D41 | presin çekme çubuğu ucunun (M10) çatal gövdesine girdiği boy, alt ve üst uçta küçüğü | 14.00 | ±0.10 | 14.00 | 0.00 | mm | GEÇTİ | model.faces, θ=0: Alt_cubuk Ø10.000 ucu Z 233.5437..247.5437, Alt_catal gövdesi Z 231.5437..247.5437, ortak boy 14.0000; Ust_cubuk ucu Z 480.5437..494.5437, Ust_catal gövdesi Z 480.5437..496.5437, ortak boy 14.0000; eksenler çakışık; küçüğü yazıldı |
| D42 | kayışı germek için motor plakasının -Y yönünde kayabildiği boy | 8.00 | +4/0 | 8.00 | 0.00 | mm | GEÇTİ | hesap, model.faces θ=0: her M8 gövdesinin arka kenarı ile yarığın Y+ ucu arası (-140, -208) 11.000, (-215, -95) 8.000, (35, -208) 11.000, (35, -95) 8.000; redüktör ve motor ayağının Y- yönünde önünde vida başı yok (redüktör ayağı ile (-140, -208) vidasının başı X yönünde 3.50 mm ayrık); küçüğü yazıldı |
| V0 | iş parçası bileşenindeki katı sayısı | 1 | 0 | 1 | 0 | adet | GEÇTİ | component.list: IP_is_parcasi bileşeninde 1 gövde; inspect.measure kernel shells=1, closed=true |
| V1 | iş parçası hacmi (Ø40/Ø20 x 20) | 18849.56 | ±0.5% | 18849.6 | 0.0 | mm³ | GEÇTİ | inspect.measure volume_mm3, tek örnek; 20 kopyanın hepsi aynı |
| V2 | zarf X (sınır 800) | -300.00..330.00 | ±1.0 | -300.00..330.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure: 711 gövdenin sınır kutusu, 1 turda 217 konumun birleşimi; uçlar PC_sol ve PC_sag |
| V3 | zarf Y (sınır 600) | -290.00..290.00 | ±1.0 | -290.00..290.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure: 711 gövdenin sınır kutusu, 1 turda 217 konumun birleşimi; uçlar PC_on_sag ve PC_arka |
| V4 | zarf Z (sınır 700) | 0.00..690.00 | ±1.0 | 0.00..690.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure: 711 gövdenin sınır kutusu, 1 turda 217 konumun birleşimi; uçlar Ayak ve PC_ust |
| V5 | montaj geçerliliği (1 = bütün katılar kapalı, hatalı özellik ve eklem yok) | 1 | 0 | 1 | 0 | adet | GEÇTİ | inspect.measure: 711 gövdenin hepsi closed=true (217 konum); document.inspect: 1860 özellikte hata 0, uyarı 1 (Dikme_ic); joint.list: 54 eklemde errors, conflicts, floating boş |

Sonuç: 48 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

Ham değerler `measured-r6.json` içindedir; tablo gösterim için yuvarlar, karar ham farkla verilir.

## Sınırına en yakın satırlar

| id | ham değer | sınır | kalan pay |
|---|---|---|---|
| D42 | 8.000 mm | en az 8.00 mm | 0 (tam alt sınırda) |
| D36 | 0.0800 mm | 0.10 mm | 0.020 mm (toleransın %20'si) |
| D24 | 0.4405 mm | 0.60 mm | 0.160 mm (toleransın %27'si) |

Öteki iki yönlü toleranslarda sapma toleransın en çok %10'udur (D20, 0.0095 mm). D41'de sapma 0.0000 mm. D25 0.0024 mm (sınır 0.05). D39 0.0005 mm (sınır 0.02). D21 22.35 mm, alt sınır 20 mm. D17 ve D31 gibi tam nominalde çıkan satırlar bu tabloya alınmadı.

## Satırların kapsamı

- **D5, D6 ve D22 bağlantı yasasını ölçer, pim ve kilit temasını değil.** Tabla, `J_dikey` ile `J_tabla` arasındaki eğri bağlantısı ve `J_tasiyici` oranıyla döner. Kilidin gerçekte izin verdiği oynama D24'tedir.
- **D24 bir hesaptır, montajda zorlayarak ölçülmedi.** Mandal hesaba katılmadı. Parçanın altı θ=133'te Z 390.18'dedir, yani yuva ağzına (Z 390.00) bu açıda girer. Daha büyük oynama daha erken açılardadır (θ=124'te R100'de 1.21 mm, θ=130'da 0.57 mm); θ=130'da parça altı yuvanın 4.75 mm üstündedir. D23 + 0.05 = 1.05 mm koşulu sağlanıyor.
- **D25..D27 ve D29..D32 gösterim kopyalarına dayanır.** Yay teması çözülmez, hangi kopyanın göründüğünü `araclar/gorunum.py` hesaplar. Bu satırlar kopyaların yerini doğrular, yayın gerçekten bastığını değil.
- **D34 ve D36** ölçülen değerlerden hesaplanır; girdileri "nasıl ölçüldü" sütunundadır.
- **D8, D17 ve V0 sayımdır.** D17, hangi kopyanın görünür olduğunu `araclar/gorunum.py` hesabından alır; kopyaların yerleri ölçüldü.
- **D38 yalnız teması gösterir.** Muylu ve delik aynı çapta (Ø2.80), muylu 7.5 mm girer. Sıkılık toleransı şartnamede yok.
- **D39 yalnız aralığı gösterir.** Köşe kaynağının dikişi modelde yok, şartname bölüm 6'da yazılıdır.
- **D41 silindir boyudur.** Diş çizilmemiş; çubuk ucu ve çatal deliği Ø10.
- **D42 bir hesaptır, plaka modelde kaydırılmadı.** Sınırı X −215 ve X 35'teki iki arka vida (Y −95) koyuyor; öndeki ikisi 11 mm bırakıyor. Redüktör ve motorun ayakları ile gövdeleri 8 mm kayınca hiçbir vida başına gelmiyor. Plakayla kayan 15 gövdenin yolunda başka sabit parça yok. Kayışın kendisi bu hesaba girmedi.
- **V2..V4** gizli kopyaları da içerir. Yalnız görünen gövdelerle sonuç aynıdır.
- **V5** uyarıları hata saymaz. Tek uyarı `Dikme_ic` ara özelliğindedir; son gövde kapalıdır.

## Ek kontrol 1: sabit komşularda çakışma, θ=0

711 gövdenin hepsi (gizli kopyalar dahil) birlikte denetlendi: 1661 aday çift, elenen 0, hesaplanamayan 0, 24 kayıt.

- Görünen 683 gövde arasında tek kayıt var: `Kaldirma_kolu_makarasi` ile `Kam_kaldirma` teğeti, 0.0003 mm³. Yeni ve taşınan elemanların hiçbirinde kayıt yok.
- Kalan 23 kaydın hepsinde en az bir gizli gösterim kopyası var. Aynı anda görünmedikleri için gerçek çakışma değiller.

## Ek kontrol 2: yalnız yüzünden değen parçalar, bütün makine

θ=0'da görünen 683 gövdede 0.06 mm'den yakın 1135 çift bulundu. Birlikte hareket edenler gruplandı; aralarında vida, pim ya da mil–delik geçmesi olmayan kümeler tek tek incelendi.

- **Çekme çubuğu artık bu listede yok.**
- Kalanların hepsinin nasıl tutulduğu belli:

| küme | nasıl tutuluyor |
|---|---|
| 46 `Panel_takozu` (panelleriyle), `Tahliye_olugu` | kaynak, şartname bölüm 6 |
| `Uyari_seridi` | yapıştırma, şartname bölüm 6 |
| `Motor_plakasi` ve üstündekiler | 4 M8, yarıkların içinden tabana (yarık olduğu için eş eksenli sayılmadı) |
| kamalar, `Pinyon_z24` ve iki pulu, `Kaldirma_kovani` | kama kanalı, komşu parçalar ve segmanlar arasında |
| `Magazin_itme_cubugu`, `Itici_cubugu` | kolun Ø10 pimi çubuğun yarığında |
| yaylar, kayış, magazindeki parça ve burçlar | işi gereği bağlı değil |

- Hiçbir şeye 0.06 mm'den yakın olmayan yedi gövde var, r5'teki ile aynı: iki itme yayı, pres yay paketi, iki `Segman_30`, iki doldurma kapağı. Bunlar bilerek boşluklu.
- Boş delik taraması (`inspect.hole_stacks`, Ø2..Ø13.5): 227 delik yığınının hepsinde bir eleman var. Boş kalan üç tek delik bağlantı deliği değil: iki doldurma kapağının Ø10 parmak deliği ve `Radyal_cubuk` yarığı.

## Ek kontrol 3: yeni ve taşınan elemanlar

Yerleşim θ=0'da yüz yüz ölçüldü. Dişli delikler anma çapında çizilmiş; "kavrama" ucun dişli deliğe girdiği boydur.

| eleman | adet | tuttuğu parçalar ile arası | kavrama | not |
|---|---|---|---|---|
| Alt_cubuk, Ust_cubuk M10 uçları | 2 | 0.000 | 14.00 mm, 1.40 d | omuz çatal yüzüne dayanıyor; uç 16 mm'lik gövdede 2 mm içeride |
| Pim_3x24_cubuk | 2 | 0.000 | çatalda iki yanda 7.1 mm, çubukta 9.8 mm | iki ucu çatal yüzünden 0.20 mm içeride |
| M6x25_tabla | 6 | havşa 0.014, diş 0.000 | 10.00 mm, 1.67 d (C45) | uç flanş altından 0.48 mm çıkıyor |
| M3x10_gosterge | 2 | 0.000 | 7.00 mm, 2.33 d (alüminyum) | uç altında 1.50 mm |
| Pim_5x20_burc_arka | 2 | 0.000 | ayakta 15.0 mm, kanalda 5.0 mm | delik Z 422'de bitiyor, kanal tabanı Z 423 |
| Pim_3x20_burc_on | 2 | 0.000 | ayakta 15.0 mm, kanalda 5.0 mm | kanalın ve ayağın dış yüzüne 1.00 mm et kalıyor |
| M8x20_motor_plakasi (taşınan, X −140 Y −208) | 1 | 0.000 | 10.00 mm, 1.25 d (S235JR) | uç altında 2.00 mm; redüktör ayağına 6.46 mm |
| Motor_cikis_mili, redüktör deliği | 1 | 0.000 | 60 mm, Ø20.00 / Ø20.00 | - |
| Acil_stop_butonu, kutusu | 1 | 0.000 | 12 mm, Ø22.00 / Ø22.00 | somunu çizilmemiş, şartname öyle söylüyor |

- r5'ten kalan yeni vidalar (M4x12, M6x16, M4x10, M5x16, M5x10 ve öteki M8x20) da yeniden denetlendi; hepsi iki parçasına değiyor.
- Hareketli 16 vida ve pim, tutturduğu parçalar dışında hiçbir şeye değmiyor. En küçük aralıklar: `M4x10_kol_kapagi` 3.97 mm (θ=100), `M3x10_gosterge` 6.24, `M5x10_kasnak_tespit` 8.32, **`Pim_3x24_cubuk` 9.10 mm** (`Can_kolu`, θ=140), **`M6x25_tabla` 10.00 mm** (`Bilyali_mandal`, θ=60.137), `M5x16_kol_sikma` 12.43.
- Çubuk ve çatallar da ayrıca izlendi. Çalışma boşlukları turun hepsinde sabit: `Pres_kolu` ve `Can_kolu` ile çatallar arası 0.30, `Ayar_burcu` 0.05, `Kutu_tabani` 0.20 mm. Sabit parçalarda en yakını arka panel, 4.25 mm (θ=197).
- Bu aralıkların açıları (24): 0, 20, 40, 60.137, 80, 100, 120, 133, 140, 150, 163, 176, 185, 197, 215, 230, 245, 255, 265, 285, 300, 315, 330, 345.
- Sabit elemanlar aşağıdaki 22 açılık çakışma örneğinde hiçbir kayda girmiyor.

## Görülen başka sorunlar

Ağır bir sorun görmedim. Aşağıdakiler küçük.

1. **Öndeki iki motor plakası vidası gergiden sonra gövdenin altında kalıyor.** Vidaların ekseni Y −208. Redüktör gövdesi (Ø104) plaka yerindeyken Y −205.75'e uzanıyor, eksenin 2.25 mm yanından geçiyor. Plaka 8 mm kayınca eksenin 5.75 mm ötesine, motorun arka kapağı da 3.75 mm ötesine geçiyor. O durumda vida başının üstünde düşey 28 mm (redüktör) ve 33 mm (motor) yer kalıyor. Bu vidalar kayış gerildikten sonra sıkılır; düz anahtar üstten girmez, L anahtar denenmedi. `EKSIKLER.md` bakım erişiminin takımla denenmediğini genel olarak yazıyor, bu yeri söylemiyor.
2. **`MONTAJ_BAKIM.md` satır 7 eski.** "Burç kanalı ayaklarına 3 pimle oturur" diyor; modelde 4 pim var (2 x Ø5, 2 x Ø3).
3. **Parça listesinde on bir standart eleman "imalat" yazıyor.** ISO vidaları ve pimleri: M4x12_yatak_kapagi, M6x16_ors, M6x25_tabla, M5x10_kasnak_tespit, M3x10_gosterge, M4x10_kol_kapagi, M5x16_kol_sikma, M8x20_motor_plakasi, Pim_3x20_burc_on, Pim_3x24_cubuk, Pim_5x20_burc_arka. Öteki standart elemanlar "satın alma". Dosyanın sonundaki özet tablo vidaların toplamını doğru veriyor, ama altı pim (ISO 8734) o özette yok; satın almaya girmezler.
4. **Üst çatalın deliği ortada değil.** θ=0'da çubuk ekseni Y 264.069, çatalın ortası ve üst pimi Y 263.674: 0.395 mm kaçık. Alt çatalda kaçıklık yok. Bağlantıyı bozmuyor; çubuğun kuvveti üst pimin 0.395 mm yanından geçer.

## r5 raporundaki sorunların durumu

| r5 sorunu | r6'da ölçülen | durum |
|---|---|---|
| 1. Çekme çubuğu çatallara bağlı değil | iki uçta 14.00 mm M10 uç ve boydan boya Ø3 pim, aralık 0.000 | giderildi (D41) |
| 2. Burç kanalının ön pim deliği duvarı yarıyor | önde 2 x Ø3; delik X −39.00..−36.00, dış yüze 1.00 mm; delikler tabanın 1 mm altında bitiyor, kanalın içinde pencere yok | giderildi |
| 3. İki vidada kısa kavrama | M6x25 1.67 d, M3x10 2.33 d | giderildi |
| 4. Kayış gergisi 1.75 mm | 8.00 mm; gevşetme yönünde 5.00 mm | giderildi (D42) |
| 5. Motor kasnağının mili redüktöre değmiyor | Ø20 mil Ø20 delikte, 60 mm, aralık 0.000 | giderildi |
| 6. Bölüm 6 bağlantıları eksik sayıyor | takoz kaynağı, şerit, buton, M10 ve redüktör mili yazılmış; butona Ø22 gövde eklenmiş | giderildi |
| 7. `PARAMETRE_TESTI.md` elemeyi yazmıyor | gizli kopya kayıtlarının elendiği yazıyor | giderildi |

## Ek ölçümler (şartname satırı değil)

Yeni burç zımba altından 2.000 mm ile geçiyor (θ=160, 170, 180).

Cenevre açıklıkları, `inspect.clearance`, 15 açı, örtüşme yok:

| çift | durum | ölçülen aralık (mm) |
|---|---|---|
| Cenevre_makarasi, Cenevre_carki | pim yarıkta, θ=5..115 | 0.0495..0.0498 |
| Surucu_disk, Cenevre_carki | kilitte, θ=125..350 | 0.0995..0.0999 |

Çakışma örneği, `inspect.interference`, görünen bütün gövdeler. Bunlar örnektir, R13 ve R10 taramasının yerine geçmez.

| çift | 40 mm parça, 22 açı: en büyük mm³ (θ) | 45 mm parça, 25 açı: en büyük mm³ (θ) |
|---|---|---|
| robottaki parça, Yuva:6 | 1.4457 (150) | 2.1107 (150) |
| robottaki parça, Magazin_yatagi | 0.6876 (345) | 0.9074 (345) |
| koçtaki burç, yuvadaki parça | 0.1728 (245) | 0.1728 (245) |
| bıçaktaki parça, Kaldirici_basi | 0.0535 (200) | 0.0560 (200) |
| öteki kayıtların hepsi (makara ile kam teğetleri dahil) | 0.0355 ve altı | 0.0250 ve altı |

- Hepsi oturma, kayma ya da geçme teması.
- 40 mm açıları: 0, 5, 30, 60.137, 90, 115, 125, 133, 150, 176, 187, 197, 200, 215, 230, 245, 255, 265, 280, 310, 345, 355.
- 45 mm açıları: 0, 30, 60.137, 85, 95, 105, 115, 120, 125, 133, 150, 165, 176, 190, 200, 215, 230, 245, 255, 265, 280, 300, 330, 345, 355.
- Programın hesaplayamadığı iki çift teğet makara ile kam: burç kolu makarası θ=197'de, kaldırıcı kolu makarası θ=265'te. 0.25° sonrasında aralıkları 0.004 ve 0.006 mm, örtüşme yok.

## Üretici ölçümleriyle karşılaştırma

Üreticinin sayılarına `measured-r6.json` yazıldıktan sonra bakıldı; sonra hiçbir değer ya da yöntem metni değişmedi.

- `raporlar/olcum_ek_r6.json` D25..D27, D29..D32 ve D35'i içeriyor; hepsi bu rapordaki değerlerle aynı.
- `MODEL_LOG.md` r6 tablosundaki sayılar (14.00 mm, 10 mm, 7 mm, en az 1 mm, 8 mm, aralık 0) ölçümlerimle uyuşuyor.
- `raporlar/cenevre_bosluk.json`: pim 0.0492..0.0498, kilit 0.0994..0.1000 mm; benim aralıklarımla uyumlu.
- `raporlar/cakisma_verisi.json` ile 9, `raporlar/tarama45.json` ile 11 ortak açı var. 0.001 mm³ üstündeki kayıtlar aynı, hacim farkı en çok 0.0005 mm³.
- Üreticinin en büyük kayıtları (40 mm'de 1.971, 45 mm'de 2.601 mm³, parça ile magazin yatağı, tur başı + 2°) benim açılarımda değildi; ayrıca ölçmedim.

## Ölçülmeyenler

Bu rapor yalnız D ve V satırlarını ve istenen üç ek kontrolü kapsar. Kam basınç açısı, kuvvet, tork, dayanım (M10 uç ve Ø3 pim dahil), vida ön yükü, sıkı geçme payı, kayış gerginliği, mandalın tutma torku, yayların gerçek teması, takım erişimi, tam 2° çakışma taraması (R13 ve R10), STEP ve görseller ölçülmedi.
