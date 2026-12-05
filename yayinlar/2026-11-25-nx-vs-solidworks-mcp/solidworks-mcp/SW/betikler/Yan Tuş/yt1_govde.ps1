# Yan Tuş 1. betik (şartname §6, SW5 ileri tuş konumu, z_merkez 5.207): Y1 Kol Düzlemi → Y2 Göbek ve Bağlantı → Y3 Ped → Y4 Kol
# → Y5 Kol Nubu → Y6 Kol Durdurucu → Y7 Ø2 Pim Deliği (Delik Sihirbazı) → Y8 Ped Kenar Radyusları R0.8 → kod al + kaydet.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-yan-tus' 20
$benimBaslik = $null; $kaydedildi = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Yan Tuş\yardim.ps1'
    $var = Var-Olan 'Yan Tuş' 'SLDPRT'
    if ($var) { throw "Yan Tuş zaten var: $var (yt1 yeniden çalıştırılmaz)" }
    $once = Acik-Belgeler
    "açık belgeler: $($once -join ' | ')"
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); if (-not $doc) { throw 'yeni parça açılamadı' }
    $script:doc = $doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "yeni belge: $benimBaslik"
    if ($once -contains $benimBaslik) { throw "başlık çakışması: $benimBaslik" }
    $fm = [Sw]::Get($doc, 'FeatureManager')
    $V = 0.0

    # Y1 Kol Düzlemi: Ön Düzlem − 1.793 (göbek ön yüzü = z_merkez − 7)
    $null = Ofset-Duzlem 'Ön Düzlem' 1.793 $true 'Kol Düzlemi' 'GobekBasZ' 11 -1.793

    # Y2 Göbek ve Bağlantı: R2 göbek (pim ekseni (−26; 14)) ∪ bağlantı x −27.9 … −25.0, y 14 … 18.25 (tek kapalı kontur)
    Open-SketchOnPlane 'Kol Düzlemi'
    $zz = -1.793
    $ya = [math]::Sqrt(4 - 1.9 * 1.9); $yb = [math]::Sqrt(3)
    DB $true
    $yay = Sk-Yay @(-27.9, (14 + $ya), $zz) @(-25.0, (14 + $yb), $zz) @(-26, 12, $zz)
    $sag = Sk-Cizgi @(-25.0, (14 + $yb), $zz) @(-25.0, 18.25, $zz)
    $ust = Sk-Cizgi @(-25.0, 18.25, $zz) @(-27.9, 18.25, $zz)
    $sol = Sk-Cizgi @(-27.9, 18.25, $zz) @(-27.9, (14 + $ya), $zz)
    DB $false
    Bagla $yay $sag; Bagla $sag $ust; Bagla $ust $sol; Bagla $sol $yay
    HV $sag; HV $ust; HV $sol
    $mz = MerkezN $yay
    $null = Olcu @($yay) 'a' @(-23, 11, $zz) 2.0 'GobekR'
    $null = Olcu @($mz, 'ORIGIN') 'h' @(-13, 9, $zz) 26 'PimX'
    $null = Olcu @($mz, 'ORIGIN') 'v' @(-10, 7, $zz) 14 'PimY'
    $null = Olcu @($mz, $sag) 'h' @(-25.5, 20, $zz) 1.0 'BagSagX'
    $null = Olcu @($mz, $sol) 'h' @(-27, 21, $zz) 1.9 'BagSolX'
    $null = Olcu @($mz, $ust) 'v' @(-23, 16, $zz) 4.25 'BagUstY'
    $st = Sk-Status; "  Göbek ve Bağlantı Taslağı durumu: $st"; if ($st -ne 3) { throw "göbek taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Göbek ve Bağlantı Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.0093, $false, 0.0); Name-Feature $f 'Göbek ve Bağlantı'
    $k = [Yuzey]::KesinKutu($doc, 0); "  göbek z: {0:0.###} … {1:0.###}" -f ($k[2]*1000), ($k[5]*1000)
    if ($k[5] * 1000 -lt 0) { throw 'göbek ekstrüzyonu −Z yönünde (beklenen +Z)' }
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Göbek ve Bağlantı', 'GobekBoy'))"
    $V = Adim-Denetle 'Göbek ve Bağlantı' 184.869 0.05 @(-28, 12, -1.793, -24, 18.25, 7.507)

    # Y3 Ped Düzlemi + Ped: Ön Düzlem − 5.793; x −32.39 … −26.0, y 18.25 … 23.75; kör 14 (+Z)
    $null = Ofset-Duzlem 'Ön Düzlem' 5.793 $true 'Ped Düzlemi' 'PedBasZ' 11 -5.793
    Open-SketchOnPlane 'Ped Düzlemi'
    $zz = -5.793
    $r = Dikdortgen @(-32.39, 18.25, $zz) @(-26.0, 18.25, $zz) @(-26.0, 23.75, $zz) @(-32.39, 23.75, $zz)
    $null = Olcu @($r.L[0]) 'a' @(-29.2, 16.5, $zz) 6.39 'PedEn'
    $null = Olcu @($r.L[1]) 'a' @(-24, 21, $zz) 5.5 'PedBoy'
    $kp = SonN $r.L[0]
    $null = Olcu @($kp, 'ORIGIN') 'h' @(-13, 26, $zz) 26.0 'PedSagX'
    $null = Olcu @($kp, 'ORIGIN') 'v' @(-8, 10, $zz) 18.25 'PedAltY'
    $st = Sk-Status; "  Ped Taslağı durumu: $st"; if ($st -ne 3) { throw "ped taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Ped Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.014, $false, 0.0); Name-Feature $f 'Ped'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Ped', 'PedUzunluk'))"
    $V = Adim-Denetle 'Ped' ($V + 492.03) 0.05 @(-32.39, 12, -5.793, -24, 23.75, 8.207)

    # Y4 Kol Kolu Düzlemi + Kol: Ön Düzlem + 3.207; x −26.0 … −17.13, y 14.145 … 16.145; kör 4 (+Z)
    $null = Ofset-Duzlem 'Ön Düzlem' 3.207 $false 'Kol Kolu Düzlemi' 'KolBasZ' 11 3.207
    Open-SketchOnPlane 'Kol Kolu Düzlemi'
    $zz = 3.207
    $r = Dikdortgen @(-26.0, 14.145, $zz) @(-17.13, 14.145, $zz) @(-17.13, 16.145, $zz) @(-26.0, 16.145, $zz)
    $null = Olcu @($r.L[2]) 'a' @(-21.5, 18, $zz) 8.87 'KolBoy'
    $null = Olcu @($r.L[1]) 'a' @(-15, 15.1, $zz) 2.0 'KolKalinlik'
    $kp = BasN $r.L[0]
    $null = Olcu @($kp, 'ORIGIN') 'h' @(-13, 12, $zz) 26.0 'KolSolX'
    $null = Olcu @($kp, 'ORIGIN') 'v' @(-6, 7, $zz) 14.145 'KolAltY'
    $st = Sk-Status; "  Kol Taslağı durumu: $st"; if ($st -ne 3) { throw "kol taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Kol Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.004, $false, 0.0); Name-Feature $f 'Kol'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Kol', 'KolEn'))"
    $V = Adim-Denetle 'Kol' ($V + 58.6255) 0.05 @(-32.39, 12, -5.793, -17.13, 23.75, 8.207)

    # Y5 Kol Alt Düzlemi (Üst Düzlem + 14.145) + Kol Nubu: Ø2.5, (−18.38; 5.207), kör 0.5 aşağı (uç y 13.645)
    $null = Ofset-Duzlem 'Üst Düzlem' 14.145 $false 'Kol Alt Düzlemi' 'KolAltDuzlemY' 10 14.145
    Open-SketchOnPlane 'Kol Alt Düzlemi'
    $yy = 14.145
    DB $true; $nb = Sk-Daire -18.38 $yy 5.207 2.5; DB $false
    $null = Olcu @($nb) 'a' @(-15, $yy, 9) 2.5 'NubCap'
    $null = Olcu @((MerkezN $nb), 'ORIGIN') (Eksen-Tur 'X') @(-9, $yy, 12) 18.38 'NubX'
    $null = Olcu @((MerkezN $nb), 'ORIGIN') (Eksen-Tur 'Z') @(-4, $yy, 2) 5.207 'NubZ'
    $st = Sk-Status; "  Kol Nubu Taslağı durumu: $st"; if ($st -ne 3) { throw "nub taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Kol Nubu Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.0005, $true, 0.0); Name-Feature $f 'Kol Nubu'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Kol Nubu', 'NubBoy'))"
    $k = [Yuzey]::KesinKutu($doc, 0); "  y alt: {0:0.###}" -f ($k[1]*1000)
    $V = Adim-Denetle 'Kol Nubu' ($V + 2.4544) 0.02 @(-32.39, 12, -5.793, -17.13, 23.75, 8.207)

    # Y6 Kol Durdurucu: aynı düzlem, x −22.0 … −20.5, z 3.207 … 7.207, kör 1.05 aşağı (alt y 13.095)
    Open-SketchOnPlane 'Kol Alt Düzlemi'
    $r = Dikdortgen @(-22.0, $yy, 3.207) @(-20.5, $yy, 3.207) @(-20.5, $yy, 7.207) @(-22.0, $yy, 7.207)
    $null = Olcu @($r.L[0]) 'a' @(-21.25, $yy, 1.5) 1.5 'DurEn'
    $null = Olcu @($r.L[3]) 'a' @(-24, $yy, 5.2) 4.0 'DurBoy'
    $kp = BasN $r.L[0]
    $null = Olcu @($kp, 'ORIGIN') (Eksen-Tur 'X') @(-11, $yy, -3) 22.0 'DurX'
    $null = Olcu @($kp, 'ORIGIN') (Eksen-Tur 'Z') @(-2, $yy, 1.6) 3.207 'DurZ'
    $st = Sk-Status; "  Kol Durdurucu Taslağı durumu: $st"; if ($st -ne 3) { throw "durdurucu taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Kol Durdurucu Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.00105, $true, 0.0); Name-Feature $f 'Kol Durdurucu'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Kol Durdurucu', 'DurYukseklik'))"
    $V = Adim-Denetle 'Kol Durdurucu' ($V + 6.3) 0.02 @(-32.39, 12, -5.793, -17.13, 23.75, 8.207)
    $kd = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -0.013095, -0.02125, 0.013095, 0.005207, $false); Clear-Sel
    $kn = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -0.013645, -0.01838, 0.013645, 0.005207, $false); Clear-Sel
    "  alt yüzler: durdurucu y 13.095 $kd, nub ucu y 13.645 $kn"
    if (-not $kd -or -not $kn) { throw 'nub/durdurucu yanlış yönde' }

    # Y7 Ø2 Pim Deliği: göbeğin z = −1.793 yüzü (normal −Z), (−26; 14), tümünden (göbek boyu 9.3 = boydan boya)
    Clear-Sel
    if (-not [Sw]::SelectPlanarFaceAt($doc, 0, 0, -1, 0.001793, -0.026, 0.014, -0.001793, $false)) { throw 'göbek ön yüzü seçilemedi' }
    [Delik]::UseSelection = $true
    try { $h = [Delik]::Clearance2($doc, -0.026, 0.014, -0.001793, 'Ø2.0', 0.002, 1, 0) } finally { [Delik]::UseSelection = $false }
    "  Clearance2Uyari: '$([Delik]::Clearance2Uyari)'"
    "  Name2: $([Delik]::Name2($h, 'Ø2 Pim Deliği'))"
    $skf = [Delik]::PositionSketch($h); if (-not $skf) { throw 'konum taslağı yok' }
    Clear-Sel; [void][Sw]::Call($skf, 'Select2', $false, 0); [void][Sw]::Call($doc, 'EditSketch')
    $script:sk = [Sw]::Call($doc, 'GetActiveSketch2'); if (-not $script:sk) { throw 'konum taslağı açılamadı' }
    $pts = @([Sw]::Call($script:sk, 'GetSketchPoints2')); if ($pts.Count -ne 1) { throw "konum noktası 1 değil: $($pts.Count)" }
    $null = Olcu @($pts[0], 'ORIGIN') (Eksen-Tur 'X') @(-13, 10, -1.793) 26 'PimDelikX'
    $null = Olcu @($pts[0], 'ORIGIN') (Eksen-Tur 'Y') @(-8, 7, -1.793) 14 'PimDelikY'
    $st = Sk-Status
    [void][Sw]::Call($doc, 'InsertSketch2', $true); [void][Sw]::Call($doc, 'ForceRebuild3', $false); $script:sk = $null
    "  konum taslağı durumu: $st"; if ($st -ne 3) { throw "pim deliği konum taslağı tam tanımlı değil ($st)" }
    "  Tanim2: $([Delik]::Tanim2($h))"
    $V = Adim-Denetle 'Ø2 Pim Deliği' ($V - 29.2168) 0.02 @(-32.39, 12, -5.793, -17.13, 23.75, 8.207)
    "  delik kenarları: ön $([bool][Sw]::FindCircularEdge($doc, -0.026, 0.014, -0.001793, 0.001)), arka $([bool][Sw]::FindCircularEdge($doc, -0.026, 0.014, 0.007507, 0.001))"

    # Y8 Ped Kenar Radyusları R0.8: ped dış yüzünün (x = −32.39) 4 kenarı
    Clear-Sel
    $n = [Sw]::SelectEdgesInBox($doc, -0.03244, 0.0182, -0.00585, -0.03234, 0.0238, 0.00826, 1)
    "  ped dış yüz kenarı: $n"; if ($n -ne 4) { throw "ped kenarı 4 değil: $n" }
    $f = [Sw]::Fillet($fm, 0.0008); Name-Feature $f 'Ped Kenar Radyusları R0.8'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Ped Kenar Radyusları R0.8', 'PedKenarR'))"
    $V = Adim-Denetle 'Ped Kenar Radyusları R0.8' ($V - 5.1601) 0.05 @(-32.39, 12, -5.793, -17.13, 23.75, 8.207)

    # Kod + kayıt
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod Yan Tuş.SLDPRT"
    if (Test-Path -LiteralPath $script:yol) { throw "dosya zaten var: $($script:yol)" }
    "  kod: $kod"
    Kaydet-Denetle
    $kaydedildi = $true
    $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "  belge: $benimBaslik"
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and -not $kaydedildi -and $benimBaslik.Trim() -ne '' -and $benimBaslik -like 'Parça*') { try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmemiş belge kapatıldı: $benimBaslik" } catch { } }
    throw
} finally { Birak-Kilit }
