KARAR: APPROVED

# REVIEW · opus56-mechanical-automation · r6

- Program: SolidCraft (program kartı durumu: draft), `solidcraft-cli` 0.59.0
- Model: opus56-mechanical-automation-r6.sc (sha256 ilk 16: eb47f60b0381d767, inceleme sonunda aynı)
- Şartname: DESIGN_SPEC.md (r6, 2026-12-22)
- Tarih: 2026-12-22
- Hazırlayan: design-reviewer (tur 2)

Özet: 48 D ve V satırının hepsi bağımsız ölçümde geçti. Tur 1'deki 12 bulgu kapandı: S1 mandalı, S2 halkası, S3 burç beslemesi ve S5 göstergesi artık işini yapıyor, makine 45 mm parçayla da çakışmadan dönüyor.
Pres kuvvet yolu kamdan burca kadar iki yönde de kesintisiz. Dört yeni bulgunun hepsi küçük; en önemlisi, basılmamış burçta S5 yayının kapanması (RV2-01).

Yöntem: bütün ölçümler modelin inceleyici kopyasında, salt okunur yapıldı. Tek sürülen eklem `J_ana`, adım en çok 24°. VERIFY_R6.md, measured-r6.json, MODEL_LOG.md ve raporlar, `rechecked-r6.json` yazıldıktan ve karşı test bittikten sonra açıldı. Ölçüm dosyası sonradan değişmedi.

