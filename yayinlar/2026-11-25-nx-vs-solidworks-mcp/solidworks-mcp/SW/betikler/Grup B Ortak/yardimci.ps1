# Grup B (PCB Referans, Tekerlek, DPI Tuşu) taslak/unsur yardımcıları. ortak.ps1'den SONRA dot-source edilir.
# Bütün noktalar MODEL koordinatı, mm (double[3]). Taslak dönüşümünü [Sw]::ToSketch yapar; ölçü değerleri mm verilir.

function GB-Ac([string]$duzlem) {
    Open-SketchOnPlane $duzlem
    $script:skm = [Sw]::Get($script:doc, 'SketchManager'); [Sw]::Set($script:skm, 'AddToDB', $true)
}
function GB-AcYuz([double]$nx, [double]$ny, [double]$nz, [double]$dMm, [double]$px, [double]$py, [double]$pz) {
    Open-SketchOnFaceAt $nx $ny $nz $dMm $px $py $pz
    $script:skm = [Sw]::Get($script:doc, 'SketchManager'); [Sw]::Set($script:skm, 'AddToDB', $true)
}
function GB-Kapat([string]$ad) {
    $st = [Sw]::Call($script:sk, 'GetConstrainedStatus')
    [Sw]::Set($script:skm, 'AddToDB', $false)
    if ($st -ne 3) { throw "$ad tam tanımlı değil (durum $st)" }
    Close-Sketch $ad
    Write-Host "  taslak '$ad' durum 3"
}
function GB-Sk([double[]]$p) { $t = [Sw]::ToSketch($script:app, $script:sk, $p[0] / 1000, $p[1] / 1000, $p[2] / 1000); return @($t[0], $t[1]) }
function GB-Bas($l) { return [Sw]::Call($l, 'GetStartPoint2') }
function GB-Son($l) { return [Sw]::Call($l, 'GetEndPoint2') }
function GB-NoktaId($p) { return (@([Sw]::Call($p, 'GetID')) -join '.') }
function GB-IliskiSay { return [int][Sw]::Call([Sw]::Get($script:sk, 'RelationManager'), 'GetRelationsCount', 0) }

