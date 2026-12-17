# Kullanım: powershell -File parca.ps1 -Ad P01  -> $PSScriptRoot\P01.ps1 içindeki Kur işlevini çalıştırır
param([string]$Ad, [switch]$AcikBirak)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'mengene-p08' 20
$baslik = $null
try {
    . "$PSScriptRoot\ortak.ps1"
    . ([ScriptBlock]::Create([IO.File]::ReadAllText("$PSScriptRoot\$Ad.ps1", [Text.Encoding]::UTF8)))
    foreach ($t in (Acik-Belgeler)) { Write-Host "açık: $t" }
    $yol = "$klasor\$DosyaAdi.SLDPRT"
    if (Test-Path -LiteralPath $yol) { throw "dosya zaten var: $yol" }
    $doc = $mb.NewPart($sablon)
    $baslik = [Sw]::Call($doc, 'GetTitle')
    $t0 = Get-Date
    try { Kur } finally { Write-Host $mb.TakeLog() }
    Write-Host ("kurulum süresi {0:0} sn" -f ((Get-Date) - $t0).TotalSeconds)
    Write-Host $mb.Measure($Ad)
    Write-Host "yüz sayısı: $($mb.FaceCount())"
    Write-Host "ağaç:"; Write-Host $mb.Tree()
    Malzeme $doc $SwMalzeme
    Ozellik $doc 'Kod' $Kod
    Ozellik $doc 'HM Malzeme' $HmMalzeme
    Ozellik $doc 'Adet' $Adet
    Ozellik $doc 'Tanım' $Tanim
    Ozellik $doc 'Revizyon' '0'
    Kaydet-Parca $doc $yol
    if (-not $AcikBirak) { [Sw]::Call($app, 'CloseDoc', [Sw]::Call($doc, 'GetTitle')) | Out-Null; $baslik = $null }
} catch {
    Write-Host "HATA: $($_.Exception.Message)"; Write-Host $_.ScriptStackTrace
    if ($baslik) { Write-Host "belge açık kaldı: $baslik" }
    exit 1
} finally { Birak-Kilit }