## Yeniden ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Cenevre merkez mesafesi | 100.00 | ±0.10 | 100.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Tabla_mili ve Dik_mil silindir eksenleri arası XY uzaklığı, θ=0 |
| D2 | pim (makara) merkez yarıçapı | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Cenevre_makarasi ekseni ile Dik_mil ekseni arası XY uzaklığı, θ=0 |
| D3 | Cenevre makara çapı | 16.00 | ±0.10 | 16.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Cenevre_makarasi dış silindir çapı |
| D4 | yarık genişliği | 16.10 | ±0.10 | 16.10 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Cenevre_carki karşılıklı yarık yüzleri arası normal uzaklık; altı yarığın hepsi 16.10 |
| D5 | tablo indeks açısı | 60.00 | ±0.10 | 60.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Doner_tabla_plakasi içindeki aynı yuva deliğinin ekseninin azimutu, θ=0 ve θ=360 farkı |
| D6 | duruşta tabla sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; component.list dönüşüm matrisinden tabla açısı; θ=121..359 arası 143 konumda en büyük eksi en küçük |
| D7 | istasyon çember çapı | 200.00 | ±0.10 | 200.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Doner_tabla_plakasi karşılıklı yuva deliklerinin eksenleri arası uzaklık |
| D8 | istasyon sayısı | 6 | 0 | 6 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.measure gövde listesinde Yuva gövdelerinin sayısı |
| D9 | robot dikey strok | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Kolon üst yüzünün Z farkı, θ=0 ve θ=75 |
| D10 | robot dönüşü | 90.00 | ±0.10 | 90.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Kolon düz yüz normalinin düşey eksen etrafında dönmesi, θ=0 ve θ=130 (yön eksi Z) |
| D11 | alma ve bırakma arası yatay mesafe | 160.00 | ±0.10 | 160.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces robotun taşıdığı parçanın ekseni, θ=0 ve θ=152 arası XY uzaklığı |
| D12 | çene başına açılma | 5.00 | ±0.10 | 5.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces iki çenenin aynı yüzünün yatay yer değişimi, θ=140 ve θ=176; iki değer 5.0000 ve 5.0007, küçüğü yazıldı |
| D13 | koç toplam strok | 35.00 | ±0.10 | 35.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Koc_ucu alt yüzünün Z farkı, θ=0 ve θ=255 |
| D14 | koç ucu alt konum Z | 400.00 | ±0.10 | 400.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Koc_ucu alt yüzünün Z konumu, θ=255 |
| D15 | toggle kol boyu | 55.00 | ±0.10 | 55.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Ust_toggle_kolu mafsal delik eksenleri arası uzaklık, θ=255; Alt_toggle_kolu ayrıca ölçüldü, 55.0000 |
| D16 | alt konumda toggle açısı | 3.00 | ±0.10 | 3.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Alt_toggle_kolu mafsal eksenlerini birleştiren doğrunun düşeyle açısı, θ=255 |
| D17 | magazindeki parça | 8 | +4/0 | 8 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; component.list içinde kuledeki parça örneklerinin sayısı (kule_p0..kule_p7); x=213 kesit görüntüsünde de sayıldı |
| D18 | ayırıcı kızak stroku | 65.00 | ±0.10 | 65.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Parca_surgusu ön yüzünün Y farkı, θ=0 ve θ=162 |
| D19 | tahliye kaldırma stroku | 39.50 | ±0.10 | 39.50 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Kaldirici_basi üst yüzünün Z farkı, θ=0 ve θ=184 |
| D20 | tahliye itme stroku | 62.00 | ±0.10 | 62.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Tahliye_bicagi ön yüzünün Y farkı, θ=0 ve θ=250 |
| D21 | tabla dönerken inen parça altı ile yuva üstü arası | 20.00 | +60/0 | 22.38 | 2.38 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance robotun taşıdığı parça ile altı Yuva ve tabla plakası arası, θ=98..120 arası 2° adım; en küçüğü θ=120 (θ=98: 40.00) |
| D22 | tabla açısının kurama göre sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; component.list tabla açısı ile kendi yazdığım Cenevre bağıntısı arasındaki en büyük mutlak fark; 353 konum, θ=0..2160° |
| D23 | yuva ağzı giriş pahı (45°) | 1.00 | ±0.10 | 1.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Yuva pah konisi: yükseklik 1.0000 (iç silindir alanından), yarıçap farkı 1.0000 (üst yüz alanından), yarım açı 45.00° |
| D24 | robot parçayı yuvaya sokarken (θ=133°) tablanın serbest oynaması, R100'de tek yön | 0.00 | +0.60/0 | 0.44 | 0.44 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces yüzleri ve θ=133 dönüşümleriyle kendi iki boyutlu serbest dönme hesabım: +0.0667° / -0.2528°; büyük yönün R100 karşılığı (öbür yön 0.116 mm); D23 + 0.05 = 1.05 mm altında |
| D25 | oturmuş mandal pimi ile konik yuva arası | 0.00 | +0.05/0 | 0.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance Mandal_pimi_oturmus ile Doner_tabla_plakasi arası; θ=140 0.00239, θ=200 0.00240, büyüğü yazıldı |
| D26 | S2 bastırma halkası serbest konumda, platform altta: alt yüz Z | 399.00 | ±0.10 | 399.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Bastirma_halkasi:1 (serbest kopya) alt yüzünün Z konumu, θ=265 |
| D27 | S2 temas konumunda halka ile parça üstü arası | 0.00 | +0.05/0 | 0.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance Bastirma_halkasi:2 ile S2'deki parça arası, θ=265; yüzler de Z 400.00'de karşılaşır |
| D28 | S2 pilotu ile parça deliği arası radyal boşluk (yuvanın 0.05 mm'sinden küçük) | 0.02 | ±0.01 | 0.02 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Merkezleme_pilotu Ø19.960 ile IP_is_parcasi deliği Ø20.000 yarıçap farkı |
| D29 | S5 prob ucu serbest konumda, platform altta: Z | 398.00 | ±0.10 | 398.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Olcu_probu:1 (serbest kopya) uç yüzünün Z konumu, θ=265 |
| D30 | S5 göstergesinin burçlu ve burçsuz parça arasındaki farkı | 2.00 | ±0.10 | 2.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Gosterge_ibresi:2 ve :1 muylu eksenlerinin Z farkı, θ=265 |
| D31 | S3'te düşen burcun parçada durduğu yer: burç üstü Z | 415.00 | ±0.10 | 415.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces θ=230'da S3 yuvasındaki düşmüş burcun (Burc_parcasi:11) üst yüzünün Z konumu |
| D32 | S3 zımba omzu ile burç üstü arası, platform altta | 0.00 | +0.05/0 | 0.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance Burc_zimbasi ile S3'teki burç arası, θ=265; omuz yüzü Z 415.000 |
| D33 | burç kılavuzu ile parça deliği arası radyal boşluk | 0.10 | ±0.02 | 0.10 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Burc_parcasi kılavuzu Ø19.800 ile IP_is_parcasi deliği Ø20.000 yarıçap farkı; kılavuz boyu 5.00, uçta 1.00 mm pah |
| D34 | S6: parçanın ağırlık merkezi kaldırıcı kenarındayken ön kenarının oluk ağzına binmesi | 7.20 | ±0.50 | 7.21 | 0.01 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces x=50'de oluk ağzı Y -111.393 (R122.10 yayı), kaldırıcı kenarı Y -98.603, parça yarıçapı 20.00; ağırlık merkezi kaldırıcı kenarındayken binme |
| D35 | S4 yuva altı ile örs arası (yük gelince yuvanın ineceği yol) | 0.08 | ±0.03 | 0.08 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance S4'teki Yuva:3 ile Ors arası, θ=200 |
| D36 | yük altında burcun parça üstünden çıkıklığı | 0.00 | ±0.10 | 0.08 | 0.08 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; D14 - 400.00 + D35, ikisi de bu dosyadaki kendi ölçümüm; ayrıca parça üstü Z 400.00 ve yuva oturma yüzü Z 380.00 okundu |
| D37 | yedi kam kolunda makara pimi çapı (tek kol sıkışınca eğilme 300 MPa altında kalsın diye) | 12.00 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces 7 adet kolu_makara_pimi silindir çapı, en küçüğü (hepsi 12.000..12.000) |
| D38 | S5 ibresinin muylusu ile prob milindeki delik arası (ibre mile bağlı) | 0.00 | +0.02/0 | 0.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance Gosterge_ibresi ile Olcu_probu arası, θ=0 |
| D39 | tahliye oluğu ile iki ayağı arası (kaynak yeri), büyüğü | 0.00 | +0.02/0 | 0.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance Tahliye_olugu ile Oluk_ayagi_1 ve Oluk_ayagi_2 arası, büyüğü |
| D40 | burç magazini kanalı ile iki ayağı arası, büyüğü | 0.00 | +0.02/0 | 0.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.clearance Burc_kanali ile Burc_ayagi_on ve Burc_ayagi_arka arası, büyüğü |
| D41 | presin çekme çubuğu ucunun (M10) çatal gövdesine girdiği boy, alt ve üst uçta küçüğü | 14.00 | ±0.10 | 14.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces Ø10 uç yüzünden çatal gövde yüzüne: alt 14.0000, üst 14.0000; her iki çatalda Ø10 delik uçtan 2.00 mm öteye geçer |
| D42 | kayışı germek için motor plakasının -Y yönünde kayabildiği boy | 8.00 | +4/0 | 8.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; model.faces dört yarığın +Y ucu ile M8 vida gövdesi arası: 8.00, 8.00, 11.00, 11.00; en küçüğü; redüktör ayağı ile motor bu yönde vida başlarına 8 mm içinde değmez |
| V0 | iş parçası bileşenindeki katı sayısı | 1 | 0 | 1 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.measure, IP_is_parcasi bileşenindeki katı sayısı |
| V1 | iş parçası hacmi (Ø40/Ø20 x 20) | 18849.56 | ±0.5% | 18849.6 | 0.0 | mm³ | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.measure, IP_is_parcasi tek örnek hacmi |
| V2 | zarf X (sınır 800) | -300.00..330.00 | ±1.0 | -300.00..330.00 | 0.00 / 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.measure gövde sınır kutularının birleşimi, θ=0..360 arası 15° adımla 25 konum |
| V3 | zarf Y (sınır 600) | -290.00..290.00 | ±1.0 | -290.00..290.00 | 0.00 / 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.measure gövde sınır kutularının birleşimi, θ=0..360 arası 15° adımla 25 konum |
| V4 | zarf Z (sınır 700) | 0.00..690.00 | ±1.0 | 0.00..690.00 | 0.00 / 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.measure gövde sınır kutularının birleşimi, θ=0..360 arası 15° adımla 25 konum |
| V5 | montaj geçerliliği (1 = bütün katılar kapalı, hatalı özellik ve eklem yok) | 1 | 0 | 1 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, r6 modelinin inceleyici kopyası; inspect.measure 711 gövdenin 711'i kapalı; joint.list 0 hata, 0 çelişki; zaman çizgisinde 1860 özellik, 0 hata, 1 uyarı (Dikme_ic kapalı boşluk) |

Sonuç: 48 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

Görünümler (bu incelemede üretildi, hepsi açılıp bakıldı):

- views/opus56-mechanical-automation-r6-izo.png: izometrik, θ=0
- views/opus56-mechanical-automation-r6-inceleme-s3-x-50.png: S3 zımbası burç omzunda, burç kılavuzu delikte, θ=265
- views/opus56-mechanical-automation-r6-inceleme-s4-x-100.png: S4 koç, burç, yuva ve örs, θ=248
- views/opus56-mechanical-automation-r6-inceleme-s5-x-50.png: S5 probu burç üstünde, yayı ve muylusu, θ=265
- views/opus56-mechanical-automation-r6-inceleme-s6-x50.png: S6 kaldırıcı, düz oluk ağzı ve bıçak, θ=215

Üreticinin üç eksendeki kesitlerine de bakıldı: `-r6-kesit-x-100`, `-r6-kesit-y86.6`, `-r6-kesit-y0-mandal`, `-r6-kesit-z250`. Değiştirilmediler.

## Bulgular

| id | önem | ilgili | konum | beklenen | ölçülen | yöntem | sorumlu | tekrar testi |
|---|---|---|---|---|---|---|---|---|
| RV2-01 | küçük | R6, istek 02 madde 5 | S5, `Prob_yayi` | Hiç basılmamış burç (üstü Z 415) S5'e gelirse prob geri çekilebilmeli. `ZAMANLAMA.md` bölüm 5 bunun için en az 17 mm yay yolu ister | Yay 24.00 mm yerde 5 sarım, tel 1.60 mm. Prob 17 mm itilince 7.00 mm yer kalır, yayın kapalı boyu 8.0..9.6 mm. Yol 1.0..2.6 mm eksik. Platformu kam indirdiği için fark burcu, kolu ya da ana sınırlayıcıyı zorlar | `inspect.measure` sınır kutuları ve yay hacminden sarım sayısı; kapalı boy analitik | cad-modeler | Kovanı en az 3 mm kısalt ya da yayı 3 sarıma indir; 17 mm yolda kapalı boyun üstünde pay kaldığını ölç |
| RV2-02 | küçük | R5, şartname bölüm 6 | `Burc_parcasi` | Malzeme POM-C | Modelde malzeme "Bronz CuSn8", birim kütle 27.66 g. İş parçası ve burç, parça listesinde yok ve listede bu belirtilmiyor. S2 ve mandal yaylı takımlarının sekiz gövdesinde fiziksel malzeme "Default" | `inspect.measure` malzeme ve kütle, `assembly.bom` | cad-modeler | Malzemeleri ata, kütleyi yeniden oku; listenin başına ürün parçalarının sayılmadığını yaz |
| RV2-03 | küçük | R5, ayarlanabilir strok sonu | `Gergi_somunu`, `Ayar_burcu`, `Ust_cubuk` | `MONTAJ_BAKIM.md`: strok gergi somunuyla ayarlanır | Somunun altı M16, üstü M14; normal dişte ikisinin adımı da 2.0 mm. İki diş aynı yönlüyse somun dönünce boy değişmez. Ters dişin hangisi olduğu hiçbir belgede yok. `Kontra_somun_ayar` kutudan 0.20 mm, gergi somunundan 0.80 mm uzakta çizili, yani sıkılmamış | `model.faces` çapları, sınır kutuları; belge araması | cad-modeler, spec-writer | Bir ucun sol dişli olduğunu şartnameye ve parça listesine yaz; kontra somunu yüzüne oturt |
| RV2-04 | küçük | R15 | PARCA_LISTESI.md, `Ust_toggle_kolu` ve `Cekme_kolu` | Adet, imal edilecek parça sayısıdır | Listede birer adet; modelde ikişer ayrı ve eş levha var (9032.1 ve 20551.2 mm³). Kütle iki levhanın toplamı | Kendi gövde sayımım ile parça listesi karşılaştırması | cad-modeler | Adedi 2 yap ya da "iki levhalı takım" yaz |

Bu dört bulgu normal çevrimi, D ve V satırlarını ya da pres kuvvet yolunu bozmuyor. RV2-01 yalnız pres koruması açıldıktan sonraki turda ortaya çıkar. RV2-03'teki eksik ayarı koç ucu karşılıyor: Ø12 dişi koçta 23 mm kavrıyor ve kontra somunu var.

## Tur 1 bulgularının durumu

| kimlik | durum | kendi kanıtım |
|---|---|---|
| RV1-01 kapandı | giderildi | Mandal pimi 90° koniye 0.0024 mm ile oturuyor (θ=140 ve 200). θ=133'te serbest oynama +0.07° / -0.25°, R100'de en çok 0.44 mm. Yuva pahı 1.00 mm x 45°, yakalama 1.05 mm |
| RV1-02 kapandı | giderildi | Prob boşta Z 398.00'e iner, burçlu parçada 2.00 mm geri gider. Burçsuz parçada ibre 2.00 mm aşağıda, ±0.20 mm sınır çizgilerinin dışında |
| RV1-03 kapandı | giderildi | Halka boşta Z 399.00, parçada Z 400.00 ve temas 0.00 mm: yay 1.00 mm ezilir. Pilot Ø19.96, radyal boşluk 0.02 mm, deliğe 7 mm girer, ucu 2 mm pahlı |
| RV1-04 kapandı | giderildi | Burç 28 mm düşüp Z 415.00'te omzuna oturur. 5 mm kılavuzu, kanal deliğinden çıkmadan parçaya girer. Düşme 75.6 ms, yani θ=198.6'da biter; zımba omzu alt konumda burca 0.0004 mm |
| RV1-05 kapandı | giderildi | Kendi Lamé hesabım: POM-C, sıkılık 0.090 mm, µ 0.30, boy 15 mm için 1382 N (şartname 1371 N), 1500 N altında. En gevşek geçme de sıkı kalır |
| RV1-06 kapandı | giderildi | 45 mm parçayla 0..360° arası 2° adım, 181 konum: izinsiz çakışma yok. Eski üç çift hiç görünmüyor |
| RV1-07 kapandı | giderildi | Ağırlık merkezi kaldırıcı kenarındayken parça oluk ağzına 7.21 mm biniyor |
| RV1-08 kapandı | giderildi | Yuva ile örs arası 0.08 mm; burç çıkıklığı en çok 0.08 mm |
| RV1-09 kapandı | giderildi, bilinen sınırla | Yedi kol pimi Ø12.00. 8 mm konsolda 6220 N için 293 MPa buldum, üreticiyle aynı; sınır 300 MPa. Bu, en elverişli açı içindir. Strok uçlarında kuvvet büyür, iki kamda Hertz sınırı aşılır; EKSIKLER.md E2 bunu açıkça yazıyor |
| RV1-10 kapandı | giderildi | Üst 4.90, kapı, ön sağ ve yanlar 4.00, arka ve alt 3.00 mm; şartname bölüm 6 artık aynı değerleri veriyor |
| RV1-11 kapandı | giderildi | D23..D42 satırları S1, S2, S3, S4, S5 ve S6 işlevlerini sınıyor; hepsini ölçtüm |
| RV1-12 kapandı | giderildi | MAGAZIN_SIKISMA.md, CAKISMA_RAPORU.md ve ZAMANLAMA.md modelle uyuşuyor: pah, pilot, prob ucu 398, düşen burç ve dayama doğru yazılmış |

## R1

Karşılandı. `joint.list`: 54 eklem, 16 bağlantı, sürülen tek eklem `J_ana`; hata 0, çelişki 0. Dokuz kam, dik mil ve tabla bu açıdan türüyor. Tabla temasla değil, Cenevre yasasını taşıyan bağlantıyla döner; şartname Q5 bunu açıkça kabul eder.

## R2

Karşılandı. D1..D8 ve D23..D25 geçti. Tabla duruşta 0.0002° içinde sabit. Kilidin tek yönde tuttuğu aralıkta mandal pimi koniye oturuyor; mandal hiç tutmasa bile kalan oynama (0.44 mm) yuva ağzının yakaladığı 1.05 mm'nin altında. Mandalın tutma torku yalnız hesaptır.

## R3

Karşılandı. Strok 50.00 mm, dönüş 90.00°, taşıma 160.00 mm, çene başına açılma 5.00 mm. Çeneler parçaya 0.0005 mm içinde değiyor. İstekteki on adımın sırası taramada doğru, el değiştirmede konumlar çakışıyor. Kavrama kuvveti analitik.

## R4

Karşılandı. Dokuz matematiksel kam var. Ölçülen makara hareketinden kendi hesabım: en büyük basınç açısı 26.09° (kavrama), en küçük dışbükey profil yarıçapı 18.1 mm, alt kesme yok. Raporun 26.1° ve 17.5 mm değerleriyle uyumlu (fark 2° adımımdan). Makara ile kam arası 23 konumda 0.0000..0.0095 mm.

## R5

Karşılandı. D13..D16, D35 ve D36 geçti. Pres 1500 N, geçmenin en büyük ihtiyacı 1371 N (kendi hesabım 1382 N). Kuvvet yolu kesintisiz, ayrıntısı karşı test bölümünde. Yük 0.08 mm sonra örse geçer ve tabla yatağına gitmez. Değişir uç, kontra somunlu uç ayarı ve yaylı aşırı yük koruması modelde var. Küçük notlar: RV2-02, RV2-03.

## R6

Karşılandı. Kulede 8 parça var; sürgü 65.00 mm gider ve üst yüzü kule altını kapatır, ikinci parça inemez. Burç magazini ve ayırıcısı ayrı kamla çalışır. D26..D33 geçti: S2 basar, S3 burcu kılavuzlar, S5 eksik ya da ±0.20 mm dışındaki burcu gösterir. Hiç basılmamış burç için RV2-01. Sonucu operatör okur; makineyi durduran bir düzen yok (E10).

## R7

Karşılandı. Kaldırma 39.50 mm, itme 62.00 mm, ikisi de kamla. Oluğun düz ağzı parçayı kaldırıcıdan ayrılmadan alıyor (D34 7.21 mm).

## R8

Karşılandı. İstenen elemanların hepsi modelde. Üç ayrı denetim yaptım: görünen 683 gövdenin temas ağı, boş delik taraması ve bütün vidaların diş kavraması. Yerine bağlanmamış parça ve boş vida deliği bulmadım. 0.05 mm'den uzak duran gövdeler yay uçları, iki doldurma kapağı ve segman yuvaları; hepsi beklenen boşluk. En kısa kavrama `M3x12_kule` vidalarında, yaklaşık 2.7 mm (0.9 çap); yük küçük. D38..D42 geçti.

## R9

Karşılandı. 25 konumda (15° adım) zarf 630 x 580 x 690 mm, sınır 800 x 600 x 700 mm.

## R10

Karşılandı. 91 kullanıcı parametresi, hata 0. Kendi denememde 40→45→40 hatasız kuruldu, 711 gövde kapalı kaldı; geri dönüşte hacim ve sınır kutusu farkı 0.0. Çeneler, yuva, kule, oluk, bıçak, sürgü ve üst panel çapı izliyor. 45 mm'de 181 konumda en büyük kayıt 2.60 mm³ (parça ile magazin yatağı, θ=2) ve 2.11 mm³ (parça ile yuva, θ=150); ikisi de aynı düzlemde duran yüzlerin oturma temasıdır, 40 mm'de de var. Rapor aynı sayıları veriyor. Öteki parametreler denenmedi.

## R11

Karşılandı. `zaman_diyagrami.png` istenen on hareketi 0..360° boyunca gösteriyor. Tarama verimden: tabla θ=0.14..120.14 arasında döner, bu sırada pres, platform ve tahliye üstte ya da geride durur. İnen parça ile yuva arası en az 22.38 mm (θ=120).

## R12

Karşılandı. 0..2160° tek girdiyle sürüldü. Tabla açısı kendi yazdığım Cenevre bağıntısından en çok 0.0005° sapıyor. Taşıyıcıların çevrimler arası konum farkı 0.0 mm. Canlı penceredeki oynatmayı görmedim; 11 GIF'in karelerine baktım, r6 düzenini gösteriyorlar.

## R13

Karşılandı. Kendi taramam: θ=0'da 711 gövde bir arada, ardından 0..360° arası 2° adım, 181 konum ve sonraki beş çevrimde 24 kritik konum. İzinsiz çakışma 0. En büyük kayıtlar 1.97 mm³ (parça ile magazin yatağı) ve 1.45 mm³ (parça ile yuva), oturma teması. Programın hesaplayamadığı bütün çiftler kam ile makara teğeti; ayrıca ölçülen aralıkları 0.0012..0.0066 mm. `CAKISMA_RAPORU.md` aynı değerleri veriyor.

## R14

Karşılandı. İzometrik görünüşte antrasit gövde, parlak miller, turuncu kollar, sarı güvenlik parçaları ve şeffaf muhafaza görülüyor. Ağaç 13 numaralı ve adlandırılmış gruptan oluşuyor. Patlatılmış, saydam ve tamamlanmış görünümler r6'ya ait.

## R15

Karşılandı, küçük notlarla. STEP dosyasını kendim açtım: 683 kapalı gövde, 37157082.0 mm³, zarf modelle aynı; θ=0'da görünen gövdelerle tek tek eşleşiyor. 13 alt montaj STEP dosyası açıldı, gövde toplamı 683. Parça listesi: 353 satır, 636 adet, 192.22 kg; modelle farkı ürün parçaları (25), rulmanların iç gövdeleri (20) ve RV2-04'teki iki levha. İstek bölüm 12'deki tork, güç, mil çapı, pim kesmesi, basınç açısı, hız, ivme, açıklık ve tarama oranı raporlarda var; ölçüm, hesap ve tahmin ayrı etiketli. Teslim dosyalarının onayı output-reviewer'ın işidir.

## Karşı test

**1. Koç burcun ağzında takılırsa ne olur (bu turda seçtiğim test).** Beklenen hata: aşırı yük yayı yeterince açılmaz ya da takılan burç sonraki istasyonu bozar.

- Koç Z 415'te (θ=185.5) durursa çekme çubuğu 16.6 mm uzamalı. Kalıp yayının kapanana kadar yolu 23.1..29.1 mm (raporda 28.8): koruma pay bırakarak açılıyor. Beklenmeyen yüksek bir engelde, koç daha θ=160'ta durursa 24.0 mm gerekir; bu, yayın uç biçimine bağlı olarak sınırdadır.
- Basılmamış burç bir tur sonra S5'e Z 415 yüksekliğinde gelir. Prob yayı 1.0..2.6 mm erken kapanır: RV2-01. Neden küçük saydım: arıza yalnız pres koruması açıldıktan sonra doğar. Ayrıca POM-C burcu 2.6 mm daha itmek en kötü geçmede yaklaşık 240 N ister (analitik); burç eğik sıkışmadıysa kol bunu karşılar.
- S6'da aynı parça 39.5 mm kaldırılınca burç üstü Z 428.5, bıçağın alt yüzü Z 432.0: geçer.

**2. Pres kuvvet yolu halka halka.** θ=220 ve 248'de her halkanın teması ve bağlantı biçimi ayrı ayrı denetlendi. Beklenen hata: çekmeyi taşıyamayan bir bağlantı (r5'teki gibi).

