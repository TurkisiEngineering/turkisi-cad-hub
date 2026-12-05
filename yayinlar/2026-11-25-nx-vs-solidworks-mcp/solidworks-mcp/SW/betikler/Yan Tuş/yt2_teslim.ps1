# Yan Tuş 2. betik: kaydet-kapat-aç → atıflı denklemler → malzeme (PET vekil) + özellikler → tasarım amacı testi
# (PimY 14 → 14.5: göbek, ped ve pim deliği birlikte kalkar; geri al) → düzlemleri gizle → Kontrol.Rapor3 → kaydet → ekran görüntüsü → kapat.
# Not: ilk sürümde "ZMerkez" global değişkeniyle ters (flip) ofset düzlemler sürülüyordu; ZMerkez 22.987'de 7 − ZMerkez negatif oldu,
# ters düzlem negatif değeri almadı ve test kaldı (2026-11-26). Düzlemler şartnamedeki gibi Ön Düzlem ofseti kaldı, ZMerkez kaldırıldı.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-yan-tus' 20
$benimBaslik = $null
$scr = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad'
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Yan Tuş\yardim.ps1'
    $script:yol = Var-Olan 'Yan Tuş' 'SLDPRT'; if (-not $script:yol) { throw 'Yan Tuş dosyası yok' }
    $baslik = [IO.Path]::GetFileName($script:yol)
    if ((Acik-Belgeler) -contains $baslik) {
        Use-Doc $baslik
        if ([Sw]::Call($script:doc, 'GetSaveFlag')) { throw "$baslik kaydedilmemiş değişiklik taşıyor; kapatılmadı" }
        [void][Sw]::Call($app, 'CloseDoc', $baslik); "kapatıldı (kayıtlı): $baslik"
    }
    Ensure-Doc $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "belge: $benimBaslik"
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0)

    # Denklemler
    $eqm = [Sw]::Call($doc, 'GetEquationMgr')
    if ([int][Sw]::Call($eqm, 'GetCount') -gt 0) { throw 'denklemler zaten var (yt2 yeniden çalıştırılmaz)' }
    $g = 'Göbek ve Bağlantı Taslağı'
    $liste = @(
        '"NubZ@Kol Nubu Taslağı" = "KolBasZ@Kol Kolu Düzlemi" + "KolEn@Kol" / 2',
        '"DurZ@Kol Durdurucu Taslağı" = "KolBasZ@Kol Kolu Düzlemi"',
        '"DurBoy@Kol Durdurucu Taslağı" = "KolEn@Kol"',
        '"KolAltDuzlemY@Kol Alt Düzlemi" = "KolAltY@Kol Taslağı"',
        "`"PedAltY@Ped Taslağı`" = `"PimY@$g`" + `"BagUstY@$g`"",
        "`"PedSagX@Ped Taslağı`" = `"PimX@$g`"",
        "`"KolSolX@Kol Taslağı`" = `"PimX@$g`"",
        "`"PimDelikX@Ø2 Pim Deliği Konumları`" = `"PimX@$g`"",
        "`"PimDelikY@Ø2 Pim Deliği Konumları`" = `"PimY@$g`""
    )
    foreach ($e in $liste) { $i = [Sw]::Call($eqm, 'Add2', -1, $e, $true); "  [$i] $e"; if ($i -lt 0) { throw "denklem reddedildi: $e" } }
    [void][Sw]::Call($eqm, 'EvaluateAll'); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $V1 = [Sw]::Hacim($doc); "  hacim önce $V0, sonra $V1; hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    if ([math]::Abs($V1 - $V0) -gt 0.01) { throw 'denklemler geometriyi değiştirdi' }

    # Tasarım amacı testi: PimY 14 → 14.5; göbek, ped (PedAltY = PimY + BagUstY) ve pim deliği (PimDelikY) birlikte 0.5 kalkmalı, kol yerinde kalmalı
    function Deger([string]$ad) { return [double][Sw]::Get([Sw]::Call($script:doc, 'Parameter', $ad), 'SystemValue') * 1000 }
    function Yaz([string]$ad, [double]$mm) { $r = [Sw]::Call([Sw]::Call($script:doc, 'Parameter', $ad), 'SetSystemValue3', ($mm / 1000), 1, $null); if ($r -ne 0) { throw "$ad yazılamadı ($r)" }; [void][Sw]::Call($eqm, 'EvaluateAll'); [void][Sw]::Call($script:doc, 'ForceRebuild3', $false) }
    Yaz "PimY@$g" 14.5
    $K1 = [Yuzey]::KesinKutu($doc, 0); $V2 = [Sw]::Hacim($doc)
    $pd = [bool][Sw]::FindCircularEdge($doc, -0.026, 0.0145, -0.001793, 0.001)
    $pa = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -0.01875, -0.030, 0.01875, 0.0, $false); Clear-Sel
    "  PimY=14.5: PedAltY $(Deger 'PedAltY@Ped Taslağı'), PimDelikY $(Deger 'PimDelikY@Ø2 Pim Deliği Konumları'), delik kenarı y 14.5'te $pd, ped alt yüzü y 18.75'te $pa; y {0:0.###} … {1:0.###}; hacim {2:0.###}; gövde {3}; hatalı '{4}'" -f ($K1[1]*1000), ($K1[4]*1000), $V2, @([Sw]::Call($doc, 'GetBodies2', 0, $true)).Count, ([Yuzey]::HataliUnsurlar($doc))
    if (-not $pd -or -not $pa -or [math]::Abs($K1[4] * 1000 - 24.25) -gt 1e-3 -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw 'tasarım amacı testi kaldı' }
    Yaz "PimY@$g" 14
    $K2 = [Yuzey]::KesinKutu($doc, 0); $V3 = [Sw]::Hacim($doc); "  geri: y {0:0.###} … {1:0.###}, hacim {2:0.###}" -f ($K2[1]*1000), ($K2[4]*1000), $V3
    if ([math]::Abs($K2[4] - $K0[4]) -gt 1e-7 -or [math]::Abs($V3 - $V0) -gt 0.01) { throw 'geri alınamadı' }

    # Malzeme + özellikler
    [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'PET')
    $mi = [Sw]::Get($doc, 'MaterialIdName'); "  malzeme: $mi"; if ($mi -notmatch '\|PET\|') { throw "PET atanamadı: $mi" }
    $k = [Yuzey]::KesinKutu($doc, 0)
    $fmt = { param([double]$v) $r = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($r - [math]::Round($r)) -lt 1e-9) { '{0:0}' -f $r } else { ($r.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture)).Replace('.', ',') } }
    $boyut = '{0}x{1}x{2}' -f (& $fmt (($k[3] - $k[0]) * 1000)), (& $fmt (($k[4] - $k[1]) * 1000)), (& $fmt (($k[5] - $k[2]) * 1000))
    "  Boyut: $boyut (kesin kutu $([Yuzey]::KutuMetni($k)))"
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'PLA'), @('Adet', '2'), @('Boyut', $boyut), @('Revizyon', '0'))) { "  özellik $($kv[0]) = $($kv[1]): $([Sw]::SetProp($cpm, $kv[0], $kv[1]))" }
    $konf = [Sw]::Call($doc, 'GetActiveConfiguration'); $kcpm = [Sw]::Get($konf, 'CustomPropertyManager')
    $kn = @([Sw]::Call($kcpm, 'GetNames'))
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if ($kn -contains $ad) { "  konf. düzeyi $ad silindi: $([Sw]::Call($kcpm, 'Delete2', $ad))" } }
    "  konf. Tanım: $([Sw]::Call($kcpm, 'Add3', 'Tanım', 30, 'Fare yan tuşu (ileri/geri, 2 adet aynı parça)', 2))"

    # Ofset düzlemleri gizle
    foreach ($d in @('Kol Düzlemi', 'Ped Düzlemi', 'Kol Kolu Düzlemi', 'Kol Alt Düzlemi')) { Clear-Sel; if (-not [Sw]::SelectById($doc, $d, 'PLANE', $false)) { throw "düzlem yok: $d" }; [void][Sw]::Call($doc, 'BlankRefGeom'); "  gizlendi: $d" }
    Clear-Sel
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)

    $rap = [Kontrol]::Rapor3($doc, $false, $true)
    "KONTROL RAPORU:`n$rap"
    $kk = [Yuzey]::KesinKutu($doc, 0)
    "  kesin kutu: X {0:0.###} / {1:0.###}; Y {2:0.###} / {3:0.###}; Z {4:0.###} / {5:0.###}; hacim {6:0.###}" -f ($kk[0]*1000), ($kk[3]*1000), ($kk[1]*1000), ($kk[4]*1000), ($kk[2]*1000), ($kk[5]*1000), ([Sw]::Hacim($doc))
    "  kütle: $([math]::Round(([Sw]::Call($doc, 'GetMassProperties'))[5] * 1000, 3)) g"
    Kaydet-Denetle

    [void][Sw]::Call($app, 'ActivateDoc', $benimBaslik)
    [void][Sw]::Call($doc, 'ShowNamedView2', '*İzometrik', 7); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\yan_tus_izometrik.png"
    [void][Sw]::Call($doc, 'ShowNamedView2', '*Ön', 1); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\yan_tus_on.png"
    if ([Sw]::Call($doc, 'GetSaveFlag')) { Kaydet-Denetle }
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and $benimBaslik.Trim() -ne '' -and $benimBaslik -like '261125-* Yan Tuş.SLDPRT' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
