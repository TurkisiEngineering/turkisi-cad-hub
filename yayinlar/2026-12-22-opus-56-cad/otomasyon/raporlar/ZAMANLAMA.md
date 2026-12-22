# ZAMANLAMA · opus56-mechanical-automation

> **Not:** Bu rapor ilk tasarım turunda yazıldı. Zamanlama değerleri geçerlidir. Çakışma sonuçları için `CAKISMA_RAPORU.md`, model değişiklikleri için `YAPILAN_DEGISIKLIKLER.md` esastır. "Kilitli" ifadesi ideal kilittir; gerçek oynama `GUNCEL_HESAP.md` 7. bölümdedir. Parça dayaması `Magazin_yatagi` üzerinde modellendi, kurs aşımı denenmedi. **r3 ile değişenler:** S5 probu burada varsayılan ölçüye getirildi: üstte 430, alt konumda serbest 398. S2'ye yaylı bastırma halkası eklendi. S3'te zımba burcu taşımaz; burç θ = 185–199° arasında parçaya düşer, zımba yalnız oturmasını sağlar. Zımba burnu 445,0, yeni burcun üstü 443,0 mm: n satırındaki boşluk 2,00 mm'dir. Zımba–itici aralığı (e2) en az 2,43 mm ölçüldü (r2, 28 konum).

Kaynak: `hesap/zamanlama.py` (girdi yalnız ana mil açısı θ, kinematik kaynağı `hesap/kinematik.py`). Örnekleme 0,01° ve bütün olay sınırları; en küçük değerler iki ondalığa yuvarlanmıştır.

Etiketsiz bütün sayılar **analitik hesap** sınıfındadır. Tahmin ve varsayımlar ayrıca işaretlidir. Bu raporda **CAD ölçümü yoktur**; CAD taraması ayrıca yapılmalıdır.

## 1 · Sonuç

21 denetim: 20 UYGUN, 1 SINIRDA (n), 0 YETERSİZ. Tek tek denetlenen çiftlerde zaman çakışması bulunmadı.

5 mm altındaki bütün boşluklar, dardan genişe:

- e2: burç itici ile zımba (y-z düzlemi), 1,67 mm [analitik hesap]
- n: zımba altı ile sürülen yeni burç üstü, 2,00 mm [mühendislik tahmini]
- e1: burç itici ile zımba yanı (e2 ile aynı çift, yalnız y), 2,03 mm [analitik hesap]
- d: kaldırıcı ile yuva altı, 3,00 mm [analitik hesap]
- f1: tahliyede parça altı ile yuva üstü, 3,50 mm [analitik hesap]

Planda ayrıca itilmiş parça ile tabla diskinin kenarı arasında 1,79 mm vardır (m); kaldırıcı üstteyken parça diskten 18,5 mm yüksektedir.

**Tasarım koşulu:** alma noktasında parçayı tutan ayrı bir yuva ya da sabit dayama şarttır. Sürgü parçayı bırakıp geri döner; parça θ = 170,1° ile 356,1° arasında (1033 ms) sürgüsüz bekler.

![Zaman diyagramı](zaman_diyagrami.png)

## 2 · Karşılıklı engelleme denetimi

