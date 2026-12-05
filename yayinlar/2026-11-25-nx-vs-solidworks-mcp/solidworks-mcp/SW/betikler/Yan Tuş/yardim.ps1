# Alt Kabuk / Yan Tuş betiklerinin ortak yardımcıları. ortak.ps1'den SONRA dot-source edilir (kilit içinde).
# Koordinatlar MODEL mm; taslak dönüşümü SkPt (SwHelpers) ile yapılır. AddDimension2 yazı konumu MODEL metredir.
if (-not ('Kaynak' -as [type])) { Add-Type -Path "$arac\Kaynak.cs" }

function SkM { return [Sw]::Get($script:doc, 'SketchManager') }
function Sk-Nokta([double]$x, [double]$y, [double]$z) { $p = SkPt $x $y $z; return [Sw]::Call((SkM), 'CreatePoint', $p[0], $p[1], 0.0) }
function Sk-Yay($a, $b, $k) {
    $pa = SkPt $a[0] $a[1] $a[2]; $pb = SkPt $b[0] $b[1] $b[2]; $pk = SkPt $k[0] $k[1] $k[2]
    $s = [Sw]::Call((SkM), 'Create3PointArc', $pa[0], $pa[1], 0.0, $pb[0], $pb[1], 0.0, $pk[0], $pk[1], 0.0)
    if (-not $s) { throw "yay oluşmadı ($($a -join ';') → $($b -join ';'))" }
    return $s
}
function Sk-Cizgi($a, $b) { $s = Sk-Line $a $b; if (-not $s) { throw "çizgi oluşmadı ($($a -join ';') → $($b -join ';'))" }; return $s }
function Sk-Daire([double]$cx, [double]$cy, [double]$cz, [double]$cap) { $s = Sk-Circle $cx $cy $cz $cap; if (-not $s) { throw 'daire oluşmadı' }; return $s }
function Yapi($seg) { [Sw]::Set($seg, 'ConstructionGeometry', $true) }
function BasN($seg) { return [Sw]::Call($seg, 'GetStartPoint2') }
function SonN($seg) { return [Sw]::Call($seg, 'GetEndPoint2') }
function MerkezN($yay) { return [Sw]::Call($yay, 'GetCenterPoint2') }
function DB([bool]$acik) { [Sw]::Set((SkM), 'AddToDB', $acik) }
function Nokta-Model($pt) { $m = [Sw]::SketchToModel($script:sk, [Sw]::Num($pt, 'X'), [Sw]::Num($pt, 'Y')); return @(($m[0] * 1000), ($m[1] * 1000), ($m[2] * 1000)) }
function Iliski-Sayisi { return [int][Sw]::Call([Sw]::Get($script:sk, 'RelationManager'), 'GetRelationsCount', 0) }
function Nokta-Sayisi { $p = [Sw]::Call($script:sk, 'GetSketchPoints2'); if ($null -eq $p) { return 0 }; return @($p).Count }
# İlişki ekler ve eklendiğini denetler (birleştirmede nokta sayısı azalır, ötekilerde ilişki sayısı artar).
function Iliski($items, [string]$rel) {
    $i0 = Iliski-Sayisi; $n0 = Nokta-Sayisi
    Rel $items $rel
    $i1 = Iliski-Sayisi; $n1 = Nokta-Sayisi
    # Daire merkezi GetSketchPoints2'de sayılmıyor (2026-11-26): birleştirmede sayı düşmeyebilir; kesin denetim taslak durumu (3).
    if ($rel -eq 'sgMERGEPOINTS') { if ($n1 -ge $n0) { Write-Host "    not: birleştirmede nokta sayısı düşmedi ($n0 → $n1); taslak durumu denetlenecek" } }
    elseif ($i1 -le $i0) { throw "ilişki eklenmedi: $rel (ilişki $i0 → $i1)" }
}
# İki segment ucunu birleştirir (uçları yeniden sorgular): $u1/$u2 = 'b' başlangıç, 's' son.
function Birlestir($s1, [string]$u1, $s2, [string]$u2) {
    $p1 = if ($u1 -eq 'b') { BasN $s1 } else { SonN $s1 }
    $p2 = if ($u2 -eq 'b') { BasN $s2 } else { SonN $s2 }
    $mes = [math]::Abs([Sw]::Num($p1, 'X') - [Sw]::Num($p2, 'X')) + [math]::Abs([Sw]::Num($p1, 'Y') - [Sw]::Num($p2, 'Y'))
    $n0 = Nokta-Sayisi
    Rel @($p1, $p2) 'sgMERGEPOINTS'
    $n1 = Nokta-Sayisi
    # Aynı koordinatta oluşturulan uçları SW kendiliğinden birleştiriyor (AddToDB açıkken de; deneme 2026-11-26): sayı düşmez, uzaklık 0.
    if ($n1 -ge $n0 -and $mes -gt 1e-9) { throw "birleştirme olmadı (nokta $n0 → $n1, uzaklık $($mes*1000) mm)" }
}
# İki segmentin en yakın uç çiftini birleştirir (yay başlangıç/bitiş sırası SW'de değişebildiği için koordinattan); uzaklık > 1e-3 mm ise durur.
function Bagla($sa, $sb) {
    $enb = $null; $enUz = 1e9
    foreach ($ua in @('b', 's')) { foreach ($ub in @('b', 's')) {
        $pa = if ($ua -eq 'b') { BasN $sa } else { SonN $sa }; $pb = if ($ub -eq 'b') { BasN $sb } else { SonN $sb }
        $uz = [math]::Abs([Sw]::Num($pa, 'X') - [Sw]::Num($pb, 'X')) + [math]::Abs([Sw]::Num($pa, 'Y') - [Sw]::Num($pb, 'Y'))
        if ($uz -lt $enUz) { $enUz = $uz; $enb = @($ua, $ub) }
    } }
    if ($enUz -gt 1e-6) { throw ('Bagla: en yakın uçlar {0:0.####} mm uzakta' -f ($enUz * 1000)) }
    Birlestir $sa $enb[0] $sb $enb[1]
}
# Dış bağlantılı ilişki: açık taslaktaki varlık + başka taslağın segmenti ('Yay1@Taban Taslağı').
function Dis-Iliski($varlik, [string]$disAd, [string]$rel) {
    $i0 = Iliski-Sayisi
    Clear-Sel; [Sw]::Sel($varlik, $false)
    if (-not [Sw]::SelectById($script:doc, $disAd, 'EXTSKETCHSEGMENT', $true)) { throw "dış segment seçilemedi: $disAd" }
    [void][Sw]::Call($script:doc, 'SketchAddConstraints', $rel); Clear-Sel
    if ((Iliski-Sayisi) -le $i0) { throw "dış ilişki eklenmedi: $rel ↔ $disAd" }
}
function Seg-Adi($seg) { return [string][Sw]::Call($seg, 'GetName') }
# Kayıt + içerik denetimi (KAYIT TAMAM ≠ içerik var): dosya boyutu ve gövde sayısı.
function Kaydet-Denetle {
    Kaydet
    $gs = [Sw]::Call($script:doc, 'GetBodies2', 0, $true); $gn = if ($null -eq $gs) { 0 } else { @($gs).Count }
    $boy = (Get-Item -LiteralPath $script:yol).Length
    Write-Host "  kayıt denetimi: dosya $boy bayt, katı gövde $gn"
    if ($boy -le 0 -or $gn -le 0) { throw "kayıt içeriği boş (boyut $boy, gövde $gn)" }
}
# Kontur (şartname §1 "Kontur" tablosu) ve konturun 'off' mm iç ofseti: 4 yay + 2 doğru, uçlar birleşik, bütün geçişler teğet.
# Başlangıç konumu analitik (olculer.json kubbe.kontur); tanım ilişki/ölçüyle yapılır. Taslak Y = y düzleminde (Üst Düzlem'e paralel).
function Kontur-Ciz([double]$off, [double]$y) {
    $c1z = 32.0; $Ron = 80 - $off; $kx = 17.047942; $kz = -32.794812; $Rk = 13 - $off; $c2z = 42.0; $Ra = 32 - $off
    $a = 1.5 * [math]::PI / 180; $nx = [math]::Cos($a); $nz = -[math]::Sin($a)
    $t = [math]::Atan2($kz - $c1z, $kx); $tn = [math]::Atan2($nz, $nx); $tm = ($t + $tn) / 2
    $AR = @(($Ron * [math]::Cos($t)), $y, ($c1z + $Ron * [math]::Sin($t))); $AL = @((-$AR[0]), $y, $AR[2])
    $BR = @(($kx + $Rk * $nx), $y, ($kz + $Rk * $nz)); $BL = @((-$BR[0]), $y, $BR[2])
    $CR = @(($Ra * $nx), $y, ($c2z + $Ra * $nz)); $CL = @((-$CR[0]), $y, $CR[2])
    $KR = @(($kx + $Rk * [math]::Cos($tm)), $y, ($kz + $Rk * [math]::Sin($tm))); $KL = @((-$KR[0]), $y, $KR[2])
    DB $true
    $on = Sk-Yay $AR $AL @(0, $y, ($c1z - $Ron))
    $kosR = Sk-Yay $BR $AR $KR
    $kosL = Sk-Yay $AL $BL $KL
    $yanR = Sk-Cizgi $BR $CR
    $yanL = Sk-Cizgi $BL $CL
    $arka = Sk-Yay $CR $CL @(0, $y, ($c2z + $Ra))
    DB $false
    Bagla $on $kosR; Bagla $on $kosL; Bagla $kosR $yanR; Bagla $kosL $yanL; Bagla $yanR $arka; Bagla $yanL $arka
    Iliski @($on, $kosR) 'sgTANGENT'; Iliski @($on, $kosL) 'sgTANGENT'
    Iliski @($kosR, $yanR) 'sgTANGENT'; Iliski @($kosL, $yanL) 'sgTANGENT'
    Iliski @($yanR, $arka) 'sgTANGENT'; Iliski @($yanL, $arka) 'sgTANGENT'
    return @{ On = $on; KosR = $kosR; KosL = $kosL; YanR = $yanR; YanL = $yanL; Arka = $arka }
}
# Segmentin taslakta yatay mı dikey mi olduğunu uç noktalarından bulup ilişkiyi verir.
function HV($seg) {
    $a = BasN $seg; $b = SonN $seg
    $dx = [math]::Abs([Sw]::Num($a, 'X') - [Sw]::Num($b, 'X')); $dy = [math]::Abs([Sw]::Num($a, 'Y') - [Sw]::Num($b, 'Y'))
    if ($dx -gt $dy) { Iliski @($seg) 'sgHORIZONTAL2D' } else { Iliski @($seg) 'sgVERTICAL2D' }
}
# Ölçü: tür 'a' (normal/hizalı), 'h' (taslak yatay), 'v' (taslak dikey). yazı = model mm. Değer mm (ya da $aci ile derece).
function Olcu($items, [string]$tur, $yazi, [double]$deger, [string]$ad, [switch]$aci) {
    $eski = [Sw]::Call($script:app, 'GetUserPreferenceToggle', 10); [void][Sw]::Call($script:app, 'SetUserPreferenceToggle', 10, $false)
    try {
        Sel-Items $items
        $meth = @{ a = 'AddDimension2'; h = 'AddHorizontalDimension2'; v = 'AddVerticalDimension2' }[$tur]
        $dd = [Sw]::Call($script:doc, $meth, ($yazi[0] / 1000), ($yazi[1] / 1000), ($yazi[2] / 1000))
    } finally { [void][Sw]::Call($script:app, 'SetUserPreferenceToggle', 10, $eski); Clear-Sel }
    if (-not $dd) { throw "ölçü oluşmadı: $ad" }
    $dim = [Sw]::Call($dd, 'GetDimension2', 0)
    $ilk = [double][Sw]::Get($dim, 'SystemValue')
    $sv = if ($aci) { $deger * [math]::PI / 180 } else { $deger / 1000 }
    $r = [Sw]::Call($dim, 'SetSystemValue3', $sv, 1, $null)
    [Sw]::Set($dim, 'Name', $ad)
    if ($r -ne 0) { throw "ölçü değeri yazılamadı: $ad (dönüş $r; 3 = güdümlü)" }
    $ilkMetin = if ($aci) { '{0:0.###}°' -f ($ilk * 180 / [math]::PI) } else { '{0:0.###}' -f ($ilk * 1000) }
    Write-Host ("    ölçü {0} = {1} (ilk {2})" -f ([Sw]::Get($dim, 'FullName')), $deger, $ilkMetin)
    return $dim
}
# Model ekseni (X/Y/Z) taslakta 'h' mi 'v' mi.
function Eksen-Tur([string]$eks) { return (AxisType $eks) }
# Dikdörtgen (köşeler sırayla, model mm) + yardımcı köşegen + merkez noktası (sgATMIDDLE). H/V ilişkileri taslak yönünden.
function Dikdortgen($p1, $p2, $p3, $p4) {
    DB $true
    $l1 = Sk-Cizgi $p1 $p2; $l2 = Sk-Cizgi $p2 $p3; $l3 = Sk-Cizgi $p3 $p4; $l4 = Sk-Cizgi $p4 $p1
    $dg = Sk-Cizgi $p1 $p3
    $mx = ($p1[0] + $p3[0]) / 2; $my = ($p1[1] + $p3[1]) / 2; $mz = ($p1[2] + $p3[2]) / 2
    $mn = Sk-Nokta $mx $my $mz
    DB $false
    Yapi $dg
    Birlestir $l1 's' $l2 'b'; Birlestir $l2 's' $l3 'b'; Birlestir $l3 's' $l4 'b'; Birlestir $l4 's' $l1 'b'
    Birlestir $dg 'b' $l1 'b'; Birlestir $dg 's' $l3 'b'
    HV $l1; HV $l2; HV $l3; HV $l4
    Iliski @($mn, $dg) 'sgATMIDDLE'
    return @{ L = @($l1, $l2, $l3, $l4); D = $dg; M = $mn }
}
# Belgedeki son unsur ve hata kodu, unsur sayısı, kesin kutu, hacim; beklenenle karşılaştırma (hacim mm³, tol mm³; kutu [x0,y0,z0,x1,y1,z1] mm, tol 0.05).
function Adim-Denetle([string]$ad, [double]$beklenenHacim, [double]$tolHacim, $beklenenKutu, [double]$tolKutu = 0.05) {
    $f = [Sw]::Call($script:doc, 'FeatureByName', $ad)
    $uy = if ($f) { Uyari $f } else { 'UNSUR YOK' }
    $n = [Sw]::Call($script:doc, 'GetFeatureCount')
    $k = [Yuzey]::KesinKutu($script:doc, 0)
    $v = [Sw]::Hacim($script:doc)
    $gs = [Sw]::Call($script:doc, 'GetBodies2', 0, $true); $gn = if ($null -eq $gs) { 0 } else { @($gs).Count }
    $km = if ($k) { 'X {0:0.###}…{1:0.###} Y {2:0.###}…{3:0.###} Z {4:0.###}…{5:0.###}' -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000) } else { 'YOK' }
    Write-Host ("  [{0}] {1}; unsur {2}; gövde {3}; hacim {4:0.###} (beklenen {5:0.###} ±{6}); kutu {7}" -f $ad, $uy, $n, $gn, $v, $beklenenHacim, $tolHacim, $km)
    $sorun = @()
    if (-not $f) { $sorun += 'unsur yok' }
    elseif ($uy -notmatch '^hata kodu 0,') { $sorun += $uy }
    if ($gn -ne 1) { $sorun += "gövde $gn" }
    if ([double]::IsNaN($v) -or [math]::Abs($v - $beklenenHacim) -gt $tolHacim) { $sorun += ('hacim {0:0.###} ≠ {1:0.###}' -f $v, $beklenenHacim) }
    if ($beklenenKutu) {
        if (-not $k) { $sorun += 'kutu yok' }
        else { for ($i = 0; $i -lt 6; $i++) { if ([math]::Abs($k[$i]*1000 - $beklenenKutu[$i]) -gt $tolKutu) { $sorun += ('kutu[{0}] {1:0.###} ≠ {2}' -f $i, ($k[$i]*1000), $beklenenKutu[$i]) } } }
    }
    if ($sorun.Count -gt 0) { throw "DENETİM KALDI [$ad]: $($sorun -join '; ')" }
    return $v
}
# Son eklenen unsuru bulur (çağrıdan önceki unsur adlarının dışında kalan, verilen tipte).
function Unsur-Adlari { $l = @(); $u = [Sw]::Call($script:doc, 'FirstFeature'); while ($u) { $l += [string][Sw]::Get($u, 'Name'); $u = [Sw]::Call($u, 'GetNextFeature') }; return , $l }
function Yeni-Unsur($onceki, [string]$tip) {
    $bul = $null; $u = [Sw]::Call($script:doc, 'FirstFeature')
    while ($u) { $nm = [string][Sw]::Get($u, 'Name'); if (($onceki -notcontains $nm) -and ([Sw]::Call($u, 'GetTypeName2') -eq $tip)) { $bul = $u }; $u = [Sw]::Call($u, 'GetNextFeature') }
    return $bul
}
# Ofset düzlem: temel düzlemden d mm; konumu Transform ile doğrular (beklenen öteleme bileşeni = d·işaret).
function Ofset-Duzlem([string]$temel, [double]$dMm, [bool]$ters, [string]$ad, [string]$olcuAd, [int]$eksenIdx, [double]$beklenenMm) {
    Clear-Sel; if (-not [Sw]::SelectById($script:doc, $temel, 'PLANE', $false)) { throw "düzlem yok: $temel" }
    $p = [Sw]::OffsetPlane($script:doc, ($dMm / 1000), $ters)
    if (-not $p) { throw "ofset düzlem oluşmadı: $ad" }
    Name-Feature $p $ad
    $tr = [Sw]::Get([Sw]::Call($p, 'GetSpecificFeature2'), 'Transform'); $ad9 = [Sw]::Get($tr, 'ArrayData')
    $konum = [double]$ad9[$eksenIdx] * 1000
    Write-Host ("  düzlem {0}: öteleme [{1:0.###}; {2:0.###}; {3:0.###}] mm" -f $ad, ($ad9[9]*1000), ($ad9[10]*1000), ($ad9[11]*1000))
    if ([math]::Abs($konum - $beklenenMm) -gt 1e-4) { throw "düzlem konumu yanlış: $ad = $konum (beklenen $beklenenMm)" }
    if ($olcuAd) { Write-Host "    ölçü: $([Sw]::RenameDim($script:doc, "D1@$ad", $olcuAd))" }
    Clear-Sel
    return $p
}
