# KAM RAPORU · opus56-mechanical-automation

> **Not:** Bu rapor ilk tasarım turunda yazıldı. Kam geometrisi ve basınç açıları geçerlidir. Kilit bulgusu (1. bölümdeki YETERSİZ satırı ve B3) mandal eklenmeden önceki durumu anlatır: S1 altına konik yuvaya oturan yaylı mandal sonradan modellendi. Geçerli değerlendirme `GUNCEL_HESAP.md` 7. bölümde, kalan sınır `EKSIKLER.md` E7 maddesindedir.

Durum: analitik hesap. CAD ölçümü yoktur. Bağımsız denetçi önceki sürümde iki hata buldu, ikisi de düzeltildi (son bölüm); düzeltilmiş sürüm yeniden denetlenmedi. Kinematik kaynağı `hesap/kinematik.py`; bu dosyayı `hesap/kam_raporu.py` üretir, elle düzenlenmez.
Etiketler: başlığında **[analitik hesap]** yazan tablodaki bütün sayılar formülden, **[mühendislik tahmini]** yazanlar varsayımdan gelir. Bu raporda **CAD ölçümü** sınıfından sayı yoktur.
Birim mm, derece, saniye. Ana mil 30 dev/dk, 1 tur 2 s, 1° = 5,56 ms.

## 1 · Sonuç [analitik hesap]

- Dokuz kamın hepsinde basınç açısı 30° altında. En büyüğü kavrayıcı kamında 26,1° (θ = 205°), sınıra 3,9° pay var.
- Hiçbir kamda alt kesme yok. En keskin dışbükey yer kavrayıcı kamında: hatve ρ 29,5 mm, profil ρ 17,5 mm; makara yarıçapı 12 mm.
- Cenevre: indeks 0,667 s, bekleme 1,333 s, en büyük hız 180°/s, en büyük ivme 13,32 rad/s². Formül ile sayısal türev uyuşuyor.
- YETERSİZ: pim yarıktan çıktıktan sonra (θ = 121° … 155°) kilit tablayı yalnız bir yönde tutar; geri yönde 0,72° oynama kalır. Fren ya da mandal gerekir (bölüm 8, B3).
- Dikkat: magazin ve burç iticisinde itilen parça öne kaçabilir, sabit dayama gerekir (B7, tahmin).

## 2 · Kam geometrisi [analitik hesap]

| Kam | Takipçi | Temel daire R (profil) | Profil en büyük R | Makara Ø | Makara merkezi R | Kam kaldırması | Kol açısı / çubuk yolu |
|---|---|---|---|---|---|---|---|
| Kaldırma (robot dikey) | salınımlı, kol 60 | 56,00 | 72,67 | 24 | 68,00 … 84,67 | 16,67 | 15,967° |
| Salınım (robot 90°) | salınımlı, kol 60 | 56,00 | 72,16 | 24 | 68,00 … 84,16 | 16,16 | 15,476° |
| Kavrayıcı | salınımlı, kol 60 | 56,00 | 75,32 | 24 | 68,00 … 87,32 | 19,32 | 18,531° |
| Üst platform | salınımlı, kol 60 | 56,00 | 66,65 | 24 | 68,00 … 78,65 | 10,65 | 10,199° |
| Pres (toggle) | salınımlı, kol 60 | 56,00 | 73,71 | 24 | 68,00 … 85,71 | 17,71 | 16,973° |
| Tahliye kaldırıcı | salınımlı, kol 60 | 56,00 | 64,87 | 24 | 68,00 … 76,87 | 8,87 | 8,497° |
| Tahliye itici | öteleme | 56,00 | 66,46 | 24 | 68,00 … 78,46 | 10,46 | 10,460 mm |
| Parça ayırıcı (magazin) | öteleme | 55,86 | 68,00 | 24 | 67,86 … 80,00 | 12,14 | 12,139 mm |
| Burç itici | salınımlı, kol 60 | 55,23 | 67,00 | 24 | 67,23 … 79,00 | 11,77 | 11,277° |

