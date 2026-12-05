# PCB Referans düzeltme: 'RP2040' adı Kontrol'de varsayılan ad sayıldı → 'RP2040 Yongası'; Göbek Deliği kesiminin yeniden adlandırdığı iki gövdeye adlarını geri ver; Kontrol; kayıt.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-pcb4' 3 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $script:yol = Var-Olan 'PCB Referans' 'SLDPRT'; if (-not $script:yol) { throw 'PCB Referans dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc
    [Sw]::Set([Sw]::Call($doc, 'FeatureByName', 'RP2040'), 'Name', 'RP2040 Yongası')
    [Sw]::Set([Sw]::Call($doc, 'FeatureByName', 'RP2040 Taslağı'), 'Name', 'RP2040 Yongası Taslağı')
    foreach ($b in (GB-Govdeler)) {
        $ad = [string][Sw]::Get($b, 'Name'); $bx = [Sw]::Call($b, 'GetBodyBox')
        if ($ad -eq 'RP2040') { [Sw]::Set($b, 'Name', 'RP2040 Yongası') }
        elseif ($ad -like 'Göbek Deliği*') {
            $yeni = if ([math]::Abs($bx[0] * 1000 + 15.39) -lt 1e-3) { 'Encoder Göbeği' } elseif ([math]::Abs($bx[0] * 1000 + 13.59) -lt 1e-3) { 'EC10E Gövdesi' } else { throw "tanınmayan gövde $ad" }
            [Sw]::Set($b, 'Name', $yeni)
        }
    }
    Write-Host "  gövdeler: $(((GB-Govdeler) | ForEach-Object { [Sw]::Get($_, 'Name') }) -join ', ')"
    Write-Host '--- Kontrol Rapor3($doc,$false,$true) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $false, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' }) -join "`n")
    Write-Host '--- Kontrol Rapor3($doc,$true,$true) (ayrı gövdeler beklenen) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $true, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' } | Select-Object -First 6) -join "`n")
    Kaydet
    $fi = Get-Item -LiteralPath $script:yol; Write-Host "  dosya $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count), hacim $([Sw]::Hacim($doc)), kesin kutu $(GB-KutuMetni)"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
