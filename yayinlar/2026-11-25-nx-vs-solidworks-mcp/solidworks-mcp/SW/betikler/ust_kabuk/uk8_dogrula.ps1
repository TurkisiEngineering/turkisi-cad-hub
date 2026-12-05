# Düzeltme turu 3 kalıcılık denetimi (salt okunur): Üst Kabuk, Sağ Tuş, Sol Tuş diskten açılır, delik tanımları + hacim + hata okunur,
# kaydedilmeden kapatılır (yalnız kendi açtığı; önceden açıksa dokunulmaz).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-B-duzeltme3-dogrula' 3
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    foreach ($p in @(@('Üst Kabuk', @('Arka Insert Delikleri Ø3.2x3.5', 'Ön Insert Delikleri Ø3.2x4', 'Menteşe Pim Delikleri Ø1.8')), @('Sağ Tuş', @('Menteşe Deliği Ø2.0')), @('Sol Tuş', @('Menteşe Deliği Ø2.0')))) {
        $yol = Var-Olan $p[0] 'SLDPRT'; $bas = [IO.Path]::GetFileName($yol); $acik = $false; $cat = $null
        $d = [Sw]::Call($app, 'GetFirstDocument'); while ($d) { $pn = [string][Sw]::Call($d, 'GetPathName'); if ($pn -ieq $yol) { $acik = $true } elseif ([string][Sw]::Call($d, 'GetTitle') -ieq $bas) { $cat = $pn }; $d = [Sw]::Call($d, 'GetNext') }
        if ($cat) { "${bas}: aynı başlıklı başka belge açık, atlandı ($cat)"; continue }
        if ($acik) { "${bas}: önceden açık, atlandı (kalıcılık denetimi için kapalı olmalı)"; continue }
        Ensure-Doc $yol; $doc = $script:doc
        if ([string][Sw]::Call($doc, 'GetPathName') -ine $yol) { throw "yol farklı" }
        $k = [Yuzey]::KesinKutu($doc, 0)
        "$bas (diskten): hacim $('{0:0.###}' -f [Sw]::Hacim($doc)); kesin kutu x $('{0:0.###}…{1:0.###}' -f ($k[0]*1000), ($k[3]*1000)) y $('{0:0.###}…{1:0.###}' -f ($k[1]*1000), ($k[4]*1000)) z $('{0:0.###}…{1:0.###}' -f ($k[2]*1000), ($k[5]*1000)); Revizyon $([Sw]::GetPropResolved((DosyaCpm), 'Revizyon'))"
        foreach ($a in $p[1]) { $f = [Sw]::Call($doc, 'FeatureByName', $a); $dd = [Sw]::Call($f, 'GetDefinition'); "  $a : FastenerSize $([Sw]::Get($dd,'FastenerSize')), Ø$([double][Sw]::Get($dd,'HoleDiameter')*1000) kör $([double][Sw]::Get($dd,'HoleDepth')*1000), $(Uyari $f)" }
        $hk = 0; $f = [Sw]::Call($doc, 'FirstFeature'); while ($f) { if ((Uyari $f) -notmatch 'hata kodu 0, uyarı False') { $hk++ }; $f = [Sw]::Call($f, 'GetNextFeature') }
        "  hatalı/uyarılı unsur: $hk; kirli: $([Sw]::Call($doc,'GetSaveFlag'))"
        if ($bas.Trim() -ne '') { [void][Sw]::Call($app, 'CloseDoc', $bas); "  kaydedilmeden kapatıldı" }
    }
} finally { Birak-Kilit }