Kam kalınlığı 12 mm ve makara Ø24 tasarım kararıdır. Parça ayırıcı ve burç kamı üst beklemede başlar; temel daireleri bu yüzden 56 değil 55,86 ve 55,23 mm çıkar. İşlevsel sakıncası yok, `cam_base_radius` = 56 ile birebir aynı sayı değildir.
En büyük profil yarıçapı 75,3 mm; pivot milinin (Ø20) yüzeyine 11,8 mm kalır. Kol göbeği çapı bu hesapta yoktur.

![Profiller](kam_profiller.png)

## 3 · Yükselme, bekleme, dönüş açıları [analitik hesap]

Bütün açılara 0,137° ortak faz dahildir. Yükselme: kam yarıçapı büyür. Dönüş: küçülür. Parça ayırıcı ve burç kamında iş stroku dönüş bölümündedir (yay iter, kam geri çeker).

| Kam | Yükselme | Dönüş | Bekleme (aralık ve süre açısı) | Yük. / bek. / dön. toplamı |
|---|---|---|---|---|
| Kaldırma (robot dikey) | 2,137 → 54,137 (52°)<br>176,137 → 228,137 (52°) | 98,137 → 150,137 (52°)<br>274,137 → 326,137 (52°) | 54,137 → 98,137 (44°)<br>150,137 → 176,137 (26°)<br>228,137 → 274,137 (46°)<br>326,137 → 2,137 (36°) | 104° / 152° / 104° |
| Salınım (robot 90°) | 40,137 → 108,137 (68°) | 214,137 → 282,137 (68°) | 108,137 → 214,137 (106°)<br>282,137 → 40,137 (118°) | 68° / 224° / 68° |
| Kavrayıcı | 2,137 → 54,137 (52°)<br>151,137 → 175,137 (24°)<br>176,137 → 228,137 (52°) | 98,137 → 150,137 (52°)<br>274,137 → 326,137 (52°)<br>327,137 → 356,137 (29°) | 54,137 → 98,137 (44°)<br>150,137 → 151,137 (1°)<br>175,137 → 176,137 (1°)<br>228,137 → 274,137 (46°)<br>326,137 → 327,137 (1°)<br>356,137 → 2,137 (6°) | 128° / 99° / 133° |
| Üst platform | 195,137 → 255,137 (60°) | 275,137 → 335,137 (60°) | 255,137 → 275,137 (20°)<br>335,137 → 195,137 (220°) | 60° / 240° / 60° |
| Pres (toggle) | 140,137 → 250,137 (110°) | 262,137 → 347,137 (85°) | 250,137 → 262,137 (12°)<br>347,137 → 140,137 (153°) | 110° / 165° / 85° |
| Tahliye kaldırıcı | 126,137 → 180,137 (54°) | 250,137 → 305,137 (55°) | 180,137 → 250,137 (70°)<br>305,137 → 126,137 (181°) | 54° / 251° / 55° |
| Tahliye itici | 182,137 → 242,137 (60°) | 262,137 → 327,137 (65°) | 242,137 → 262,137 (20°)<br>327,137 → 182,137 (215°) | 60° / 235° / 65° |
| Parça ayırıcı (magazin) | 170,137 → 230,137 (60°) | 90,137 → 150,137 (60°) | 150,137 → 170,137 (20°)<br>230,137 → 90,137 (220°) | 60° / 240° / 60° |
| Burç itici | 200,137 → 260,137 (60°) | 125,137 → 185,137 (60°) | 185,137 → 200,137 (15°)<br>260,137 → 125,137 (225°) | 60° / 240° / 60° |

İndeks 120,137° değerinde biter. Bundan sonra başlayan ilk kam hareketi 125,137° (burç itici), turdaki son kam hareketi 356,137° değerinde biter (kavrayıcı). İndeks sürerken hareket eden kamlar: kaldırma (robot dikey), salınım (robot 90°), kavrayıcı, parça ayırıcı (magazin). Açıklık denetimi zamanlama raporunun konusudur.