| no | denetim | en küçük boşluk | θ | ölçüt (en az) | sonuç | sınıf |
|---|---|---|---|---|---|---|
| a1 | Taşınan parça altı ile yuva üstü (Z=390), parça tabla üstündeyken (ölçüt D21: en az 20 mm) | 22,12 mm | 120,1° | 20,0 mm | UYGUN | analitik hesap |
| a2 | Taşınan parça ile dolu yuvalardaki parçalar, planda en yakın kenar boşluğu (o anda düşeyde de 30,0 mm yukarıda) | 48,94 mm | 84,9° | 2,0 mm | UYGUN | analitik hesap |
| b1 | S3 zımba altı ile S3'ten ayrılan ön geçmiş burç üstü (415) | 32,00 mm | 0,1° | 2,0 mm | UYGUN | analitik hesap |
| b2 | S2 pilot altı ile parça üstü (400) | 25,00 mm | 0,1° | 2,0 mm | UYGUN | analitik hesap |
| b3 | S2 pilot altı ile burç üstü (415), en kötü durum: burçlu parça S2'den geçerse | 10,00 mm | 0,1° | 2,0 mm | UYGUN | analitik hesap |
| b4 | S5 prob ucu (varsayım 430) ile preslenmiş parça üstü (400) | 30,00 mm | 0,1° | 2,0 mm | UYGUN | mühendislik tahmini |
| b5 | S5 prob ucu (varsayım 430) ile burç üstü (415), en kötü durum: pres basmamışsa | 15,00 mm | 0,1° | 2,0 mm | UYGUN | mühendislik tahmini |
| c | Pres koç ucu ile S4'e gelen burç üstü (415) | 20,00 mm | 0,1° | 2,0 mm | UYGUN | analitik hesap |
| d | Kaldırıcı üstü ile yuva altı (Z=357) | 3,00 mm | 0,1° | 2,0 mm | UYGUN | analitik hesap |
| e1 | Burç itici ön yüzü ile zımba yanı (y), yükseklikler örtüşürken | 2,03 mm | 211,3° | 0,5 mm | UYGUN | analitik hesap |
| e2 | Burç itici ile zımba arası en kısa mesafe (y-z düzlemi), bütün tur | 1,67 mm | 209,8° | 0,5 mm | UYGUN | analitik hesap |
| n | Üst konumdaki S3 zımba altı (447) ile altına sürülen yeni burcun üstü (445, varsayım), düşey (ölçüte göre pay 0,00 mm) | 2,00 mm | 157,0° | 2,0 mm | SINIRDA | mühendislik tahmini |
| f1 | İtici ileri giderken parça altı ile yuva üstü (Z=390) | 3,50 mm | 182,1° | 2,0 mm | UYGUN | analitik hesap |
| g | Dönüş kamı çalışırken en düşük robot yüksekliği (strok) (ölçüt varsayım: 20 mm parça boyu + 10 mm pay) | 43,79 mm | 40,1° | 30,0 mm | UYGUN | analitik hesap |
| h1 | Sürgü geri konumdan ayrıkken (sürme, bekleme, geri çekilme) robotun alma noktasına yatay uzaklığı (merkezden) (ölçüt: iki parça yarıçapı 40 mm + çene açılması 5 mm) | 142,40 mm | 90,1° | 45,0 mm | UYGUN | analitik hesap |
| h2 | Boş dönen çene altı ile alma noktasında bekleyen parçanın üstü (400) (varsayım: çene altı, tuttuğu parçanın altından aşağı inmez) | 28,58 mm | 282,1° | 2,0 mm | UYGUN | mühendislik tahmini |
| i | Burç itici altı (Z=425) ile S3'ten ayrılan burç üstü (415) | 10,00 mm | 0,1° | 2,0 mm | UYGUN | analitik hesap |
| j | Tahliye edilen parça ile robotun kavrama bölgesi (iki Ø40 daire arası, plan) (çene ve kol genişliği dahil değil) | 60,00 mm | 182,1° | 10,0 mm | UYGUN | analitik hesap |
| m | Çıkışa itilmiş parça ile tablada dönen parçalar (dış yarıçap 120), plan (tabla diski kenarına (R135) planda yalnız 1,79 mm; kaldırıcı üstteyken parça altı disk üstünden 18,5 mm yukarıda) | 16,79 mm | 242,1° | 5,0 mm | UYGUN | analitik hesap |
| k | Robot parçadan sıyrılırken çene başına açıklık | 5,00 mm | 175,1° | 2,0 mm | UYGUN | analitik hesap |
| l | Sürgünün geride bekleme süresi eksi 20 mm serbest düşme süresi (bekleme 220° = 1222,2 ms, düşme 63,9 ms, sürtünmesiz) | 1158,37 ms | 230,1° | 20,0 ms | UYGUN | mühendislik tahmini |

Ölçütler D21 dışında şartnameden gelmez, bu raporun kabulüdür (mühendislik tahmini). SINIRDA: ölçüt sağlanıyor ama pay 0,10 mm genel toleranstan küçük.

