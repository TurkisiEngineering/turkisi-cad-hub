# Tanı: Göbek Deliği kesiminden sonra iki gövdenin adı neden yazılamıyor (kaydetmez).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-pcb5' 3 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $script:yol = Var-Olan 'PCB Referans' 'SLDPRT'; Ensure-Doc $script:yol; $doc = $script:doc
    foreach ($b in (GB-Govdeler)) {
        $ad = [string][Sw]::Get($b, 'Name')
        if ($ad -like 'Göbek Deliği*') {
            $bx = [Sw]::Call($b, 'GetBodyBox'); $yeni = if ([math]::Abs($bx[0] * 1000 + 15.39) -lt 1e-3) { 'Enkoder Göbek Silindiri' } else { 'Enkoder Gövde Kutusu' }
            try { [Sw]::Set($b, 'Name', $yeni); Write-Host "Set sonrası okunan: '$([Sw]::Get($b, 'Name'))'" } catch { Write-Host "Set hata: $_" }
            # ikinci yol: SelectByID2 SOLIDBODY + SelectedFeatureProperties
            Clear-Sel; $s = [Sw]::SelectById($doc, $ad, 'SOLIDBODY', $false); Write-Host "SOLIDBODY seçimi '$ad': $s"
            if ($s) {
                try { $r = [Sw]::Call($doc, 'SelectedFeatureProperties', 0, 0, 0.0, 0.0, 0.0, 0.0, 0.0, $true, $false, $yeni); Write-Host "SelectedFeatureProperties: $r" } catch { Write-Host "SFP hata: $_" }
            }
        }
    }
    Write-Host "gövdeler: $(((GB-Govdeler) | ForEach-Object { [Sw]::Get($_, 'Name') }) -join ', ')"
    Write-Host "kirli: $([Sw]::Call($doc, 'GetSaveFlag'))"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
