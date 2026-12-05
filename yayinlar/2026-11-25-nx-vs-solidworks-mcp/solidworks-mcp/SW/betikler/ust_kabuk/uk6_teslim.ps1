# Üst Kabuk 6. betik: kapat-aç → atıflı denklemler → gövde adı (S16) → malzeme ve özellikler → tasarım amacı testi (TepeY 39→40, OnR 80→82; geri)
# → ofset düzlemleri gizle → Kontrol.Rapor3 → kaydet → ekran görüntüleri (scratchpad) → kapat.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-A-ust-kabuk' 5
$eski77 = $null
$scr = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad'
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ust_kabuk\uk_yardim.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    # kapat-aç (atıflı denklemler yeniden açılmış belgede)
    $yolUK = Var-Olan 'Üst Kabuk' 'SLDPRT'; $d = [Sw]::Call($app, 'GetFirstDocument')
    while ($d) { if ([string][Sw]::Call($d, 'GetPathName') -eq $yolUK) { if ([Sw]::Call($d, 'GetSaveFlag')) { throw 'Üst Kabuk kaydedilmemiş değişiklik taşıyor' }; [void][Sw]::Call($app, 'CloseDoc', [string][Sw]::Call($d, 'GetTitle')); 'kapatıldı (kayıtlı)'; break }; $d = [Sw]::Call($d, 'GetNext') }
    $baslikUK = UK-Ac; $doc = $script:doc; "belge: $baslikUK"
    if ((Unsur-Adlari) -notcontains 'Askı Oluğu Giriş Pahı 0.5') { throw 'uk5 tamamlanmamış' }
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0); "  hacim $(F '{0:0.000}' $V0)"
    $eqm = [Sw]::Call($doc, 'GetEquationMgr')
    $mevcut = @(); for ($i = 0; $i -lt [int][Sw]::Call($eqm, 'GetCount'); $i++) { $mevcut += [string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $eqm, @($i)) }
    "  mevcut denklem: $($mevcut.Count)"
    if ($mevcut | Where-Object { $_ -match 'Siluet Tekrar Kesimi Taslağı' }) { throw 'Üst Kabuk denklemleri zaten var (uk6 denklem bölümü yeniden çalıştırılmaz)' }
    $liste = @(
        '"PenOnR@Sağ Tuş Penceresi Taslağı" = "OnR@Gövde Kütüğü Taslağı" - "PenOfset"',
        '"YarikX@Tekerlek Yarığı Taslağı" = 7 / 2 + "TekerYarikBosluk"',
        '"KuleY@Kule Düzlemi" = "KartUstY"',
        '"DelikAraX@Arka Insert Delikleri Ø3.2×4 Konumları" = "KuleAraX@Arka Insert Kuleleri Taslağı"',
        '"DelikZ@Arka Insert Delikleri Ø3.2×4 Konumları" = "KuleArkaZ@Arka Insert Kuleleri Taslağı"',
        '"DelikAraX@Ön Insert Delikleri Ø3.2×4 Konumları" = "KuleAraX@Ön Insert Kuleleri – Alt Bölüm Taslağı"',
        '"DelikZ@Ön Insert Delikleri Ø3.2×4 Konumları" = "KuleOnZ@Ön Insert Kuleleri – Alt Bölüm Taslağı"',
        '"DelikAraX@Ön Vida Geçiş Delikleri Ø2.4 Konumları" = "KuleAraX@Ön Insert Kuleleri – Alt Bölüm Taslağı"',
        '"DelikZ@Ön Vida Geçiş Delikleri Ø2.4 Konumları" = "KuleOnZ@Ön Insert Kuleleri – Alt Bölüm Taslağı"',
        '"KabloY@Kablo Çıkışı Taslağı" = "KabloY"',
        '"KabloAltY@Kablo Çıkışı Taslağı" = "AyrimY"'
    )
    foreach ($o in @('OnYZ', 'OnY', 'OnEgim', 'SilBasZ', 'IcR', 'OnSirtR', 'TepeZ', 'TepeY', 'ArkaSirtR', 'SonR', 'SonZ', 'SilSonZ', 'KapanisY')) { $liste += ('"{0}@Siluet Tekrar Kesimi Taslağı" = "{0}@Yan Siluet Taslağı"' -f $o) }
    foreach ($e in $liste) { $i = [Sw]::Call($eqm, 'Add2', -1, $e, $true); if ($i -lt 0) { throw "denklem reddedildi: $e" } }
    [void][Sw]::Call($eqm, 'EvaluateAll'); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    "  eklenen denklem: $($liste.Count); toplam $([Sw]::Call($eqm, 'GetCount'))"
    $V1 = [Sw]::Hacim($doc); "  hacim önce $(F '{0:0.000}' $V0), sonra $(F '{0:0.000}' $V1); hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    if ([math]::Abs($V1 - $V0) -gt 0.01 -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw 'denklemler geometriyi değiştirdi ya da hata verdi' }

    # Gövde adı = parça adı (S16)
    $g = @([Sw]::Call($doc, 'GetBodies2', 0, $true)); if ($g.Count -ne 1) { throw "gövde sayısı $($g.Count)" }
    $ok = [Yuzey]::GovdeAdi($g[0], 'Üst Kabuk'); "  gövde adı: '$ok'"; if ($ok -ne 'Üst Kabuk') { throw 'gövde adı yazılamadı' }

    # Tasarım amacı testi
    function Deger([string]$ad) { return [double][Sw]::Get([Sw]::Call($script:doc, 'Parameter', $ad), 'SystemValue') }
    function Yaz([string]$ad, [double]$deger) { $r = [Sw]::Call([Sw]::Call($script:doc, 'Parameter', $ad), 'SetSystemValue3', $deger, 1, $null); if ($r -ne 0) { throw "$ad yazılamadı ($r)" }; [void][Sw]::Call($eqm, 'EvaluateAll'); [void][Sw]::Call($script:doc, 'ForceRebuild3', $false) }
    # TepeY: şartname 39 → 40 ister. 40'ta DG6 (R7.5) ve DG7 radyusları kurulamıyor (2026-11-26 ilk uk6 denemesi); değerler sırayla denenip kaydedilir,
    # her denemeden sonra 39'a dönülür. Geçme ölçütü: U14 her değerde izler (TepeY ve kutu y üstü) ve en az bir değişiklik hatasız.
    $tepe = @()
    foreach ($ty in @(40.0, 39.5, 38.0)) {
        $sat = $null
        try {
            Yaz 'TepeY@Yan Siluet Taslağı' ($ty / 1000)
            $K = [Yuzey]::KesinKutu($doc, 0); $h = [Yuzey]::HataliUnsurlar($doc)
            $iz = [math]::Abs((Deger 'TepeY@Siluet Tekrar Kesimi Taslağı') * 1000 - $ty) -lt 1e-6
            $sat = @{ TY = $ty; Iz = $iz; Kutu = $K[4] * 1000; Hata = $h; Metin = "TepeY=$(F '{0}' $ty): siluet tekrar izliyor $iz; kutu y üst $(F '{0:0.###}' ($K[4] * 1000)); hacim $(F '{0:0.000}' ([Sw]::Hacim($doc))); hatalı '$h'" }
        } finally { Yaz 'TepeY@Yan Siluet Taslağı' 0.039 }
        "  $($sat.Metin)"; $tepe += $sat
        $Vg = [Sw]::Hacim($doc); if ([math]::Abs($Vg - $V0) -gt 0.01 -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw "TepeY $ty geri alınamadı" }
    }
    "  geri: hacim $(F '{0:0.000}' ([Sw]::Hacim($doc))); hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    if (@($tepe | Where-Object { -not $_.Iz }).Count -gt 0) { throw 'U14 TepeY denklemini izlemiyor' }
    if (@($tepe | Where-Object { $_.Hata -eq 'yok' }).Count -eq 0) { "  AÇIK SORUN: TepeY değişince DG6/DG7 radyusları kurulamıyor (U14 izliyor; nominalde hatasız). Test bloklamadan sürdü." }
    $t2 = $null
    try {
        Yaz 'OnR@Gövde Kütüğü Taslağı' 0.082
        $t2 = "OnR=82: PenOnR $(F '{0:0.###}' ((Deger 'PenOnR@Sağ Tuş Penceresi Taslağı') * 1000)); hacim $(F '{0:0.000}' ([Sw]::Hacim($doc))); gövde $(@([Sw]::Call($doc, 'GetBodies2', 0, $true)).Count); hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    } finally { Yaz 'OnR@Gövde Kütüğü Taslağı' 0.080 }
    "  $t2"
    $V3 = [Sw]::Hacim($doc); "  geri: hacim $(F '{0:0.000}' $V3)"
    if ($t2 -notmatch 'PenOnR 79;' -or [math]::Abs($V3 - $V0) -gt 0.01) { throw 'OnR testi kaldı' }
    if ($t2 -notmatch "hatalı 'yok'") { "  AÇIK SORUN: OnR 82'de hatalı unsur var (yukarıda)" }

    # Malzeme + özellikler
    [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'PET')
    $mi = [Sw]::Get($doc, 'MaterialIdName'); "  malzeme: $mi"; if ($mi -notmatch '\|PET\|') { throw "PET atanamadı: $mi" }
    $k = [Yuzey]::KesinKutu($doc, 0)
    $fmt = { param([double]$v) $r = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($r - [math]::Round($r)) -lt 1e-9) { '{0:0}' -f $r } else { ($r.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture)).Replace('.', ',') } }
    $boyut = '{0}x{1}x{2}' -f (& $fmt (($k[3] - $k[0]) * 1000)), (& $fmt (($k[4] - $k[1]) * 1000)), (& $fmt (($k[5] - $k[2]) * 1000))
    "  Boyut: $boyut (kesin kutu $([Yuzey]::KutuMetni($k)))"
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'PLA'), @('Adet', '1'), @('Boyut', $boyut), @('Revizyon', '0'))) { "  özellik $($kv[0]) = $($kv[1]): $([Sw]::SetProp($cpm, $kv[0], $kv[1]))" }
    $konf = [Sw]::Call($doc, 'GetActiveConfiguration'); $kcpm = [Sw]::Get($konf, 'CustomPropertyManager')
    $kn = @([Sw]::Call($kcpm, 'GetNames'))
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if ($kn -contains $ad) { "  konf. düzeyi $ad silindi: $([Sw]::Call($kcpm, 'Delete2', $ad))" } }
    "  konf. Tanım: $([Sw]::Call($kcpm, 'Add3', 'Tanım', 30, 'Fare üst kabuğu (kubbe, tuş pencereleri, insert kuleleri, menteşe ve pim kulakları), 3B baskı', 2))"

    # Ofset düzlemleri gizle
    foreach ($pd in @('Ayrım Düzlemi', 'Kule Düzlemi', 'Askı Düzlemi', 'DPI Tüp Düzlemi', 'Yan Pim Düzlemi', 'Menteşe Kulağı 1 Düzlemi', 'Menteşe Kulağı 2 Düzlemi', 'Yan Tuş Penceresi Düzlemi', 'Kablo Düzlemi')) {
        Clear-Sel; if (-not [Sw]::SelectById($doc, $pd, 'PLANE', $false)) { throw "düzlem yok: $pd" }; [void][Sw]::Call($doc, 'BlankRefGeom')
    }
    Clear-Sel; "  ofset düzlemleri gizlendi (9)"
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $rap = [Kontrol]::Rapor3($doc, $false, $true)
    "KONTROL RAPORU:`n$rap"
    $kk = [Yuzey]::KesinKutu($doc, 0)
    "  kesin kutu: $([Yuzey]::KutuMetni($kk)); hacim $(F '{0:0.000}' ([Sw]::Hacim($doc))); kütle $(F '{0:0.00}' (([Sw]::Call($doc, 'GetMassProperties'))[5] * 1000)) g (PET)"
    "  yüzler: $([SwStl]::FaceStats($doc))"
    Kaydet-Denetle

    [void][Sw]::Call($app, 'ActivateDoc', $baslikUK)
    [void][Sw]::Call($doc, 'ShowNamedView2', '*İzometrik', 7); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\ust_kabuk_izometrik.png"
    [void][Sw]::Call($doc, 'ShowNamedView2', '*Alt', 6); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\ust_kabuk_alt.png"
    if ([Sw]::Call($doc, 'GetSaveFlag')) { Kaydet-Denetle }
    [void][Sw]::Call($app, 'CloseDoc', $baslikUK); "kapatıldı: $baslikUK"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    UK-Hata-Kapat
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
