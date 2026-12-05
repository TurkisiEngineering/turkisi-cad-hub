# Alt Kabuk 1. betik: yeni parça → A1 Taban Düzlemi → A2 Taban Taslağı (şartname §1 Kontur, aynı ölçü adları) + Taban Gövdesi
# → A3 Dudak (iki ilmek, kontur arklarıyla eş merkezli) → kod al + kaydet. Var olan dosya varsa durur (devamı ak2'de).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-alt-kabuk' 20
$benimBaslik = $null; $kaydedildi = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
    $var = Var-Olan 'Alt Kabuk' 'SLDPRT'
    if ($var) { throw "Alt Kabuk zaten var: $var (ak1 yeniden çalıştırılmaz; ak2'ye geç)" }
    $once = Acik-Belgeler
    "açık belgeler: $($once -join ' | ')"
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); if (-not $doc) { throw 'yeni parça açılamadı' }
    $script:doc = $doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "yeni belge: $benimBaslik"
    if ($once -contains $benimBaslik) { throw "başlık çakışması: $benimBaslik" }

    # A1 Taban Düzlemi (Üst Düzlem + 0.40 = TabanAltY)
    $null = Ofset-Duzlem 'Üst Düzlem' 0.4 $false 'Taban Düzlemi' 'TabanAltY' 10 0.4

    # A2 Taban Taslağı: kontur + Sağ Düzlem izinde yapı çizgisi
    Open-SketchOnPlane 'Taban Düzlemi'
    $y0 = 0.4
    $k = Kontur-Ciz 0 $y0
    DB $true; $eks = Sk-Cizgi @(0, $y0, -48) @(0, $y0, 74); DB $false; Yapi $eks
    $eb = BasN $eks; $es = SonN $eks
    $pOn = if ((Nokta-Model $eb)[2] -lt (Nokta-Model $es)[2]) { $eb } else { $es }
    $pArka = if ((Nokta-Model $eb)[2] -lt (Nokta-Model $es)[2]) { $es } else { $eb }
    Iliski @($pOn, $k.On) 'sgCOINCIDENT'
    Iliski @($pArka, $k.Arka) 'sgCOINCIDENT'
    HV $eks
    Iliski @((MerkezN $k.On), $eks) 'sgCOINCIDENT'
    Iliski @((MerkezN $k.Arka), $eks) 'sgCOINCIDENT'
    Iliski @('ORIGIN', $eks) 'sgCOINCIDENT'
    Iliski @((MerkezN $k.KosR), (MerkezN $k.KosL), $eks) 'sgSYMMETRIC'
    "  ilişkiler sonrası durum: $(Sk-Status)"
    $null = Olcu @($k.On) 'a' @(12, $y0, -60) 80 'OnR'
    $null = Olcu @($k.KosR) 'a' @(40, $y0, -46) 13 'KoseR'
    $null = Olcu @($k.Arka) 'a' @(14, $y0, 84) 32 'ArkaR'
    $null = Olcu @($eks) 'a' @(-6, $y0, 20) 122 'Boy'
    $null = Olcu @($pOn, 'ORIGIN') (Eksen-Tur 'Z') @(-10, $y0, -24) 48 'OnUcZ'
    $ac = [Kaynak]::AciOlcu($app, $doc, $k.YanR, $eks, [double[]]@(0.031, ($y0/1000), 0.004), [double[]]@(0, ($y0/1000), 0.004), [double[]]@(0.012, ($y0/1000), 0.050), 1.5, 'YanAci')
    "    açı: $ac"
    if ($ac -match 'EKLENEMEDİ') { throw "YanAci eklenemedi: $ac" }
    $st = Sk-Status; "  Taban Taslağı durumu: $st"
    $kosAd = @{ On = (Seg-Adi $k.On); KosR = (Seg-Adi $k.KosR); KosL = (Seg-Adi $k.KosL); Arka = (Seg-Adi $k.Arka); YanR = (Seg-Adi $k.YanR) }
    "  segment adları: On=$($kosAd.On) KosR=$($kosAd.KosR) KosL=$($kosAd.KosL) Arka=$($kosAd.Arka) YanR=$($kosAd.YanR)"
    $m = Nokta-Model (MerkezN $k.KosR); "  köşe merkezi (sağ): ({0:0.####}; {1:0.####})" -f $m[0], $m[2]
    $m = Nokta-Model (SonN $k.YanR); $m2 = Nokta-Model (BasN $k.YanR); "  yan doğru uçları: ({0:0.####}; {1:0.####}) ({2:0.####}; {3:0.####})" -f $m2[0], $m2[2], $m[0], $m[2]
    if ($st -ne 3) { throw "Taban Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Taban Taslağı'
    $f = [Sw]::Extrude($doc, 0, 0.002); Name-Feature $f 'Taban Gövdesi'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Taban Gövdesi', 'TabanKalinlik'))"
    $V = Adim-Denetle 'Taban Gövdesi' 14028.899 3 @(-32, 0.4, -48, 32, 2.4, 74)

    # A3 Dudak: taban üst yüzü (y 2.4); dış ilmek 2.2 (DudakDis = Et + Kayar), iç ilmek 3.4 (DudakIc); yaylar kontur yaylarıyla eş merkezli
    Open-SketchOnFaceAt 0 1 0 2.4 0 2.4 0
    $y1 = 2.4
    foreach ($il in @(@(2.2, 'Dis'), @(3.4, 'Ic'))) {
        $d = Kontur-Ciz $il[0] $y1
        Dis-Iliski $d.On "$($kosAd.On)@Taban Taslağı" 'sgCONCENTRIC'
        Dis-Iliski $d.KosR "$($kosAd.KosR)@Taban Taslağı" 'sgCONCENTRIC'
        Dis-Iliski $d.KosL "$($kosAd.KosL)@Taban Taslağı" 'sgCONCENTRIC'
        Dis-Iliski $d.Arka "$($kosAd.Arka)@Taban Taslağı" 'sgCONCENTRIC'
        $zOn = -48 + $il[0]; $zArka = 74 - $il[0]
        $null = Olcu @($d.On) 'a' @((8 + $il[0]), $y1, ($zOn + 6)) (80 - $il[0]) "$($il[1])OnR"
        $null = Olcu @($d.Arka) 'a' @((10 + $il[0]), $y1, ($zArka - 6)) (32 - $il[0]) "$($il[1])ArkaR"
        "  ilmek $($il[1]): durum $(Sk-Status)"
    }
    $st = Sk-Status; "  Dudak Taslağı durumu: $st"
    if ($st -ne 3) { throw "Dudak Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Dudak Taslağı'
    $f = [Sw]::Extrude($doc, 0, 0.002); Name-Feature $f 'Dudak'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Dudak', 'DudakYukseklik'))"
    $V = Adim-Denetle 'Dudak' (14028.899 + 738.947) 3 @(-32, 0.4, -48, 32, 4.4, 74)

    # Kod + kayıt (aynı kilitli betikte)
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod Alt Kabuk.SLDPRT"
    if (Test-Path -LiteralPath $script:yol) { throw "dosya zaten var: $($script:yol)" }
    "  kod: $kod"
    Kaydet-Denetle
    $kaydedildi = $true
    $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "  belge: $benimBaslik"
    "ağaç:`n  $((Agac) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and -not $kaydedildi -and $benimBaslik.Trim() -ne '') { try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmemiş deneme kapatıldı: $benimBaslik" } catch { } }
    throw
} finally { Birak-Kilit }