## 4 · Basınç açısı, eğrilik ve alt kesme [analitik hesap]

| Kam | φ en büyük | θ | φ yükselme | φ dönüş | ρ hatve dışbükey | ρ hatve içbükey | ρ profil dışbükey | ρ profil içbükey | ρ hatve / makara r | Ofset hatası | Alt kesme |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kaldırma (robot dikey) | 26,0° | 305° | 24,7° | 26,0° | 34,4 | 100,0 | 22,4 | 112,0 | 2,87 | < 0,001 | yok |
| Salınım (robot 90°) | 19,9° | 257° | 18,1° | 19,9° | 47,2 | yok | 35,2 | yok | 3,94 | < 0,001 | yok |
| Kavrayıcı | 26,1° | 205° | 26,1° | 26,0° | 29,5 | 100,0 | 17,5 | 112,0 | 2,46 | < 0,001 | yok |
| Üst platform | 18,5° | 219° | 18,5° | 12,3° | 45,3 | yok | 33,3 | yok | 3,78 | < 0,001 | yok |
| Pres (toggle) | 18,3° | 316° | 14,7° | 18,3° | 53,7 | yok | 41,7 | yok | 4,48 | < 0,001 | yok |
| Tahliye kaldırıcı | 17,9° | 283° | 10,5° | 17,9° | 43,5 | yok | 31,5 | yok | 3,62 | < 0,001 | yok |
| Tahliye itici | 15,3° | 211° | 15,3° | 14,2° | 44,0 | yok | 32,0 | yok | 3,66 | < 0,001 | yok |
| Parça ayırıcı (magazin) | 17,5° | 121° | 17,5° | 17,5° | 42,3 | yok | 30,3 | yok | 3,53 | < 0,001 | yok |
| Burç itici | 21,1° | 160° | 14,7° | 21,1° | 41,9 | yok | 29,9 | yok | 3,49 | < 0,001 | yok |

- ρ değerleri mm. Dışbükeyde profil ρ = hatve ρ - 12, içbükeyde profil ρ = hatve ρ + 12. "yok": o kamda içbükey bölge yok.
- Basınç açısı iki yoldan bulundu: `mek.py` (normal vektörü) ve kapalı formül (kol ve merkez uzaklığından). En büyük fark 3,8e-8°.
- Eğrilik burada hatve eğrisinin analitik türevlerinden hesaplandı. `mek.py` sonlu farkla en çok 0,0002 mm farklı verir.
- Alt kesme iki yoldan denetlendi: (1) hatve ρ > 12 mm, (2) 7200 makara konumunun her birinden bütün profile en kısa uzaklık 12 mm kalıyor mu. Kalmıyorsa makara profili keser ve hareket bozulur. En büyük sapma 3,0e-14 mm.
- İçbükey bölge yalnız kaldırma ve kavrayıcı kamındadır. Taşlama taşı yarıçapı 112 mm'den küçük seçilmelidir.

![Basınç açısı](kam_basinc_acisi.png)

## 5 · Hareket kanunu ve seçilme nedeni [analitik hesap]