İşaret kuralı (tablo, diyagram, CSV): ΔY ve ΔZ dünya eksenindedir. Magazin sürgüsü +Y yönünde, burç itici ve tahliye itici −Y yönünde ileri gider.

Notlar:

- **a:** Parça tabla diskinin üstüne θ = 74,2° açısında girer, o anda strok 50 mm. İniş indeks bitmeden 22° önce başlar; indeks bittiğinde strok 32,12 mm. Parça altı yuva ağzına (Z=390) θ = 133,1° açısında iner, tabla 13,0° (72 ms) önce durmuştur.
- **e:** İtici en ilerideyken zımbaya yan boşluk yalnız 0,25 mm, fakat o anda zımba ucu iticinin en az 3,83 mm üstünde. Yükseklikler θ = 211,3° ile 319,0° arasında örtüşür. Zımba burca (üst yüz 445, varsayım) θ = 207,5° açısında değer; itici o ana kadar 0,53 mm çekilmiştir.
- **f:** İtici ileri hareketinin tamamında kaldırıcı üst konumdadır (Z=393,5), kaldırıcı 2° önce durmuştur. İticinin dönüşü ise parça kalkmışken değil, kaldırıcı inerken olur (kaldırıcı Z 390,6 → 354,0). O sırada istasyonda parça olmadığı için bu engelleme değildir; itici tabanının Z=393,5 üstünde kalması koşuldur. İtici tabla dönmeden 33° önce geridedir.
- **n:** Yeni burcun ön kenarı zımbanın altına θ = 157,0° açısında girer; platform 195,1° açısına kadar üst konumda durur. Boşluk bu sürede sabit 2,00 mm, ölçüte göre pay sıfırdır: 0,1 mm yükseklik hatası ölçütü bozar. Öneri (uygulanmadı): burç magazini tabanını ve iticiyi 1 mm indirmek. O zaman bu boşluk 3,00 mm, i maddesindeki boşluk 9,00 mm olur.
- **g:** Dönüş kamı en erken strok 43,79 mm iken başlar. Dönüş 0,1° değerini aştığında yükseklik en az 46,77 mm (θ = 43,3°).
- **h:** Sürgü θ = 90,1° ile 150,1° arasında +Y yönünde 65,00 mm gidip parçayı alma noktasına sürer, 170,1° açısına kadar ileride bekler, 230,1° açısında tam geri döner. Robot alma noktasında aşağıda ya da düşey hareketliyken (274,1° ile sonraki turda 54,1°) sürgü tam geridedir (ΔY en çok 0,00 mm), parçayı tutmaz. Aradaki pay 36,0° (54,1 → 90,1) ve 44,0° (230,1 → 274,1). Sürgü geri konumdan ayrıkken robot en yakın 142,40 mm uzakta, strok 50,0 mm.
- **Yön kontrolü:** kam sentezinde magazin makarası dünya y = 20,00 → 32,14 mm, tahliye makarası 32,00 → 21,54 mm gider. Makara ve üst uç pivotun (z=95) aynı tarafında olduğu için üst uçlar 65,0 ve -62,0 mm gider. Alma noktası y = -113,14; magazin ekseni y = -178,14 olur. Betik bu işareti her çalışmada sınar.
- **l:** Sürgü ön yüzü parçaya arkadan değerek iter kabul edilirse ve magazin ekseni alma noktasına tam 65,00 mm ise, sürgü tam gerideyken ön yüzü düşen parçanın arka kenarıyla aynı hizadadır (boşluk 0). Magazin ekseni biraz yakın konmalıdır; örneğin 63 mm için boşluk 2 mm (mühendislik tahmini).
- **k:** Kavrayıcı açıkken iki kamın farkı tam sabit değildir; çene açıklığı 4,97 ile 5,03 mm arasında oynar (tolerans ±0,10 mm içinde). Kapalıyken fark sıfırdır.
- Tabla dönerken hareket eden mekanizmalar: robot dikey, robot dönüş, magazin sürgüsü. Pres, platform, burç itici, kaldırıcı ve tahliye itici bu aralıkta tam durur.

