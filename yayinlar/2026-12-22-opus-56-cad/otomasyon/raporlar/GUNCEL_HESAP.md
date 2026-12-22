# Güncel hesap (r6 modelindeki düzen)

Bu dosya geçerli sayıları verir. `KUVVET_GUC.md` ilk tasarım turunda yazıldı; oradaki yöntem aynıdır, yay düzeni ve bazı parçalar eskidir. Hepsi analitik hesaptır, FEA veya deney değildir.

## 1 · Tork ve motor

| büyüklük | modeldeki düzen | ilk hesap düzeni (KUVVET_GUC) |
|---|---|---|
| Ana mil torku, tepe | **61,0 N·m** | 75,8 N·m |
| Ana mil torku, RMS | 17,7 N·m | 23,3 N·m |
| Ana mil torku, en küçük (yaylar mili sürer) | -17,2 N·m | -28,8 N·m |
| Ana mil gücü, tepe | 191,8 W | 238 W |
| Motor torku, tepe (oran 45, verim 0,875) | 1,55 N·m | 1,93 N·m |
| Çene kuvveti ve kayma emniyeti | 35 N, 5,5 | 60 N, 9,4 |

Fark: kavrama yayı artık kol ile gövde arasında, kaldırma yayı makarada 40 N ön yüklü, çene kuvveti 35 N. Motor seçimi (0,25 kW, anma 1,77 N·m) aynı kalır.

## 2 · Pres aşırı yük yayı (`Kalip_yayi`)

Yay Ø6 tel, Ø30 ortalama çap, 12 çalışan sarım (EN 10270-1 SH). Takılı boy 109,8 mm, serbest boy 141,7 mm.

| büyüklük | değer | sınır |
|---|---|---|
| Yay katsayısı | 40,75 N/mm | - |
| Ön yük; normal baskıda çubuk kuvveti | 1 300 N; 1 031 N | ön yük büyük olmalı, yay normalde esnemez |
| Ön yükte gerilme / tel dayanımı (eğrilik düzeltmeli) | 0,38 | 0,50 |
| Burç ağızda takılınca esneme | 16,6 mm | sarımlar kapanana kadar 28,8 mm |
| O anda yay kuvveti; gerilme / dayanım | 1 976 N; 0,44 | 0,50 |
| Pres makarası kuvveti, takılmada | 3 345 N | - |
| Kam yüzeyi Hertz basıncı, takılmada | 1 018 MPa | 1 200 MPa |
| Makara pimi eğilmesi, takılmada | 273 MPa | 300 MPa |
| Ana mil torku, takılmada | 90,7 N·m | 110 N·m, sınırlayıcı kaymaz |
| Koç kuvveti üst sınırı, ince sert engelde (sürtünmesiz) | 8,3 kN | alt kiriş 64 MPa, sınır 78 |

Koç içine düşünülen 1 875 N disk yay paketi **tasarımdan çıkarıldı ve modelde yoktur**. İnce engelde de koç kuvvetini yaylı çubuk sınırlar (son satır); paket 2,5 mm sonra kapandığı için bu sınırı değiştirmiyordu.

Takılmada motor durmaz, çünkü tork sınırlayıcının altında kalır. Kovan uzayınca motoru kesecek anahtar modelde yoktur (EKSIKLER).

## 3 · Mil-göbek bağlantıları

Yükler sınırlayıcı kayarken alınır (ana milde 110 N·m).

| yer | eleman | tork | gerilme | sınır |
|---|---|---|---|---|
| Ara mil, z20 dişli | kama 6x6x18 | 37,8 N·m | yüzey basıncı 75 MPa | 100 MPa |
| Ara mil, sınırlayıcı göbeği | Ø6x25 silindirik pim, çift kesme | 37,8 N·m | kesme 67 MPa, göbekte ezilme 105 MPa | 120 ve 150 MPa |
| Redüktör mili, 36 diş kasnak | kama 6x6x28 | 19,7 N·m | yüzey basıncı 25 MPa | 100 MPa |
| Ana mil, z60 dişli | kama 8x7x31 | 110 N·m | 81 MPa | 100 MPa |

Sınırlayıcı göbeğinin eti 3 mm olduğu için kama kanalı açılmadı, pim kullanıldı. Pim kasnağın altında gömülüdür.

## 4 · Tabla sıkışırsa: kesme pimi

Dik mildeki helis dişli mile Ø2x30 pirinç pimle bağlıdır (çift kesme, yarıçap 10 mm). Pirinç kesme dayanımı 230-300 MPa kabul edilirse pim **14-19 N·m** torkta kırılır (malzeme değeri tahmin). Dik milin normal torku 1 N·m altındadır.

