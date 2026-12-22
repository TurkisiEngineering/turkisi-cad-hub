# MODEL_LOG · opus56-mechanical-automation

- Program: SolidCraft 0.59.0, açık uygulama penceresi, MCP GUI köprüsü. Bütün modelleme komutları açık belgeye gönderildi.
- Geçerli dosya: `opus56-mechanical-automation-r6.sc`. Önceki revizyonlar (`-r1.sc`, `-r2.sc`, `-r3.sc`, `-r4.sc`, `-r5.sc`) arşiv olarak durur.
- Kurulum betikleri: `kurulum/a00…a73` (r1), `a74…a83` (r2), `a90…a96` (r3), `a97` (r4), `a98` (r5), `a99` (r6). Her betik bir küçük aşamadır; komutlar partiler halinde canlı pencerede çalışır.

## r1 · kurulum sırası

| aşama | betik | yapılan | ölçülerek görülen |
|---|---|---|---|
| 1 | a00, a01 | 55 ana parametre, taban, dikmeler, üst tabla | zarf X -300..330, Y -290..290 |
| 2 | a02–a07 | altı yarıklı dış Cenevre, dik mil, tabla, yuvalar, kilit yayı | merkez mesafesi 100,00 mm |
| 3 | a08–a15 | ana mil, dokuz kam (matematiksel profil), yataklar, düz ve helis dişliler | kam profilleri `hesap/kamlar.py` ile aynı ifade |
| 4 | a16–a29 | robot: kolon, kremayer-pinyon, kaldırma, iki çeneli kavrayıcı; ilk eklem denemeleri | dönüş 90°, kaldırma 50 mm |
| 5 | a30–a39 | toggle pres: iki kol, koç, kılavuz, çekme çubuğu, alt kiriş ve örs | koç stroku 35 mm |
| 6 | a40–a44 | üst platform, burç besleme, parça magazini, tahliye ve oluk | statik çakışma taraması |
| 7 | a45–a48 | hesap bulguları K1, K2, K3, K7, K8: HTD8M kayış, Ø20 mil, tork sınırlayıcı, yaylı çekme çubuğu, uzun göbekler | `raporlar/YAPILAN_DEGISIKLIKLER.md` |
| 8 | a49–a51 | bilyalı mandal, muhafaza, iş parçaları ve taşıyıcı kopyaları | |
| 9 | a52–a55 | bütün eklemler, `Tum_makine` hareket çalışması; iki kamda takipçi yönü düzeltildi | tek sürücü `J_ana` |
| 10 | a56, a57 | hareketli çakışmaların düzeltilmesi: muhafaza dikmesi, arka panel, kaldırıcı çatalı, bıçak, burç kulesi | dinamik tarama |
| 11 | a58, a59 | malzeme ataması | bütün gövdelerde malzeme var |
| 12 | a60–a63 | dokuz kam kapama yayı, tablaları, pimleri ve platform yay köprüsü | 511 kapalı gövde |
| 13 | a65 | parça kulesi vidaları: delik konumu iş parçası çapına bağlıydı, vidalar sabitti; delikler önce sabitlendi, sonra robot eksenine bağlandı (a73) | Ø45 denemesinde 8 çakışma 0'a indi |
| 14 | a67, a68 | parça numarası, malzeme sınıfı, satın alma bilgisi, patlatılmış görünüm | parça listesi 312 satır |
| 15 | a71 | mandal bilyası geri çekilmiş konuma alındı, yayı kısaltıldı | tabla dönerken 15,5 mm³ kayıt 0'a indi |
| 16 | a73 | kule vidası deliklerinin X konumu `robot_x` ifadesine bağlandı | 511 gövde önceki dosyayla aynı; Ø40 ve Ø45'te θ = 0° tam taraması temiz |

## r2 · bağımsız denetimden sonra

r1 teslim öncesi üç ayrı ajanla denetlendi (hesap, istek uygunluğu, bağımsız ölçüm). Bulguların modele yansıması:

| aşama | betik | yapılan | denetim bulgusu |
|---|---|---|---|
| 1 | a74 | pres koruma yayı Ø6 tel, Ø30 ortalama çap; kovan ve taban Ø37 deliğe büyütüldü | eski yay 1 300 N ön yükü taşımıyordu |
| 2 | a75, a76, a77 | iki kama, Ø6x25 göbek pimi, Ø2x30 pirinç kesme pimi, uzatılmış kılavuz pimler, yeni platform yayı | mil-göbek bağlantıları ve tabla sıkışma koruması eksikti |
| 3 | a78, a81 | 46 panel takozu ve 46 havşa başlı M3x10 vida; tek takoz ve tek vida bileşeni, kalanı örnek (occurrence) | paneller bağlantısızdı |
| 4 | a79 | dikme-kiriş vidaları, dikme köşebentleri, üst sac vidaları, kapı menteşe kanatları, kol, kayıt, acil stop ve emniyet anahtarı vidaları | muhafaza çerçevesi bağlantısızdı |
| 5 | a82 | üst sacda iki doldurma ağzı ve döner kapakları | magazinler kapı kapalıyken dışarıdan doldurulamıyordu |
| 6 | a80 | olukta kayan bitmiş parça kopyası; yeni parçaların numarası, malzemesi ve satın alma sınıfı | bitmiş parça oluk ağzında kayboluyordu |