## 3 · Başlangıç fazı ve çalışma aralığı

Bütün açılara ortak 0,137° faz dahildir. Etkin aralık: hareketin uç konumdan 0,1 mm (dönüşte 0,1°) ayrıldığı ve son 0,1 değerine girdiği açılar.

| mekanizma | hareket | başlangıç | bitiş | açı | süre | strok | hareket kanunu | etkin aralık |
|---|---|---|---|---|---|---|---|---|
| Cenevre tablası | indeks | 0,1° | 120,1° | 120° | 667 ms | 60,00 ° | Cenevre (6 yarık) | |
| Tabla kilidi | kilitli | 120,1° | 360,1° | 240° | 1333 ms | | | |
| Robot dikey | parçayla kalkış | 2,1° | 54,1° | 52° | 289 ms | 50,00 mm | 3-4-5 polinom | 5,3° – 51,0° |
| Robot dikey | yuvaya iniş | 98,1° | 150,1° | 52° | 289 ms | 50,00 mm | 3-4-5 polinom | 101,3° – 147,0° |
| Robot dikey | boş kalkış | 176,1° | 228,1° | 52° | 289 ms | 50,00 mm | 3-4-5 polinom | 179,3° – 225,0° |
| Robot dikey | alma noktasına iniş | 274,1° | 326,1° | 52° | 289 ms | 50,00 mm | 3-4-5 polinom | 277,3° – 323,0° |
| Robot dönüş | alma → bırakma | 40,1° | 108,1° | 68° | 378 ms | 90,00 ° | modifiye sinüs | 43,3° – 105,0° |
| Robot dönüş | bırakma → alma | 214,1° | 282,1° | 68° | 378 ms | 90,00 ° | modifiye sinüs | 217,3° – 279,0° |
| Kavrayıcı (çene başına) | açılma | 151,1° | 175,1° | 24° | 133 ms | 5,00 mm | sikloidal | 154,7° – 171,6° |
| Kavrayıcı (çene başına) | kapanma | 327,1° | 356,1° | 29° | 161 ms | 5,00 mm | sikloidal | 331,4° – 351,9° |
| Magazin ayırıcı sürgü | parça sürme (ileri, +Y) | 90,1° | 150,1° | 60° | 333 ms | 65,00 mm | sikloidal | 93,8° – 146,4° |
| Magazin ayırıcı sürgü | geri çekilme (−Y) | 170,1° | 230,1° | 60° | 333 ms | 65,00 mm | sikloidal | 173,8° – 226,4° |
| Burç itici | ileri (−Y) | 125,1° | 185,1° | 60° | 333 ms | 45,00 mm | sikloidal | 129,3° – 180,9° |
| Burç itici | geri (+Y) | 200,1° | 260,1° | 60° | 333 ms | 45,00 mm | sikloidal | 204,3° – 255,9° |
| Üst platform (S2, S3, S5) | iniş | 195,1° | 255,1° | 60° | 333 ms | 32,00 mm | 3-4-5 polinom | 199,4° – 250,9° |
| Üst platform (S2, S3, S5) | kalkış | 275,1° | 335,1° | 60° | 333 ms | 32,00 mm | 3-4-5 polinom | 279,4° – 330,9° |
| Pres koçu | iniş | 140,1° | 250,1° | 110° | 611 ms | 35,00 mm | 3-4-5 polinom | 145,9° – 234,6° |
| Pres koçu | kalkış | 262,1° | 347,1° | 85° | 472 ms | 35,00 mm | 3-4-5 polinom | 274,1° – 342,7° |
| Tahliye kaldırıcı | kalkış | 126,1° | 180,1° | 54° | 300 ms | 39,50 mm | 3-4-5 polinom | 129,7° – 176,6° |
| Tahliye kaldırıcı | iniş | 250,1° | 305,1° | 55° | 306 ms | 39,50 mm | 3-4-5 polinom | 253,7° – 301,5° |
| Tahliye itici | ileri (−Y) | 182,1° | 242,1° | 60° | 333 ms | 62,00 mm | sikloidal | 185,9° – 238,4° |
| Tahliye itici | geri (+Y) | 262,1° | 327,1° | 65° | 361 ms | 62,00 mm | sikloidal | 266,2° – 323,1° |

