# Bağımsız denetim (salt okunur): 261125-013 Üst Kabuk. Değiştirmez, kaydetmez; yalnız kendi açtığını kaydetmeden kapatır.
param([string]$Cikti = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad')
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit 'denetim:Üst Kabuk' 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    if (-not ('DenetimUk' -as [type])) { Add-Type -Path "$PSScriptRoot\DenetimUk.cs" }
    $yolP = "$proje\261125-013 Üst Kabuk.SLDPRT"
    $out = New-Object System.Text.StringBuilder
    function Y([string]$s) { [void]$out.AppendLine($s); Write-Host $s }
    $baslik = [IO.Path]::GetFileName($yolP)
    $fi = Get-Item -LiteralPath $yolP
    $once = @{ L = $fi.Length; T = $fi.LastWriteTimeUtc }
    Y "=== Üst Kabuk === $yolP"
    Y "dosya: $($fi.Length) bayt, $($fi.LastWriteTime)"
    Y "projede 261125-* dosyaları: $((Get-ChildItem -LiteralPath $proje -File -Filter '261125-*' | ForEach-Object Name) -join '; ')"
    $acikOnce = $false; $catisma = $null
    $d = [Sw]::Call($app, 'GetFirstDocument')
    while ($d) {
        $t = [string][Sw]::Call($d, 'GetTitle'); $pn = [string][Sw]::Call($d, 'GetPathName')
        if ($pn -and ($pn -ieq $yolP)) { $acikOnce = $true }
        elseif ($t -ieq $baslik) { $catisma = $pn }
        $d = [Sw]::Call($d, 'GetNext')
    }
    if ($catisma) { throw "aynı başlıklı başka belge açık: $catisma" }
    Y "önceden açık: $acikOnce"
    Ensure-Doc $yolP
    $doc = $script:doc
    $pn = [string][Sw]::Call($doc, 'GetPathName')
    if ($pn -ine $yolP) { throw "eşlenen belge yolu farklı: $pn" }
    Y "başlık: $([Sw]::Call($doc,'GetTitle')); kirli: $([Sw]::Call($doc,'GetSaveFlag'))"
    $cpm = DosyaCpm
    Y "dosya özellikleri:"
    foreach ($a in @([Sw]::Call($cpm, 'GetNames'))) { if ($a) { Y ("  {0} = '{1}' (ham '{2}')" -f $a, [Sw]::GetPropResolved($cpm, $a), [Sw]::GetPropRaw($cpm, $a)) } }
    $konf = [Sw]::Call($doc, 'GetActiveConfiguration'); $kad = [Sw]::Get($konf, 'Name')
    $kcpm = [System.__ComObject].InvokeMember('CustomPropertyManager', [Reflection.BindingFlags]::GetProperty, $null, [Sw]::Get($doc, 'Extension'), @($kad))
    Y "konfigürasyon '$kad' özellikleri:"
    foreach ($a in @([Sw]::Call($kcpm, 'GetNames'))) { if ($a) { Y ("  {0} = '{1}'" -f $a, [Sw]::GetPropResolved($kcpm, $a)) } }
    Y "konfigürasyon sayısı: $([Sw]::Call($doc,'GetConfigurationCount'))"
    try {
        $pm = New-Object Reflection.ParameterModifier 2; $pm[1] = $true; $args2 = @($kad, '')
        $mn = [System.__ComObject].InvokeMember('GetMaterialPropertyName2', [Reflection.BindingFlags]::InvokeMethod, $null, $doc, $args2, @($pm), $null, $null)
        Y "SW malzemesi: '$mn' veritabanı '$($args2[1])'"
    } catch { Y "SW malzemesi okunamadı: $($_.Exception.Message)" }
    Y "unsur sayısı (GetFeatureCount): $([Sw]::Call($doc,'GetFeatureCount'))"
    Y "--- Agac (tam) ---"; Y ([DenetimUk]::Agac($doc))
    Y "--- Delik tanımları ---"
    $f = [Sw]::Call($doc, 'FirstFeature')
    while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -match 'HoleWzd') { Y "  $([Sw]::Get($f,'Name')): $([Delik]::Tanim2($f))" }; $f = [Sw]::Call($f, 'GetNextFeature') }
    Y "--- Denklemler ---"; Y ([DenetimUk]::Denklemler($doc))
    Y "--- Gövde ---"; Y ([DenetimUk]::GovdeDenetim($doc))
    function KK { $k = [Yuzey]::KesinKutu($doc, 0); return ("X {0:0.####}…{1:0.####} Y {2:0.####}…{3:0.####} Z {4:0.####}…{5:0.####} ({6:0.####} x {7:0.####} x {8:0.####})" -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000), (($k[3]-$k[0])*1000), (($k[4]-$k[1])*1000), (($k[5]-$k[2])*1000)) }
    Y "ÖNCE  KesinKutu: $(KK)"
    Y ("ÖNCE  Hacim (Sw): {0:0.####} mm3; Hacim (Yuzey): {1:0.####}" -f [Sw]::Hacim($doc), [Yuzey]::Hacim($doc))
    $rb = [Sw]::Call($doc, 'ForceRebuild3', $false)
    Y "ForceRebuild3: $rb"
    Y "SONRA KesinKutu: $(KK)"
    Y ("SONRA Hacim (Yuzey): {0:0.####}" -f [Yuzey]::Hacim($doc))
    $hk = @(); $ff = [Sw]::Call($doc, 'FirstFeature'); while ($ff) { $u = Uyari $ff; if ($u -notmatch 'hata kodu 0, uyarı False') { $hk += "$([Sw]::Get($ff,'Name')): $u" }; $ff = [Sw]::Call($ff, 'GetNextFeature') }
    Y ("rebuild sonrası hata/uyarılı unsur: " + $(if ($hk.Count) { $hk -join '; ' } else { 'yok' }))
    $x = 0.67; $z = -2.413
    $isinlar = @(
        @('et tepe x0 z26 asagi', 0, 50, 26, 0, -1, 0),
        @('et on x0 z-40 asagi', 0, 50, -40, 0, -1, 0),
        @('et arka x0 z50 asagi', 0, 50, 50, 0, -1, 0),
        @('et arka x0 z66 asagi', 0, 50, 66, 0, -1, 0),
        @('et yan y5 z0 +X', -40, 5, 0, 1, 0, 0),
        @('et yan y5 z42 +X', -40, 5, 42, 1, 0, 0),
        @('et on y10 x0 +Z', 0, 10, -60, 0, 0, 1),
        @('et arka y15 x0 -Z', 0, 15, 90, 0, 0, -1),
        @('et kosegen (0,20,0) yon (1,1,0)', 0, 20, 0, 1, 1, 0),
        @('et yan y12 z-20 +X (aski)', -40, 12, -20, 1, 0, 0),
        @('pencere ic x15 z0', 15, 50, 0, 0, -1, 0),
        @('pencere ic kenar x7.55 z0', 7.55, 50, 0, 0, -1, 0),
        @('pencere ic kenar x7.65 z0', 7.65, 50, 0, 0, -1, 0),
        @('pencere arka z20.30 x15', 15, 50, 20.30, 0, -1, 0),
        @('pencere arka z20.40 x15', 15, 50, 20.40, 0, -1, 0),
        @('pencere on yay x15 z-43.475', 15, 50, -43.475, 0, -1, 0),
        @('pencere on yay x15 z-43.575', 15, 50, -43.575, 0, -1, 0),
        @('pencere yan x27.86 z0', 27.86, 50, 0, 0, -1, 0),
        @('pencere yan x27.96 z0', 27.96, 50, 0, 0, -1, 0),
        @('sol pencere x-15 z0', -15, 50, 0, 0, -1, 0),
        @('sol pencere x-7.55 z0', -7.55, 50, 0, 0, -1, 0),
        @('sol pencere x-7.65 z0', -7.65, 50, 0, 0, -1, 0),
        @('sol pencere x-27.86 z0', -27.86, 50, 0, 0, -1, 0),
        @('sol pencere x-27.96 z0', -27.96, 50, 0, 0, -1, 0),
        @('yarik orta x0 z-20', 0, 50, -20, 0, -1, 0),
        @('yarik x4.05 z-20', 4.05, 50, -20, 0, -1, 0),
        @('yarik x4.15 z-20', 4.15, 50, -20, 0, -1, 0),
        @('yarik x-4.05 z-20', -4.05, 50, -20, 0, -1, 0),
        @('yarik x-4.15 z-20', -4.15, 50, -20, 0, -1, 0),
        @('yarik on z-28.85', 0, 50, -28.85, 0, -1, 0),
        @('yarik on z-28.95', 0, 50, -28.95, 0, -1, 0),
        @('yarik arka z-9.75', 0, 50, -9.75, 0, -1, 0),
        @('yarik arka z-9.65', 0, 50, -9.65, 0, -1, 0),
        @('insert arka sag eksen yukari', 22.86, 0, 28.829, 0, 1, 0),
        @('insert arka sol eksen yukari', -22.86, 0, 28.829, 0, 1, 0),
        @('insert arka sag r1.55 yukari', 24.41, 0, 28.829, 0, 1, 0),
        @('insert arka sag r1.65 yukari', 24.51, 0, 28.829, 0, 1, 0),
        @('insert on sag eksen asagi', 22.86, 50, -28.829, 0, -1, 0),
        @('insert on sol eksen asagi', -22.86, 50, -28.829, 0, -1, 0),
        @('insert on sag r1.4 asagi (omuz)', 24.26, 50, -28.829, 0, -1, 0),
        @('insert on sag r1.55 asagi', 24.41, 50, -28.829, 0, -1, 0),
        @('insert on sag r1.65 asagi', 24.51, 50, -28.829, 0, -1, 0),
        @('insert on sag r1.15 yukari (gecis)', 24.01, 0, -28.829, 0, 1, 0),
        @('insert on sag r1.25 yukari', 24.11, 0, -28.829, 0, 1, 0),
        @('insert arka sol USB eti y10 z28.829 +X', -40, 10, 28.829, 1, 0, 0),
        @('insert arka sol SW6 eti y10 x-22.86 +Z', -22.86, 10, 20, 0, 0, 1),
        @('insert on sag cent SW2 y10 x-? z-28.829 -X', 40, 10, -28.829, -1, 0, 0),
        @('mentese eksen y33 z18 +X', 0, 33, 18, 1, 0, 0),
        @('mentese eksen y33 z18 -X', 0, 33, 18, -1, 0, 0),
        @('mentese r0.85 y33.85 z18 +X', 0, 33.85, 18, 1, 0, 0),
        @('mentese r0.95 y33.95 z18 +X', 0, 33.95, 18, 1, 0, 0),
        @('mentese r0.95 y33.95 z18 -X', 0, 33.95, 18, -1, 0, 0),
        @('mentese kulak1 dikey x10 z22', 10, 50, 22, 0, -1, 0),
        @('mentese kulak2 dikey x20.5 z22', 20.5, 50, 22, 0, -1, 0),
        @('mentese kulak1 dikey x10 z18', 10, 50, 18, 0, -1, 0),
        @('mentese kulak sol1 dikey x-10 z22', -10, 50, 22, 0, -1, 0),
        @('mentese kulak sol2 dikey x-20.5 z22', -20.5, 50, 22, 0, -1, 0),
        @('mentese kulak1 z boyu y32 x10 +Z', 10, 32, 0, 0, 0, 1),
        @('mentese kulak1 z boyu y36 x10 +Z', 10, 36, 0, 0, 0, 1),
        @('yan pim eksen x-26 y14 +Z', -26, 14, -20, 0, 0, 1),
        @('yan pim r0.85 y14.85 +Z', -26, 14.85, -20, 0, 0, 1),
        @('yan pim r0.95 y14.95 +Z', -26, 14.95, -20, 0, 0, 1),
        @('yan pim kulak on x boyu y14 z-3.4 +X', -40, 16, -3.4, 1, 0, 0),
        @('yan pim kulak orta x boyu y16 z11.7 +X', -40, 16, 11.7, 1, 0, 0),
        @('yan pim kulak arka x boyu y16 z26.9 +X', -40, 16, 26.9, 1, 0, 0),
        @('yan pim kulak dikey x-25 z11.7', -25, 50, 11.7, 0, -1, 0),
        @('aski oluk y15.9 z-17.693 +X', 0, 15.9, -17.693, 1, 0, 0),
        @('aski oluk y16.1 z-17.693 +X', 0, 16.1, -17.693, 1, 0, 0),
        @('aski oluk y12 z-19.3 +X', 0, 12, -19.3, 1, 0, 0),
        @('aski oluk y12 z-19.5 +X', 0, 12, -19.5, 1, 0, 0),
        @('aski oluk y12 z-16.05 +X', 0, 12, -16.05, 1, 0, 0),
        @('aski oluk y12 z-15.9 +X', 0, 12, -15.9, 1, 0, 0),
        @('aski pah y10.8 z-19.6 +X', 0, 10.8, -19.6, 1, 0, 0),
        @('aski pah y11.3 z-19.6 +X', 0, 11.3, -19.6, 1, 0, 0),
        @('aski alt y10.5 z-17.693 +X', 0, 10.5, -20.5, 1, 0, 0),
        @('aski dikey x5.6 z-20.5', 5.6, 50, -20.5, 0, -1, 0),
        @('aski dikey x5.6 z-17.693', 5.6, 50, -17.693, 0, -1, 0),
        @('aski z boyu x5.6 y20 +Z', 5.6, 20, -40, 0, 0, 1),
        @('dpi eksen asagi', $x, 50, $z, 0, -1, 0),
        @('dpi r1.95 asagi', ($x + 1.95), 50, $z, 0, -1, 0),
        @('dpi r2.05 asagi', ($x + 2.05), 50, $z, 0, -1, 0),
        @('dpi r3.15 asagi', ($x + 3.15), 50, $z, 0, -1, 0),
        @('dpi r3.25 asagi', ($x + 3.25), 50, $z, 0, -1, 0),
        @('dpi yatay y20 +X', -20, 20, $z, 1, 0, 0),
        @('kablo eksen +Z', 0, 4.65, 60, 0, 0, 1),
        @('kablo y6.85 +Z', 0, 6.85, 60, 0, 0, 1),
        @('kablo y6.95 +Z', 0, 6.95, 60, 0, 0, 1),
        @('kablo x2.2 y3 +Z', 2.2, 3, 60, 0, 0, 1),
        @('kablo x2.3 y3 +Z', 2.3, 3, 60, 0, 0, 1),
        @('kablo x-2.3 y3 +Z', -2.3, 3, 60, 0, 0, 1),
        @('yan tus pen y21 z0 +X', -40, 21, 0, 1, 0, 0),
        @('yan tus pen y21 z19 +X', -40, 21, 19, 1, 0, 0),
        @('yan tus araliği y21 z10 +X', -40, 21, 10, 1, 0, 0),
        @('yan tus pen y18.2 z0 +X', -40, 18.2, 0, 1, 0, 0),
        @('yan tus pen y18.3 z0 +X', -40, 18.3, 0, 1, 0, 0),
        @('yan tus pen y24.8 z0 +X', -40, 24.8, 0, 1, 0, 0),
        @('yan tus pen y24.9 z0 +X', -40, 24.9, 0, 1, 0, 0),
        @('yan tus pen z-6.1 +X', -40, 21, -6.1, 1, 0, 0),
        @('yan tus pen z-6.2 +X', -40, 21, -6.2, 1, 0, 0),
        @('yan tus pen z26.3 +X', -40, 21, 26.3, 1, 0, 0),
        @('yan tus pen z26.4 +X', -40, 21, 26.4, 1, 0, 0),
        @('sag duvar y21 z0 -X', 40, 21, 0, -1, 0, 0),
        @('alt pah dis y2.5 x-40 z0 +X', -40, 2.5, 0, 1, 0, 0),
        @('alt pah dis y3.0 x-40 z0 +X', -40, 3.0, 0, 1, 0, 0),
        @('kule arka sag dikey x22.86+2.5', 25.36, 0, 28.829, 0, 1, 0),
        @('kule on sag ust bolum x22.86+2.5 asagi', 25.36, 50, -28.829, 0, -1, 0),
        @('kule ag arka sag x29 z28.829 yukari', 29, 0, 28.829, 0, 1, 0),
        @('kule ag on sag x28 z-28.829 yukari', 28, 0, -28.829, 0, 1, 0)
    )
    Y "--- Işınlar ---"
    foreach ($i in $isinlar) { Y ("  [{0}] ({1:0.###},{2:0.###},{3:0.###}) yön ({4},{5},{6}): {7}" -f $i[0], $i[1], $i[2], $i[3], $i[4], $i[5], $i[6], [DenetimUk]::Isin($doc, $i[1], $i[2], $i[3], $i[4], $i[5], $i[6])) }
    Y "--- Yüzler ---"; Y ([DenetimUk]::Yuzler($doc))
    Y "--- Rapor3 ---"; Y ([Kontrol]::Rapor3($doc, $false, $true))
    Y "--- BoyutDenetim ---"; Y ([Kontrol]::BoyutDenetim($doc, $true))
    Y "kirli (sonda): $([Sw]::Call($doc,'GetSaveFlag'))"
    if (-not $acikOnce) {
        if ([string]::IsNullOrWhiteSpace($baslik)) { throw 'boş başlık' }
        [void][Sw]::Call($script:app, 'CloseDoc', $baslik); Y "kapatıldı (kaydedilmeden): $baslik"
    } else { Y "önceden açıktı, açık bırakıldı: $baslik" }
    $fi2 = Get-Item -LiteralPath $yolP
    Y ("dosya sonra: {0} bayt, değişti mi: {1}" -f $fi2.Length, (($fi2.Length -ne $once.L) -or ($fi2.LastWriteTimeUtc -ne $once.T)))
    $dosya = Join-Path $Cikti 'denetim_ust_kabuk.txt'
    [IO.File]::WriteAllText($dosya, $out.ToString(), [Text.UTF8Encoding]::new($true))
    Write-Host "yazıldı: $dosya"
} finally { Birak-Kilit }