## r3 · tasarım incelemesi turu 1'den sonra

Bağımsız inceleyici r2'ye REVISE verdi (`REVIEW_R1.md`). Bütün düzeltmeler açık pencerede, aynı belgede yapıldı.

| aşama | betik | yapılan | bulgu | ölçülen |
|---|---|---|---|---|
| 1 | a90, a91 | yuva ağzına 1 mm pah; mandal bilyası yerine Ø8 yarım küre uçlu pim ve 90° konik yuva; örs 0,22 mm yükseltildi, kenarı pahlandı | RV1-01, RV1-08 | örs üstü Z 356,92 |
| 2 | a92 | S2: pilot Ø19,96 ve yaylı bastırma halkası. S5: prob 2 mm aşma payı, ibre dayaması, gösterge sınır çizgileri. S3: zımba burnu 0,3 mm kısa | RV1-02, RV1-03 | halka alt yüzü 431, prob ucu 430 (üst konum) |
| 3 | a93 | burca Ø19,80 x 5 mm kılavuz ve pah; oluğa düz ağız, tabla payı parça çapına bağlı; bıçak ve kule vidaları parça çapına bağlı | RV1-04, RV1-06, RV1-07 | 40 mm'de konumlar değişmedi |
| 4 | a94 | yaylı takımların temas konumundaki örnekleri, düşen burcun ara konumu; zımbadaki burç örneği kaldırıldı | RV1-02, RV1-03, RV1-04 | 674 gövde |
| 5 | a95 | Cenevre açısı `station_count` ifadesine bağlandı; yeni parçaların künyesi | RV1-12 | hatalı özellik 0 |
| 6 | a96 | yedi kam kolunda makara pimi Ø12, tek parametre `roller_pin_d` | RV1-09 | 674 kapalı gövde |

Geçme seçimi (RV1-05), ölçüt satırları (RV1-11) ve panel kalınlıkları (RV1-10) `DESIGN_SPEC.md` r3'te; hesaplar `raporlar/GUNCEL_HESAP.md` 7–11'de.

## r4 · üreticinin tam statik kontrolünden sonra

| aşama | betik | yapılan | neden | ölçülen |
|---|---|---|---|---|
| 1 | a97 | burç kolundaki makara pimi deliği, zaman çizelgesinin sonunda yeniden açıldı | r3'te pim Ø12 olunca, sonradan eklenen yay ayağı deliğe 0,5 mm giriyordu: kol ile kendi pimi 11,66 mm³ çakışıyordu | kol 64 225,06 → 64 213,40 mm³, pim çakışması 0; öteki 673 gövde aynı (`raporlar/r3_r4_fark.json`) |

Hareketli tarama bunu göstermedi: aynı katı gruptaki çiftleri dışarıda bırakır. Onlar θ = 0°'da bütün gövdelerle ayrıca denetlenir.

## r5 · eksik bağlantılar

r4'ün bağımsız ölçümü bütün satırlarda GEÇTİ verdi, ama S5 ibresinin prob miline bağlı olmadığını gösterdi. Bunun üzerine iki tarama yazıldı ve bütün makineye uygulandı: kendi grubunda hiçbir parçaya değmeyen gövdeler (`araclar/bagli_mi.py`) ve içi boş kalan delikler (`araclar/bos_delik.py`). Bulunanlar açık pencerede, dört küçük aşamada düzeltildi.

| betik | yapılan | neden | ölçülen |
|---|---|---|---|
| a98_1 | S5 ibresine Ø2,8 muylu; gösterge plakasının altına kulak ve 2 x M3; oluk ayakları sacın altına kadar uzatıldı; burç kanalı ayakları 0,5 mm yükseltildi, 3 x Ø5 pim | ibre 0,034, oluk 0,19, kanal 0,5 mm boşlukla duruyordu; plaka platforma yalnız kenarından değiyordu | üç aralık 0,00 |
| a98_2 | döner tabla–mil flanşı 6 x M6, tabla yatak kapağı 4 x M4, örs M6 (hepsi havşa); robot kol kapağı 4 x M4, kol sıkma vidası M5; kullanılmayan iki yay yuvası kaldırıldı | delikler hazırdı ya da hiç yoktu, vidalar konmamıştı | 695 gövde |
| a98_3 | motor plakası 4 x M8 (ayar yarıklarında), redüktör ve motor ayağı 4'er M6, motor kasnağı M5 tespit vidası, altı ayağa M10 saplama; iki orta ayak 20 mm kaydı | tahrik tabana bağlı görünmüyordu; orta ayak saplaması M8 başına denk geliyordu | 708 gövde |
| a98_5 | gösterge kulağı ve ibre muylusu kovandan uzaklaştırıldı; havşa vidaları 0,02 mm kaldırıldı | ilk tam kontrol kulak–kovan arasında 174 mm³ çakışma ve hesaplanamayan 7 vida konisi gösterdi | kayıt yalnız kam–makara teğeti, denetlenmeyen 0 |

