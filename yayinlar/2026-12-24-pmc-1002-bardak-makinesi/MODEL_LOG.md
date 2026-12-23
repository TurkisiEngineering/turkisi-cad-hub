# Model günlüğü · pmc-1002 · r3

- SolidCraft CLI 0.59.0, penceresiz · birim mm
- Model: [pmc-1002-r3.sc](pmc-1002-r3.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r3
- Tarih: 2026-12-24
- Hazırlayan: cad-modeler (ana oturum)

## r3 · Tam montaj

Model `kaynak/kur.py` ile komutlardan kurulur; elle düzenleme yapılmadı. Her modül öncekinin kaydedilmiş dosyasına eklenir.

```
python kaynak/kur.py pmc-1002-r3.sc
```

### Revizyonlar ve kapatılan bulgular

**r1** (2026-12-23). İlk tam montaj.

**r2** (2026-12-23). r1 iki denetimde kaldı: STEP dosyası ikinci bir CAD çekirdeğinde (OCCT) geri okununca gövde hataları çıktı, bağımsız doğrulamada D62 bir girişim buldu. İkisi de düzeltildi. Ana ölçüler değişmedi; hareket yasalarından yalnız kıskaç makarasının halka kam rampasının sonundaki yolu 0,1 mm'den az düzeldi.

- `IK_ayar_radyal` (5 adet): pimin başı gövdesinden 4,4 mm ayrıktı, gövde 5 mm uzatıldı
- `MT_kiskac_kaldirma_civatasi` (7 adet): cıvatanın başı gövdesinden 0,15 mm ayrıktı, gövde 1,1 mm uzatıldı
- `TT_ray_ayagi` (3 adet): kam rayının altında 2 mm boşluk vardı, ayaklar raya kadar uzatıldı
- `BS_pim_kopru`: bacaklar yan yüze tam teğetti, köprü her yanda 1 mm genişletildi
- `SR_CubukA/B_alt_goz`, `_rot_basi`, `SR_KanatA/B_pim`, külbütör uç pimleri: küreler deliğin kendi ekseni etrafında döndürülerek yeniden çizildi (Ø21,2 ve Ø21 değişmedi)
- `MT_manifold`: Ø8 delikler 8 mm yarığa tam teğetti, Ø7 yapıldı
- D62: `MT_segman_parcasi` kalkarken köşesi θ = 261-265° arasında ayrılan kıskaç makarasına 0,054 mm giriyordu. Çıkış kenarına 2,5 x 1 mm pah verildi
- `MT_halka_rampa`: rampanın sonunda kıskaç makarasının dış kenarı kama 0,044 mm giriyordu (doğrulayıcı ortalama 0,018 mm ölçtü). Makaranın yolu artık bütün genişliğine göre hesaplanıyor; rampa, yüksek yüz ve segman makaradan 0,03 mm aşağıda
- `DI/DI1_hortum`: hortumun ucu hava girişine 0,005 mm gömülü; hortum oraya takılı olduğu için izin listesine yazıldı
- D62 daha sıkı ölçülüyor: kesin ölçüme gönderme eşiği 0,03 mm'den 0,01 mm'ye indi, hareketli çiftler üç açıda ölçülüyor. D14 ve D58 satırlarının ölçüm tarifi netleştirildi
- `cakisma.py` her çiftin en kötü anını artık en derin yere göre seçiyor; hacme göre seçmek yukarıdaki köşeyi kaçırmıştı
- `temas_agi.py` artık gövde içi kopukluğu ve bileşen desteğini de arıyor; `step_oku.py` eklendi
- `IK_makara_plaka`: radyal ayar cıvatalarının yuvaları uzayan gövdeyle yeniden açıldı, hacmi 620 mm³ azaldı

**r3** (2026-12-24). r2'nin bağımsız ölçümünde 69 satırın hepsi geçti, ama bağımsız tasarım incelemesi modeli geri çevirdi: beş izleyicinin makarasını kamda tutan bir yay yoktu, dip son işlem yayı da üretim hızında yetmiyordu. Hareket denetimi bunu göstermez, çünkü modelde teması kam bağlantısı sağlar. Bu revizyonda her yaylı izleyici hesaplandı; eksik yaylar eklendi, zayıflar büyütüldü. Hareket yasaları ve kamlar değişmedi. (r2'nin ölçüm ve inceleme kayıtları `gecmis/r2` klasöründedir. İnceleyici ölçümle aynı anda çalıştırıldığı için sıra kuralı bozulmuştu; bu yüzden ikisi WORKFLOW.json'a yazılmadı. r3'ün hareketi, mafsalları ve yayları ölçüldü; bağımsız ölçüm, bağımsız inceleme ve tam çevrim çakışma taraması r3'te yinelenmedi.)

- Sarma kanatları: külbütörlere çekme çubuğu, yay konsolu ve uzun yay eklendi (`SR_CekmeA/B`, `SR_YayKanatA/B_*`, `SR_A/B_aski1`). Düzen INST 98.1 çizimi 503-716'daki yay çubuğu, uzun yay, pul ve somundan (parça 9, 31, 38, 58); ölçüler hesaptan
- Kağıt pabucu kızağı: kızağın içine üç yay, sabit bloklar ve kilit plakaları (`SR_YayKizak*`, `SR_yay_blogu1-3`, `SR_yay_kilidi1-2`)
- Sarma istasyonunun açma pimi: pimin çevresine yay ve bilezik (`SR_YayPim_*`, `SR_pim_yay_bilezigi`); kılavuz 15 mm kısaldı
- Besleme istasyonunun açma pimi: iki kılavuz direğine yay ve somun (`BS_YayPim*`, `BS_pim_yay_somunu1-2`); direk aralığı 58'den 64 mm'ye çıktı
- Dip son işlem yayları: tel Ø5'ten Ø7'ye çıktı, belgelenen dış ölçü (Ø38,1 x 175,5) aynı kaldı
- Tampon-yağlama: yay kartuşu içindeki yayla birlikte yeniden çizildi (`AI_YG_kartus*`, `AI_YG_Yay_*`); önceki kartuşa yeterli yay sığmıyordu
- Dikiş kıskacı yayı tel Ø4,2'den Ø5'e, kıskaç segmanı yayı Ø3,2'den Ø3,6'ya çıktı
- Redüktör: çıkış göbeği ve dişlisi ana mile bağlandı, giriş milinin alt yatağı çizildi (`TH_red_cikis_gobegi`). Redüktör satın alınan kapalı birim sayıldı
- `SR_pim_pabucu`, `BS_pim_pabuc`: üst yüzleri 0,01 mm aşağı alındı. Tutucu makarası durakta bu yüzlere en çok 0,0026 mm giriyordu; eşiğin altında kaldığı için D62'ye sayılmamıştı
- Sarma çubukları: alt göz kardan mafsal oldu (`SR_KureA/B`, `SR_CubukA/B_kardan_pimi1-2`). İki ucu da küreselken çubuk kendi ekseninde serbestti ve her çevrimde 0,06-0,09° dönüyordu; 35 çevrim sonunda rot başı kanat pimine değiyordu
- Yeni `kuvvet.py`: bütün yaylı izleyicilerin kütlesini ve ivmesini modelin kendisinden alıp yayları denetler. Şartnameye D64-D66 ve Ek C eklendi
- `kaynak/ek-kaynaklar.csv`: kaynak listesinde eksik kalan `PMC-1002/Yerlesim.dxf` özeti. İş akışı `girdi/` klasörünü iş boyunca kilitlediği için ayrı dosyada durur

### Özellik listesi

| modül | içerik | silindir | kutu | uzatma | döndürme | loft | yay | boru | desen | birleştirme | yerleşim kopyası | mafsal | hareket bağı | kam bağı | komut |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `taban` | ana mil, taret milleri, globoid kamlar | 225 | 1 | 8 | 24 | 14 | 0 | 0 | 0 | 3 | 0 | 10 | 8 | 1 | 2645 |
| `isitma` | 1. ve 2. dip ısıtıcı | 107 | 0 | 20 | 10 | 0 | 32 | 2 | 9 | 0 | 0 | 16 | 14 | 2 | 380 |
| `dip_hazirlama` | dip kesme ve çekme | 81 | 44 | 18 | 36 | 0 | 0 | 0 | 9 | 20 | 0 | 15 | 10 | 2 | 457 |
| `dip_son` | dip son işlem (tırtıl) | 98 | 0 | 53 | 25 | 1 | 7 | 0 | 0 | 3 | 0 | 12 | 8 | 2 | 477 |
| `ice_kivirma` | içe kıvırma | 106 | 0 | 34 | 9 | 0 | 1 | 0 | 11 | 4 | 4 | 9 | 8 | 1 | 358 |
| `agiz_istasyon` | ön ve son kıvırma, yağlama, çıkarma | 147 | 0 | 41 | 6 | 0 | 8 | 1 | 0 | 1 | 0 | 15 | 6 | 3 | 458 |
| `besleme` | taslak besleme | 160 | 0 | 52 | 13 | 0 | 8 | 0 | 0 | 12 | 3 | 21 | 9 | 3 | 570 |
| `tahrik` | motor, redüktör, zincir ve kayışlar | 52 | 5 | 36 | 18 | 0 | 0 | 0 | 0 | 6 | 0 | 5 | 5 | 0 | 481 |
| `sase` | kaide ve ayaklar | 33 | 13 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 66 |
| `agiz_taret` | ağız tareti | 45 | 0 | 6 | 22 | 0 | 0 | 0 | 1 | 1 | 6 | 8 | 0 | 7 | 215 |
| `transfer_taret` | transfer tareti | 53 | 0 | 41 | 12 | 0 | 0 | 0 | 2 | 3 | 8 | 25 | 15 | 10 | 406 |
| `sarma` | sarma istasyonu | 195 | 0 | 70 | 10 | 2 | 37 | 0 | 0 | 9 | 0 | 44 | 18 | 4 | 719 |
| `mandren_taret` | mandren tareti | 115 | 0 | 29 | 24 | 1 | 4 | 0 | 16 | 3 | 24 | 47 | 7 | 15 | 536 |
| `is_parcasi` | taslaklar, dipler, bardaklar | 0 | 0 | 3 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 | 0 | 148 |
| toplam | | 1417 | 63 | 413 | 229 | 18 | 97 | 3 | 48 | 65 | 45 | 241 | 108 | 50 | 7916 |

Adlar iki harfli istasyon önekiyle başlar: EN endeks, MT mandren, AT ağız, TT transfer, SR sarma, DH dip hazırlama, DI ısıtma, IK içe kıvırma, DS dip son, AI ağız istasyonları, BS besleme, TH tahrik, SA şase, IS iş parçası.

### Parametreler

Ana ölçüler SolidCraft parametresi olarak da kayıtlıdır (bilgi amaçlı; geometri `tasarim.py` değerlerinden üretilir, parametreyi değiştirmek modeli değiştirmez).

| ad | değer | birim | sınıf | açıklama |
|---|---:|---|---|---|
| n_uretim | 300 | adet/dk | B | azami üretim hızı |
| ENDEKS_BAS | 200.0 | ° | V | ana mil açısı, θ=0 durak başlangıcı |
| ENDEKS_ACI | 160.0 | ° | V | üç taret aynı pencerede ilerler |
| Z_MANDREN | 266.7 | mm | B | mandren ekseninin kaide üstünden yüksekliği |
| Z_DIP | 266.827 | mm | B | dip hazırlama ve dip son işlem istasyon ekseni |
| L_TM | 556.6 | mm | Ö | transfer-mandren eksen uzaklığı |
| L_MA | 620.2 | mm | Ö | mandren-ağız eksen uzaklığı |
| C_T | 190.5 | mm | Ö | transfer endeks eksen aralığı |
| C_M | 342.9 | mm | V | mandren endeks eksen aralığı |
| BARDAK_AGIZ | 89.6 | mm | B | kıvrık ağız dış çapı |
| BARDAK_TABAN | 59.9 | mm | B | taban dış çapı |
| BARDAK_BOY | 111.3 | mm | B |  |
| KIVRIM | 3.5 | mm | B | ağız kıvrımı kalınlığı |
| KAM_BOSLUK | 0.018 | mm | H | endeks kamı-makara boşluğu |
| MIL_STROK | 7.9 | mm | Ö | mandren mili uzama stroku |
| KISKAC_KALKIS | 15.0 | mm | Ö | dikiş kıskacı kalkışı |

### Modül modül ölçüm (θ = 0)

| modül | katı | hacim mm³ | X mm | Y mm | Z mm |
|---|---:|---:|---|---|---|
| `taban` | 127 | 79124192.4 | -709.02..1288.63 | -914.55..257.82 | -574.00..190.00 |
| `isitma` | 116 | 10737177.2 | -653.60..97.66 | -676.63..279.56 | -190.00..348.70 |
| `dip_hazirlama` | 107 | 14537223.7 | 212.52..742.11 | -659.07..-168.40 | -255.00..664.00 |
| `dip_son` | 104 | 15052921.1 | 56.19..465.46 | 250.54..819.94 | -255.00..370.05 |
| `ice_kivirma` | 102 | 11072180.8 | -354.82..-2.98 | 222.97..677.88 | -255.00..420.00 |
| `agiz_istasyon` | 113 | 23178437.2 | 406.00..1270.41 | -527.38..706.52 | -190.00..692.00 |
| `besleme` | 129 | 22551384.9 | -1095.96..-144.37 | -734.95..-114.52 | -396.00..754.23 |
| `tahrik` | 78 | 52080037.5 | -515.35..1958.00 | -531.94..583.00 | -840.00..-31.80 |
| `sase` | 21 | 211980789.9 | -1041.60..1557.60 | -1108.00..886.00 | -840.00..0.00 |
| `agiz_taret` | 111 | 17394244.8 | 200.38..880.90 | -153.56..381.77 | -400.00..500.00 |
| `transfer_taret` | 135 | 4830197.7 | -667.99..-244.62 | -548.69..-110.82 | 0.00..241.01 |
| `sarma` | 167 | 18130792.2 | -873.44..-44.60 | -716.29..109.98 | -489.94..226.37 |
| `mandren_taret` | 194 | 22659096.4 | -326.63..335.35 | -472.18..319.35 | -440.62..562.00 |
| `is_parcasi` | 23 | 159472.4 | -674.33..885.39 | -666.05..393.34 | 220.06..313.34 |
| toplam | 1527 | 503488148.0 | -1095.96..1958.00 | -1108.00..886.00 | -840.00..754.23 |

Komutlardan beklenen katı sayısı 1566, modelde ölçülen 1566. Kapalı olmayan katı: 0. Sahibi bulunamayan gövde: 39.

