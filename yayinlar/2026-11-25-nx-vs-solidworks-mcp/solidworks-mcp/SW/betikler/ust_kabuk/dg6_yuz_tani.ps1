# DG6 yüz tanısı: deneme parçasında Dis-Govde (-TaniModu, kabuklu), Sırt Radyusu yüzlerinin GetBox ↔ üçgenleme (gerçek) kutusu,
# alan ve komşu yüzler. Parametre: -SirtR listesi. Hiçbir belge kaydedilmez.
param([double[]]$SirtR = @(7.5))
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit 'fare-A-dg6-yuz-tani' 10
$eski77 = $null; $acilan = @()
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $inv = [Globalization.CultureInfo]::InvariantCulture
    function YuzTip($y) { $s = [Sw]::Call($y, 'GetSurface'); if ([Sw]::Call($s, 'IsCylinder')) { 'silindir' } elseif ([Sw]::Call($s, 'IsTorus')) { 'torus' } elseif ([Sw]::Call($s, 'IsPlane')) { 'düzlem' } elseif ([Sw]::Call($s, 'IsSphere')) { 'küre' } elseif ([Sw]::Call($s, 'IsCone')) { 'koni' } else { "bspline/diğer($([Sw]::Call($s, 'Identity')))" } }
    function TessKutu($y) {
        $t = [Sw]::Call($y, 'GetTessTriangles', $true); if ($null -eq $t) { return 'üçgen yok' }
        $a = @($t); $mn = @(1e9, 1e9, 1e9); $mx = @(-1e9, -1e9, -1e9)
        for ($i = 0; $i -lt $a.Count; $i += 3) { for ($k = 0; $k -lt 3; $k++) { $v = [double]$a[$i + $k] * 1000; if ($v -lt $mn[$k]) { $mn[$k] = $v }; if ($v -gt $mx[$k]) { $mx[$k] = $v } } }
        return [string]::Format($inv, 'x {0:0.00}…{1:0.00} y {2:0.00}…{3:0.00} z {4:0.00}…{5:0.00} ({6} üçgen)', $mn[0], $mx[0], $mn[1], $mx[1], $mn[2], $mx[2], $a.Count / 9)
    }
    function Komsular($y) {
        $l = @(); foreach ($e in @([Sw]::Call($y, 'GetEdges'))) { foreach ($f2 in @([Sw]::Call($e, 'GetTwoAdjacentFaces2'))) { if ($null -ne $f2 -and -not [object]::ReferenceEquals($f2, $y)) { $u = [Sw]::Call($f2, 'GetFeature'); $l += [string][Sw]::Get($u, 'Name') } } }
        return (($l | Group-Object | ForEach-Object { "$($_.Name)×$($_.Count)" }) -join ', ')
    }
    foreach ($R in $SirtR) {
        $once = Acik-Belgeler
        $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); if ($null -eq $doc) { throw 'yeni belge açılmadı' }
        $script:doc = $doc; $bas = [string][Sw]::Call($doc, 'GetTitle')
        if ([string]::IsNullOrWhiteSpace($bas) -or ($once -contains $bas)) { throw "yeni belge başlığı şüpheli: '$bas'" }
        $acilan += $bas
        Write-Host "===== SirtR $R  ($bas) ====="
        $sonuc = Dis-Govde -Et 2.0 -Onek '' -SirtR $R -TaniModu
        Write-Host ([string]::Format($inv, 'SONUÇ: kabuklu hacim {0:0.00}, dolu {1:0.00}, radyussuz {2:0.00}; {3}', $sonuc.Hacim, $sonuc.HacimDolu, $sonuc.HacimRadyussuz, $sonuc.KutuMetni))
        Write-Host "SONUÇ yüzler dolu: $($sonuc.YuzDolu); son: $($sonuc.Yuz)"
        foreach ($ad in @([string]::Format($inv, 'Sırt Radyusu R{0}', $R))) {
            $f = [Sw]::Call($doc, 'FeatureByName', $ad); if ($null -eq $f) { Write-Host "$ad yok"; continue }
            $yz = @([Sw]::Call($f, 'GetFaces')); Write-Host "$ad : $($yz.Count) yüz"
            foreach ($y in $yz) {
                $bx = [Sw]::Call($y, 'GetBox')
                Write-Host ([string]::Format($inv, '   {0,-22} alan {1,8:0.00} mm²; GetBox z {2:0.0}…{3:0.0}; gerçek {4}', (YuzTip $y), ([double][Sw]::Call($y, 'GetArea') * 1e6), ($bx[2] * 1000), ($bx[5] * 1000), (TessKutu $y)))
                Write-Host "      komşu: $(Komsular $y)"
            }
        }
        [void][Sw]::Call($app, 'CloseDoc', $bas); $acilan = @($acilan | Where-Object { $_ -ne $bas }); Write-Host "kaydedilmeden kapatıldı: $bas"
    }
} catch {
    Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
} finally {
    foreach ($b in $acilan) { if ($b) { [void][Sw]::Call($app, 'CloseDoc', $b); Write-Host "kaydedilmeden kapatıldı: $b" } }
    if ($null -ne $eski77) { [Yuzey]::SorunNeGeri($app, $eski77) }
    try { Write-Host "açık belgeler (sonra): $((Acik-Belgeler) -join ' | ')" } catch {}
    Birak-Kilit
}
