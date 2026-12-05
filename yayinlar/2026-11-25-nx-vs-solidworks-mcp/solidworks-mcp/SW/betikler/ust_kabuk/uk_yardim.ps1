# Üst Kabuk betiklerinin yardımcıları. ortak.ps1'den SONRA dot-source edilir (kilit içinde). Alt Kabuk yardımcılarını (yardim.ps1) da yükler.
. 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
$script:ukKlasor = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk'
$script:BEK = Get-Content -LiteralPath "$($script:ukKlasor)\uk_beklenen.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$script:inv = [Globalization.CultureInfo]::InvariantCulture
function F([string]$bic) { return [string]::Format($script:inv, $bic, $args) }

# Üst Kabuk belgesini tam YOLuyla aç ve doğrula (aynı adlı başka proje belgesine dokunmamak için yol eşlemesi).
function UK-Ac {
    $script:yol = Var-Olan 'Üst Kabuk' 'SLDPRT'; if (-not $script:yol) { throw 'Üst Kabuk dosyası yok (önce uk1)' }
    Ensure-Doc $script:yol
    $pn = [string][Sw]::Call($script:doc, 'GetPathName')
    if ($pn -ne $script:yol) { throw "açılan belge yolu farklı: '$pn' ≠ '$($script:yol)'" }
    return [string][Sw]::Call($script:doc, 'GetTitle')
}
# Yayın kısa ortası (model mm): merkez (cx, cz), yarıçap, iki uç (x, z); y sabit.
function YayOrtaXZ([double]$cx, [double]$cz, [double]$r, $a, $b, [double]$y) {
    $ta = [math]::Atan2($a[2] - $cz, $a[0] - $cx); $tb = [math]::Atan2($b[2] - $cz, $b[0] - $cx); $d = $tb - $ta
    while ($d -gt [math]::PI) { $d -= 2 * [math]::PI }; while ($d -lt -[math]::PI) { $d += 2 * [math]::PI }
    $t = $ta + $d / 2; return @(($cx + $r * [math]::Cos($t)), $y, ($cz + $r * [math]::Sin($t)))
}
# Uzun yay ortası (büyük yay; kısa yayın tersi)
function YayOrtaUzunXZ([double]$cx, [double]$cz, [double]$r, $a, $b, [double]$y) {
    $k = YayOrtaXZ $cx $cz $r $a $b $y; return @((2 * $cx - $k[0]), $y, (2 * $cz - $k[2]))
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
# Merkezi (x, z) olan yayın adı (model mm, tol 0.01)
function Yay-Adi($segler, [double]$x, [double]$z) {
    foreach ($e in $segler) { if ($e.Tip -eq 1 -and [math]::Abs($e.Merkez[0] - $x) -lt 0.01 -and [math]::Abs($e.Merkez[2] - $z) -lt 0.01) { return $e.Ad } }
    throw "yay bulunamadı: merkez ($x, $z)"
}
# Unsur adımı denetimi (Adim-Denetle sarmalayıcısı): beklenen değişim d (mm³, işaretli), göreli tolerans + mutlak pay.
function Adim([string]$ad, [double]$V0, [double]$d, [double]$tolOran, [double]$tolMutlak, $kutu) {
    $tol = [math]::Abs($d) * $tolOran + $tolMutlak
    return (Adim-Denetle $ad ($V0 + $d) $tol $kutu)
}
$script:KUTU39 = @(-32, 2.4, -48, 32, 39, 74)
$script:KUTU40 = @(-32, 2.4, -48, 32, 40, 74)
# Son eklenen unsur (verilen tip) ad verilip döndürülür; oluşmadıysa istisna.
function Son-Unsur-Adla($onceki, [string]$tip, [string]$ad) {
    $u = Yeni-Unsur $onceki $tip; if (-not $u) { throw "$ad oluşmadı ($tip)" }
    Name-Feature $u $ad; if ([string][Sw]::Get($u, 'Name') -ne $ad) { throw "$ad adlandırılamadı" }
    return $u
}
# Kenar seçimi: gövdenin doğrusal kenarlarından uç noktaları koşulu sağlayanları seçer (koşul: scriptblock, $a ve $b model mm dizisi).
function Kenar-Sec([scriptblock]$kosul) {
    Clear-Sel; $n = 0
    foreach ($g in @([Sw]::Call($script:doc, 'GetBodies2', 0, $true))) {
        foreach ($e in @([Sw]::Call($g, 'GetEdges'))) {
            $sv = [Sw]::Call($e, 'GetStartVertex'); $ev = [Sw]::Call($e, 'GetEndVertex'); if (-not $sv -or -not $ev) { continue }
            $a = @([Sw]::Call($sv, 'GetPoint')) | ForEach-Object { $_ * 1000 }; $b = @([Sw]::Call($ev, 'GetPoint')) | ForEach-Object { $_ * 1000 }
            if (& $kosul $a $b) { [void][Sw]::Call($e, 'Select2', $true, 0); $n++ }
        }
    }
    return $n
}
# Çakıştır: iki taslak noktası zaten aynı noktaysa (aynı koordinatta çizilince SW kendiliğinden birleştirebiliyor) atlar, değilse sgCOINCIDENT.
function Cakistir($a, $b) {
    if ($b -isnot [string]) { $ia = [Sw]::Call($a, 'GetID'); $ib = [Sw]::Call($b, 'GetID'); if ($ia[0] -eq $ib[0] -and $ia[1] -eq $ib[1]) { return } }
    Iliski @($a, $b) 'sgCOINCIDENT'
}
# Hata durumunda: Üst Kabuk belgesini (tam yol eşlemesiyle) kaydetmeden kapatır; diskteki son kayıt korunur.
function UK-Hata-Kapat {
    try {
        $yolK = Var-Olan 'Üst Kabuk' 'SLDPRT'; if (-not $yolK) { return }
        $d = [Sw]::Call($script:app, 'GetFirstDocument')
        while ($d) {
            if ([string][Sw]::Call($d, 'GetPathName') -eq $yolK) { $t = [string][Sw]::Call($d, 'GetTitle'); if ($t.Trim() -ne '') { [void][Sw]::Call($script:app, 'CloseDoc', $t); Write-Host "kaydedilmeden kapatıldı (diskteki son kayıt korunur): $t" }; return }
            $d = [Sw]::Call($d, 'GetNext')
        }
    } catch { Write-Host "UK-Hata-Kapat: $_" }
}
