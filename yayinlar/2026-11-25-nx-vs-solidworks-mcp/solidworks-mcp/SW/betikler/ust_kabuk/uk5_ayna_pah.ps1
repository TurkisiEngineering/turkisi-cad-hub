# Üst Kabuk 5. betik (şartname §2): U18 Menteşe Aynası → U19 Alt Kenar Pahları 0.4 → Askı Oluğu Giriş Pahı 0.5 (U15 giriş pahı, pah sonda) → kaydet.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 4
$eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $baslikUK = UK-Ac; $doc = $script:doc; "belge: $baslikUK"
    $agac = Unsur-Adlari
    if ($agac -contains 'Menteşe Aynası') { throw 'Menteşe Aynası zaten var (uk5 yeniden çalıştırılmaz)' }
    if ($agac -notcontains 'Kablo Çıkışı') { throw 'uk4 tamamlanmamış' }
    $V = [Sw]::Hacim($doc); "  başlangıç hacmi $(F '{0:0.000}' $V)"

    # U18 Menteşe Aynası: Menteşe Kulağı 1, 2 ve Menteşe Pim Delikleri → sol (Sağ Düzlem); beklenen = sağ taraftaki SW artışları (74.626 + 68.945 − 9.365)
    $fl = @(); foreach ($ad in @('Menteşe Kulağı 1', 'Menteşe Kulağı 2', 'Menteşe Pim Delikleri Ø1.8')) { $u = [Sw]::Call($doc, 'FeatureByName', $ad); if (-not $u) { throw "unsur yok: $ad" }; $fl += $u }
    $ay = [Sw]::MirrorFeatures($doc, 'Sağ Düzlem', $fl); Name-Feature $ay 'Menteşe Aynası'
    $V = Adim 'Menteşe Aynası' $V (74.626 + 68.945 - 9.365) 0.0 0.05 $KUTU39

    # U19 Alt Kenar Pahları 0.4: ağız yüzünün (y 2.4) bütün kapalı kenarları
    Clear-Sel
    $n = [Yuzey]::KapaliKenarSec($doc, 0, -1, 0, -0.0024, $false); "  ağız yüzü kenarları: $n"
    if ($n -lt 10) { throw "ağız yüzü kenar sayısı beklenmedik: $n" }
    $f = [Sw]::Chamfer($doc, 0.0004); Name-Feature $f 'Alt Kenar Pahları 0.4'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Alt Kenar Pahları 0.4', 'AltPah')); $([Sw]::RenameDim($doc, 'D2@Alt Kenar Pahları 0.4', 'AltPahAci'))"
    $V = Adim 'Alt Kenar Pahları 0.4' $V -55 0.4 0 $KUTU39

    # Askı Oluğu Giriş Pahı 0.5: oluk yan yüzlerinin (z −19.393 / −15.993) askı alt yüzüyle (y 10.6) kenarları, X boyunca (x 4.6 … 6.6)
    $n = Kenar-Sec { param($a, $b) ([math]::Abs($a[1] - 10.6) -lt 0.001) -and ([math]::Abs($b[1] - 10.6) -lt 0.001) -and ([math]::Abs($a[2] - $b[2]) -lt 0.001) -and (([math]::Abs($a[2] + 19.393) -lt 0.001) -or ([math]::Abs($a[2] + 15.993) -lt 0.001)) -and ([math]::Abs([math]::Abs($a[0] - $b[0]) - 2.0) -lt 0.001) }
    $sec = [Sw]::Call([Sw]::Get($doc, 'SelectionManager'), 'GetSelectedObjectCount2', -1); "  oluk giriş kenarları: $n (seçili $sec)"
    if ($n -ne 2 -or $sec -ne 2) { throw "oluk giriş kenarı 2 değil ($n / $sec)" }
    $f = [Sw]::Chamfer($doc, 0.0005); Name-Feature $f 'Askı Oluğu Giriş Pahı 0.5'
    "  ölçü: $([Sw]::RenameDim($doc, 'D1@Askı Oluğu Giriş Pahı 0.5', 'OlukPah')); $([Sw]::RenameDim($doc, 'D2@Askı Oluğu Giriş Pahı 0.5', 'OlukPahAci'))"
    $V = Adim 'Askı Oluğu Giriş Pahı 0.5' $V -0.5 0.05 0.02 $KUTU39
    Clear-Sel
    Kaydet-Denetle
    "ağaç (son 4):`n  $(((Agac) | Select-Object -Last 4) -join "`n  ")"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    UK-Hata-Kapat
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
