# İçe aktarma denemelerinden açık kalan KAYITSIZ belgeleri listeler; yalnız yolu boş ve adı MontajNN (NN>=10) / mouse_pcb* olanları kapatır.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-temizle' 2
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $belge = [Sw]::Call($app, 'GetFirstDocument'); $kapat = @()
    while ($belge) {
        $t = [string][Sw]::Call($belge, 'GetTitle'); $y = [string][Sw]::Call($belge, 'GetPathName')
        if ((-not $y) -and (($t -match '^Montaj(\d+)$' -and [int]$Matches[1] -ge 10) -or $t -like 'mouse_pcb*')) { $kapat += $t }
        elseif (-not $y) { Write-Host "Kayıtsız ama dokunulmadı: $t" }
        $belge = [Sw]::Call($belge, 'GetNext')
    }
    foreach ($t in $kapat) { [void][Sw]::Call($app, 'CloseDoc', $t); Write-Host "Kapatıldı: $t" }
} finally { Birak-Kilit }
