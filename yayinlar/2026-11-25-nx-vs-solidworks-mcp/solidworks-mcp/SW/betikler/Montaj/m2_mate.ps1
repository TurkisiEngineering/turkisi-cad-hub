# Montaj 2: mate'ler (şartname §9, görev): PCB ve Üst Kabuk 3 düzlem çakışık (tam); tuşlar, yan tuşlar, DPI, tekerlek eş merkezli + eksenel/dönme kilidi.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m2.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m2' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    $asm = Montaj-Belgesi
    Write-Host "montaj: $asmYol"
    $B = Bilesenler $asm
    $mevcutMate = [FareMontaj30]::MateListesi($asm)
    if ($mevcutMate.Trim() -ne '') { throw "montajda zaten mate var:`n$mevcutMate" }

    function AsmDuz([string]$ad) { $f = [Sw]::Call($script:asm, 'FeatureByName', $ad); if (-not $f) { throw "montaj düzlemi yok: $ad" }; return $f }
    function BilDuz($c, [string]$ad) { $f = [Montaj]::Duzlem($c, $ad); if (-not $f) { throw "bileşen düzlemi yok: $ad @ $([Sw]::Get($c,'Name2'))" }; return $f }
    function Sil($c, [string]$govde, [double]$r, [double[]]$eksen, [double[]]$nokta, [double]$xmin, [double]$xmax, [string]$etiket) {
        $adet = 0
        $yz = [FareMontaj30]::Silindir($c, $govde, $r, $eksen[0], $eksen[1], $eksen[2], $nokta[0], $nokta[1], $nokta[2], $xmin, $xmax, [ref]$adet)
        Write-Host ("  silindir {0}: Ø{1} eşleşen {2}" -f $etiket, (Mm (2 * $r)), $adet)
        if (-not $yz) { throw "silindir bulunamadı: $etiket" }
        return $yz
    }
    function Mate-Ekle([int]$tip, [int]$hiz, [bool]$flip, [double]$mesafe, $e1, $e2, [string]$ad, $comp, [double]$tz) {
        $hata = 0
        $m = [Montaj]::Mate($script:asm, $tip, $hiz, $flip, $mesafe, 0.0, $e1, $e2, [ref]$hata)
        if (-not $m) { throw "mate oluşmadı: $ad (hata $hata)" }
        [Sw]::Set($m, 'Name', $ad)
        [void][Sw]::Call($script:asm, 'ForceRebuild3', $false)
        $mf = [FareMontaj30]::MateBul($script:asm, $ad)
        $kod = if ($mf) { (Uyari $mf) } else { 'mate unsuru bulunamadı (ad?)' }
        $sp = Xf-Sapma $comp $tz
        Write-Host ("  mate '{0}': AddMate5 hata {1}; {2}; {3} sapma dönme {4:0.######}, öteleme {5:0.####} mm" -f $ad, $hata, $kod, [Sw]::Get($comp, 'Name2'), $sp[0], $sp[1])
        return $m
    }
    $X = [double[]]@(1, 0, 0); $Y = [double[]]@(0, 1, 0); $Z = [double[]]@(0, 0, 1)

    # ---- PCB Referans ve Üst Kabuk: üç temel düzlem montaj düzlemleriyle çakışık (tam tanımlı)
    foreach ($k in @('PCB', 'UstKabuk')) {
        $etk = if ($k -eq 'PCB') { 'PCB' } else { 'Üst Kabuk' }
        foreach ($dz in @(@('Üst Düzlem', 'Üst'), @('Sağ Düzlem', 'Sağ'), @('Ön Düzlem', 'Ön'))) {
            [void](Mate-Ekle 0 0 $false 0 (BilDuz $B[$k] $dz[0]) (AsmDuz $dz[0]) "$etk $($dz[1]) Çakışık" $B[$k] 0)
        }
    }

    # ---- Sağ / Sol Tuş: menteşe ekseninde eş merkezli (tuş Ø2.0 ↔ kabuk Ø1.8) + Sağ ↔ Sağ çakışık (eksenel konum) → 1 dönme
    $ment = [double[]]@(0, 0.033, 0.018)
    foreach ($t in @(@('SagTus', 'Sağ Tuş', 0.0, 1.0), @('SolTus', 'Sol Tuş', -1.0, 0.0))) {
        $c = $B[$t[0]]
        $e1 = Sil $c '' 0.001 $X $ment $t[2] $t[3] "$($t[1]) menteşe deliği"
        $e2 = Sil $B['UstKabuk'] '' 0.0009 $X $ment $t[2] $t[3] "Üst Kabuk menteşe pim deliği ($($t[1]) tarafı)"
        [void](Mate-Ekle 1 2 $false 0 $e1 $e2 "$($t[1]) Menteşe Ekseni" $c 0)
        [void](Mate-Ekle 0 0 $false 0 (BilDuz $c 'Sağ Düzlem') (AsmDuz 'Sağ Düzlem') "$($t[1]) Eksenel Konum" $c 0)
    }

    # ---- Yan tuşlar: pim ekseninde eş merkezli (Ø2.0 ↔ kabuk yan pim Ø1.8) + Ön ↔ Ön (1: çakışık, 2: mesafe 17.78) → 1 dönme
    $yan = [double[]]@(-0.026, 0.014, 0)
    foreach ($t in @(@('YanTus1', 'Yan Tuş 1', 0.0), @('YanTus2', 'Yan Tuş 2', $YanTus2Z))) {
        $c = $B[$t[0]]
        $e1 = Sil $c '' 0.001 $Z $yan -1 1 "$($t[1]) pim deliği"
        $e2 = Sil $B['UstKabuk'] '' 0.0009 $Z $yan -1 1 'Üst Kabuk yan pim deliği'
        [void](Mate-Ekle 1 2 $false 0 $e1 $e2 "$($t[1]) Pim Ekseni" $c $t[2])
        if ($t[2] -eq 0.0) {
            [void](Mate-Ekle 0 0 $false 0 (BilDuz $c 'Ön Düzlem') (AsmDuz 'Ön Düzlem') "$($t[1]) Eksenel Konum" $c 0)
        } else {
            $ad = "$($t[1]) Eksenel Konum 17.78"
            [void](Mate-Ekle 5 0 $false $YanTus2Z (BilDuz $c 'Ön Düzlem') (AsmDuz 'Ön Düzlem') $ad $c $t[2])
            $a = [double[]][Sw]::Get([Sw]::Get($c, 'Transform2'), 'ArrayData')
            if ([math]::Abs($a[11] - $YanTus2Z) -gt 1e-6) {
                Write-Host "  mesafe yanlış yanda (tz $(Mm $a[11])): mate silinip flip ile yeniden kuruluyor"
                $mf = [FareMontaj30]::MateBul($asm, $ad); [void][Sw]::Call($asm, 'ClearSelection2', $true); [void][Sw]::Call($mf, 'Select2', $false, 0); [void][Sw]::Call($asm, 'EditDelete')
                $xf = [Sw]::Call([Sw]::Call($app, 'GetMathUtility'), 'CreateTransform', [double[]]@(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, $YanTus2Z, 1, 0, 0, 0)); [Sw]::Set($c, 'Transform2', $xf)
                [void](Mate-Ekle 5 0 $true $YanTus2Z (BilDuz $c 'Ön Düzlem') (AsmDuz 'Ön Düzlem') $ad $c $t[2])
                $a = [double[]][Sw]::Get([Sw]::Get($c, 'Transform2'), 'ArrayData')
                if ([math]::Abs($a[11] - $YanTus2Z) -gt 1e-6) { throw "Yan Tuş 2 konumu tutmadı: tz $(Mm $a[11])" }
            }
        }
    }

    # ---- DPI Tuşu: tüp ekseninde eş merkezli (sap Ø3.6 ↔ kılavuz Ø4.0) + Sağ ↔ Sağ çakışık (eksen x 0.67: dönmeyi kilitler) → Y'de öteleme
    $dpi = [double[]]@(0.00067, 0, -0.002413)
    $e1 = Sil $B['DPI'] '' 0.0018 $Y $dpi -1 1 'DPI Tuşu sapı'
    $e2 = Sil $B['UstKabuk'] '' 0.002 $Y $dpi -1 1 'Üst Kabuk DPI kılavuz deliği'
    [void](Mate-Ekle 1 2 $false 0 $e1 $e2 'DPI Tuşu Tüp Ekseni' $B['DPI'] 0)
    [void](Mate-Ekle 0 0 $false 0 (BilDuz $B['DPI'] 'Sağ Düzlem') (AsmDuz 'Sağ Düzlem') 'DPI Tuşu Dönme Kilidi' $B['DPI'] 0)

    # ---- Tekerlek: saplama Ø3.40 ↔ PCB 'Enkoder Göbek Silindiri' Ø3.6 eş merkezli + Sağ ↔ Sağ çakışık (eksenel) → aks çevresinde dönme
    $aks = [double[]]@(0, 0.014445, -0.017693)
    $e1 = Sil $B['Tekerlek'] '' 0.0017 $X $aks -1 1 'Tekerlek saplaması'
    $e2 = Sil $B['PCB'] 'Enkoder Göbek Silindiri' 0.0018 $X $aks -1 1 'PCB enkoder göbek deliği'
    [void](Mate-Ekle 1 2 $false 0 $e1 $e2 'Tekerlek Göbek Ekseni' $B['Tekerlek'] 0)
    [void](Mate-Ekle 0 0 $false 0 (BilDuz $B['Tekerlek'] 'Sağ Düzlem') (AsmDuz 'Sağ Düzlem') 'Tekerlek Eksenel Konum' $B['Tekerlek'] 0)

    # ---- özet
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    Write-Host "mate'ler:`n$([FareMontaj30]::MateListesi($asm))"
    $ext = [Sw]::Get($asm, 'Extension')
    try { Write-Host "GetWhatsWrongCount: $([Sw]::Call($ext, 'GetWhatsWrongCount'))" } catch { Write-Host "GetWhatsWrongCount okunamadı: $_" }
    foreach ($k in @('AltKabuk', 'PCB', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus1', 'YanTus2', 'DPI')) {
        $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }; $sp = Xf-Sapma $B[$k] $tz
        Write-Host ("  {0} | sapma dönme {1:0.######}, öteleme {2:0.####} mm" -f ([Montaj]::Durum($B[$k])), $sp[0], $sp[1])
    }
    $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "kayıt: $s"
    if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $s" }
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
