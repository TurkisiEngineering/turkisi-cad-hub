# Üst Kabuk 4. betik (şartname §2): U12 Kule Çentikleri → U13 DPI Kılavuz Deliği → U14 Siluet Tekrar Kesimi → U15 Askı Oluğu
# → U16 Yan Tuş Pencereleri → U17 Kablo Çıkışı → kaydet. Ortam değişkeni UK_TANI=1: her unsurdan sonra kopya kayıt denemesi, asıl kayıt yok.
# Ders (2026-11-26): betik düzeyinde $yOL gibi bir ad $script:yol'un ÜZERİNE yazar (PowerShell değişken adları büyük/küçük harf duyarsız) → SaveAs3 256.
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
    if ($agac -contains 'Kule Çentikleri') { throw 'Kule Çentikleri zaten var (uk4 yeniden çalıştırılmaz)' }
    if ($agac -notcontains 'Yan Pim Delikleri Ø1.8') { throw 'uk3 tamamlanmamış' }
    $V = [Sw]::Hacim($doc); "  başlangıç hacmi $(F '{0:0.000}' $V)"
    $tani = [bool]$env:UK_TANI
    function KopyaDene([string]$ne) { if (-not $tani) { return }; $tmp = Join-Path $env:TEMP ("ukk_" + [guid]::NewGuid().ToString('N') + '.SLDPRT'); $r = [Sw]::Call($doc, 'SaveAs3', $tmp, 0, 3); Write-Host "    KOPYA [$ne]: SaveAs3 $r, $(if (Test-Path $tmp) { (Get-Item $tmp).Length } else { 0 }) bayt"; Remove-Item $tmp -ErrorAction SilentlyContinue }
    KopyaDene 'başlangıç'
    function YayOrtaUW([double]$cu, [double]$cw, [double]$r, [double]$au, [double]$aw, [double]$bu, [double]$bw) {
        $ta = [math]::Atan2($aw - $cw, $au - $cu); $tb = [math]::Atan2($bw - $cw, $bu - $cu); $d = $tb - $ta
        while ($d -gt [math]::PI) { $d -= 2 * [math]::PI }; while ($d -lt -[math]::PI) { $d += 2 * [math]::PI }
        $t = $ta + $d / 2; return @(($cu + $r * [math]::Cos($t)), ($cw + $r * [math]::Sin($t)))
    }
    # Açı ölçüsü (iki çizgi): ilk değer hedefin 10° yakınında olmalı (yanlış çeyrek denetimi; kardeş proje dersi 1)
    function Aci($l1, $l2, $yazi, [double]$derece, [string]$ad) {
        $tog = [Sw]::Call($app, 'GetUserPreferenceToggle', 10); [void][Sw]::Call($app, 'SetUserPreferenceToggle', 10, $false)
        Sel-Items @($l1, $l2); $dd = [Sw]::Call($doc, 'AddDimension2', ($yazi[0] / 1000), ($yazi[1] / 1000), ($yazi[2] / 1000))
        [void][Sw]::Call($app, 'SetUserPreferenceToggle', 10, $tog); Clear-Sel
        if ($null -eq $dd) { throw "açı ölçüsü eklenemedi ($ad)" }
        $dim = [Sw]::Call($dd, 'GetDimension2', 0); $ilk = [double][Sw]::Get($dim, 'SystemValue') * 180 / [math]::PI
        if ([math]::Abs($ilk - $derece) -gt 10) { throw "açı ölçüsü yanlış çeyrekte ($ad ilk $ilk°)" }
        $r = [Sw]::Call($dim, 'SetSystemValue3', ($derece * [math]::PI / 180), 1, $null); [Sw]::Set($dim, 'Name', $ad)
        if ($r -ne 0) { throw "açı değeri yazılamadı ($ad, $r)" }
        Write-Host "    ölçü $([Sw]::Get($dim, 'FullName')) = $derece° (ilk $(F '{0:0.###}' $ilk)°)"
    }

    # U12 Kule Çentikleri: Kule Düzlemi, 4 kapalı kontur (dikdörtgen ∩ kule dairesi; yaylar kule yaylarıyla eş yarıçaplı), kör 5.3 yukarı
    $sgA = Taslak-Segmentleri 'Arka Insert Kuleleri Taslağı'; $sgO = Taslak-Segmentleri 'Ön Insert Kuleleri – Alt Bölüm Taslağı'
    $kyOnSol = Yay-Adi $sgO -22.86 -28.829; $kyOnSag = Yay-Adi $sgO 22.86 -28.829; $kyArkaSol = Yay-Adi $sgA -22.86 28.829
    Open-SketchOnPlane 'Kule Düzlemi'
    $y = 7.445
    function Daire-Kes([double]$hx, [double]$hz, [string]$eks, [double]$deger, [double]$isaret) {
        # kule dairesi ile x = deger (eks 'x') ya da z = deger (eks 'z') doğrusunun kesişimi; isaret: diğer koordinatın yönü
        if ($eks -eq 'x') { return @($deger, $y, ($hz + $isaret * [math]::Sqrt(9 - ($deger - $hx) * ($deger - $hx)))) }
        return @(($hx + $isaret * [math]::Sqrt(9 - ($deger - $hz) * ($deger - $hz))), $y, $deger)
    }
    $kont = @()
    # 1-2: ön kuleler (SW1 / SW2): x ≥ −22.15 (sol) / x ≤ 22.15 (sağ), z ≥ −26.793
    foreach ($s in @(-1, 1)) {
        $hx = $s * 22.86; $hz = -28.829; $C = @(($s * 22.15), $y, -26.793)
        $pX = Daire-Kes $hx $hz 'x' ($s * 22.15) 1; $pZ = Daire-Kes $hx $hz 'z' -26.793 (-$s)
        $o = YayOrtaUW $hx $hz 3 $pX[0] $pX[2] $pZ[0] $pZ[2]
        DB $true; $l1 = Sk-Cizgi $C $pX; $a = Sk-Yay $pX $pZ @($o[0], $y, $o[1]); $l2 = Sk-Cizgi $pZ $C; DB $false
        $kont += @{ L1 = $l1; A = $a; L2 = $l2; C = $C; Yay = $(if ($s -lt 0) { $kyOnSol } else { $kyOnSag }); Ad = $(if ($s -lt 0) { 'Sol' } else { 'Sag' }) }
    }
    foreach ($k in $kont) {
        Bagla $k.L1 $k.A; Bagla $k.A $k.L2; Bagla $k.L2 $k.L1; HV $k.L1; HV $k.L2
        Dis-Iliski $k.A "$($k.Yay)@Ön Insert Kuleleri – Alt Bölüm Taslağı" 'sgCORADIAL'
        $null = Olcu @((BasN $k.L1), 'ORIGIN') (Eksen-Tur 'X') @(($k.C[0] / 2), $y, -22) ([math]::Abs($k.C[0])) "Centik$($k.Ad)OnX"
        $null = Olcu @((BasN $k.L1), 'ORIGIN') (Eksen-Tur 'Z') @(($k.C[0] + 3 * [math]::Sign($k.C[0])), $y, -13) 26.793 "Centik$($k.Ad)OnZ"
    }
    # 3: sol-arka kule, USB/Dupont: x ≥ −20.46, z 27.663 … 30.503
    $hx = -22.86; $hz = 28.829
    $A = @(-20.46, $y, 27.663); $B = @(-20.46, $y, 30.503); $pB = Daire-Kes $hx $hz 'z' 30.503 1; $pA = Daire-Kes $hx $hz 'z' 27.663 1
    $o = YayOrtaUW $hx $hz 3 $pB[0] $pB[2] $pA[0] $pA[2]
    DB $true; $u1 = Sk-Cizgi $A $B; $u2 = Sk-Cizgi $B $pB; $ua = Sk-Yay $pB $pA @($o[0], $y, $o[1]); $u3 = Sk-Cizgi $pA $A; DB $false
    Bagla $u1 $u2; Bagla $u2 $ua; Bagla $ua $u3; Bagla $u3 $u1; HV $u1; HV $u2; HV $u3
    Dis-Iliski $ua "$kyArkaSol@Arka Insert Kuleleri Taslağı" 'sgCORADIAL'
    $null = Olcu @((BasN $u1), 'ORIGIN') (Eksen-Tur 'X') @(-10, $y, 33) 20.46 'CentikUsbX'
    $null = Olcu @((BasN $u1), 'ORIGIN') (Eksen-Tur 'Z') @(-14, $y, 20) 27.663 'CentikUsbOnZ'
    $null = Olcu @((SonN $u1), 'ORIGIN') (Eksen-Tur 'Z') @(-12, $y, 36) 30.503 'CentikUsbArkaZ'
    # 4: sol-arka kule, SW6: x ≥ −23.11, z ≤ 26.087
    $C = @(-23.11, $y, 26.087); $pX = Daire-Kes $hx $hz 'x' -23.11 -1; $pZ = Daire-Kes $hx $hz 'z' 26.087 1
    $o = YayOrtaUW $hx $hz 3 $pX[0] $pX[2] $pZ[0] $pZ[2]
    DB $true; $s1 = Sk-Cizgi $C $pX; $sa = Sk-Yay $pX $pZ @($o[0], $y, $o[1]); $s2 = Sk-Cizgi $pZ $C; DB $false
    Bagla $s1 $sa; Bagla $sa $s2; Bagla $s2 $s1; HV $s1; HV $s2
    Dis-Iliski $sa "$kyArkaSol@Arka Insert Kuleleri Taslağı" 'sgCORADIAL'
    $null = Olcu @((BasN $s1), 'ORIGIN') (Eksen-Tur 'X') @(-12, $y, 22) 23.11 'CentikSw6X'
    $null = Olcu @((BasN $s1), 'ORIGIN') (Eksen-Tur 'Z') @(-28, $y, 18) 26.087 'CentikSw6Z'
    $st = Sk-Status; "  Kule Çentikleri Taslağı durumu: $st"; if ($st -ne 3) { throw "çentik taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Kule Çentikleri Taslağı'
    $f = [Sw]::Cut($doc, 0, 0.0053, $true); Name-Feature $f 'Kule Çentikleri'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Kule Çentikleri', 'CentikBoy'))"
    $V = Adim 'Kule Çentikleri' $V (-$BEK.U12) 0.03 0.3 $KUTU40
    KopyaDene 'Kule Çentikleri'

    # U13 DPI Kılavuz Deliği Ø4.0 (kayar yuva → Kes-Ekstrüzyon): Üst Düzlem, tüp dairesiyle eş merkezli, iki yön tümünden
    $sgT = Taslak-Segmentleri 'DPI Kılavuz Tüpü Taslağı'; $adT = Yay-Adi $sgT 0.67 -2.413
    Open-SketchOnPlane 'Üst Düzlem'
    DB $true; $d = Sk-Daire 0.67 0 -2.413 4.0; DB $false
    Dis-Iliski $d "$adT@DPI Kılavuz Tüpü Taslağı" 'sgCONCENTRIC'
    $null = Olcu @($d) 'a' @(5, 0, -8) 4.0 'KilavuzCap'
    $st = Sk-Status; "  DPI Kılavuz Deliği Taslağı durumu: $st"; if ($st -ne 3) { throw "DPI delik taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'DPI Kılavuz Deliği Taslağı'
    $f = [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01); Name-Feature $f 'DPI Kılavuz Deliği Ø4.0'
    $V = Adim 'DPI Kılavuz Deliği Ø4.0' $V (-$BEK.U13) 0.02 1 $KUTU40
    KopyaDene 'DPI Kılavuz Deliği Ø4.0'

    # U14 Siluet Tekrar Kesimi: Sağ Düzlem, DG4 ile aynı geometri (ölçüler uk6'da denklemle DG4'e bağlanır); askı ve tüpü dış yüzeyde kırpar
    Open-SketchOnPlane 'Sağ Düzlem'
    function SPn([double]$z, [double]$yy) { return @(0.0, $yy, $z) }
    $Pst = SPn -63 18.451; $T1 = SPn -32.622 20.575; $T2 = SPn 4.599 32.793; $Top = SPn 26 39; $T3 = SPn 70.074 23.383; $T4 = SPn 76 10.952
    $P80b = SPn 80 10.952; $P80t = SPn 80 60; $Pm63 = SPn -63 60
    $m1 = YayOrtaUW -38.203 100.38 80 -32.622 20.575 4.599 32.793; $m2 = YayOrtaUW 26 -1 40 4.599 32.793 26 39
    $m3 = YayOrtaUW 26 -31 70 26 39 70.074 23.383; $m4 = YayOrtaUW 60 10.952 16 70.074 23.383 76 10.952
    DB $true
    $L1 = Sk-Cizgi $Pst $T1; $A1 = Sk-Yay $T1 $T2 (SPn $m1[0] $m1[1]); $A2 = Sk-Yay $T2 $Top (SPn $m2[0] $m2[1]); $A3 = Sk-Yay $Top $T3 (SPn $m3[0] $m3[1])
    $A4 = Sk-Yay $T3 $T4 (SPn $m4[0] $m4[1]); $L2 = Sk-Cizgi $T4 $P80b; $L3 = Sk-Cizgi $P80b $P80t; $L4 = Sk-Cizgi $P80t $Pm63; $L5 = Sk-Cizgi $Pm63 $Pst
    $Q = Sk-Nokta 0 19.5 -48
    DB $false
    Bagla $L1 $A1; Bagla $A1 $A2; Bagla $A2 $A3; Bagla $A3 $A4; Bagla $A4 $L2; Bagla $L2 $L3; Bagla $L3 $L4; Bagla $L4 $L5; Bagla $L5 $L1
    Iliski @($L1, $A1) 'sgTANGENT'; Iliski @($A1, $A2) 'sgTANGENT'; Iliski @($A2, $A3) 'sgTANGENT'; Iliski @($A3, $A4) 'sgTANGENT'
    HV $L2; HV $L3; HV $L4; HV $L5
    Iliski @($Q, $L1) 'sgCOINCIDENT'
    Iliski @((MerkezN $A2), (MerkezN $A3)) $(if ((Eksen-Tur 'Y') -eq 'v') { 'sgVERTICALPOINTS2D' } else { 'sgHORIZONTALPOINTS2D' })
    $pT4 = $(if ((Nokta-Model (BasN $L2))[2] -lt 78) { BasN $L2 } else { SonN $L2 })
    Iliski @($pT4, (MerkezN $A4)) $(if ((Eksen-Tur 'Z') -eq 'h') { 'sgHORIZONTALPOINTS2D' } else { 'sgVERTICALPOINTS2D' })
    "    ilişkiler sonrası durum: $(Sk-Status)"
    $nY = Eksen-Tur 'Y'; $nZ = Eksen-Tur 'Z'
    $null = Olcu @($Q, 'ORIGIN') $nZ @(0, 8, -24) 48 'OnYZ'
    $null = Olcu @($Q, 'ORIGIN') $nY @(0, 10, -54) 19.5 'OnY'
    Aci $L1 $L4 @(0, 45, -20) 4 'OnEgim'
    $pPst = $(if ((Nokta-Model (BasN $L1))[2] -lt -60) { BasN $L1 } else { SonN $L1 })
    $null = Olcu @($pPst, 'ORIGIN') $nZ @(0, 6, -31) 63 'SilBasZ'
    $null = Olcu @($A1) 'a' @(0, 50, -18) 80 'IcR'
    $null = Olcu @($A2) 'a' @(0, 48, 12) 40 'OnSirtR'
    $pTop = $(if ((Nokta-Model (BasN $A3))[1] -gt 38.9) { BasN $A3 } else { SonN $A3 })
    $null = Olcu @($pTop, 'ORIGIN') $nZ @(0, 52, 13) 26 'TepeZ'
    $null = Olcu @($pTop, 'ORIGIN') $nY @(0, 20, 32) 39 'TepeY'
    $null = Olcu @($A3) 'a' @(0, 45, 50) 70 'ArkaSirtR'
    $null = Olcu @($A4) 'a' @(0, 30, 72) 16 'SonR'
    $null = Olcu @($pT4, 'ORIGIN') $nZ @(0, -6, 38) 76 'SonZ'
    $pB80 = $(if ((Nokta-Model (BasN $L3))[1] -lt 20) { BasN $L3 } else { SonN $L3 }); $pT80 = $(if ((Nokta-Model (BasN $L3))[1] -gt 20) { BasN $L3 } else { SonN $L3 })
    $null = Olcu @($pB80, 'ORIGIN') $nZ @(0, -12, 40) 80 'SilSonZ'
    $null = Olcu @($pT80, 'ORIGIN') $nY @(0, 30, 86) 60 'KapanisY'
    $st = Sk-Status; "  Siluet Tekrar Kesimi Taslağı durumu: $st"
    foreach ($nk in @(@($A1, 'T1-T2'), @($A3, 'Tepe-T3'))) { $a1 = Nokta-Model (BasN $nk[0]); $a2 = Nokta-Model (SonN $nk[0]); "    $($nk[1]): $(F '({0:0.###}; {1:0.###}) ({2:0.###}; {3:0.###})' $a1[2] $a1[1] $a2[2] $a2[1])" }
    if ($st -ne 3) { throw "siluet tekrar taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Siluet Tekrar Kesimi Taslağı'
    $f = [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01); Name-Feature $f 'Siluet Tekrar Kesimi'
    $V = Adim 'Siluet Tekrar Kesimi' $V (-$BEK.U14) 0.05 3 $KUTU39
    KopyaDene 'Siluet Tekrar Kesimi'

    # U15 Askı Oluğu: Askı Düzlemi, alttan açık U (genişlik 3.4 = 2·R, üst yay R1.7 merkez (z −17.693, y 14.295)), kör 2.0 (+X)
    Open-SketchOnPlane 'Askı Düzlemi'
    $x = 4.6
    $pSolU = @($x, 14.295, -19.393); $pSolA = @($x, 10.0, -19.393); $pSagA = @($x, 10.0, -15.993); $pSagU = @($x, 14.295, -15.993)
    DB $true; $o1 = Sk-Cizgi $pSolU $pSolA; $o2 = Sk-Cizgi $pSolA $pSagA; $o3 = Sk-Cizgi $pSagA $pSagU; $oa = Sk-Yay $pSagU $pSolU @($x, 15.995, -17.693); DB $false
    Bagla $o1 $o2; Bagla $o2 $o3; Bagla $o3 $oa; Bagla $oa $o1; HV $o1; HV $o2; HV $o3
    Iliski @($oa, $o1) 'sgTANGENT'; Iliski @($oa, $o3) 'sgTANGENT'
    $null = Olcu @($oa) 'a' @($x, 18, -14) 1.7 'OlukR'
    $null = Olcu @((MerkezN $oa), 'ORIGIN') (Eksen-Tur 'Z') @($x, 20, -9) 17.693 'OlukZ'
    $null = Olcu @((MerkezN $oa), 'ORIGIN') (Eksen-Tur 'Y') @($x, 8, -25) 14.295 'OlukY'
    $null = Olcu @((BasN $o2), 'ORIGIN') (Eksen-Tur 'Y') @($x, 5, -23) 10.0 'OlukAltY'
    $st = Sk-Status; "  Askı Oluğu Taslağı durumu: $st"; if ($st -ne 3) { throw "askı oluğu taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Askı Oluğu Taslağı'
    $f = [Sw]::Cut($doc, 0, 0.002, $true); Name-Feature $f 'Askı Oluğu'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Askı Oluğu', 'OlukDerinlik'))"
    $V = Adim 'Askı Oluğu' $V (-$BEK.U15) 0.03 0.3 $KUTU39
    KopyaDene 'Askı Oluğu'

    # U16 Yan Tuş Pencereleri: Sağ Düzlem − 20.0, iki dikdörtgen (z −6.143 … 8.557 ve 11.637 … 26.337; y 18.25 … 24.855), tek yön tümünden (−X)
    $null = Ofset-Duzlem 'Sağ Düzlem' 20.0 $true 'Yan Tuş Penceresi Düzlemi' 'YanPenX' 9 -20.0
    Open-SketchOnPlane 'Yan Tuş Penceresi Düzlemi'
    $x = -20.0
    $r1 = Dikdortgen @($x, 18.25, -6.143) @($x, 18.25, 8.557) @($x, 24.855, 8.557) @($x, 24.855, -6.143)
    $r2 = Dikdortgen @($x, 18.25, 11.637) @($x, 18.25, 26.337) @($x, 24.855, 26.337) @($x, 24.855, 11.637)
    $null = Olcu @($r1.L[0]) 'a' @($x, 16, 1) 14.7 'YanPenBoy'
    $null = Olcu @((BasN $r1.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 15, -3) 6.143 'YanPenOnZ1'
    $null = Olcu @((BasN $r1.L[0]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 9, -9) 18.25 'YanPenAltY'
    $null = Olcu @((BasN $r1.L[2]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 28, 4) 24.855 'YanPenUstY'
    Iliski @($r2.L[0], $r1.L[0]) 'sgSAMELENGTH'; Iliski @($r2.L[0], $r1.L[0]) 'sgCOLINEAR'; Iliski @($r2.L[2], $r1.L[2]) 'sgCOLINEAR'
    $null = Olcu @((BasN $r2.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 14, 6) 11.637 'YanPenOnZ2'
    $st = Sk-Status; "  Yan Tuş Pencereleri Taslağı durumu: $st"; if ($st -ne 3) { throw "yan tuş pencere taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Yan Tuş Pencereleri Taslağı'
    $f = [Sw]::Cut($doc, 1, 0, $false); Name-Feature $f 'Yan Tuş Pencereleri'
    $fb = $null; foreach ($yz in @([Sw]::Call($f, 'GetFaces'))) { $bx = [Sw]::Call($yz, 'GetBox'); if ($null -eq $fb -or $bx[3] -gt $fb) { $fb = $bx[3] } }
    "    kesim yüzleri en büyük x: $(F '{0:0.###}' ($fb * 1000))"; if ($fb * 1000 -gt -19.9) { throw 'yan tuş pencereleri +X yönüne kesti' }
    $V = Adim 'Yan Tuş Pencereleri' $V (-$BEK.U16) 0.08 3 $KUTU39
    KopyaDene 'Yan Tuş Pencereleri'

    # U17 Kablo Çıkışı (yarım-açık yuva): Ön Düzlem + 60, daire Ø4.5 (merkez y 4.65 = KabloY) ∪ dikdörtgen (y 2.4 … 4.65), tek yön tümünden (+Z)
    $null = Ofset-Duzlem 'Ön Düzlem' 60 $false 'Kablo Düzlemi' 'KabloZ' 11 60
    Open-SketchOnPlane 'Kablo Düzlemi'
    $z = 60.0
    DB $true
    $ka = Sk-Yay @(2.25, 4.65, $z) @(-2.25, 4.65, $z) @(0, 6.9, $z)
    $k1 = Sk-Cizgi @(-2.25, 4.65, $z) @(-2.25, 2.4, $z); $k2 = Sk-Cizgi @(-2.25, 2.4, $z) @(2.25, 2.4, $z); $k3 = Sk-Cizgi @(2.25, 2.4, $z) @(2.25, 4.65, $z)
    DB $false
    Bagla $ka $k1; Bagla $k1 $k2; Bagla $k2 $k3; Bagla $k3 $ka; HV $k1; HV $k2; HV $k3
    Iliski @($ka, $k1) 'sgTANGENT'; Iliski @($ka, $k3) 'sgTANGENT'
    Iliski @((MerkezN $ka), 'ORIGIN') $(if ((Eksen-Tur 'X') -eq 'h') { 'sgVERTICALPOINTS2D' } else { 'sgHORIZONTALPOINTS2D' })
    $null = Olcu @($ka) 'a' @(3, 8, $z) 2.25 'KabloR'
    $null = Olcu @((MerkezN $ka), 'ORIGIN') (Eksen-Tur 'Y') @(-5, 3, $z) 4.65 'KabloY'
    $null = Olcu @((BasN $k2), 'ORIGIN') (Eksen-Tur 'Y') @(-7, 1, $z) 2.4 'KabloAltY'
    $st = Sk-Status; "  Kablo Çıkışı Taslağı durumu: $st"; if ($st -ne 3) { throw "kablo taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Kablo Çıkışı Taslağı'
    $f = [Sw]::Cut($doc, 1, 0, $true); Name-Feature $f 'Kablo Çıkışı'
    $V = Adim 'Kablo Çıkışı' $V (-$BEK.U17) 0.08 1.5 $KUTU39
    KopyaDene 'Kablo Çıkışı'
    if ($tani) { throw "TANI bitti (kayıt yok)" }
    Clear-Sel
    "  kayıt öncesi: kirli $([Sw]::Call($doc, 'GetSaveFlag')); salt okunur $([Sw]::Call($doc, 'IsOpenedReadOnly')); etkin taslak $([bool][Sw]::Call($doc, 'GetActiveSketch2')); hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    $s1 = [Sw]::SaveChecked($doc, $script:yol, $false); "  1. deneme: $s1"
    if (-not $s1.StartsWith('KAYIT TAMAM')) {
        [void][Sw]::Call($doc, 'ForceRebuild3', $false); Start-Sleep -Seconds 2
        $s2 = [Sw]::SaveChecked($doc, $script:yol, $false); "  2. deneme (rebuild sonrası): $s2"
        if (-not $s2.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $s2" }
    }
    $gs = [Sw]::Call($doc, 'GetBodies2', 0, $true); "  kayıt denetimi: dosya $((Get-Item -LiteralPath $script:yol).Length) bayt, katı gövde $(@($gs).Count)"
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    UK-Hata-Kapat
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