| Kam | Kanun | Neden |
|---|---|---|
| Kaldırma (robot dikey) | 3-4-5 polinom | 50 mm yolu turda dört kez, 52° içinde yapar; basınç açısı kritik kamlardan biri. 3-4-5, sikloidale göre daha düşük tepe ivme ve basınç açısı, modifiye sinüse göre daha düşük jerk verir. |
| Salınım (robot 90°) | modifiye sinüs | Dönen kütlesi en büyük olan hareket. Modifiye sinüsün hız ve hız x ivme katsayısı üç kanunun en küçüğüdür; atalet torku ve güç tepesi düşer. |
| Kavrayıcı | 3-4-5 polinom + sikloidal | Kaldırma payı, kaldırma kamıyla aynı kanun ve aynı açıda olmak zorundadır (3-4-5); yoksa çene yükselirken açılır. 8 mm açma ve kapama kısa (24° ve 29°) ve hafiftir, parçaya darbeyi azaltmak için en düşük jerkli sikloidal seçilir. |
| Üst platform | 3-4-5 polinom | Ağır platform (yaklaşık 2,5 kg, mühendislik tahmini) için tepe ivme sikloidalden düşük, jerk modifiye sinüsten düşük: dengeli seçim. |
| Pres (toggle) | 3-4-5 polinom | Kuvvet strok sonunda gelir. 3-4-5 uçta hızı ve ivmeyi sıfırlar, tepe ivmesi sikloidalden düşüktür. |
| Tahliye kaldırıcı | 3-4-5 polinom | Parçayı alttan taşır; tepe ivme sikloidalden düşük tutulur, uçlarda ivme sıfırdır. |
| Tahliye itici | sikloidal | Serbest duran parçayı iter. En düşük jerk (sikloidal) darbeyi azaltır; basınç açısı düşük olduğu için bedeli karşılanır. |
| Parça ayırıcı (magazin) | sikloidal | Serbest parçayı magazinden iter. En düşük jerk seçilir. İş strokunu yay yapar, kam geri çeker: sıkışmada kuvvet yay kuvvetiyle sınırlı kalır. |
| Burç itici | sikloidal | Hafif burcu iter. En düşük jerk seçilir. İş strokunu yay yapar, kam geri çeker: sıkışmada kuvvet yay kuvvetiyle sınırlı kalır. |

Boyutsuz tepe katsayıları (strok 1, süre 1):

| Kanun | hız Cv | ivme Ca | jerk Cj | hız x ivme |
|---|---|---|---|---|
| 3-4-5 polinom | 1,875 | 5,774 | 60,0 | 6,69 |
| sikloidal | 2,000 | 6,283 | 39,5 | 8,16 |
| modifiye sinüs | 1,760 | 5,528 | 69,5 | 5,46 |

Üç kanun aynı kamda denenirse (kalın: seçilen; kavrayıcı karışık kanun kullanır):

| Kam | 3-4-5 polinom: φ / ρ profil | modifiye sinüs: φ / ρ profil | sikloidal: φ / ρ profil |
|---|---|---|---|
| Kaldırma (robot dikey) | **26,0° / 22,4** | 24,8° / 23,7 | 27,2° / 20,7 |
| Salınım (robot 90°) | 20,7° / 33,7 | **19,9° / 35,2** | 21,7° / 31,7 |
| Kavrayıcı | 26,1° / 19,1 | 24,9° / 20,0 | 27,4° / 17,5 |
| Üst platform | **18,5° / 33,3** | 17,7° / 34,4 | 19,2° / 31,6 |
| Pres (toggle) | **18,3° / 41,7** | 17,6° / 43,5 | 19,1° / 39,7 |
| Tahliye kaldırıcı | **17,9° / 31,5** | 17,2° / 32,6 | 18,7° / 29,8 |
| Tahliye itici | 14,4° / 33,7 | 13,5° / 34,8 | **15,3° / 32,0** |
| Parça ayırıcı (magazin) | 16,4° / 32,1 | 15,5° / 33,2 | **17,5° / 30,3** |
| Burç itici | 20,3° / 31,6 | 19,5° / 32,8 | **21,1° / 29,9** |

Kanun değişimi basınç açısını en çok 2,4° oynatır; üçü de 30° altında kalır. Seçimi belirleyen basınç açısı değil, ivme ve jerk dengesidir. Üç kanunda da ivme süreklidir, jerk olay uçlarında sonlu basamak yapar.

## 6 · Yer değiştirme, hız, ivme, jerk [analitik hesap]

Takipçi kolu (salınımlı) ve çubuğu (öteleme), mutlak tepe değerler:

| Kam | Birim | Kol açısı / çubuk yolu | Hız (1/s) | İvme (1/s²) | Jerk (1/s³) |
|---|---|---|---|---|---|
| Kaldırma (robot dikey) | ° | 15,97 | 103,6 | 1 105 | 39 736 |
| Salınım (robot 90°) | ° | 15,48 | 72,1 | 599 | 19 939 |
| Kavrayıcı | ° | 18,53 | 103,6 | 1 105 | 42 707 |
| Üst platform | ° | 10,20 | 57,4 | 530 | 16 523 |
| Pres (toggle) | ° | 16,97 | 67,4 | 439 | 9 671 |
| Tahliye kaldırıcı | ° | 8,50 | 53,1 | 545 | 18 882 |
| Tahliye itici | mm | 10,46 | 62,8 | 592 | 11 150 |
| Parça ayırıcı (magazin) | mm | 12,14 | 72,8 | 686 | 12 939 |
| Burç itici | ° | 11,28 | 67,7 | 638 | 12 021 |

Öteleme çubuğunun yolu mm'dir ve `kam()` içindeki makara merkezi yolundan alınır: 55 x strok / üst kol = 10,460 mm (itici) ve 12,139 mm (ayırıcı). Hız ve ivme tepeleri bu yolun sayısal türevinden en çok %3,2e-4 farklıdır.

Makine çıkışları. Hız ve jerk mutlak tepe değerdir:

| Kam | Çıkış | Birim | Strok | Hız (1/s) | İvme en küçük … en büyük (1/s²) | Jerk (1/s³) |
|---|---|---|---|---|---|---|
| Kaldırma (robot dikey) | robot kolonu Z | mm | 50,00 | 325,6 | -3 459 … 3 459 | 123 625 |
| Salınım (robot 90°) | robot kolonu dönüşü | ° | 90,00 | 420,5 | -3 472 … 3 472 | 115 254 |
| Salınım (robot 90°) | kremayer | mm | 37,70 | 176,1 | -1 454 … 1 454 | 48 278 |
| Kavrayıcı | çene başına açılma | mm | 5,03 | 75,0 | -1 770 … 1 765 | 83 480 |
| Kavrayıcı | itme çubuğu (kolona göre) | mm | 8,06 | 120,0 | -2 831 … 2 824 | 133 568 |
| Üst platform | üst platform Z | mm | 32,00 | 180,2 | -1 663 … 1 663 | 51 703 |
| Pres (toggle) | koç ucu Z | mm | 35,00 | 173,6 | -1 633 … 1 133 | 43 012 |
| Tahliye kaldırıcı | kaldırıcı Z | mm | 39,50 | 247,1 | -2 534 … 2 534 | 87 617 |
| Tahliye itici | tahliye iticisi Y | mm | 62,00 | 372,6 | -3 509 … 3 509 | 66 673 |
| Parça ayırıcı (magazin) | magazin sürgüsü | mm | 65,00 | 390,8 | -3 680 … 3 680 | 70 114 |
| Burç itici | burç iticisi Y | mm | 45,00 | 270,4 | -2 547 … 2 547 | 48 421 |

- Salınımda parça merkezi (R 113,1 mm) için teğetsel ivme en çok 6,86 m/s², merkezcil ivme en çok 6,09 m/s². Tepeler aynı anda oluşmaz; yatay bileşke en çok 6,87 m/s².
- Kavrayıcı çubuğunun mutlak hareketi kaldırma ile açmanın toplamıdır. Tabloda kolona göre bağıl değer vardır.

Denetim: hız ve ivme zincir kuralıyla hesaplandı, `durum()` çıktısının sayısal türeviyle karşılaştırıldı (1200 konum, olay uçları hariç). Pres zinciri Chebyshev açılımıyla türevlendi, açılım hatası 7,4e-13 mm.

| Kam | Yer değiştirme farkı (mm) | Hız farkı (tepe %) | İvme farkı (tepe %) |
|---|---|---|---|
| Kaldırma (robot dikey) | 1,4e-14 | 1,9e-5 | 2,0e-5 |
| Salınım (robot 90°) | 7,1e-15 | 1,4e-5 | 2,8e-5 |
| Kavrayıcı | 8,9e-15 | 5,7e-5 | 5,7e-5 |
| Üst platform | 7,1e-15 | 1,5e-5 | 1,6e-5 |
| Pres (toggle) | 8,0e-13 | 1,3e-5 | 1,9e-5 |
| Tahliye kaldırıcı | 7,1e-15 | 1,8e-5 | 1,9e-5 |
| Tahliye itici | 1,4e-14 | 9,2e-6 | 9,2e-6 |
| Parça ayırıcı (magazin) | 1,4e-14 | 9,2e-6 | 9,3e-6 |
| Burç itici | 7,1e-15 | 9,2e-6 | 9,3e-6 |

