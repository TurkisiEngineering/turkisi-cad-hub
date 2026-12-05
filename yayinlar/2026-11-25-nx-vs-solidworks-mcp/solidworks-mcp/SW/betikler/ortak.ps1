# DIY Oyuncu Faresi — ortak başlık. Kilit ALINDIKTAN sonra dot-source edilir.
# Çerçeve: SW Y yukarı (Üst Düzlem = masa), X = kart X (farenin sağı), Z = −kart Y (önü −Z). Orijin masada, kart merkezi altında.
$arac    = 'C:\Claude SolidWorks Örnekleri\_araçlar'
$proje   = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi'
$calisma = "$proje\_çalışma"
$stlKlasor = "$proje\STL"
$sablon  = 'C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\templates\<firma> Parça.PRTDOT'
$asmSablon = 'C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\templates\<firma> Montaj.ASMDOT'
$gunKodu = '261125'
if (-not ('Sw' -as [type])) { Add-Type -Path "$arac\SwCom.cs" }
if (-not (Get-Process SLDWORKS -ErrorAction SilentlyContinue)) { Write-Host 'SolidWorks çalışmıyor, başlatılıyor'; Baslat-SW }
$hlMetin = [IO.File]::ReadAllText("$arac\SwHelpers.ps1") -replace "(?m)^Add-Type -Path [^\r\n]*SwCom\.cs'", ''
$eskiEAP = $ErrorActionPreference; $ErrorActionPreference = 'SilentlyContinue'
. ([ScriptBlock]::Create($hlMetin))
$ErrorActionPreference = $eskiEAP
Wait-SW 5
foreach ($tip in @(@('Delik', "$arac\Delik.cs"), @('Kontrol', "$arac\Kontrol.cs"), @('Yuzey', "$arac\Yuzey.cs"), @('Montaj', "$arac\Montaj.cs"), @('SwStl', "$arac\SwStl.cs"))) {
    if (-not ($tip[0] -as [type])) { Add-Type -Path $tip[1] }
}
$app = $script:app

# KiCad global → SW (mm)
$H_PCB = 5.85
function KiCad-SW([double]$xg, [double]$yg, [double]$zg) { return @(($xg - 39.370), ($zg + $script:H_PCB), (-($yg + 45.593))) }

# Sıradaki gün kodu: C:\Claude SolidWorks Örnekleri altında 261125-NNN dosyalarının en büyüğü + 1. KİLİT İÇİNDE, kayıttan hemen önce çağır.
function Siradaki-Kod {
    $enb = Get-ChildItem -LiteralPath 'C:\Claude SolidWorks Örnekleri' -Recurse -File -Filter "$($script:gunKodu)-*" -ErrorAction SilentlyContinue |
        ForEach-Object { if ($_.Name -match "^$($script:gunKodu)-(\d{3})") { [int]$Matches[1] } } | Measure-Object -Maximum
    $n = if ($enb.Count -gt 0) { $enb.Maximum + 1 } else { 1 }
    return ('{0}-{1:000}' -f $script:gunKodu, $n)
}
# Projede bu ada sahip dosya varsa yolunu döndürür (yeniden numaralamayı önler): Var-Olan 'Üst Kabuk' 'SLDPRT'
function Var-Olan([string]$ad, [string]$uzanti) {
    $f = Get-ChildItem -LiteralPath $script:proje -File -Filter "$($script:gunKodu)-* $ad.$uzanti" -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($f) { return $f.FullName } else { return $null }
}

