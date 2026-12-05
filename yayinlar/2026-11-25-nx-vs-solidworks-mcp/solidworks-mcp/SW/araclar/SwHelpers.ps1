# SolidWorks modelleme yardımcıları (PowerShell). Kullanım:  . 'C:\Claude SolidWorks Örnekleri\_araçlar\SwHelpers.ps1'
# Tüm koordinatlar mm cinsinden MODEL koordinatıdır; taslak koordinatına dönüşüm burada yapılır.
Add-Type -Path 'C:\Claude SolidWorks Örnekleri\_araçlar\SwCom.cs'
$script:app = [Sw]::App()
$script:doc = [Sw]::Get($script:app, 'ActiveDoc')
$script:sk  = $null

# Başlığa göre açık belgeyi bulur ve $doc yapar (ActiveDoc'a güvenmeden). Belgeyi ETKİNLEŞTİRMEZ (501-03-015'te etkin belge başkasınınkiydi);
# etkinleştirmek gerekiyorsa (STL/STEP dışa aktarma) eski ActivateDoc kullan (ortam-ve-baglanti.md "Belge seçimi").
function Use-Doc([string]$title) {
    $d = [Sw]::Call($script:app, 'GetFirstDocument')
    while ($d) { if ([Sw]::Call($d, 'GetTitle') -eq $title) { break }; $d = [Sw]::Call($d, 'GetNext') }
    if (-not $d) { throw "Acik belge yok: $title" }
    $e = 0; $pm = New-Object Reflection.ParameterModifier 4; $pm[3] = $true
    try { [void]$script:app.GetType().InvokeMember('ActivateDoc3', [Reflection.BindingFlags]::InvokeMethod, $null, $script:app, @($title, $false, 0, $e), @($pm), $null, $null) } catch { } # TYPE_E_ELEMENTNOTFOUND fırlatır ve etkinleştirmez (501-03-015); zararsız deneme
    $script:doc = $d
}
function Clear-Sel { [void][Sw]::Call($script:doc, 'ClearSelection2', $true) }

# Model noktası (mm) -> aktif taslak 2B (metre)
function SkPt([double]$x, [double]$y, [double]$z) { $p = [Sw]::ToSketch($script:app, $script:sk, $x/1000, $y/1000, $z/1000); return @($p[0], $p[1]) }

function Open-SketchOnPlane([string]$plane) {
    Clear-Sel; if (-not [Sw]::SelectById($script:doc, $plane, 'PLANE', $false)) { throw "Duzlem yok: $plane" }
    [void][Sw]::Call($script:doc, 'InsertSketch2', $true); $script:sk = [Sw]::Call($script:doc, 'GetActiveSketch2'); if (-not $script:sk) { throw 'Taslak acilmadi' }
}
function Open-SketchOnFace([double]$nx, [double]$ny, [double]$nz, [double]$dMm) {
    Clear-Sel; if (-not [Sw]::SelectPlanarFace($script:doc, $nx, $ny, $nz, $dMm/1000, $false)) { throw "Yuz yok: n=($nx,$ny,$nz) d=$dMm" }
    [void][Sw]::Call($script:doc, 'InsertSketch2', $true); $script:sk = [Sw]::Call($script:doc, 'GetActiveSketch2'); if (-not $script:sk) { throw 'Taslak acilmadi' }
}
# Aynı düzlemde birden çok yüz varsa: (px,py,pz) noktasını içeren yüz (mm).
function Open-SketchOnFaceAt([double]$nx, [double]$ny, [double]$nz, [double]$dMm, [double]$px, [double]$py, [double]$pz) {
    Clear-Sel; if (-not [Sw]::SelectPlanarFaceAt($script:doc, $nx, $ny, $nz, $dMm/1000, $px/1000, $py/1000, $pz/1000, $false)) { throw "Yuz yok: n=($nx,$ny,$nz) d=$dMm p=($px,$py,$pz)" }
    [void][Sw]::Call($script:doc, 'InsertSketch2', $true); $script:sk = [Sw]::Call($script:doc, 'GetActiveSketch2'); if (-not $script:sk) { throw 'Taslak acilmadi' }
}
# Taslağı kapatır, yeni taslak unsurunu adlandırıp seçili bırakır.
function Close-Sketch([string]$name) {
    [void][Sw]::Call($script:doc, 'InsertSketch2', $true)
    $last = $null; $f = [Sw]::Call($script:doc, 'FirstFeature'); while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -eq 'ProfileFeature') { $last = $f }; $f = [Sw]::Call($f, 'GetNextFeature') }
    [Sw]::Set($last, 'Name', $name); Clear-Sel; [void][Sw]::SelectById($script:doc, $name, 'SKETCH', $false); $script:sk = $null
}
function Sk-Status { [Sw]::Call($script:sk, 'GetConstrainedStatus') }

