# Hata ayıklama: sgMERGEPOINTS sonrası nokta/ilişki sayıları (yeni parça, kaydetmeden kapatılır)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit 'fare-A-hata' 20
$baslik = $null; $once = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $once = Acik-Belgeler
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); $script:doc = $doc; $baslik = [string][Sw]::Call($doc, 'GetTitle')
    if ($once -contains $baslik) { $baslik = $null; throw 'başlık' }
    [void][Sw]::SelectById($doc, 'Ön Düzlem', 'PLANE', $false); [void][Sw]::Call($doc, 'InsertSketch2', $true); $sk = [Sw]::Call($doc, 'GetActiveSketch2')
    $skm = [Sw]::Get($doc, 'SketchManager'); [Sw]::Set($skm, 'AddToDB', $true)
    $l1 = [Sw]::Call($skm, 'CreateLine', 0.0, 0.0, 0.0, 0.01, 0.0, 0.0); $l2 = [Sw]::Call($skm, 'CreateLine', 0.01, 0.0, 0.0, 0.01, 0.01, 0.0)
    $a1 = [Sw]::Call($skm, 'Create3PointArc', 0.01, 0.01, 0.0, 0.0, 0.01, 0.0, 0.005, 0.015, 0.0)
    [Sw]::Set($skm, 'AddToDB', $false)
    $rm = [Sw]::Get($sk, 'RelationManager')
    function Say { "noktalar2=$(@([Sw]::Call($sk,'GetSketchPoints2')).Count) ptsCount2=$([Sw]::Call($sk,'GetSketchPointsCount2')) iliski=$([Sw]::Call($rm,'GetRelationsCount',0))" }
    Write-Host "önce: $(Say)"
    [void][Sw]::Call($doc, 'ClearSelection2', $true); [Sw]::Sel([Sw]::Call($l1,'GetEndPoint2'), $false); [Sw]::Sel([Sw]::Call($l2,'GetStartPoint2'), $true)
    Write-Host "seçili: $([Sw]::Call([Sw]::Get($doc,'SelectionManager'),'GetSelectedObjectCount2',-1))"
    [void][Sw]::Call($doc, 'SketchAddConstraints', 'sgMERGEPOINTS'); Write-Host "merge (Sel) sonrası: $(Say)"
    [void][Sw]::Call($doc, 'ClearSelection2', $true); [Sw]::SelMarked($doc, [Sw]::Call($l2,'GetEndPoint2'), $false, 0); [Sw]::SelMarked($doc, [Sw]::Call($a1,'GetStartPoint2'), $true, 0)
    Write-Host "seçili: $([Sw]::Call([Sw]::Get($doc,'SelectionManager'),'GetSelectedObjectCount2',-1))"
    [void][Sw]::Call($doc, 'SketchAddConstraints', 'sgMERGEPOINTS'); Write-Host "merge (SelMarked) sonrası: $(Say)"
    $p = [Sw]::Call($a1,'GetStartPoint2'); $q = [Sw]::Call($a1,'GetEndPoint2'); Write-Host ("yay başlangıç ({0},{1}) bitiş ({2},{3})" -f ([Sw]::Num($p,'X')*1000), ([Sw]::Num($p,'Y')*1000), ([Sw]::Num($q,'X')*1000), ([Sw]::Num($q,'Y')*1000))
    [void][Sw]::Call($doc, 'ClearSelection2', $true); [Sw]::Sel($l1, $false); [Sw]::Sel($a1, $true); [void][Sw]::Call($doc, 'SketchAddConstraints', 'sgTANGENT'); Write-Host "teğet sonrası: $(Say)"
} catch { Write-Host "HATA: $_ @ $($_.InvocationInfo.ScriptLineNumber)" } finally {
    if ($baslik) { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "kapatıldı $baslik" }
    Birak-Kilit
}
