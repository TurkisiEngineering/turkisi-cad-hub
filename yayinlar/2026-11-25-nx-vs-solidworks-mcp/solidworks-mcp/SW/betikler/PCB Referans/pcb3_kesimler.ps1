# PCB Referans 3/3: M2 Delikleri Ø2.2 (Delik Sihirbazı), Göbek Deliği Ø3.6, Lens Kesiği; özellikler, amaç testi, düzlemleri gizle, Kontrol, kayıt.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-pcb3' 5 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $script:yol = Var-Olan 'PCB Referans' 'SLDPRT'; if (-not $script:yol) { throw 'PCB Referans dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc
    $agac0 = Agac; if ($agac0.Count -ne 18) { throw "beklenmeyen ağaç ($($agac0.Count)): $($agac0 -join ' | ')" }
    function GovdeHacmi([string]$ad) { $b = (GB-Govdeler) | Where-Object { [Sw]::Get($_, 'Name') -eq $ad }; return ([Sw]::Call($b, 'GetMassProperties', 1.0))[3] * 1e9 }
    $V0 = [Sw]::Hacim($doc); $Vsens0 = GovdeHacmi 'PMW3360 Sensörü'

    # 1. M2 Delikleri Ø2.2: Delik Sihirbazı, kart üst yüzünden tümünden
    $yU = 0.007445
    $h = [Delik]::Clearance2($doc, -0.02286, $yU, 0.028829, 'Ø2.2', 0.0022, 1, 0)
    Write-Host "  Clearance2 uyarı: '$([Delik]::Clearance2Uyari)'"
    $n = [Delik]::AddPoints($app, $doc, $h, [double[]]@(0.02286, $yU, 0.028829, -0.02286, $yU, -0.028829, 0.02286, $yU, -0.028829))
    Write-Host "  ek nokta: $n"
    $h = [Sw]::Call($doc, 'FeatureByName', ([Sw]::Get($h, 'Name')))
    Write-Host "  $([Delik]::Name2($h, 'M2 Delikleri Ø2.2'))"
    $skf = [Delik]::PositionSketch($h)
    Clear-Sel; [void][Sw]::Call($skf, 'Select2', $false, 0); [void][Sw]::Call($doc, 'EditSketch')
    $script:sk = [Sw]::Call($doc, 'GetActiveSketch2'); $script:skm = [Sw]::Get($doc, 'SketchManager')
    $nk = @([Sw]::Call($script:sk, 'GetSketchPoints2'))
    if ($nk.Count -ne 4) { throw "konum noktası $($nk.Count)" }
    $kose = @{}
    foreach ($p in $nk) { $m = [Sw]::SketchToModel($script:sk, [Sw]::Num($p, 'X'), [Sw]::Num($p, 'Y')); $kose[('{0}{1}' -f ([math]::Sign($m[0])), ([math]::Sign($m[2])))] = $p }
    Write-Host "  köşeler: $($kose.Keys -join ' ')"
    $tX = GB-Tur 'X'; $tZ = GB-Tur 'Z'
    $hiza = @{ h = 'sgHORIZONTALPOINTS2D'; v = 'sgVERTICALPOINTS2D' }
    # aynı z'deki çiftler model X boyunca → taslakta $tX yönünde: aynı v (yatay hiza) gerekir
    $zHiza = if ($tX -eq 'h') { 'sgHORIZONTALPOINTS2D' } else { 'sgVERTICALPOINTS2D' }
    $xHiza = if ($tX -eq 'h') { 'sgVERTICALPOINTS2D' } else { 'sgHORIZONTALPOINTS2D' }
    GB-Iliski @($kose['-11'], $kose['11']) $zHiza
    GB-Iliski @($kose['-1-1'], $kose['1-1']) $zHiza
    GB-Iliski @($kose['-11'], $kose['-1-1']) $xHiza
    GB-Iliski @($kose['11'], $kose['1-1']) $xHiza
    GB-Olcu $kose['1-1'] $kose['-1-1'] $tX @(0, 7.445, -33) 45.72 'M2AraX'
    GB-Olcu $kose['11'] $kose['1-1'] $tZ @(27, 7.445, 0) 57.658 'M2AraZ'
    GB-OlcuOrijin $kose['1-1'] $tX @(11, 7.445, -26) 22.86 'M2X'
    GB-OlcuOrijin $kose['1-1'] $tZ @(20, 7.445, -14) 28.829 'M2Z'
    $st = Sk-Status; [void][Sw]::Call($doc, 'InsertSketch2', $true); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    if ($st -ne 3) { throw "M2 konum taslağı durum $st" }
    $h = [Sw]::Call($doc, 'FeatureByName', 'M2 Delikleri Ø2.2')
    GB-UnsurDenetle $h 'M2 Delikleri Ø2.2'
    Write-Host "  $([Delik]::Tanim2($h))"
    $V1 = GB-HacimDenetle ($V0 - 4 * [math]::PI * 1.1 * 1.1 * 1.595) 'M2 Delikleri' 0.05

    # 2. Göbek Deliği Ø3.6 (EC10E içi boş mil; iç çap → Kes-Ekstrüzyon, §4)
    GB-Ac 'Göbek Düzlemi'
    $dg = GB-Daire @(-15.39, 14.445, -17.693) 3.6 'Y' 'Z' 'GobekDelik' -konumsuz
    $ke = [Sw]::FindCircularEdge($doc, -0.01539, 0.014445, -0.017693, 0.0026); if (-not $ke) { throw 'göbek kenarı yok' }
    GB-Iliski @($dg, $ke) 'sgCONCENTRIC'
    GB-Kapat 'Göbek Deliği Taslağı'
    $f = [Sw]::Cut($doc, 0, 0.008, $false)
    $Vb = 126.2 # yaklaşık: göbek 81.43 + EC10E kutusu 44.79
    if (-not $f -or ([Sw]::Hacim($doc) -gt $V1 - 100)) {
        if ($f) { Clear-Sel; [void][Sw]::Call($f, 'Select2', $false, 0); [void][Sw]::Call([Sw]::Get($doc, 'Extension'), 'DeleteSelection2', 0) }
        Clear-Sel; [void][Sw]::SelectById($doc, 'Göbek Deliği Taslağı', 'SKETCH', $false)
        $f = [Sw]::Cut($doc, 0, 0.008, $true); Write-Host '  göbek deliği ters yönde yeniden'
    }
    Name-Feature $f 'Göbek Deliği Ø3.6'; [void][Sw]::RenameDim($doc, 'D1@Göbek Deliği Ø3.6', 'GobekDelikBoy')
    GB-UnsurDenetle $f 'Göbek Deliği Ø3.6'
    $Vbek = [math]::PI * 1.8 * 1.8 * (8.0 + 4.4)
    $V2 = GB-HacimDenetle ($V1 - $Vbek) 'Göbek Deliği' 0.05

    # 3. Lens Kesiği 8.6 × 17.26, merkez (0, 11.657): kart altından yalnız kart kalınlığı kadar (tümünden sensör gövdesini de keserdi)
    GB-Ac 'Kart Düzlemi'
    $yK = 5.85
    [void](GB-Dikdortgen @(@(-4.3, $yK, 3.027), @(4.3, $yK, 3.027), @(4.3, $yK, 20.287), @(-4.3, $yK, 20.287)) 'X' 'Z' 'Lens' 'En' 'Boy')
    GB-Kapat 'Lens Kesiği Taslağı'
    $f = [Sw]::Cut($doc, 0, 0.001595, $true)
    if (-not $f -or [math]::Abs(([Sw]::Hacim($doc)) - ($V2 - 236.755)) -gt 0.05) {
        if ($f) { Clear-Sel; [void][Sw]::Call($f, 'Select2', $false, 0); [void][Sw]::Call([Sw]::Get($doc, 'Extension'), 'DeleteSelection2', 0) }
        Clear-Sel; [void][Sw]::SelectById($doc, 'Lens Kesiği Taslağı', 'SKETCH', $false)
        $f = [Sw]::Cut($doc, 0, 0.001595, $false); Write-Host '  lens kesiği ters yönde yeniden'
    }
    Name-Feature $f 'Lens Kesiği'; [void][Sw]::RenameDim($doc, 'D1@Lens Kesiği', 'LensKesikDerinlik')
    GB-UnsurDenetle $f 'Lens Kesiği'
    $V3 = GB-HacimDenetle ($V2 - 8.6 * 17.26 * 1.595) 'Lens Kesiği' 0.05
    $Vs = GovdeHacmi 'PMW3360 Sensörü'; Write-Host ("  sensör gövdesi hacmi {0:0.###} (önce {1:0.###})" -f $Vs, $Vsens0); if ([math]::Abs($Vs - $Vsens0) -gt 0.001) { throw 'lens kesiği sensör gövdesini kesti' }
    GB-KutuDenetle @(-24.892, 5.85, -30.861, 24.892, 23.985, 30.861) 'Kesimler sonrası'

    # Tasarım amacı testi: KartEn 49.784 → 51.784 (iki yana 1 mm; çentik ortada kalmalı), geri al
    $dm = [Sw]::Call($doc, 'Parameter', 'KartEn@Kart Taslağı'); [void][Sw]::Call($dm, 'SetSystemValue3', 0.051784, 1, $null); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $kb = (GB-Govdeler) | Where-Object { [Sw]::Get($_, 'Name') -eq 'Kart' }; $bx = [Sw]::Call($kb, 'GetBodyBox')
    Write-Host ("  amaç testi KartEn 51.784: kart x {0:0.###}…{1:0.###} (beklenen ±25.892)" -f ($bx[0]*1000), ($bx[3]*1000))
    $ok = ([math]::Abs($bx[0]*1000 + 25.892) -lt 1e-3 -and [math]::Abs($bx[3]*1000 - 25.892) -lt 1e-3)
    [void][Sw]::Call($dm, 'SetSystemValue3', 0.049784, 1, $null); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    if (-not $ok) { throw 'amaç testi başarısız' }
    [void](GB-HacimDenetle $V3 'geri dönüş' 0.01)

    # Özellikler (dosya düzeyi) + Tanım (konfigürasyon); SW malzemesi atanmaz (referans, basılmaz)
    $k = GB-Kutu; $tr = [Globalization.CultureInfo]::GetCultureInfo('tr-TR')
    $boyut = (@(($k[3]-$k[0]), ($k[4]-$k[1]), ($k[5]-$k[2])) | ForEach-Object { ([math]::Round($_, 1)).ToString('0.#', $tr) }) -join 'x'
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'Referans (basılmaz)'), @('Adet', '1'), @('Boyut', $boyut), @('Revizyon', '0'))) { [void][Sw]::SetProp($cpm, $kv[0], $kv[1]) }
    $kcpm = [Sw]::Get([Sw]::Call($doc, 'GetActiveConfiguration'), 'CustomPropertyManager')
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if (@([Sw]::Call($kcpm, 'GetNames')) -contains $ad) { [void][Sw]::Call($kcpm, 'Delete2', $ad) } }
    [void][Sw]::SetProp($kcpm, 'Tanım', 'Fare PCB referansı: kart + yer kaplama gövdeleri (basılmaz)')
    Write-Host "  Boyut = $boyut"

    # Ofset düzlemleri gizle
    foreach ($pl in @('Kart Düzlemi', 'Bileşen Düzlemi', 'Plunger Düzlemi', 'Dupont Düzlemi', 'Göbek Düzlemi')) { Clear-Sel; [void][Sw]::SelectById($doc, $pl, 'PLANE', $false); [void][Sw]::Call($doc, 'BlankRefGeom') }
    Clear-Sel

    Write-Host '--- Kontrol Rapor3($doc,$false,$true) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $false, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' }) -join "`n")
    Write-Host '--- Kontrol Rapor3($doc,$true,$true) (ayrı gövdeler beklenen) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $true, $true) -split "`n" | Select-Object -First 3) -join "`n")
    Kaydet
    $fi = Get-Item -LiteralPath $script:yol; Write-Host "  dosya $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count), hacim $([Sw]::Hacim($doc))"
    Write-Host "  kesin kutu $(GB-KutuMetni)"
    Write-Host "  ağaç: $((Agac) -join ' | ')"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    try { $bb = [string][Sw]::Call($script:doc, 'GetTitle'); if ($bb -like '261125-* PCB Referans*') { try { [void][Sw]::Call($script:doc, 'InsertSketch2', $true) } catch {}; [void][Sw]::Call($app, 'CloseDoc', $bb); Write-Host "kaydedilmemiş değişikliklerle '$bb' kapatıldı (disk sürümü korunur)" } } catch {}
    throw } finally { Birak-Kilit }
