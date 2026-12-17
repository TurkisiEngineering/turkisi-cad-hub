param([switch]$Uygula)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'mengene-p08' 20
try {
    . "$PSScriptRoot\ortak.ps1"
    $ek = 'Diş Helisi 3-8-16|D3=Yukseklik;Diş Helisi 3-8-16|D4=Hatve;Diş Helisi 3-8-16|D5=Tur;Diş Helisi 3-8-16|D6=KonikAci;Diş Helisi 3-8-16|D7=BaslangicAci;' +
          'Port Dişi Helisi 1-8 NPT|D3=Yukseklik;Port Dişi Helisi 1-8 NPT|D4=Hatve;Port Dişi Helisi 1-8 NPT|D5=Tur;Port Dişi Helisi 1-8 NPT|D6=KonikAci;Port Dişi Helisi 1-8 NPT|D7=BaslangicAci'
    $dosyalar = Get-ChildItem -LiteralPath $klasor -File | Where-Object { $_.Name -like '261217-0*.SLDPRT' } | Sort-Object Name
    foreach ($f in $dosyalar) {
        $doc = [Sw]::Call($app, 'OpenDoc', $f.FullName, 1); $mb.Attach($doc)
        Write-Host "=== $($f.Name)"
        Write-Host ($mb.NameDims([bool]$Uygula, $ek))
        if ($Uygula) {
            if ($f.Name -like '261217-008*') { $ft = [Sw]::Call($doc, 'FeatureByName', 'Diş Helisi 3-8-16'); [Sw]::Set($ft, 'Name', 'Vida Diş Helisi UNC') }
            [Sw]::Call($doc, 'ForceRebuild3', $false) | Out-Null
            Kaydet-Parca $doc $f.FullName
        }
        if ($f.Name -notlike '261217-007*') { [Sw]::Call($app, 'CloseDoc', $f.Name) | Out-Null }
    }
} finally { Birak-Kilit }
