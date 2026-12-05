# Alt Kabuk 5. betik: tasarım amacı testi (OnR 80→82, DirekAraX 45.72→46; geri al) → düzlemleri gizle → Kontrol.Rapor3 → kaydet → ekran görüntüsü → kapat.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-alt-kabuk' 20
$benimBaslik = $null
$scr = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad'
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
    $script:yol = Var-Olan 'Alt Kabuk' 'SLDPRT'; if (-not $script:yol) { throw 'Alt Kabuk dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "belge: $benimBaslik"
    $V0 = [Sw]::Hacim($doc); "  hacim $V0"
    function Deger([string]$ad) { return [double][Sw]::Get([Sw]::Call($script:doc, 'Parameter', $ad), 'SystemValue') * 1000 }
    function Yaz([string]$ad, [double]$mm) { $r = [Sw]::Call([Sw]::Call($script:doc, 'Parameter', $ad), 'SetSystemValue3', ($mm / 1000), 1, $null); if ($r -ne 0) { throw "$ad yazılamadı ($r)" }; [void][Sw]::Call($script:doc, 'ForceRebuild3', $false) }

    # Test 1: OnR 80 → 82; dudak yayları denklemle izlemeli
    Yaz 'OnR@Taban Taslağı' 82
    "  OnR=82: DisOnR $(Deger 'DisOnR@Dudak Taslağı'), IcOnR $(Deger 'IcOnR@Dudak Taslağı'); hatalı '$([Yuzey]::HataliUnsurlar($doc))'; hacim $([Sw]::Hacim($doc)); kutu $([Yuzey]::KutuMetni([Yuzey]::KesinKutu($doc,0)))"
    if ([math]::Abs((Deger 'DisOnR@Dudak Taslağı') - 79.8) -gt 1e-6 -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw 'Test 1 kaldı' }
    Yaz 'OnR@Taban Taslağı' 80
    $V1 = [Sw]::Hacim($doc); "  geri: hacim $V1"; if ([math]::Abs($V1 - $V0) -gt 0.01) { throw 'Test 1 geri alınamadı' }

    # Test 2: DirekAraX 45.72 → 46; havşa delikleri direklerle birlikte kaymalı
    Yaz 'DirekAraX@Direk Taslağı' 46
    $e = [bool][Sw]::FindCircularEdge($doc, 0.023, 0.0004, 0.028829, 0.0022)
    "  DirekAraX=46: DelikAraX $(Deger 'DelikAraX@M2 Havşa Delikleri Konumları'), havşa kenarı x 23'te $e; hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    if (-not $e -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw 'Test 2 kaldı' }
    Yaz 'DirekAraX@Direk Taslağı' 45.72
    $V1 = [Sw]::Hacim($doc); "  geri: hacim $V1"; if ([math]::Abs($V1 - $V0) -gt 0.01) { throw 'Test 2 geri alınamadı' }

    # Ofset düzlemleri gizle
    foreach ($d in @('Taban Düzlemi', 'Kablo Düzlemi')) { Clear-Sel; if (-not [Sw]::SelectById($doc, $d, 'PLANE', $false)) { throw "düzlem yok: $d" }; [void][Sw]::Call($doc, 'BlankRefGeom'); "  gizlendi: $d" }
    Clear-Sel

    # Radyus/pah ölçüleri (Rapor3'ün ilk turunda adsız çıktı)
    foreach ($rn in @(@('D1@Lens Penceresi Köşe Radyusları R1', 'LensKoseR'), @('D1@Ayak Cebi Köşe Radyusları R2', 'AyakCepKoseR'),
                      @('D1@Tekerlek Cebi Köşe Radyusları R1', 'TekerCepKoseR'), @('D1@Alt Kenar Pahı 0.5', 'AltPah'), @('D2@Alt Kenar Pahı 0.5', 'AltPahAci'))) {
        "  ölçü adı: $([Sw]::RenameDim($doc, $rn[0], $rn[1]))"
    }
    # Kontrol
    $rap = [Kontrol]::Rapor3($doc, $false, $true)
    "KONTROL RAPORU:`n$rap"
    $kk = [Yuzey]::KesinKutu($doc, 0)
    "  kesin kutu: X {0:0.###}…{1:0.###} Y {2:0.###}…{3:0.###} Z {4:0.###}…{5:0.###}; hacim {6:0.###}" -f ($kk[0]*1000), ($kk[3]*1000), ($kk[1]*1000), ($kk[4]*1000), ($kk[2]*1000), ($kk[5]*1000), ([Sw]::Hacim($doc))
    "  kütle: $([math]::Round(([Sw]::Call($doc, 'GetMassProperties'))[5] * 1000, 2)) g"
    Kaydet-Denetle

    # Ekran görüntüleri (scratchpad)
    [void][Sw]::Call($app, 'ActivateDoc', $benimBaslik)
    [void][Sw]::Call($doc, 'ShowNamedView2', '*İzometrik', 7); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\alt_kabuk_izometrik.png"
    [void][Sw]::Call($doc, 'ShowNamedView2', '*Alt', 6); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\alt_kabuk_alt.png"
    if ([Sw]::Call($doc, 'GetSaveFlag')) { Kaydet-Denetle }
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and $benimBaslik.Trim() -ne '' -and $benimBaslik -like '261125-* Alt Kabuk.SLDPRT') {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