- Yol: kam, makara, Ø12 pim, `Pres_kolu`, `Alt_catal`, M10 diş ve Ø3 pim, `Alt_cubuk` faturası, `Kalip_yayi`, `Kutu_tabani` (4 x M3x16), `Disk_yay_kutusu`, `Ayar_burcu`, `Gergi_somunu`, `Ust_cubuk`, M10 diş ve Ø3 pim, `Ust_catal`, `Can_kolu`, iki `Cekme_kolu`, diz, `Koc`, `Koc_ucu`, burç, yuva, `Ors`, `Alt_kiris`, pres yanakları.
- Çekmede kuvvet yay, taban ve kutudan geçer; geri dönüşte çubuk faturası `Ayar_burcu`na dayanır (0.05 mm boşluk). İki yönde de yalnız alın temasına bırakılmış çekme bağlantısı yok. M10 kavrama 14.00 mm.

**3. İstasyonlar gerçekten iş yapıyor mu.** S1 mandalı ortalıyor, S2 halkası 1.00 mm yay yoluyla basıyor, S3 burcu düşerken kılavuzsuz kalmıyor, S5 göstergesi eksik burçta 2.00 mm ayrılıyor, 45 mm parça çakışmadan dönüyor. Ölçümler yukarıdaki durum tablosunda.

