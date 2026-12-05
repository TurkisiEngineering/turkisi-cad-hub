# Üst Kabuk 7. betik: "Ø3.2×4" adlarını "Ø3.2x4" yapar (Kontrol.VarsayilanAd yalnız Latin x'i ölçü eki sayıyor; '×4' varsayılan ad sanıldı),
# alt taslaklar dahil; denklemler ad değişikliğini izliyor mu denetler → Rapor3 → kaydet → kapat.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 3
$eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $baslikUK = UK-Ac; $doc = $script:doc; "belge: $baslikUK"
    $V0 = [Sw]::Hacim($doc)
    foreach ($kok in @('Arka Insert Delikleri Ø3.2', 'Ön Insert Delikleri Ø3.2')) {
        foreach ($ek in @('', ' Konumları', ' Profili')) {
            $eski = "$kok×4$ek"; $yeni = "$kok" + "x4$ek"
            $u = [Sw]::Call($doc, 'FeatureByName', $eski); if (-not $u) { throw "unsur yok: $eski" }
            [Sw]::Set($u, 'Name', $yeni); if ([string][Sw]::Get($u, 'Name') -ne $yeni) { throw "ad verilemedi: $yeni" }
            "  $eski → $yeni"
        }
    }
    $eqm = [Sw]::Call($doc, 'GetEquationMgr'); [void][Sw]::Call($eqm, 'EvaluateAll'); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    for ($i = 0; $i -lt [int][Sw]::Call($eqm, 'GetCount'); $i++) {
        $t = [string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $eqm, @($i))
        if ($t -match 'Delikleri') { "  denklem: $t → $([System.__ComObject].InvokeMember('Value', [Reflection.BindingFlags]::GetProperty, $null, $eqm, @($i)))" }
        if ($t -match '×4') { throw "denklem eski adı taşıyor: $t" }
    }
    $V1 = [Sw]::Hacim($doc); "  hacim $(F '{0:0.000}' $V0) → $(F '{0:0.000}' $V1); hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    if ([math]::Abs($V1 - $V0) -gt 0.01 -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw 'ad değişikliği sonrası sorun' }
    $rap = [Kontrol]::Rapor3($doc, $false, $true)
    "KONTROL RAPORU:`n$rap"
    Kaydet-Denetle
    [void][Sw]::Call($app, 'CloseDoc', $baslikUK); "kapatıldı: $baslikUK"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    UK-Hata-Kapat
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
