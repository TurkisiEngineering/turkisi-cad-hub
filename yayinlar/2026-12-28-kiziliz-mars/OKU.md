# KIZILİZ R2.1 • Türkişi Engineering

**Başlamak için KIZILIZ.html dosyasını açın.** Klasör yapısını koruyun. ZIP kullanıyorsanız önce tamamını çıkartın. Çalışma ekranı, raporlar, WebGL inceleyici ve videolar ağ bağlantısı olmadan çalışır. Dış araştırma kaynakları için internet gerekir.

| Çıktı | Dosya |
|---|---|
| Bağımsız SolidCraft montajları | [Yedi belge, kesitler ve videolar](MONTAJ.html) · [Ölçüm kaydı](kontrol/native.json) |
| Görsel günlük | [60 görev ve 12 görsel](IZLE.html) · [Durum panosu](CANLI.html) |
| Görev filmi | [film/KIZILIZ.mp4](film/KIZILIZ.mp4) |
| Çalışma prensipleri ve patlatma | [Mekanizmalar](film/Mekanizmalar.mp4) · [Patlatılmış](film/Patlatilmis.mp4) · [16 ayrı bölüm](film/bolumler/) |
| 3B kontrol | [app/index.html](app/index.html) · [Kılavuz](app/OKU.md) |
| Ana CAD | [cad/KIZILIZ.sc](cad/KIZILIZ.sc) · [Tam STEP](cad/KIZILIZ.step) · [Yüzey](cad/KIZILIZ_Yuzey.step) |
| Yedi alt sistem, katılar ve malzeme | [Sistemler](cad/systems/) · [Parçalar](cad/parts/) · [BOM](cad/BOM.csv) |
| Paftalar | [Teknik PDF](cad/drawings/KIZILIZ_Teknik.pdf) · [DXF](cad/drawings/) |
| Hesaplar | [Mühendislik](rapor/Muhendislik.html) · [Araştırma](rapor/Arastirma.html) · [Sayısal veri](sim/) |
| Kanıt | [Ölçümler](kontrol/) · [Görseller](gorsel/) · [Tasarım kaynakları](src/) |

## Sürüm sınırı

R2 bir ön tasarımdır. D26 inişi ve D25 koşullu uçuşu filmde canlandırılır. D30 çalışma tahmini 2,496 kg ile tepe güç ve enerji limitleri aşılır. Filmdeki 2,242 kg çözümün hafifletilmesi ve donanım yeterliliği deneyle kanıtlanmalıdır. Ana montajda motor ve servo yer tutucuları küçüktür. Alternatif [R2E motor yerleşimi](cad/variant/ONCU_R2E.sc) ayrı montajdır. Bulgular için [karar notunu](rapor/karar.md) inceleyin.

## CAD'i değiştirme

SolidCraft'ta **cad/KIZILIZ.sc** dosyasını açın. 50 temel bileşen, 1.342 katı, 49 montaj bağlantısı ve 19 hareket ilişkisi vardır. İçe aktarılmış katılar ve mafsallar düzenlenebilir. Ölçü ve biçim ailelerinin parametrik kaynağı Python'dur. Tam mekanizmada direk −90° katlıdır. Üst kademe bağlıyken direği açmayın. Bu kilit çevrimdışı inceleyicide uygulanır.

- Şasi, yürüyüş, teker, kol, direk, hava aracı ve iniş kademesi `src/body.py`, `mobility.py`, `wheels.py`, `arm.py`, `mast.py`, `drone.py, hub.py` ve `sky.py` modüllerindedir.
- `model.py` koordinatları ve parça ailelerini birleştirir. `kernel.py` OpenCascade ile geçerlilik, STEP ve üçgen ağ üretir. `pose.py` aynı mafsal ağacını renderlara uygular. Tüm konum tanımları milimetre, açı tanımları derece, film sahnesi metredir. `ARAYUZ.md` ilk ekip sözleşmesidir. Son mafsal ve malzeme tarifleri `cad/scene.json` içindedir.
- `src/build_rev2.json` bağlı belgeye gönderilen SolidCraft komutlarının yeniden kurma dizisidir. Hazır .sc dosyasına yeniden uygulamayın. Tekrar kurarken boş yeni belge oluşturun, belge kimliğini batch çağrısına verin ve `cad/groups` içindeki 50 göreli yolu izinli dizindeki dosyaların mutlak yollarına çözün. Sunucunun izinli klasörünü esas alın. Mevcut .sc arşivi STEP kaynaklarını gömer.
- Aynı geometrinin tekrarlı kullanımlarında yerel parça STEP'i ortalanmış veya kendi eksen takımındadır. `scene.json` içindeki T, konum ve yönelim matrisidir. Bileşenlere atanan malzeme kodu bir adaydır. Özellikle ekipman zarflarının dolu hacmi gerçek uçuş kütlesini vermez.

## Yeniden üretim