# Varlık çizimi (model mm)
function Sk-Circle([double]$cx, [double]$cy, [double]$cz, [double]$dia) { $c = SkPt $cx $cy $cz; [Sw]::Call([Sw]::Get($script:doc, 'SketchManager'), 'CreateCircleByRadius', $c[0], $c[1], 0.0, $dia/2000) }
function Sk-CenterRect([double]$cx, [double]$cy, [double]$cz, [double]$hx, [double]$hy, [double]$hz) { $c = SkPt $cx $cy $cz; $k = SkPt ($cx+$hx) ($cy+$hy) ($cz+$hz); [void][Sw]::Call([Sw]::Get($script:doc, 'SketchManager'), 'CreateCenterRectangle', $c[0], $c[1], 0.0, $k[0], $k[1], 0.0) }
function Sk-Line($a, $b) { $p = SkPt $a[0] $a[1] $a[2]; $q = SkPt $b[0] $b[1] $b[2]; [Sw]::Call([Sw]::Get($script:doc, 'SketchManager'), 'CreateLine', $p[0], $p[1], 0.0, $q[0], $q[1], 0.0) }

# Seçim: SketchSegment / SketchPoint nesnesi veya 'ORIGIN'
function Sel-Items($items) {
    Clear-Sel; $first = $true
    foreach ($i in $items) { if ($i -is [string] -and $i -eq 'ORIGIN') { [void][Sw]::SelectById($script:doc, 'Point1@Orijin', 'EXTSKETCHPOINT', (-not $first)) } else { [Sw]::Sel($i, (-not $first)) }; $first = $false }
}
function Rel($items, [string]$rel) { Sel-Items $items; [void][Sw]::Call($script:doc, 'SketchAddConstraints', $rel); Clear-Sel }

# Ölçü: tip 'n' (normal), 'h' (yatay), 'v' (dikey). Yer (model mm). $diametric çap gösterimi.
function Dim($items, [string]$type, [double]$px, [double]$py, [double]$pz, [switch]$diametric) {
    $old = [Sw]::Call($script:app, 'GetUserPreferenceToggle', 10); [void][Sw]::Call($script:app, 'SetUserPreferenceToggle', 10, $false)
    Sel-Items $items; $p = SkPt $px $py $pz
    $m = @{ n = 'AddDimension2'; h = 'AddHorizontalDimension2'; v = 'AddVerticalDimension2' }[$type]
    $d = [Sw]::Call($script:doc, $m, $p[0], $p[1], 0.0)
    if ($d -and $diametric) { [Sw]::Set($d, 'Diametric', $true) }
    Clear-Sel; [void][Sw]::Call($script:app, 'SetUserPreferenceToggle', 10, $old)
    if (-not $d) { throw "Olcu OLUSMADI ($m)" }
    return [string](([Sw]::Get([Sw]::Call($d, 'GetDimension2', 0), 'Name')))
}
function Rename-Dim([string]$owner, [string]$old, [string]$new) { [void][Sw]::RenameDim($script:doc, "$old@$owner", $new) }
function Name-Feature($feat, [string]$name) { if (-not $feat) { throw "Unsur OLUSMADI: $name" }; [Sw]::Set($feat, 'Name', $name) }
# Model eksenindeki (X/Y/Z) bir kaydırmanın taslakta yatay mı dikey mi olduğunu döndürür: 'h' veya 'v'.
function AxisType([string]$axis) {
    $o = SkPt 0 0 0; $v = @{ X = @(10,0,0); Y = @(0,10,0); Z = @(0,0,10) }[$axis]; $p = SkPt $v[0] $v[1] $v[2]
    if ([math]::Abs($p[0]-$o[0]) -gt [math]::Abs($p[1]-$o[1])) { 'h' } else { 'v' }
}
# Taslaktaki, verilen model noktasına (mm) en yakın taslak noktası.
function PointAt([double]$x, [double]$y, [double]$z) {
    $t = SkPt $x $y $z; $best = $null; $bd = 1e9
    foreach ($p in @([Sw]::Call($script:sk, 'GetSketchPoints2'))) { $d = [math]::Abs([Sw]::Num($p,'X')-$t[0]) + [math]::Abs([Sw]::Num($p,'Y')-$t[1]); if ($d -lt $bd) { $bd = $d; $best = $p } }
    return $best
}
# Merkez dikdörtgenin dört kenar çizgisi (yardımcı olmayanlar) ve köşegenleri.
function RectLines { @(Segs | Where-Object { [Sw]::Call($_,'GetType') -eq 0 -and -not [Sw]::Get($_,'ConstructionGeometry') }) }
# (2026-11-22 akşam, test seti 2 Y6) Gövdesiz parçada GetMassProperties null döner (106-06-007); önceden 'null dizi' hatası veriyordu, şimdi uyarı yazıp
# NaN döner ([Sw]::Hacim gibi). 0 döndürmez: bütün gövdeyi kaldıran kesimde "hacim azaldı" denetimi sessizce geçerdi; NaN ile her karşılaştırma yanlıştır.
function Vol { $mp = [Sw]::Call($script:doc, 'GetMassProperties'); if ($null -eq $mp) { Write-Host 'Vol: GetMassProperties null (gövde yok?); NaN'; return [double]::NaN }; [math]::Round($mp[3]*1e9, 2) }
function Segs { @([Sw]::Call($script:sk, 'GetSketchSegments')) }

