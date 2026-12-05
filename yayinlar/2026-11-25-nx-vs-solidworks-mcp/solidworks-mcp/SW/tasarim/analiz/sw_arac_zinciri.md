# SW araç zinciri: DIY oyuncu faresi (modelleme ajanları için)

Hazırlayan: analiz alt ajanı, 2026-11-25. SolidWorks çalıştırılmadı; yalnız dosya okundu.
Kaynaklar: skill `solidworks-modelleme` (SKILL.md, references/*.md, examples/), `_araçlar\*.cs/.ps1`, örnekler 25, 26, 28, 29.
Etiketler: **[kanıtlı]** = skill/örneklerde bu bilgisayarda SW'de çalıştığı yazılı. **[kanıtlı*]** = yardımcı kanıtlı, ama bu boyutta/durumda denenmedi.
**[kanıtsız]** = yalnız resmi belge, kod okuması ya da çıkarım; ilk kullanımda küçük deneme parçasında dene (SKILL §7).
Bütün API uzunlukları **metre**, açılar **radyan**; SwHelpers fonksiyonları **mm** alır. Hacim çıktıları mm³.

## 0. Bu işe özgü tespitler

- Girdi STEP: KiCad derlemesi, şema `AUTOMOTIVE_DESIGN` (AP214), 28 katı, 53 NAUO (montaj yapılı), 13 ürün (D2F, EC10E, PMW3360 gövdesi, QFN-56 vb.), 1,7 MB (150 MB sınırının çok altında). SHA-256 `da66ded6…f439` GOREV.md ile aynı.
- **Eksen tuzağı [kanıtsız, çıkarım]:** KiCad STEP'te kart XY düzleminde, kalınlık +Z. SW'de XY = **Ön Düzlem**, "yukarı" Y'dir. STEP'i olduğu gibi alırsan farenin üst görünüş konturu Ön Düzlem'e, yükseklik +Z'ye gider. Bütün parçaları aynı küresel çerçevede (kart çerçevesi) modelle; çerçeveyi analiz ajanı STEP'ten doğrulasın, ajanlar tek ortak `ortak.ps1` sabitini kullansın.
- **Malzeme kütüphanesi (dosya taraması, `03 Betikler\analiz\malzeme_tara.py`):** Türkçe `solidworks materials.sldmat` "Plastikler" sınıfında 45 malzeme var: **PLA ve PETG yok.** En yakınlar `PET`, `ABS`, `ABS PC`, `PC Yüksek Viskozite`. Kullanıcının özel veritabanında (`C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\Özel Malzemeler\Özel Malzemeler.sldmat`) tek malzeme var: sınıf `Plastik`, ad `Özel Plastik`, yoğunluk 1020 kg/m³. Ayrıntı §6.
- Bugün (261125) `C:\Claude SolidWorks Örnekleri` altında `261125-*` dosyası yok: ilk kod `261125-001` olur (kayıt anında yeniden ara, §6).

## 1. Kilit ve betik iskeleti

Her SW komutu kilitle çalışır; MCP araçları kilidi tutamaz, **kullanma** [kanıtlı]. Okurken/düşünürken kilit tutulmaz. Betik başına bir süreç: `powershell -NoProfile -ExecutionPolicy Bypass -File <betik.ps1>` [kanıtlı]. Çıktıyı borulama (hata anında kaybolur). Türkçe karakterli .ps1 **UTF-8 BOM** ile yazılır (Write aracıyla yazılan dosyanın başına U+FEFF koy) [kanıtlı].

```powershell
# <iş adı>: ne yapar (tek satır)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-ust-kabuk' 5            # sahip adı, tahmini dk (uzun iş için doğru yaz); boşalana dek bekler (en çok 90 dk)
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'   # kilitten SONRA yükle
    # ... iş ...
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
```

`ortak.ps1` kalıbı (`examples\lama\ortak.ps1`'den, [kanıtlı]):

```powershell
$arac   = 'C:\Claude SolidWorks Örnekleri\_araçlar'
$sablon = 'C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\templates\<firma> Parça.PRTDOT'   # varsayılan şablon YOK, bunu kullan
# montaj şablonu: [Montaj]::Sablon = '...\templates\<firma> Montaj.ASMDOT'
if (-not ('Sw' -as [type])) { Add-Type -Path "$arac\SwCom.cs" }
if (-not (Get-Process SLDWORKS -ErrorAction SilentlyContinue)) { Baslat-SW }
$hlMetin = [IO.File]::ReadAllText("$arac\SwHelpers.ps1") -replace "(?m)^Add-Type -Path [^\r\n]*SwCom\.cs'", ''   # çift Add-Type olmasın
$eskiEAP = $ErrorActionPreference; $ErrorActionPreference = 'SilentlyContinue'; . ([ScriptBlock]::Create($hlMetin)); $ErrorActionPreference = $eskiEAP
Wait-SW 5
foreach ($tip in @(@('Delik',"$arac\Delik.cs"), @('Kontrol',"$arac\Kontrol.cs"), @('Yuzey',"$arac\Yuzey.cs"), @('Montaj',"$arac\Montaj.cs"), @('SwStl',"$arac\SwStl.cs"))) {
    if (-not ($tip[0] -as [type])) { Add-Type -Path $tip[1] } }
$app = $script:app
function Acik-Belgeler { $l=@(); $b=[Sw]::Call($script:app,'GetFirstDocument'); while($b){ $l+=[string][Sw]::Call($b,'GetTitle'); $b=[Sw]::Call($b,'GetNext') }; return ,$l }
function DosyaCpm { [System.__ComObject].InvokeMember('CustomPropertyManager',[Reflection.BindingFlags]::GetProperty,$null,[Sw]::Get($script:doc,'Extension'),@('')) }
function Kaydet { $s=[Sw]::SaveChecked($script:doc,$script:yol,$false); Write-Host "  $s"; if(-not $s.StartsWith('KAYIT TAMAM')){ throw "kayıt başarısız: $s" } }
```
Ek fonksiyonlar (`Kutu`, `Kontrol-Hacim`, `Uyari` = GetErrorCode2, `Agac` = ağaç dökümü) aynı dosyadan kopyalanır.

- Yeni parça: `$doc = [Sw]::Call($app,'NewDocument',$sablon,0,0.0,0.0); $script:doc = $doc` → hemen ilk kayıt `[Sw]::SaveChecked($doc,$yol,$false)` [kanıtlı]. Önce `Acik-Belgeler` ile aynı başlık açık mı, `Test-Path -LiteralPath $yol` ile dosya var mı bak; varsa dur (üzerine yazma) [kanıtlı].
- Var olan belge: `Ensure-Doc '<tam uzun yol>'` (kapalıysa açar + `Use-Doc`) [kanıtlı]. `Use-Doc` belgeyi **etkinleştirmez**; etkinleştirme gerekirse `[Sw]::Call($app,'ActivateDoc',$baslik)` [kanıtlı].
- Bütün COM çağrıları `[Sw]::Call / Get / Set` ile; `$obj.Method()` kullanma (TYPE_E_ELEMENTNOTFOUND) [kanıtlı].
- Ölçü eklerken giriş penceresi açılmasın: `$tog=[Sw]::Call($app,'GetUserPreferenceToggle',10); [Sw]::Call($app,'SetUserPreferenceToggle',10,$false)` … sonda eski değer (örnek 28) [kanıtlı].
- Başkasının/içe alınmış dosyayı açmadan önce "Sorun Ne" penceresini kapat: `$eski=[Yuzey]::SorunNeKapat($app)` … `finally { [Yuzey]::SorunNeGeri($app,$eski) }`, kilidi ondan SONRA bırak [kanıtlı].

## 2. STEP içe aktarma (PCB referansı)

- Yardımcı: `$d = [Sw]::Import($app, $stepYol, [ref]$hata)` = `LoadFile4(yol, "r", DispatchWrapper(null), ref hata)` (SwCom.cs) **[kanıtsız]**: yardımcı var ve skill'de yazılı, ama bu klasörlerde onu çalıştıran betik bulunamadı. Bu STEP montaj yapılı olduğu için SW büyük olasılıkla **montaj** (sanal/dış bileşenli) açar [kanıtsız]; 3D Interconnect açıksa açılan belge özgün dosyaya dış başvuru tutar, teslim dosyası yapma [resmi, kanıtsız].
- Önerilen sıra: (1) ayrı, küçük betik: kilit + tercih 77 kapalı + girdi dosyasını `03 Betikler\...` dışındaki bir **kopyasından** aç (girdi klasörüne yazma), (2) `$hata`, dönen belgenin türü (`GetType`: 1 parça, 2 montaj), bileşen sayısı ve kesin kutu (`[Yuzey]::KesinKutu($d,0)`; montajda `GetBox(0)`) yazdır, (3) `02 Tasarım` altına kodlu adla `SaveChecked` (montajda sanal bileşenlerin dışa kaydı: `comp.SaveVirtualComponent(yol)` [kanıtlı, M5 #2]).
- **Kanıtlı yedek yol:** STEP'ten Python ile okunan ölçülerle (kart 49,8 × 61,7 × 1,6; 4 × M2 delik; D2F, EC10E, PMW3360, USB yer kaplama kutuları) sade bir `PCB Referans` parçası çiz: `CenterRect2` + `Extrude` + `Delik.Clearance2` [kanıtlı]. Mate referansı olarak daha temizdir, montajda tek parça olur.
- İncelemek için rebuild yapmayan `Agac.Dump` / `[Sw]::DescribeFaces($d)` (silindirde `o=` keyfi eksen noktasıdır, konum için `kutu=` oku) [kanıtlı]. İçe alınmış modelde `Kontrol.Rapor*` çalıştırma (ForceRebuild3 dakikalar sürebilir) [kanıtlı].

## 3. Fare kabuğu (serbest form gövde)

### (a) Önerilen: üstten kontur ekstrüzyonu + yan profil kesimi + radyus + kabuk [hepsi kanıtlı parçalardan]

1. **Taban Konturu** (kart düzlemi, §0'a göre Ön Düzlem ya da Üst Düzlem): yaylar (`SketchManager.Create3PointArc`) + çizgiler, tam tanımlı (ölçü + ilişki) [kanıtlı]. Spline: `[Yuzey]::Spline($app,$doc,[double[][]]noktalar)` (ilk = son nokta → kapalı periyodik) [kanıtlı] ama **spline'ı API ile tam tanımlamak [kanıtsız]**: kural "tam tanımlı taslak"; spline kullanırsan İSTİSNA olarak plana yaz. Yay+çizgi tercih et.
2. **Gövde Yüksekliği:** `[Sw]::Extrude($doc, 0, h)` (kör) [kanıtlı]; ilk katı unsur tipi `Extrusion`, sonrakiler `ICE`.
3. **Yan Profil Kesimi:** Sağ Düzlem'de (farenin boy ekseni boyunca) üst siluetin ÜSTÜNDE kalan kapalı bölge → `[Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01)` (iki yöne tümünden) [kanıtlı]. Gerekirse Ön/arka profil için ikinci kesim. Flip uyarısı: `FeatureCut4` 2. parametre profilin DIŞINI keser; yön 3. parametredir [kanıtlı].
4. **Bel/eğim:** `[Sw]::ExtrudeDraft($doc,0,d,açıRad,outward,reverse)`; `outward=true` dışa açar [kanıtlı].
5. **Dış radyuslar:** kenarları seç → `[Sw]::Fillet($fm, R)` (`$fm=[Sw]::Get($doc,'FeatureManager')`) [kanıtlı]. Kapalı kenar: `[Yuzey]::KapaliKenarSec($doc,nx,ny,nz,d,$false)` (`SelectEdgesInBox` kapalı kenarı seçmez) [kanıtlı]. Radyuslar normalde en sonda; iç yüzün dış formu izlemesi gerekiyorsa kabuktan ÖNCE (İSTİSNA 3: plana yaz, onay al).
6. **Kabuk:** açık yüzü seç (`[Sw]::SelectPlanarFaceAt($doc,nx,ny,nz,d,px,py,pz,$false)`) → `[Yuzey]::Kabuk($doc, t, $false, 'Kabuk')` (içe; içte `YeniKati` yön −1) [kanıtlı]. Ham: `InsertFeatureShell(t,$false)` void döner, unsuru `Shell` tipinden bul [kanıtlı].
7. **Üst/alt ayrımı:** ayrım düzlemi `[Sw]::OffsetPlane($doc,d,$flip)` (önce temel düzlemi `SelectById` ile seç; konumu `RefPlane.Transform.ArrayData[9..11]` ile doğrula) → `[Yuzey]::YuzeyleKes($doc,'Ayrım Düzlemi',$null,$flip,'Ayrım Kesimi')`: **flip=false düzlem normali tarafını tutar** [kanıtlı]. Üst kabuk dosyası bir tarafı, alt kabuk dosyası öteki tarafı tutar (aynı kontur sabitleri `ortak.ps1`'de). `Böl` (Split) ve `Parça Ekle` (Insert Part) **[kanıtsız]**: kullanma. Alt kabuk düz taban ise ayrı ekstrüzyon (aynı kontur, ofset) daha basittir.

### (b) Alternatif: loft/boundary + kabuk
- `[Yuzey]::KatiLoft($doc,[string[]]profiller,[double[][]]seçimNoktaları,$true,ad)` [kanıtlı; örnek 28: çokgen kesitler]. Dairesel/kapalı profilde bağlayıcı seçim noktasına bağlıdır, burulabilir (hata 0): hacmi formülle denetle [kanıtlı].
- Yüzey yolu: `LoftYuzey`, `Boundary` (2x2 ağ), `GovdeAynasi`, `DuzlemselYuzey`, `KnitKati($doc,$true,ad)` [kanıtlı]. Kılavuzlu loft, eğri uç koşulları, Ayırma Çizgisi, Yüzey Kırp parça seçimi, teğet dolgu **[kanıtsız / çalışmadı]**.
- Kabuk loft gövdesinde riskli: 15 kesit × 64 noktalı loftta 226 sn, hata 0 ama hacim 0 [kanıtlı olumsuz]; az noktalı (≤ 9 nokta, 8 kesit) loftta 1 mm kabuk çalıştı [kanıtlı]. Az kesit, az nokta kullan.

### Kabuk ve kutu tuzakları
- **Hata 0 ≠ doğru geometri.** Kabuktan önce ve sonra `[Yuzey]::KesinKutu($doc,0)` + `[Yuzey]::KutuMetni($k)` + hacim al. İçe kabukta kutu büyüdüyse ya da hacim 0 ise kabuk bozuktur → unsuru sil, kaydetme [kanıtlı].
- Kabuk hacmi iki yönde de düşer (gövde yalnız cidar kalır) [kanıtlı]. Dışa kabukta her kapalı yüz t dışa kayar, ağız tarafı aynı kalır [kanıtlı].
- **Kabuk bozulursa dur ve sor** (kullanıcı kararı): daha ince et, dışa kabuk, iç cidar ofseti ajan kendisi seçmez.
- En küçük eğrilik yarıçapı > et olmalı (gerekli, yeterli değil). Kabuktan sonra R > t dış radyus köşede eti inceltir: 90°'de kalan et ≈ √2·t − 0,414·R.
- `GetPartBox(true)` serbest formda 1,3–5,3 mm gevşek; kutu kontrolü ve plastik `Boyut` daima `KesinKutu` ile [kanıtlı]. `KesinKutu` null dönerse denetim yapılmamıştır: dur.
- Kabuğu ayrı, kısa betikte çalıştır; tek çağrı > 60 sn sürerse lidere bildir.
- Et değerini tek global değişkende tut (`"Et"`; `taslak.md` "Denklemler") [kanıtlı yol, öneri].

## 4. Unsur imzaları (kısa)

| İş | Çağrı | Etiket |
|---|---|---|
| Merkez dikdörtgen (orijinden geçen düzlem) | `Open-SketchOnPlane 'Ön Düzlem'; $r=[Sw]::CenterRect2($app,$doc,w,h,'En','Boy',[ref]$log); Sk-Status` (3 = tam) ; `Close-Sketch 'Ad'` | kanıtlı |
| Merkez dikdörtgen (ofset düzlem/yüz) | `[Sw]::CenterRect($app,$doc,w,h,'En','Boy',[ref]$log)` | kanıtlı |
| Ofset düzlem | `[Sw]::SelectById($doc,'Üst Düzlem','PLANE',$false); $p=[Sw]::OffsetPlane($doc,d,$false)`; ad + `RenameDim('D1@<düzlem>')`; teslimde `BlankRefGeom` | kanıtlı |
| Ekstrüzyon | `[Sw]::Extrude($doc,0|6,d)`; ters/ofset `[Sw]::ExtrudeEx($doc,uç,d,ters,başOfset)` | kanıtlı |
| Birleştirmesiz gövde | `[Yuzey]::EkstruzyonAyri($doc,taslak,d,ters,ad)`, `[Yuzey]::DondurAyri` | kanıtlı |
| Yüzeye/düzleme kadar | uç koşulu 4 + hedef **mark 1** (`FeatureExtrusion3`, C#/InvokeMember); 10 (UpToSelection) çalışmadı | kanıtlı (düzlemsel hedef) |
| Boss (kabuk içi vida kulesi) | ayrım düzleminden kör `ExtrudeEx`; eğri iç yüze "sonrakine/gövdeye kadar" (2/11/7) | kör: kanıtlı; eğri yüze kadar: **kanıtsız** (sonra dış kesin kutu değişmemeli) |
| Kes-Ekstrüzyon | `[Sw]::Cut($doc,0|1,d,ters)`; iki yön `[Sw]::CutTwoDir($doc,1,0.01,1,0.01)` | kanıtlı |
| Döndürme (tekerlek) | taslak seçili → `[Sw]::Revolve($doc)`; kes `[Sw]::RevolveCut($doc)` | kanıtlı |
| Delik Sihirbazı, M2 geçiş | yüzü seç → `[Delik]::UseSelection=$true; $h=[Delik]::Clearance2($doc,x,y,z,'Ø2.4',0.0024,1,0)` → `[Delik]::Clearance2Uyari` ('' / 'TABLO DIŞI AD' / 'ÖZEL ÇAP'); `finally { [Delik]::UseSelection=$false }`; `[Delik]::Name2($h,'M2 Geçiş Delikleri')`; `[Delik]::Tanim2($h)` | kanıtlı* (Ø6,5/Ø13'te; 'Ø2.4' tablo adı denenmedi) |
| M2 dişli (kılavuz Ø1,6) | kör: `$d=[Delik]::TappedNominal($doc,x,y,z,'M2',0.0016,0.002,matkapD,dişD,$false,[ref]$log); [Delik]::FixTapped($doc,$d,'Drill Angle')`; derinlik yoksa `TappedStandart` | kanıtlı* (M6/M8'de) |
| Vida başı yuvası | `[Delik]::Counterbore($doc,x,y,z,'M2',holeDia,cbDia,cbDepth,through,depth)` | kanıtlı* (yardımcı doğrulandı, M2 denenmedi) |
| Ek delik konumu | `[Delik]::AddPoints($app,$doc,$h,[double[]]xyz)` (içeride rebuild; ham kenarlar ölür) ; konum taslağı `[Delik]::PositionSketch($h)` → ilişki + ölçü ile durum 3 | kanıtlı |
| Nervür | `InsertRib` | **kanıtsız**; yerine ince dikdörtgen + kör `ExtrudeEx` (kanıtlı) |
| Ayna (unsur) | `[Sw]::MirrorFeatures($doc,'Sağ Düzlem',[object[]]@($u))` | kanıtlı |
| Ayna (gövde) | `[Yuzey]::GovdeAynasi($doc,düzlem,0,ad)` (katı: ayrı gövde, birleştirmez) | kanıtlı |
| Doğrusal desen | `[Sw]::LinearPattern($doc,kenar1,[double[]]@(1,0,0),n1,s1,$null,$null,0,0,[object[]]@($u))`; kopyalar teğet olursa null | kanıtlı |
| Dairesel desen | eksen mark 1 + unsur mark 4 → `FeatureCircularPattern5(n,2π,$false,'NULL',$false,$true,$false,$false,$false,$false,1,0,'NULL',$false)`; ya da `[Yuzey]::DaireselDesen($doc,eksen,[string[]]unsurlar,$null,n,ad)`; geometri deseni = true null döndü (örnek 29) | kanıtlı |
| Pah | `[Sw]::Chamfer($doc,d)`; yalnız kenar seç | kanıtlı |
| Unsur/ölçü adı | `Name-Feature $u 'Ad'`; `[Sw]::RenameDim($doc,'D1@Unsur','Ad')`; ölçü değeri `[Sw]::Call($dim,'SetSystemValue3',m,1,$null)` (0 = başarılı) | kanıtlı |
| Klasör | `[Yuzey]::Klasor($doc,[string[]]unsurlar,'Ad')` (ardışık unsurlar) | kanıtlı |

Her unsurdan sonra: hacim (`Vol` / `[Sw]::Hacim`) + kesin kutu beklenenle; `GetFeatureCount` önce/sonra ve `GetErrorCode2` (null dönüş ≠ unsur yok; yüzey/loft çağrıları null dönüp unsuru kurar) [kanıtlı]. Yeni yüzey/katı çağrısını `[Yuzey]::Yeni` / `YeniKati($doc,[Func[object]]{…},tip,yön)` ile sar; başarı = dönen != null ve `[Yuzey]::SonHata -eq ''` [kanıtlı].

## 5. Montaj

Akış (örnek 25, [kanıtlı]):
```powershell
$asm = [Montaj]::Yeni($app, $asmYol)                         # <firma> Montaj şablonu, hemen SaveAs3
$c1  = [Montaj]::Ekle($app, $asm, $parcaYolu, 0,0,0)         # AddComponent5: KUTU MERKEZİNİ x,y,z'ye koyar, orijini değil
[Montaj]::OrijineAl($app, $c1); [Montaj]::Sabitle($asm, $c1)  # ilk bileşen: birim dönüşüm + sabit
$e = 0
$m = [Montaj]::Mate($asm, 1, 2, $false, 0, 0, [Montaj]::SilindirYuz($c1,r1), [Montaj]::SilindirYuz($c2,r2), [ref]$e)   # 1 eş merkezli
$m = [Montaj]::Mate($asm, 0, 2, $false, 0, 0, [Montaj]::Duzlem($c1,'Üst Düzlem'), [Montaj]::Duzlem($c2,'Sağ Düzlem'), [ref]$e)  # 0 çakışık
[Sw]::Set($m, 'Name', 'Anlamlı Ad'); [Sw]::Call($asm,'ForceRebuild3',$false); [Montaj]::Durum($c2)   # "durum 3 tam" / 2 eksik / 4 fazla
"kayıt: $([Sw]::SaveChecked($asm, $asmYol, $false))"
```
- Mate tipi: 0 çakışık, 1 eş merkezli, 3 paralel, 5 mesafe, 6 açı, 11 genişlik (Montaj.Mate ile KURULAMAZ), 21 yuva; hizalama 0 hizalı, 1 ters, 2 en yakın [kanıtlı]. Başarı: mate null değil ve mate unsurunda `GetErrorCode2` = 0; `$e` = 5 (aşırı tanımlı) dönse de mate oluşur [kanıtlı].
- Yüz bulma: `DuzYuzYerel($c, nx,ny,nz, d)` (parça koordinatında; önerilen), `DuzYuz` (montaj koordinatı), `SilindirYuz($c, r)` (ilk eşleşen) [kanıtlı].
- **Hepsi aynı küresel çerçevede çizildiyse en kolay yol:** `asm.AddComponents3(yollar[], dönüşümler[], ks[])`, bileşen başına 16 double `[1,0,0, 0,1,0, 0,0,1, 0,0,0, 1, 0,0,0]` (birim) → bileşen orijini montaj orijininde; dosyalar önceden açık olmalı [kanıtlı, M5 #10]. Sonra mate'le.
- **Statik / hareketli (kullanıcı kararı ONAY 24):** kabuklar ve PCB tam tanımlı (sabit ya da mate). Tuş ve tekerlek hareketli: serbestlik bilerek açık (tekerlek: eş merkezli + orta düzlem çakışık → dönme serbest; tuş: menteşe ekseni eş merkezli/çakışık → tek dönme). Bu bileşenlerde `Durum` 2 hata değildir; açık serbestlikleri plana yaz. Limitli mesafe/açı: `CreateMateData(5)` + `IsAdvancedMate` [kanıtlı mesafede; limitli açı kanıtsız].
- Montajı etkinleştirme: `ActivateDoc2(ad,true,ref hata)` C#'tan (SwStl içindeki `Etkinlestir`) [kanıtlı]; PowerShell'den eski `ActivateDoc` [kanıtlı].
- Girişim: `asm.InterferenceDetectionManager` → `GetInterferences` (yoksa null; `Volume` m³) → `Done()` [kanıtlı]. Tuş–mikro anahtar, tekerlek–encoder, sensör açıklığı için kullan.
- Alt montaj (içe aktarılmış PCB montajı) eklemek: `AddComponent5` ile .SLDASM **[kanıtsız]** (yalnız parça eklemek kanıtlı). Yedek: §2'deki tek parçalık PCB Referans.

## 6. Özellik, malzeme, kontrol, kayıt, dosya adı

- **Özel özellikler, dosya düzeyinde** (kullanıcı kararı ONAY 23): `$cpm = DosyaCpm; [Sw]::SetProp($cpm,'HM Malzeme','PLA')` vb. (`Add3` tip 30, seçenek 2) [kanıtlı]. Yazılacaklar: `HM Malzeme` (kullanıcının sözcüğü), `Adet`, `Boyut`, `Revizyon` = `0` (şablon getirir; yoksa ekle). Konfigürasyonda aynı adlı `HM Malzeme/Adet/Boyut` varsa `Delete2`; konfigürasyonda boş `Tanım`: `[Sw]::Call($kcpm,'Add3','Tanım',30,'',2)` [kanıtlı, örnek lama/ciz1]. Dosya düzeyi `Malzeme` (= `SW-Malzeme@…`) bağlantısına dokunma.
- **Plastik üründe `Boyut` = kesin dış kutu** `AxBxC` (ayıraç `x`, yuvarla; `Yuzey.KesinKutu`) [kanıtlı, örnek 26/28/29]. `Adet` girdide yok: lider sorsun (varsayılanı sessizce taşıma).
- **SW malzemesi:** `[Sw]::Call($doc,'SetMaterialPropertyName2','','SOLIDWORKS Materials','<ad>')` (Türkçe adlar: `PET`, `ABS`, `ABS PC`, `PC Yüksek Viskozite`) [kanıtlı yol; bu adlar kütüphanede var, atama denenmedi]. Geri okuma: `MaterialIdName` `solidworks materials|<ad>|<no>` ayraçlı olmalı; ayraçsız `Steel` = atanmamış [kanıtlı].
  - **PLA/PETG kütüphanede yok.** Seçenekler (kullanıcı kararı gerekir; malzemede varsayılan yok, SKILL 1a satır 3): (1) en yakın SW malzemesi (`PET` ≈ PETG; PLA için yakın yok, `ABS` yoğunluğu farklı) + `HM Malzeme` = `PLA`/`PETG`; (2) kullanıcının `Özel Malzemeler` veritabanındaki `Özel Plastik` (sınıf `Plastik`, 1020 kg/m³): çağrı `('', 'Özel Malzemeler', 'Özel Plastik')` **[kanıtsız]** (veritabanı adı dosya adından tahmin); (3) bu veritabanına PLA/PETG eklemek kullanıcının dosyasını değiştirir: **yalnız kullanıcı onayıyla**, önce yedek.
  - `Kontrol.MalzemeSinifi` `Özel Malzemeler` klasörünü de tarar; sınıf adı `Plastik`/`Plastikler` plastik sayılır [kanıtlı kod okuması].
- **Kontrol:** `([Kontrol]::Rapor3($doc, $false, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' }) -join "`n"` (camPlastik = true: analitik yüzlü plastik parçayı kendiliğinden tanımayabilir; Boyut ↔ kesin kutu ±1 mm denetler) [kanıtlı]. Rapor `ForceRebuild3` yapar ve belgeyi kirletir: **rapordan sonra kaydet**. Kapsamadıkları: unsur sırası, tasarım amacı testi (ana ölçüyü değiştir → rebuild → geri al), elle hesap, ekran görüntüsü.
- **Kayıt:** `([Sw]::SaveChecked($doc, $yol, $false)).StartsWith('KAYIT TAMAM')`; değilse **belgeyi kapatma** [kanıtlı]. `ModelDoc2.Save`/`Save3` kullanma.
- **Dosya adı (proje dışı):** `YYAAGG-NNN <kısa ad>`; bugün `261125-NNN`. Kodsuz dosya kaydedilmez (kullanıcı kararı 2026-11-25). NNN = o günün en büyük NNN'si + 1 (ilk 001); arama ile ilk kayıt **aynı kilitli betikte** olmalı. Montaj ve resim kodlaması için skill'de proje dışı alt montaj kalıbı yok: öneri `261125-00N Oyuncu Faresi Montajı.SLDASM` + parçalar ayrı NNN (`261125-00K Üst Kabuk` …) ya da `-01/-02` ekli alt parça (proje kalıbı `105-02-034-01`'e benzetme) — **lider/kullanıcı seçsin**. Arama kalıbı **[kanıtsız: skill "kanıtlı arama kodu henüz yok" diyor; SW'ye dokunmaz]**:
```powershell
$gun = '261125'   # (Get-Date).ToString('yyMMdd')
$enb = Get-ChildItem -LiteralPath 'C:\Claude SolidWorks Örnekleri' -Recurse -File -Filter "$gun-*" -ErrorAction SilentlyContinue |
       ForEach-Object { if ($_.Name -match "^$gun-(\d{3})") { [int]$Matches[1] } } | Measure-Object -Maximum
$nnn = '{0:000}' -f $(if ($enb.Count -gt 0) { $enb.Maximum + 1 } else { 1 })   # ~$ kilit dosyaları ^ ile elenir
$yol = "C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\$gun-$nnn Üst Kabuk.SLDPRT"
```
  Birden çok parçayı aynı betikte kaydediyorsan her kayıttan sonra sayacı artır (aramayı yeniden yapmana gerek yok, kilit sende).
- Klasör: SolidWorks dosyaları `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\` (kök), STL'ler `...\STL\`, `notlar.md` yanında. Ekran görüntüleri proje klasörüne konmaz.

## 7. Dışa aktarma: STEP montajı ve parça başına STL

- Önce: `ForceRebuild3($false)` + `ClearSelection2($true)` (seçim açık kalırsa yalnız seçili gövde yazılır) [kanıtlı]. Dışa aktarma ETKİN belgeyi yazar (STL'de kanıtlı); yardımcılar belgeyi kendileri etkinleştirip doğrular [kanıtlı].
- **STEP:** `[SwStl]::SaveStep($app, $doc, $yol, '')` → `STEP TAMAM: kati=.. yuz=.. şema=..` / `STEP HATA` [kanıtlı parçada]. Periyodik yüz bölmeyi (396) kendisi kapatıp geri alır. **AP sürümünü ayarlamaz:** AP214 için önce `$ap=[Sw]::Call($app,'GetUserPreferenceIntegerValue',75); [Sw]::Call($app,'SetUserPreferenceIntegerValue',75,214)` … sonra eski değer (214 → `AUTOMOTIVE_DESIGN`) [kanıtlı: tercih 75 AP'yi belirler]. **Montaj belgesiyle SaveStep [kanıtsız]**: yardımcı genel `Extension.SaveAs` kullanır, yalnız parçada sınandı; çıktıda `kati=` bileşen katı sayısına eşit mi bak (gizli/bastırılmış bileşen yazılmaz [çıkarım]).
- **STL (parça başına):** her parçayı `Ensure-Doc` ile aç → `[SwStl]::SaveStl($app, $doc, "$stlKlasor\261125-NNN Üst Kabuk.stl", 2e-5, 0.1, '')` → `STL TAMAM: ucgen=..` [kanıtlı]. Yazdığı ayarlar: ikili (69 = true), ötelemesiz (71 = true, model koordinatı korunur), kalite 3 (özel), sapma m (2e-5 = 0,02 mm), açı rad (en çok 0,5236), pencereler kapalı; hepsini `finally`'de geri yazar. Baskı için 2e-5 m / 0,1 rad yeterli ve küçük dosya; daha ince 1e-6 dosyayı çok büyütür [kanıtlı ölçüm].
  - **STL birimi:** yardımcı birim tercihini ayarlamaz; <firma> şablonu mm varsayılır **[kanıtsız]**. İlk STL'den sonra `python -I "...\03 Betikler\analiz\stl_kutu.py" <stl>` ile kutuyu kesin kutuyla karşılaştır (mm değilse 1000 kat fark görünür).
  - Yedek (STL yazılmazsa): `[SwStl]::FaceTessToStl($doc,$yol)` (görüntü kalitesi, ASCII, mm) [kanıtlı]. Yüz tipi/gövde sayısı: `[SwStl]::FaceStats($doc)` [kanıtlı].
- Çok gövdeli parçada (ör. tuşlar tek dosyada) STL bütün görünür gövdeleri yazar; parça başına STL için her basılacak parça ayrı dosya olmalı [çıkarım].

## 8. Ekran görüntüsü

```powershell
[Sw]::Call($doc,'ClearSelection2',$true); [void][Sw]::Call($app,'ActivateDoc',$baslik)
[void][Sw]::Call($doc,'ShowNamedView2','*İzometrik',7); [void][Sw]::Call($doc,'ViewZoomtofit2'); [void][Sw]::Call($doc,'GraphicsRedraw2')
& 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\...\scratchpad\agac.png'
```
`PrintWindow` ile yalnız SW penceresi (ağaç dahil) yakalanır [kanıtlı]. Arka plan penceresinde grafik bayat kalabilir; ağaç her zaman doğru. Kilit içinde çalıştır (SW'ye COM çağrısı var). PNG'yi proje klasörüne koyma.

## 9. Bilinen tuzaklar

1. **`ActiveDoc`'a güvenme**; belgeyi başlık/tam yolla bul (`Use-Doc`, `Ensure-Doc`). Dışa aktarma ve raster görüntü etkin belgeyi yazar.
2. **`CloseDoc` kaydetmeden kapatır; boş adla ETKİN belgeyi kapatır** (`$null` → `""`). Adın boş olmadığını ve belgenin senin olduğunu denetle. **`CloseAllDocuments` YASAK.** `ModelDoc2.Quit` SW'nin tamamını kapattı.
3. Kullanıcının/başka oturumun belgesine dokunma; kendi açtıklarını listele (`Acik-Belgeler` önce/sonra), yalnız onları kapat. Örnek 28'deki "aynı adlı belgeyi kapat + dosyayı sil" kalıbını kopyalama (üzerine yazma yerine dur).
4. Aynı adlı belge açıkken ikinci dosya açılmaz (65536); kopyaları farklı adla oluştur.
5. **Türkçe karakterli yollar:** .ps1 UTF-8 BOM; Bash `sed`/`iconv` ile Türkçe/Ø'lü betik kopyalama (iconv ilk Türkçe harfte durdu, yarım dosya kaldı). 8.3 kısa yol (`<kullanıcı>`) `GetPathName` ile eşleşmez: SW'ye tam uzun yol ver. Python'u `-I` ile çalıştır; Türkçe yollu dosyayı UTF-8 yaz.
6. PowerShell: değişken adları büyük/küçük harf duyarsız (`$A`=`$a`), tek harfli değişken kullanma; `$pid`, `$input`, `$args`, `$error`, `$home` kullanma; kısa fonksiyon adları alias'larla çakışır (`Ac`, `SP`, `gp`); virgül önceliği (`@((a),(b))` yaz); `@($null).Count` = 1; fonksiyon parametresini `[double]` tiple; metin + değer döndüren fonksiyon diziye döner.
7. Nesne dizisi alan çağrılara `DispatchWrapper[]`; bileşen/SelectData/Callout'a `$null` değil `[Runtime.InteropServices.DispatchWrapper]::new($null)` (`New-Object …($null)` çalışmaz). Sessiz null'da ilk şüphe budur.
8. Ham Edge/Face nesneleri `ForceRebuild3`'te ölür (RPC_E_DISCONNECTED). Delik yardımcılarının çoğu, `Kontrol.Rapor*`, `DimPointsFromOrigin` içeride rebuild yapar: kenarı unsurdan hemen önce bul, ya da `[Sw]::PersistRef` / `GetSafeEntity`.
9. Seçim işareti (mark) yanlışsa unsur sessizce oluşmaz (Kalınlaştır mark 1, yüzeye kadar hedef mark 1, desen yön kenarı mark 1/2, unsur mark 4). `InsertSketch2` bir anahtardır: açık taslağı kapatır, seçili taslağı düzenlemeye açar.
10. Taslak çizerken otomatik yakalama geometriyi bozar: `[Sw]::Set($skm,'AddToDB',$true)` … `$false`. `CreateArc` yerine `Create3PointArc`. `AddDimension2` yazı konumu MODEL koordinatıdır.
11. `FeatureExtrusion3` PowerShell'den DISP_E_TYPEMISMATCH verebilir: C# yardımcısı (`Extrude`, `ExtrudeEx`, `ExtrudeDraft`) ya da `InvokeMember` (örnek 28 `Ekstruzyon`).
12. Kabuk/loft/desen: hata 0 ≠ doğru; kesin kutu + hacim. `GetPartBox` serbest formda gevşek.
13. Takılma: `Responding=False`, CPU sabit → modal pencere bekliyordur (tercih 77'yi önceden kapat). Durdurulan betikte `finally` çalışmaz: kilit bayatlar, 77 kapalı kalır; kurtarma `ortam-ve-baglanti.md` "Belge seçimi".
14. Tek uzun çağrı (kabuk 226 sn) kilidi tutar: kilide doğru süre yaz, işi kısa betiklere böl, her betiğin sonunda kaydet.
15. Malzemesiz parça `MaterialIdName` = `Steel` döndürür, yoğunluk 1000: atanmış sanma.
16. Girdi klasöründen (`00 Girdi`) betik çalıştırma, oraya yazma; betikler `03 Betikler\` altında.
17. Skill dosyalarını alt ajan düzenlemez; yeni API dersi rapora yazılır, lider skill'e işler.

## 10. Lidere açık sorular (bu özetten çıkan)

- Malzeme (PLA mı PETG mi; SW tarafında hangi vekil malzeme ya da özel veritabanına ekleme onayı) ve `Adet`.
- Montaj ve parçaların kod düzeni (§6 öneri).
- PCB referansı: içe aktarma denemesi mi (kanıtsız), sade referans parça mı (kanıtlı).
- Tuş ve tekerlekte açık bırakılacak serbestlikler (ONAY 24 gereği plana yazılacak).
