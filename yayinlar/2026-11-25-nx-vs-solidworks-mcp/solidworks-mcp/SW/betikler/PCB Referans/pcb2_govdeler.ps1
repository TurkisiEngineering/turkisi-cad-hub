# PCB Referans 2/3: yer kaplama gövdeleri (birleştirmesiz, adlı): 6 × D2F gövde + 6 plunger, PMW3360, RP2040, EC10E gövde + göbek, USB başlığı, Dupont fiş.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-pcb2' 5 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $script:yol = Var-Olan 'PCB Referans' 'SLDPRT'; if (-not $script:yol) { throw 'PCB Referans dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc
    if ((Agac).Count -ne 2) { throw "beklenmeyen ağaç: $((Agac) -join ' | ')" }
    $V = [Sw]::Hacim($doc); Write-Host "başlangıç hacmi $V"

    [void](GB-Duzlem 'Kart Düzlemi' 1.595 $false 'Bileşen Düzlemi' 'KartUstOfset' 1 7.445)
    [void](GB-Duzlem 'Bileşen Düzlemi' 5.0 $false 'Plunger Düzlemi' 'D2FGovdeY' 1 12.445)
    [void](GB-Duzlem 'Bileşen Düzlemi' 2.54 $false 'Dupont Düzlemi' 'DupontAltOfset' 1 9.985)

    # Kutu gövde yardımcısı: düzlem, [x0,z0,x1,z1] listesi, y, yükseklik, unsur adı, taslak adı, önekler, gövde adları
    function Kutu-Govde([string]$duzlem, [double]$y, [object[]]$kutular, [double]$h, [string]$unsur, [string[]]$onekler, [string[]]$govdeAdlari) {
        $onceAd = GB-GovdeAdlari; $V0 = [Sw]::Hacim($script:doc)
        GB-Ac $duzlem
        $hedef = @(); $Vb = 0.0
        for ($i = 0; $i -lt $kutular.Count; $i++) {
            $k = $kutular[$i]
            $c = @(@($k[0], $y, $k[1]), @($k[2], $y, $k[1]), @($k[2], $y, $k[3]), @($k[0], $y, $k[3]))
            [void](GB-Dikdortgen $c 'X' 'Z' $onekler[$i] 'En' 'Boy')
            $hedef += , @($govdeAdlari[$i], (($k[0] + $k[2]) / 2), ($y + $h / 2), (($k[1] + $k[3]) / 2))
            $Vb += [math]::Abs(($k[2] - $k[0]) * ($k[3] - $k[1])) * $h
        }
        GB-Kapat "$unsur Taslağı"
        $f = [Yuzey]::EkstruzyonAyri($script:doc, "$unsur Taslağı", $h / 1000, $false, $unsur)
        if ([Yuzey]::SonHata -ne '') { throw "$unsur : $([Yuzey]::SonHata)" }
        GB-UnsurDenetle $f $unsur
        $hAdlari = @{ 'D2F Gövdeleri' = 'D2FGovdeYukseklik'; 'D2F Plungerları' = 'PlungerYukseklik'; 'PMW3360 Sensörü' = 'SensorYukseklik'; 'RP2040' = 'RP2040Yukseklik'; 'EC10E Gövdesi' = 'EC10EYukseklik'; 'USB Başlığı' = 'USBYukseklik'; 'Dupont Fişi' = 'DupontYukseklik' }
        Write-Host "  ölçü: $([Sw]::RenameDim($script:doc, "D1@$unsur", $hAdlari[$unsur]))"
        [void](GB-HacimDenetle ($V0 + $Vb) $unsur 0.05)
        GB-GovdeAdlandir $onceAd $hedef
    }

    $yB = 7.445
    Kutu-Govde 'Bileşen Düzlemi' $yB @(@(-21.95,-26.593,-16.15,-13.793), @(16.15,-26.593,21.95,-13.793), @(8.53,-22.148,14.33,-9.348),
        @(-3.86,-5.313,8.94,0.487), @(-22.91,2.307,-10.11,8.107), @(-22.91,20.087,-10.11,25.887)) 5.0 'D2F Gövdeleri' `
        @('SW1', 'SW2', 'SW3', 'SW4', 'SW5', 'SW6') @('SW1 D2F Gövdesi', 'SW2 D2F Gövdesi', 'SW3 D2F Gövdesi', 'SW4 D2F Gövdesi', 'SW5 D2F Gövdesi', 'SW6 D2F Gövdesi')
    Kutu-Govde 'Plunger Düzlemi' 12.445 @(@(-20.5,-22.663,-17.6,-21.463), @(17.6,-22.663,20.5,-21.463), @(9.98,-18.218,12.88,-17.018),
        @(1.27,-3.863,0.07,-0.963), @(-18.98,3.757,-17.78,6.657), @(-18.98,21.537,-17.78,24.437)) 1.0 'D2F Plungerları' `
        @('SW1P', 'SW2P', 'SW3P', 'SW4P', 'SW5P', 'SW6P') @('SW1 Plunger', 'SW2 Plunger', 'SW3 Plunger', 'SW4 Plunger', 'SW5 Plunger', 'SW6 Plunger')
    Kutu-Govde 'Bileşen Düzlemi' $yB @(, @(-4.55,2.827,4.55,19.027)) 3.3 'PMW3360 Sensörü' @('Sensor') @('PMW3360 Sensörü')
    Kutu-Govde 'Bileşen Düzlemi' $yB @(, @(14.285,12.116,21.285,19.116)) 0.92 'RP2040' @('RP2040') @('RP2040')
    Kutu-Govde 'Bileşen Düzlemi' $yB @(, @(-13.59,-22.493,-9.19,-12.893)) 11.0 'EC10E Gövdesi' @('EC10E') @('EC10E Gövdesi')
    Kutu-Govde 'Bileşen Düzlemi' $yB @(, @(-20.31,27.813,-10.15,30.353)) 8.54 'USB Başlığı' @('USB') @('USB Başlığı')
    Kutu-Govde 'Dupont Düzlemi' 9.985 @(, @(-20.41,27.713,-10.05,30.453)) 14.0 'Dupont Fişi' @('Dupont') @('Dupont Fişi')

    # Encoder göbeği: Sağ Düzlem'e paralel Göbek Düzlemi (x −15.39), Ø5.2, +X'e 8.0
    Clear-Sel; [void][Sw]::SelectById($doc, 'Sağ Düzlem', 'PLANE', $false)
    $gp = [Sw]::OffsetPlane($doc, 0.01539, $true); [Sw]::Set($gp, 'Name', 'Göbek Düzlemi'); Clear-Sel
    [void][Sw]::RenameDim($doc, 'D1@Göbek Düzlemi', 'GobekUcX')
    $gx = ([Sw]::Get([Sw]::Call([Sw]::Call($gp, 'GetSpecificFeature2'), 'Transform'), 'ArrayData'))[9] * 1000
    Write-Host "  Göbek Düzlemi x = $gx"
    if ([math]::Abs($gx + 15.39) -gt 1e-4) { throw "Göbek Düzlemi konumu $gx (beklenen −15.39)" }
    $onceAd = GB-GovdeAdlari; $V0 = [Sw]::Hacim($doc)
    GB-Ac 'Göbek Düzlemi'
    [void](GB-Daire @(-15.39, 14.445, -17.693) 5.2 'Y' 'Z' 'Gobek')
    GB-Kapat 'Encoder Göbeği Taslağı'
    $f = [Yuzey]::EkstruzyonAyri($doc, 'Encoder Göbeği Taslağı', 0.008, $false, 'Encoder Göbeği')
    if ([Yuzey]::SonHata -ne '') { throw "Encoder Göbeği: $([Yuzey]::SonHata)" }
    GB-UnsurDenetle $f 'Encoder Göbeği'
    [void][Sw]::RenameDim($doc, 'D1@Encoder Göbeği', 'GobekBoy')
    [void](GB-HacimDenetle ($V0 + [math]::PI * 2.6 * 2.6 * 8.0) 'Encoder Göbeği' 0.05)
    GB-GovdeAdlandir $onceAd @(, @('Encoder Göbeği', -11.39, 14.445, -17.693))
    $gb = (GB-Govdeler) | Where-Object { [Sw]::Get($_, 'Name') -eq 'Encoder Göbeği' }
    $bx = [Sw]::Call($gb, 'GetBodyBox'); Write-Host ("  göbek x {0:0.###}…{1:0.###}" -f ($bx[0]*1000), ($bx[3]*1000))
    if ([math]::Abs($bx[0]*1000 + 15.39) -gt 1e-3 -or [math]::Abs($bx[3]*1000 + 7.39) -gt 1e-3) { throw 'göbek yanlış yönde' }

    GB-KutuDenetle @(-24.892, 5.85, -30.861, 24.892, 23.985, 30.861) 'Yer kaplamaları'
    Write-Host "  gövde sayısı $((GB-Govdeler).Count)"
    Kaydet
    Write-Host "  ağaç: $((Agac) -join ' | ')"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    try { $bb = [string][Sw]::Call($script:doc, 'GetTitle'); if ($bb -like '261125-* PCB Referans*') { try { [void][Sw]::Call($script:doc, 'InsertSketch2', $true) } catch {}; [void][Sw]::Call($app, 'CloseDoc', $bb); Write-Host "kaydedilmemiş değişikliklerle '$bb' kapatıldı (disk sürümü korunur)" } } catch {}
    throw } finally { Birak-Kilit }
