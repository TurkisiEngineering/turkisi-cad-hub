# Hata ayıklama: geçici parçada CreateLine uç birleşmesi ve GetID davranışı (kaydedilmez, sonunda kapatılır).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-hata' 3 20
$baslik = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); $script:doc = $doc; $baslik = [string][Sw]::Call($doc, 'GetTitle')
    GB-Ac 'Üst Düzlem'
    $l1 = GB-Cizgi @(0,0,0) @(10,0,0); $l2 = GB-Cizgi @(10,0,0) @(10,0,-10)
    Write-Host "nokta sayısı: $(@([Sw]::Call($script:sk, 'GetSketchPoints2')).Count)"
    $a = GB-Son $l1; $b = GB-Bas $l2
    Write-Host "a tip: $($a.GetType().FullName)"
    try { $id = [Sw]::Call($a, 'GetID'); Write-Host "GetID: '$id' tip $($id.GetType().FullName)" } catch { Write-Host "GetID hata: $_" }
    try { $id = [Sw]::Get($a, 'GetID'); Write-Host "GetID prop: '$id'" } catch { Write-Host "GetID prop hata: $_" }
    $L = @($l1, $l2)
    Write-Host "L tip $($L.GetType().FullName) sayı $($L.Count); L[1] tip $($L[1].GetType().FullName)"
    $arr = @($a, $L[1]); Write-Host "arr sayı $($arr.Count)"
    try { [Sw]::SelMarked($script:doc, $L[1], $false, 0); Write-Host 'SelMarked çizgi OK' } catch { Write-Host "SelMarked çizgi hata: $_" }
    try { Clear-Sel; [Sw]::SelMarked($script:doc, $a, $false, 0); [Sw]::SelMarked($script:doc, $b, $true, 0); Write-Host "seçili $([Sw]::Call([Sw]::Get($script:doc,'SelectionManager'),'GetSelectedObjectCount2',-1))" } catch { Write-Host "hata: $_" }
    [void][Sw]::Call($script:doc, 'SketchAddConstraints', 'sgMERGEPOINTS'); Clear-Sel
    Write-Host "birleştirme sonrası nokta sayısı: $(@([Sw]::Call($script:sk, 'GetSketchPoints2')).Count)"
    $pts = @([Sw]::Call($script:sk, 'GetSketchPoints2')); foreach ($p in $pts) { Write-Host ("  nokta {0:0.###},{1:0.###}" -f ([Sw]::Num($p,'X')*1000), ([Sw]::Num($p,'Y')*1000)) }
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)" } finally {
    if ($baslik) { try { [void][Sw]::Call($script:doc, 'InsertSketch2', $true) } catch {}; [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "kapatıldı $baslik" }
    Birak-Kilit }
