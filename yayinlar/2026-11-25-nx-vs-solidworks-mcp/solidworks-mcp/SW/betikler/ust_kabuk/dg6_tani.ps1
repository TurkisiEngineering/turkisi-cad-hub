# DG6 tanı: DG1–DG5 kurulur (Dis-Govde DG6'da durur), S∩C kenarlarına farklı radyus / kenar alt kümesi / taşma tipi denenir; her başarılı deneme silinir. Kaydedilmez.
param([switch]$Ters)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit 'fare-A-dg6-tani' 20
$baslik = $null; $eski77 = $null; $once = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    if (-not (Get-Command Dis-Govde -ErrorAction SilentlyContinue)) { throw 'ortak.ps1 içinde Dis-Govde yok' }
    $eski77 = [Yuzey]::SorunNeKapat($app); $once = Acik-Belgeler
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); $script:doc = $doc; $baslik = [string][Sw]::Call($doc, 'GetTitle')
    if ([string]::IsNullOrWhiteSpace($baslik) -or ($once -contains $baslik)) { $baslik = $null; throw 'başlık şüpheli' }
    try { [void](Dis-Govde -Et 2.0 -Onek '' -SirtR 12 -RadyusSiraTers:$Ters) } catch { Write-Host "Dis-Govde durdu (beklenen): $_" }
    $fm = [Sw]::Get($doc, 'FeatureManager'); $sm = [Sw]::Get($doc, 'SelectionManager')
    function Kenarlar { [void][Yuzey]::UnsurlarArasiKenarSec($doc, [string[]]@('Yan Siluet Kesimi'), [string[]]@('Kesit Kesimi'), $false); $l = @(); $n = [Sw]::Call($sm, 'GetSelectedObjectCount2', -1); for ($i = 1; $i -le $n; $i++) { $l += [Sw]::Call($sm, 'GetSelectedObject6', $i, -1) }; return , $l }
    $ks = Kenarlar
    Write-Host "S∩C kenar sayısı $($ks.Count)"
    $i = 0; foreach ($e in $ks) { $i++; $a = [Sw]::Call([Sw]::Call($e, 'GetStartVertex'), 'GetPoint'); $b = [Sw]::Call([Sw]::Call($e, 'GetEndVertex'), 'GetPoint'); $cp = [Sw]::Call($e, 'GetCurveParams3'); $uz = [double][Sw]::Get($cp, 'UMaxValue') - [double][Sw]::Get($cp, 'UMinValue')
        $fc = [Sw]::Call($e, 'GetTwoAdjacentFaces2'); $u = @(); foreach ($f in $fc) { $u += [string][Sw]::Get([Sw]::Call($f, 'GetFeature'), 'Name') + '/' + $(if ([Sw]::Call([Sw]::Call($f,'GetSurface'),'IsCylinder')) {'sil'} elseif ([Sw]::Call([Sw]::Call($f,'GetSurface'),'IsPlane')) {'düz'} else {'?'}) }
        Write-Host ("  kenar {0}: ({1:0.00}, {2:0.00}, {3:0.00}) → ({4:0.00}, {5:0.00}, {6:0.00}) param {7:0.000}  [{8}]" -f $i, ($a[0]*1000), ($a[1]*1000), ($a[2]*1000), ($b[0]*1000), ($b[1]*1000), ($b[2]*1000), $uz, ($u -join ' | ')) }
    function Dene([string]$ad, [double]$r, [int]$tasma, [scriptblock]$secici) {
        $kk = & $secici; [void][Sw]::Call($doc, 'ClearSelection2', $true); foreach ($e in $kk) { [Sw]::Sel($e, $true) }
        $n0 = [Sw]::Call($doc, 'GetFeatureCount'); $v0 = [Sw]::Hacim($doc)
        $f = $fm.GetType().InvokeMember('FeatureFillet3', [Reflection.BindingFlags]::InvokeMethod, $null, $fm, @(195, ($r / 1000), $tasma, 0, $null, $null, $null))
        $n1 = [Sw]::Call($doc, 'GetFeatureCount')
        if ($n1 -gt $n0) { $son = [Sw]::Call($doc, 'FeatureByPositionReverse', 0); $nm = [string][Sw]::Get($son, 'Name'); $fy = @([Sw]::Call($son, 'GetFaces')).Count
            Write-Host ("  {0}: R{1} taşma {2}, {3} kenar → OLUŞTU, hacim {4:0.0} → {5:0.0}, yüz {6}, {7}" -f $ad, $r, $tasma, $kk.Count, $v0, [Sw]::Hacim($doc), $fy, (Uyari $son)); [void][Sw]::DeleteFeature($doc, $nm) }
        else { Write-Host ("  {0}: R{1} taşma {2}, {3} kenar → oluşmadı" -f $ad, $r, $tasma, $kk.Count) }
    }
    $hepsi = { Kenarlar }
    $orta = { $l = Kenarlar; $r = @(); foreach ($e in $l) { $a = [Sw]::Call([Sw]::Call($e, 'GetStartVertex'), 'GetPoint'); $b = [Sw]::Call([Sw]::Call($e, 'GetEndVertex'), 'GetPoint'); if ([math]::Max([math]::Abs($a[0]), [math]::Abs($b[0])) -lt 0.0285) { $r += $e } }; return , $r }
    $sag = { $l = Kenarlar; $r = @(); foreach ($e in $l) { $a = [Sw]::Call([Sw]::Call($e, 'GetStartVertex'), 'GetPoint'); if ($a[0] -gt 0) { $r += $e } }; return , $r }
    foreach ($t in @(0, 1, 2)) { Dene 'hepsi' 12 $t $hepsi }
    Dene 'sağ zincir' 12 0 $sag
    Dene 'orta (x<28.5)' 12 0 $orta
    foreach ($r in @(6, 4, 2, 1)) { Dene 'hepsi' $r 0 $hepsi }
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)" } finally {
    if ($baslik -and $once -and -not ($once -contains $baslik)) { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "deneme belgesi kaydedilmeden kapatıldı: $baslik" }
    if ($null -ne $eski77) { [Yuzey]::SorunNeGeri($app, $eski77) }
    Birak-Kilit
}
