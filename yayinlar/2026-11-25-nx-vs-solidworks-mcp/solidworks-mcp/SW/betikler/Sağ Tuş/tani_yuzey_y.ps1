# Tanı (salt okunur, kaydetmez): kayıtlı Sağ Tuş'ta verilen (x, z) düşeylerinde gövde yüzlerinin y değerleri (GetClosestPointOn ile düşey eşleşen noktalar).
# Üst dur bağının plakaya gömülmesini (bağ üstü y 18.7) ölçmek için.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-tus-tani' 2
$eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $script:Taraf = 'Sag'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Sağ Tuş\tus_yardim.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $baslik = TUS-Ac; $doc = $script:doc; "belge: $baslik; kirli $([Sw]::Call($doc, 'GetSaveFlag'))"
    $g = @([Sw]::Call($doc, 'GetBodies2', 0, $true))[0]
    $yuzler = @([Sw]::Call($g, 'GetFaces'))
    $noktalar = @()
    foreach ($x in @(13.0, 16.0, 19.0)) { foreach ($R in @(75.85, 76.15, 76.45)) { $noktalar += , @($x, (32 - [math]::Sqrt($R * $R - $x * $x)), $R) } }
    foreach ($kz in @(16.0, 18.0, 20.0)) { foreach ($kx in @(12.3, 18.2)) { $noktalar += , @($kx, $kz, 0) } }
    foreach ($p in $noktalar) {
        $ys = @(); $px = $p[0] / 1000; $pz = $p[1] / 1000
        foreach ($yz in $yuzler) {
            $bx = [Sw]::Call($yz, 'GetBox'); if ($px -lt $bx[0] - 1e-5 -or $px -gt $bx[3] + 1e-5 -or $pz -lt $bx[2] - 1e-5 -or $pz -gt $bx[5] + 1e-5) { continue }
            $t = [Sw]::Call($yz, 'GetTessTriangles', $true); if ($null -eq $t) { continue }
            for ($i = 0; $i -lt $t.Count; $i += 9) {
                $ax = $t[$i]; $ay = $t[$i+1]; $az = $t[$i+2]; $bxx = $t[$i+3]; $by = $t[$i+4]; $bz = $t[$i+5]; $cx = $t[$i+6]; $cy = $t[$i+7]; $cz = $t[$i+8]
                $den = ($bz - $cz) * ($ax - $cx) + ($cx - $bxx) * ($az - $cz); if ([math]::Abs($den) -lt 1e-14) { continue }
                $l1 = (($bz - $cz) * ($px - $cx) + ($cx - $bxx) * ($pz - $cz)) / $den; $l2 = (($cz - $az) * ($px - $cx) + ($ax - $cx) * ($pz - $cz)) / $den; $l3 = 1 - $l1 - $l2
                if ($l1 -ge -1e-9 -and $l2 -ge -1e-9 -and $l3 -ge -1e-9) { $ys += [math]::Round(($l1 * $ay + $l2 * $by + $l3 * $cy) * 1000, 3) }
            }
        }
        $ys = $ys | Sort-Object -Unique
        "  x $(F '{0:0.###}' $p[0]) z $(F '{0:0.###}' $p[1]) (R $(F '{0:0.##}' $p[2])): y = $($ys -join ', ')"
    }
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw }
finally { if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }; Birak-Kilit }