| parça | pim yokken (110 N·m gelir) | pim kırılırken | sınır |
|---|---|---|---|
| Cenevre pimi Ø8 eğilmesi | 350 MPa, YETERSİZ | 60 MPa | 300 MPa |
| Helis diş kökü | 390 MPa, YETERSİZ | 67 MPa | 150 MPa |

Pim kırılınca tabla durur, kamlar dönmeye devam eder. Makineyi durduran anahtar yoktur; yeniden çalıştırmadan önce tabla 0° konumuna alınıp pim değiştirilir.

## 5 · Tork sınırlayıcının sıkma kuvveti

Ara milde 37,8 N·m için iki sürtünme yüzeyi ve 25,7 mm ortalama yarıçapla gereken eksenel kuvvet: µ 0,12'de 6 133 N, µ 0,30'da 2 453 N.

| disk yay seçeneği | kuvvet, 0,75 h0 ezilmede |
|---|---|
| 52 x 20,4 x 2,0, h0 1,50 | 4 288 N |
| 52 x 20,4 x 2,5, h0 1,25 | 6 665 N |
| 52 x 20,4 x 3,0, h0 1,10 | 9 960 N |

Disk yay modelde sıkışmış, düz halka olarak çizilidir; stok ölçüsü katalogdan seçilmedi. 110 N·m ayarı montajda somunla ve tork anahtarıyla doğrulanmalıdır.

## 6 · Yay burkulması

EN 13906-1 yaklaşımı, iki ucu paralel yataklı yay (ν = 0,5). Oran, burkulma başlayan ezilmenin kullanılan ezilmeye bölümüdür.

| yay | serbest boy / ortalama çap | ezilme / serbest boy | burkulma sınırı | sonuç |
|---|---|---|---|---|
| Kavrama | 3,26 | 0,37 | burkulmaz | uygun |
| Kaldirma | 6,90 | 0,42 | 0,28 | kılavuz pim gerekli: 51 mm pim modelde var |
| Pres | 4,32 | 0,42 | burkulmaz | uygun |
| Salinim | 4,71 | 0,41 | burkulmaz | uygun |
| Burc | 5,88 | 0,39 | 0,43 | kılavuz pim gerekli: 51 mm pim modelde var |
| Kaldirici | 6,94 | 0,37 | 0,27 | kılavuz pim gerekli: 57 mm pim modelde var |
| Platform | 5,09 | 0,45 | burkulmaz | uygun |

Magazin ve itici yayları çubuğun üstünde çalışır, çubuk kılavuzdur. Yayların yorulma ömrü hesaplanmadı.

## 7 · Tabla kilidi, mandal ve yuva pahı

Kilit yüzeyi boşluğu 0,10 mm, pim-yarık boşluğu 0,05 mm (CAD ölçümü). Kilit yayının uçlarında (121-155° ve 325-359°) kilit tablayı yalnız tek yönde tutar. Bu, dış Cenevrenin geometrisinden gelir; r3 bunu iki önlemle karşılar:

- **Mandal pimi:** yarım küre uçlu Ø8 pim, 90° konik yuvaya boşluksuz oturur. Yay Ø1 tel, Ø6,6 ortalama çap, 5,5 çalışan sarım: 6,4 N/mm. Oturmuş konumda 3 mm ezilmeyle 19 N, 56 mm yarıçapta 1,08 N·m ortalama torku verir; tabla yatağı sürtünmesi 0,30 N·m tahmin edildi. Dönüşte pim 2,2 mm geri itilir, yay kuvveti 34 N olur. Deneyle doğrulanmadı.

- **Yuva pahı:** 1,0 mm x 45°. Mandal hiç tutmasa bile parça yuva ağzına girerken (θ = 133°) tabla en çok 0,25° oynar, bu R100'de 0,44 mm'dir. Pah ile yuva boşluğu 1,05 mm yakalar.

## 8 · Burç geçmesi (S4)

Kalın cidarlı boru (Lamé) hesabı. Parça çelik, Ø40 / Ø20 H7 (+0,021 / 0). Kuvvet, preslemenin son anındaki değerdir.

