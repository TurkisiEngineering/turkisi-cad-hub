# PCB Referans 1/3: yeni parça, Kart Düzlemi, Kart Taslağı (16 doğru, Sağ Düzlem simetrisi), Kart Gövdesi; kodlu kayıt.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-pcb1' 5 20
$baslik = $null; $kaydedildi = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $var = Var-Olan 'PCB Referans' 'SLDPRT'
    if ($var) { throw "PCB Referans zaten var: $var (bu betik yalnız yeni parça kurar)" }
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); $script:doc = $doc
    $baslik = [string][Sw]::Call($doc, 'GetTitle'); Write-Host "yeni belge: $baslik"

    $y = 5.85
    [void](GB-Duzlem 'Üst Düzlem' $y $false 'Kart Düzlemi' 'KartAltY' 1 $y)
    GB-Ac 'Kart Düzlemi'
    # Eşleme doğrulaması (şartname §0.1: Üst Düzlem'e paralel taslakta (u,v) = (x, −z))
    $m = [Sw]::SketchToModel($script:sk, 0.010, 0.020)
    Write-Host ("  eşleme: taslak (10, 20) → model ({0:0.###}, {1:0.###}, {2:0.###}); beklenen (10, 5.85, −20)" -f ($m[0]*1000), ($m[1]*1000), ($m[2]*1000))
    if ([math]::Abs($m[0]*1000 - 10) -gt 1e-6 -or [math]::Abs($m[1]*1000 - $y) -gt 1e-6 -or [math]::Abs($m[2]*1000 + 20) -gt 1e-6) { throw 'taslak eşlemesi şartnameyle uyuşmuyor' }

    $kxz = @(@(-6.35,-7.493),@(-6.35,-30.353),@(-6.858,-30.861),@(-24.384,-30.861),@(-24.892,-30.353),@(-24.892,30.353),@(-24.384,30.861),@(24.384,30.861),
             @(24.892,30.353),@(24.892,-30.353),@(24.384,-30.861),@(6.858,-30.861),@(6.35,-30.353),@(6.35,-7.493),@(5.08,-6.223),@(-5.08,-6.223))
    $nok = @(); foreach ($p in $kxz) { $nok += , [double[]]@($p[0], $y, $p[1]) }
    $L = GB-Poligon $nok $true
    $P = @(); foreach ($cz in $L) { $P += , (GB-Bas $cz) }
    # Simetri ekseni: orijinden çentik dibine yardımcı çizgi
    $mc = GB-Cizgi @(0, $y, 0) @(0, $y, -6.223); [Sw]::Set($mc, 'ConstructionGeometry', $true)
    GB-Iliski @((GB-Bas $mc), 'ORIGIN') 'sgCOINCIDENT'
    GB-HV @($mc)
    GB-Iliski @((GB-Son $mc), $L[14]) 'sgCOINCIDENT'
    foreach ($ci in @(@(0,13), @(1,12), @(2,11), @(3,10), @(4,9), @(5,8), @(6,7), @(14,15))) {
        $P = @(); foreach ($cz in $L) { $P += , (GB-Bas $cz) }
        GB-Iliski @($P[$ci[0]], $P[$ci[1]], $mc) 'sgSYMMETRIC'
    }
    GB-HV @($L[0], $L[2], $L[4])
    Write-Host "  ilişkilerden sonra durum $(Sk-Status)"
    $P = @(); foreach ($cz in $L) { $P += , (GB-Bas $cz) }
    $tX = GB-Tur 'X'; $tZ = GB-Tur 'Z'
    GB-Olcu $P[0] $P[13] $tX @(0, $y, -10) 12.7 'CentikEn'
    GB-Olcu $P[4] $P[9] $tX @(0, $y, -34) 49.784 'KartEn'
    GB-Olcu $L[6] $L[2] 'a' @(-28, $y, 0) 61.722 'KartBoy'
    GB-OlcuOrijin $P[2] $tZ @(-15, $y, -15) 30.861 'KartOnZ'
    GB-Olcu $L[14] $L[2] 'a' @(-3, $y, -20) 24.638 'CentikDerinlik'
    GB-Olcu $P[1] $P[2] $tX @(-6.6, $y, -32) 0.508 'CentikAgizPahX'
    GB-Olcu $P[1] $P[2] $tZ @(-8, $y, -30.6) 0.508 'CentikAgizPahZ'
    GB-Olcu $P[3] $P[4] $tX @(-24.6, $y, -32) 0.508 'OnKosePahX'
    GB-Olcu $P[3] $P[4] $tZ @(-26.5, $y, -30.6) 0.508 'OnKosePahZ'
    GB-Olcu $P[5] $P[6] $tX @(-24.6, $y, 32) 0.508 'ArkaKosePahX'
    GB-Olcu $P[5] $P[6] $tZ @(-26.5, $y, 30.6) 0.508 'ArkaKosePahZ'
    GB-Olcu $P[15] $P[0] $tX @(-5.7, $y, -4.5) 1.27 'CentikDipPahX'
    GB-Olcu $P[15] $P[0] $tZ @(-8, $y, -6.8) 1.27 'CentikDipPahZ'
    Write-Host "  ölçülerden sonra durum $(Sk-Status)"
    # Nokta denetimi
    $P = @(); foreach ($cz in $L) { $P += , (GB-Bas $cz) }
    $fmax = 0; for ($i = 0; $i -lt 16; $i++) { $q = [Sw]::SketchToModel($script:sk, [Sw]::Num($P[$i], 'X'), [Sw]::Num($P[$i], 'Y')); $fmax = [math]::Max($fmax, [math]::Abs($q[0]*1000 - $kxz[$i][0]) + [math]::Abs($q[2]*1000 - $kxz[$i][1])) }
    Write-Host "  kontur noktaları json'dan en çok $([math]::Round($fmax, 5)) mm sapıyor"
    if ($fmax -gt 1e-3) { throw 'kontur noktaları kaydı' }
    GB-Kapat 'Kart Taslağı'

    $f = [Sw]::Extrude($doc, 0, 0.001595); Name-Feature $f 'Kart Gövdesi'
    [void][Sw]::RenameDim($doc, 'D1@Kart Gövdesi', 'KartKalinlik')
    GB-UnsurDenetle $f 'Kart Gövdesi'
    GB-KutuDenetle @(-24.892, 5.85, -30.861, 24.892, 7.445, 30.861) 'Kart Gövdesi'
    [void](GB-HacimDenetle 4403.323 'Kart Gövdesi' 0.05)
    $g = GB-Govdeler; if ($g.Count -ne 1) { throw "gövde sayısı $($g.Count)" }; [Sw]::Set($g[0], 'Name', 'Kart')

    $var = Var-Olan 'PCB Referans' 'SLDPRT'; if ($var) { throw "kayıttan hemen önce aynı adlı dosya çıktı: $var" }
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod PCB Referans.SLDPRT"
    Kaydet; $kaydedildi = $true
    $fi = Get-Item -LiteralPath $script:yol
    Write-Host "  dosya $($fi.Name) $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count)"
    Write-Host "  ağaç: $((Agac) -join ' | ')"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if (-not $kaydedildi -and $baslik) { try { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "kaydedilmemiş '$baslik' kapatıldı" } catch {} }
    throw
} finally { Birak-Kilit }
