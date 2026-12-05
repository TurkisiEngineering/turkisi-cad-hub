# Grup B son denetim: her parçanın ekran görüntüsü (scratchpad), kaydedilmiş mi, kapat → yeniden aç → gövde adları/hacim/kutu → kapat.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-son' 4 20
$gecici = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad'
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    foreach ($ad in @('PCB Referans', 'Tekerlek', 'DPI Tuşu')) {
        $yol = Var-Olan $ad 'SLDPRT'; if (-not $yol) { throw "$ad yok" }
        $baslik = [IO.Path]::GetFileName($yol)
        Ensure-Doc $yol; $doc = $script:doc
        if ([Sw]::Call($doc, 'GetSaveFlag')) { throw "$baslik kaydedilmemiş değişiklik taşıyor" }
        [void][Sw]::Call($app, 'ActivateDoc', $baslik)
        [void][Sw]::Call($doc, 'ClearSelection2', $true); [void][Sw]::Call($doc, 'ShowNamedView2', '*İzometrik', 7); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
        $png = Join-Path $gecici ("grupB_" + ($ad -replace '[^A-Za-z]', '') + '.png')
        try { & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' $png; Write-Host "  ekran: $png" } catch { Write-Host "  ekran alınamadı: $_" }
        if ([Sw]::Call($doc, 'GetSaveFlag')) { throw "$baslik görünüm değişikliğiyle kirlendi" }
        [void][Sw]::Call($app, 'CloseDoc', $baslik)
        Ensure-Doc $yol; $doc = $script:doc
        $adlar = GB-GovdeAdlari
        Write-Host ("{0}: yeniden açıldı; gövde {1}; hacim {2:0.###}; kutu {3}; malzeme {4}" -f $baslik, $adlar.Count, ([Sw]::Hacim($doc)), (GB-KutuMetni), ([Sw]::Get($doc, 'MaterialIdName')))
        if ($adlar.Count -gt 1) { Write-Host "  gövdeler: $($adlar -join ', ')" }
        $cpm = DosyaCpm; Write-Host "  özellikler: HM Malzeme='$([Sw]::GetPropResolved($cpm, 'HM Malzeme'))' Adet='$([Sw]::GetPropResolved($cpm, 'Adet'))' Boyut='$([Sw]::GetPropResolved($cpm, 'Boyut'))' Revizyon='$([Sw]::GetPropResolved($cpm, 'Revizyon'))'"
        $kcpm = [Sw]::Get([Sw]::Call($doc, 'GetActiveConfiguration'), 'CustomPropertyManager'); Write-Host "  Tanım='$([Sw]::GetPropResolved($kcpm, 'Tanım'))'"
        if ($baslik -and ([Sw]::Call($doc, 'GetSaveFlag') -eq $false)) { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "  kapatıldı" } else { Write-Host "  KİRLİ: açık bırakıldı" }
    }
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
