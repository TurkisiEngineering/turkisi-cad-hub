# Üst Kabuk 3. betik (şartname §2): U9 Arka Insert Delikleri → U9b Ön Insert Delikleri → U9c Ön Vida Geçiş Delikleri → U10 Menteşe Pim Delikleri
# → U11 Yan Pim Delikleri (hepsi Delik Sihirbazı, basit delik, kör, uç 118°) → kaydet.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 6
$benimBaslik = $null; $eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $benimBaslik = UK-Ac; $doc = $script:doc; "belge: $benimBaslik"
    $agac = Unsur-Adlari
    if ($agac -contains 'Arka Insert Delikleri Ø3.2×4') { throw 'delikler zaten var (uk3 yeniden çalıştırılmaz)' }
    if ($agac -notcontains 'Menteşe Kulağı 2') { throw 'uk2 tamamlanmamış' }
    $V = [Sw]::Hacim($doc); "  başlangıç hacmi $(F '{0:0.000}' $V)"

    function Konum-Ac($h) {
        $skf = [Delik]::PositionSketch($h); if (-not $skf) { throw 'konum taslağı yok' }
        Clear-Sel; [void][Sw]::Call($skf, 'Select2', $false, 0); [void][Sw]::Call($script:doc, 'EditSketch')
        $script:sk = [Sw]::Call($script:doc, 'GetActiveSketch2'); if (-not $script:sk) { throw 'konum taslağı açılamadı' }
        return @([Sw]::Call($script:sk, 'GetSketchPoints2'))
    }
    function Konum-Kapat([string]$ad) {
        $st = Sk-Status
        [void][Sw]::Call($script:doc, 'InsertSketch2', $true); [void][Sw]::Call($script:doc, 'ForceRebuild3', $false); $script:sk = $null
        Write-Host "  $ad konum taslağı durumu: $st"; if ($st -ne 3) { throw "$ad konum taslağı tam tanımlı değil ($st)" }
    }
    # İki delik (x = ±22.86, z = hz): merkezler arası yatay yapı çizgisi + orijinden ortasına düşey yapı çizgisi; ölçüler DelikAraX, zAd
    function Delik-Cift([string]$ad, [double]$y, [double]$hz, [double]$cap, [double]$der, [string]$zAd, [double]$bek) {
        $h = [Delik]::Clearance2($script:doc, 0.02286, ($y / 1000), ($hz / 1000), (F 'Ø{0}' $cap), ($cap / 1000), 0, ($der / 1000))
        if ([Delik]::Clearance2Uyari) { Write-Host "    Clearance2 uyarısı: $([Delik]::Clearance2Uyari)" }
        Write-Host "  AddPoints: $([Delik]::AddPoints($script:app, $script:doc, $h, [double[]]@(-0.02286, ($y / 1000), ($hz / 1000))))"
        Write-Host "  Name2: $([Delik]::Name2($h, $ad))"
        $pts = @(Konum-Ac $h); if ($pts.Count -ne 2) { throw "$ad konum noktası 2 değil: $($pts.Count)" }
        $pR = $pts | Where-Object { (Nokta-Model $_)[0] -gt 0 } | Select-Object -First 1; $pL = $pts | Where-Object { (Nokta-Model $_)[0] -lt 0 } | Select-Object -First 1
        foreach ($p in @($pR, $pL)) { $m = Nokta-Model $p; Write-Host "    nokta $(F '({0:0.###}; {1:0.###}; {2:0.###})' $m[0] $m[1] $m[2])" }
        DB $true; $cc = Sk-Cizgi @(-22.86, $y, $hz) @(22.86, $y, $hz); $eks = Sk-Cizgi @(0, $y, 0) @(0, $y, $hz); DB $false; Yapi $cc; Yapi $eks
        Cakistir (BasN $cc) $pL; Cakistir (SonN $cc) $pR; HV $cc
        Iliski @((BasN $eks), 'ORIGIN') 'sgCOINCIDENT'; HV $eks; Iliski @((SonN $eks), $cc) 'sgATMIDDLE'
        $null = Olcu @($cc) 'a' @(0, $y, ($hz + [math]::Sign($hz) * 5)) 45.72 'DelikAraX'
        $null = Olcu @($eks) 'a' @(-4, $y, ($hz / 2)) ([math]::Abs($hz)) $zAd
        Konum-Kapat $ad
        Write-Host "  Tanim2: $([Delik]::Tanim2($h))"
        return (Adim $ad $script:Vs (-$bek) 0.02 0.3 $KUTU40)
    }
    function Delik-Tek([string]$ad, $p, [double]$cap, [double]$der, $olc, [double]$bek) {
        $h = [Delik]::Clearance2($script:doc, ($p[0] / 1000), ($p[1] / 1000), ($p[2] / 1000), (F 'Ø{0}' $cap), ($cap / 1000), 0, ($der / 1000))
        if ([Delik]::Clearance2Uyari) { Write-Host "    Clearance2 uyarısı: $([Delik]::Clearance2Uyari)" }
        Write-Host "  Name2: $([Delik]::Name2($h, $ad))"
        $pts = @(Konum-Ac $h); if ($pts.Count -ne 1) { throw "$ad konum noktası 1 değil: $($pts.Count)" }
        $m = Nokta-Model $pts[0]; Write-Host "    nokta $(F '({0:0.###}; {1:0.###}; {2:0.###})' $m[0] $m[1] $m[2])"
        foreach ($o in $olc) { $null = Olcu @($pts[0], 'ORIGIN') (Eksen-Tur $o[0]) $o[1] $o[2] $o[3] }
        Konum-Kapat $ad
        Write-Host "  Tanim2: $([Delik]::Tanim2($h))"
        return (Adim $ad $script:Vs (-$bek) 0.02 0.3 $KUTU40)
    }
    $script:Vs = $V
    # U9 arka kule alt yüzleri (y 7.445), Ø3.2 kör 4.0 (→ y 11.445)
    $script:Vs = Delik-Cift 'Arka Insert Delikleri Ø3.2×4' 7.445 28.829 3.2 4.0 'DelikZ' $BEK.U9
    # U9b ön kule üst yüzleri (y 16.9), Ø3.2 kör 4.0 aşağı (→ y 12.9, omuz)
    $script:Vs = Delik-Cift 'Ön Insert Delikleri Ø3.2×4' 16.9 -28.829 3.2 4.0 'DelikZ' $BEK.U9b
    # U9c ön kule alt yüzleri (y 7.445), Ø2.4 kör 5.455 (→ y 12.9; insert deliğine açılır)
    $script:Vs = Delik-Cift 'Ön Vida Geçiş Delikleri Ø2.4' 7.445 -28.829 2.4 5.455 'DelikZ' $BEK.U9c
    # U10 menteşe kulağı 1'in x = 9.0 yüzü, eksen (y 33.0, z 18), Ø1.8 kör 12.0 (x 9 → 21; dip kulak 2 içinde)
    $script:Vs = Delik-Tek 'Menteşe Pim Delikleri Ø1.8' @(9.0, 33.0, 18.0) 1.8 12.0 @(@('Y', @(9, 25, 12), 33.0, 'PimY'), @('Z', @(9, 36, 9), 18.0, 'PimZ')) $BEK.U10
    # U11 ön yan pim kulağının z = −4.593 yüzü, eksen (x −26, y 14), Ø1.8 kör 32.68 (→ z 28.087)
    $script:Vs = Delik-Tek 'Yan Pim Delikleri Ø1.8' @(-26.0, 14.0, -4.593) 1.8 32.68 @(@('X', @(-13, 8, -4.593), 26.0, 'YanPimX'), @('Y', @(-30, 7, -4.593), 14.0, 'YanPimY')) $BEK.U11
    Clear-Sel
    Kaydet-Denetle
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and $benimBaslik.Trim() -ne '' -and $benimBaslik -like '261125-* Üst Kabuk.SLDPRT' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı (diskteki son kayıt korunur): $benimBaslik" } catch { }
    }
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
