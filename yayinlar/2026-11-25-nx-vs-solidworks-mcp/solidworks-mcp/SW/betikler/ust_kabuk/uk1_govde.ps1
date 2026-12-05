# Üst Kabuk 1. betik (şartname §2 sürüm 3.1): U0 Dış Gövde (Dis-Govde, Et 2.0, SirtR 7.5) → U1 Sağ Tuş Penceresi → U1b Tuş Penceresi Aynası
# → U2 Tekerlek Yarığı → kod al + kaydet (aynı kilitli betikte).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 6
$benimBaslik = $null; $kaydedildi = $false; $eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $var = Var-Olan 'Üst Kabuk' 'SLDPRT'
    if ($var) { throw "Üst Kabuk zaten var: $var (uk1 yeniden çalıştırılmaz)" }
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $once = Acik-Belgeler; "açık belgeler: $($once -join ' | ')"
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); if (-not $doc) { throw 'yeni parça açılamadı' }
    $script:doc = $doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "yeni belge: $benimBaslik"
    if ([string]::IsNullOrWhiteSpace($benimBaslik) -or ($once -contains $benimBaslik)) { throw "başlık şüpheli: '$benimBaslik'" }

    # U0 Dış Gövde
    $t0 = Get-Date
    $dgs = Dis-Govde -Et 2.0 -Onek ''
    "  Dis-Govde $([math]::Round(((Get-Date) - $t0).TotalSeconds,1)) sn; hacim $(F '{0:0.00}' $dgs.Hacim) (dolu $(F '{0:0.00}' $dgs.HacimDolu)); $($dgs.KutuMetni)"
    if ([math]::Abs($dgs.Hacim - 27882.14) -gt 2 -or [math]::Abs($dgs.HacimDolu - 190174.75) -gt 2) { throw 'Dış Gövde hacmi deneme parçasından farklı' }
    $V = Adim-Denetle 'Kabuk' 27882.14 2 $KUTU39

    $sg = Taslak-Segmentleri 'Gövde Kütüğü Taslağı'
    $adOn = Yay-Adi $sg 0 32; $adKoseR = Yay-Adi $sg 17.048 -32.795
    $adYanR = ($sg | Where-Object { $_.Tip -eq 0 -and -not $_.Yapi -and $_.Bas[0] -gt 25 -and $_.Son[0] -gt 25 } | Select-Object -First 1).Ad
    "  kontur segmentleri: ön yay $adOn, sağ köşe $adKoseR, sağ yan $adYanR"
    if (-not $adYanR) { throw 'sağ yan doğru bulunamadı' }

    # U1 Sağ Tuş Penceresi (Üst Düzlem, iki yön tümünden) [SAPMA 1]
    Open-SketchOnPlane 'Üst Düzlem'
    $y = 0.0
    $c1 = @(0, 32); $ck = @(17.047942, -32.794812)
    $ux = 0.254450; $uz = -0.967087; $nx = [math]::Cos(1.5 * [math]::PI / 180); $nz = -[math]::Sin(1.5 * [math]::PI / 180)
    $pIcOn = @(7.6, $y, (32 - [math]::Sqrt(77 * 77 - 7.6 * 7.6)))
    $pOnKose = @((77 * $ux), $y, (32 + 77 * $uz))
    $pKoseYan = @(($ck[0] + 10 * $nx), $y, ($ck[1] + 10 * $nz))
    $cl = 32 + $nz * 42 - 3; $xArka = ($cl - $nz * 20.35) / $nx
    $pYanArka = @($xArka, $y, 20.35); $pArkaIc = @(7.6, $y, 20.35)
    DB $true
    $aOn = Sk-Yay $pIcOn $pOnKose (YayOrtaXZ 0 32 77 $pIcOn $pOnKose $y)
    $aKose = Sk-Yay $pOnKose $pKoseYan (YayOrtaXZ $ck[0] $ck[1] 10 $pOnKose $pKoseYan $y)
    $lYan = Sk-Cizgi $pKoseYan $pYanArka
    $lArka = Sk-Cizgi $pYanArka $pArkaIc
    $lIc = Sk-Cizgi $pArkaIc $pIcOn
    DB $false
    Bagla $aOn $aKose; Bagla $aKose $lYan; Bagla $lYan $lArka; Bagla $lArka $lIc; Bagla $lIc $aOn
    HV $lArka; HV $lIc
    Dis-Iliski $aOn "$adOn@Gövde Kütüğü Taslağı" 'sgCONCENTRIC'
    Dis-Iliski $aKose "$adKoseR@Gövde Kütüğü Taslağı" 'sgCONCENTRIC'
    Dis-Iliski $lYan "$adYanR@Gövde Kütüğü Taslağı" 'sgPARALLEL'
    Iliski @($aOn, $aKose) 'sgTANGENT'; Iliski @($aKose, $lYan) 'sgTANGENT'
    "  ilişkiler sonrası durum: $(Sk-Status)"
    $null = Olcu @($aOn) 'a' @(14, $y, -52) 77 'PenOnR'
    $null = Olcu @((BasN $lIc), 'ORIGIN') (Eksen-Tur 'X') @(4, $y, 26) 7.6 'PenIcX'
    $null = Olcu @((BasN $lArka), 'ORIGIN') (Eksen-Tur 'Z') @(34, $y, 10) 20.35 'PenArkaZ'
    $st = Sk-Status; "  Sağ Tuş Penceresi Taslağı durumu: $st"
    foreach ($kd in @(@($aKose, 'köşe'), @($lYan, 'yan'))) { $m = Nokta-Model (BasN $kd[0]); $m2 = Nokta-Model (SonN $kd[0]); "    $($kd[1]) uçları: $(F '({0:0.###}; {1:0.###}) ({2:0.###}; {3:0.###})' $m[0] $m[2] $m2[0] $m2[2])" }
    "    köşe yayı R: $(F '{0:0.####}' ([double][Sw]::Call($aKose, 'GetRadius') * 1000))"
    if ($st -ne 3) { throw "Sağ Tuş Penceresi Taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Sağ Tuş Penceresi Taslağı'
    $f1 = [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01); Name-Feature $f1 'Sağ Tuş Penceresi'
    $V = Adim 'Sağ Tuş Penceresi' $V (-$BEK.U1) 0.06 5 $KUTU39

    # U1b Tuş Penceresi Aynası (Sağ Düzlem) [SAPMA 1, ONAY 21]
    $ay = [Sw]::MirrorFeatures($doc, 'Sağ Düzlem', @($f1)); Name-Feature $ay 'Tuş Penceresi Aynası'
    $V = Adim 'Tuş Penceresi Aynası' $V (-$BEK.U1b) 0.06 5 $KUTU39

    # U2 Tekerlek Yarığı (Üst Düzlem, iki yön tümünden; simetrik tek kesim) [SAPMA 1]
    Open-SketchOnPlane 'Üst Düzlem'
    $r = Dikdortgen @(-4.1, 0, -28.9) @(4.1, 0, -28.9) @(4.1, 0, -9.7) @(-4.1, 0, -9.7)
    $hzX = Eksen-Tur 'X'; $hizaX = if ($hzX -eq 'h') { 'sgVERTICALPOINTS2D' } else { 'sgHORIZONTALPOINTS2D' }
    Iliski @($r.M, 'ORIGIN') $hizaX
    $null = Olcu @((SonN $r.L[0]), 'ORIGIN') $hzX @(8, 0, -33) 4.1 'YarikX'
    $null = Olcu @((BasN $r.L[0]), 'ORIGIN') (Eksen-Tur 'Z') @(-9, 0, -20) 28.9 'YarikOnZ'
    $null = Olcu @((BasN $r.L[2]), 'ORIGIN') (Eksen-Tur 'Z') @(-12, 0, -5) 9.7 'YarikArkaZ'
    $st = Sk-Status; "  Tekerlek Yarığı Taslağı durumu: $st"; if ($st -ne 3) { throw "yarık taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Tekerlek Yarığı Taslağı'
    $f2 = [Sw]::CutTwoDir($doc, 1, 0.01, 1, 0.01); Name-Feature $f2 'Tekerlek Yarığı'
    $V = Adim 'Tekerlek Yarığı' $V (-$BEK.U2) 0.06 3 $KUTU39

    # Kod + kayıt
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod Üst Kabuk.SLDPRT"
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
