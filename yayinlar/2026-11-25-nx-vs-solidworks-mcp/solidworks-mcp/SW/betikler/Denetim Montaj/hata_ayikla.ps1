$ErrorActionPreference = 'Stop'
$dd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'montaj-denetci-hata' 2
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd\dortak.ps1"
    $asm = Montaj-Ac
    $B = Bilesen-Sozluk $asm
    $c = $B['SagTus']
    foreach ($ek in @($null, [MontajDenetci30Bag]::Birim(), [MontajDenetci30Bag]::Otele(0, -0.002, 0))) {
        try { $g = [MontajDenetci30Bag]::Gecici($app, $c, $ek, ''); Write-Host "tamam $($g.Count)" } catch { Write-Host "hata: $($_.Exception.InnerException.ToString())" }
    }
} finally { Birak-Kilit }
