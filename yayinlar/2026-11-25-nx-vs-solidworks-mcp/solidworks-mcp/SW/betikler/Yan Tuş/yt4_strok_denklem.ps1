# Yan Tuş 4. betik (lider S15, S16): aç (tam yolla) → gövde adı 'Yan Tuş' → global 'Strok' = 0.9, 'PlungerBosluk' = 0.2 →
# KolAltY ve DurYukseklik şartname §6 bağıntısıyla denkleme bağlanır (NubBoy sürücü kalır) → geometri aynı mı →
# Strok 1.0 testi (durdurucu alt yüzü 12.445 + 1.0·5.5/7.62'ye iner mi) → 0.9'a geri → Rapor3 → kaydet (kopya testli) → kapat →
# yeniden aç ve denetle → kapat.
# Bağıntılar (şartname §6, §0.2; §4 T1):
#   nub ucu = plunger üstü 13.445 + PlungerBosluk     → KolAltY = 13.445 + PlungerBosluk + NubBoy
#   durdurucu altı = D2F gövde üstü 12.445 + Strok · (durdurucu dış kenarının pime uzaklığı) / (nub ekseninin pime uzaklığı)
#                  → DurYukseklik = KolAltY − 12.445 − Strok · (PimX − DurX + DurEn) / (PimX − NubX)   (= 5.5 / 7.62)
param([switch]$YalnizOku)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-yan-tus-strok' 20
$benimBaslik = $null; $benAcdim = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $script:yol = Var-Olan 'Yan Tuş' 'SLDPRT'; if (-not $script:yol) { throw 'Yan Tuş dosyası yok' }
    "dosya: $script:yol"

    function Belge-Yolla([string]$yol) {
        $baslik = [IO.Path]::GetFileName($yol); $acik = $false
        $d = [Sw]::Call($script:app, 'GetFirstDocument')
        while ($d) {
            $t = [string][Sw]::Call($d, 'GetTitle'); $p = [string][Sw]::Call($d, 'GetPathName')
            if ($t -ieq $baslik -or $t -ieq [IO.Path]::GetFileNameWithoutExtension($yol)) {
                if ($p -ine $yol) { throw "aynı başlıklı başka belge açık ($p); dokunulmadı" }
                $acik = $true
            }
            $d = [Sw]::Call($d, 'GetNext')
        }
        Ensure-Doc $yol
        $p2 = [string][Sw]::Call($script:doc, 'GetPathName'); if ($p2 -ine $yol) { throw "yanlış belge: $p2" }
        return (-not $acik)
    }
    function Govdeler { $g = [Sw]::Call($script:doc, 'GetBodies2', 0, $true); if ($null -eq $g) { return , @() }; return , @($g) }
    function KutuM($k) { return ('X {0:0.####} … {1:0.####}, Y {2:0.####} … {3:0.####}, Z {4:0.####} … {5:0.####}' -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000)) }
    function Deger([string]$ad) { $p = [Sw]::Call($script:doc, 'Parameter', $ad); if ($null -eq $p) { return $null }; return [double][Sw]::Get($p, 'SystemValue') * 1000 }
    function Denklemler { $em = [Sw]::Call($script:doc, 'GetEquationMgr'); $n = [int][Sw]::Call($em, 'GetCount'); $l = @()
        for ($i = 0; $i -lt $n; $i++) { $l += ('[{0}] {1}  → {2}' -f $i, [System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)), [System.__ComObject].InvokeMember('Value', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i))) }
        return , $l }
    function Yeniden { $em = [Sw]::Call($script:doc, 'GetEquationMgr'); [void][Sw]::Call($em, 'EvaluateAll'); [void][Sw]::Call($script:doc, 'ForceRebuild3', $false) }
    function Hatali { return [string]([Yuzey]::HataliUnsurlar($script:doc)) }

    $benAcdim = Belge-Yolla $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    "belge: $benimBaslik (bu betik açtı: $benAcdim); kirli: $([Sw]::Call($doc, 'GetSaveFlag'))"
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0)
    "  önce: hacim {0:0.####}, kutu {1}, gövde '{2}'" -f $V0, (KutuM $K0), ([Sw]::Get((Govdeler)[0], 'Name'))
    "  mevcut denklemler:"; (Denklemler) | ForEach-Object { "    $_" }

    $GT = 'Göbek ve Bağlantı Taslağı'
    $gerekli = [ordered]@{ "PimX@$GT" = 26.0; 'NubX@Kol Nubu Taslağı' = 18.38; 'NubBoy@Kol Nubu' = 0.5; 'KolAltY@Kol Taslağı' = 14.145
        'DurX@Kol Durdurucu Taslağı' = 22.0; 'DurEn@Kol Durdurucu Taslağı' = 1.5; 'DurYukseklik@Kol Durdurucu' = 1.05; 'KolAltDuzlemY@Kol Alt Düzlemi' = 14.145 }
    $eksik = @()
    foreach ($k in $gerekli.Keys) { $v = Deger $k; "  ölçü $k = $v (beklenen $($gerekli[$k]))"; if ($null -eq $v -or [math]::Abs($v - $gerekli[$k]) -gt 1e-6) { $eksik += $k } }
    if ($eksik.Count -gt 0) {
        "EKSİK/FARKLI ÖLÇÜ: $($eksik -join ', ') — unsur ölçüleri dökülüyor, değişiklik yapılmadı"
        foreach ($u in @('Kol Nubu', 'Kol Nubu Taslağı', 'Kol Durdurucu', 'Kol Durdurucu Taslağı', 'Kol Taslağı')) {
            $f = [Sw]::Call($doc, 'FeatureByName', $u); if (-not $f) { "   $u yok"; continue }
            $dd = [Sw]::Call($f, 'GetFirstDisplayDimension'); while ($dd) { $dm = [Sw]::Call($dd, 'GetDimension'); "   $u : $([Sw]::Get($dm, 'FullName')) = $([double][Sw]::Get($dm, 'SystemValue') * 1000)"; $dd = [Sw]::Call($f, 'GetNextDisplayDimension', $dd) }
        }
        throw 'ölçü adları beklenenle uyuşmuyor'
    }
    if ($YalnizOku) { 'yalnız okuma: bitti'; if ($benAcdim) { [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik" }; $benimBaslik = $null; return }

    # 1) Gövde adı
    $g = Govdeler; if ($g.Count -ne 1) { throw "katı gövde sayısı $($g.Count)" }
    if ([string][Sw]::Get($g[0], 'Name') -ne 'Yan Tuş') { $ok = [Yuzey]::GovdeAdi($g[0], 'Yan Tuş'); "  gövde adı: '$ok'"; if ($ok -ne 'Yan Tuş') { throw 'gövde adı yazılamadı' }; [void][Sw]::Call($doc, 'SetSaveFlag') }

    # 2) Global değişkenler + atıflı denklemler (belge diskten yeni açıldı: taslak.md kuralı)
    $eqm = [Sw]::Call($doc, 'GetEquationMgr')
    $mevcut = Denklemler
    if ($mevcut | Where-Object { $_ -match '"Strok"\s*=' }) { throw 'Strok zaten var (betik yeniden çalıştırılmaz)' }
    $liste = @(
        '"Strok" = 0.9',
        '"PlungerBosluk" = 0.2',
        '"KolAltY@Kol Taslağı" = 13.445 + "PlungerBosluk" + "NubBoy@Kol Nubu"',
        ('"DurYukseklik@Kol Durdurucu" = "KolAltY@Kol Taslağı" - 12.445 - "Strok" * ("PimX@{0}" - "DurX@Kol Durdurucu Taslağı" + "DurEn@Kol Durdurucu Taslağı") / ("PimX@{0}" - "NubX@Kol Nubu Taslağı")' -f $GT)
    )
    foreach ($e in $liste) {
        $i = [int][Sw]::Call($eqm, 'Add2', -1, $e, $true); "  Add2 → $i : $e"
        if ($i -lt 0) { throw "denklem reddedildi: $e" }
    }
    Yeniden
    $V1 = [Sw]::Hacim($doc); $K1 = [Yuzey]::KesinKutu($doc, 0)
    $durY = Deger 'DurYukseklik@Kol Durdurucu'; $beklDur = 14.145 - 12.445 - 0.9 * 5.5 / 7.62
    "  denklemlerden sonra: KolAltY $(Deger 'KolAltY@Kol Taslağı'), NubBoy $(Deger 'NubBoy@Kol Nubu'), DurYukseklik $durY (beklenen {0:0.######}); hacim {1:0.####} (fark {2:0.####}); kutu {3}; hatalı '{4}'" -f $beklDur, $V1, ($V1 - $V0), (KutuM $K1), (Hatali)
    for ($j = 0; $j -lt 6; $j++) { if ([math]::Abs($K1[$j] - $K0[$j]) -gt 1e-8) { throw 'kutu değişti' } }
    if ([math]::Abs($V1 - $V0) -gt 0.01 -or [math]::Abs($durY - $beklDur) -gt 1e-6 -or (Hatali) -ne 'yok') { throw 'denklemler geometriyi beklenmedik biçimde değiştirdi' }
    $altY = 14.145 - $beklDur
    $yuz = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -$altY / 1000, -0.02125, $altY / 1000, 0.005207, $false); Clear-Sel
    "  durdurucu alt yüzü y {0:0.######}'da: {1}" -f $altY, $yuz
    if (-not $yuz) { throw 'durdurucu alt yüzü bulunamadı' }

    # 3) Strok testi: 1.0 → durdurucu 12.445 + 1.0·5.5/7.62'ye iner; nub, kol ve kutu yerinde kalır
    $em = [Sw]::Call($doc, 'GetEquationMgr'); $n = [int][Sw]::Call($em, 'GetCount'); $iS = -1
    for ($i = 0; $i -lt $n; $i++) { if ([string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)) -match '^\s*"Strok"\s*=') { $iS = $i } }
    if ($iS -lt 0) { throw 'Strok denklemi bulunamadı' }
    [void][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::SetProperty, $null, $em, @($iS, '"Strok" = 1.0'))
    Yeniden
    $V2 = [Sw]::Hacim($doc); $K2 = [Yuzey]::KesinKutu($doc, 0); $dur2 = Deger 'DurYukseklik@Kol Durdurucu'
    $bekl2 = 14.145 - 12.445 - 1.0 * 5.5 / 7.62; $alt2 = 14.145 - $bekl2
    $yuz2 = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -$alt2 / 1000, -0.02125, $alt2 / 1000, 0.005207, $false); Clear-Sel
    $nubUc = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -0.013645, -0.01838, 0.013645, 0.005207, $false); Clear-Sel
    $hBekl = $V1 - 1.5 * 4.0 * ($beklDur - $bekl2)
    "  Strok=1.0: Strok değeri $([System.__ComObject].InvokeMember('Value', [Reflection.BindingFlags]::GetProperty, $null, $em, @($iS))), DurYukseklik {0:0.######} (beklenen {1:0.######}), alt yüz y {2:0.######}'da {3}, nub ucu y 13.645'te {4}; hacim {5:0.####} (beklenen {6:0.####}); kutu {7}; hatalı '{8}'" -f $dur2, $bekl2, $alt2, $yuz2, $nubUc, $V2, $hBekl, (KutuM $K2), (Hatali)
    if (-not $yuz2 -or -not $nubUc -or [math]::Abs($dur2 - $bekl2) -gt 1e-6 -or [math]::Abs($V2 - $hBekl) -gt 0.005 -or (Hatali) -ne 'yok') { throw 'Strok testi kaldı' }
    for ($j = 0; $j -lt 6; $j++) { if ([math]::Abs($K2[$j] - $K0[$j]) -gt 1e-8) { throw 'Strok testinde kutu değişti' } }
    [void][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::SetProperty, $null, $em, @($iS, '"Strok" = 0.9'))
    Yeniden
    $V3 = [Sw]::Hacim($doc); $dur3 = Deger 'DurYukseklik@Kol Durdurucu'
    "  geri (Strok 0.9): DurYukseklik {0:0.######}, hacim {1:0.####}" -f $dur3, $V3
    if ([math]::Abs($V3 - $V1) -gt 1e-4 -or [math]::Abs($dur3 - $beklDur) -gt 1e-6) { throw 'Strok geri alınamadı' }

    "  son denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    $rap = [Kontrol]::Rapor3($doc, $false, $true)
    "KONTROL RAPORU:`n$rap"
    $kk = [Yuzey]::KesinKutu($doc, 0); "  kesin kutu: $(KutuM $kk); hacim {0:0.####}; kütle {1:0.###} g" -f ([Sw]::Hacim($doc)), (([Sw]::Call($doc, 'GetMassProperties'))[5] * 1000)
    $s = [Sw]::SaveChecked($doc, $script:yol, $true); "  $s"; if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt: $s" }
    "  kayıt denetimi: dosya $((Get-Item -LiteralPath $script:yol).Length) bayt, katı gövde $((Govdeler).Count)"
    if ($benAcdim) { [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik" }

    # 4) Yeniden aç ve denetle
    $ben2 = Belge-Yolla $script:yol; $doc = $script:doc
    "  yeniden açılınca: gövde '$([Sw]::Get((Govdeler)[0], 'Name'))' ($((Govdeler).Count)), hacim {0:0.####}, DurYukseklik {1:0.######}, KolAltY {2}, denklem {3}, kirli {4}" -f ([Sw]::Hacim($doc)), (Deger 'DurYukseklik@Kol Durdurucu'), (Deger 'KolAltY@Kol Taslağı'), (Denklemler).Count, ([Sw]::Call($doc, 'GetSaveFlag'))
    if ([string][Sw]::Get((Govdeler)[0], 'Name') -ne 'Yan Tuş' -or [math]::Abs([Sw]::Hacim($doc) - $V1) -gt 1e-3) { throw 'yeniden açılınca tutmadı' }
    if ($ben2) { [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik" }
    $benimBaslik = $null
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benAcdim -and $benimBaslik -and $benimBaslik.Trim() -ne '' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
