# DPI Tuşu: Flanş Düzlemi + Flanş, Dur Halkası, Sap, Sap Ucu Radyusu R1.5; malzeme, özellikler, amaç testi, Kontrol, kodlu kayıt (şartname §7).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-dpi1' 5 20
$baslik = $null; $kaydedildi = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $var = Var-Olan 'DPI Tuşu' 'SLDPRT'; if ($var) { throw "DPI Tuşu zaten var: $var" }
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); $script:doc = $doc
    $baslik = [string][Sw]::Call($doc, 'GetTitle'); Write-Host "yeni belge: $baslik"
    $fm = [Sw]::Get($doc, 'FeatureManager')
    $ex = 0.67; $ez = -2.413; $yF = 13.645

    # D1 Flanş: Ø6.4, y 13.645 → 14.645
    [void](GB-Duzlem 'Üst Düzlem' $yF $false 'Flanş Düzlemi' 'FlansAltY' 1 $yF)
    GB-Ac 'Flanş Düzlemi'
    [void](GB-Daire @($ex, $yF, $ez) 6.4 'X' 'Z' 'Flans')
    GB-Kapat 'Flanş Taslağı'
    $f = [Sw]::Extrude($doc, 0, 0.001); Name-Feature $f 'Flanş'; [void][Sw]::RenameDim($doc, 'D1@Flanş', 'FlansKalinlik')
    GB-UnsurDenetle $f 'Flanş'
    GB-KutuDenetle @(($ex - 3.2), $yF, ($ez - 3.2), ($ex + 3.2), ($yF + 1), ($ez + 3.2)) 'Flanş'
    $V1 = GB-HacimDenetle ([math]::PI * 3.2 * 3.2 * 1.0) 'Flanş' 0.01

    # D1b Dur Halkası: Ø5.4 / Ø4.0, flanş altından 0.3 aşağı (y 13.345); flanş kenarıyla eş merkezli
    GB-Ac 'Flanş Düzlemi'
    $ka = [Sw]::FindCircularEdge($doc, $ex / 1000, $yF / 1000, $ez / 1000, 0.0032); if (-not $ka) { throw 'flanş alt kenarı yok' }
    $d1 = GB-Daire @($ex, $yF, $ez) 5.4 'X' 'Z' 'Halka' 'DisCap' -konumsuz
    GB-Iliski @($d1, $ka) 'sgCONCENTRIC'
    $d2 = GB-Daire @($ex, $yF, $ez) 4.0 'X' 'Z' 'Halka' 'IcCap' -konumsuz
    GB-Iliski @($d2, $ka) 'sgCONCENTRIC'
    GB-Kapat 'Dur Halkası Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.0003, $true, 0.0); Name-Feature $f 'Dur Halkası'; [void][Sw]::RenameDim($doc, 'D1@Dur Halkası', 'HalkaYukseklik')
    GB-UnsurDenetle $f 'Dur Halkası'
    GB-KutuDenetle @(($ex - 3.2), 13.345, ($ez - 3.2), ($ex + 3.2), ($yF + 1), ($ez + 3.2)) 'Dur Halkası'
    $V2 = GB-HacimDenetle ($V1 + [math]::PI * (2.7 * 2.7 - 2.0 * 2.0) * 0.3) 'Dur Halkası' 0.01

    # D2 Sap: flanş üst yüzünde Ø3.6, 16.655 yukarı (y 31.3); flanş üst kenarıyla eş merkezli
    GB-AcYuz 0 1 0 ($yF + 1) ($ex + 2.5) ($yF + 1) $ez
    $ku = [Sw]::FindCircularEdge($doc, $ex / 1000, ($yF + 1) / 1000, $ez / 1000, 0.0032); if (-not $ku) { throw 'flanş üst kenarı yok' }
    $ds = GB-Daire @($ex, ($yF + 1), $ez) 3.6 'X' 'Z' 'Sap' 'Cap' -konumsuz
    GB-Iliski @($ds, $ku) 'sgCONCENTRIC'
    GB-Kapat 'Sap Taslağı'
    $f = [Sw]::Extrude($doc, 0, 0.016655); Name-Feature $f 'Sap'; [void][Sw]::RenameDim($doc, 'D1@Sap', 'SapBoy')
    GB-UnsurDenetle $f 'Sap'
    GB-KutuDenetle @(($ex - 3.2), 13.345, ($ez - 3.2), ($ex + 3.2), 31.3, ($ez + 3.2)) 'Sap'
    $V3 = GB-HacimDenetle ($V2 + [math]::PI * 1.8 * 1.8 * 16.655) 'Sap' 0.01

    # D3 Sap Ucu Radyusu R1.5
    $kt = [Sw]::FindCircularEdge($doc, $ex / 1000, 0.0313, $ez / 1000, 0.0018); if (-not $kt) { throw 'sap üst kenarı yok' }
    Clear-Sel; [Sw]::SelMarked($doc, $kt, $false, 0)
    $f = [Sw]::Fillet($fm, 0.0015); Name-Feature $f 'Sap Ucu Radyusu R1.5'; Clear-Sel; [void][Sw]::RenameDim($doc, 'D1@Sap Ucu Radyusu R1.5', 'SapUcR')
    GB-UnsurDenetle $f 'Sap Ucu Radyusu R1.5'
    $Rr = 1.5; $rc = 1.8 - $Rr * (10 - 3 * [math]::PI) / (12 - 3 * [math]::PI)
    $V4 = GB-HacimDenetle ($V3 - 2 * [math]::PI * $rc * (1 - [math]::PI / 4) * $Rr * $Rr) 'Sap Ucu Radyusu' 0.01
    GB-KutuDenetle @(-2.53, 13.345, -5.613, 3.87, 31.3, 0.787) 'DPI Tuşu (şartname kutusu)'

    # Malzeme: PLA kütüphanede yok → PET (vekil)
    [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'PET')
    $mid = [string][Sw]::Get($doc, 'MaterialIdName'); Write-Host "  malzeme: $mid"
    if ($mid -notlike '*|PET|*') { [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'ABS'); $mid = [string][Sw]::Get($doc, 'MaterialIdName'); Write-Host "  PET yok, ABS: $mid" }

    # Tasarım amacı testi: FlansX 0.67 → 1.67 (halka, sap ve radyus eksenle birlikte kaymalı), geri al
    $dm = [Sw]::Call($doc, 'Parameter', 'FlansX@Flanş Taslağı'); [void][Sw]::Call($dm, 'SetSystemValue3', 0.00167, 1, $null); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $k = GB-Kutu; $hata = [string][Yuzey]::HataliUnsurlar($doc); $Vt = [Sw]::Hacim($doc)
    Write-Host ("  amaç testi FlansX 1.67: x {0:0.###}…{1:0.###} (beklenen −1.53…4.87), hacim {2:0.###}, hatalı unsur '{3}'" -f $k[0], $k[3], $Vt, $hata)
    $ok = ([math]::Abs($k[0] + 1.53) -lt 1e-3) -and ([math]::Abs($k[3] - 4.87) -lt 1e-3) -and ([math]::Abs($Vt - $V4) -lt 1e-3) -and ($hata -eq 'yok')
    [void][Sw]::Call($dm, 'SetSystemValue3', 0.00067, 1, $null); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    if (-not $ok) { throw 'amaç testi başarısız' }
    GB-KutuDenetle @(-2.53, 13.345, -5.613, 3.87, 31.3, 0.787) 'geri dönüş'

    $k = GB-Kutu; $tr = [Globalization.CultureInfo]::GetCultureInfo('tr-TR')
    $boyut = (@(($k[3]-$k[0]), ($k[4]-$k[1]), ($k[5]-$k[2])) | ForEach-Object { ([math]::Round($_, 1)).ToString('0.#', $tr) }) -join 'x'
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'PLA'), @('Adet', '1'), @('Boyut', $boyut), @('Revizyon', '0'))) { [void][Sw]::SetProp($cpm, $kv[0], $kv[1]) }
    $kcpm = [Sw]::Get([Sw]::Call($doc, 'GetActiveConfiguration'), 'CustomPropertyManager')
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if (@([Sw]::Call($kcpm, 'GetNames')) -contains $ad) { [void][Sw]::Call($kcpm, 'Delete2', $ad) } }
    [void][Sw]::SetProp($kcpm, 'Tanım', 'DPI tuşu: kapak ucu R1.5 + Ø3.6 sap + tutucu flanş Ø6.4, dur halkası')
    Write-Host "  Boyut = $boyut"
    Clear-Sel; [void][Sw]::SelectById($doc, 'Flanş Düzlemi', 'PLANE', $false); [void][Sw]::Call($doc, 'BlankRefGeom'); Clear-Sel

    Write-Host '--- Kontrol Rapor3($doc,$false,$true) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $false, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' }) -join "`n")
    $var = Var-Olan 'DPI Tuşu' 'SLDPRT'; if ($var) { throw "kayıttan hemen önce aynı adlı dosya çıktı: $var" }
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod DPI Tuşu.SLDPRT"
    Kaydet; $kaydedildi = $true
    $fi = Get-Item -LiteralPath $script:yol; Write-Host "  dosya $($fi.Name) $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count), hacim $([Sw]::Hacim($doc)), kesin kutu $(GB-KutuMetni)"
    Write-Host "  ağaç: $((Agac) -join ' | ')"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if (-not $kaydedildi -and $baslik) { try { [void][Sw]::Call($script:doc, 'InsertSketch2', $true) } catch {}; try { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "kaydedilmemiş '$baslik' kapatıldı" } catch {} }
    throw
} finally { Birak-Kilit }