Dışa aktarılmış dosyalar hazırdır. Yeniden üretimi ayrı bir çalışma kopyasında yapın. Betikler aynı adlı çıktıları yeniler. Windows'ta Python 3.12, Segoe UI yazı ailesi ve OpenGL 3.3 ile çalışıldı. Klasör kökünde PowerShell ile aşağıdaki komutlar kullanılabilir.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
$py = ".venv/Scripts/python.exe"
$env:PYTHONUTF8 = "1"
& $py src/model.py
& $py src/kernel.py
& $py src/checkstep.py
& $py src/draw.py
& $py src/viewer.py
```

- Hesapların çalışma sırası `terrain.py`, `descent.py`, `ik.py`, `flight.py`, `budgets.py`, `entry.py`, `edl_link.py`, `flex.py`, `bridge.py`, `review_mass.py`, `pitch.py`, `r2sortie.py`, `autonomy.py`, `terminal.py`, `sortie.py`, `reconcile.py`, `grains.py`, `events.py`, `crosscheck.py`. Simülasyon girdileri modül içinde tanımlıdır. Geometri değişikliklerinden sonra ortak ölçü ve kütle varsayımlarını eşleştirin.
- Görüntü için `stills.py`, `livery.py`, `direct.py`, `lab.py`, `foley.py` ve `publish.py tech mission check` çalışır. Görev filminde roket izleri ve hava olayları temsilî, sesler prosedürel efektlerdir. Görsel kimlik yazıları render katmanıdır. CAD baskı kalınlığı içermez.
- `book.py` araştırma derlemesini, `manual.py` mühendislik derlemesini üretir. `app/check.py` ve `src/testdesk.py` için Edge ve Playwright gerekir. Üç boyutlu uygulamada kullanılan Three.js için lisans `app/THREE-LICENSE.txt` içindedir.
- `kontrol/rev2.json` ve `kontrol/rev2.csv` SolidCraft ölçümleridir. Diğer doğrulama betikleri yeni bir .sc üretmez. Ana montaj değiştirildiğinde bu kayıtların yeni bir SolidCraft ölçümüyle güncellenmesi gerekir.


## Bağımsız SolidCraft belgeleri

`src/subsystems.py` ortak sahneyi yedi alt sisteme ayırır. `src/systems.json` içindeki her kayıt kendi tasarımına aittir. SolidCraft'ta yalnızca yeni, boş bir sekme açarak ilerleyin. Belge kimliğini bütün komutlara verin. `inputs` listesindeki grup dosyalarını yazıldığı sırayla `file.insert_step` ve `flatten=true` ile aktarın, sonra yalnız bu kayda ait `commands` dizisini uygulayın. `drivers` alanı örnek sürüş değerleridir. Sürüşten sonra aynı sürücüleri sıfırlayın. Ölçüm kayıtları `kontrol/sc_*.json` dosyalarında bulunur. Belgeler bütün STEP geometrilerini gömülü saklar.

`src/check_native.py` aktarılan dosyaları ve ölçümleri sınar. `src/library.py` bağımsız belge sayfasının veri dosyasını ve rapor bölümünü üretir. Değişikliklerden sonra `src/manual.py` ile raporu, `src/board.py` ile görev dizinini yenileyin. `src/testlibrary.py` çevrimdışı tarayıcı testini çalıştırır.

## İlave dosyalar

Motor zarfı için `src/drive_kit.py` ve `src/kit_export.py` sırasıyla çalışır. [İkinci belge komutları](src/build_kit.json) yalnızca yeni bir boş belge içindir. R2E parça kodları yalnız kendi alt klasöründe geçerlidir. Ana montajdan bağımsızdır. [İnceleyicide rotor](app/index.html#hub) ve [bırakma hareketi](app/index.html#release) ayrı ayrı izlenebilir. `src/finish.py` ve `src/build_rev11.json` ilk sürüme ait arşiv araçlarıdır, çalıştırılmamalıdır.

## Doğrulama

Paftaların PNG önizlemeleri için Poppler paketindeki pdftoppm komutu PATH üzerinde olmalıdır. Alt sistemlerin parametrik üretimi için kurulumdaki OCP sürümü kullanılır. Testleri yeniden çalıştırmadan önce bütün klasörü ayrı bir konuma kopyalayın.

Düşey bağlı deney hesabı src/vertical.py ile çalışır. Olay geçişleri src/events.py ile sınanır. Çevrimdışı panoyu gözden geçirmek için src/board.py, ardından src/testboard.py çalıştırılır. src/release.py --zip dosya bağlantılarını, parça sayısını, hareket ilişkilerini ve arşive yazılan SHA-256 özetlerini denetler. SolidCraft ölçümleri, yeni belge üretmeden önceki sürüm için geçerlidir.


## Teslim kontrolleri

[Çapraz denetim](kontrol/teslim.json) · [SolidCraft alt montajları](kontrol/native.json) · [Tarayıcı](kontrol/library.json) · [Ölçümler](kontrol/kabul.json)

Yeniden doğrulama için src/audit.py arşiv içindeki bağlantıları, parça listesini, analiz büyüklüklerini, güvenlik kilitlerinin deney kaydını, bilinen video özetlerini ve 14 gömülü bölümün sırasını kontrol eder. Tüm videoları tekrar çözmek için src/publish.py check kullanın. Bağımsız belge ve ana montaj dosyalarını değiştirirseniz eski ölçüm kaydı artık yeni tasarımı doğrulamaz.
