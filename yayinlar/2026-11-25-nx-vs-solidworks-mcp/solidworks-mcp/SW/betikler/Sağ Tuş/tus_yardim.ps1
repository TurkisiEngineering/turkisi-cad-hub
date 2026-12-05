# Sağ / Sol Tuş betiklerinin yardımcıları (şartname §4, sürüm 3.1). ortak.ps1'den SONRA dot-source edilir (kilit içinde).
# Önce $script:Taraf = 'Sag' | 'Sol' atanmış olmalı. Sol tuş sağın Sağ Düzlem aynasıdır: her x işaret değiştirir ($script:S).
# Alt Kabuk yardımcılarını (yardim.ps1: Dikdortgen, Olcu, Bagla, Adim-Denetle ...) ve Üst Kabuk yardımcılarından seçilenleri yükler.
. 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
$script:tusKlasor = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Sağ Tuş'
$script:BEK = Get-Content -LiteralPath "$($script:tusKlasor)\tus_beklenen.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$script:inv = [Globalization.CultureInfo]::InvariantCulture
function F([string]$bic) { return [string]::Format($script:inv, $bic, $args) }
if ($script:Taraf -eq 'Sag') { $script:S = 1.0; $script:tusAd = 'Sağ Tuş'; $script:tusTanim = 'Fare sağ ana tuşu (kabukla aynı dış yüzey; menteşe kulakları, nub, strok durdurucu, üst dur dili), 3B baskı' }
elseif ($script:Taraf -eq 'Sol') { $script:S = -1.0; $script:tusAd = 'Sol Tuş'; $script:tusTanim = 'Fare sol ana tuşu (sağ tuşun Sağ Düzlem aynası; menteşe kulakları, nub, strok durdurucu, üst dur dili), 3B baskı' }
else { throw "Taraf 'Sag' ya da 'Sol' olmalı: '$($script:Taraf)'" }
$script:SOL = ($script:S -lt 0)

# Tasarım sabitleri (olculer.json 'tus'; Strok ve PlungerBosluk şartname §0.2 global değişkenleri; tus3'te denkleme bağlanır)
$script:STROK = 0.9; $script:PLB = 0.2
$script:PIM_Z = 18.0; $script:PIM_Y = 33.0
$script:NUB_X = 19.05; $script:NUB_Z = -22.063; $script:NUB_CAP = 2.5; $script:NUB_Y = 13.445 + $script:PLB; $script:NUB_UST = 21.15
$script:DUR_X = 19.05; $script:DUR_Z = -17.5; $script:DUR_CAP = 3.0; $script:DUR_UST = 22.25
$script:DUR_Y = 12.445 + $script:STROK * ($script:PIM_Z + [math]::Abs($script:DUR_Z) + $script:DUR_CAP / 2) / ($script:PIM_Z + [math]::Abs($script:NUB_Z))
$script:KUL_IC_X = 11.3; $script:KUL_DIS_X = 17.2; $script:KUL_T = 2.0; $script:KUL_Z0 = 16.0; $script:KUL_Z1 = 20.0; $script:KUL_Y0 = 31.0; $script:KUL_Y1 = 37.3
$script:DELIK_CAP = 2.0; $script:DELIK_DER = 7.9
$script:TUS_OFS = 3.35; $script:TUS_ON_R = 76.65; $script:TUS_KOSE_R = 9.65; $script:TUS_IC_X = 7.95; $script:TUS_ARKA_Z = 20.0
$script:DUR_DUZ_Y = 14.77; $script:BAG_IC_R = 75.85; $script:BAG_DIS_R = 76.45; $script:DIL_UC_R = 77.55; $script:DIL_X0 = 13.0; $script:DIL_X1 = 19.0
$script:BAG_BOY = 3.93; $script:DIL_T = 1.0
$script:KUTU39 = @(-32, 2.4, -48, 32, 39, 74)
if ([math]::Abs($script:DUR_Y - $script:BEK.DUR_Y) -gt 1e-9) { throw "DUR_Y betik/beklenen farklı: $($script:DUR_Y) / $($script:BEK.DUR_Y)" }

