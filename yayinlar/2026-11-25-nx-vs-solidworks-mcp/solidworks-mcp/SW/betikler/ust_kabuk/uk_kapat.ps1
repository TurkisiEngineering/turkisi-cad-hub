# Üst Kabuk belgesi açıksa (tam yol eşlemesiyle) KAYDETMEDEN kapatır; diskteki son kayıt korunur. Yalnız bu projenin belgesi.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 2
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $yol = Var-Olan 'Üst Kabuk' 'SLDPRT'; if (-not $yol) { throw 'dosya yok' }
    $d = [Sw]::Call($app, 'GetFirstDocument'); $bulundu = $false
    while ($d) {
        if ([string][Sw]::Call($d, 'GetPathName') -eq $yol) {
            $t = [string][Sw]::Call($d, 'GetTitle'); $kirli = [Sw]::Call($d, 'GetSaveFlag')
            if ($t.Trim() -eq '') { throw 'boş başlık' }
            [void][Sw]::Call($app, 'CloseDoc', $t); "kapatıldı (kirli $kirli, kaydedilmedi): $t"; $bulundu = $true; break
        }
        $d = [Sw]::Call($d, 'GetNext')
    }
    if (-not $bulundu) { "açık değil: $yol" }
    "açık belgeler: $((Acik-Belgeler) -join ' | ')"
} finally { Birak-Kilit }
