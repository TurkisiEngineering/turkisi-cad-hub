# Altı istasyonlu burç montaj makinesi · r6

[← Yayının tüm projeleri](../README.md) · [SolidCraft modeli](opus56-mechanical-automation-r6.sc) · [Montaj STEP](opus56-mechanical-automation-r6.step) · [13 alt montaj](alt_montajlar/) · [Tasarım şartnamesi](DESIGN_SPEC.md) · [Canlı yayın](https://www.youtube.com/watch?v=BYmoY9qsriU)

![Makinenin bir çevrimi, muhafaza gizli: tabla 60° ilerleyip duruyor; robot, magazinler, pres ve tahliye aynı motordan çalışıyor](render/calisma.gif)

Tek motor, dokuz kam ve Cenevre mekanizmasıyla döner tablayı ve altı istasyonu eş zamanlı çalıştırıyor. Makine, 40 mm çaplı iş parçasını yükler, merkezler, burcu deliğe yerleştirip presler, burç yüksekliğini kontrol eder ve parçayı oluğa atar. Her çevrimde tabla 60° ilerler.

![Patlatılmış görünüş: muhafaza, istasyonlar, döner tabla, kam mili, tahrik ve gövde](render/patlatilmis.jpg)

**Bu sürümün kapsamı CAD, kinematik ve analitik hesaptır.** İki saniyelik çevrim ve dolu tablada dakikada 30 parça tasarım değeridir. Prototip, sonlu elemanlar analizi ve imalat resmi yok. Bilinen açık konular [eksikler listesinde](raporlar/EKSIKLER.md) ve [bakım notunda](raporlar/MONTAJ_BAKIM.md).

## Yakından bakın

| [Bütün makine](render/makine.jpg) | [İstasyonlar](render/istasyonlar.jpg) |
|---|---|
| ![Şeffaf muhafazasıyla tamamlanmış makine](render/makine.jpg) | ![Pres, döner tabla, robot, parça magazini ve oluk](render/istasyonlar.jpg) |
| [Motordan tablaya güç hattı](render/guc-hatti.jpg) | [Robot ve döner tabla](render/robot.jpg) |
| ![Motor, kayış, dişliler, dokuz kam ve Cenevre çarkı](render/guc-hatti.jpg) | ![Robot kolu parçayı birinci istasyona bırakıyor](render/robot.jpg) |

![Kapalı makine adım adım patlatılmış görünüşe açılıyor ve yeniden toplanıyor](render/patlatma.gif)

## Güç yolu

Motor ve redüktör → HTD8M kayış 36:72 → tork sınırlayıcılı ara mil → düz dişli 20:60 → **30 dev/dk ana mil** → dokuz kam ve 1:1 helis dişli → Cenevre sürücüsü.

| İstasyon | İş | Süren eleman |
|---|---|---|
| S1 | Robot parçayı yuvaya bırakır | Kaldırma, salınım ve kavrama kamları |
| S2 | Pilot parçayı merkezler, yaylı halka parçayı yuvaya bastırır | Üst platform kamı |
| S3 | Burç magazinden iner ve kılavuzuyla deliğe oturur | Burç itici ve üst platform kamları |
| S4 | Mafsallı (toggle) pres burcu basar: 1500 N, 35 mm strok | Pres kamı |
| S5 | Yaylı prob burcun yüksekliğini ölçer, ibre sonucu gösterir | Üst platform kamı |
| S6 | Kaldırıcı ve bıçak parçayı oluğa sürer | Kaldırıcı ve itici kamları |

Parça magazinini dokuzuncu kam sürer ve her turda bir parça ayırır.

## r1'den r6'ya ne değişti?

Yayında paylaşılan ilk sürüm (r1) 28 ölçünün hepsinden geçmişti. İkinci revizyonda da (r2) 28 ölçü tolerans içinde kaldı. [Bağımsız tasarım incelemesi](REVIEW_R1.md) yine de onay vermedi, çünkü beş istasyon işlevi eksikti: merkezleme pilotu parçaya basmıyor, burç deliğe kılavuzlanmıyor, prob eksik burcu ayırt etmiyordu. Robot parçayı bırakırken tabla tam kilitli değildi ve seçilen bronz burca 1500 N yetmiyordu.

Şartname 48 ölçüye çıktı, burcun malzemesi POM-C (asetal plastik) oldu ve model altıncı revizyonda (r6) [onaylandı](REVIEW_R2.md). CAD dosyasındaki malzeme kaydı ve görseller burcu hâlâ bronz gösteriyor. Son incelemede dört küçük bulgu çıktı: biri parça listesinde giderildi, üçü açık (E14, E15, E16). Değişiklikler [bulgulara göre](raporlar/YAPILAN_DEGISIKLIKLER.md) ve [model günlüğünde sırasıyla](MODEL_LOG.md) yazılı. r1 dosyaları [git geçmişinde](https://github.com/TurkisiEngineering/turkisi-cad-hub/tree/cea94ee/yayinlar/2026-12-22-opus-56-cad/otomasyon) duruyor.

## Ölçülen ve hesaplanan

| Büyüklük | Değer | Dayanak |
|---|---|---|
| Zarf | 630 × 580 × 690 mm | CAD ölçümü |
| Kütle, iş parçaları hariç | 192,2 kg | CAD, atanan malzemelerle |
| Gövde | 711. Başlangıç konumunda (ana mil açısı θ = 0°) 683'ü görünür, 28'i gizli gösterim kopyasıdır | CAD ölçümü |
| Şartname satırları | 48 / 48, iki bağımsız ölçümde | [r6 ölçüm raporu](VERIFY_R6.md), [r6'nın tasarım incelemesi, 2. tur](REVIEW_R2.md) |
| Çakışma taraması | İlk tur 2° adımla 180 konum, sonraki beş turda 75 kritik konum; 2 mm³ üstünde izinsiz çakışma yok, ara konumlar taranmadı | [CAD ölçümü](raporlar/CAKISMA_RAPORU.md) |
| Parça çapı 40 → 45 → 40 mm | Model hatasız kuruldu, 45 mm ile bir tur tarandı | [CAD ölçümü](raporlar/PARAMETRE_TESTI.md) |
| En büyük basınç açısı | 26,1° | [Analitik](raporlar/KAM_RAPORU.md) |
| Tepe ana mil torku | 61 N·m | [Analitik](raporlar/GUNCEL_HESAP.md) |
| Motor | 0,25 kW | Tahmin, katalogdan doğrulanmadı |

45 mm taramasında 2 mm³ eşiğini aşan iki kayıt çarpışma değil, oturma temasıdır: parça magazin yatağında ve yuvada yüzeye yaklaşık 0,002 mm giriyor.

## Hareketi inceleyin

Bu GIF'ler doğrudan SolidCraft montajından alındı:

[Bütün makine](gorseller/genel.gif) · [Altı çevrim](gorseller/alti_cevrim.gif) · [Şeffaf görünüş](gorseller/seffaf.gif) · [Üstten](gorseller/ustten.gif) · [Cenevre](gorseller/cenevre.gif) · [Kam mili](gorseller/kam.gif) · [Robot](gorseller/robot.gif) · [Kavrayıcı](gorseller/kavrayici.gif) · [Magazin](gorseller/magazin.gif) · [Pres](gorseller/pres.gif) · [Tahliye](gorseller/tahliye.gif)

SolidCraft 0.59.0'da `Tum_makine` hareket etüdünü oynatın. Sürülen tek eklem, ana mili döndüren `J_ana`'dır. Çözücü büyük açı değişimlerinde farklı bir konuma geçebildiği için en çok 24° adımlarla ilerleyin. İş parçalarının el değiştirmesi, ana mil açısına göre [kopyaların görünürlüğü](araclar/gorunum.py) değiştirilerek gösterilir. Etüt tek başına oynatılırsa kopyalar son görünürlük durumunda kalır. Yaylar sabit boydadır. Tabla, Cenevre yasasını taşıyan bir eklemle döner; pim teması çözülmez, çakışma taramasıyla denetlendi.

## Dosyalar

| İnceleme | Dosyalar |
|---|---|
| Model | [SolidCraft kaynağı](opus56-mechanical-automation-r6.sc) · [STEP, AP242](opus56-mechanical-automation-r6.step) · [Aktarım kontrolü](EXCHANGE_R6.md) · [13 alt montaj](alt_montajlar/) |
| Görünüşler | [Kesitler ve standart görünüşler](VIEWS.md) |
| Parçalar | [Malzeme listesi](raporlar/PARCA_LISTESI.md) · [CSV](raporlar/PARCA_LISTESI.csv) · [Parametreler](raporlar/PARAMETRELER.md) · [Montaj ve bakım](raporlar/MONTAJ_BAKIM.md) |
| Hareket | [Kinematik](raporlar/KINEMATIK_TABLO.md) · [Zamanlama](raporlar/ZAMANLAMA.md) · [Diyagram](raporlar/zaman_diyagrami.png) · [Kam profilleri](raporlar/KAM_RAPORU.md) |
| Hesaplar | [Geçerli sayılar](raporlar/GUNCEL_HESAP.md) · [Yöntem](raporlar/KUVVET_GUC.md) · [Magazin sıkışması](raporlar/MAGAZIN_SIKISMA.md) · [Python dosyaları](hesap/) |
| Denetim | [Ölçüm raporu](VERIFY_R6.md) · [Ham ölçümler](measured-r6.json) · [1. inceleme, r2](REVIEW_R1.md) ve [iki cümlesi düzeltilmiş son metni](raporlar/r2/REVIEW_R1_inceleyicinin_son_hali.md) · [2. inceleme, r6](REVIEW_R2.md) · [Çıktı kontrolü](OUTPUT_REVIEW_R6.md) · [Öz değerlendirme](raporlar/PUANLAMA.md) |

STEP geometriyi ve montaj ağacını taşır, hareketi ve parametreleri taşımaz. Dosya SolidCraft'ta yeniden açılıp karşılaştırıldı, başka bir CAD programında denenmedi. Belgelerde adı geçen özgün istek metni (`REQUEST.md`), ara revizyonlar, kurulum ve ölçüm betikleri ile iş akışı kayıtları bu klasörde yok. Şartnamenin kaynak sütunundaki numaralar istek metninin bölümleridir. Hesap betikleri rapor dosyalarının üzerine yazabildiği için bir kopyada çalıştırın.

`render/` klasöründeki görseller r6 geometrisinden Blender Cycles ile üretildi. `calisma.gif` içindeki konumlar CAD montajından 3° aralıklarla okundu, aradakiler hesaplandı. Görüntü bir çevrimi 4,5 saniyede gösterir, yani 2 saniyelik tasarım çevriminden yavaştır. Düşen burç tek ara konumla gösterilir. Patlatılmış görüntülerde parçaların ayrılma mesafesi sunum için seçildi. Güç hattı görselinde gövde, istasyonlar, iş parçaları, kam kollarının mil ve ayaklarıyla tamamı ve yaylar gizlendi. Işık ve yüzey görünümü sunum içindir, ölçü kanıtı değildir.

Aynı proje, onu tasarlayan ajanların deposunda [örnek çalışma olarak](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/main/examples/opus56-mechanical-automation) anlatılıyor.
