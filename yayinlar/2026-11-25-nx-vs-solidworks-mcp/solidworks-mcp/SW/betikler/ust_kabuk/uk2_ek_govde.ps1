# Üst Kabuk 2. betik (şartname §2): U3 Kule Düzlemi → U4 Arka Insert Kuleleri → U4b/U4c Ön Insert Kuleleri → U5 Askı → U6 DPI Kılavuz Tüpü
# → U7 Yan Pim Kulakları (3) → U8 Menteşe Kulakları (sağ, 2) → kaydet.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 6
$benimBaslik = $null; $eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $benimBaslik = UK-Ac; $doc = $script:doc; "belge: $benimBaslik"
    if ((Unsur-Adlari) -contains 'Kule Düzlemi') { throw 'Kule Düzlemi zaten var (uk2 yeniden çalıştırılmaz)' }
    $V = [Sw]::Hacim($doc); "  başlangıç hacmi $(F '{0:0.000}' $V)"

    # Kule konturu: Ø6 yay (uzun) + ağ (3 çizgi) + merkezden dış kenar ortasına yatay yapı çizgisi. sgn: ağın yönü (+1 sağa).
    function Kule-Kontur([double]$hx, [double]$hz, [double]$agX, [double]$y) {
        $sgn = [math]::Sign($agX - $hx); $xi = $hx + $sgn * [math]::Sqrt(5)
        $pU = @($xi, $y, ($hz + 2)); $pA = @($xi, $y, ($hz - 2))
        DB $true
        $yay = Sk-Yay $pU $pA @(($hx - $sgn * 3), $y, $hz)
        $l1 = Sk-Cizgi $pA @($agX, $y, ($hz - 2)); $l2 = Sk-Cizgi @($agX, $y, ($hz - 2)) @($agX, $y, ($hz + 2)); $l3 = Sk-Cizgi @($agX, $y, ($hz + 2)) $pU
        $ym = Sk-Cizgi @($hx, $y, $hz) @($agX, $y, $hz)
        DB $false
        Yapi $ym
        Bagla $yay $l1; Bagla $l1 $l2; Bagla $l2 $l3; Bagla $l3 $yay
        HV $l1; HV $l2; HV $l3; HV $ym
        Cakistir (BasN $ym) (MerkezN $yay)
        Iliski @((SonN $ym), $l2) 'sgATMIDDLE'
        return @{ Yay = $yay; Dis = $l2; Ym = $ym; L1 = $l1; L3 = $l3 }
    }
    # İki kule (sağ/sol) tek taslakta: merkezler Sağ Düzlem izine (orijinden geçen düşey yapı çizgisi) göre simetrik.
    function Kule-Cifti([double]$hz, [double]$agX, [double]$y, [string]$zAd, [string]$boyAd) {
        $R = Kule-Kontur 22.86 $hz $agX $y
        $L = Kule-Kontur -22.86 $hz (-$agX) $y
        # merkezler arası yapı çizgisi (yatay) + orijinden onun ortasına düşey yapı çizgisi = Sağ Düzlem'e göre simetri
        DB $true; $cc = Sk-Cizgi @(-22.86, $y, $hz) @(22.86, $y, $hz); $eks = Sk-Cizgi @(0, $y, 0) @(0, $y, $hz); DB $false; Yapi $cc; Yapi $eks
        Cakistir (BasN $cc) (MerkezN $L.Yay); Cakistir (SonN $cc) (MerkezN $R.Yay); HV $cc
        Iliski @((BasN $eks), 'ORIGIN') 'sgCOINCIDENT'; HV $eks
        Iliski @((SonN $eks), $cc) 'sgATMIDDLE'
        Iliski @($R.Yay, $L.Yay) 'sgSAMELENGTH'
        Iliski @($R.Dis, $L.Dis) 'sgSAMELENGTH'
        Iliski @($R.Ym, $L.Ym) 'sgSAMELENGTH'
        "    ilişkiler sonrası durum: $(Sk-Status)"
        $null = Olcu @($R.Yay) 'a' @(27, $y, ($hz + [math]::Sign($hz) * 5)) 3.0 'KuleR'
        $null = Olcu @($cc) 'a' @(0, $y, ($hz + [math]::Sign($hz) * 6)) 45.72 'KuleAraX'
        $null = Olcu @($eks) 'a' @(-4, $y, ($hz / 2)) ([math]::Abs($hz)) $zAd
        $null = Olcu @($R.Dis) 'a' @(($agX + 2), $y, $hz) 4.0 'AgEn'
        $null = Olcu @($R.Ym) 'a' @((($agX + 22.86) / 2), $y, ($hz - [math]::Sign($hz) * 4)) ($agX - 22.86) $boyAd
        return @{ R = $R; L = $L }
    }

    # U3 Kule Düzlemi: Üst Düzlem + 7.445 (KartUstY)
    $null = Ofset-Duzlem 'Üst Düzlem' 7.445 $false 'Kule Düzlemi' 'KuleY' 10 7.445

    # U4 Arka Insert Kuleleri: kör 5.3 yukarı (y 7.445 → 12.745)
    Open-SketchOnPlane 'Kule Düzlemi'
    $null = Kule-Cifti 28.829 30.81 7.445 'KuleArkaZ' 'AgBoy'
    $st = Sk-Status; "  Arka Insert Kuleleri Taslağı durumu: $st"; if ($st -ne 3) { throw "arka kule taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Arka Insert Kuleleri Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.0053, $false, 0.0); Name-Feature $f 'Arka Insert Kuleleri'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Arka Insert Kuleleri', 'KuleBoy'))"
    $V = Adim 'Arka Insert Kuleleri' $V $BEK.U4 0.06 2 $KUTU39

    # U4b Ön Insert Kuleleri – Alt Bölüm: kör 5.3 yukarı
    Open-SketchOnPlane 'Kule Düzlemi'
    $null = Kule-Cifti -28.829 29.30 7.445 'KuleOnZ' 'AgBoy'
    $st = Sk-Status; "  Ön Insert Kuleleri – Alt Bölüm Taslağı durumu: $st"; if ($st -ne 3) { throw "ön kule taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Ön Insert Kuleleri – Alt Bölüm Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.0053, $false, 0.0); Name-Feature $f 'Ön Insert Kuleleri – Alt Bölüm'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Ön Insert Kuleleri – Alt Bölüm', 'KuleAltBoy'))"
    $V = Adim 'Ön Insert Kuleleri – Alt Bölüm' $V $BEK.U4b 0.06 2 $KUTU39

    # U4c Ön Insert Kuleleri – Üst Bölüm: alt bölümün üst yüzünde (y 12.745) 2 × Ø6, alt bölüm yaylarıyla eş merkezli ve eş yarıçaplı; kör 4.155 (→ y 16.9)
    $sgO = Taslak-Segmentleri 'Ön Insert Kuleleri – Alt Bölüm Taslağı'
    $adYR = Yay-Adi $sgO 22.86 -28.829; $adYL = Yay-Adi $sgO -22.86 -28.829
    Open-SketchOnFaceAt 0 1 0 12.745 22.86 12.745 -28.829
    DB $true; $dR = Sk-Daire 22.86 12.745 -28.829 6.0; $dL = Sk-Daire -22.86 12.745 -28.829 6.0; DB $false
    Dis-Iliski $dR "$adYR@Ön Insert Kuleleri – Alt Bölüm Taslağı" 'sgCORADIAL'
    Dis-Iliski $dL "$adYL@Ön Insert Kuleleri – Alt Bölüm Taslağı" 'sgCORADIAL'
    $st = Sk-Status; "  Ön Insert Kuleleri – Üst Bölüm Taslağı durumu: $st"; if ($st -ne 3) { throw "ön kule üst taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Ön Insert Kuleleri – Üst Bölüm Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.004155, $false, 0.0); Name-Feature $f 'Ön Insert Kuleleri – Üst Bölüm'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Ön Insert Kuleleri – Üst Bölüm', 'KuleUstBoy'))"
    $V = Adim 'Ön Insert Kuleleri – Üst Bölüm' $V $BEK.U4c 0.01 0.5 $KUTU39

    # U5 Askı Düzlemi (Sağ Düzlem + 4.6) + Askı: z −21.193 … −14.193, y 10.6 … 40.0; kör 2.0 (+X). Üstü U14'te kırpılır.
    $null = Ofset-Duzlem 'Sağ Düzlem' 4.6 $false 'Askı Düzlemi' 'AskiX' 9 4.6
    Open-SketchOnPlane 'Askı Düzlemi'
    $x = 4.6
    $r = Dikdortgen @($x, 10.6, -21.193) @($x, 10.6, -14.193) @($x, 40, -14.193) @($x, 40, -21.193)
    $null = Olcu @($r.L[0]) 'a' @($x, 9, -17.7) 7.0 'AskiEn'
    $null = Olcu @((BasN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 5, -24) 10.6 'AskiAltY'
    $null = Olcu @((BasN $r.L[2]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 30, -10) 40.0 'AskiUstY'
    $null = Olcu @((SonN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 6, -7) 14.193 'AskiArkaZ'
    $st = Sk-Status; "  Askı Taslağı durumu: $st"; if ($st -ne 3) { throw "askı taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Askı Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.002, $false, 0.0); Name-Feature $f 'Askı'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Askı', 'AskiKalinlik'))"
    $V = Adim 'Askı' $V $BEK.U5 0.04 3 $KUTU40
    $k = [Yuzey]::KesinKutu($doc, 0); if ($k[3] * 1000 -lt 31.9) { throw 'kutu bozuldu' }

    # U6 DPI Tüp Düzlemi (Üst Düzlem + 14.645) + DPI Kılavuz Tüpü: Ø6.4, merkez (0.67, −2.413); kör 25.355 yukarı (→ y 40). Üstü U14'te kırpılır.
    $null = Ofset-Duzlem 'Üst Düzlem' 14.645 $false 'DPI Tüp Düzlemi' 'TupAltY' 10 14.645
    Open-SketchOnPlane 'DPI Tüp Düzlemi'
    DB $true; $d = Sk-Daire 0.67 14.645 -2.413 6.4; DB $false
    $null = Olcu @($d) 'a' @(6, 14.645, -8) 6.4 'TupCap'
    $null = Olcu @((MerkezN $d), 'ORIGIN') (Eksen-Tur 'X') @(0.3, 14.645, 6) 0.67 'DpiX'
    $null = Olcu @((MerkezN $d), 'ORIGIN') (Eksen-Tur 'Z') @(-6, 14.645, -1) 2.413 'DpiZ'
    $st = Sk-Status; "  DPI Kılavuz Tüpü Taslağı durumu: $st"; if ($st -ne 3) { throw "DPI tüp taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'DPI Kılavuz Tüpü Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, 0.025355, $false, 0.0); Name-Feature $f 'DPI Kılavuz Tüpü'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@DPI Kılavuz Tüpü', 'TupBoy'))"
    $V = Adim 'DPI Kılavuz Tüpü' $V $BEK.U6 0.04 3 $KUTU40

    # U7 Yan Pim Kulağı Ön / Orta / Arka: Yan Pim Düzlemi (Sağ Düzlem − 24.0), dikdörtgen (z, y 11.5 … 16.5), kör −X
    $null = Ofset-Duzlem 'Sağ Düzlem' 24.0 $true 'Yan Pim Düzlemi' 'YanPimX' 9 -24.0
    $kulak = @(@('Ön', -4.593, -2.193, 5.99, 'U7_on'), @('Orta', 7.907, 15.587, 6.31, 'U7_orta'), @('Arka', 25.687, 28.087, 6.78, 'U7_arka'))
    foreach ($k in $kulak) {
        $ad = "Yan Pim Kulağı $($k[0])"; $x = -24.0
        Open-SketchOnPlane 'Yan Pim Düzlemi'
        $r = Dikdortgen @($x, 11.5, $k[1]) @($x, 11.5, $k[2]) @($x, 16.5, $k[2]) @($x, 16.5, $k[1])
        $null = Olcu @($r.L[0]) 'a' @($x, 10, (($k[1] + $k[2]) / 2)) ($k[2] - $k[1]) 'KulakBoy'
        $null = Olcu @($r.L[1]) 'a' @($x, 14, ($k[2] + 2)) 5.0 'KulakH'
        $null = Olcu @((BasN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 6, ($k[1] - 3)) 11.5 'KulakAltY'
        $null = Olcu @((BasN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 8, ($k[1] / 2)) ([math]::Abs($k[1])) 'KulakOnZ'
        $st = Sk-Status; "  $ad Taslağı durumu: $st"; if ($st -ne 3) { throw "$ad taslağı tam tanımlı değil ($st)" }
        Close-Sketch "$ad Taslağı"
        $f = [Sw]::ExtrudeEx($doc, 0, ($k[3] / 1000), $true, 0.0); Name-Feature $f $ad
        "  ölçü: $([Sw]::RenameDim($doc, "D1@$ad", 'KulakDerinlik'))"
        $fb = $null; foreach ($yz in @([Sw]::Call($f, 'GetFaces'))) { $bx = [Sw]::Call($yz, 'GetBox'); if ($null -eq $fb -or $bx[0] -lt $fb) { $fb = $bx[0] } }
        "    unsur yüzleri en küçük x: $(F '{0:0.###}' ($fb * 1000))"; if ($fb * 1000 -gt -25) { throw "$ad yanlış yönde (+X)" }
        $V = Adim $ad $V $BEK.($k[4]) 0.08 1 $KUTU40
    }

    # U8 Menteşe Kulakları (sağ) [SAPMA 1]: L profil (z, y), kör 2.0 (+X); kulak 1 x 9.0, kulak 2 x 19.5
    $mk = @(@(1, 9.0, 37.75, 'U8_1'), @(2, 19.5, 37.1, 'U8_2'))
    foreach ($m in $mk) {
        $pd = "Menteşe Kulağı $($m[0]) Düzlemi"; $ad = "Menteşe Kulağı $($m[0])"; $x = $m[1]; $ust = $m[2]
        $null = Ofset-Duzlem 'Sağ Düzlem' $x $false $pd 'KulakX' 9 $x
        Open-SketchOnPlane $pd
        $P = @(@($x, 31, 16), @($x, 31, 24), @($x, $ust, 24), @($x, $ust, 20.55), @($x, 34.8, 20.55), @($x, 34.8, 16))
        DB $true; $L = @(); for ($i = 0; $i -lt 6; $i++) { $L += (Sk-Cizgi $P[$i] $P[($i + 1) % 6]) }; DB $false
        for ($i = 0; $i -lt 6; $i++) { Bagla $L[$i] $L[($i + 1) % 6]; HV $L[$i] }
        $null = Olcu @((BasN $L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 27, 8) 16.0 'KulakOnZ'
        $null = Olcu @((SonN $L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 28, 12) 24.0 'KulakArkaZ'
        $null = Olcu @((SonN $L[2]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 40, 10) 20.55 'KulakKirikZ'
        $null = Olcu @((BasN $L[0]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 20, 14) 31.0 'KulakAltY'
        $null = Olcu @((SonN $L[4]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 24, 13) 34.8 'KulakOnUstY'
        $null = Olcu @((SonN $L[1]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 26, 27) $ust 'KulakUstY'
        $st = Sk-Status; "  $ad Taslağı durumu: $st"; if ($st -ne 3) { throw "$ad taslağı tam tanımlı değil ($st)" }
        Close-Sketch "$ad Taslağı"
        $f = [Sw]::ExtrudeEx($doc, 0, 0.002, $false, 0.0); Name-Feature $f $ad
        "  ölçü: $([Sw]::RenameDim($doc, "D1@$ad", 'KulakKalinlik'))"
        $fb = $null; foreach ($yz in @([Sw]::Call($f, 'GetFaces'))) { $bx = [Sw]::Call($yz, 'GetBox'); if ($null -eq $fb -or $bx[3] -gt $fb) { $fb = $bx[3] } }
        "    unsur yüzleri en büyük x: $(F '{0:0.###}' ($fb * 1000))"; if ([math]::Abs($fb * 1000 - ($x + 2)) -gt 0.01) { throw "$ad yanlış yönde" }
        $V = Adim $ad $V $BEK.($m[3]) 0.08 1 $KUTU40
    }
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