| burç | sıkılık | sürtünme | basınç | en büyük kuvvet | burçta çevre gerilmesi |
|---|---|---|---|---|---|
| CuSn8, H7/p6 (bırakıldı) | 1,0 µm | 0,08 | 1,5 MPa | 153 N | 4 MPa |
| CuSn8, H7/p6 (bırakıldı) | 1,0 µm | 0,12 | 1,5 MPa | 230 N | 4 MPa |
| CuSn8, H7/p6 (bırakıldı) | 18,5 µm | 0,08 | 28,2 MPa | 2 832 N | 82 MPa |
| CuSn8, H7/p6 (bırakıldı) | 18,5 µm | 0,12 | 28,2 MPa | 4 248 N | 82 MPa |
| CuSn8, H7/p6 (bırakıldı) | 35,0 µm | 0,08 | 53,3 MPa | 5 358 N | 156 MPa |
| CuSn8, H7/p6 (bırakıldı) | 35,0 µm | 0,12 | 53,3 MPa | 8 037 N | 156 MPa |
| POM-C, 20 +0,090 / +0,045, 5 mm kılavuzlu | 24,0 µm | 0,15 | 1,3 MPa | 183 N | 4 MPa |
| POM-C, 20 +0,090 / +0,045, 5 mm kılavuzlu | 24,0 µm | 0,30 | 1,3 MPa | 366 N | 4 MPa |
| POM-C, 20 +0,090 / +0,045, 5 mm kılavuzlu | 57,0 µm | 0,15 | 3,1 MPa | 434 N | 9 MPa |
| POM-C, 20 +0,090 / +0,045, 5 mm kılavuzlu | 57,0 µm | 0,30 | 3,1 MPa | 869 N | 9 MPa |
| POM-C, 20 +0,090 / +0,045, 5 mm kılavuzlu | 90,0 µm | 0,15 | 4,9 MPa | 686 N | 14 MPa |
| POM-C, 20 +0,090 / +0,045, 5 mm kılavuzlu | 90,0 µm | 0,30 | 4,9 MPa | 1 371 N | 14 MPa |

Bronz burçta 1 500 N yetmez. POM-C burçta en kötü durum 1 371 N ile presin anma kuvvetinin altındadır; en gevşek eşleşmede burcu 183 N tutar. POM'un zamanla gevşemesi (sürünme) bu tutuşu azaltır; hesaba katılmadı. E = 2 800 MPa, µ = 0,15-0,30 mühendislik tahminidir, katalogdan doğrulanmadı.

## 9 · S3 burç düşmesi

İtici θ = 185,1°'de durunca burç kanaldaki deliğin üstündedir ve 28 mm düşer: 76 ms, yani 13,6°. Kılavuz (Ø19,80 x 5 mm, 1 mm pah) deliğe girer, omuz parçanın üstüne oturur, burç üstü Z 415 olur. İtici 200,1°'de dönmeye başlar, burç 198,7°'de yerindedir. Kılavuzun yakaladığı kaçıklık 1,1 mm; tabla, yuva ve kanal boşluklarının toplamı 0,3 mm. Zımba omzu alt konumda tam Z 415'tedir: takılan burcu yerine iter, oturmuş burca kuvvet uygulamaz. Hava direnci, sekme ve sürtünme hesapta yoktur.

## 10 · Yaylı takımlar

| takım | serbest alt konum | parça ya da burç üstü | yayın ezildiği yol | temas aralığı |
|---|---|---|---|---|
| S2 bastırma halkası | Z 399 | Z 400 | 1 mm | 245,6°-284,7° |
| S5 probu | Z 398 | Z 400 | 2 mm | 242,8°-287,5° |

S5 göstergesi burç doğru yükseklikteyse 2 mm kalkar. Burç yoksa prob ucu (Ø17) parçanın Ø20 deliğine girer ve gösterge kalkmaz. Burç 0,2 mm alçak ya da yüksekse ibre, plakadaki sınır çizgilerinin dışına çıkar. Karar gözle verilir; hatalı parçayı ayıran bir düzen yoktur.

## 11 · Tek kol sıkışırsa makara pimi

Kuvvetler `KUVVET_GUC.md` K9 maddesinden: yalnız ana sınırlayıcı çalışır, sıkışma en elverişli açıdadır.

| kol | makara kuvveti | Ø10 pim (r2) | Ø12 pim (r3) | sınır |
|---|---|---|---|---|
| Salınım | 4 710 N | 384 MPa | 222 MPa | 300 MPa |
| Üst platform | 5 020 N | 409 MPa | 237 MPa | 300 MPa |
| Tahliye kaldırıcı | 6 220 N | 507 MPa | 293 MPa | 300 MPa |
| Burç itici | 4 470 N | 364 MPa | 211 MPa | 300 MPa |

Magazin ve itici çubuklarında pim çatalın içinde, iki yandan desteklidir; Ø10 pimde aynı en büyük kuvvetle 276 MPa çıkar. Kam yüzeyindeki Hertz basıncı değişmedi: 1 175-1 384 MPa, sınır 1 200. Yani sıkışmada pim kalıcı eğilmez, ama kaldırıcı ve platform kamında yüzey izi kalabilir. Strok uçlarında kuvvet daha büyüktür. Kol başına kaçma elemanı yoktur.