## Ölçüm farkı

Bütün farklar toleransın çok altında ve iki ölçümde de sonuç GEÇTİ.

- D6: 0.00027 yerine 0.00015°. Doğrulayıcı yuva merkez açısını 140 konumda, ben bileşen dönüşümünü 143 konumda okudum.
- D11: fark 0.0002 mm. Doğrulayıcı θ=162'de, ben θ=152'de ölçtüm.
- D12: 5.00035 yerine 4.99997 mm. Doğrulayıcı ağırlık merkezini kol ekseninde, ben çene yüzünü dünya ekseninde ölçtüm.
- D18, D19 ve D20: farklar 0.0060, 0.0064 ve 0.0098 mm. Doğrulayıcı turun en büyük eksi en küçük değerini, ben iki duruşun farkını aldım; aradaki fark kam çözücüsünün duruştaki dalgalanması.
- D21: 22.355 yerine 22.379 mm. Doğrulayıcı düşey sınır kutusu farkını, ben `inspect.clearance` ile yuva pahının üstündeki en kısa uzaklığı ölçtüm.
- D22: 0.00053 yerine 0.00050°. Konum kümeleri farklı.
- D24: 0.4405 yerine 0.4412 mm. İki ayrı serbest dönme hesabı; açı farkı 0.0004°.
- D5, D7, D9, D10, D13, D14, D15, D16, D23, D26, D29, D30, D31, D36 ve D41: fark 0.000001'den küçük; farklı yüzlerden okumanın sayısal yuvarlaması.
- Kalan satırlar aynı.