## 7 · Cenevre [analitik hesap]

| Büyüklük | Değer | Nasıl |
|---|---|---|
| İndeks / bekleme açısı | 120° / 240° | 180° - 360°/6 |
| İndeks süresi / bekleme süresi | 0,667 s / 1,333 s | 30 dev/dk |
| İndeks aralığı | θ = 0,137° … 120,137° | ortak faz dahil |
| Tur sonu tabla açısı | 60,000° | cenevre() |
| En büyük açısal hız | 3,1416 rad/s = 180,0°/s (oran 1,000) | λ/(1-λ), α = 0 |
| En büyük açısal ivme | 13,320 rad/s² (oran 1,3496) | kapalı formül, α = ±22,90°, θ = 37,2° ve 83,0° |
| Giriş ve çıkıştaki ivme basamağı | 5,698 rad/s² (oran 0,5774) | tan(180°/6) |
| İçerideki en büyük açısal jerk | 186,0 rad/s³ (oran 6,00) | kapalı formül; giriş ve çıkışta kuramsal olarak sonsuz |
| İstasyonda (R100) en büyük hız / teğetsel ivme | 314 mm/s / 1 332 mm/s² | R x ω, R x ε |
| Sayısal türev farkı, hız oranı | 3,0e-8 | 2399 nokta, merkezi fark 0,01° |
| Sayısal türev farkı, ivme oranı | 6,1e-8 | aynı |
| mek.cenevre() türevleri ile fark | 0 / 0 | hız / ivme oranı |

Pim girişi, çıkışı ve kilit. Yarık, kilit ve hilal ölçüleri `kurulum/a00, a02, a03, a06b` betiklerindeki tasarım değerleridir, modelden ölçülmedi:

| Büyüklük | Değer | Not |
|---|---|---|
| Pim yarıçapı / çark R | 50,000 / 86,603 mm | C sin 30°, C cos 30° |
| Giriş ve çıkışta sürücü açısı | α = -60° ve +60° | merkez çizgisinden |
| Girişte pim hızı ile yarık ekseni arası | 0,0° | sürücü yarıçapı yarığa dik, giriş teğet |
| Pimin yarık boyunca hızı, giriş | 157,1 mm/s | R x ω, darbe bileşeni yok |
| Pim merkezinin en derin yeri / yarık dibi merkezi | 50,0 / 49,5 mm | dipte 0,55 mm boşluk |
| Makara-yarık boşluğu, bütün tur, en küçük | 0,050 mm | tek yanda; yarık 16,1, makara 16 |
| Kilit diski yarıçapı / çarktaki yay | 37,9 / 38,0 mm | radyal boşluk 0,1 |
| Kilit hilali yarı açısı (hilal payı 0,4 / 0,8 mm) | 59,33° / 59,94° | 60°'nin altında: pim girene kadar kilit yayı merkez çizgisinde |
| Kilit diski-çark boşluğu, bütün tur (hilal payı 0,4 mm) | -0,123 mm | en dar yer α = -4° |
| Kilit diski-çark boşluğu, bütün tur (hilal payı 0,8 mm) | 0,100 mm | en dar yer α = 109° |
| Aynı boşluk, yalnız tabla dönerken (0,8 mm) | 0,102 mm | alt sınır |
| Yarık ile kilit yayı arasında kalan et | 3,95 mm | çark çemberinde |
| Beklemede tablanın serbest oynaması | ±0,067° | R100'de ±0,12 mm; formül 0,1/(C sin 58,7°) = 0,067° |
| İndeks ortasında serbest oynama | ±0,057° | makara boşluğundan |
| Pim çıktıktan sonra geri yönde en büyük oynama | 0,72° (θ = 124,1°) | R100'de 1,25 mm; kilit yayı merkez çizgisinin tek yanında |
| Oynamanın ±0,10° üstünde olduğu aralık | geri yönde θ = 121° … 155°, ileri yönde θ = 325° … 359° | giriş ve çıkış simetrik |
| Robot parçayı yuvaya sokarken geri yönde oynama | 0,25° = 0,44 mm | θ = 133,1°, parça altı yuva ağzında (kolon Z = 10 mm) |
| Pres kamı başlarken geri yönde oynama | 0,17° = 0,29 mm | θ = 140,1° |