İşlem anları (konum eğrisinin ilgili Z değerini geçtiği θ):

| olay | giriş | çıkış |
|---|---|---|
| S2 pilot parça üstünün (400) altında | 234,8° | 295,5° |
| S3 zımba burç üstünün (445, varsayım) altında | 207,5° | 322,8° |
| S4 koç ucu ön geçmiş burç üstünün (415) altında | 185,5° | 312,1° |
| S5 prob ucu parça üstünün (400) altında (varsayım) | 242,8° | 287,5° |
| S6 kaldırıcı yuva altının (357) üstünde | 138,1° | 292,9° |
| S6 kaldırıcı parçaya değer (380) / parça yuvadan çıkar (390) | 157,8° / 167,4° | |

## 4 · Sıra payları

| önce | sonra | nominal pay | süre | 0,1 eşiğiyle etkin pay |
|---|---|---|---|---|
| Tabla durur | burç itici ileri başlar | 5,0° | 27,8 ms | 9,2° |
| Tabla durur | tahliye kaldırıcı kalkar | 6,0° | 33,3 ms | 9,5° |
| Tabla durur | pres koçu inmeye başlar | 20,0° | 111,1 ms | 25,8° |
| Tabla durur | platform inmeye başlar | 75,0° | 416,7 ms | 79,2° |
| Robot dikey: yuvaya iniş biter | Kavrayıcı (çene başına): açılma başlar | 1,0° | 5,6 ms | 7,7° |
| Kavrayıcı (çene başına): açılma biter | Robot dikey: boş kalkış başlar | 1,0° | 5,6 ms | 7,7° |
| Tahliye kaldırıcı: kalkış biter | Tahliye itici: ileri (−Y) başlar | 2,0° | 11,1 ms | 9,3° |
| Tahliye itici: ileri (−Y) biter | Tahliye kaldırıcı: iniş başlar | 8,0° | 44,4 ms | 15,4° |
| Burç itici: ileri (−Y) biter | Üst platform (S2, S3, S5): iniş başlar | 10,0° | 55,6 ms | 18,4° |
| Magazin ayırıcı sürgü: geri çekilme (−Y) biter | Robot dikey: alma noktasına iniş başlar | 44,0° | 244,4 ms | 50,9° |
| Robot dikey: alma noktasına iniş biter | Kavrayıcı (çene başına): kapanma başlar | 1,0° | 5,6 ms | 8,4° |
| Kavrayıcı (çene başına): kapanma biter | Robot dikey: parçayla kalkış başlar (sonraki tur) | 6,0° | 33,3 ms | 13,4° |
| Robot dikey: parçayla kalkış biter | Magazin ayırıcı sürgü: parça sürme (ileri, +Y) başlar | 36,0° | 200,0 ms | 42,9° |
| Pres koçu: kalkış biter | Tabla dönmeye başlar (sonraki tur) | 13,0° | 72,2 ms | 17,5° |
| Üst platform (S2, S3, S5): kalkış biter | Tabla dönmeye başlar (sonraki tur) | 25,0° | 138,9 ms | 29,2° |
| Tahliye itici: geri (+Y) biter | Tabla dönmeye başlar (sonraki tur) | 33,0° | 183,3 ms | 37,1° |
| Tahliye kaldırıcı: iniş biter | Tabla dönmeye başlar (sonraki tur) | 55,0° | 305,6 ms | 58,6° |

En dar üç pay kavrayıcıdadır: iniş sonu ile çene hareketi ve açılma sonu ile kalkış arasında nominal yalnız 1,0° (5,6 ms) var. Hareket kanunları uçlarda çok yavaş olduğu için etkin pay daha büyüktür; yine de mafsal ve kremayer boşluğu bu payı yer. Boşluk ölçülürse bu üç geçiş ilk bakılacak yerdir.

## 5 · Varsayımlar

