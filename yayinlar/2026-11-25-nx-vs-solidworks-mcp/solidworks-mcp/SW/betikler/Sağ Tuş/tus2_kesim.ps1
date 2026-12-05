# Sağ / Sol Tuş 2. betik (şartname §4): T7 Tuş Çizgisi Kesimi (iki ilmekli taslak, iki yön tümünden) → T6 Üst Dur Bağı → T5 Üst Dur Dili → kaydet.
# Kullanım: powershell -NoProfile -ExecutionPolicy Bypass -File tus2_kesim.ps1 -Taraf Sag|Sol
param([Parameter(Mandatory = $true)][ValidateSet('Sag', 'Sol')][string]$Taraf)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit "fare-tus-$Taraf" 4
$benimBaslik = $null; $eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $script:Taraf = $Taraf
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Sağ Tuş\tus_yardim.ps1'
    $S = $script:S
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $benimBaslik = TUS-Ac; $doc = $script:doc; "belge: $benimBaslik"
    $agac = Unsur-Adlari
    if ($agac -contains 'Tuş Çizgisi Kesimi') { throw 'Tuş Çizgisi Kesimi zaten var (tus2 yeniden çalıştırılmaz)' }
    if ($agac -notcontains 'Menteşe Deliği Ø2.0') { throw 'tus1 tamamlanmamış' }
    $V = [Sw]::Hacim($doc); "  başlangıç hacmi $(F '{0:0.000}' $V)"
    $ka = Kontur-Adlari; "  kontur: ön yay $($ka.On), köşe $($ka.Kose), yan $($ka.Yan)"

    # T7 Tuş Çizgisi Kesimi (Üst Düzlem). Dış ilmek: bütün gövdeyi kuşatan dikdörtgen (x ±40, z −55 … 80; şartnamedeki x 5 … 35, z −55 … 25
    # dikdörtgeni gövdenin geri kalanını ayrı gövdeler olarak bırakırdı → kuraldan sapma, notlarda). İç ilmek: tuş çizgisi (kontur TusOfset iç ofseti).
    Open-SketchOnPlane 'Üst Düzlem'
    $y = 0.0
    $ux = 0.254450; $uz = -0.967087; $nx = [math]::Cos(1.5 * [math]::PI / 180); $nz = -[math]::Sin(1.5 * [math]::PI / 180)
    $ck = @(($S * 17.047942), -32.794812)
    $R1 = $script:TUS_ON_R; $R2 = $script:TUS_KOSE_R; $xi = $script:TUS_IC_X; $za = $script:TUS_ARKA_Z
    $pIcOn = @(($S * $xi), $y, (32 - [math]::Sqrt($R1 * $R1 - $xi * $xi)))
    $pOnKose = @(($S * $R1 * $ux), $y, (32 + $R1 * $uz))
    $pKoseYan = @(($ck[0] + $S * $R2 * $nx), $y, ($ck[1] + $R2 * $nz))
    $cl = 32 + $nz * 42 - $script:TUS_OFS; $xArka = ($cl - $nz * $za) / $nx
    $pYanArka = @(($S * $xArka), $y, $za); $pArkaIc = @(($S * $xi), $y, $za)
    DB $true
    $aOn = Sk-Yay $pIcOn $pOnKose (YayOrtaXZ 0 32 $R1 $pIcOn $pOnKose $y)
    $aKose = Sk-Yay $pOnKose $pKoseYan (YayOrtaXZ $ck[0] $ck[1] $R2 $pOnKose $pKoseYan $y)
    $lYan = Sk-Cizgi $pKoseYan $pYanArka
    $lArka = Sk-Cizgi $pYanArka $pArkaIc
    $lIc = Sk-Cizgi $pArkaIc $pIcOn
    DB $false
    Bagla $aOn $aKose; Bagla $aKose $lYan; Bagla $lYan $lArka; Bagla $lArka $lIc; Bagla $lIc $aOn
    HV $lArka; HV $lIc
    Dis-Iliski $aOn "$($ka.On)@Gövde Kütüğü Taslağı" 'sgCONCENTRIC'
    Dis-Iliski $aKose "$($ka.Kose)@Gövde Kütüğü Taslağı" 'sgCONCENTRIC'
    Dis-Iliski $lYan "$($ka.Yan)@Gövde Kütüğü Taslağı" 'sgPARALLEL'
    Iliski @($aOn, $aKose) 'sgTANGENT'; Iliski @($aKose, $lYan) 'sgTANGENT'
    $null = Olcu @($aOn) 'a' @(($S * 14), $y, -52) $R1 'TusOnR'
    $null = Olcu @((BasN $lIc), 'ORIGIN') (Eksen-Tur 'X') @(($S * 4), $y, 26) $xi 'TusIcX'
    $null = Olcu @((BasN $lArka), 'ORIGIN') (Eksen-Tur 'Z') @(($S * 34), $y, 10) $za 'TusArkaZ'
    "  tuş çizgisi ilmeği sonrası durum: $(Sk-Status)"
    "    köşe yayı R: $(F '{0:0.####}' ([double][Sw]::Call($aKose, 'GetRadius') * 1000)) (beklenen $R2)"
    foreach ($kd in @(@($aKose, 'köşe'), @($lYan, 'yan'))) { $m1 = Nokta-Model (BasN $kd[0]); $m2 = Nokta-Model (SonN $kd[0]); "    $($kd[1]) uçları: $(F '({0:0.###}; {1:0.###}) ({2:0.###}; {3:0.###})' $m1[0] $m1[2] $m2[0] $m2[2])" }
    # dış ilmek
    $r = Dikdortgen @(-40, $y, -55) @(40, $y, -55) @(40, $y, 80) @(-40, $y, 80)
    $hzX = Eksen-Tur 'X'; $hizaX = if ($hzX -eq 'h') { 'sgVERTICALPOINTS2D' } else { 'sgHORIZONTALPOINTS2D' }
    Iliski @($r.M, 'ORIGIN') $hizaX
    $null = Olcu @((SonN $r.L[0]), 'ORIGIN') $hzX @(44, $y, -60) 40 'KesimX'
    $null = Olcu @((BasN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @(-44, $y, -30) 55 'KesimOnZ'
    $null = Olcu @((BasN $r.L[2]), 'ORIGIN') (Eksen-Tur 'Z') @(44, $y, 40) 80 'KesimArkaZ'
    $st = Sk-Status; "  Tuş Çizgisi Kesimi Taslağı durumu: $st"
    if ($st -ne 3) { throw "Tuş Çizgisi Kesimi Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Tuş Çizgisi Kesimi Taslağı'
    $f7 = [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01); Name-Feature $f7 'Tuş Çizgisi Kesimi'
    $V = Adim-Denetle 'Tuş Çizgisi Kesimi' $BEK.V_T7 ($BEK.V_T7 * 0.03 + 5) $null
    $null = Kutu-Denetle 'Tuş Çizgisi Kesimi' (Tus-Kutu $BEK.z_min_T7 $BEK.y_ust_model) @(0.02, 0.02, 0.02, 0.05, 0.4, 0.02)

    # T6 Üst Dur Düzlemi (Üst + 14.77) + Üst Dur Bağı: halka dilimi R 75.85 … 76.45 (ön yayla eş merkezli), x 13 … 19, kör 3.93 yukarı (→ y 18.7).
    # Şartnamede dil (T5) bağdan önce; dil tek başına plakaya değmediği için önce bağ kurulur (ara adımda ikinci gövde oluşmasın).
    $null = Ofset-Duzlem 'Üst Düzlem' $script:DUR_DUZ_Y $false 'Üst Dur Düzlemi' 'DilY' 10 $script:DUR_DUZ_Y
    function Halka-Dilim([double]$ri, [double]$ro, [double]$yy, [string]$adRi, [string]$adRo, [string]$adX0, [string]$adX1) {
        $x0 = $script:DIL_X0; $x1 = $script:DIL_X1; $sg = $script:S
        $pi0 = @(($sg * $x0), $yy, (32 - [math]::Sqrt($ri * $ri - $x0 * $x0))); $pi1 = @(($sg * $x1), $yy, (32 - [math]::Sqrt($ri * $ri - $x1 * $x1)))
        $po0 = @(($sg * $x0), $yy, (32 - [math]::Sqrt($ro * $ro - $x0 * $x0))); $po1 = @(($sg * $x1), $yy, (32 - [math]::Sqrt($ro * $ro - $x1 * $x1)))
        DB $true
        $ai = Sk-Yay $pi0 $pi1 (YayOrtaXZ 0 32 $ri $pi0 $pi1 $yy)
        $ao = Sk-Yay $po0 $po1 (YayOrtaXZ 0 32 $ro $po0 $po1 $yy)
        $l0 = Sk-Cizgi $pi0 $po0; $l1 = Sk-Cizgi $pi1 $po1
        DB $false
        Bagla $ai $l0; Bagla $ai $l1; Bagla $ao $l0; Bagla $ao $l1
        HV $l0; HV $l1
        Dis-Iliski $ai "$($ka.On)@Gövde Kütüğü Taslağı" 'sgCONCENTRIC'
        Dis-Iliski $ao "$($ka.On)@Gövde Kütüğü Taslağı" 'sgCONCENTRIC'
        $null = Olcu @($ai) 'a' @(($sg * 16), $yy, -38) $ri $adRi
        $null = Olcu @($ao) 'a' @(($sg * 17), $yy, -50) $ro $adRo
        $null = Olcu @((BasN $l0), 'ORIGIN') (Eksen-Tur 'X') @(($sg * 6), $yy, -47) $x0 $adX0
        $null = Olcu @((BasN $l1), 'ORIGIN') (Eksen-Tur 'X') @(($sg * 9), $yy, -49) $x1 $adX1
    }
    Open-SketchOnPlane 'Üst Dur Düzlemi'
    Halka-Dilim $script:BAG_IC_R $script:BAG_DIS_R $script:DUR_DUZ_Y 'BagIcR' 'BagDisR' 'BagIcX' 'BagDisX'
    $st = Sk-Status; "  Üst Dur Bağı Taslağı durumu: $st"; if ($st -ne 3) { throw "Üst Dur Bağı Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Üst Dur Bağı Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, ($script:BAG_BOY / 1000), $false, 0.0); Name-Feature $f 'Üst Dur Bağı'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Üst Dur Bağı', 'BagBoy'))"
    $V = Adim 'Üst Dur Bağı' $V $BEK.T6 0.05 0.3 $null

    # T5 Üst Dur Dili: halka dilimi R 76.45 … 77.55, x 13 … 19, kör 1.0 yukarı (y 14.77 → 15.77); ucu tuş çizgisinin 0.9 dışına taşar
    Open-SketchOnPlane 'Üst Dur Düzlemi'
    Halka-Dilim $script:BAG_DIS_R $script:DIL_UC_R $script:DUR_DUZ_Y 'DilKokR' 'DilUcR' 'DilIcX' 'DilDisX'
    $st = Sk-Status; "  Üst Dur Dili Taslağı durumu: $st"; if ($st -ne 3) { throw "Üst Dur Dili Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Üst Dur Dili Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, ($script:DIL_T / 1000), $false, 0.0); Name-Feature $f 'Üst Dur Dili'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Üst Dur Dili', 'DilKalinlik'))"
    $V = Adim 'Üst Dur Dili' $V $BEK.T5 0.02 0.1 $null
    $null = Kutu-Denetle 'Üst Dur Dili' (Tus-Kutu $BEK.z_min_T5 $BEK.y_ust_model) @(0.02, 0.02, 0.02, 0.05, 0.4, 0.02)
    "  yüzler: $([SwStl]::FaceStats($doc))"
    Clear-Sel
    Kaydet-Denetle
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    TUS-Hata-Kapat
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