## Üretici açık listesi (EKSIKLER.md)

| madde | karar | gerekçe |
|---|---|---|
| E1, E3..E6, E8, E9 | kabul | ölçüt yok ya da ayrıntı tasarımı; açıkça yazılmış |
| E2, E7 | kabul | RV1-09 ve RV1-01 kapandı, kalan sınır yazılı |
| E10 göstergeyi operatör okur | kabul | istek mekanik kontrol ister, otomatik ayırma istemez |
| E11 başka ölçüler | kabul | istek yalnız 45 mm denemesini ister |
| E12 ters burç | kabul, öneri | yanlış doldurmada zımba sıkışır; kule ağzına yön mastarı eklemek kolay ve yararlı |
| E13 çatal kaçıklığı 0.4 mm | kabul | ölçülen 0.40 mm, bağlantıyı bozmuyor |
| G1..G8 | kabul | şartname Q3..Q6 ile bildirilmiş gösterim sınırları |

Listeye RV2-01 ve RV2-03 eklenmeli.

## Ölçülemeyenler

- Canlı penceredeki modelleme ve `motion.play` oynatması.
- Mandal torku, sürtünme, burcun düşerken sekmesi, makara sıçraması: SolidCraft temas dinamiği çözmüyor.
- Pres kuvveti, motor torku, yay, Hertz ve yorulma değerleri analitiktir. Yalnız geçme kuvveti, pim eğilmesi, yay yolları ve basınç açısını yeniden hesapladım.
- `workpiece_diameter` dışındaki parametrelerin değişimi ve 2° adımların arası.
