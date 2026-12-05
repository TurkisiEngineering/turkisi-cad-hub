# Düzeltme 3 / sondaj 2 (salt okunur): sol tuş tam stroktayken yan tuş-1 parça çerçevesine taşınır (yan tuş tam strok dönüşünün tersi);
# ped üst ve ön yüzündeki ızgara noktalarından sol tuşa uzaklık. Montaj KAYDEDİLMEZ, bu betik açtıysa kaydedilmeden kapatılır.
$ErrorActionPreference = 'Stop'
$dd3 = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Düzeltme 3'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-duzeltme3-sondaj' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj\dortak.ps1'
    $acanDosya = "$dd3\acan_ben.txt"
    $asm = Montaj-Ac
    $B = Bilesen-Sozluk $asm
    foreach ($k in @('SolTus', 'YanTus1', 'YanTus2')) { $a = [MontajDenetci30Bag]::BilesenXf($B[$k]); Write-Host ("{0}: xf öteleme ({1:0.####}, {2:0.####}, {3:0.####}) M00 {4:0.######} M11 {5:0.######} M22 {6:0.######}" -f $k, ($a[9]*1000), ($a[10]*1000), ($a[11]*1000), $a[0], $a[4], $a[8]) }
    $thS = -0.022631816864013669
    foreach ($thY in @(-0.11406, -0.1150)) {
        $ek = [MontajDenetci30Bag]::Bilesim([MontajDenetci30Bag]::Don(1, 0, 0, 0, 0.033, 0.018, $thS), [MontajDenetci30Bag]::Don(0, 0, 1, -0.026, 0.014, 0, -$thY))
        $g = [MontajDenetci30Bag]::Gecici($app, $B['SolTus'], $ek, '')
        Write-Host "=== yan tuş θ $thY : aday pah yüzeyinde (z_on = -5.793) en küçük uzaklık, x -29.5 … -26"
        foreach ($ab in @(@(0.8, 0.5), @(1.0, 0.5), @(1.0, 0.6), @(1.2, 0.6), @(1.2, 0.8), @(1.5, 0.8), @(1.5, 1.0))) {
            $a = $ab[0]; $bb = $ab[1]; $enk = 9.0; $yer = ''
            foreach ($x in @(-29.5, -29.25, -29.0, -28.75, -28.5, -28.25, -28.0, -27.75, -27.5, -27.0, -26.5, -26.0)) {
                foreach ($s in @(0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0)) {
                    $y = 23.75 - $bb * (1 - $s); $z = -5.793 + $a * $s
                    $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $x / 1000, $y / 1000, $z / 1000, [ref]$ad)
                    if ($r[0] * 1000 -lt $enk) { $enk = $r[0] * 1000; $yer = "x $x y $([math]::Round($y,3)) z $([math]::Round($z,3)) → sol tuş ($([math]::Round($r[1]*1000,3)); $([math]::Round($r[2]*1000,3)); $([math]::Round($r[3]*1000,3)))" }
                }
                # kalan üst yüz (z_on + a … +2) ve ön yüz (y 23.75 - b … -1.5)
                foreach ($t in @(0.0, 0.25, 0.5, 1.0, 1.5, 2.0)) {
                    $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $x / 1000, 0.02375, (-5.793 + $a + $t) / 1000, [ref]$ad); if ($r[0] * 1000 -lt $enk) { $enk = $r[0] * 1000; $yer = "üst yüz x $x z $(-5.793 + $a + $t)" }
                    $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $x / 1000, (23.75 - $bb - $t) / 1000, -0.005793, [ref]$ad); if ($r[0] * 1000 -lt $enk) { $enk = $r[0] * 1000; $yer = "ön yüz x $x y $(23.75 - $bb - $t)" }
                }
            }
            Write-Host ("  pah z {0} × y {1}: en küçük {2:0.###} mm ({3})" -f $a, $bb, $enk, $yer)
        }
        # x -29.5'in dışında (kesim yok) ped üst/ön kenarı
        $enk = 9.0; foreach ($x in @(-32.39, -31.5, -30.5, -30.0, -29.75, -29.5)) { foreach ($z in @(-5.793, -5.5, -5.0)) { $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $x / 1000, 0.02375, $z / 1000, [ref]$ad); if ($r[0] * 1000 -lt $enk) { $enk = $r[0] * 1000 } } }
        Write-Host ("  kesim dışı (x ≤ -29.5) ped üst kenarı en küçük {0:0.###} mm" -f $enk)
    }
    [MontajDenetci30Bag]::Temizle()
    if ((Test-Path -LiteralPath $acanDosya) -and ((Get-Content -LiteralPath $acanDosya -Raw -Encoding UTF8).Trim() -eq $asmYol)) {
        $t = [string][Sw]::Call($asm, 'GetTitle'); if ([string]::IsNullOrWhiteSpace($t)) { throw 'boş başlık' }
        Write-Host "kapatılıyor (kaydedilmeden; kirli $([Sw]::Call($asm, 'GetSaveFlag'))): $t"
        [void][Sw]::Call($app, 'CloseDoc', $t); Remove-Item -LiteralPath $acanDosya -Force
    } else { Write-Host 'montajı bu betik açmadı; açık bırakıldı' }
    Write-Host "açık belgeler (sonra):"; (Belgeler-Yol) | ForEach-Object { Write-Host "  $_" }
} finally { Birak-Kilit }
