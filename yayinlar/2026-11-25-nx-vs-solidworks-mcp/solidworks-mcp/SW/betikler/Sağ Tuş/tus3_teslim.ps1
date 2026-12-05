# Sağ / Sol Tuş 3. betik: kapat-aç → atıflı denklemler (tuş çizgisi ve dil/bağ OnR'ye; nub ve durdurucu PlungerBosluk / Strok'a; kulak eşleri)
# → gövde adı (S16) → tasarım amacı testleri (Strok 0.9→1.0, PlungerBosluk 0.2→0.3, OnR 80→82; geri) → malzeme ve özellikler
# → ofset düzlemleri gizle → Kontrol.Rapor3 → kaydet → ekran görüntüleri (scratchpad) → kapat.
# Kullanım: powershell -NoProfile -ExecutionPolicy Bypass -File tus3_teslim.ps1 -Taraf Sag|Sol
param([Parameter(Mandatory = $true)][ValidateSet('Sag', 'Sol')][string]$Taraf)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit "fare-tus-$Taraf" 4
$eski77 = $null
$scr = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad'
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $script:Taraf = $Taraf
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Sağ Tuş\tus_yardim.ps1'
    $eski77 = [Yuzey]::SorunNeKapat($app)
    # kapat-aç (atıflı denklemler yeniden açılmış belgede; taslak.md kuralı)
    $yolT = Var-Olan $script:tusAd 'SLDPRT'; $dd = [Sw]::Call($app, 'GetFirstDocument')
    while ($dd) { if ([string][Sw]::Call($dd, 'GetPathName') -eq $yolT) { if ([Sw]::Call($dd, 'GetSaveFlag')) { throw "$($script:tusAd) kaydedilmemiş değişiklik taşıyor" }; [void][Sw]::Call($app, 'CloseDoc', [string][Sw]::Call($dd, 'GetTitle')); 'kapatıldı (kayıtlı)'; break }; $dd = [Sw]::Call($dd, 'GetNext') }
    $baslik = TUS-Ac; $doc = $script:doc; "belge: $baslik"
    if ((Unsur-Adlari) -notcontains 'Üst Dur Dili') { throw 'tus2 tamamlanmamış' }
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0); "  hacim $(F '{0:0.000}' $V0)"
    $eqm = [Sw]::Call($doc, 'GetEquationMgr')
    $mevcut = Denklemler; "  mevcut denklem: $($mevcut.Count)"
    if ($mevcut | Where-Object { $_ -match 'Tuş Çizgisi Kesimi Taslağı' }) { throw 'tuş denklemleri zaten var (tus3 denklem bölümü yeniden çalıştırılmaz)' }
    $GK = 'Gövde Kütüğü Taslağı'; $DK = 'Menteşe Deliği Ø2.0 Konumları'
    $liste = @(
        ('"TusOnR@Tuş Çizgisi Kesimi Taslağı" = "OnR@{0}" - "TusOfset"' -f $GK),
        ('"BagIcR@Üst Dur Bağı Taslağı" = "OnR@{0}" - 4.15' -f $GK),
        ('"BagDisR@Üst Dur Bağı Taslağı" = "OnR@{0}" - 3.55' -f $GK),
        '"DilKokR@Üst Dur Dili Taslağı" = "BagDisR@Üst Dur Bağı Taslağı"',
        ('"DilUcR@Üst Dur Dili Taslağı" = "OnR@{0}" - 2.45' -f $GK),
        '"DilIcX@Üst Dur Dili Taslağı" = "BagIcX@Üst Dur Bağı Taslağı"',
        '"DilDisX@Üst Dur Dili Taslağı" = "BagDisX@Üst Dur Bağı Taslağı"',
        '"NubY@Nub Düzlemi" = 13.445 + "PlungerBosluk"',
        '"NubBoy@Nub" = 21.15 - "NubY@Nub Düzlemi"',
        '"DurX@Strok Durdurucu Taslağı" = "NubX@Nub Taslağı"',
        ('"DurY@Durdurucu Düzlemi" = 12.445 + "Strok" * ("PimZ@{0}" + "DurZ@Strok Durdurucu Taslağı" + "DurCap@Strok Durdurucu Taslağı" / 2) / ("PimZ@{0}" + "NubZ@Nub Taslağı")' -f $DK),
        '"DurBoy@Strok Durdurucu" = 22.25 - "DurY@Durdurucu Düzlemi"'
    )
    foreach ($o in @('KulakOnZ', 'KulakArkaZ', 'KulakAltY', 'KulakUstY')) { $liste += ('"{0}@Menteşe Kulağı Dış Taslağı" = "{0}@Menteşe Kulağı İç Taslağı"' -f $o) }
    $liste += '"KulakKalinlik@Menteşe Kulağı Dış" = "KulakKalinlik@Menteşe Kulağı İç"'
    foreach ($e in $liste) { $i = [Sw]::Call($eqm, 'Add2', -1, $e, $true); if ($i -lt 0) { throw "denklem reddedildi: $e" } }
    [void][Sw]::Call($eqm, 'EvaluateAll'); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    "  eklenen denklem: $($liste.Count); toplam $([Sw]::Call($eqm, 'GetCount'))"
    $V1 = [Sw]::Hacim($doc); "  hacim önce $(F '{0:0.000}' $V0), sonra $(F '{0:0.000}' $V1); hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    "  DurY $(F '{0:0.######}' (Deger 'DurY@Durdurucu Düzlemi')) (beklenen $(F '{0:0.######}' $script:DUR_Y)), NubY $(F '{0:0.######}' (Deger 'NubY@Nub Düzlemi'))"
    if ([math]::Abs($V1 - $V0) -gt 0.01 -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw 'denklemler geometriyi değiştirdi ya da hata verdi' }
    if ([math]::Abs((Deger 'DurY@Durdurucu Düzlemi') - $script:DUR_Y) -gt 1e-6) { throw 'DurY denklemi beklenenden farklı' }

    # Gövde adı = parça adı (S16)
    $g = @([Sw]::Call($doc, 'GetBodies2', 0, $true)); if ($g.Count -ne 1) { throw "gövde sayısı $($g.Count)" }
    $ok = [Yuzey]::GovdeAdi($g[0], $script:tusAd); "  gövde adı: '$ok'"; if ($ok -ne $script:tusAd) { throw 'gövde adı yazılamadı' }

    # Tasarım amacı testleri
    function Esitlik-Yaz([string]$ad, [string]$metin) {
        $n = [int][Sw]::Call($script:eqm, 'GetCount'); $ix = -1
        for ($j = 0; $j -lt $n; $j++) { if ([string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $script:eqm, @($j)) -match ('^\s*"' + [regex]::Escape($ad) + '"\s*=')) { $ix = $j } }
        if ($ix -lt 0) { throw "global değişken yok: $ad" }
        [void][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::SetProperty, $null, $script:eqm, @($ix, $metin))
        [void][Sw]::Call($script:eqm, 'EvaluateAll'); [void][Sw]::Call($script:doc, 'ForceRebuild3', $false)
    }
    $script:eqm = $eqm
    function Durum { return "hacim $(F '{0:0.0000}' ([Sw]::Hacim($script:doc))); gövde $(@([Sw]::Call($script:doc, 'GetBodies2', 0, $true)).Count); hatalı '$([Yuzey]::HataliUnsurlar($script:doc))'" }
    # (a) Strok 0.9 → 1.0: durdurucu altı 12.445 + 1.0·37/40.063'e iner; nub yerinde
    $bDur = 12.445 + 1.0 * 37 / 40.063; $bdV = -[math]::PI * 1.5 * 1.5 * ($bDur - $script:DUR_Y)
    try {
        Esitlik-Yaz 'Strok' '"Strok" = 1.0'
        $tA = "Strok=1.0: DurY $(F '{0:0.######}' (Deger 'DurY@Durdurucu Düzlemi')) (beklenen $(F '{0:0.######}' $bDur)), DurBoy $(F '{0:0.####}' (Deger 'DurBoy@Strok Durdurucu')), NubY $(F '{0:0.###}' (Deger 'NubY@Nub Düzlemi')); hacim farkı $(F '{0:0.0000}' ([Sw]::Hacim($doc) - $V0)) (beklenen $(F '{0:0.0000}' $bdV)); $(Durum)"
        $okA = ([math]::Abs((Deger 'DurY@Durdurucu Düzlemi') - $bDur) -lt 1e-6) -and ([math]::Abs([Sw]::Hacim($doc) - $V0 - $bdV) -lt 0.01) -and (([Yuzey]::HataliUnsurlar($doc)) -eq 'yok')
    } finally { Esitlik-Yaz 'Strok' '"Strok" = 0.9' }
    "  $tA"; if (-not $okA) { throw 'Strok testi kaldı' }
    # (b) PlungerBosluk 0.2 → 0.3: nub düzlemi 0.1 yukarı, nub üstü (21.15) yerinde → hacim −π·1.25²·0.1
    $bnV = -[math]::PI * 1.25 * 1.25 * 0.1
    try {
        Esitlik-Yaz 'PlungerBosluk' '"PlungerBosluk" = 0.3'
        $tB = "PlungerBosluk=0.3: NubY $(F '{0:0.###}' (Deger 'NubY@Nub Düzlemi')), NubBoy $(F '{0:0.###}' (Deger 'NubBoy@Nub')); hacim farkı $(F '{0:0.0000}' ([Sw]::Hacim($doc) - $V0)) (beklenen $(F '{0:0.0000}' $bnV)); $(Durum)"
        $okB = ([math]::Abs((Deger 'NubY@Nub Düzlemi') - 13.745) -lt 1e-6) -and ([math]::Abs([Sw]::Hacim($doc) - $V0 - $bnV) -lt 0.01) -and (([Yuzey]::HataliUnsurlar($doc)) -eq 'yok')
    } finally { Esitlik-Yaz 'PlungerBosluk' '"PlungerBosluk" = 0.2' }
    "  $tB"; if (-not $okB) { throw 'PlungerBosluk testi kaldı' }
    # (c) OnR 80 → 82: tuş çizgisi ön yayı (TusOnR = OnR − TusOfset) ve dil/bağ yayları izler
    function Yaz([string]$ad, [double]$deger) { $r = [Sw]::Call([Sw]::Call($script:doc, 'Parameter', $ad), 'SetSystemValue3', $deger, 1, $null); if ($r -ne 0) { throw "$ad yazılamadı ($r)" }; [void][Sw]::Call($script:eqm, 'EvaluateAll'); [void][Sw]::Call($script:doc, 'ForceRebuild3', $false) }
    try {
        Yaz "OnR@$GK" 0.082
        $kC = [Yuzey]::KesinKutu($doc, 0)
        $tC = "OnR=82: TusOnR $(F '{0:0.###}' (Deger 'TusOnR@Tuş Çizgisi Kesimi Taslağı')), BagIcR $(F '{0:0.###}' (Deger 'BagIcR@Üst Dur Bağı Taslağı')), DilKokR $(F '{0:0.###}' (Deger 'DilKokR@Üst Dur Dili Taslağı')), DilUcR $(F '{0:0.###}' (Deger 'DilUcR@Üst Dur Dili Taslağı')); kutu $([Yuzey]::KutuMetni($kC)); $(Durum)"
        $okC = ([math]::Abs((Deger 'TusOnR@Tuş Çizgisi Kesimi Taslağı') - 78.65) -lt 1e-6) -and ([math]::Abs((Deger 'DilUcR@Üst Dur Dili Taslağı') - 79.55) -lt 1e-6) -and ((Durum) -match "gövde 1; hatalı 'yok'")
    } finally { Yaz "OnR@$GK" 0.080 }
    "  $tC"; if (-not $okC) { "  AÇIK SORUN: OnR 82 testi beklenen gibi değil (yukarıda)" }
    $V3 = [Sw]::Hacim($doc); "  geri: hacim $(F '{0:0.000}' $V3); hatalı '$([Yuzey]::HataliUnsurlar($doc))'"
    if ([math]::Abs($V3 - $V0) -gt 0.01 -or ([Yuzey]::HataliUnsurlar($doc)) -ne 'yok') { throw 'testlerden sonra geri dönülemedi' }

    # Malzeme + özellikler
    [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'PET')
    $mi = [Sw]::Get($doc, 'MaterialIdName'); "  malzeme: $mi"; if ($mi -notmatch '\|PET\|') { throw "PET atanamadı: $mi" }
    $k = [Yuzey]::KesinKutu($doc, 0)
    $fmt = { param([double]$v) $rr = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($rr - [math]::Round($rr)) -lt 1e-9) { '{0:0}' -f $rr } else { ($rr.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture)).Replace('.', ',') } }
    $boyut = '{0}x{1}x{2}' -f (& $fmt (($k[3] - $k[0]) * 1000)), (& $fmt (($k[4] - $k[1]) * 1000)), (& $fmt (($k[5] - $k[2]) * 1000))
    "  Boyut: $boyut (kesin kutu $([Yuzey]::KutuMetni($k)))"
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'PLA'), @('Adet', '1'), @('Boyut', $boyut), @('Revizyon', '0'))) { "  özellik $($kv[0]) = $($kv[1]): $([Sw]::SetProp($cpm, $kv[0], $kv[1]))" }
    $konf = [Sw]::Call($doc, 'GetActiveConfiguration'); $kcpm = [Sw]::Get($konf, 'CustomPropertyManager')
    $kn = @([Sw]::Call($kcpm, 'GetNames'))
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if ($kn -contains $ad) { "  konf. düzeyi $ad silindi: $([Sw]::Call($kcpm, 'Delete2', $ad))" } }
    "  konf. Tanım: $([Sw]::Call($kcpm, 'Add3', 'Tanım', 30, $script:tusTanim, 2))"

    # Ofset düzlemleri gizle
    $pdl = @('Ayrım Düzlemi', 'Nub Düzlemi', 'Durdurucu Düzlemi', 'Menteşe Kulağı İç Düzlemi', 'Menteşe Kulağı Dış Düzlemi', 'Üst Dur Düzlemi')
    foreach ($pd in $pdl) { Clear-Sel; if (-not [Sw]::SelectById($doc, $pd, 'PLANE', $false)) { throw "düzlem yok: $pd" }; [void][Sw]::Call($doc, 'BlankRefGeom') }
    Clear-Sel; "  ofset düzlemleri gizlendi ($($pdl.Count))"
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $rap = [Kontrol]::Rapor3($doc, $false, $true)
    "KONTROL RAPORU:`n$rap"
    $kk = [Yuzey]::KesinKutu($doc, 0)
    "  kesin kutu: $([Yuzey]::KutuMetni($kk)); hacim $(F '{0:0.000}' ([Sw]::Hacim($doc))); kütle $(F '{0:0.000}' (([Sw]::Call($doc, 'GetMassProperties'))[5] * 1000)) g (PET)"
    "  yüzler: $([SwStl]::FaceStats($doc))"
    "  denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    Kaydet-Denetle
    "ağaç:`n  $((Agac) -join "`n  ")"

    $onek = if ($script:SOL) { 'sol_tus' } else { 'sag_tus' }
    [void][Sw]::Call($app, 'ActivateDoc', $baslik)
    [void][Sw]::Call($doc, 'ShowNamedView2', '*İzometrik', 7); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\${onek}_izometrik.png"
    [void][Sw]::Call($doc, 'ShowNamedView2', '*Alt', 6); [void][Sw]::Call($doc, 'ViewZoomtofit2'); [void][Sw]::Call($doc, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\${onek}_alt.png"
    if ([Sw]::Call($doc, 'GetSaveFlag')) { Kaydet-Denetle }
    [void][Sw]::Call($app, 'CloseDoc', $baslik); "kapatıldı: $baslik"
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    TUS-Hata-Kapat
    throw
} finally {
    if ($null -ne $eski77) { try { [Yuzey]::SorunNeGeri($app, $eski77) } catch {} }
    Birak-Kilit
}
