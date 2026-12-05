# Düzeltme turu 3 / montaj ölçümü (261125-016, tam yolla; KAYDEDİLMEZ). Parçalar diskten yeni sürümleriyle yüklenir.
# 1) dur konumları (geçici gövde + Parasolid kesişimi, eşik 1e-7 mm³): ana tuşlar, yan tuş 1/2, tekerlek, DPI;
# 2) plunger köşelerinde basılma: köşede 0.01 × 0.01 dikey sütun (Modeler.CreateBodyFromBox3) ile dönen parçanın kesişiminin alt y'si
#    (a) temas çizgisi izdüşümü (dönme ekseni yönündeki koordinat temas elemanının ortası), (b) gerçek köşe; ayrıca parça ↔ plunger kesişim kutusu;
# 3) Sol Tuş ↔ Yan Tuş 1/2: dört durumda Measure en kısa mesafe (bileşenler Transform2 ile dur konumuna), ikisi basılıyken kesişim ve girişim;
# 4) dur konumunda öteki gövdelerle kesişim (yan tuş, tekerlek); geri al; bu betik açtıysa kaydetmeden kapat.
$ErrorActionPreference = 'Stop'
$dd3 = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Düzeltme 3'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-d3-montaj-olcum' 8
$asm = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj\dortak.ps1'
    $acanDosya = "$dd3\acan_ben.txt"
    $fi0 = Get-Item -LiteralPath $asmYol
    $asm = Montaj-Ac
    $ext = [Sw]::Get($asm, 'Extension'); $mu = [Sw]::Call($app, 'GetMathUtility'); $null = 0
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $B = Bilesen-Sozluk $asm
    $tasarim = @{}; foreach ($k in $B.Keys) { $tasarim[$k] = [MontajDenetci30Bag]::BilesenXf($B[$k]) }
    foreach ($k in @('YanTus1', 'Tekerlek', 'DPI', 'SolTus')) { $g = [MontajDenetci30Bag]::Gecici($app, $B[$k], $null, ''); $mp = [Sw]::Call($g[0], 'GetMassProperties', 1.0); Write-Host ("  {0}: dosya {1}, gövde hacmi {2:0.####} mm³" -f $k, [IO.Path]::GetFileName([string][Sw]::Call($B[$k], 'GetPathName')), ($mp[3] * 1e9)) }
    $d2f = [MontajDenetci30Bag]::Gecici($app, $B['PCB'], $null, 'D2F')
    function Digerleri([string[]]$haric) { $l = @(); foreach ($k in $script:B.Keys) { if ($haric -notcontains $k) { $l += [MontajDenetci30Bag]::Gecici($script:app, $script:B[$k], $null, '') } }; return , $l }
    # köşe basılması: temas yüzeyinin (x, z) üzerindeki yüksekliği, alttan (y 10) en yakın nokta Q ve yüz normali (Q − P) ile teğet düzlemden
    function Yukseklik($g, [double]$x, [double]$z) { $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $x / 1000, 0.010, $z / 1000, [ref]$ad); $q = @(($r[1]*1000), ($r[2]*1000), ($r[3]*1000)); $n = @(($q[0] - $x), ($q[1] - 10.0), ($q[2] - $z))
        $y = $q[1] - ($n[0] * ($x - $q[0]) + $n[2] * ($z - $q[2])) / $n[1]; return @($y, $q[0], $q[2]) }
    function Koy($c, [double[]]$a) { [Sw]::Set($c, 'Transform2', [Sw]::Call($script:mu, 'CreateTransform', $a)) }

    $X = [double[]]@(1, 0, 0); $Z = [double[]]@(0, 0, 1)
    $tanim = [ordered]@{
        SagTus   = @{ u = $X; p = [double[]]@(0, 0.033, 0.018); max = -0.04; sw = 'SW2'; px = @(17.6, 20.5); pz = @(-22.663, -21.463); izX = 19.05; izZ = $null }
        SolTus   = @{ u = $X; p = [double[]]@(0, 0.033, 0.018); max = -0.04; sw = 'SW1'; px = @(-20.5, -17.6); pz = @(-22.663, -21.463); izX = -19.05; izZ = $null }
        YanTus1  = @{ u = $Z; p = [double[]]@(-0.026, 0.014, 0); max = -0.2; sw = 'SW5'; px = @(-18.98, -17.78); pz = @(3.757, 6.657); izX = $null; izZ = 5.207 }
        YanTus2  = @{ u = $Z; p = [double[]]@(-0.026, 0.014, 0); max = -0.2; sw = 'SW6'; px = @(-18.98, -17.78); pz = @(21.537, 24.437); izX = $null; izZ = 22.987 }
        Tekerlek = @{ u = $Z; p = [double[]]@(-0.00849, 0.014445, -0.017693); max = -0.08; sw = 'SW3'; px = @(9.98, 12.88); pz = @(-18.218, -17.018); izX = $null; izZ = -17.693 }
    }
    $durXf = @{}; $sonuc = [ordered]@{}
    foreach ($k in $tanim.Keys) {
        $t = $tanim[$k]; $t0 = Get-Date
        $r = [MontajDenetci30Bag]::DurAciK($app, $B[$k], '', $t.u[0], $t.u[1], $t.u[2], $t.p[0], $t.p[1], $t.p[2], $t.max, $d2f, 1e-7, 24)
        $th = $r[0]; $xf = [MontajDenetci30Bag]::Don($t.u[0], $t.u[1], $t.u[2], $t.p[0], $t.p[1], $t.p[2], $th); $durXf[$k] = $xf
        Write-Host ("--- {0}: dur θ = {1:0.000000} rad (hacim alt/üst {2:0.########} / {3:0.########} mm³; {4:0.0} sn)" -f $k, $th, $r[1], $r[2], ((Get-Date) - $t0).TotalSeconds)
        $g = [MontajDenetci30Bag]::Gecici($app, $B[$k], $xf, '')
        $pl = [MontajDenetci30Bag]::Gecici($app, $B['PCB'], $null, "$($t.sw) Plunger")
        $kk = [MontajDenetci30Bag]::Kesisim($g[0], $pl[0]); Write-Host ("  plunger kesişimi: {0:0.####} mm³, kutu x {1:0.###}…{2:0.###} y {3:0.###}…{4:0.###} z {5:0.###}…{6:0.###} → en çok basılma {7:0.####}" -f $kk[0], $kk[1], $kk[4], $kk[2], $kk[5], $kk[3], $kk[6], (13.445 - $kk[2]))
        $satir = @()
        foreach ($xc in $t.px) { foreach ($zc in $t.pz) {
            $xa = if ($null -ne $t.izX) { $t.izX } else { $xc }; $za = if ($null -ne $t.izZ) { $t.izZ } else { $zc }
            $hy = Yukseklik $g $xa $za; $da = 13.445 - $hy[0]
            $dg = ('Q x {0:0.###} z {1:0.###}' -f $hy[1], $hy[2])
            Write-Host ("  köşe (x {0}; z {1}): temas çizgisi izdüşümü (x {2}; z {3}) basılma {4:0.####} (en yakın nokta {5})" -f $xc, $zc, $xa, $za, $da, $dg)
            $satir += @{ x = $xc; z = $zc; izdusum = [math]::Round($da, 4); kose = $dg }
        } }
        $sonuc[$k] = @{ th = $th; kenar_max = [math]::Round(13.445 - $kk[2], 4); koseler = $satir }
    }
    # DPI (öteleme)
    $t0 = Get-Date
    $r = [MontajDenetci30Bag]::DurOteleK($app, $B['DPI'], '', 0, -1, 0, 0.0015, $d2f, 1e-7, 24)
    $xfD = [MontajDenetci30Bag]::Otele(0, -$r[0], 0); $durXf['DPI'] = $xfD
    Write-Host ("--- DPI: dur ötelemesi {0:0.######} mm ({1:0.0} sn)" -f ($r[0] * 1000), ((Get-Date) - $t0).TotalSeconds)
    $g = [MontajDenetci30Bag]::Gecici($app, $B['DPI'], $xfD, ''); $satir = @()
    foreach ($xc in @(0.07, 1.27)) { foreach ($zc in @(-3.863, -0.963)) { $dg = $r[0] * 1000 - 0.2; Write-Host ('  köşe (x {0}; z {1}): basılma {2:0.####} (öteleme − PlungerBosluk; düz flanş, köşeden bağımsız)' -f $xc, $zc, $dg); $satir += @{ x = $xc; z = $zc; kose = [math]::Round($dg, 4) } } }
    $sonuc['DPI'] = @{ s = $r[0]; koseler = $satir }
    # dur konumunda öteki gövdelerle kesişim
    foreach ($k in @('YanTus1', 'YanTus2', 'Tekerlek')) {
        Write-Host "--- $k dur konumunda öteki gövdelerle kesişim (> 1e-6 mm³):"
        Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($app, $B[$k], $durXf[$k], ''), (Digerleri @($k)), 1e-6))
    }
    # 3) Sol Tuş ↔ Yan Tuş
    $hedef = @{}; foreach ($k in @('SolTus', 'YanTus1', 'YanTus2')) { $hedef[$k] = [MontajDenetci30Bag]::Bilesim($tasarim[$k], $durXf[$k]) }
    function Olc([string]$ka, [string]$kb) { $bilgi = ''; $r = [MontajDenetci30Bag]::Olc($script:asm, $script:B[$ka], '', $script:B[$kb], '', 0.003, [ref]$bilgi); return @($r[0], $bilgi) }
    $mesafe = [ordered]@{}
    foreach ($durum in @(@{ ad = 'tasarım konumu'; b = @() }, @{ ad = 'yalnız yan tuşlar basılı'; b = @('YanTus1', 'YanTus2') }, @{ ad = 'yalnız sol tuş basılı'; b = @('SolTus') }, @{ ad = 'sol tuş ve yan tuşlar basılı'; b = @('SolTus', 'YanTus1', 'YanTus2') })) {
        foreach ($k in @('SolTus', 'YanTus1', 'YanTus2')) { if ($durum.b -contains $k) { Koy $B[$k] $hedef[$k] } else { Koy $B[$k] $tasarim[$k] } }
        [void][Sw]::Call($ext, 'Rebuild', 4)
        $o1 = Olc 'SolTus' 'YanTus1'; $o2 = Olc 'SolTus' 'YanTus2'
        Write-Host ("--- {0}: Sol Tuş ↔ Yan Tuş 1 {1:0.###} mm ({2}); Sol Tuş ↔ Yan Tuş 2 {3:0.###} mm" -f $durum.ad, ($o1[0] * 1000), $o1[1], ($o2[0] * 1000))
        $mesafe[$durum.ad] = @([math]::Round($o1[0] * 1000, 3), [math]::Round($o2[0] * 1000, 3))
        if ($durum.b.Count -eq 3) {
            $g1 = [MontajDenetci30Bag]::Gecici($app, $B['SolTus'], $null, ''); $g2 = [MontajDenetci30Bag]::Gecici($app, $B['YanTus1'], $null, ''); $g3 = [MontajDenetci30Bag]::Gecici($app, $B['YanTus2'], $null, '')
            Write-Host '  kesişim (geçici gövdeler):'; Write-Host ([MontajDenetci30Bag]::KesisimListesi($g1, @($g2 + $g3), 0))
            Write-Host ([MontajDenetci30Bag]::Girisim($asm, $false, $false))
            $ou = Olc 'YanTus1' 'UstKabuk'; Write-Host ("  Yan Tuş 1 ↔ Üst Kabuk (basılı): {0:0.###} mm" -f ($ou[0] * 1000))
            $ou = Olc 'SolTus' 'UstKabuk'; Write-Host ("  Sol Tuş ↔ Üst Kabuk (basılı): {0:0.###} mm" -f ($ou[0] * 1000))
        }
    }
    $sonuc['sol_yan_mesafe'] = $mesafe
    foreach ($k in $B.Keys) { Koy $B[$k] $tasarim[$k] }
    [void][Sw]::Call($ext, 'Rebuild', 4)
    $hepsi = $true; foreach ($k in $B.Keys) { $a = [MontajDenetci30Bag]::BilesenXf($B[$k]); for ($i = 0; $i -lt 12; $i++) { if ([math]::Abs($a[$i] - $tasarim[$k][$i]) -gt 1e-9) { $hepsi = $false } } }
    Write-Host "geri alındı, hepsi tasarım konumunda: $hepsi"
    $sonuc | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath "$dd3\m1_sonuc.json" -Encoding UTF8
    [MontajDenetci30Bag]::Temizle()
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; try { if ($tasarim) { foreach ($k in $tasarim.Keys) { Koy $B[$k] $tasarim[$k] }; [void][Sw]::Call($ext, 'Rebuild', 4); Write-Host 'hata sonrası tasarım konumuna geri alındı' } } catch { Write-Host "geri alma hatası: $_" }; throw
} finally {
    try {
        if ($asm -and (Test-Path -LiteralPath $acanDosya) -and ((Get-Content -LiteralPath $acanDosya -Raw -Encoding UTF8).Trim() -eq $asmYol)) {
            $t = [string][Sw]::Call($asm, 'GetTitle'); if ([string]::IsNullOrWhiteSpace($t)) { throw 'boş başlık' }
            Write-Host "kapatılıyor (KAYDEDİLMEDEN; kirli $([Sw]::Call($asm, 'GetSaveFlag'))): $t"
            [void][Sw]::Call($app, 'CloseDoc', $t); Remove-Item -LiteralPath $acanDosya -Force
        }
        Write-Host "açık belgeler (sonra):"; (Belgeler-Yol) | ForEach-Object { Write-Host "  $_" }
        $fi = Get-Item -LiteralPath $asmYol; Write-Host ("montaj dosyası: {0} bayt, {1:yyyy-MM-dd HH:mm:ss} (önce {2} bayt, {3:yyyy-MM-dd HH:mm:ss})" -f $fi.Length, $fi.LastWriteTime, $fi0.Length, $fi0.LastWriteTime)
    } finally { Birak-Kilit }
}
