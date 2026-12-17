$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'mengene-p08' 30
try {
    . "$PSScriptRoot\ortak.ps1"
    $asmAd = '261217-012 Havalı Mengene Montajı.SLDASM'; $asmYol = "$klasor\$asmAd"
    $asm = [Sw]::Call($app, 'OpenDoc', $asmYol, 2); [Sw]::Call($app, 'ActivateDoc', $asmAd) | Out-Null
    $mb.Attach($asm)
    $P01 = $mb.Comp($asm, '261217-001 Taban Braketi-1'); $P03 = $mb.Comp($asm, '261217-003 Bağlama Kolu-1')
    $P06 = $mb.Comp($asm, '261217-006 Piston Mili-1'); $P07 = $mb.Comp($asm, '261217-007 Hava Silindiri-1')
    $tum = @{}; foreach ($o in [Sw]::Call($asm, 'GetComponents', $true)) { $n = [Sw]::Get($o, 'Name2'); $tum[$n] = $mb.Xf($mb.Comp($asm, $n)) }
    function Durum([double]$a) {
        $uc = $mb.Pt($P03, 0, 2.182, 3.5662)
        $m = $mb.Pt($P06, 0, 0, 0); $s = $mb.Pt($P07, 0, 0, 0); $w = $mb.Pt($P07, 0, 0, 1)
        $strok = ($m[1] - $s[1]) * ($w[1] - $s[1]) + ($m[2] - $s[2]) * ($w[2] - $s[2])
        $sil = [math]::Atan2($w[1] - $s[1], $w[2] - $s[2]) * 180 / [math]::PI
        return ("açı {0,3}°: kol ucu y {1:0.000} z {2:0.000} | mil pim-muylu {3:0.000} in | silindir eğimi {4:0.00}°" -f $a, $uc[1], $uc[2], $strok, $sil)
    }
    $P05 = $mb.Comp($asm, '261217-005 Yan Bağlantılar-1')
    function KolAci { $a = $mb.Pt($P03, 0, 2.182, -1.62); $b = $mb.Pt($P03, 0, 2.182, -0.37); return [math]::Atan2($b[1] - $a[1], $b[2] - $a[2]) * 180 / [math]::PI }
    Write-Host (Durum 0)
    $mb.MateFlip = $false
    $drv = $mb.AddMate($asm, 6, $mb.CPlane($P05, 'Üst Düzlem'), $mb.CPlane($P01, 'Üst Düzlem'), 0, 'Yan Bağlantı Açısı (geçici)')
    $ok = $mb.SetMateAngle($drv, 1); $cc = $mb.Pt($P05, 0, 3.432, -0.37)
    Write-Host "1° deneme: $ok C z $($cc[2]) kol $(KolAci)"
    if ($cc[2] -gt -0.37) {
        $mb.SetMateAngle($drv, 0) | Out-Null; $mb.DeleteFeature($drv); $mb.MateFlip = $true
        $drv = $mb.AddMate($asm, 6, $mb.CPlane($P05, 'Üst Düzlem'), $mb.CPlane($P01, 'Üst Düzlem'), 0, 'Yan Bağlantı Açısı (geçici)')
        $ok = $mb.SetMateAngle($drv, 1); $cc = $mb.Pt($P05, 0, 3.432, -0.37); Write-Host "ters çevrildi, 1°: C z $($cc[2]) kol $(KolAci)"
        if ($cc[2] -gt -0.37) { throw "geri çekme yönü bulunamadı" }
    }
    $mb.MateFlip = $false
    # kuru geçiş: kol 95°'ye hangi açıda varıyor
    $son = 0; $kayit = @()
    for ($r = 1; $r -le 80; $r += 1) {
        $ok = $mb.SetMateAngle($drv, $r); $h = $mb.MateErrors($asm); $k = KolAci
        if ($h -ne 'mate hatası yok') { Write-Host "yan bağlantı ${r}°: $h"; break }
        $kayit += , @($r, $k); $son = $r
        if ($k -ge 95) { break }
    }
    Write-Host ("kuru geçiş: yan bağlantı 0…{0}°, kol {1:0.0}°" -f $son, (KolAci))
    foreach ($e in $kayit) { if ($e[0] % 5 -eq 0) { Write-Host ("  yan {0,2}° → kol {1:0.0}°" -f $e[0], $e[1]) } }
    [Sw]::Call($asm, 'ShowNamedView2', '', 7) | Out-Null; [Sw]::Call($asm, 'ViewZoomtofit2') | Out-Null; [Sw]::Call($asm, 'ViewZoomout') | Out-Null
    # görüntü geçişi: kol açısı her ~5°'de bir kare
    $i = 0; $hedef = 0
    for ($r = 0; $r -le $son; $r += 1) {
        $mb.SetMateAngle($drv, $r) | Out-Null; $k = KolAci
        if ($k -ge $hedef - 0.5 -or $r -eq $son) {
            [Sw]::Call($asm, 'GraphicsRedraw2') | Out-Null
            Write-Host ((Durum ([math]::Round($k, 1))) + " (yan $r°)")
            $mb.SaveImage($asm, ("$cizik\kareler\k{0:00}.png" -f $i)) | Out-Null; $i++
            while ($hedef -le $k + 0.5) { $hedef += 5 }
        }
    }
    # sıkılı konuma dön, geçici sürücüyü sil
    $mb.SetMateAngle($drv, 0) | Out-Null
    $mb.DeleteFeature($drv)
    [Sw]::Call($asm, 'EditRebuild3') | Out-Null
    $max = 0; foreach ($n in $tum.Keys) { $x = $mb.Xf($mb.Comp($asm, $n)); for ($j = 0; $j -lt 12; $j++) { $d = [math]::Abs($x[$j] - $tum[$n][$j]); if ($j -ge 9) { $d /= 0.0254 }; $max = [math]::Max($max, $d) } }
    Write-Host "sıkılı konuma dönüş, en büyük fark $max"
    Write-Host ($mb.MateErrors($asm))
    Write-Host $mb.TakeLog()
    [Sw]::Call($asm, 'ShowNamedView2', '', 7) | Out-Null; [Sw]::Call($asm, 'ViewZoomtofit2') | Out-Null
    Kaydet-Parca $asm $asmYol
} finally { Birak-Kilit }
