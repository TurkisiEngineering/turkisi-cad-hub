# PCB Referans parçasını incele (salt okunur): gövde sayısı, kesin kutu, ağaç
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-pcb-incele' 3
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $once = Acik-Belgeler
    $y = Var-Olan 'PCB Referans' 'SLDPRT'
    Ensure-Doc $y; $d = $script:doc
    $b0 = @([Sw]::Call($d, 'GetBodies2', 0, $false)); $b1 = @([Sw]::Call($d, 'GetBodies2', 1, $false))
    Write-Host "Katı gövde: $($b0.Count) ; yüzey gövde: $($b1.Count)"
    $k = [Yuzey]::KesinKutu($d, 0); if ($k) { Write-Host "Kesin kutu: $([Yuzey]::KutuMetni($k))" } else { Write-Host 'Kesin kutu null' }
    Write-Host ((Agac) -join "`n")
    Write-Host ([SwStl]::FaceStats($d))
    $t = [string][Sw]::Call($d, 'GetTitle'); if ($once -notcontains $t) { [void][Sw]::Call($app, 'CloseDoc', $t) }
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