![Cenevre hareketi](kam_cenevre.png)

![Pim girişi ve çıkışı](kam_cenevre_giris.png)

![Tabla serbest oynaması](kam_cenevre_oynama.png)

## 8 · Bulgular

| No | Bulgu | Sonuç | Sınıf |
|---|---|---|---|
| B1 | Basınç açısı ve alt kesme | UYGUN. En küçük pay 3,9° ve ρ/r = 2,46. | analitik hesap |
| B2 | Kilit boşluğu 0,1 mm iken beklemede tabla ±0,067° oynayabilir | D6 sınırı ±0,10° içinde, sınırın %67'si kullanılmış. Radyal boşluk 0,149 mm'yi geçerse sınır aşılır. Pres ve pilot ucu ±0,12 mm kaçıklığı pahla karşılamalı. | analitik hesap |
| B3 | Pim çıktıktan sonra kilit tek yönlü tutar: geri yönde 0,72° (R100'de 1,25 mm) serbest oynama | ±0,10° ÜSTÜNDE, θ = 121° … 155°. Girişten önce simetriği vardır: ileri yönde, θ = 325° … 359°. Dış Cenevrenin bilinen davranışı. Kilit tek başına YETERSİZ: tabla miline sürtünmeli fren ya da bilyalı mandal, yarık ağzına ve yuva ağzına pah önerilir. CAD'de tabla eklemle sürüldüğü için bu oynama orada görünmez. | analitik hesap |
| B3a | Kilit hilali payı 0,4 mm olsaydı disk çarka 0,12 mm girerdi | 0,8 mm ile boşluk var (tablo). `kurulum/a03` hâlâ 0,4 yazıyor, düzeltme `a06b` ve `a06c` içinde; baştan kurulumda atlanmamalı. | analitik hesap |
| B4 | Cenevre girişinde ve çıkışında 5,70 rad/s² ivme basamağı | Dış Cenevrenin doğası; giderilmez. Boşluksuz kuramda hız sürekli, giriş teğet, vuruş yok. B2 ve B3'teki boşluklarla küçük bir vuruş beklenir. | analitik hesap |
| B5 | Açık çene, kaldırma sırasında 4,969 … 5,034 mm arasında oynar | İki kol aynı yayı farklı açılarda çizdiği için. ±0,10 mm içinde, çene boşken olur; çene kapalıyken sapma 0 mm. Strok bu yüzden tabloda 5,03 görünür, nominal 5,00. | analitik hesap |
| B6 | Magazin ve tahliye itici: kam doğrusal yolu, `durum()` kol açısını kanuna bağlar | İki tanım arasında en çok 0,026 ve 0,018 mm, 0,8 ve 0,6 mm/s fark var. ±0,10 mm içinde. CAD karşılaştırmasında görülebilir, hata sanılmamalı. | analitik hesap |
| B7 | İtilen serbest parça yavaşlamada iticiden ayrılabilir | Aşağıdaki tablo. Sürgüde cep ya da sabit dayama yoksa parça alma noktasını geçer. Tahliyede zararsız, magazin ve burçta dayama GEREKLİ. | mühendislik tahmini |

B7 için kurs aşımı [mühendislik tahmini]. Sürtünme katsayıları katalogdan doğrulanmadı, tipik değer:

| İtilen parça | İtici tepe ivmesi (analitik hesap) | kurs aşımı, μ = 0,10 (mm) | kurs aşımı, μ = 0,15 (mm) | kurs aşımı, μ = 0,20 (mm) |
|---|---|---|---|---|
| iş parçası (magazin) | 0,38 g | 48,1 | 23,5 | 12,0 |
| burç | 0,26 g | 17,5 | 6,5 | 1,8 |
| tahliye edilen parça | 0,36 g | 42,5 | 20,3 | 9,9 |

## 9 · Varsayımlar ve sınırlar

- Ana mil hızı sabit 30 dev/dk; motor kayması ve hız dalgalanması yok.
- Kollar, miller ve kamlar rijit. Mafsal ve rulman boşluğu yalnız Cenevrede, tasarım değeriyle hesaba katıldı.
- Makara kamdan hiç ayrılmaz. Yay kapama kuvveti ve makara-kam Hertz basıncı bu raporda yoktur, ayrı raporun konusudur.
- Öteleme takipçisinde kaçıklık sıfırdır (makara ekseni kam mili hizasında).
- Kanun gerekçeleri (bölüm 5) bu raporda yazıldı; `kinematik.py` yalnız seçimi içerir.
- Depo bilgi kartları kullanılmadı. 30° sınırı REQUEST bölüm 05'ten alındı.
- Kam katılarının CAD'deki yarıçapı ve temas boşluğu burada doğrulanmadı.

## 10 · Kam başına grafikler [analitik hesap]

### Kaldırma (robot dikey)

![Kaldırma (robot dikey)](kam_kaldirma.png)

### Salınım (robot 90°)

![Salınım (robot 90°)](kam_salinim.png)

### Kavrayıcı

![Kavrayıcı](kam_kavrayici.png)

### Üst platform

![Üst platform](kam_platen.png)

### Pres (toggle)

![Pres (toggle)](kam_pres.png)

### Tahliye kaldırıcı

![Tahliye kaldırıcı](kam_kaldirici.png)

### Tahliye itici

![Tahliye itici](kam_itici.png)

### Parça ayırıcı (magazin)

![Parça ayırıcı (magazin)](kam_magazin.png)

### Burç itici

![Burç itici](kam_burc.png)

## 11 · Dosyalar

- `hesap/kam_raporu.py`: bu raporu, grafikleri ve CSV'yi üretir.
- `raporlar/kam_tablosu.csv`: kam başına bir satır, ondalık ayırıcı nokta, UTF-8.

## Bağımsız denetim

"Önceki" sayılar düzeltilmeden önceki rapordan alındı. Yeni sayılar analitik hesaptır.

| Bulgu | Karar | Sonuç |
|---|---|---|
| Tahliye itici ve parça ayırıcı çubuğunda yol, hız, ivme ve jerk, üst kolun derece değeriyle yazılmış (bölüm 2, bölüm 6, CSV) | DOĞRU, düzeltildi. Üst kol açısı derece, çubuk yolu mm; eski değerler %4,3 ile %4,4 büyüktü. | İtici: 10,460 mm, 62,8 mm/s, 592 mm/s², 11 150 mm/s³ (önceki 10,913; 65,5; 617; 11 633). Ayırıcı: 12,139 mm, 72,8 mm/s, 686 mm/s², 12 939 mm/s³ (önceki 12,672; 76,0; 717; 13 507). Artık kam kaldırmasıyla aynı. |
| Pim çıktıktan sonraki en büyük tabla oynaması 0,5° ızgaradan okunduğu için düşük | DOĞRU, düzeltildi. Tepe iki ızgara noktası arasında aranıyor, grafik de yenilendi. | 0,72°, θ = 124,07°, R100'de 1,25 mm (önceki 0,71°, 124,1°, 1,24 mm). B3 sonucu değişmedi: kilit tek başına YETERSİZ. |

Kam profili, basınç açısı, eğrilik, alt kesme ve makine çıkışları bu düzeltmelerden etkilenmedi.
