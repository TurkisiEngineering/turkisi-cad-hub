# Tekerlek 1/2: Tekerlek Düzlemi, Tekerlek Taslağı (yarım profil) → Tekerlek Gövdesi (360° döndürme), Saplama D Yüzü, Kavrama Oluğu, Oluk Deseni (24); kodlu kayıt.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-tek1' 5 20
$baslik = $null; $kaydedildi = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $var = Var-Olan 'Tekerlek' 'SLDPRT'; if ($var) { throw "Tekerlek zaten var: $var" }
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); $script:doc = $doc
    $baslik = [string][Sw]::Call($doc, 'GetTitle'); Write-Host "yeni belge: $baslik"
    $zT = -17.693; $y0 = 14.445

    [void](GB-Duzlem 'Ön Düzlem' 17.693 $true 'Tekerlek Düzlemi' 'TekerlekZ' 2 $zT)
    GB-Ac 'Tekerlek Düzlemi'
    $m = [Sw]::SketchToModel($script:sk, 0.010, 0.020)
    Write-Host ("  eşleme: taslak (10, 20) → model ({0:0.###}, {1:0.###}, {2:0.###}); şartname Ön Düzlem (u,v)=(x,y)" -f ($m[0]*1000), ($m[1]*1000), ($m[2]*1000))
    # Aks profili (x, yarıçap), şartname §5 sürüm 3
    $prof = @(@(-9.59,0), @(-9.59,1.7), @(-7.14,1.7), @(-7.14,2.5), @(-3.5,2.5), @(-3.5,11), @(3.5,11), @(3.5,2.1), @(4.35,2.1), @(4.35,1.5),
              @(8.0,1.5), @(8.0,0.8), @(13.2,0.8), @(13.2,1.0), @(13.5,1.0), @(13.5,0))
    $nok = @(); foreach ($p in $prof) { $nok += , [double[]]@($p[0], ($y0 + $p[1]), $zT) }
    $L = GB-Poligon $nok $false
    $a = GB-Sk $nok[15]; $b = GB-Sk $nok[0]
    $mc = [Sw]::Call($script:skm, 'CreateCenterLine', $a[0], $a[1], 0.0, $b[0], $b[1], 0.0); if (-not $mc) { throw 'merkez çizgisi yok' }
    if ((GB-NoktaId (GB-Bas $mc)) -ne (GB-NoktaId (GB-Son $L[14]))) { GB-Iliski @((GB-Bas $mc), (GB-Son $L[14])) 'sgMERGEPOINTS' }
    if ((GB-NoktaId (GB-Son $mc)) -ne (GB-NoktaId (GB-Bas $L[0]))) { GB-Iliski @((GB-Son $mc), (GB-Bas $L[0])) 'sgMERGEPOINTS' }
    Write-Host "  nokta sayısı $(@([Sw]::Call($script:sk, 'GetSketchPoints2')).Count) (beklenen 16)"
    GB-HV (@($L) + @($mc))
    Write-Host "  ilişkilerden sonra durum $(Sk-Status)"
    $tX = GB-Tur 'X'; $tY = GB-Tur 'Y'
    GB-OlcuOrijin (GB-Bas $L[0]) $tY @(-12, ($y0 / 2), $zT) $y0 'EksenY'
    GB-OlcuOrijin (GB-Bas $L[4]) $tX @(-1.7, 28, $zT) 3.5 'TekerSolX'
    $yz = $y0 + 13
    GB-Olcu $L[4] $L[6] 'a' @(0, ($yz + 1), $zT) 7.0 'TekerEn'
    GB-Olcu $L[0] $L[2] 'a' @(-8.4, ($y0 + 4), $zT) 2.45 'SaplamaBoy'
    GB-Olcu $L[2] $L[4] 'a' @(-5.3, ($y0 + 5), $zT) 3.64 'OmuzBoy'
    GB-Olcu $L[6] $L[8] 'a' @(3.9, ($y0 + 4), $zT) 0.85 'SagOmuzBoy'
    GB-Olcu $L[8] $L[10] 'a' @(6.2, ($y0 + 4), $zT) 3.65 'AksBoy'
    GB-Olcu $L[10] $L[12] 'a' @(10.6, ($y0 + 3), $zT) 5.2 'UcBoy'
    GB-Olcu $L[12] $L[14] 'a' @(13.35, ($y0 + 3), $zT) 0.3 'BilezikBoy'
    foreach ($c in @(@(1, 'SaplamaCap', 3.4, -8.4), @(3, 'GobekOmuzCap', 5.0, -5.3), @(5, 'TekerCap', 22.0, 0), @(7, 'SagOmuzCap', 4.2, 3.9),
                     @(9, 'AksCap', 3.0, 6.2), @(11, 'UcCap', 1.6, 10.6), @(13, 'DurBilezikCap', 2.0, 13.35))) {
        $t = GB-Sk @($c[3], ($y0 - $c[2] / 2 - 1.5), $zT)
        $r = [Sw]::DimDiameter2($app, $doc, $L[$c[0]], $mc, $t[0], $t[1], $c[2] / 1000, $c[1]); if ($r -notlike "$($c[1])@*") { throw "çap $($c[1]): $r" }
    }
    Write-Host "  ölçülerden sonra durum $(Sk-Status)"
    $fmax = 0; for ($i = 0; $i -lt 16; $i++) { $pt = if ($i -lt 15) { GB-Bas $L[$i] } else { GB-Son $L[14] }; $q = [Sw]::SketchToModel($script:sk, [Sw]::Num($pt, 'X'), [Sw]::Num($pt, 'Y')); $fmax = [math]::Max($fmax, [math]::Abs($q[0]*1000 - $nok[$i][0]) + [math]::Abs($q[1]*1000 - $nok[$i][1])) }
    Write-Host "  profil noktaları en çok $([math]::Round($fmax, 5)) mm sapıyor"; if ($fmax -gt 1e-3) { throw 'profil kaydı' }
    GB-Kapat 'Tekerlek Taslağı'
    $f = [Sw]::Revolve($doc); Name-Feature $f 'Tekerlek Gövdesi'
    GB-UnsurDenetle $f 'Tekerlek Gövdesi'
    $Vr = 0.0
    $bol = @(@(1.7,2.45), @(2.5,3.64), @(11,7.0), @(2.1,0.85), @(1.5,3.65), @(0.8,5.2), @(1.0,0.3)); foreach ($s in $bol) { $Vr += [math]::PI * $s[0] * $s[0] * $s[1] }
    GB-KutuDenetle @(-9.59, 3.445, -28.693, 13.5, 25.445, -6.693) 'Tekerlek Gövdesi'
    $V1 = GB-HacimDenetle $Vr 'Tekerlek Gövdesi' 0.05

    # W3 Saplama D Yüzü: x −9.8 … −7.14, y 15.745 … 20, iki yön tümünden
    GB-Ac 'Tekerlek Düzlemi'
    [void](GB-Dikdortgen @(@(-7.14, 15.745, $zT), @(-9.8, 15.745, $zT), @(-9.8, 20, $zT), @(-7.14, 20, $zT)) 'X' 'Y' 'DYuzu' 'En' 'Boy')
    GB-Kapat 'Saplama D Yüzü Taslağı'
    $f = [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01); Name-Feature $f 'Saplama D Yüzü'
    GB-UnsurDenetle $f 'Saplama D Yüzü'
    $r = 1.7; $d = 1.3; $Aseg = $r * $r * [math]::Acos($d / $r) - $d * [math]::Sqrt($r * $r - $d * $d)
    $V2 = GB-HacimDenetle ($V1 - $Aseg * 2.45) 'Saplama D Yüzü' 0.01

    # W4 Kavrama Oluğu: Sağ Düzlem, z −18.193 … −17.193, y 24.845 … 26
    GB-Ac 'Sağ Düzlem'
    $m = [Sw]::SketchToModel($script:sk, 0.010, 0.020)
    Write-Host ("  Sağ Düzlem eşleme: taslak (10, 20) → model ({0:0.###}, {1:0.###}, {2:0.###}); şartname (u,v)=(−z,y)" -f ($m[0]*1000), ($m[1]*1000), ($m[2]*1000))
    [void](GB-Dikdortgen @(@(0, 24.845, -17.193), @(0, 24.845, -18.193), @(0, 26, -18.193), @(0, 26, -17.193)) 'Z' 'Y' 'Oluk' 'En' 'Boy')
    GB-Kapat 'Kavrama Oluğu Taslağı'
    $f = [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01); Name-Feature $f 'Kavrama Oluğu'
    GB-UnsurDenetle $f 'Kavrama Oluğu'
    $R = 11.0; $uu = 0.5; $Aol = ($uu * [math]::Sqrt($R*$R - $uu*$uu) + $R*$R * [math]::Asin($uu / $R)) - 10.4 * 2 * $uu
    $V3 = GB-HacimDenetle ($V2 - $Aol * 7.0) 'Kavrama Oluğu' 0.01

    # W5 Oluk Deseni: 24 adet, eksen = Göbek Dayama Omzu silindir yüzü (Ø5.0, tekerlek ekseni)
    $eks = $null
    foreach ($fc in @([Sw]::Call(((GB-Govdeler)[0]), 'GetFaces'))) { $sf = [Sw]::Call($fc, 'GetSurface'); if ([Sw]::Call($sf, 'IsCylinder')) { $cp = [Sw]::Get($sf, 'CylinderParams'); if ([math]::Abs($cp[6] - 0.0025) -lt 1e-7) { $eks = $fc } } }
    if (-not $eks) { throw 'Ø5.0 silindir yüzü yok' }
    $n0 = [Sw]::Call($doc, 'GetFeatureCount')
    Clear-Sel; [Sw]::SelMarked($doc, $eks, $false, 1); [void][Sw]::Call([Sw]::Call($doc, 'FeatureByName', 'Kavrama Oluğu'), 'Select2', $true, 4)
    $fm = [Sw]::Get($doc, 'FeatureManager')
    try { $f = [Sw]::Call($fm, 'FeatureCircularPattern5', 24, (2 * [math]::PI), $false, 'NULL', $false, $true, $false, $false, $false, $false, 1, 0.0, 'NULL', $false) }
    catch { Write-Host "  FeatureCircularPattern5 PowerShell'den: $_ ; Yuzey.DaireselDesen deneniyor"; $f = [Yuzey]::DaireselDesen($doc, $eks, [string[]]@('Kavrama Oluğu'), $null, 24, 'Oluk Deseni'); Write-Host "  SonHata '$([Yuzey]::SonHata)'" }
    if (-not $f) { $f = [Sw]::Call($doc, 'FeatureByPositionReverse', 0); if ([Sw]::Call($doc, 'GetFeatureCount') -le $n0) { throw 'Oluk Deseni oluşmadı' } }
    Name-Feature $f 'Oluk Deseni'; Clear-Sel
    GB-UnsurDenetle $f 'Oluk Deseni'
    $V4 = GB-HacimDenetle ($V3 - 23 * $Aol * 7.0) 'Oluk Deseni' 0.02
    GB-KutuDenetle @(-9.59, 3.445, -28.693, 13.5, 25.445, -6.693) 'Oluk Deseni' 0.02

    $var = Var-Olan 'Tekerlek' 'SLDPRT'; if ($var) { throw "kayıttan hemen önce aynı adlı dosya çıktı: $var" }
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod Tekerlek.SLDPRT"
    Kaydet; $kaydedildi = $true
    $fi = Get-Item -LiteralPath $script:yol; Write-Host "  dosya $($fi.Name) $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count)"
    Write-Host "  ağaç: $((Agac) -join ' | ')"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if (-not $kaydedildi -and $baslik) { try { [void][Sw]::Call($script:doc, 'InsertSketch2', $true) } catch {}; try { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "kaydedilmemiş '$baslik' kapatıldı" } catch {} }
    throw
} finally { Birak-Kilit }
