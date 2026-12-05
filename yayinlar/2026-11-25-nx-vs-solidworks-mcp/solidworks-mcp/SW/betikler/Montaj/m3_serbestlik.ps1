# Montaj 3: serbestlik doğrulaması. Her bileşen Transform2 ile küçük açı/öteleme kadar taşınır, Extension.Rebuild(4 swUpdateMates) ile mate'ler
# yeniden çözülür: serbest hareket kalmalı, kilitli hareket tasarım konumuna dönmeli. Sonda hepsi tasarım konumuna alınır ve kaydedilir.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m3.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m3' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    $asm = Montaj-Belgesi
    $B = Bilesenler $asm
    $ext = [Sw]::Get($asm, 'Extension')
    $mu = [Sw]::Call($app, 'GetMathUtility')
    $sonuclar = New-Object System.Collections.Generic.List[string]

    # Dönüşüm dizileri (satır düzeni: parça X, Y, Z eksenlerinin montajdaki yönü, öteleme m)
    function DonX([double]$th, [double]$y0, [double]$z0) { $c = [math]::Cos($th); $s = [math]::Sin($th); return [double[]]@(1, 0, 0, 0, $c, $s, 0, (-$s), $c, 0, ($y0 - ($c * $y0 - $s * $z0)), ($z0 - ($s * $y0 + $c * $z0)), 1, 0, 0, 0) }
    function DonZ([double]$th, [double]$x0, [double]$y0, [double]$tz) { $c = [math]::Cos($th); $s = [math]::Sin($th); return [double[]]@($c, $s, 0, (-$s), $c, 0, 0, 0, 1, ($x0 - ($c * $x0 - $s * $y0)), ($y0 - ($s * $x0 + $c * $y0)), $tz, 1, 0, 0, 0) }
    function DonY([double]$th, [double]$x0, [double]$z0) { $c = [math]::Cos($th); $s = [math]::Sin($th); return [double[]]@($c, 0, (-$s), 0, 1, 0, $s, 0, $c, ($x0 - ($c * $x0 + $s * $z0)), 0, ($z0 - (-$s * $x0 + $c * $z0)), 1, 0, 0, 0) }
    function Otele([double]$dx, [double]$dy, [double]$dz) { return [double[]]@(1, 0, 0, 0, 1, 0, 0, 0, 1, $dx, $dy, $dz, 1, 0, 0, 0) }
    function Uygula($c, [double[]]$dizi) { $xf = [Sw]::Call($script:mu, 'CreateTransform', $dizi); [Sw]::Set($c, 'Transform2', $xf); [void][Sw]::Call($script:ext, 'Rebuild', 4) }
    function Aci-Oku($c) {
        $a = [double[]][Sw]::Get([Sw]::Get($c, 'Transform2'), 'ArrayData')
        $ax = [math]::Atan2($a[5], $a[4]) * 180 / [math]::PI; $ay = [math]::Atan2(-$a[2], $a[0]) * 180 / [math]::PI; $az = [math]::Atan2($a[1], $a[0]) * 180 / [math]::PI
        return ('açı X {0:0.###}° Y {1:0.###}° Z {2:0.###}°, t ({3:0.###}, {4:0.###}, {5:0.###}) mm' -f $ax, $ay, $az, ($a[9]*1000), ($a[10]*1000), ($a[11]*1000))
    }
    # Hareketi uygula, rebuild, tasarım konumundan sapmayı ölç; beklenen 'serbest' (sapma kalır) / 'kilitli' (≈ 0'a döner); sonra tasarım konumuna al.
    function Dene([string]$k, [string]$hareket, [double[]]$dizi, [string]$beklenen) {
        $c = $script:B[$k]; $tz = if ($k -eq 'YanTus2') { $script:YanTus2Z } else { 0.0 }
        Uygula $c $dizi
        $sp = Xf-Sapma $c $tz; $okunan = Aci-Oku $c
        $kaldi = ($sp[0] -gt 1e-4 -or $sp[1] -gt 0.01)
        $sonuc = if ($beklenen -eq 'serbest') { if ($kaldi) { 'GEÇTİ (serbest, hareket kaldı)' } else { 'KALDI (geri döndü)' } } else { if ($kaldi) { 'KALDI (hareket kaldı)' } else { 'GEÇTİ (kilitli, geri döndü)' } }
        $m = ('{0,-10} {1,-34} beklenen {2,-8} → {3}; {4}; dönme sapması {5:0.######}, öteleme {6:0.####} mm' -f $k, $hareket, $beklenen, $sonuc, $okunan, $sp[0], $sp[1])
        Write-Host "  $m"; $script:sonuclar.Add($m)
        Uygula $c (Otele 0 0 $tz)
    }
    $d = [math]::PI / 180

    Dene 'UstKabuk' 'öteleme (1, 1, 1) mm' (Otele 0.001 0.001 0.001) 'kilitli'
    Dene 'UstKabuk' 'Y çevresinde 2°' (DonY (2 * $d) 0 0) 'kilitli'
    Dene 'PCB' 'öteleme (1, 1, 1) mm' (Otele 0.001 0.001 0.001) 'kilitli'
    Dene 'PCB' 'X çevresinde 2°' (DonX (2 * $d) 0 0) 'kilitli'
    foreach ($k in @('SagTus', 'SolTus')) {
        Dene $k 'menteşe ekseninde −2° (aşağı)' (DonX (-2 * $d) 0.033 0.018) 'serbest'
        Dene $k 'X ötelemesi 0.5 mm' (Otele 0.0005 0 0) 'kilitli'
        Dene $k 'Y ötelemesi 0.5 mm' (Otele 0 0.0005 0) 'kilitli'
    }
    foreach ($k in @('YanTus1', 'YanTus2')) {
        $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }
        Dene $k 'pim ekseninde 3°' (DonZ (3 * $d) -0.026 0.014 $tz) 'serbest'
        Dene $k 'Z ötelemesi 0.5 mm' (Otele 0 0 ($tz + 0.0005)) 'kilitli'
    }
    Dene 'DPI' 'Y ötelemesi −0.5 mm (basma)' (Otele 0 -0.0005 0) 'serbest'
    Dene 'DPI' 'kendi ekseninde 5°' (DonY (5 * $d) 0.00067 -0.002413) 'kilitli'
    Dene 'DPI' 'X ötelemesi 0.3 mm' (Otele 0.0003 0 0) 'kilitli'
    Dene 'Tekerlek' 'aks çevresinde 15°' (DonX (15 * $d) 0.014445 -0.017693) 'serbest'
    Dene 'Tekerlek' 'X ötelemesi 0.5 mm' (Otele 0.0005 0 0) 'kilitli'
    Dene 'Tekerlek' 'Y ötelemesi 0.5 mm' (Otele 0 0.0005 0) 'kilitli'

    # ---- tasarım konumu denetimi + kayıt
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $hepsi = $true
    foreach ($k in @('AltKabuk', 'PCB', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus1', 'YanTus2', 'DPI')) {
        $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }; $sp = Xf-Sapma $B[$k] $tz
        if ($sp[0] -gt 1e-9 -or $sp[1] -gt 1e-6) { $hepsi = $false }
        Write-Host ("  {0} | sapma dönme {1:0.#########}, öteleme {2:0.#######} mm" -f ([Montaj]::Durum($B[$k])), $sp[0], $sp[1])
    }
    Write-Host "tasarım konumunda: $hepsi"
    Write-Host "mate'ler:`n$([FareMontaj30]::MateListesi($asm))"
    if (-not $hepsi) { throw 'bileşenler tasarım konumuna dönmedi; kaydedilmedi' }
    $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "kayıt: $s"
    if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $s" }
    $kal = @($sonuclar | Where-Object { $_ -match 'KALDI' }).Count
    Write-Host "SERBESTLİK ÖZETİ: $($sonuclar.Count) deneme, $kal KALDI"
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
