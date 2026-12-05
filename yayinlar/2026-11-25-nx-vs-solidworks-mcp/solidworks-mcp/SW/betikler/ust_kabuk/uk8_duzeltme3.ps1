# Üst Kabuk düzeltme turu 3 (2026-11-26, Görev B):
#  (1) U10 Menteşe Pim Delikleri Ø1.8: kör 12.0 → 11.6 (118° uç konisi kulak 2 dış yüzünü x 21.5'te deliyordu; uç et ≥ 0.3)
#  (2) U9 Arka Insert Delikleri Ø3.2: kör 4.0 → 3.5 (uç konisi üstünde kule tepesi eti 0.34 → ≥ 0.8); ad Ø3.2x4 → Ø3.2x3.5
#  (3) Ön kule üst bölümünün SW1/SW2 çentiği üstündeki aşağı bakan yüzü ölçülür (değişiklik yok, karar notta)
# Her ölçüm öncesi/sonrası: ışın (RayIntersections), GetErrorCode2, KesinKutu, hacim; sonda Rapor3 + kayıt.
# Belge tam YOLla eşlenir; önceden açık değilse sonda kapatılır (yalnız kendi açtığı).
param([switch]$KuruCalisma)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-B-uk-duzeltme3' 5
$benimBaslik = $null; $acikOnce = $false; $eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    if (-not ('DenetimUk' -as [type])) { Add-Type -Path 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim UK\DenetimUk.cs' }
    $yolP = Var-Olan 'Üst Kabuk' 'SLDPRT'; if (-not $yolP) { throw 'Üst Kabuk dosyası yok' }
    $baslikP = [IO.Path]::GetFileName($yolP)
    $d = [Sw]::Call($app, 'GetFirstDocument')
    while ($d) {
        $t = [string][Sw]::Call($d, 'GetTitle'); $pn = [string][Sw]::Call($d, 'GetPathName')
        if ($pn -and ($pn -ieq $yolP)) { $acikOnce = $true } elseif ($t -ieq $baslikP) { throw "aynı başlıklı başka belge açık (dokunulmadı): $pn" }
        $d = [Sw]::Call($d, 'GetNext')
    }
    "önceden açık: $acikOnce"
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $benimBaslik = UK-Ac; $doc = $script:doc; "belge: $benimBaslik ($($script:yol))"
    $W = [Runtime.InteropServices.DispatchWrapper]::new($null)
    $TAN59 = [math]::Tan(59 * [math]::PI / 180)

    function KK { $k = [Yuzey]::KesinKutu($doc, 0); return @(($k[0]*1000), ($k[1]*1000), ($k[2]*1000), ($k[3]*1000), ($k[4]*1000), ($k[5]*1000)) }
    function KKMetin($k) { return (F 'x {0:0.###}…{3:0.###}, y {1:0.###}…{4:0.###}, z {2:0.###}…{5:0.###}' $k[0] $k[1] $k[2] $k[3] $k[4] $k[5]) }
    function Hatalar { $l = @(); $f = [Sw]::Call($doc, 'FirstFeature'); while ($f) { $u = Uyari $f; if ($u -notmatch 'hata kodu 0, uyarı False') { $l += "$([Sw]::Get($f,'Name')): $u" }; $f = [Sw]::Call($f, 'GetNextFeature') }; if ($l.Count) { return ($l -join '; ') } else { return 'yok' } }
    # Işın vuruşları: [t, x, y, z] dizisi (t: başlangıçtan uzaklık, mm)
    function Vurus([double]$x, [double]$y, [double]$z, [double]$dx, [double]$dy, [double]$dz) {
        $s = [DenetimUk]::Isin($doc, $x, $y, $z, $dx, $dy, $dz); $l = @()
        foreach ($m in [regex]::Matches($s, 't=([\-\d.]+) \(([\-\d.]+),([\-\d.]+),([\-\d.]+)\)')) { $l += , @([double]::Parse($m.Groups[1].Value, $script:inv), [double]::Parse($m.Groups[2].Value, $script:inv), [double]::Parse($m.Groups[3].Value, $script:inv), [double]::Parse($m.Groups[4].Value, $script:inv)) }
        return , $l
    }
    function Isin-Yaz([string]$ad, $v, [int]$eks) { $s = ($v | ForEach-Object { F '{0:0.####}' $_[$eks] }) -join ' / '; "    [$ad] vuruşlar ($('xyz'[$eks - 1])): $s" }
    function Deger-Olcu([string]$ad) { $p = [Sw]::Call($doc, 'Parameter', $ad); if (-not $p) { throw "ölçü yok: $ad" }; return [double][Sw]::Get($p, 'SystemValue') * 1000 }
    function Delik-Unsur([string]$ad) { $f = [Sw]::Call($doc, 'FeatureByName', $ad); if (-not $f) { throw "unsur yok: $ad" }; return $f }
    function Delik-Oku($f) { $dd = [Sw]::Call($f, 'GetDefinition'); return @{ Boyut = [string][Sw]::Get($dd, 'FastenerSize'); Cap = [double][Sw]::Get($dd, 'HoleDiameter') * 1000; Der = [double][Sw]::Get($dd, 'HoleDepth') * 1000; Aci = [double][Sw]::Get($dd, 'DrillAngle') * 180 / [math]::PI; Tip = [int][Sw]::Get($dd, 'Type') } }
    function Derinlik-Yaz($f, [double]$mm) {
        $dd = [Sw]::Call($f, 'GetDefinition'); [void][Sw]::Call($dd, 'AccessSelections', $doc, $W)
        [Sw]::Set($dd, 'HoleDepth', ($mm / 1000))
        $ok = [Sw]::Call($f, 'ModifyDefinition', $dd, $doc, $W)
        [void][Sw]::Call($doc, 'ForceRebuild3', $false)
        return $ok
    }

    # ---------------- ÖNCE ----------------
    $V0 = [Sw]::Hacim($doc); $K0 = KK
    "ÖNCE: hacim $(F '{0:0.###}' $V0) mm³; kesin kutu $(KKMetin $K0); hata/uyarılı unsur: $(Hatalar)"
    $fU10 = Delik-Unsur 'Menteşe Pim Delikleri Ø1.8'
    $fU9 = Delik-Unsur 'Arka Insert Delikleri Ø3.2x4'
    $o10 = Delik-Oku $fU10; $o9 = Delik-Oku $fU9
    "  U10 tanım: $($o10.Boyut), Ø$($o10.Cap) kör $($o10.Der), uç $([math]::Round($o10.Aci,3))°, tip $($o10.Tip)"
    "  U9  tanım: $($o9.Boyut), Ø$($o9.Cap) kör $($o9.Der), uç $([math]::Round($o9.Aci,3))°, tip $($o9.Tip)"
    # U10: eksen (y 33, z 18), +X; kulak 2 x 19.5…21.5. Eksene 0.02 kaymış ışın (uç tepe noktasından geçmesin)
    $kon10 = 0.9 / $TAN59; $kon9 = 1.6 / $TAN59
    "  koni yükseklikleri: Ø1.8 → $(F '{0:0.####}' $kon10), Ø3.2 → $(F '{0:0.####}' $kon9)"
    foreach ($sx in @(1, -1)) { $v = Vurus 0 33.02 18 $sx 0 0; Isin-Yaz "U10 ÖNCE x$(if($sx -gt 0){'+'}else{'-'}) r0.02" $v 1 }
    foreach ($sx in @(1, -1)) { $v = Vurus (22.86 * $sx + 0.02) 50 28.829 0 -1 0; Isin-Yaz "U9 ÖNCE x$(if($sx -gt 0){'+'}else{'-'}) r0.02 aşağı" $v 2 }

    # ---------------- (3) ön kule çıkıntı yüzü (ölçüm) ----------------
    "--- (3) Ön kule üst bölümünün çentik üstü aşağı bakan yüzleri (y ≈ 12.745) ---"
    foreach ($g in @([Sw]::Call($doc, 'GetBodies2', 0, $true))) {
        foreach ($yz in @([Sw]::Call($g, 'GetFaces'))) {
            $sf = [Sw]::Call($yz, 'GetSurface'); if (-not [Sw]::Call($sf, 'IsPlane')) { continue }
            $bx = @([Sw]::Call($yz, 'GetBox')) | ForEach-Object { $_ * 1000 }
            if ([math]::Abs($bx[1] - 12.745) -gt 0.01 -or [math]::Abs($bx[4] - 12.745) -gt 0.01) { continue }
            if ($bx[2] -gt -24 -or $bx[5] -lt -33) { continue }
            $n = @([Sw]::Get($yz, 'Normal'))
            $alan = [double][Sw]::Call($yz, 'GetArea') * 1e6
            "    yüz: normal ($(F '{0:0.###},{1:0.###},{2:0.###}' $n[0] $n[1] $n[2])), alan $(F '{0:0.####}' $alan) mm², kutu x $(F '{0:0.###}…{1:0.###}' $bx[0] $bx[3]), z $(F '{0:0.###}…{1:0.###}' $bx[2] $bx[5])"
        }
    }
    # çentik köşesi ile insert / vida geçişi ekseni arası (taslak ölçülerinden): et çentik kule boyunca sürdürülürse
    $kx = 22.86 - (Deger-Olcu 'CentikSagOnX@Kule Çentikleri Taslağı'); $kz = 28.829 - (Deger-Olcu 'CentikSagOnZ@Kule Çentikleri Taslağı')
    $kd = [math]::Sqrt($kx * $kx + $kz * $kz)
    "    çentik köşesi eksene $(F '{0:0.###}' $kd) (dx $(F '{0:0.###}' $kx), dz $(F '{0:0.###}' $kz)); vida geçişi Ø2.4 eti $(F '{0:0.###}' ($kd - 1.2)); çentik sürdürülürse insert Ø3.2 eti $(F '{0:0.###}' ($kd - 1.6))"
    foreach ($sx in @(1, -1)) { $v = Vurus (22.86 * $sx + 0.02) 50 -28.829 0 -1 0; Isin-Yaz "ön kule ekseni x$(if($sx -gt 0){'+'}else{'-'}) r0.02 aşağı" $v 2 }

    if ($KuruCalisma) { "KURU ÇALIŞMA: değişiklik yapılmadı"; return }

    # ---------------- (1) U10 ----------------
    "--- (1) U10 derinlik 12.0 → 11.6 ---"
    $ok = Derinlik-Yaz $fU10 11.6; $o = Delik-Oku $fU10
    "  ModifyDefinition $ok; tanım sonra: Ø$($o.Cap) kör $($o.Der), uç $([math]::Round($o.Aci,3))°; $(Uyari $fU10); ölçü Hole Depth = $(F '{0:0.####}' (Deger-Olcu 'Hole Depth@Menteşe Pim Delikleri Ø1.8 Profili'))"
    if ([math]::Abs($o.Der - 11.6) -gt 1e-6) { throw "U10 derinliği yazılamadı: $($o.Der)" }
    $V1 = [Sw]::Hacim($doc); $cikinti = (21.0 + $kon10) - 21.5; $bek1 = 2 * ([math]::PI * 0.81 * 0.4 - [math]::PI * [math]::Pow($cikinti * $TAN59, 2) * $cikinti / 3)
    "  hacim $(F '{0:0.###}' $V1) (fark $(F '{0:+0.####;-0.####}' ($V1 - $V0)); beklenen ≈ +$(F '{0:0.####}' $bek1)); kesin kutu $(KKMetin (KK)); hatalar: $(Hatalar)"
    if ([math]::Abs(($V1 - $V0) - $bek1) -gt 0.01) { throw "U10 hacim farkı beklenenden sapıyor" }
    foreach ($sx in @(1, -1)) { $v = Vurus 0 33.02 18 $sx 0 0; Isin-Yaz "U10 SONRA x$(if($sx -gt 0){'+'}else{'-'}) r0.02" $v 1 }
    $uc10 = 9 + 11.6 + $kon10
    "  uç x = $(F '{0:0.####}' $uc10); kulak 2 dış yüzüne uç eti $(F '{0:0.####}' (21.5 - $uc10)) (≥ 0.3); omuz x 20.6; pim 11.5 → x 20.5 (kulak 2'de tutunma 1.0, omuza 0.1)"

    # ---------------- (2) U9 ----------------
    "--- (2) U9 derinlik 4.0 → 3.5 + ad ---"
    $ok = Derinlik-Yaz $fU9 3.5; $o = Delik-Oku $fU9
    "  ModifyDefinition $ok; tanım sonra: Ø$($o.Cap) kör $($o.Der), uç $([math]::Round($o.Aci,3))°; $(Uyari $fU9)"
    if ([math]::Abs($o.Der - 3.5) -gt 1e-6) { throw "U9 derinliği yazılamadı: $($o.Der)" }
    $yeni = 'Arka Insert Delikleri Ø3.2x3.5'
    "  Name2: $([Delik]::Name2($fU9, $yeni))"
    $sub = [Sw]::Call($fU9, 'GetFirstSubFeature')
    while ($sub) { $sa = [string][Sw]::Get($sub, 'Name'); if ($sa -eq 'Arka Insert Delikleri Ø3.2x4 Profili') { [Sw]::Set($sub, 'Name', "$yeni Profili"); "  alt taslak: $sa → $yeni Profili" } elseif ($sa -like 'Arka Insert*') { "  alt taslak: $sa" }; $sub = [Sw]::Call($sub, 'GetNextSubFeature') }
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $V2 = [Sw]::Hacim($doc); $bek2 = 2 * [math]::PI * 2.56 * 0.5
    "  hacim $(F '{0:0.###}' $V2) (fark $(F '{0:+0.####;-0.####}' ($V2 - $V1)); beklenen +$(F '{0:0.####}' $bek2)); kesin kutu $(KKMetin (KK)); hatalar: $(Hatalar)"
    if ([math]::Abs(($V2 - $V1) - $bek2) -gt 0.01) { throw "U9 hacim farkı beklenenden sapıyor" }
    foreach ($sx in @(1, -1)) { $v = Vurus (22.86 * $sx + 0.02) 50 28.829 0 -1 0; Isin-Yaz "U9 SONRA x$(if($sx -gt 0){'+'}else{'-'}) r0.02 aşağı" $v 2 }
    $uc9 = 7.445 + 3.5 + $kon9
    "  omuz y $(F '{0:0.###}' (7.445 + 3.5)), uç y $(F '{0:0.####}' $uc9); kule tepesi (12.745) eti $(F '{0:0.####}' (12.745 - $uc9)) (≥ 0.8); M2×10 vida ucu y 10.4 → omuza $(F '{0:0.###}' (7.445 + 3.5 - 10.4))"
    "  denklemler (DelikAraX / DelikZ arka):"
    $em = [Sw]::Call($doc, 'GetEquationMgr'); for ($i = 0; $i -lt [int][Sw]::Call($em, 'GetCount'); $i++) { $q = [string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)); if ($q -match 'Arka Insert Delikleri') { "    $q" } }

    # ---------------- SON DENETİM ----------------
    "--- Son denetim ---"
    $rb = [Sw]::Call($doc, 'ForceRebuild3', $false)
    $Vs = [Sw]::Hacim($doc); $Ks = KK
    "ForceRebuild3 $rb; hacim $(F '{0:0.###}' $Vs) (toplam fark $(F '{0:+0.####;-0.####}' ($Vs - $V0))); kesin kutu $(KKMetin $Ks); hata/uyarılı unsur: $(Hatalar)"
    for ($i = 0; $i -lt 6; $i++) { if ([math]::Abs($Ks[$i] - $K0[$i]) -gt 0.001) { throw "kesin kutu değişti" } }
    "Boyut: $([Sw]::GetPropResolved((DosyaCpm), 'Boyut')) (kutu değişmedi, güncellenmedi); Revizyon: $([Sw]::GetPropResolved((DosyaCpm), 'Revizyon'))"
    "--- Rapor3 ---"
    [Kontrol]::Rapor3($doc, $false, $true)
    Kaydet
    "ağaç (delikler):"; (Agac) | Where-Object { $_ -match 'HoleWzd' } | ForEach-Object { "  $_" }
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if (-not $acikOnce) { UK-Hata-Kapat }
    throw
} finally {
    try {
        if ($benimBaslik -and -not $acikOnce -and -not $KuruCalisma) {
            $d = [Sw]::Call($script:app, 'GetFirstDocument')
            while ($d) { if ([string][Sw]::Call($d, 'GetPathName') -eq $script:yol) { $t = [string][Sw]::Call($d, 'GetTitle'); if ($t.Trim() -ne '' -and -not [Sw]::Call($d, 'GetSaveFlag')) { [void][Sw]::Call($script:app, 'CloseDoc', $t); "kapatıldı (kaydedilmiş): $t" }; break }; $d = [Sw]::Call($d, 'GetNext') }
        } elseif ($benimBaslik -and -not $acikOnce -and $KuruCalisma) {
            $d = [Sw]::Call($script:app, 'GetFirstDocument')
            while ($d) { if ([string][Sw]::Call($d, 'GetPathName') -eq $script:yol) { $t = [string][Sw]::Call($d, 'GetTitle'); if ($t.Trim() -ne '') { [void][Sw]::Call($script:app, 'CloseDoc', $t); "kuru çalışma: kaydedilmeden kapatıldı: $t" }; break }; $d = [Sw]::Call($d, 'GetNext') }
        }
    } catch { "kapatma: $_" }
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