function GB-Cizgi([double[]]$a, [double[]]$b) {
    $p = GB-Sk $a; $q = GB-Sk $b
    $l = [Sw]::Call($script:skm, 'CreateLine', $p[0], $p[1], 0.0, $q[0], $q[1], 0.0)
    if (-not $l) { throw "çizgi çizilemedi ($($a -join ',') → $($b -join ','))" }
    return $l
}
# İlişki: nesneler (taslak varlığı, model kenarı ya da 'ORIGIN'); ilişki sayısı artmazsa istisna (sgMERGEPOINTS hariç: nokta sayısı denetlenir).
function GB-Iliski([object[]]$nesneler, [string]$tur) {
    $n0 = GB-IliskiSay; $p0 = @([Sw]::Call($script:sk, 'GetSketchPoints2')).Count
    Clear-Sel; $ilk = $true
    foreach ($o in $nesneler) {
        if ($o -is [string] -and $o -eq 'ORIGIN') { [void][Sw]::SelectById($script:doc, 'Point1@Orijin', 'EXTSKETCHPOINT', (-not $ilk)) }
        else { [Sw]::SelMarked($script:doc, $o, (-not $ilk), 0) }
        $ilk = $false
    }
    [void][Sw]::Call($script:doc, 'SketchAddConstraints', $tur); Clear-Sel
    if ($tur -eq 'sgMERGEPOINTS') { $p1 = @([Sw]::Call($script:sk, 'GetSketchPoints2')).Count; if ($p1 -ge $p0) { throw "sgMERGEPOINTS uygulanmadı (nokta $p0 → $p1)" } }
    else { $n1 = GB-IliskiSay; if ($n1 -le $n0) { throw "$tur uygulanmadı (ilişki $n0 → $n1)" } }
}
# Kapalı/açık çoklu çizgi; uçlar birleşik. Dönen: çizgiler (çizgi i: nokta i → i+1).
function GB-Poligon([object[]]$noktalar, [bool]$kapali = $true) {
    $n = $noktalar.Count; $son = if ($kapali) { $n } else { $n - 1 }
    $L = @(); for ($i = 0; $i -lt $son; $i++) { $L += GB-Cizgi $noktalar[$i] $noktalar[($i + 1) % $n] }
    $m = if ($kapali) { $L.Count } else { $L.Count - 1 }
    $birlesik = 0; $zaten = 0
    for ($i = 0; $i -lt $m; $i++) {
        $a = GB-Son $L[$i]; $b = GB-Bas $L[($i + 1) % $L.Count]
        if ((GB-NoktaId $a) -eq (GB-NoktaId $b)) { $zaten++; continue }
        Clear-Sel; [Sw]::SelMarked($script:doc, $a, $false, 0); [Sw]::SelMarked($script:doc, $b, $true, 0)
        [void][Sw]::Call($script:doc, 'SketchAddConstraints', 'sgMERGEPOINTS'); Clear-Sel
        if ((GB-NoktaId (GB-Son $L[$i])) -ne (GB-NoktaId (GB-Bas $L[($i + 1) % $L.Count]))) { throw "uçlar birleşmedi (çizgi $i)" }
        $birlesik++
    }
    Write-Host "  poligon: $($L.Count) çizgi, birleştirilen $birlesik, zaten birleşik $zaten"
    return , $L
}
# Taslakta yatay/dikey olan çizgilere sgHORIZONTAL2D / sgVERTICAL2D (eğik çizgiye dokunmaz).
function GB-HV([object[]]$cizgiler) {
    foreach ($l in $cizgiler) {
        $a = GB-Bas $l; $b = GB-Son $l
        $du = [Sw]::Num($b, 'X') - [Sw]::Num($a, 'X'); $dv = [Sw]::Num($b, 'Y') - [Sw]::Num($a, 'Y')
        if ([math]::Abs($dv) -lt 1e-9) { GB-Iliski @($l) 'sgHORIZONTAL2D' } elseif ([math]::Abs($du) -lt 1e-9) { GB-Iliski @($l) 'sgVERTICAL2D' }
    }
}
# Model ekseni (X/Y/Z) boyunca ölçü taslakta 'h' mi 'v' mi
function GB-Tur([string]$eksen) { return [char](AxisType $eksen) }
# Ölçü: a, b taslak varlıkları ($b $null olabilir), tür 'h'/'v'/'a', yazı model noktası, değer mm
function GB-Olcu($a, $b, [char]$tur, [double[]]$yazi, [double]$degerMm, [string]$ad) {
    $t = GB-Sk $yazi
    $r = [Sw]::Dim($script:app, $script:doc, $a, $b, $tur, $t[0], $t[1], $degerMm / 1000, $ad)
    if ($r -notlike "$ad@*") { throw "ölçü $ad eklenemedi: $r" }
}
function GB-OlcuOrijin($nokta, [char]$tur, [double[]]$yazi, [double]$degerMm, [string]$ad) {
    $t = GB-Sk $yazi
    $r = [Sw]::DimToOrigin($script:app, $script:doc, [Sw]::Get($script:doc, 'Extension'), $nokta, $tur, $t[0], $t[1], $degerMm / 1000, $ad)
    if ($r -like '*EKLENEMED*') { throw $r }
}
# Eksenlere paralel dikdörtgen: dört köşe model noktası (c0 → c1 → c2 → c3). c0'dan orijine iki ölçü, kenar 0 en, kenar 1 boy.
# $e1/$e2: kenar 0 ve kenar 1'in model ekseni ('X','Y','Z'). Dönen: çizgiler.
function GB-Dikdortgen([object[]]$c, [string]$e1, [string]$e2, [string]$onek, [string]$enAd, [string]$boyAd, [double]$yazOfset = 1.5) {
    $L = GB-Poligon $c $true
    GB-HV $L
    $i1 = @{ X = 0; Y = 1; Z = 2 }[$e1]; $i2 = @{ X = 0; Y = 1; Z = 2 }[$e2]
    $en = [math]::Abs($c[1][$i1] - $c[0][$i1]); $boy = [math]::Abs($c[2][$i2] - $c[1][$i2])
    $orta0 = @((($c[0][0] + $c[1][0]) / 2), (($c[0][1] + $c[1][1]) / 2), (($c[0][2] + $c[1][2]) / 2))
    $orta1 = @((($c[1][0] + $c[2][0]) / 2), (($c[1][1] + $c[2][1]) / 2), (($c[1][2] + $c[2][2]) / 2))
    $y0 = [double[]]$orta0.Clone(); $y0[$i2] += - [math]::Sign($c[2][$i2] - $c[1][$i2]) * $yazOfset
    $y1 = [double[]]$orta1.Clone(); $y1[$i1] += [math]::Sign($c[1][$i1] - $c[0][$i1]) * $yazOfset
    GB-Olcu $L[0] $null 'a' $y0 $en "$onek$enAd"
    GB-Olcu $L[1] $null 'a' $y1 $boy "$onek$boyAd"
    $p0 = GB-Bas $L[0]
    foreach ($e in @($e1, $e2)) {
        $ix = @{ X = 0; Y = 1; Z = 2 }[$e]; $v = [math]::Abs($c[0][$ix]); if ($v -lt 1e-9) { throw "$onek köşesi orijin ekseninde ($e = 0): başka köşe seç" }
        $yz = [double[]]$c[0].Clone(); $yz[$ix] = $c[0][$ix] / 2; $ox = if ($ix -eq $i1) { $i2 } else { $i1 }; $yz[$ox] -= 3 * [math]::Sign(($c[2][$ox] - $c[0][$ox]) + 1e-12)
        GB-OlcuOrijin $p0 (GB-Tur $e) $yz $v "$onek$e"
    }
    return , $L
}
# Daire: merkez model noktası, çap; merkezden orijine iki ölçü ($e1, $e2 düzlemdeki eksenler). Dönen: daire.
function GB-Daire([double[]]$m, [double]$cap, [string]$e1, [string]$e2, [string]$onek, [string]$capAd = 'Cap', [switch]$konumsuz) {
    $t = GB-Sk $m
    $d = [Sw]::Call($script:skm, 'CreateCircleByRadius', $t[0], $t[1], 0.0, $cap / 2000)
    if (-not $d) { throw "$onek dairesi çizilemedi" }
    $i1 = @{ X = 0; Y = 1; Z = 2 }[$e1]; $i2 = @{ X = 0; Y = 1; Z = 2 }[$e2]
    $yc = [double[]]$m.Clone(); $yc[$i1] += $cap * 0.8; $yc[$i2] += $cap * 0.8
    GB-Olcu $d $null 'a' $yc $cap "$onek$capAd"
    if (-not $konumsuz) {
        $mp = [Sw]::Call($d, 'GetCenterPoint2')
        foreach ($e in @($e1, $e2)) {
            $ix = @{ X = 0; Y = 1; Z = 2 }[$e]; $v = [math]::Abs($m[$ix]); if ($v -lt 1e-9) { throw "$onek merkezi $e = 0" }
            $yz = [double[]]$m.Clone(); $yz[$ix] = $m[$ix] / 2; $ox = if ($ix -eq $i1) { $i2 } else { $i1 }; $yz[$ox] -= ($cap / 2 + 2)
            GB-OlcuOrijin $mp (GB-Tur $e) $yz $v "$onek$e"
        }
    }
    return $d
}
# Ofset düzlem: temel düzlemden d mm; flip; ad; ölçü adı. Konumu Transform ile doğrular (beklenen model ekseni değeri).
function GB-Duzlem([string]$temel, [double]$dMm, [bool]$flip, [string]$ad, [string]$olcuAd, [int]$eksenIx, [double]$beklenen) {
    Clear-Sel; if (-not [Sw]::SelectById($script:doc, $temel, 'PLANE', $false)) { throw "düzlem yok: $temel" }
    $p = [Sw]::OffsetPlane($script:doc, $dMm / 1000, $flip); if (-not $p) { throw "$ad oluşmadı" }
    [Sw]::Set($p, 'Name', $ad); Clear-Sel
    [void][Sw]::RenameDim($script:doc, "D1@$ad", $olcuAd)
    $ad2 = [Sw]::Get([Sw]::Call([Sw]::Call($p, 'GetSpecificFeature2'), 'Transform'), 'ArrayData')
    $deger = $ad2[9 + $eksenIx] * 1000
    if ([math]::Abs($deger - $beklenen) -gt 1e-4) { throw "$ad konumu $deger, beklenen $beklenen" }
    Write-Host ("  {0}: eksen[{1}] = {2:0.###} (beklenen {3})" -f $ad, $eksenIx, $deger, $beklenen)
    return $p
}
function GB-KutuMetni { $k = [Yuzey]::KesinKutu($script:doc, 0); if (-not $k) { return 'KUTU YOK' }; return ('X {0:0.###}…{1:0.###}  Y {2:0.###}…{3:0.###}  Z {4:0.###}…{5:0.###}' -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000)) }
function GB-Kutu { $k = [Yuzey]::KesinKutu($script:doc, 0); if (-not $k) { throw 'kesin kutu yok' }; return @(($k[0]*1000), ($k[1]*1000), ($k[2]*1000), ($k[3]*1000), ($k[4]*1000), ($k[5]*1000)) }
# Kutu karşılaştırma [x0,y0,z0,x1,y1,z1] mm
function GB-KutuDenetle([double[]]$beklenen, [string]$etiket, [double]$tol = 0.01) {
    $k = GB-Kutu; $f = 0; for ($i = 0; $i -lt 6; $i++) { $f = [math]::Max($f, [math]::Abs($k[$i] - $beklenen[$i])) }
    $m = "  [$etiket] kesin kutu $(GB-KutuMetni) ; en büyük fark $([math]::Round($f, 4))"
    Write-Host $m
    if ($f -gt $tol) { throw "$etiket kutu tutmadı (fark $f)" }
}
function GB-HacimDenetle([double]$beklenen, [string]$etiket, [double]$tol = 0.05) {
    $v = [Sw]::Hacim($script:doc)
    Write-Host ("  [{0}] hacim {1:0.###} mm³ (beklenen {2:0.###}; fark {3:0.###})" -f $etiket, $v, $beklenen, ($v - $beklenen))
    if ([double]::IsNaN($v) -or [math]::Abs($v - $beklenen) -gt $tol) { throw "$etiket hacim tutmadı" }
    return $v
}
function GB-UnsurDenetle($f, [string]$ad) {
    if (-not $f) { throw "$ad unsuru oluşmadı" }
    $u = Uyari $f; Write-Host "  unsur '$ad': $u ; unsur sayısı $([Sw]::Call($script:doc, 'GetFeatureCount'))"
    if ($u -notmatch 'hata kodu 0,') { throw "$ad hatalı: $u" }
}
function GB-Govdeler { return , @([Sw]::Call($script:doc, 'GetBodies2', 0, $true)) }
# Yeni gövdeleri (önceki ad listesinde olmayan) kutu merkezine göre adlandırır. $hedefler: @(@(ad, x, y, z), ...) mm.
function GB-GovdeAdlandir([string[]]$onceki, [object[]]$hedefler) {
    $yeni = @((GB-Govdeler) | Where-Object { $onceki -notcontains [string][Sw]::Get($_, 'Name') })
    if ($yeni.Count -ne $hedefler.Count) { throw "yeni gövde sayısı $($yeni.Count), beklenen $($hedefler.Count)" }
    foreach ($b in $yeni) {
        $bx = [Sw]::Call($b, 'GetBodyBox'); $mx = ($bx[0] + $bx[3]) * 500; $my = ($bx[1] + $bx[4]) * 500; $mz = ($bx[2] + $bx[5]) * 500
        $en = $null; $ed = 1e9
        foreach ($h in $hedefler) { $d = [math]::Abs($h[1] - $mx) + [math]::Abs($h[2] - $my) + [math]::Abs($h[3] - $mz); if ($d -lt $ed) { $ed = $d; $en = $h } }
        if ($ed -gt 1.0) { throw "gövde eşleşmedi: merkez ($mx,$my,$mz)" }
        [Sw]::Set($b, 'Name', $en[0])
    }
    Write-Host "  gövdeler: $(((GB-Govdeler) | ForEach-Object { [Sw]::Get($_, 'Name') }) -join ', ')"
}
function GB-GovdeAdlari { return , @((GB-Govdeler) | ForEach-Object { [string][Sw]::Get($_, 'Name') }) }
