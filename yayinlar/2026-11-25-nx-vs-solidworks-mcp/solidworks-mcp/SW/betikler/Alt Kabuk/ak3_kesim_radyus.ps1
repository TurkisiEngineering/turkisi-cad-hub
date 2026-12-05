# Alt Kabuk 3. betik: A9 Dudak Kablo Boşluğu → A10 Tekerlek Cebi → A11 Lens köşe R1 → A12 cep köşe R2 / R1 → A13 Alt Kenar Pahı 0.5
# → SW malzemesi (PET vekil) + özellikler → kaydet.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-alt-kabuk' 20
$benimBaslik = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
    $script:yol = Var-Olan 'Alt Kabuk' 'SLDPRT'; if (-not $script:yol) { throw 'Alt Kabuk dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "belge: $benimBaslik"
    $agac = Unsur-Adlari
    if ($agac -contains 'Kablo Düzlemi') { throw 'A9 zaten var (ak3 yeniden çalıştırılmaz)' }
    if (-not ($agac -contains 'Ayak Cepleri')) { throw 'Ayak Cepleri yok (önce ak2)' }
    $fm = [Sw]::Get($doc, 'FeatureManager')
    $V = [Sw]::Hacim($doc); "  başlangıç hacmi $V"
    $kutuSon = @(-32, 0.4, -48, 32, 5.55, 74)

    # A9 Dudak Kablo Boşluğu: Ön Düzlem + 60 (arka), x ±3, y 2.4 … 4.4; tek yön tümünden +Z (yalnız arka dudak)
    $null = Ofset-Duzlem 'Ön Düzlem' 60 $false 'Kablo Düzlemi' 'KabloZ' 11 60
    Open-SketchOnPlane 'Kablo Düzlemi'
    $r = Dikdortgen @(-3, 2.4, 60) @(3, 2.4, 60) @(3, 4.4, 60) @(-3, 4.4, 60)
    $null = Olcu @($r.L[0]) 'a' @(0, 1.0, 60) 6 'KabloBoslukEn'
    $null = Olcu @($r.L[1]) 'a' @(5, 3.4, 60) 2 'KabloBoslukH'
    if ((Eksen-Tur 'X') -eq 'h') { Iliski @($r.M, 'ORIGIN') 'sgVERTICALPOINTS2D' } else { Iliski @($r.M, 'ORIGIN') 'sgHORIZONTALPOINTS2D' }
    $null = Olcu @($r.L[0], 'ORIGIN') (Eksen-Tur 'Y') @(-6, 1.2, 60) 2.4 'KabloAltY'
    $st = Sk-Status; "  Kablo Boşluğu Taslağı durumu: $st"; if ($st -ne 3) { throw "kablo taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Dudak Kablo Boşluğu Taslağı'
    $f = [Sw]::Cut($doc, 1, 0, $true); Name-Feature $f 'Dudak Kablo Boşluğu'
    $V = Adim-Denetle 'Dudak Kablo Boşluğu' ($V - 14.425) 0.3 $kutuSon
    $arka = [Sw]::SelectPlanarFaceAt($doc, 1, 0, 0, -0.003, -0.003, 0.0034, 0.0712, $false)
    $on = [Sw]::SelectPlanarFaceAt($doc, 1, 0, 0, -0.003, -0.003, 0.0034, -0.0452, $false); Clear-Sel
    "  kesim yan yüzü: arka dudakta $arka, ön dudakta $on"
    if (-not $arka -or $on) { throw 'kablo boşluğu yanlış dudakta' }

    # A10 Tekerlek Cebi: taban üst yüzü (y 2.4), 9 × 9, merkez (0; -17.693), kör 0.6 aşağı
    Open-SketchOnFaceAt 0 1 0 2.4 0 2.4 -17.693
    $r = Dikdortgen @(-4.5, 2.4, -22.193) @(4.5, 2.4, -22.193) @(4.5, 2.4, -13.193) @(-4.5, 2.4, -13.193)
    $null = Olcu @($r.L[0]) 'a' @(0, 2.4, -25) 9 'TekerCepEn'
    $null = Olcu @($r.L[1]) 'a' @(8, 2.4, -17.693) 9 'TekerCepBoy'
    if ((Eksen-Tur 'X') -eq 'h') { Iliski @($r.M, 'ORIGIN') 'sgVERTICALPOINTS2D' } else { Iliski @($r.M, 'ORIGIN') 'sgHORIZONTALPOINTS2D' }
    $null = Olcu @($r.M, 'ORIGIN') (Eksen-Tur 'Z') @(-8, 2.4, -9) 17.693 'TekerCepZ'
    $st = Sk-Status; "  Tekerlek Cebi Taslağı durumu: $st"; if ($st -ne 3) { throw "tekerlek cebi taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Tekerlek Cebi Taslağı'
    $f = [Sw]::Cut($doc, 0, 0.0006, $false); Name-Feature $f 'Tekerlek Cebi'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Tekerlek Cebi', 'TekerCepDerinlik'))"
    $V = Adim-Denetle 'Tekerlek Cebi' ($V - 48.6) 0.3 $kutuSon

    function Dikey-Kenarlar($noktalar, [double]$y0, [double]$y1) {
        Clear-Sel; $n = 0
        foreach ($p in $noktalar) { $n += [Sw]::SelectEdgesInBox($script:doc, ($p[0] - 0.05) / 1000, $y0 / 1000, ($p[1] - 0.05) / 1000, ($p[0] + 0.05) / 1000, $y1 / 1000, ($p[1] + 0.05) / 1000, 1) }
        return $n
    }
    # A11 Lens Penceresi Köşe Radyusları R1 (4 düşey kenar, y 0.4 … 2.4)
    $n = Dikey-Kenarlar @(@(9.55, 0.227), @(-9.55, 0.227), @(9.55, 21.627), @(-9.55, 21.627)) 0.35 2.45
    "  lens kenarı: $n"; if ($n -ne 4) { throw "lens kenarı 4 değil: $n" }
    $f = [Sw]::Fillet($fm, 0.001); Name-Feature $f 'Lens Penceresi Köşe Radyusları R1'
    $V = Adim-Denetle 'Lens Penceresi Köşe Radyusları R1' ($V + 1.717) 0.05 $kutuSon

    # A12 Cep köşe radyusları: ayak cepleri 16 kenar R2 (y 0.4 … 0.65), tekerlek cebi 4 kenar R1 (y 1.8 … 2.4)
    $ay = @(@(14, -43), @(-14, -43), @(14, -37), @(-14, -37), @(15, 59), @(-15, 59), @(15, 65), @(-15, 65),
            @(12.55, 1.927), @(16.55, 1.927), @(12.55, 19.927), @(16.55, 19.927), @(-12.55, 1.927), @(-16.55, 1.927), @(-12.55, 19.927), @(-16.55, 19.927))
    $n = Dikey-Kenarlar $ay 0.35 0.7
    "  ayak cebi kenarı: $n"; if ($n -ne 16) { throw "ayak cebi kenarı 16 değil: $n" }
    $f = [Sw]::Fillet($fm, 0.002); Name-Feature $f 'Ayak Cebi Köşe Radyusları R2'
    $V = Adim-Denetle 'Ayak Cebi Köşe Radyusları R2' ($V + 3.434) 0.05 $kutuSon
    $n = Dikey-Kenarlar @(@(4.5, -22.193), @(-4.5, -22.193), @(4.5, -13.193), @(-4.5, -13.193)) 1.75 2.45
    "  tekerlek cebi kenarı: $n"; if ($n -ne 4) { throw "tekerlek cebi kenarı 4 değil: $n" }
    $f = [Sw]::Fillet($fm, 0.001); Name-Feature $f 'Tekerlek Cebi Köşe Radyusları R1'
    $V = Adim-Denetle 'Tekerlek Cebi Köşe Radyusları R1' ($V + 0.515) 0.05 $kutuSon

    # A13 Alt Kenar Pahı 0.5: alt yüzün (y 0.4, normal -Y) yalnız DIŞ döngüsü
    Clear-Sel; $altYuz = $null
    foreach ($g in @([Sw]::Call($doc, 'GetBodies2', 0, $true))) { foreach ($yz in @([Sw]::Call($g, 'GetFaces'))) {
        $s = [Sw]::Call($yz, 'GetSurface'); if (-not [Sw]::Call($s, 'IsPlane')) { continue }
        $pp = [Sw]::Get($s, 'PlaneParams'); $sn = if ([Sw]::Get($yz, 'FaceInSurfaceSense')) { -1 } else { 1 }
        if ([math]::Abs($pp[1] * $sn + 1) -gt 1e-6) { continue }
        $bx = [Sw]::Call($yz, 'GetBox'); if ([math]::Abs($bx[1] - 0.0004) -gt 1e-7) { continue }
        $altYuz = $yz
    } }
    if (-not $altYuz) { throw 'alt yüz bulunamadı' }
    $dis = $null; foreach ($lp in @([Sw]::Call($altYuz, 'GetLoops'))) { if ([Sw]::Call($lp, 'IsOuter')) { $dis = $lp } }
    $kenarlar = @([Sw]::Call($dis, 'GetEdges')); "  alt yüz dış döngüsü: $($kenarlar.Count) kenar"
    if ($kenarlar.Count -ne 6) { throw "dış döngü 6 kenar değil: $($kenarlar.Count)" }
    Clear-Sel; foreach ($e in $kenarlar) { [Sw]::Sel($e, $true) }
    $f = [Sw]::Chamfer($doc, 0.0005); Name-Feature $f 'Alt Kenar Pahı 0.5'
    $V = Adim-Denetle 'Alt Kenar Pahı 0.5' ($V - 40.686) 0.5 $kutuSon

    # Malzeme (PLA kütüphanede yok → PET vekil) + özellikler
    [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'PET')
    $mi = [Sw]::Get($doc, 'MaterialIdName'); "  malzeme: $mi"; if ($mi -notmatch '\|PET\|') { throw "PET atanamadı: $mi" }
    $k = [Yuzey]::KesinKutu($doc, 0)
    $fmt = { param([double]$v) $r = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($r - [math]::Round($r)) -lt 1e-9) { '{0:0}' -f $r } else { ($r.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture)).Replace('.', ',') } }
    $boyut = '{0}x{1}x{2}' -f (& $fmt (($k[3] - $k[0]) * 1000)), (& $fmt (($k[4] - $k[1]) * 1000)), (& $fmt (($k[5] - $k[2]) * 1000))
    "  Boyut: $boyut (kesin kutu $([Yuzey]::KutuMetni($k)))"
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'PLA'), @('Adet', '1'), @('Boyut', $boyut), @('Revizyon', '0'))) { "  özellik $($kv[0]) = $($kv[1]): $([Sw]::SetProp($cpm, $kv[0], $kv[1]))" }
    $konf = [Sw]::Call($doc, 'GetActiveConfiguration'); $kcpm = [Sw]::Get($konf, 'CustomPropertyManager')
    $kn = @([Sw]::Call($kcpm, 'GetNames'))
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if ($kn -contains $ad) { "  konf. düzeyi $ad silindi: $([Sw]::Call($kcpm, 'Delete2', $ad))" } }
    "  konf. Tanım: $([Sw]::Call($kcpm, 'Add3', 'Tanım', 30, 'Fare alt kabuğu (taban plakası, dudak, kart direkleri)', 2))"
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    Kaydet-Denetle
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and $benimBaslik.Trim() -ne '' -and $benimBaslik -like '261125-* Alt Kabuk.SLDPRT' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı (diskteki son kayıt korunur): $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
