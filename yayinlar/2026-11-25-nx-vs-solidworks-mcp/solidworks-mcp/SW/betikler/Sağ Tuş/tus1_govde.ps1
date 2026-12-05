# Sağ / Sol Tuş 1. betik (şartname §4, sürüm 3.1): T0 Dış Gövde (Dis-Govde -Et 1.6 -EtDegisken TusEt) → T1 Nub → T2 Strok Durdurucu
# → T3 Menteşe Kulağı İç / Dış → T4 Menteşe Deliği Ø2.0 (Delik Sihirbazı, kör 7.9) → kod al + kaydet (aynı kilitli betikte).
# Kullanım: powershell -NoProfile -ExecutionPolicy Bypass -File tus1_govde.ps1 -Taraf Sag|Sol
param([Parameter(Mandatory = $true)][ValidateSet('Sag', 'Sol')][string]$Taraf)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit "fare-tus-$Taraf" 5
$benimBaslik = $null; $kaydedildi = $false; $eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $script:Taraf = $Taraf
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Sağ Tuş\tus_yardim.ps1'
    $S = $script:S
    $var = Var-Olan $script:tusAd 'SLDPRT'
    if ($var) { throw "$($script:tusAd) zaten var: $var (tus1 yeniden çalıştırılmaz)" }
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $once = Acik-Belgeler; "açık belgeler: $($once -join ' | ')"
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); if (-not $doc) { throw 'yeni parça açılamadı' }
    $script:doc = $doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "yeni belge: $benimBaslik ($($script:tusAd))"
    if ([string]::IsNullOrWhiteSpace($benimBaslik) -or ($once -contains $benimBaslik)) { throw "başlık şüpheli: '$benimBaslik'" }

    # T0 Dış Gövde (Et 1.6, TusEt global değişkeni kabuğu sürer)
    $t0 = Get-Date
    $dgs = Dis-Govde -Et 1.6 -Onek '' -EtDegisken 'TusEt'
    "  Dis-Govde $([math]::Round(((Get-Date) - $t0).TotalSeconds,1)) sn; hacim $(F '{0:0.00}' $dgs.Hacim) (dolu $(F '{0:0.00}' $dgs.HacimDolu)); $($dgs.KutuMetni)"
    "  DG6: $($dgs.Kenar6)"; "  DG7: $($dgs.Kenar7)"
    if ([math]::Abs($dgs.Hacim - 22506.79) -gt 2 -or [math]::Abs($dgs.HacimDolu - 190174.75) -gt 2) { throw 'Dış Gövde hacmi deneme parçasından farklı' }
    $V = Adim-Denetle 'Kabuk' 22506.79 2 $KUTU39

    # T1 Nub Düzlemi (Üst + 13.645 = plunger 13.445 + PlungerBosluk) + Nub: Ø2.5, kör yukarı (→ y 21.15, plakaya gömülür)
    $null = Ofset-Duzlem 'Üst Düzlem' $script:NUB_Y $false 'Nub Düzlemi' 'NubY' 10 $script:NUB_Y
    Open-SketchOnPlane 'Nub Düzlemi'
    $y = $script:NUB_Y
    DB $true; $d = Sk-Daire ($S * $script:NUB_X) $y $script:NUB_Z $script:NUB_CAP; DB $false
    $null = Olcu @($d) 'a' @(($S * 24), $y, -27) $script:NUB_CAP 'NubCap'
    $null = Olcu @((MerkezN $d), 'ORIGIN') (Eksen-Tur 'X') @(($S * 10), $y, -26) $script:NUB_X 'NubX'
    $null = Olcu @((MerkezN $d), 'ORIGIN') (Eksen-Tur 'Z') @(($S * 24), $y, -12) ([math]::Abs($script:NUB_Z)) 'NubZ'
    $st = Sk-Status; "  Nub Taslağı durumu: $st"; if ($st -ne 3) { throw "Nub Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Nub Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, (($script:NUB_UST - $script:NUB_Y) / 1000), $false, 0.0); Name-Feature $f 'Nub'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Nub', 'NubBoy'))"
    $V = Adim 'Nub' $V $BEK.T1 0.03 0.3 $KUTU39

    # T2 Durdurucu Düzlemi (Üst + 12.445 + Strok·37/40.063 = 13.276) + Strok Durdurucu: Ø3.0, kör yukarı (→ y 22.25)
    $null = Ofset-Duzlem 'Üst Düzlem' $script:DUR_Y $false 'Durdurucu Düzlemi' 'DurY' 10 $script:DUR_Y
    Open-SketchOnPlane 'Durdurucu Düzlemi'
    $y = $script:DUR_Y
    DB $true; $d = Sk-Daire ($S * $script:DUR_X) $y $script:DUR_Z $script:DUR_CAP; DB $false
    $null = Olcu @($d) 'a' @(($S * 24), $y, -14) $script:DUR_CAP 'DurCap'
    $null = Olcu @((MerkezN $d), 'ORIGIN') (Eksen-Tur 'X') @(($S * 10), $y, -12) $script:DUR_X 'DurX'
    $null = Olcu @((MerkezN $d), 'ORIGIN') (Eksen-Tur 'Z') @(($S * 25), $y, -8) ([math]::Abs($script:DUR_Z)) 'DurZ'
    $st = Sk-Status; "  Strok Durdurucu Taslağı durumu: $st"; if ($st -ne 3) { throw "Strok Durdurucu Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Strok Durdurucu Taslağı'
    $f = [Sw]::ExtrudeEx($doc, 0, (($script:DUR_UST - $script:DUR_Y) / 1000), $false, 0.0); Name-Feature $f 'Strok Durdurucu'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Strok Durdurucu', 'DurBoy'))"
    $V = Adim 'Strok Durdurucu' $V $BEK.T2 0.03 0.3 $KUTU39

    # T3 Menteşe Kulağı İç / Dış: Sağ Düzlem ofset 11.3 / 17.2 (solda −X), dikdörtgen z 16 … 20, y 31 … 37.3, kör 2.0 dışa (sağda +X, solda −X)
    foreach ($k in @(@('İç', $script:KUL_IC_X, 'T3_ic'), @('Dış', $script:KUL_DIS_X, 'T3_dis'))) {
        $pd = "Menteşe Kulağı $($k[0]) Düzlemi"; $ad = "Menteşe Kulağı $($k[0])"; $x = $S * $k[1]
        $null = Ofset-Duzlem 'Sağ Düzlem' $k[1] $script:SOL $pd 'KulakX' 9 $x
        Open-SketchOnPlane $pd
        $r = Dikdortgen @($x, $script:KUL_Y0, $script:KUL_Z0) @($x, $script:KUL_Y0, $script:KUL_Z1) @($x, $script:KUL_Y1, $script:KUL_Z1) @($x, $script:KUL_Y1, $script:KUL_Z0)
        $null = Olcu @((BasN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 26, 8) $script:KUL_Z0 'KulakOnZ'
        $null = Olcu @((SonN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @($x, 28, 10) $script:KUL_Z1 'KulakArkaZ'
        $null = Olcu @((BasN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 20, 13) $script:KUL_Y0 'KulakAltY'
        $null = Olcu @((BasN $r.L[2]), 'ORIGIN') (Eksen-Tur 'Y') @($x, 24, 23) $script:KUL_Y1 'KulakUstY'
        $st = Sk-Status; "  $ad Taslağı durumu: $st"; if ($st -ne 3) { throw "$ad Taslağı tam tanımlı değil ($st)" }
        Close-Sketch "$ad Taslağı"
        $f = [Sw]::ExtrudeEx($doc, 0, ($script:KUL_T / 1000), $script:SOL, 0.0); Name-Feature $f $ad
        "  ölçü: $([Sw]::RenameDim($doc, "D1@$ad", 'KulakKalinlik'))"
        if ($script:SOL) { Yon-Denetle $f $ad (-$k[1] - $script:KUL_T) (-$k[1]) } else { Yon-Denetle $f $ad $k[1] ($k[1] + $script:KUL_T) }
        $V = Adim $ad $V $BEK.($k[2]) 0.05 0.5 $KUTU39
    }

    # T4 Menteşe Deliği Ø2.0 (Delik Sihirbazı, basit, özel çap): iç kulağın x = ±11.3 yüzünden, eksen (y 33, z 18), kör 7.9 (→ x ±19.2).
    # Tümünden değil: eksen hattı x ≈ ±26'da tuş plakasının derisini delerdi (şartname §12 madde 4'teki U10 gerekçesi).
    $h = [Delik]::Clearance2($doc, ($S * $script:KUL_IC_X / 1000), ($script:PIM_Y / 1000), ($script:PIM_Z / 1000), 'Ø2', ($script:DELIK_CAP / 1000), 0, ($script:DELIK_DER / 1000))
    if ([Delik]::Clearance2Uyari) { "    Clearance2 uyarısı: $([Delik]::Clearance2Uyari)" }
    "  Name2: $([Delik]::Name2($h, 'Menteşe Deliği Ø2.0'))"
    $skf = [Delik]::PositionSketch($h); if (-not $skf) { throw 'konum taslağı yok' }
    Clear-Sel; [void][Sw]::Call($skf, 'Select2', $false, 0); [void][Sw]::Call($doc, 'EditSketch')
    $script:sk = [Sw]::Call($doc, 'GetActiveSketch2'); if (-not $script:sk) { throw 'konum taslağı açılamadı' }
    $pts = @([Sw]::Call($script:sk, 'GetSketchPoints2')); if ($pts.Count -ne 1) { throw "konum noktası 1 değil: $($pts.Count)" }
    $m = Nokta-Model $pts[0]; "    nokta $(F '({0:0.###}; {1:0.###}; {2:0.###})' $m[0] $m[1] $m[2])"
    $xs = $S * $script:KUL_IC_X
    $null = Olcu @($pts[0], 'ORIGIN') (Eksen-Tur 'Y') @($xs, 25, 12) $script:PIM_Y 'PimY'
    $null = Olcu @($pts[0], 'ORIGIN') (Eksen-Tur 'Z') @($xs, 36, 9) $script:PIM_Z 'PimZ'
    $st = Sk-Status
    [void][Sw]::Call($doc, 'InsertSketch2', $true); [void][Sw]::Call($doc, 'ForceRebuild3', $false); $script:sk = $null
    "  Menteşe Deliği Ø2.0 konum taslağı durumu: $st"; if ($st -ne 3) { throw "konum taslağı tam tanımlı değil ($st)" }
    "  Tanim2: $([Delik]::Tanim2($h))"
    $V = Adim 'Menteşe Deliği Ø2.0' $V (-$BEK.T4) 0.02 0.2 $KUTU39

    # Kod + kayıt
    Clear-Sel
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod $($script:tusAd).SLDPRT"
    if (Test-Path -LiteralPath $script:yol) { throw "dosya zaten var: $($script:yol)" }
    "  kod: $kod"
    Kaydet-Denetle; $kaydedildi = $true
    $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "  belge: $benimBaslik"
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and -not $kaydedildi -and $benimBaslik.Trim() -ne '') { try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmemiş belge kapatıldı: $benimBaslik" } catch { } }
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