r4'ten r5'e değişen gövdeler: `raporlar/r4_r5_fark.json`. Tarama sonuçları: `raporlar/baglanti.json`, `raporlar/bos_delik.json`. Kendi grubuna değmeyen on küme kaldı ve hepsi bilerek boşlukludur: iki itme yayı, disk yay paketi, üç segman (0,1 mm yuva boşluğu), kayış, iki döner doldurma kapağı ve pimle taşınan ikinci çekme kolu.

## r6 · çekme çubuğu ve küçük bağlantı düzeltmeleri

r5'in bağımsız ölçümü bütün satırlarda GEÇTİ verdi. Ek kontrolünde, birbirine değen ama arasında vida, pim ya da mil–delik geçmesi olmayan parçaları aradı ve presin çekme çubuğunun çatallara yalnız alnıyla değdiğini buldu. Üreticinin iki taraması bunu göremezdi: aralık sıfırdı ve boş delik yoktu. Aynı kontrolün öteki bulguları da giderildi.

| betik | yapılan | neden | ölçülen |
|---|---|---|---|
| a99_r6 | çubuğun iki ucuna M10 diş (14 mm), çatallara karşılık delik, iki Ø3x24 emniyet pimi | pres inerken çubuk çeker; alın teması çekme taşımaz | 14,00 mm kavrama |
| a99_r6 | tabla vidaları M6x20 yerine M6x25, gösterge vidaları M3x8 yerine M3x10 | dişte 0,91 ve 1,67 çap kavrama kısaydı | flanşta 10 mm (1,7 çap), alüminyumda 7 mm (2,3 çap) |
| a99_r6b | burç kanalı: arkada 2 x Ø5, önde 2 x Ø3 pim; delikler kanal tabanının içinde biter | Ø5 delik 4,8 mm duvarı yarıyordu, delikler kanalın içine açılıyordu | duvarda en az 1 mm |
| a99_r6b | motor plakasının sol ön vidası ve yarığı X -215'ten -140'a | redüktör ayağı 1,75 mm sonra vida başına dayanıyordu | gergi yolu 8 mm |
| a99_r6b | redüktör mil deliği Ø22 yerine Ø20; acil stop butonuna Ø22 gövde | mil boşluktaydı, buton kutuya yalnız yüzünden değiyordu | aralık 0 |

r5'ten r6'ya değişen gövdeler: `raporlar/r5_r6_fark.json`.

Kayıt notu: `REVIEW_R1.md` kapıya, inceleyici iki cümleyi düzeltmeden altı saniye önce kaydedildi. Mühür bozulmasın diye kayıtlı metin yerinde durur; son metin `raporlar/r2/REVIEW_R1_inceleyicinin_son_hali.md` dosyasındadır. Fark iki cümledir (hareketlerin başlama açıları, kızak sayısı); karar ve bulgular aynıdır.

## Canlı gösterimler

Açık pencerede `Tum_makine` çalışması `motion.play` ile oynatıldı. Tek girdi `J_ana`. Kare sayısı ve süre betik çıktısından alındı.

| sahne | θ aralığı | kare | süre [s] | gizlenen | model |
|---|---|---|---|---|---|
| kesintisiz altı çevrim | 0–2160° | 271 | 147 | - | r6 |
| Cenevre, alttan | 0–360° | 73 | 42 | diğer gruplar | r3 |
| kam ve takipçiler | 0–360° | 73 | 40 | muhafaza, gövde, tahrik, burç magazini | r3 |
| robot | 0–360° | 73 | 36 | muhafaza | r3 |
| kavrayıcı | 140–380° | 61 | 26 | muhafaza, magazin, gövde | r3 |
| magazin ayırıcı | 80–300° | 56 | 23 | muhafaza | r3 |
| toggle pres | 130–370° | 61 | 28 | muhafaza, burç magazini, bir yanak | r3 |
| tahliye | 140–360° | 56 | 28 | muhafaza | r3 |
| üstten tabla indeksleme | 0–360° | 73 | 43 | muhafaza | r3 |
| bütün makine | 0–623° | 90 | 56 | - | r1 |
| muhafazanın içinden | 1081–1690° | 88 | 56 | - | r1 |
| saydam muhafaza | 0–235° | 48 | 56 | - | r1 |

