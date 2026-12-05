# Tekerlek düzeltme: Kontrol'ün bulduğu adsız ölçüler (döndürme açısı, desen adedi/açısı) → anlamlı ad; Kontrol; kayıt.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-tek3' 3 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $script:yol = Var-Olan 'Tekerlek' 'SLDPRT'; if (-not $script:yol) { throw 'Tekerlek dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc
    Write-Host "  önce: $([Sw]::FeatureDims($doc, 'Tekerlek Gövdesi')) | $([Sw]::FeatureDims($doc, 'Oluk Deseni'))"
    Write-Host "  $([Sw]::RenameDim($doc, 'D1@Tekerlek Gövdesi', 'DondurmeAci'))"
    Write-Host "  $([Sw]::RenameDim($doc, 'D1@Oluk Deseni', 'OlukAdet'))"
    Write-Host "  $([Sw]::RenameDim($doc, 'D3@Oluk Deseni', 'OlukDesenAci'))"
    Write-Host "  sonra: $([Sw]::FeatureDims($doc, 'Tekerlek Gövdesi')) | $([Sw]::FeatureDims($doc, 'Oluk Deseni'))"
    Write-Host '--- Kontrol Rapor3($doc,$false,$true) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $false, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' }) -join "`n")
    Kaydet
    $fi = Get-Item -LiteralPath $script:yol; Write-Host "  dosya $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count), hacim $([Sw]::Hacim($doc)), kesin kutu $(GB-KutuMetni)"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
