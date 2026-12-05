# Üst Kabuk durum dökümü (salt okunur bakış): ağaç, hacim, kesin kutu, gövde; sonra kapatır (değişiklik yoksa).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 3
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $t = UK-Ac; $doc = $script:doc
    $k = [Yuzey]::KesinKutu($doc, 0)
    "başlık $t; kirli $([Sw]::Call($doc, 'GetSaveFlag')); hacim $(F '{0:0.000}' ([Sw]::Hacim($doc))); gövde $(@([Sw]::Call($doc, 'GetBodies2', 0, $true)).Count); kutu $(F 'X {0:0.###}…{1:0.###} Y {2:0.###}…{3:0.###} Z {4:0.###}…{5:0.###}' ($k[0]*1000) ($k[3]*1000) ($k[1]*1000) ($k[4]*1000) ($k[2]*1000) ($k[5]*1000))"
    "hatalı: $([Yuzey]::HataliUnsurlar($doc))"
    "ağaç:`n  $((Agac) -join "`n  ")"
    UK-Hata-Kapat
} catch { "HATA: $_"; UK-Hata-Kapat } finally { Birak-Kilit }