## Karşılaşılan sorunlar ve çözümler

| sorun | neden | çözüm |
|---|---|---|
| Kayış kasnağı diş diş kesilince komut zaman aşımına düştü | 36 ve 72 ayrı kesim | tek eskiz profiliyle kuruldu |
| Magazin ve tahliye itme çubukları 180° ters fazda gitti | takipçi kamın öteki yanına oturdu | `joint.cam` içinde `flip` |
| Kam çözücüsü bazı tam derecelerde temas noktasını kaybetti | profil parçalarının ek yeri tam dereceye denk geliyor | bütün olaylara ortak 0,137° faz |
| Kavrama yayı çekirdek tarafından reddedildi | teller teğet | 10,5 sarım yerine 9,5 |
| Platform kolunun burç yeri kuyrukla doldu | birleştirme deliği kapattı | delik yeniden açıldı, tam taramada 0 çakışma |
| Uzak açıya tek komutla gidince sahte çakışmalar | `joint.drive` büyük sıçramada yanlış çözüme oturuyor (0°'dan 1020°'ye) | en çok 24° adımla yürünür; bu yolla 55 konum temiz ve kuramla uyumlu |
| Mandal bilyası dönen tablayla 15,5 mm³ örtüştü | bilya dışarıda sabit çizilmişti | geri çekilmiş konumda çizildi |
| r2 kama ve pimleri yanlış açıda yerleşti | makine 140° konumundayken düzenlenmişti | `J_ana` = 0'a alınıp yeniden yerleştirildi |
| Panel vidaları dik durdu, panellerle 72,7 mm³ örtüştü | taşıma komutu vidanın ilk dönüşünü sildi | dönüş açısı komutta tam verildi, tam taramada 0 kayıt |
| Bombe başlı panel vidaları zarfı 2 mm büyüttü | başlar panel dışında kaldı | havşa başlı M3x10 kullanıldı, zarf 630 x 580 x 690 mm kaldı |
| Mandal bilyası gövdeden 1,7 mm taşıyordu, yana kaçabilirdi | gövde ağzı r1'de tabla mili için kısaltılmıştı | bilya yerine gövdede 7 mm kılavuzlanan pim |
| r2'de S2 pilotu, S5 probu ve S3 burcu görünüşte doğruydu ama iş yapmıyordu | bu istasyonların şartnamede ölçü satırı yoktu | D23–D37 satırları ve yeni takımlar |

## Bilinen sınırlar

- Uygulamanın aynı anda en çok 16 bağlantısı var ve bilgisayardaki başka oturumlar da kullanıyor. Bu yüzden aynı MCP sunucusu tek bağlantı tutan küçük bir köprü betiğiyle (`araclar/kopru.py`) kullanıldı.
- Çakışma, kinematik ve zarf ölçümleri kaydedilmiş dosyanın kopyasında, salt okunur olarak `solidcraft-cli` ile yapıldı. Bu yolla geometri üretilmedi.
- Tabla, Cenevre yasasını taşıyan bağlantı eklemiyle döner; pim ile yarık arasındaki temas çözücüyle değil çakışma ölçümüyle denetlendi.
- İş parçaları taşıyıcıdan taşıyıcıya eklemle geçmez. Her taşıyıcıda bir kopya vardır, görünürlüğü yalnız ana mil açısından hesaplanır.
- Yaylar montajda şekil değiştirmez; en sıkışık boyda çizildi.
- S2 halkası, S5 probu ve mandal pimi iki konumda örneklendi. Hangisinin göründüğü yalnız ana mil açısından hesaplanır; yay teması çözülmez.
- Şartnameden sapmalar: `raporlar/YAPILAN_DEGISIKLIKLER.md`.

## Son durum

- Dosya: `opus56-mechanical-automation-r6.sc`, sha256 ilk 16: `eb47f60b0381d767`.
- 711 gövde, hepsi kapalı; hatalı özellik yok. θ = 0°'da bütün gövde çiftleri 40 ve 45 mm'de denetlendi; o açıda gizli olan gösterim kopyalarının kayıtları elendi, görünen gövdelerde yalnız kam–makara teğeti var (`raporlar/son_kontrol.json`). θ = 0°'da 683 gövde görünür, 28'i başka açıda görünen gösterim kopyasıdır.
- Üreticinin kendi ölçümü (bağımsız doğrulama değildir): `raporlar/olcum_ek_r6.json` (D25–D32, D35), `raporlar/cakisma_verisi.json`, `raporlar/tarama45.json`.
- r6 ile altı çevrim açık pencerede kesintisiz oynatıldı: 271 kare, 147 s; tabla her turda 60° ilerledi (`raporlar/alti_cevrim.json`).
