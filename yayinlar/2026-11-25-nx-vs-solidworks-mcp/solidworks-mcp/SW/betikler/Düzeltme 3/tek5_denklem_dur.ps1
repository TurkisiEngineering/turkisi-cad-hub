# Düzeltme turu 3 / Tekerlek (261125-010, tam yolla).
# A) S16 devamı, geometri değişmeden: global Strok 0.9, PlungerBosluk 0.2; UcCap = 2·(EksenY − 13.445 − PlungerBosluk) (uç altı = plunger üstü + boşluk);
#    OlukY = TekerCap/2 + EksenY − 0.6 (oluk derinliği 0.6); TekerSolX = TekerEn/2 (tekerlek simetrisi). Önce/sonra hacim ve kutu aynı.
# B) Görev A2: orta tık dur bileziği, en çok basılan plunger kenarında (x 12.88) iniş = Strok + KenarEk (0.94) olacak kesin rijit dönme denklemi:
#    EgilmeMerkeziX = saplama sol ucu + sokma/2; DurEgim = dur açısı tanjantı; DurBilezikCap = 2·((EksenY − 12.445)·√(1+T²) − (bilezik dış x − EgilmeMerkeziX)·T).
# C) Testler: Strok 1.0, PlungerBosluk 0.3, TekerEn 8, TekerCap 24 → geri. Rapor3 → kaydet → yeniden aç denetimi.
$ErrorActionPreference = 'Stop'
$dd3 = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Düzeltme 3'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-d3-tekerlek' 10
$benimBaslik = $null; $benAcdim = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd3\d3ortak.ps1"
    $script:yol = Var-Olan 'Tekerlek' 'SLDPRT'; if (-not $script:yol) { throw 'Tekerlek dosyası yok' }
    "dosya: $script:yol ($((Get-Item -LiteralPath $script:yol).Length) bayt, $((Get-Item -LiteralPath $script:yol).LastWriteTime))"
    $benAcdim = Belge-Yolla $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    "belge: $benimBaslik (bu betik açtı: $benAcdim); kirli: $([Sw]::Call($doc, 'GetSaveFlag'))"
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0)
    "  önce: hacim {0:0.####}, kutu {1}; özellikler: {2}" -f $V0, (KutuM $K0), (Ozellik-Oku)
    "  mevcut denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    $T = 'Tekerlek Taslağı'
    $gerekli = [ordered]@{ "EksenY@$T" = 14.445; "TekerSolX@$T" = 3.5; "TekerEn@$T" = 7.0; "SaplamaBoy@$T" = 2.45; "OmuzBoy@$T" = 3.64; "SagOmuzBoy@$T" = 0.85
        "AksBoy@$T" = 3.65; "UcBoy@$T" = 5.2; "BilezikBoy@$T" = 0.3; "TekerCap@$T" = 22.0; "UcCap@$T" = 1.6; "DurBilezikCap@$T" = 2.0; 'OlukY@Kavrama Oluğu Taslağı' = 24.845 }
    $eksik = @()
    foreach ($k in $gerekli.Keys) { $v = Deger $k; "  ölçü $k = $v"; if ($null -eq $v -or [math]::Abs($v - $gerekli[$k]) -gt 1e-5) { $eksik += $k } }
    if ($eksik.Count -gt 0) { "EKSİK/FARKLI: $($eksik -join ', ')"; Olcu-Dok @('Tekerlek Taslağı', 'Kavrama Oluğu Taslağı'); throw 'ölçü adları beklenenle uyuşmuyor' }
    if ((Denklem-Indeks 'Strok') -ge 0) { throw 'Strok zaten var (betik yeniden çalıştırılmaz)' }

    # A) geometri değişmeden bağlar
    Denklem-Yaz 'Strok' '"Strok" = 0.9'
    Denklem-Yaz 'PlungerBosluk' '"PlungerBosluk" = 0.2'
    Denklem-Yaz "UcCap@$T" ('"UcCap@{0}" = 2 * ("EksenY@{0}" - 13.445 - "PlungerBosluk")' -f $T)
    Denklem-Yaz 'OlukY@Kavrama Oluğu Taslağı' ('"OlukY@Kavrama Oluğu Taslağı" = "TekerCap@{0}" / 2 + "EksenY@{0}" - 0.6' -f $T)
    Denklem-Yaz "TekerSolX@$T" ('"TekerSolX@{0}" = "TekerEn@{0}" / 2' -f $T)
    Yeniden
    $VA = [Sw]::Hacim($doc); $KA = [Yuzey]::KesinKutu($doc, 0)
    "  A sonrası: hacim {0:0.####} (fark {1:0.######}); kutu {2}; UcCap {3}, OlukY {4}, TekerSolX {5}; hatalı '{6}'" -f $VA, ($VA - $V0), (KutuM $KA), (Deger "UcCap@$T"), (Deger 'OlukY@Kavrama Oluğu Taslağı'), (Deger "TekerSolX@$T"), (Hatali)
    if ([math]::Abs($VA - $V0) -gt 1e-4 -or (Hatali) -ne 'yok') { throw 'A bağları geometriyi değiştirdi' }
    for ($j = 0; $j -lt 6; $j++) { if ([math]::Abs($KA[$j] - $K0[$j]) -gt 1e-8) { throw 'kutu değişti (A)' } }

    # B) dur bileziği
    $Bx = '("TekerEn@{0}" - "TekerSolX@{0}" + "SagOmuzBoy@{0}" + "AksBoy@{0}" + "UcBoy@{0}" + "BilezikBoy@{0}")' -f $T
    $Lc = '(12.88 - "EgilmeMerkeziX")'; $E = '("Strok" + "KenarEk")'
    Denklem-Yaz 'KenarEk' '"KenarEk" = 0.04'
    Denklem-Yaz 'EgilmeMerkeziX' ('"EgilmeMerkeziX" = -("TekerSolX@{0}" + "OmuzBoy@{0}" + "SaplamaBoy@{0}") + ("SaplamaBoy@{0}" - 0.25) / 2' -f $T)
    Denklem-Yaz 'DurEgim' ('"DurEgim" = ({0} - ("EksenY@{1}" - 13.445 - "PlungerBosluk") * ({0} / {2}) ^ 2 / 2) / {2}' -f $E, $T, $Lc)
    Denklem-Yaz "DurBilezikCap@$T" ('"DurBilezikCap@{0}" = 2 * (("EksenY@{0}" - 12.445) * sqr(1 + "DurEgim" ^ 2) - ({1} - "EgilmeMerkeziX") * "DurEgim")' -f $T, $Bx)
    Yeniden; Yeniden
    $bc = Deger "DurBilezikCap@$T"; $VB = [Sw]::Hacim($doc); $KB = [Yuzey]::KesinKutu($doc, 0)
    $hBB = $VA + [math]::PI / 4 * ($bc * $bc - 4.0) * 0.3
    "  B sonrası: DurBilezikCap {0:0.######} (beklenen 2.070910); hacim {1:0.####} (beklenen {2:0.####}); kutu {3}; hatalı '{4}'" -f $bc, $VB, $hBB, (KutuM $KB), (Hatali)
    if ([math]::Abs($bc - 2.070910) -gt 2e-6 -or [math]::Abs($VB - $hBB) -gt 0.002 -or (Hatali) -ne 'yok') { throw 'bilezik denklemi beklenmedik sonuç' }
    for ($j = 0; $j -lt 6; $j++) { if ([math]::Abs($KB[$j] - $K0[$j]) -gt 1e-8) { throw 'kutu değişti (B)' } }

    # C) testler
    function Test([string]$sol, [string]$deger, [string]$geri, [scriptblock]$denet) {
        Denklem-Yaz $sol $deger; Yeniden; Yeniden
        & $denet
        Denklem-Yaz $sol $geri; Yeniden; Yeniden
        $v = [Sw]::Hacim($script:doc); if ([math]::Abs($v - $script:VB) -gt 1e-4) { throw "geri alınamadı ($sol): $v" }
    }
    Test 'Strok' '"Strok" = 1.0' '"Strok" = 0.9' {
        $b = Deger "DurBilezikCap@$T"; $u = Deger "UcCap@$T"; "  Strok 1.0: DurBilezikCap {0:0.######} (beklenen 1.866329), UcCap {1}; hatalı '{2}'" -f $b, $u, (Hatali)
        if ([math]::Abs($b - 1.866329) -gt 2e-6 -or [math]::Abs($u - 1.6) -gt 1e-9) { throw 'Strok testi kaldı' } }
    Test 'PlungerBosluk' '"PlungerBosluk" = 0.3' '"PlungerBosluk" = 0.2' {
        $u = Deger "UcCap@$T"; $b = Deger "DurBilezikCap@$T"; "  PlungerBosluk 0.3: UcCap {0} (beklenen 1.4), DurBilezikCap {1:0.######}; hatalı '{2}'" -f $u, $b, (Hatali)
        if ([math]::Abs($u - 1.4) -gt 1e-9 -or (Hatali) -ne 'yok') { throw 'PlungerBosluk testi kaldı' } }
    Test "TekerEn@$T" ('"TekerEn@{0}" = 8' -f $T) ('"TekerEn@{0}" = 7' -f $T) {
        $k = [Yuzey]::KesinKutu($script:doc, 0); "  TekerEn 8: TekerSolX {0}, kutu {1}, DurBilezikCap {2:0.######}; hatalı '{3}'" -f (Deger "TekerSolX@$T"), (KutuM $k), (Deger "DurBilezikCap@$T"), (Hatali)
        if ([math]::Abs($k[0] * 1000 + 10.09) -gt 1e-6 -or [math]::Abs($k[3] * 1000 - 14.0) -gt 1e-6) { throw 'TekerEn simetri testi kaldı' } }
    $TS = 'TekerCap@' + $T
    $p = [Sw]::Call($doc, 'Parameter', $TS); [void][Sw]::Call($p, 'SetSystemValue3', 0.024, 1, $null); Yeniden
    "  TekerCap 24: OlukY {0} (beklenen 25.845), kutu {1}; hatalı '{2}'" -f (Deger 'OlukY@Kavrama Oluğu Taslağı'), (KutuM ([Yuzey]::KesinKutu($doc, 0))), (Hatali)
    if ([math]::Abs((Deger 'OlukY@Kavrama Oluğu Taslağı') - 25.845) -gt 1e-6) { throw 'OlukY testi kaldı' }
    [void][Sw]::Call($p, 'SetSystemValue3', 0.022, 1, $null); Yeniden
    $VC = [Sw]::Hacim($doc); "  geri (TekerCap 22): hacim {0:0.####}" -f $VC; if ([math]::Abs($VC - $VB) -gt 1e-4) { throw 'TekerCap geri alınamadı' }

    "  son denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    $rap = [Kontrol]::Rapor3($doc, $false, $true); "KONTROL RAPORU:`n$rap"
    "  özellikler: $(Ozellik-Oku)"
    $kk = [Yuzey]::KesinKutu($doc, 0); "  kesin kutu: $(KutuM $kk); hacim {0:0.####}" -f ([Sw]::Hacim($doc))
    $s = [Sw]::SaveChecked($doc, $script:yol, $true); "  $s"; if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt: $s" }
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $null = Belge-Yolla $script:yol; $doc = $script:doc
    "  yeniden açılınca: hacim {0:0.####}, DurBilezikCap {1:0.######}, UcCap {2}, denklem {3}, gövde '{4}', kirli {5}, hatalı '{6}'" -f ([Sw]::Hacim($doc)), (Deger "DurBilezikCap@$T"), (Deger "UcCap@$T"), (Denklemler).Count, ([Sw]::Get((Govdeler)[0], 'Name')), ([Sw]::Call($doc, 'GetSaveFlag')), (Hatali)
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $benimBaslik = $null
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benAcdim -and $benimBaslik -and $benimBaslik.Trim() -ne '' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