- Yükseklikler görev verisinden: yuva üstü 390, parça 380..400, ön geçmiş burç üstü 415, yuva altı 357, zımba 447, pilot 425, koç ucu 435, kaldırıcı 354. Bilezik Ø54, tabla Ø270 `kurulum/a02_cenevre.py` dosyasından okundu.
- S5 prob ucu için ölçü verilmedi: üst konum 430, alt konumda serbest uç 398 (2 mm yay sıkışması) kabul edildi (mühendislik tahmini). Pres basmamışsa burç üstü 415 olur, prob yayı en az 17 mm sıkışabilmelidir.
- Burç itici ön yüzü düz kabul edildi. Burç itilirken Z=425..445 arasında varsayıldı. Burcun 425'ten parça deliğine (400) kadar kılavuzlanması gerekir, bu hesapta kılavuz yok.
- Çene, robot kolu, platform kolları ve tahliye oluğu hacimleri bu hesaba girmez; yalnız verilen uç yükseklikleri ve Ø40 parça dairesi denetlendi.
- Cenevre kilidi ideal: indeks dışında tabla sapması sıfır. Boşluk, esneme, kayış ve dişli boşluğu yok; ana mil hızı sabit 30 dev/dk.
- Magazin düşme süresi sürtünmesiz serbest düşme ile hesaplandı (mühendislik tahmini).
- Magazin ekseni için konum verilmedi; alma noktasından bir sürgü stroku (65 mm) geride kabul edildi.

## 6 · Doğrulanmayanlar

- Katılar arası gerçek boşluk (en çok 2° adımlı çakışma taraması, R13) yapılmadı.
- Çene ucu ile yuva bileziği (Z=390), robot kolu ile platform kolları, itici tabanı ile kaldırıcı arası denetlenmedi: ölçüleri henüz yok.
- Alma noktasındaki dayama bu rapordan sonra `Magazin_yatagi` üzerinde modellendi. Serbest parçanın kurs aşımı tahmini `KAM_RAPORU.md` B7 maddesindedir.
- Parça tahliye sırasında kaldırıcıdan oluğa geçerken desteksiz kalma ihtimali hesaplanmadı.

`durum_tablosu.csv`: 0..360° için 1° adımla bütün durumlar (virgül ayraçlı, ondalık nokta, UTF-8). `_dY_mm` sütunları dünya Y yer değiştirmesidir.

## 7 · Bağımsız denetim

| no | bulgu | karar | sonuç |
|---|---|---|---|
| 1 | Magazin sürgüsünün yönü ters yorumlanmış (kritik) | Doğru | 90,1–150,1° parça sürme (+Y), 170,1–230,1° geri çekilme olarak düzeltildi: h, l, bölüm 3 ve 4, diyagram, CSV sütunu (`magazin_surgu_dY_mm`). Alma noktasında yuva ya da dayama tasarım koşulu yazıldı. Çakışma yok sonucu değişmedi. |
| 2 | Düşme süresi yanlış bekleme penceresiyle hesaplanmış (orta) | Doğru | Pencere 220° = 1222,2 ms, pay 1158,4 ms (eski 47,3 ms geçersiz). |
| 3 | Yeni burcun zımba altına sürülmesi denetlenmemiş (orta) | Doğru | n maddesi eklendi: 2,00 mm, SINIRDA, ölçüte göre pay sıfır. En dar boşluk listesi artık denetim tablosundan üretiliyor. |
| 4 | En küçük değerler 0,1° örnek noktasında alınmış (küçük) | Doğru | 0,01° adım ve olay sınırları: a1 22,12, g 43,79, h1 142,40, e1 2,03, e2 1,67 mm. Kararlar değişmedi. |
| 5 | Tahliye iticinin işareti diyagram ile CSV'de farklı (küçük) | Doğru | Her yerde dünya ΔY kullanılıyor (ileri = −Y); işaret kuralı bölüm 2'de, sütun adları `_dY_mm`. |

Bu tablo düzeltmeyi yapanın kaydıdır, yeni bir onay değildir; düzeltilmiş rapor yeniden denetlenmelidir.
