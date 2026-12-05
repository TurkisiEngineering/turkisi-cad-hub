# Düzeltme 3 / sondaj 1 (salt okunur): sol tuş tam stroktayken yan tuş-1 parça çerçevesine taşınır (yan tuş tam strok dönüşünün tersi);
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
    foreach ($thY in @(-0.11971426010131836, -0.114060)) {
        $ek = [MontajDenetci30Bag]::Bilesim([MontajDenetci30Bag]::Don(1, 0, 0, 0, 0.033, 0.018, $thS), [MontajDenetci30Bag]::Don(0, 0, 1, -0.026, 0.014, 0, -$thY))
        $g = [MontajDenetci30Bag]::Gecici($app, $B['SolTus'], $ek, '')
        Write-Host "=== yan tuş θ $thY : ped üst yüzü (y 23.75) — sol tuşa uzaklık (mm), satır z, sütun x"
        $xs = @(-32.39, -32.0, -31.5, -31.0, -30.5, -30.0, -29.5, -29.0, -28.5, -28.0, -27.5, -27.0, -26.5, -26.0)
        Write-Host ("  z\x    " + (($xs | ForEach-Object { '{0,7:0.00}' -f $_ }) -join ''))
        foreach ($z in @(-5.793, -5.5, -5.0, -4.5, -4.0, -3.0, -2.0, -1.0, 0.0, 2.0, 4.0, 6.0, 8.207)) {
            $sat = ''
            foreach ($x in $xs) { $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $x / 1000, 0.02375, $z / 1000, [ref]$ad); $sat += ('{0,7:0.000}' -f ($r[0] * 1000)) }
            Write-Host ("  {0,6:0.000}" -f $z) $sat
        }
        Write-Host "  ön yüz (z -5.793): satır y, sütun x"
        foreach ($y in @(23.75, 23.5, 23.25, 23.0, 22.5, 22.0, 21.0, 20.0, 19.0, 18.25)) {
            $sat = ''
            foreach ($x in $xs) { $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $x / 1000, $y / 1000, -0.005793, [ref]$ad); $sat += ('{0,7:0.000}' -f ($r[0] * 1000)) }
            Write-Host ("  {0,6:0.00}" -f $y) $sat
        }
        foreach ($p in @(@(-27.4, 23.75, -5.793), @(-28.5, 23.75, -5.793), @(-26.0, 23.75, -5.793), @(-30.0, 23.75, -5.793))) {
            $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($g, $p[0] / 1000, $p[1] / 1000, $p[2] / 1000, [ref]$ad)
            Write-Host ("  en yakın nokta ({0}; {1}; {2}) → ({3:0.###}; {4:0.###}; {5:0.###}) {6:0.###} mm" -f $p[0], $p[1], $p[2], ($r[1]*1000), ($r[2]*1000), ($r[3]*1000), ($r[0]*1000))
        }
        # yan tuş gövdesinin tamamıyla en kısa mesafe (parça çerçevesi = yan tuş-1 bileşeni, birim dönüşüm varsayımı denetlendi)
        $gy = [MontajDenetci30Bag]::Gecici($app, $B['YanTus1'], $null, '')
        $ad = ''; $m = [MontajDenetci30Bag]::MinMesafe($gy, $g, 0.003, [ref]$ad)
        Write-Host ("  MinMesafe (GetDistance, güvenilmez olabilir) {0:0.####} mm; p1 ({1:0.###}; {2:0.###}; {3:0.###}) p2 ({4:0.###}; {5:0.###}; {6:0.###})" -f ($m[0]*1000), ($m[1]*1000), ($m[2]*1000), ($m[3]*1000), ($m[4]*1000), ($m[5]*1000), ($m[6]*1000))
        Write-Host ([MontajDenetci30Bag]::KesisimListesi($gy, $g, 0))
    }
    [MontajDenetci30Bag]::Temizle()
    if ((Test-Path -LiteralPath $acanDosya) -and ((Get-Content -LiteralPath $acanDosya -Raw -Encoding UTF8).Trim() -eq $asmYol)) {
        $t = [string][Sw]::Call($asm, 'GetTitle'); if ([string]::IsNullOrWhiteSpace($t)) { throw 'boş başlık' }
        Write-Host "kapatılıyor (kaydedilmeden; kirli $([Sw]::Call($asm, 'GetSaveFlag'))): $t"
        [void][Sw]::Call($app, 'CloseDoc', $t); Remove-Item -LiteralPath $acanDosya -Force
    } else { Write-Host 'montajı bu betik açmadı; açık bırakıldı' }
    Write-Host "açık belgeler (sonra):"; (Belgeler-Yol) | ForEach-Object { Write-Host "  $_" }
} finally { Birak-Kilit }
