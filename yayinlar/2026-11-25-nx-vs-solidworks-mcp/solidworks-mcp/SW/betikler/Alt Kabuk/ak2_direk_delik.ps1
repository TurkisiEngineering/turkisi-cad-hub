# Alt Kabuk 2. betik: A4 Kart Direkleri → A5 M2 Havşa Delikleri (Delik Sihirbazı, tip 141 düz havşa başlı) → A6 Lens Penceresi → A7 Ayak Cepleri → kaydet.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-alt-kabuk' 20
$benimBaslik = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
    $script:yol = Var-Olan 'Alt Kabuk' 'SLDPRT'; if (-not $script:yol) { throw 'Alt Kabuk dosyası yok (önce ak1)' }
    Ensure-Doc $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "belge: $benimBaslik"
    $agac = Unsur-Adlari
    if ($agac -contains 'Kart Direkleri') { throw 'Kart Direkleri zaten var (ak2 yeniden çalıştırılmaz)' }
    $V = [Sw]::Hacim($doc); "  başlangıç hacmi $V"

    # A4 Kart Direkleri: taban üst yüzü (y 2.4); 4 × Ø5, merkezler yardımcı merkez dikdörtgenin köşelerinde (±22.86; ±28.829)
    Open-SketchOnFaceAt 0 1 0 2.4 0 2.4 0
    "  eksenler: X=$(Eksen-Tur 'X') Z=$(Eksen-Tur 'Z')"
    if ((Eksen-Tur 'X') -ne 'h') { throw 'üst yüz taslağında X yatay değil; CenterRect yönü gözden geçirilmeli' }
    $log = ''; $rr = [Sw]::CenterRect($app, $doc, 0.04572, 0.057658, 'DirekAraX', 'DirekAraZ', [ref]$log); "  CenterRect: $log"
    foreach ($ln in $rr[0..3]) { Yapi $ln }
    $koseler = @(); foreach ($ln in $rr[0..3]) { $koseler += (BasN $ln) }
    DB $true
    $dl = @(); foreach ($p in @(@(22.86, 28.829), @(-22.86, 28.829), @(-22.86, -28.829), @(22.86, -28.829))) { $dl += (Sk-Daire $p[0] 2.4 $p[1] 5.0) }
    DB $false
    foreach ($c in $dl) {
        $cm = Nokta-Model (MerkezN $c); $enb = $null; $enu = 1e9
        foreach ($kp in $koseler) { $km = Nokta-Model $kp; $u = [math]::Abs($km[0] - $cm[0]) + [math]::Abs($km[2] - $cm[2]); if ($u -lt $enu) { $enu = $u; $enb = $kp } }
        if ($enu -gt 1e-3) { throw "direk merkezi köşeye uzak: $enu mm" }
        Iliski @((MerkezN $c), $enb) 'sgMERGEPOINTS'
    }
    for ($i = 1; $i -lt 4; $i++) { Iliski @($dl[0], $dl[$i]) 'sgSAMELENGTH' }
    $null = Olcu @($dl[0]) 'a' @(30, 2.4, 36) 5.0 'DirekCap'
    $st = Sk-Status; "  Direk Taslağı durumu: $st"; if ($st -ne 3) { throw "Direk Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Direk Taslağı'
    $f = [Sw]::Extrude($doc, 0, 0.00315); Name-Feature $f 'Kart Direkleri'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Kart Direkleri', 'DirekBoy'))"
    $V = Adim-Denetle 'Kart Direkleri' ($V + 247.400) 0.5 @(-32, 0.4, -48, 32, 5.55, 74)

    # A5 M2 Havşa Delikleri: taban alt yüzü (y 0.4, normal -Y), Ø2.4 tümünden, havşa Ø4.4 × 90° (derinlik 1.0), ISO
    Clear-Sel
    if (-not [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -0.0004, 0.02286, 0.0004, -0.028829, $false)) { throw 'alt yüz seçilemedi' }
    [Delik]::UseSelection = $true
    try { $h = [Delik]::Countersink($doc, 0.02286, 0.0004, -0.028829, 'M2', 0.0024, 0.0044, [math]::PI / 2, $true, 0) } finally { [Delik]::UseSelection = $false }
    if (-not $h) { throw 'havşa deliği açılmadı' }
    "  AddPoints: $([Delik]::AddPoints($app, $doc, $h, [double[]]@(-0.02286, 0.0004, -0.028829, 0.02286, 0.0004, 0.028829, -0.02286, 0.0004, 0.028829)))"
    "  Name2: $([Delik]::Name2($h, 'M2 Havşa Delikleri'))"
    $skf = [Delik]::PositionSketch($h); if (-not $skf) { throw 'konum taslağı yok' }
    Clear-Sel; [void][Sw]::Call($skf, 'Select2', $false, 0); [void][Sw]::Call($doc, 'EditSketch')
    $script:sk = [Sw]::Call($doc, 'GetActiveSketch2'); if (-not $script:sk) { throw 'konum taslağı açılamadı' }
    $pts = @([Sw]::Call($script:sk, 'GetSketchPoints2')); "  konum taslağı $([Sw]::Get($skf, 'Name')): $($pts.Count) nokta, X=$(Eksen-Tur 'X')"
    if ($pts.Count -ne 4) { throw "konum noktası 4 değil: $($pts.Count)" }
    $wx = 0.04572; $wz = 0.057658; if ((Eksen-Tur 'X') -ne 'h') { $wx = 0.057658; $wz = 0.04572 }
    $nmX = if ((Eksen-Tur 'X') -eq 'h') { 'DelikAraX' } else { 'DelikAraZ' }; $nmZ = if ($nmX -eq 'DelikAraX') { 'DelikAraZ' } else { 'DelikAraX' }
    $log = ''; $rr = [Sw]::CenterRect($app, $doc, $wx, $wz, $nmX, $nmZ, [ref]$log); "  CenterRect: $log"
    foreach ($ln in $rr[0..3]) { Yapi $ln }
    $koseler = @(); foreach ($ln in $rr[0..3]) { $koseler += (BasN $ln) }
    foreach ($p in $pts) {
        $pm = Nokta-Model $p; $enb = $null; $enu = 1e9
        foreach ($kp in $koseler) { $km = Nokta-Model $kp; $u = [math]::Abs($km[0] - $pm[0]) + [math]::Abs($km[2] - $pm[2]); if ($u -lt $enu) { $enu = $u; $enb = $kp } }
        if ($enu -gt 1e-3) { throw "delik noktası köşeye uzak: $enu mm" }
        $i0 = Iliski-Sayisi; $s0 = Sk-Status
        Rel @($p, $enb) 'sgCOINCIDENT'
        "    nokta-köşe çakışık: ilişki $i0 → $(Iliski-Sayisi), nokta $(Nokta-Sayisi), durum $s0 → $(Sk-Status)"
    }
    $st = Sk-Status
    [void][Sw]::Call($doc, 'InsertSketch2', $true); [void][Sw]::Call($doc, 'ForceRebuild3', $false); $script:sk = $null
    "  konum taslağı durumu: $st"; if ($st -ne 3) { throw "delik konum taslağı tam tanımlı değil ($st)" }
    "  Tanim2: $([Delik]::Tanim2($h))"
    $V = Adim-Denetle 'M2 Havşa Delikleri' ($V - 112.461) 0.3 @(-32, 0.4, -48, 32, 5.55, 74)
    $kn = 0; foreach ($p in @(@(1, 1), @(-1, 1), @(1, -1), @(-1, -1))) { if ([Sw]::FindCircularEdge($doc, 0.02286 * $p[0], 0.0004, 0.028829 * $p[1], 0.0022)) { $kn++ } }; "  alt yüzde Ø4.4 havşa kenarı: $kn / 4"
    if ($kn -ne 4) { throw 'havşa kenarları alt yüzde değil' }

    # A6 Lens Penceresi: alt yüz, 19.1 (x) × 21.4 (z), merkez (0; 10.927), tümünden
    Open-SketchOnFaceAt 0 -1 0 -0.4 0 0.4 -40
    $r = Dikdortgen @(-9.55, 0.4, 0.227) @(9.55, 0.4, 0.227) @(9.55, 0.4, 21.627) @(-9.55, 0.4, 21.627)
    $null = Olcu @($r.L[0]) 'a' @(0, 0.4, -3) 19.1 'LensEn'
    $null = Olcu @($r.L[1]) 'a' @(13, 0.4, 10.927) 21.4 'LensBoy'
    if ((Eksen-Tur 'X') -eq 'h') { Iliski @($r.M, 'ORIGIN') 'sgVERTICALPOINTS2D' } else { Iliski @($r.M, 'ORIGIN') 'sgHORIZONTALPOINTS2D' }
    $null = Olcu @($r.M, 'ORIGIN') (Eksen-Tur 'Z') @(-14, 0.4, 5) 10.927 'LensZ'
    $st = Sk-Status; "  Lens Penceresi Taslağı durumu: $st"; if ($st -ne 3) { throw "Lens taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Lens Penceresi Taslağı'
    $f = [Sw]::Cut($doc, 1, 0, $false); Name-Feature $f 'Lens Penceresi'
    $V = Adim-Denetle 'Lens Penceresi' ($V - 817.48) 0.3 @(-32, 0.4, -48, 32, 5.55, 74)

    # A7 Ayak Cepleri: alt yüz, kör 0.25; ön 28×6 (0;-40), arka 30×6 (0;62), lens ayakları 4×18 (±14.55; 10.927)
    Open-SketchOnFaceAt 0 -1 0 -0.4 0 0.4 -40
    $hzZ = Eksen-Tur 'Z'; $hzX = Eksen-Tur 'X'
    $hizaX = if ($hzX -eq 'h') { 'sgVERTICALPOINTS2D' } else { 'sgHORIZONTALPOINTS2D' }
    $on = Dikdortgen @(-14, 0.4, -43) @(14, 0.4, -43) @(14, 0.4, -37) @(-14, 0.4, -37)
    $null = Olcu @($on.L[0]) 'a' @(0, 0.4, -46) 28 'OnAyakEn'
    $null = Olcu @($on.L[1]) 'a' @(18, 0.4, -40) 6 'OnAyakBoy'
    Iliski @($on.M, 'ORIGIN') $hizaX
    $null = Olcu @($on.M, 'ORIGIN') $hzZ @(-18, 0.4, -20) 40 'OnAyakZ'
    $ar = Dikdortgen @(-15, 0.4, 59) @(15, 0.4, 59) @(15, 0.4, 65) @(-15, 0.4, 65)
    $null = Olcu @($ar.L[2]) 'a' @(0, 0.4, 68) 30 'ArkaAyakEn'
    $null = Olcu @($ar.L[1]) 'a' @(19, 0.4, 62) 6 'ArkaAyakBoy'
    Iliski @($ar.M, 'ORIGIN') $hizaX
    $null = Olcu @($ar.M, 'ORIGIN') $hzZ @(-20, 0.4, 30) 62 'ArkaAyakZ'
    $sg = Dikdortgen @(12.55, 0.4, 1.927) @(16.55, 0.4, 1.927) @(16.55, 0.4, 19.927) @(12.55, 0.4, 19.927)
    $sl = Dikdortgen @(-16.55, 0.4, 1.927) @(-12.55, 0.4, 1.927) @(-12.55, 0.4, 19.927) @(-16.55, 0.4, 19.927)
    $null = Olcu @($sg.L[0]) 'a' @(14.55, 0.4, -1) 4 'LensAyakEn'
    $null = Olcu @($sg.L[1]) 'a' @(19, 0.4, 10.927) 18 'LensAyakBoy'
    Iliski @($sl.L[0], $sg.L[0]) 'sgSAMELENGTH'; Iliski @($sl.L[1], $sg.L[1]) 'sgSAMELENGTH'
    DB $true
    $bag = Sk-Cizgi @(-14.55, 0.4, 10.927) @(14.55, 0.4, 10.927)
    $orta = Sk-Cizgi @(0, 0.4, 0) @(0, 0.4, 10.927)
    DB $false
    Yapi $bag; Yapi $orta
    Iliski @((BasN $bag), $sl.M) 'sgCOINCIDENT'; Iliski @((SonN $bag), $sg.M) 'sgCOINCIDENT'
    $ob = BasN $orta; if ([math]::Abs((Nokta-Model $ob)[2]) -gt 1e-3) { $ob = SonN $orta; $os = BasN $orta } else { $os = SonN $orta }
    Iliski @($ob, 'ORIGIN') 'sgCOINCIDENT'
    HV $orta
    Iliski @($os, $bag) 'sgATMIDDLE'
    Iliski @($orta, $bag) 'sgPERPENDICULAR'
    $null = Olcu @($bag) 'a' @(0, 0.4, 14) 29.1 'LensAyakAra'
    $null = Olcu @($orta) 'a' @(-4, 0.4, 5) 10.927 'LensAyakZ'
    $st = Sk-Status; "  Ayak Cepleri Taslağı durumu: $st"; if ($st -ne 3) { throw "Ayak cepleri taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Ayak Cepleri Taslağı'
    $f = [Sw]::Cut($doc, 0, 0.00025, $false); Name-Feature $f 'Ayak Cepleri'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Ayak Cepleri', 'AyakCepDerinlik'))"
    $V = Adim-Denetle 'Ayak Cepleri' ($V - 123.0) 0.3 @(-32, 0.4, -48, 32, 5.55, 74)

    Kaydet-Denetle
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and $benimBaslik.Trim() -ne '' -and $benimBaslik -like '261125-* Alt Kabuk.SLDPRT' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı (diskteki son kayıt korunur): $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