# (Eklendi 2026-11-22, 114-01-005 testindeki Bekle-SW / Ac-Belge; o adlar test betiklerinde kullanıldığı için burada farklı adlar.)
# Başka bir oturum SolidWorks'ü yeniden başlatınca açık belge kapanabilir (112-01-102, 114-01-005). Kilidi aldıktan SONRA:
#   Wait-SW; Ensure-Doc '<tam yol>.SLDPRT'
# SolidWorks kapalı olabilirse: $ErrorActionPreference = 'SilentlyContinue'; . SwHelpers.ps1; $ErrorActionPreference = 'Stop'; Wait-SW; Ensure-Doc '<yol>'.
# Stop'u geri almazsan sonraki hatalar sessizce yutulur; 'Stop' açıkken SW kapalıysa yükleme 4. satırda durur ve Wait-SW tanımlanmaz.
# SolidWorks çalışmıyorsa başlatır; ROT'ta görünene kadar bekler (süreç var ama ROT'ta yoksa da bekler) ve $app'i yeniler.
function Wait-SW([int]$beklemeDk = 5) {
    $basladi = $false
    if (-not (Get-Process SLDWORKS -ErrorAction SilentlyContinue)) {
        Start-Process 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\SLDWORKS.exe' | Out-Null; $basladi = $true; Write-Host 'SolidWorks başlatıldı'
    }
    $t0 = Get-Date; $a = $null
    while ($true) {
        try { $a = [Sw]::App() } catch { $a = $null }
        if ($a) { break }
        if (((Get-Date) - $t0).TotalMinutes -gt $beklemeDk) { throw "SolidWorks $beklemeDk dk içinde ROT'ta görünmedi" }
        Start-Sleep -Seconds 5
    }
    if ($basladi -or ((Get-Date) - $t0).TotalSeconds -gt 6) { Start-Sleep -Seconds 10 }
    $script:app = $a
}
# Belge açık değilse diskten açar (parça/montaj/resim uzantıdan), sonra Use-Doc. Yalnız Write-Host yazar, değer döndürmez.
function Ensure-Doc([string]$yol) {
    $baslik = [IO.Path]::GetFileName($yol)
    $d = [Sw]::Call($script:app, 'GetFirstDocument'); $var = $false
    while ($d) { if ([Sw]::Call($d, 'GetTitle') -eq $baslik) { $var = $true; break }; $d = [Sw]::Call($d, 'GetNext') }
    if (-not $var) {
        $tur = @{ '.sldprt' = 1; '.sldasm' = 2; '.slddrw' = 3 }[[IO.Path]::GetExtension($yol).ToLower()]
        if (-not $tur) { throw "bilinmeyen uzantı: $yol" }
        $od = [Sw]::Call($script:app, 'OpenDoc', $yol, $tur)
        if (-not $od) { throw "belge açılamadı: $yol" }
        Write-Host "belge diskten açıldı: $baslik ($((Get-Item -LiteralPath $yol).LastWriteTime))"
    }
    Use-Doc $baslik
}
