# Kayıt tanısı: Üst Kabuk'u yoluyla aç, salt okunur mu, değişiklik yapmadan SaveChecked dene; sonra kapat (yalnız bu belge).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 3
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $t = UK-Ac; $doc = $script:doc
    "başlık $t; salt okunur $([Sw]::Call($doc, 'IsOpenedReadOnly')); görünüm salt okunur $([Sw]::Call($doc, 'IsOpenedViewOnly')); kirli $([Sw]::Call($doc, 'GetSaveFlag'))"
    "dosya öznitelikleri: $((Get-Item -LiteralPath $script:yol).Attributes)"
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    "hatalı unsurlar: $([Yuzey]::HataliUnsurlar($doc))"
    $s = [Sw]::SaveChecked($doc, $script:yol, $true); "SaveChecked: $s"
    UK-Hata-Kapat
} catch { "HATA: $_"; UK-Hata-Kapat } finally { Birak-Kilit }