function Acik-Belgeler { $liste = @(); $belge = [Sw]::Call($script:app, 'GetFirstDocument'); while ($belge) { $liste += [string][Sw]::Call($belge, 'GetTitle'); $belge = [Sw]::Call($belge, 'GetNext') }; return , $liste }
function Kutu {
    $bx = [Sw]::Call($script:doc, 'GetPartBox', $true)
    return ('{0:0.###} x {1:0.###} x {2:0.###} (X {3:0.###}…{4:0.###}, Y {5:0.###}…{6:0.###}, Z {7:0.###}…{8:0.###})' -f (($bx[3]-$bx[0])*1000), (($bx[4]-$bx[1])*1000), (($bx[5]-$bx[2])*1000), ($bx[0]*1000), ($bx[3]*1000), ($bx[1]*1000), ($bx[4]*1000), ($bx[2]*1000), ($bx[5]*1000))
}
function Kaydet {
    $sonuc = [Sw]::SaveChecked($script:doc, $script:yol, $false)
    Write-Host "  $sonuc"
    if (-not $sonuc.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $sonuc" }
}
function Uyari($unsur) {
    $prm = @($false); $pmod = New-Object Reflection.ParameterModifier 1; $pmod[0] = $true
    $kod = [System.__ComObject].InvokeMember('GetErrorCode2', [Reflection.BindingFlags]::InvokeMethod, $null, $unsur, $prm, @($pmod), $null, $null)
    return "hata kodu $kod, uyarı $($prm[0])"
}
function Agac {
    $liste = @(); $unsur = [Sw]::Call($script:doc, 'FirstFeature')
    while ($unsur) {
        $tn = [Sw]::Call($unsur, 'GetTypeName2')
        if ($tn -notmatch 'Folder|Sensor|Comments|Favorite|Selection|Eqn|Ink|Markup|DetailCabinet|Docs|History|MaterialFolder|EnvFolder|Live|Mate|CutList|SubWeld|SubAtom|Block|Grid|OriginProfileFeature|RefPlane|Annotation|Light|Camera') { $liste += "$([Sw]::Get($unsur,'Name')) [$tn] $(Uyari $unsur)" }
        $unsur = [Sw]::Call($unsur, 'GetNextFeature')
    }
    return , $liste
}
function DosyaCpm { return [System.__ComObject].InvokeMember('CustomPropertyManager', [Reflection.BindingFlags]::GetProperty, $null, [Sw]::Get($script:doc, 'Extension'), @('')) }

# ---------- Dış Gövde (şartname §1, DG1–DG8) — Grup A ajanı ekledi, 2026-11-26 ----------
# DURUM (2026-11-26): DG1–DG8 SW'de kanıtlı. DG6 R12 / R10 / R8 kurulamadı; lider S13 → SirtR 7.5, teğet yayılım kapalı (seçenek 194)
# varsayılan. R7.5 ön uçta duvar–siluet kenarı boyunca z −32.6'ya uzanan dar bir şerit verir (R7'de de aynı; bilinen, kabul).
# Beklenen: dolu 190 174.75, kabuk Et 2.0 27 882.14, Et 1.6 22 506.79 mm³; kesin kutu x ±32, y 2.4…39, z −48…74 (03 Betikler\ust_kabuk\notlar.md).
# Üst Kabuk ve iki tuş aynı dış yüzeyi bu fonksiyondan alır. Kilit ALINMIŞ olmalı; $script:doc hedef parça (şablondan yeni, boş).
# Kullanım:
#   Dis-Govde -Et 2.0 -Onek ''                          # Üst Kabuk ("Et" global değişkeni kabuğu sürer)
#   Dis-Govde -Et 1.6 -Onek '' -EtDegisken 'TusEt'      # Sağ / Sol Tuş ("TusEt" global değişkeni kabuğu sürer)
# -Onek: bütün DG unsur/taslak adlarının önüne eklenir ('' = şartnamedeki adlar; U14 denklemleri bu adlara bağlıdır).
# -SirtR (7.5, lider S13; yedek 7, altına inilmez) / -RadyusSiraTers / -SirtTegetYayilim (195; varsayılan kapalı 194). -UstKenarR: DG7 (yedek 5).
# -KabukYok: DG8'i kurma; -TaniModu: DG6 yayılma denetimini uyarıya çevirir (yalnız tanı denemesi, teslim parçasında kullanma).
# §0.2 global değişkenleri belgeye yazılır (EtDegisken'in değeri -Et olur). Sonuç $script:DisGovde (hashtable: Kutu, Hacim, Yuz, Log, Kenar6, Kenar7) ve dönüş değeri.
# Her unsurdan sonra unsur sayısı, GetErrorCode2, kesin kutu, hacim yazılır; beklenmeyen durumda istisna fırlatır (belgeyi kaydetme).
function Dis-Govde {
    param([double]$Et = 2.0, [string]$Onek = '', [string]$EtDegisken = 'Et', [double]$SirtR = 7.5, [double]$UstKenarR = 6.0,
          [switch]$RadyusSiraTers, [switch]$KabukYok, [switch]$TaniModu, [switch]$SirtTegetYayilim)
    # -SirtTegetYayilim: DG6'da teğet yayılım AÇIK (FeatureFillet3 seçenek 195). Varsayılan KAPALI (194; lider S13).
    $doc = $script:doc; $app = $script:app
    if ($null -eq $doc) { throw 'Dis-Govde: $script:doc yok' }
    $skm = [Sw]::Get($doc, 'SketchManager'); $fm = [Sw]::Get($doc, 'FeatureManager'); $ext = [Sw]::Get($doc, 'Extension')
    $dg = @{ sk = $null; log = (New-Object System.Collections.Generic.List[string]) }
    $Y0 = 2.4   # AyrimY (birleşim çizgisi)

    function DGYaz([string]$m) { Write-Host "  [DG] $m"; $dg.log.Add($m) }
    function DGP([double]$x, [double]$y, [double]$z) { return [Sw]::ToSketch($app, $dg.sk, $x / 1000, $y / 1000, $z / 1000) }
    function DGCizgi($a, $b) {
        $p = DGP $a[0] $a[1] $a[2]; $q = DGP $b[0] $b[1] $b[2]
        $s = [Sw]::Call($skm, 'CreateLine', $p[0], $p[1], 0.0, $q[0], $q[1], 0.0); if ($null -eq $s) { throw 'DG: çizgi oluşmadı' }; return $s
    }
    function DGYay($a, $b, $c) {
        $p = DGP $a[0] $a[1] $a[2]; $q = DGP $b[0] $b[1] $b[2]; $r = DGP $c[0] $c[1] $c[2]
        $s = [Sw]::Call($skm, 'Create3PointArc', $p[0], $p[1], 0.0, $q[0], $q[1], 0.0, $r[0], $r[1], 0.0); if ($null -eq $s) { throw 'DG: yay oluşmadı' }; return $s
    }
    # Yay orta noktası: merkez (u,w) ve iki uç (u,w) aynı düzlem koordinatında; kısa yayın ortası.
    function DGOrta([double]$cu, [double]$cw, [double]$r, [double]$au, [double]$aw, [double]$bu, [double]$bw) {
        $ta = [math]::Atan2($aw - $cw, $au - $cu); $tb = [math]::Atan2($bw - $cw, $bu - $cu); $d = $tb - $ta
        while ($d -gt [math]::PI) { $d -= 2 * [math]::PI }; while ($d -lt -[math]::PI) { $d += 2 * [math]::PI }
        $t = $ta + $d / 2; return @(($cu + $r * [math]::Cos($t)), ($cw + $r * [math]::Sin($t)))
    }
    function DGNokta($seg, $m) {
        $t = DGP $m[0] $m[1] $m[2]; $best = $null; $bd = 1e9
        foreach ($pp in @([Sw]::Call($seg, 'GetStartPoint2'), [Sw]::Call($seg, 'GetEndPoint2'))) {
            $d = [math]::Abs([Sw]::Num($pp, 'X') - $t[0]) + [math]::Abs([Sw]::Num($pp, 'Y') - $t[1]); if ($d -lt $bd) { $bd = $d; $best = $pp }
        }
        if ($bd -gt 2e-5) { throw "DG: uç nokta bulunamadı ($($m -join ', '); sapma $([math]::Round($bd*1000,4)) mm)" }
        return $best
    }
    function DGMerkez($seg) { return [Sw]::Call($seg, 'GetCenterPoint2') }
    function DGIliski($ogeler, [string]$il) {
        if ($il -eq 'sgMERGEPOINTS') {
            # Aynı koordinatta çizilen uçlar AddToDB açıkken de kendiliğinden ortak nokta olur (SW'de görüldü): zaten ortaksa atla.
            $ia = [Sw]::Call($ogeler[0], 'GetID'); $ib = [Sw]::Call($ogeler[1], 'GetID')
            if ($ia[0] -eq $ib[0] -and $ia[1] -eq $ib[1]) { return }
        }
        [void][Sw]::Call($doc, 'ClearSelection2', $true); $ilk = $true
        foreach ($o in $ogeler) {
            if ($o -is [string]) { if (-not [Sw]::SelectById($doc, 'Point1@Orijin', 'EXTSKETCHPOINT', (-not $ilk))) { throw 'DG: orijin seçilemedi' } }
            else { [Sw]::Sel($o, (-not $ilk)) }
            $ilk = $false
        }
        $rm = [Sw]::Get($dg.sk, 'RelationManager'); $n0 = [Sw]::Call($rm, 'GetRelationsCount', 0); $p0 = [Sw]::Call($dg.sk, 'GetSketchPointsCount2')
        [void][Sw]::Call($doc, 'SketchAddConstraints', $il); [void][Sw]::Call($doc, 'ClearSelection2', $true)
        $n1 = [Sw]::Call($rm, 'GetRelationsCount', 0); $p1 = [Sw]::Call($dg.sk, 'GetSketchPointsCount2')
        if ($n1 -le $n0 -and $p1 -ge $p0) { throw "DG: ilişki eklenmedi: $il" }
    }
    function DGOlcu($a, $b, [string]$tur, $yazi, [double]$degerMm, [string]$ad) {
        $t = DGP $yazi[0] $yazi[1] $yazi[2]
        $r = [Sw]::Dim($app, $doc, $a, $b, [char]$tur, $t[0], $t[1], $degerMm / 1000, $ad)
        if ($r -notmatch '@') { throw "DG: ölçü $ad → $r" }
    }
    function DGOrjOlcu($p, [string]$tur, $yazi, [double]$degerMm, [string]$ad) {
        $t = DGP $yazi[0] $yazi[1] $yazi[2]
        $r = [Sw]::DimToOrigin($app, $doc, $ext, $p, [char]$tur, $t[0], $t[1], $degerMm / 1000, $ad)
        if ($r -match 'EKLENEMED') { throw "DG: ölçü $r" }
    }
    function DGAci($l1, $l2, $yazi, [double]$derece, [string]$ad) {
        $tog = [Sw]::Call($app, 'GetUserPreferenceToggle', 10); [void][Sw]::Call($app, 'SetUserPreferenceToggle', 10, $false)
        [void][Sw]::Call($doc, 'ClearSelection2', $true); [Sw]::Sel($l1, $false); [Sw]::Sel($l2, $true)
        $t = DGP $yazi[0] $yazi[1] $yazi[2]; $m = [Sw]::SketchToModel($dg.sk, $t[0], $t[1])
        $dd = [Sw]::Call($doc, 'AddDimension2', $m[0], $m[1], $m[2])
        [void][Sw]::Call($app, 'SetUserPreferenceToggle', 10, $tog); [void][Sw]::Call($doc, 'ClearSelection2', $true)
        if ($null -eq $dd) { throw "DG: açı ölçüsü eklenemedi ($ad)" }
        $dim = [Sw]::Call($dd, 'GetDimension2', 0); $ilk = [double][Sw]::Get($dim, 'SystemValue') * 180 / [math]::PI
        if ([math]::Abs($ilk - $derece) -gt 10) { throw "DG: açı ölçüsü yanlış çeyrekte ($ad ilk değer $([math]::Round($ilk,3))°)" }
        $r = [Sw]::Call($dim, 'SetSystemValue3', ($derece * [math]::PI / 180), 1, $null); [Sw]::Set($dim, 'Name', $ad)
        if ($r -ne 0) { throw "DG: açı değeri yazılamadı ($ad, $r)" }
    }
    function DGTaslakAc([string]$duzlem) {
        [void][Sw]::Call($doc, 'ClearSelection2', $true)
        if (-not [Sw]::SelectById($doc, $duzlem, 'PLANE', $false)) { throw "DG: düzlem yok: $duzlem" }
        [void][Sw]::Call($doc, 'InsertSketch2', $true); $dg.sk = [Sw]::Call($doc, 'GetActiveSketch2'); if ($null -eq $dg.sk) { throw 'DG: taslak açılmadı' }
    }
    function DGTaslakKapat([string]$ad, [object[]]$denetim) {
        $durum = [Sw]::Call($dg.sk, 'GetConstrainedStatus')
        # Denetim noktaları: @( @(sketchSeg/point, model x,y,z) ...) → çözümden sonra yerinde mi
        foreach ($d in $denetim) {
            $t = DGP $d[1] $d[2] $d[3]; $pp = $d[0]
            $sap = [math]::Abs([Sw]::Num($pp, 'X') - $t[0]) + [math]::Abs([Sw]::Num($pp, 'Y') - $t[1])
            if ($sap -gt 2e-5) { throw "DG: $ad çözümden sonra nokta kaydı ($($d[1]), $($d[2]), $($d[3]); $([math]::Round($sap*1000,4)) mm)" }
        }
        $once = @(); $f = [Sw]::Call($doc, 'FirstFeature'); while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -eq 'ProfileFeature') { $once += [string][Sw]::Get($f, 'Name') }; $f = [Sw]::Call($f, 'GetNextFeature') }
        [void][Sw]::Call($doc, 'InsertSketch2', $true)
        $yeni = $null; $f = [Sw]::Call($doc, 'FirstFeature'); while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -eq 'ProfileFeature') { $yeni = $f }; $f = [Sw]::Call($f, 'GetNextFeature') }
        [Sw]::Set($yeni, 'Name', $ad); if ([string][Sw]::Get($yeni, 'Name') -ne $ad) { throw "DG: taslak adlandırılamadı: $ad" }
        DGYaz "$ad durum $durum"
        if ($durum -ne 3) { throw "DG: $ad tam tanımlı değil (durum $durum)" }
        $dg.sk = $null
        [void][Sw]::Call($doc, 'ClearSelection2', $true); [void][Sw]::SelectById($doc, $ad, 'SKETCH', $false)
    }
    function DGKutuMetni { $k = [Yuzey]::KesinKutu($doc, 0); if ($null -eq $k) { return 'kutu yok' }; return ('x {0:0.###}…{1:0.###}, y {2:0.###}…{3:0.###}, z {4:0.###}…{5:0.###}' -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000)) }
    function DGUnsur([scriptblock]$cagri, [string]$ad) {
        $n0 = [Sw]::Call($doc, 'GetFeatureCount'); $v0 = [Sw]::Hacim($doc)
        $null = & $cagri
        $n1 = [Sw]::Call($doc, 'GetFeatureCount'); if ($n1 -le $n0) { throw "DG: $ad oluşmadı (unsur $n0 → $n1)" }
        $f = [Sw]::Call($doc, 'FeatureByPositionReverse', 0)
        [Sw]::Set($f, 'Name', $ad); if ([string][Sw]::Get($f, 'Name') -ne $ad) { throw "DG: $ad adlandırılamadı" }
        $prm = @($false); $pmod = New-Object Reflection.ParameterModifier 1; $pmod[0] = $true
        $kod = [System.__ComObject].InvokeMember('GetErrorCode2', [Reflection.BindingFlags]::InvokeMethod, $null, $f, $prm, @($pmod), $null, $null)
        $v1 = [Sw]::Hacim($doc)
        DGYaz ("{0} [{1}] hata {2} uyarı {3}; unsur {4}→{5}; hacim {6:0.0}→{7:0.0} mm³; {8}" -f $ad, [Sw]::Call($f, 'GetTypeName2'), $kod, $prm[0], $n0, $n1, $v0, $v1, (DGKutuMetni))
        if ($kod -ne 0) { throw "DG: $ad hata kodu $kod" }
        return $f
    }
    function DGKutuDenetle([string]$ad, [double]$x0, [double]$x1, [double]$y0, [double]$y1, [double]$z0, [double]$z1, [double]$tol) {
        $k = [Yuzey]::KesinKutu($doc, 0); if ($null -eq $k) { throw "DG: $ad kesin kutu null" }
        $bek = @($x0, $y0, $z0, $x1, $y1, $z1)
        for ($i = 0; $i -lt 6; $i++) { if ([math]::Abs($k[$i] * 1000 - $bek[$i]) -gt $tol) { throw "DG: $ad kesin kutu beklenenden farklı: $(DGKutuMetni) (beklenen x $x0…$x1, y $y0…$y1, z $z0…$z1, ±$tol)" } }
    }
    # Seçili kenarları uç noktalarından zincirlere ayır (teğet sürekli kenar dizileri ayrı sayılmasın diye).
    function DGZincir {
        $sm = [Sw]::Get($doc, 'SelectionManager'); $n = [Sw]::Call($sm, 'GetSelectedObjectCount2', -1); $uc = @()
        for ($i = 1; $i -le $n; $i++) {
            $e = [Sw]::Call($sm, 'GetSelectedObject6', $i, -1)
            $a = [Sw]::Call([Sw]::Call($e, 'GetStartVertex'), 'GetPoint'); $b = [Sw]::Call([Sw]::Call($e, 'GetEndVertex'), 'GetPoint')
            $uc += , @($a[0], $a[1], $a[2], $b[0], $b[1], $b[2])
        }
        $grup = @(0..($uc.Count - 1)); $degisti = $true
        while ($degisti) {
            $degisti = $false
            for ($i = 0; $i -lt $uc.Count; $i++) { for ($j = 0; $j -lt $uc.Count; $j++) {
                if ($grup[$i] -eq $grup[$j]) { continue }
                $ei = $uc[$i]; $ej = $uc[$j]; $temas = $false
                foreach ($pi in @(0, 3)) { foreach ($pj in @(0, 3)) { if ([math]::Abs($ei[$pi] - $ej[$pj]) + [math]::Abs($ei[$pi+1] - $ej[$pj+1]) + [math]::Abs($ei[$pi+2] - $ej[$pj+2]) -lt 1e-6) { $temas = $true } } }
                if ($temas) { $g = [math]::Min($grup[$i], $grup[$j]); $eski = [math]::Max($grup[$i], $grup[$j]); for ($k = 0; $k -lt $uc.Count; $k++) { if ($grup[$k] -eq $eski) { $grup[$k] = $g } }; $degisti = $true }
            } }
        }
        $ozet = @(); foreach ($g in ($grup | Sort-Object -Unique)) {
            $zs = @(); for ($k = 0; $k -lt $uc.Count; $k++) { if ($grup[$k] -eq $g) { $zs += $uc[$k][2] * 1000; $zs += $uc[$k][5] * 1000 } }
            $xs = @(); for ($k = 0; $k -lt $uc.Count; $k++) { if ($grup[$k] -eq $g) { $xs += $uc[$k][0] * 1000; $xs += $uc[$k][3] * 1000 } }
            $ozet += ('zincir {0} kenar, x {1:0.0}…{2:0.0}, z {3:0.0}…{4:0.0}' -f @($grup | Where-Object { $_ -eq $g }).Count, ($xs | Measure-Object -Minimum).Minimum, ($xs | Measure-Object -Maximum).Maximum, ($zs | Measure-Object -Minimum).Minimum, ($zs | Measure-Object -Maximum).Maximum)
        }
        return , @($n, @($grup | Sort-Object -Unique).Count, ($ozet -join '; '))
    }
    function DGDenklem([string]$metin) {
        $em = [Sw]::Call($doc, 'GetEquationMgr'); $r = [Sw]::Call($em, 'Add2', -1, $metin, $true)
        if ($r -lt 0) { throw "DG: denklem reddedildi: $metin" }
        return $r
    }

    # ---- §0.2 global değişkenleri ----
    $glob = [ordered]@{ 'Et' = '2'; 'TusEt' = '1.6'; 'TusBosluk' = '0.35'; 'TekerYarikBosluk' = '0.6'; 'Kayar' = '0.2'; 'PlungerBosluk' = '0.2'; 'Strok' = '0.9';
        'AyrimY' = '2.4'; 'TabanAltY' = '0.4'; 'KartAltY' = '5.85'; 'KartUstY' = '7.445'; 'EksBosluk' = '0.25'; 'PenOfset' = '3'; 'TusOfset' = '"PenOfset" + "TusBosluk"';
        'PulT' = '0.3'; 'CentikPayUSB' = '0.15'; 'KabloY' = '"AyrimY" + 4.5 / 2'; 'DurBilezikCap' = '2' }
    if (-not $glob.Contains($EtDegisken)) { throw "DG: EtDegisken '$EtDegisken' §0.2 listesinde yok" }
    $glob[$EtDegisken] = ([string]$Et).Replace(',', '.')
    $em = [Sw]::Call($doc, 'GetEquationMgr'); $mevcut = @(); $ne = [Sw]::Call($em, 'GetCount')
    for ($i = 0; $i -lt $ne; $i++) { $mevcut += [string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)) }
    foreach ($ad in $glob.Keys) {
        if ($mevcut | Where-Object { $_ -match ('^\s*"' + [regex]::Escape($ad) + '"\s*=') }) { DGYaz "global $ad zaten var, yazılmadı"; continue }
        [void](DGDenklem ('"{0}" = {1}' -f $ad, $glob[$ad]))
    }
    DGYaz "global değişkenler: $($glob.Count) ($EtDegisken = $($glob[$EtDegisken]))"

    # ---- DG1 Ayrım Düzlemi ----
    [void][Sw]::Call($doc, 'ClearSelection2', $true)
    if (-not [Sw]::SelectById($doc, 'Üst Düzlem', 'PLANE', $false)) { throw 'DG: Üst Düzlem seçilemedi' }
    $adDuz = $Onek + 'Ayrım Düzlemi'
    $pl = DGUnsur { [Sw]::OffsetPlane($doc, $Y0 / 1000, $false) } $adDuz
    $tf = [Sw]::Get([Sw]::Get([Sw]::Call($pl, 'GetSpecificFeature2'), 'Transform'), 'ArrayData')
    if ([math]::Abs($tf[10] - $Y0 / 1000) -gt 1e-7) { throw "DG: Ayrım Düzlemi konumu y $($tf[10]*1000) (beklenen +$Y0)" }
    [void][Sw]::RenameDim($doc, "D1@$adDuz", 'AyrimY')

    # ---- DG2 Gövde Kütüğü Taslağı (üstten kontur, x-z; y = 2.4) ----
    $adKT = $Onek + 'Gövde Kütüğü Taslağı'
    DGTaslakAc $adDuz
    $es = DGP 10 $Y0 -20; DGYaz ("eşleme denetimi (Ayrım Düzlemi): model (10, 2.4, -20) → taslak ({0:0.###}, {1:0.###}) mm; şartname (x, -z) = (10, 20)" -f ($es[0]*1000), ($es[1]*1000))
    $pFR = @(20.356, $Y0, -45.367); $pFL = @(-20.356, $Y0, -45.367); $pFM = @(0, $Y0, -48)
    $pKR = @(30.043, $Y0, -33.135); $pKL = @(-30.043, $Y0, -33.135)
    $pLR = @(31.989, $Y0, 41.162); $pLL = @(-31.989, $Y0, 41.162); $pRA = @(0, $Y0, 74)
    $o = DGOrta 17.048 -32.795 13 20.356 -45.367 30.043 -33.135; $pKRm = @($o[0], $Y0, $o[1]); $pKLm = @(-$o[0], $Y0, $o[1])
    [Sw]::Set($skm, 'AddToDB', $true)
    try {
        $onY = DGYay $pFL $pFR $pFM; $aKR = DGYay $pFR $pKR $pKRm; $aKL = DGYay $pFL $pKL $pKLm
        $yR = DGCizgi $pKR $pLR; $yL = DGCizgi $pKL $pLL; $arY = DGYay $pLR $pLL $pRA
        $eks = DGCizgi $pFM $pRA
    } finally { [Sw]::Set($skm, 'AddToDB', $false) }
    [Sw]::Set($eks, 'ConstructionGeometry', $true)
    DGIliski @((DGNokta $onY $pFR), (DGNokta $aKR $pFR)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $aKR $pKR), (DGNokta $yR $pKR)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $yR $pLR), (DGNokta $arY $pLR)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $arY $pLL), (DGNokta $yL $pLL)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $yL $pKL), (DGNokta $aKL $pKL)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $aKL $pFL), (DGNokta $onY $pFL)) 'sgMERGEPOINTS'
    DGIliski @($eks) 'sgVERTICAL2D'
    DGIliski @($eks, 'ORIJIN') 'sgCOINCIDENT'
    DGIliski @((DGNokta $eks $pFM), $onY) 'sgCOINCIDENT'
    DGIliski @((DGNokta $eks $pRA), $arY) 'sgCOINCIDENT'
    DGIliski @((DGMerkez $onY), $eks) 'sgCOINCIDENT'
    DGIliski @((DGMerkez $arY), $eks) 'sgCOINCIDENT'
    DGIliski @($onY, $aKR) 'sgTANGENT'; DGIliski @($aKR, $yR) 'sgTANGENT'; DGIliski @($yR, $arY) 'sgTANGENT'
    DGIliski @($onY, $aKL) 'sgTANGENT'; DGIliski @($aKL, $yL) 'sgTANGENT'; DGIliski @($yL, $arY) 'sgTANGENT'
    DGIliski @((DGMerkez $aKL), (DGMerkez $aKR), $eks) 'sgSYMMETRIC'
    DGOlcu $onY $null 'a' @(9, $Y0, -56) 80 'OnR'
    DGOlcu $aKR $null 'a' @(36, $Y0, -48) 13 'KoseR'
    DGOlcu $arY $null 'a' @(14, $Y0, 82) 32 'ArkaR'
    DGAci $yR $eks @(16, $Y0, 55) 1.5 'YanAci'
    DGOrjOlcu (DGNokta $eks $pFM) 'v' @(-10, $Y0, -24) 48 'OnUcZ'
    DGOlcu $eks $null 'a' @(-8, $Y0, 20) 122 'Boy'
    DGTaslakKapat $adKT @(@((DGNokta $yR $pKR), 30.043, $Y0, -33.135), @((DGNokta $yR $pLR), 31.989, $Y0, 41.162), @((DGNokta $aKL $pFL), -20.356, $Y0, -45.367))

    # ---- DG3 Gövde Kütüğü ----
    $adK = $Onek + 'Gövde Kütüğü'
    [void](DGUnsur { [Sw]::Extrude($doc, 0, 0.0476) } $adK)
    [void][Sw]::RenameDim($doc, "D1@$adK", 'KutukBoy')
    DGKutuDenetle $adK -31.99 31.99 2.4 50 -48 74 0.05

    # ---- DG4 Yan Siluet Taslağı → Yan Siluet Kesimi (Sağ Düzlem; z-y) ----
    $adST = $Onek + 'Yan Siluet Taslağı'
    DGTaslakAc 'Sağ Düzlem'
    $es = DGP 0 10 -20; DGYaz ("eşleme denetimi (Sağ Düzlem): model (0, 10, -20) → taslak ({0:0.###}, {1:0.###}) mm; şartname (-z, y) = (20, 10)" -f ($es[0]*1000), ($es[1]*1000))
    function DGSP([double]$z, [double]$y) { return @(0.0, $y, $z) }
    $Pst = DGSP -63 18.451; $T1 = DGSP -32.622 20.575; $T2 = DGSP 4.599 32.793; $Top = DGSP 26 39; $T3 = DGSP 70.074 23.383; $T4 = DGSP 76 10.952
    $P80b = DGSP 80 10.952; $P80t = DGSP 80 60; $Pm63 = DGSP -63 60
    $m1 = DGOrta -38.203 100.38 80 -32.622 20.575 4.599 32.793; $m2 = DGOrta 26 -1 40 4.599 32.793 26 39
    $m3 = DGOrta 26 -31 70 26 39 70.074 23.383; $m4 = DGOrta 60 10.952 16 70.074 23.383 76 10.952
    [Sw]::Set($skm, 'AddToDB', $true)
    try {
        $L1 = DGCizgi $Pst $T1; $A1 = DGYay $T1 $T2 (DGSP $m1[0] $m1[1]); $A2 = DGYay $T2 $Top (DGSP $m2[0] $m2[1]); $A3 = DGYay $Top $T3 (DGSP $m3[0] $m3[1])
        $A4 = DGYay $T3 $T4 (DGSP $m4[0] $m4[1]); $L2 = DGCizgi $T4 $P80b; $L3 = DGCizgi $P80b $P80t; $L4 = DGCizgi $P80t $Pm63; $L5 = DGCizgi $Pm63 $Pst
        $qs = DGP 0 19.5 -48; $Q = [Sw]::Call($skm, 'CreatePoint', $qs[0], $qs[1], 0.0); if ($null -eq $Q) { throw 'DG: nokta oluşmadı' }
    } finally { [Sw]::Set($skm, 'AddToDB', $false) }
    DGIliski @((DGNokta $L1 $T1), (DGNokta $A1 $T1)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $A1 $T2), (DGNokta $A2 $T2)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $A2 $Top), (DGNokta $A3 $Top)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $A3 $T3), (DGNokta $A4 $T3)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $A4 $T4), (DGNokta $L2 $T4)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $L2 $P80b), (DGNokta $L3 $P80b)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $L3 $P80t), (DGNokta $L4 $P80t)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $L4 $Pm63), (DGNokta $L5 $Pm63)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $L5 $Pst), (DGNokta $L1 $Pst)) 'sgMERGEPOINTS'
    DGIliski @($L1, $A1) 'sgTANGENT'; DGIliski @($A1, $A2) 'sgTANGENT'; DGIliski @($A2, $A3) 'sgTANGENT'; DGIliski @($A3, $A4) 'sgTANGENT'
    DGIliski @($L2) 'sgHORIZONTAL2D'; DGIliski @($L3) 'sgVERTICAL2D'; DGIliski @($L4) 'sgHORIZONTAL2D'; DGIliski @($L5) 'sgVERTICAL2D'
    DGIliski @($Q, $L1) 'sgCOINCIDENT'
    DGIliski @((DGMerkez $A2), (DGMerkez $A3)) 'sgVERTICALPOINTS2D'
    DGIliski @((DGNokta $A4 $T4), (DGMerkez $A4)) 'sgHORIZONTALPOINTS2D'
    DGOrjOlcu $Q 'h' (DGSP -24 8) 48 'OnYZ'
    DGOrjOlcu $Q 'v' (DGSP -54 10) 19.5 'OnY'
    DGAci $L1 $L4 (DGSP -20 45) 4 'OnEgim'
    DGOrjOlcu (DGNokta $L1 $Pst) 'h' (DGSP -31 6) 63 'SilBasZ'
    DGOlcu $A1 $null 'a' (DGSP -18 50) 80 'IcR'
    DGOlcu $A2 $null 'a' (DGSP 12 48) 40 'OnSirtR'
    DGOrjOlcu (DGNokta $A2 $Top) 'h' (DGSP 13 52) 26 'TepeZ'
    DGOrjOlcu (DGNokta $A2 $Top) 'v' (DGSP 32 20) 39 'TepeY'
    DGOlcu $A3 $null 'a' (DGSP 50 45) 70 'ArkaSirtR'
    DGOlcu $A4 $null 'a' (DGSP 72 30) 16 'SonR'
    DGOrjOlcu (DGNokta $L2 $T4) 'h' (DGSP 38 -6) 76 'SonZ'
    DGOrjOlcu (DGNokta $L3 $P80b) 'h' (DGSP 40 -12) 80 'SilSonZ'
    DGOrjOlcu (DGNokta $L3 $P80t) 'v' (DGSP 86 30) 60 'KapanisY'
    DGTaslakKapat $adST @(@((DGNokta $A1 $T2), 0, 32.793, 4.599), @((DGNokta $A3 $T3), 0, 23.383, 70.074), @((DGNokta $L1 $T1), 0, 20.575, -32.622))
    $adS = $Onek + 'Yan Siluet Kesimi'
    [void](DGUnsur { [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01) } $adS)
    DGKutuDenetle $adS -31.99 31.99 2.4 39 -48 74 0.05

    # ---- DG5 Kesit Taslağı → Kesit Kesimi (Ön Düzlem; x-y) ----
    $adCT = $Onek + 'Kesit Taslağı'
    DGTaslakAc 'Ön Düzlem'
    $es = DGP 10 20 0; DGYaz ("eşleme denetimi (Ön Düzlem): model (10, 20, 0) → taslak ({0:0.###}, {1:0.###}) mm; şartname (x, y) = (10, 20)" -f ($es[0]*1000), ($es[1]*1000))
    $TR = @(28.266, 32.361, 0); $TL = @(-28.266, 32.361, 0); $CT = @(0, 44, 0); $P33 = @(33, 21, 0); $Pm33 = @(-33, 21, 0); $TRc = @(33, 60, 0); $TLc = @(-33, 60, 0)
    $mr = DGOrta 17 21 16 28.266 32.361 33 21
    [Sw]::Set($skm, 'AddToDB', $true)
    try {
        $Am = DGYay $TL $TR $CT; $Ar = DGYay $TR $P33 @($mr[0], $mr[1], 0); $Al = DGYay $TL $Pm33 @(-$mr[0], $mr[1], 0)
        $Lr = DGCizgi $P33 $TRc; $Lt = DGCizgi $TRc $TLc; $Ll = DGCizgi $TLc $Pm33; $cl = DGCizgi @(0, 0, 0) $CT
    } finally { [Sw]::Set($skm, 'AddToDB', $false) }
    [Sw]::Set($cl, 'ConstructionGeometry', $true)
    DGIliski @((DGNokta $Am $TR), (DGNokta $Ar $TR)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $Am $TL), (DGNokta $Al $TL)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $Ar $P33), (DGNokta $Lr $P33)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $Lr $TRc), (DGNokta $Lt $TRc)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $Lt $TLc), (DGNokta $Ll $TLc)) 'sgMERGEPOINTS'
    DGIliski @((DGNokta $Ll $Pm33), (DGNokta $Al $Pm33)) 'sgMERGEPOINTS'
    DGIliski @($cl) 'sgVERTICAL2D'
    DGIliski @((DGNokta $cl @(0, 0, 0)), 'ORIJIN') 'sgCOINCIDENT'
    DGIliski @((DGNokta $cl $CT), $Am) 'sgCOINCIDENT'
    DGIliski @((DGMerkez $Am), $cl) 'sgCOINCIDENT'
    DGIliski @($Am, $Ar) 'sgTANGENT'; DGIliski @($Am, $Al) 'sgTANGENT'
    DGIliski @((DGNokta $Ar $P33), (DGMerkez $Ar)) 'sgHORIZONTALPOINTS2D'
    DGIliski @((DGNokta $Al $Pm33), (DGMerkez $Al)) 'sgHORIZONTALPOINTS2D'
    DGIliski @($Lr) 'sgVERTICAL2D'; DGIliski @($Lt) 'sgHORIZONTAL2D'; DGIliski @($Ll) 'sgVERTICAL2D'
    DGIliski @((DGMerkez $Al), (DGMerkez $Ar), $cl) 'sgSYMMETRIC'
    DGOlcu $cl $null 'a' @(-6, 30, 0) 44 'KesitTepe'
    DGOlcu $Ar $null 'a' @(38, 34, 0) 16 'YanR'
    DGOrjOlcu (DGNokta $Lr $P33) 'h' @(16, 10, 0) 33 'DuseyX'
    DGOrjOlcu (DGNokta $Lr $P33) 'v' @(40, 10, 0) 21 'DuseyY'
    DGOrjOlcu (DGNokta $Lr $TRc) 'v' @(42, 50, 0) 60 'KesitKapanisY'
    DGTaslakKapat $adCT @(@((DGNokta $Ar $TR), 28.266, 32.361, 0), @((DGNokta $Al $TL), -28.266, 32.361, 0))
    $adC = $Onek + 'Kesit Kesimi'
    [void](DGUnsur { [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01) } $adC)
    DGKutuDenetle $adC -31.99 31.99 2.4 39 -48 74 0.05
    $vKesim = [Sw]::Hacim($doc)

    # ---- DG6 / DG7 radyuslar (İSTİSNA 3: kabuktan önce) ----
    # Ad biçimi değişmez kültürle (Türkçe yerelde -f "7,5" yazar; kardeş proje dersi 7)
    $inv = [Globalization.CultureInfo]::InvariantCulture
    $adR12 = $Onek + [string]::Format($inv, 'Sırt Radyusu R{0}', $SirtR); $adR6 = $Onek + [string]::Format($inv, 'Üst Kenar Radyusları R{0}', $UstKenarR)
    $sirtSecenek = if ($SirtTegetYayilim) { 195 } else { 194 }   # 1 teğet yayılım + 2 sabit R + 64 kenar ekle + 128 unsurları koru
    DGYaz "DG6 seçenek $sirtSecenek (teğet yayılım $(if ($SirtTegetYayilim) { 'açık' } else { 'kapalı' })), SirtR $([string]::Format($inv, '{0}', $SirtR))"
    $dg.Kenar6 = ''; $dg.Kenar7 = ''
    $sirt = {
        $n = [Yuzey]::UnsurlarArasiKenarSec($doc, [string[]]@($adS), [string[]]@($adC), $false)
        $z = DGZincir; $dg.Kenar6 = "seçilen kenar $($z[0]), zincir $($z[1]): $($z[2])"; DGYaz "DG6 $($dg.Kenar6)"
        if ($z[1] -ne 2) { throw "DG: DG6 kenar zinciri 2 değil ($($z[1]))" }
        $sm6 = [Sw]::Get($doc, 'SelectionManager'); $zk = @()
        for ($i = 1; $i -le $z[0]; $i++) { $e = [Sw]::Call($sm6, 'GetSelectedObject6', $i, -1); foreach ($vx in @([Sw]::Call($e, 'GetStartVertex'), [Sw]::Call($e, 'GetEndVertex'))) { $zk += ([Sw]::Call($vx, 'GetPoint'))[2] * 1000 } }
        $zmin = ($zk | Measure-Object -Minimum).Minimum; $zmax = ($zk | Measure-Object -Maximum).Maximum
        $f = DGUnsur { $fm.GetType().InvokeMember('FeatureFillet3', [Reflection.BindingFlags]::InvokeMethod, $null, $fm, @($sirtSecenek, ($SirtR / 1000), 0, 0, $null, $null, $null)) } $adR12
        [void][Sw]::RenameDim($doc, "D1@$adR12", 'SirtR')
        # Uçlarda beklenmeyen yüz: radyus yüzleri z [−32.7 (siluet T1: bilinen ön uç şeridi), zmax + SirtR] içinde ve 10 yüz (DG7 öncesi; DG7 sonrası 12) (R7 ve R7.5'te
        # kanıtlı; teğet yayılım kapalıyken de aynı; 2026-11-26 dg6_yuz_tani.ps1). Şerit dışı yayılma ya da farklı yüz sayısı → istisna.
        $yzl = @([Sw]::Call($f, 'GetFaces')); $tasan = @(); if ($yzl.Count -ne 10) { $tasan += "yüz sayısı $($yzl.Count) (beklenen 10)" }
        foreach ($yz in $yzl) { $bx = [Sw]::Call($yz, 'GetBox'); if ($bx[2] * 1000 -lt -32.7 -or $bx[5] * 1000 -gt $zmax + $SirtR) { $tasan += ('z {0:0.0}…{1:0.0}' -f ($bx[2]*1000), ($bx[5]*1000)) } }
        if ($tasan.Count -gt 0) { $m = "DG6 radyusu kenar aralığının (z $([math]::Round($zmin,1))…$([math]::Round($zmax,1))) dışına yayıldı: $($tasan -join '; ')"; if ($TaniModu) { DGYaz "UYARI $m" } else { throw "DG: $m" } }
    }
    $kenar = {
        $bset = if ($RadyusSiraTers) { [string[]]@($adS, $adC) } else { [string[]]@($adS, $adC, $adR12) }
        $n = [Yuzey]::UnsurlarArasiKenarSec($doc, [string[]]@($adK), $bset, $false)
        $z = DGZincir; $dg.Kenar7 = "seçilen kenar $($z[0]), zincir $($z[1]): $($z[2])"; DGYaz "DG7 $($dg.Kenar7)"
        $altKenar = $false
        $sm = [Sw]::Get($doc, 'SelectionManager'); for ($i = 1; $i -le $z[0]; $i++) { $e = [Sw]::Call($sm, 'GetSelectedObject6', $i, -1); foreach ($vx in @([Sw]::Call($e, 'GetStartVertex'), [Sw]::Call($e, 'GetEndVertex'))) { $pt = [Sw]::Call($vx, 'GetPoint'); if ($pt[1] -lt 0.0025) { $altKenar = $true } } }
        if ($altKenar) { throw 'DG: DG7 seçiminde alt kenar (y 2.4) var' }
        $f = DGUnsur { [Sw]::Fillet($fm, $UstKenarR / 1000) } $adR6
        [void][Sw]::RenameDim($doc, "D1@$adR6", 'UstKenarR')
    }
    if ($RadyusSiraTers) { & $kenar; DGKutuDenetle $adR6 -31.99 31.99 2.4 39 -48 74 0.05; & $sirt; DGKutuDenetle $adR12 -31.99 31.99 2.4 39 -48 74 0.05 }
    else { & $sirt; DGKutuDenetle $adR12 -31.99 31.99 2.4 39 -48 74 0.05; & $kenar; DGKutuDenetle $adR6 -31.99 31.99 2.4 39 -48 74 0.05 }
    $vDolu = [Sw]::Hacim($doc)
    $dg.YuzDolu = [SwStl]::FaceStats($doc); DGYaz "dolu gövde: hacim $([math]::Round($vDolu,1)) mm³ (radyussuz $([math]::Round($vKesim,1))), yüzler $($dg.YuzDolu)"

    # ---- DG8 Kabuk ----
    $adKb = $Onek + 'Kabuk'
    $kutuOnce = [Yuzey]::KesinKutu($doc, 0)
    if (-not $KabukYok) {
        [void][Sw]::Call($doc, 'ClearSelection2', $true)
        if (-not [Sw]::SelectPlanarFace($doc, 0, -1, 0, -$Y0 / 1000, $false)) { throw 'DG: ağız yüzü (y 2.4) seçilemedi' }
        $n0 = [Sw]::Call($doc, 'GetFeatureCount'); $v0 = [Sw]::Hacim($doc)
        $kf = [Yuzey]::Kabuk($doc, $Et / 1000, $false, $adKb)
        if ($null -eq $kf -or [Yuzey]::SonHata -ne '') { throw "DG: Kabuk oluşmadı / bozuk: $([Yuzey]::SonHata)" }
        $prm = @($false); $pmod = New-Object Reflection.ParameterModifier 1; $pmod[0] = $true
        $kod = [System.__ComObject].InvokeMember('GetErrorCode2', [Reflection.BindingFlags]::InvokeMethod, $null, $kf, $prm, @($pmod), $null, $null)
        DGYaz ("{0} [Shell] hata {1}; unsur {2}→{3}; hacim {4:0.0}→{5:0.0} mm³; {6}" -f $adKb, $kod, $n0, [Sw]::Call($doc, 'GetFeatureCount'), $v0, [Sw]::Hacim($doc), (DGKutuMetni))
        if ($kod -ne 0) { throw "DG: Kabuk hata kodu $kod" }
        $kutuSonra = [Yuzey]::KesinKutu($doc, 0)
        for ($i = 0; $i -lt 6; $i++) { if ([math]::Abs($kutuSonra[$i] - $kutuOnce[$i]) -gt 1e-5) { throw "DG: Kabuk dış kutuyu değiştirdi: $(DGKutuMetni)" } }
        [void][Sw]::RenameDim($doc, "D1@$adKb", 'KabukEt')
    }

    # ---- Ölçü bağları (denklem) ----
    $baglar = @(('"AyrimY@{0}" = "AyrimY"' -f $adDuz), ('"OnYZ@{0}" = "OnUcZ@{1}"' -f $adST, $adKT), ('"KesitKapanisY@{0}" = "KapanisY@{1}"' -f $adCT, $adST))
    if (-not $KabukYok) { $baglar += ('"KabukEt@{0}" = "{1}"' -f $adKb, $EtDegisken) }
    foreach ($b in $baglar) { [void](DGDenklem $b) }
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    DGYaz "ölçü bağları: $($baglar.Count) denklem; rebuild sonrası $(DGKutuMetni), hacim $([math]::Round([Sw]::Hacim($doc),1)) mm³"

    # ---- Klasör ----
    $uns = @($adDuz, $adK, $adS, $adC); if ($RadyusSiraTers) { $uns += $adR6; $uns += $adR12 } else { $uns += $adR12; $uns += $adR6 }; if (-not $KabukYok) { $uns += $adKb }
    $kl = [Yuzey]::Klasor($doc, [string[]]$uns, ($Onek + 'Dış Gövde'))
    if ($null -eq $kl) { DGYaz "klasör kurulamadı: $([Yuzey]::SonHata)" } else { DGYaz "klasör: $($Onek)Dış Gövde ($($uns.Count) unsur)" }
    [void][Sw]::Call($doc, 'ClearSelection2', $true)

    $k = [Yuzey]::KesinKutu($doc, 0)
    $script:DisGovde = @{ Kutu = $k; KutuMetni = (DGKutuMetni); Hacim = [Sw]::Hacim($doc); HacimDolu = $vDolu; HacimRadyussuz = $vKesim; Yuz = [SwStl]::FaceStats($doc); YuzDolu = $dg.YuzDolu; Kenar6 = $dg.Kenar6; Kenar7 = $dg.Kenar7; Log = $dg.log.ToArray() }
    return $script:DisGovde
}
