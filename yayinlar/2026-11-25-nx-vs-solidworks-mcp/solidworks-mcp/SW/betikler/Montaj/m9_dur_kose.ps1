# Montaj 9: hareketli parçaların dur (tam strok) konumları ve plunger köşe basılmaları. Montajı DEĞİŞTİRMEZ: yalnız geçici gövde
# kopyaları (Body2.Copy + ApplyTransform) ve Parasolid kesişimi (Düzeltme 3 / Denetim Montaj yöntemleri: MontajDenetci30Bag.DurAciK/DurOteleK).
# Dur ölçütü: D2F Gövdesi gövdeleriyle kesişim hacmi > 1e-7 mm³ olan ilk açı/öteleme (ikiye bölme, 24 adım).
# Köşe basılması: plunger tepe köşesinden +Y ışınıyla (Face2.GetProjectedPointOn, FareKose30.IsinAltY) hareketli gövdenin alt yüz y'si;
# basılma = plunger tepe y − alt y. (1) gerçek köşe, (2) köşenin temas çizgisine izdüşümü (dönme ekseni doğrultusundaki koordinat temas çizgisinde).
# Sonuç: m9_dur.json (dur dönüşümleri, m10 kullanır).
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m9.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m9-dur' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj\dortak.ps1'
    if (-not ('FareKose30' -as [type])) { Add-Type -Path "$bd\FareKose30.cs" -ReferencedAssemblies 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\api\redist\SolidWorks.Interop.sldworks.dll' }
    $asmYol = Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'
    $asm = Belge-Yol $asmYol; if (-not $asm) { throw 'montaj açık değil (önce m8)' }
    $B = Bilesen-Sozluk $asm
    $tasarim = @{}; foreach ($k in $B.Keys) { $tasarim[$k] = [MontajDenetci30Bag]::BilesenXf($B[$k]) }
    $d2f = [MontajDenetci30Bag]::Gecici($app, $B['PCB'], $null, 'D2F Gövdesi'); Write-Host "D2F gövdeleri: $($d2f.Count)"

    # alt yüz yüksekliği: (x, 11.5, z)'dan +Y ışını, gövde yüzlerine GetProjectedPointOn (FareKose30.IsinAltY); yoksa 1e9
    function Sutun-AltY($g, [double]$x, [double]$z) { $y = [FareKose30]::IsinAltY($script:app, $g, $x / 1000, 0.0115, $z / 1000); if ([double]::IsNaN($y)) { return 1e9 }; return $y * 1000 }
    $X = [double[]]@(1, 0, 0); $Z = [double[]]@(0, 0, 1)
    # u: dönme ekseni, p: eksen noktası (m), max: arama sınırı (rad), sw: anahtar, iz: temas çizgisi ('x' sabit → x değeri; 'z' sabit → z değeri)
    $tanim = [ordered]@{
        SagTus   = @{ u = $X; p = [double[]]@(0, 0.033, 0.018); max = -0.04; sw = 'SW2'; izEks = 'x'; iz = 19.05 }
        SolTus   = @{ u = $X; p = [double[]]@(0, 0.033, 0.018); max = -0.04; sw = 'SW1'; izEks = 'x'; iz = -19.05 }
        YanTus1  = @{ u = $Z; p = [double[]]@(-0.026, 0.014, 0); max = -0.2; sw = 'SW5'; izEks = 'z'; iz = 5.207 }
        YanTus2  = @{ u = $Z; p = [double[]]@(-0.026, 0.014, 0); max = -0.2; sw = 'SW6'; izEks = 'z'; iz = 22.987 }
        Tekerlek = @{ u = $Z; p = [double[]]@(-0.00849, 0.014445, -0.017693); max = -0.08; sw = 'SW3'; izEks = 'z'; iz = -17.693 }
    }
    $json = [ordered]@{}
    foreach ($k in $tanim.Keys) {
        $t = $tanim[$k]; $t0 = Get-Date
        $r = [MontajDenetci30Bag]::DurAciK($app, $B[$k], '', $t.u[0], $t.u[1], $t.u[2], $t.p[0], $t.p[1], $t.p[2], $t.max, $d2f, 1e-7, 24)
        $th = $r[0]; $xf = [MontajDenetci30Bag]::Don($t.u[0], $t.u[1], $t.u[2], $t.p[0], $t.p[1], $t.p[2], $th)
        Write-Host ("--- {0} ({1}): dur θ = {2:0.000000} rad = {3:0.0000}° (kesişim alt/üst {4:G3} / {5:G3} mm³; {6:0.0} sn)" -f $k, $t.sw, $th, ($th * 180 / [math]::PI), $r[1], $r[2], ((Get-Date) - $t0).TotalSeconds)
        $pl = [MontajDenetci30Bag]::Gecici($app, $B['PCB'], $null, "$($t.sw) Plunger"); $pb = [double[]][Sw]::Call($pl[0], 'GetBodyBox')
        $px = @(($pb[0] * 1000), ($pb[3] * 1000)); $pz = @(($pb[2] * 1000), ($pb[5] * 1000)); $ytep = $pb[4] * 1000
        Write-Host ("  plunger tepe: x {0:0.###}…{1:0.###}, z {2:0.###}…{3:0.###}, y {4:0.###}" -f $px[0], $px[1], $pz[0], $pz[1], $ytep)
        $g0 = [MontajDenetci30Bag]::Gecici($app, $B[$k], $null, ''); $g = [MontajDenetci30Bag]::Gecici($app, $B[$k], $xf, '')
        $kk = [MontajDenetci30Bag]::Kesisim($g[0], $pl[0]); Write-Host ("  plunger kesişimi (dur): {0:0.####} mm³, kutu x {1:0.###}…{2:0.###} y {3:0.###}…{4:0.###} z {5:0.###}…{6:0.###} → kenarda en çok basılma {7:0.####}" -f $kk[0], $kk[1], $kk[4], $kk[2], $kk[5], $kk[3], $kk[6], ($ytep - $kk[2]))
        $kl = @()
        foreach ($xc in $px) { foreach ($zc in $pz) {
            $xa = if ($t.izEks -eq 'x') { $t.iz } else { $xc }; $za = if ($t.izEks -eq 'z') { $t.iz } else { $zc }
            $yk = Sutun-AltY $g $xc $zc; $yi = Sutun-AltY $g $xa $za; $y0 = Sutun-AltY $g0 $xa $za
            $bk = if ($yk -lt 1e8) { '{0:0.####}' -f ($ytep - $yk) } else { 'örtmüyor' }
            Write-Host ("  köşe (x {0:0.###}; z {1:0.###}): gerçek köşe basılma {2}; temas çizgisi izdüşümü (x {3:0.###}; z {4:0.###}) basılma {5:0.####} (tasarımda boşluk {6:0.####})" -f $xc, $zc, $bk, $xa, $za, ($ytep - $yi), ($y0 - $ytep))
            $kl += [ordered]@{ x = $xc; z = $zc; gercek = $bk; izdusum = [math]::Round($ytep - $yi, 4); tasarim_bosluk = [math]::Round($y0 - $ytep, 4) }
        } }
        $json[$k] = [ordered]@{ th = $th; xf = @($xf); kenar_max = [math]::Round($ytep - $kk[2], 4); koseler = $kl }
    }
    # DPI (öteleme −Y)
    $t0 = Get-Date
    $r = [MontajDenetci30Bag]::DurOteleK($app, $B['DPI'], '', 0, -1, 0, 0.0015, $d2f, 1e-7, 24)
    $xfD = [MontajDenetci30Bag]::Otele(0, -$r[0], 0)
    Write-Host ("--- DPI (SW4): dur ötelemesi {0:0.######} mm ({1:0.0} sn)" -f ($r[0] * 1000), ((Get-Date) - $t0).TotalSeconds)
    $pl = [MontajDenetci30Bag]::Gecici($app, $B['PCB'], $null, 'SW4 Plunger'); $pb = [double[]][Sw]::Call($pl[0], 'GetBodyBox'); $ytep = $pb[4] * 1000
    $g = [MontajDenetci30Bag]::Gecici($app, $B['DPI'], $xfD, ''); $g0 = [MontajDenetci30Bag]::Gecici($app, $B['DPI'], $null, ''); $kl = @()
    foreach ($xc in @(($pb[0] * 1000), ($pb[3] * 1000))) { foreach ($zc in @(($pb[2] * 1000), ($pb[5] * 1000))) {
        $yk = Sutun-AltY $g $xc $zc; $y0 = Sutun-AltY $g0 $xc $zc
        Write-Host ("  köşe (x {0:0.###}; z {1:0.###}): basılma {2:0.####} (tasarımda boşluk {3:0.####})" -f $xc, $zc, ($ytep - $yk), ($y0 - $ytep))
        $kl += [ordered]@{ x = $xc; z = $zc; gercek = [math]::Round($ytep - $yk, 4); tasarim_bosluk = [math]::Round($y0 - $ytep, 4) }
    } }
    $json['DPI'] = [ordered]@{ s = $r[0]; xf = @($xfD); koseler = $kl }
    # dur konumunda öteki gövdelerle kesişim (plunger dışında beklenen yok)
    foreach ($k in @('SagTus', 'SolTus', 'YanTus1', 'YanTus2', 'Tekerlek', 'DPI')) {
        $l = @(); foreach ($o in $B.Keys) { if ($o -ne $k) { $l += [MontajDenetci30Bag]::Gecici($app, $B[$o], $null, '') } }
        Write-Host "--- $k dur konumunda öteki gövdelerle kesişim (> 1e-6 mm³):"
        Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($app, $B[$k], [double[]]$json[$k].xf, ''), $l, 1e-6))
    }
    $json | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath "$bd\m9_dur.json" -Encoding UTF8
    $hepsi = $true; foreach ($k in $B.Keys) { $a = [MontajDenetci30Bag]::BilesenXf($B[$k]); for ($i = 0; $i -lt 12; $i++) { if ([math]::Abs($a[$i] - $tasarim[$k][$i]) -gt 1e-12) { $hepsi = $false } } }
    Write-Host "montaj bileşenleri değişmedi (tasarım konumu): $hepsi; kirli $([Sw]::Call($asm, 'GetSaveFlag'))"
    [MontajDenetci30Bag]::Temizle()
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
