$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'mengene-p08' 30
try {
    . "$PSScriptRoot\ortak.ps1"
    if (-not ('Kontrol' -as [type])) { Add-Type -Path "$arac\Kontrol.cs" }
    $dosyalar = Get-ChildItem -LiteralPath $klasor -File | Where-Object { $_.Name -like '261217-0*.SLDPRT' } | Sort-Object Name
    foreach ($f in $dosyalar) {
        $doc = [Sw]::Call($app, 'OpenDoc', $f.FullName, 1)
        $mb.Attach($doc)
        if ($f.Name -like '261217-002*') {
            # 3B taslağı tam tanımla
            $ft = [Sw]::Call($doc, 'FeatureByName', 'Zımba Pulu Düzlemi Ekseni')
            $sk = [Sw]::Call($ft, 'GetSpecificFeature2')
            Write-Host ("  3B taslak durumu önce: " + [Sw]::Call($sk, 'GetConstrainedStatus'))
        }
        $r = [Kontrol]::Rapor3($doc)
        Write-Host "=== $($f.Name)"
        Write-Host (($r -split "`n" | Select-Object -First 40) -join "`n")
        Kaydet-Parca $doc $f.FullName
        if ($f.Name -notlike '261217-007*') { [Sw]::Call($app, 'CloseDoc', $f.Name) | Out-Null }
    }
} finally { Birak-Kilit }