# Tuş belgesini tam YOLuyla aç ve doğrula (aynı adlı başka proje belgesine dokunmamak için yol eşlemesi).
function TUS-Ac {
    $script:yol = Var-Olan $script:tusAd 'SLDPRT'; if (-not $script:yol) { throw "$($script:tusAd) dosyası yok (önce tus1)" }
    Ensure-Doc $script:yol
    $pn = [string][Sw]::Call($script:doc, 'GetPathName')
    if ($pn -ne $script:yol) { throw "açılan belge yolu farklı: '$pn' ≠ '$($script:yol)'" }
    return [string][Sw]::Call($script:doc, 'GetTitle')
}
# Hata durumunda: tuş belgesini (tam yol eşlemesiyle) kaydetmeden kapatır; diskteki son kayıt korunur.
function TUS-Hata-Kapat {
    try {
        $yolK = Var-Olan $script:tusAd 'SLDPRT'; if (-not $yolK) { return }
        $d = [Sw]::Call($script:app, 'GetFirstDocument')
        while ($d) {
            if ([string][Sw]::Call($d, 'GetPathName') -eq $yolK) { $t = [string][Sw]::Call($d, 'GetTitle'); if ($t.Trim() -ne '') { [void][Sw]::Call($script:app, 'CloseDoc', $t); Write-Host "kaydedilmeden kapatıldı (diskteki son kayıt korunur): $t" }; return }
            $d = [Sw]::Call($d, 'GetNext')
        }
    } catch { Write-Host "TUS-Hata-Kapat: $_" }
}
# Yayın kısa ortası (model mm): merkez (cx, cz), yarıçap, iki uç (x, y, z); y sabit.
function YayOrtaXZ([double]$cx, [double]$cz, [double]$r, $a, $b, [double]$y) {
    $ta = [math]::Atan2($a[2] - $cz, $a[0] - $cx); $tb = [math]::Atan2($b[2] - $cz, $b[0] - $cx); $d = $tb - $ta
    while ($d -gt [math]::PI) { $d -= 2 * [math]::PI }; while ($d -lt -[math]::PI) { $d += 2 * [math]::PI }
    $t = $ta + $d / 2; return @(($cx + $r * [math]::Cos($t)), $y, ($cz + $r * [math]::Sin($t)))
}
# Bir taslak unsurunun segmentleri: ad, tip (0 çizgi, 1 yay), yay merkezi / uçlar MODEL mm.
function Taslak-Segmentleri([string]$taslakAdi) {
    $f = [Sw]::Call($script:doc, 'FeatureByName', $taslakAdi); if (-not $f) { throw "taslak yok: $taslakAdi" }
    $sk = [Sw]::Call($f, 'GetSpecificFeature2'); $l = @()
    foreach ($s in @([Sw]::Call($sk, 'GetSketchSegments'))) {
        $tip = [int][Sw]::Call($s, 'GetType'); $e = @{ Ad = [string][Sw]::Call($s, 'GetName'); Tip = $tip; Yapi = [bool][Sw]::Get($s, 'ConstructionGeometry') }
        $p = [Sw]::Call($s, 'GetStartPoint2'); $q = [Sw]::Call($s, 'GetEndPoint2')
        $mp = [Sw]::SketchToModel($sk, [Sw]::Num($p, 'X'), [Sw]::Num($p, 'Y')); $mq = [Sw]::SketchToModel($sk, [Sw]::Num($q, 'X'), [Sw]::Num($q, 'Y'))
        $e.Bas = @(($mp[0] * 1000), ($mp[1] * 1000), ($mp[2] * 1000)); $e.Son = @(($mq[0] * 1000), ($mq[1] * 1000), ($mq[2] * 1000))
        if ($tip -eq 1) { $c = [Sw]::Call($s, 'GetCenterPoint2'); $mc = [Sw]::SketchToModel($sk, [Sw]::Num($c, 'X'), [Sw]::Num($c, 'Y')); $e.Merkez = @(($mc[0] * 1000), ($mc[1] * 1000), ($mc[2] * 1000)) }
        $l += $e
    }
    return , $l
}
function Yay-Adi($segler, [double]$x, [double]$z) {
    foreach ($e in $segler) { if ($e.Tip -eq 1 -and [math]::Abs($e.Merkez[0] - $x) -lt 0.01 -and [math]::Abs($e.Merkez[2] - $z) -lt 0.01) { return $e.Ad } }
    throw "yay bulunamadı: merkez ($x, $z)"
}
# Kontur (Gövde Kütüğü Taslağı) segment adları: ön yay, bu taraftaki köşe yayı ve yan doğru
function Kontur-Adlari {
    $sg = Taslak-Segmentleri 'Gövde Kütüğü Taslağı'
    $on = Yay-Adi $sg 0 32; $kose = Yay-Adi $sg ($script:S * 17.048) -32.795
    $yan = ($sg | Where-Object { $_.Tip -eq 0 -and -not $_.Yapi -and ($script:S * $_.Bas[0]) -gt 25 -and ($script:S * $_.Son[0]) -gt 25 } | Select-Object -First 1).Ad
    if (-not $yan) { throw 'yan doğru bulunamadı' }
    return @{ On = $on; Kose = $kose; Yan = $yan }
}
function Adim([string]$ad, [double]$V0, [double]$d, [double]$tolOran, [double]$tolMutlak, $kutu) {
    $tol = [math]::Abs($d) * $tolOran + $tolMutlak
    return (Adim-Denetle $ad ($V0 + $d) $tol $kutu)
}
# Kesin kutu denetimi: beklenen [x0,y0,z0,x1,y1,z1] mm, tolerans dizisi (6) mm
function Kutu-Denetle([string]$ad, $bek, $tol) {
    $k = [Yuzey]::KesinKutu($script:doc, 0); if ($null -eq $k) { throw "[$ad] kesin kutu yok" }
    $m = @(); for ($i = 0; $i -lt 6; $i++) { if ([math]::Abs($k[$i] * 1000 - $bek[$i]) -gt $tol[$i]) { $m += (F 'kutu[{0}] {1:0.###} ≠ {2:0.###} (±{3})' $i ($k[$i] * 1000) $bek[$i] $tol[$i]) } }
    Write-Host ("  [{0}] kesin kutu X {1:0.###}…{2:0.###} Y {3:0.###}…{4:0.###} Z {5:0.###}…{6:0.###}" -f $ad, ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000))
    if ($m.Count -gt 0) { throw "KUTU DENETİMİ KALDI [$ad]: $($m -join '; ')" }
    return $k
}
# Tuşun beklenen kesin kutusu (T7 sonrası): x iç kenar … yan doğru (z 20'de), y durdurucu altı … üst, z ön yay (iç kenarda) … arka kenar
function Tus-Kutu([double]$zMin, [double]$yUst) {
    $x0 = $script:TUS_IC_X; $x1 = $script:BEK.x_max
    if ($script:SOL) { return @((-$x1), $script:DUR_Y, $zMin, (-$x0), $yUst, $script:TUS_ARKA_Z) }
    return @($x0, $script:DUR_Y, $zMin, $x1, $yUst, $script:TUS_ARKA_Z)
}
# Ekstrüzyon yönü denetimi: unsur yüzlerinin x kapsamı beklenen [x0, x1] (mm) ile ±0.01
function Yon-Denetle($f, [string]$ad, [double]$x0, [double]$x1) {
    $mn = $null; $mx = $null
    foreach ($yz in @([Sw]::Call($f, 'GetFaces'))) { $bx = [Sw]::Call($yz, 'GetBox'); if ($null -eq $mn -or $bx[0] -lt $mn) { $mn = $bx[0] }; if ($null -eq $mx -or $bx[3] -gt $mx) { $mx = $bx[3] } }
    Write-Host ("    {0} yüzleri x {1:0.###} … {2:0.###} (beklenen {3:0.###} … {4:0.###})" -f $ad, ($mn * 1000), ($mx * 1000), $x0, $x1)
    if ([math]::Abs($mn * 1000 - $x0) -gt 0.01 -or [math]::Abs($mx * 1000 - $x1) -gt 0.01) { throw "$ad yanlış yönde ya da yanlış kapsamda" }
}
function Denklemler { $em = [Sw]::Call($script:doc, 'GetEquationMgr'); $l = @(); for ($i = 0; $i -lt [int][Sw]::Call($em, 'GetCount'); $i++) { $l += [string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)) }; return , $l }
function Deger([string]$ad) { $p = [Sw]::Call($script:doc, 'Parameter', $ad); if (-not $p) { throw "ölçü yok: $ad" }; return [double][Sw]::Get($p, 'SystemValue') * 1000 }
