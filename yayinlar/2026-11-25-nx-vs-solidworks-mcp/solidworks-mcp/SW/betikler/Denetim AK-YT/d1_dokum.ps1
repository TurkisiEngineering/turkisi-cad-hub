# Bağımsız denetim (salt okunur): Alt Kabuk ve Yan Tuş. Belgeyi değiştirmez, kaydetmez; yalnız kendi açtığını kapatır.
param([string]$Cikti = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad')
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit 'denetim:Alt Kabuk+Yan Tuş' 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    if (-not ('DenetimAkYt' -as [type])) { Add-Type -Path "$PSScriptRoot\DenetimAkYt.cs" }
    $parcalar = @(
        @{ Ad = 'Alt Kabuk'; Yol = "$proje\261125-008 Alt Kabuk.SLDPRT" },
        @{ Ad = 'Yan Tuş'; Yol = "$proje\261125-011 Yan Tuş.SLDPRT" }
    )
    foreach ($p in $parcalar) {
        $out = New-Object System.Text.StringBuilder
        function Y([string]$s) { [void]$out.AppendLine($s) }
        $baslik = [IO.Path]::GetFileName($p.Yol)
        $acikOnce = (Acik-Belgeler) -contains $baslik
        $fi = Get-Item -LiteralPath $p.Yol
        Y "=== $($p.Ad) === $($p.Yol)"
        Y "dosya: $($fi.Length) bayt, $($fi.LastWriteTime), dizin $($fi.DirectoryName); önceden açık: $acikOnce"
        Ensure-Doc $p.Yol
        $doc = $script:doc
        Y "başlık: $([Sw]::Call($doc,'GetTitle')); yol: $([Sw]::Call($doc,'GetPathName')); kirli: $([Sw]::Call($doc,'GetSaveFlag'))"
        # Özellikler
        $cpm = DosyaCpm
        $adlar = [Sw]::Call($cpm, 'GetNames')
        Y "dosya özellikleri:"
        foreach ($a in @($adlar)) { if ($a) { Y ("  {0} = '{1}' (ham '{2}')" -f $a, [Sw]::GetPropResolved($cpm, $a), [Sw]::GetPropRaw($cpm, $a)) } }
        $konf = [Sw]::Call($doc, 'GetActiveConfiguration'); $kad = [Sw]::Get($konf, 'Name')
        $kcpm = [System.__ComObject].InvokeMember('CustomPropertyManager', [Reflection.BindingFlags]::GetProperty, $null, [Sw]::Get($doc, 'Extension'), @($kad))
        Y "konfigürasyon '$kad' özellikleri:"
        foreach ($a in @([Sw]::Call($kcpm, 'GetNames'))) { if ($a) { Y ("  {0} = '{1}'" -f $a, [Sw]::GetPropResolved($kcpm, $a)) } }
        Y "konfigürasyon sayısı: $([Sw]::Call($doc,'GetConfigurationCount'))"
        # Malzeme
        try {
            $db = ''; $pm = New-Object Reflection.ParameterModifier 2; $pm[1] = $true; $args2 = @($kad, $db)
            $mn = [System.__ComObject].InvokeMember('GetMaterialPropertyName2', [Reflection.BindingFlags]::InvokeMethod, $null, $doc, $args2, @($pm), $null, $null)
            Y "SW malzemesi: '$mn' veritabanı '$($args2[1])'"
        } catch { Y "SW malzemesi okunamadı: $($_.Exception.Message)" }
        Y "MaterialIdName: $([Sw]::Call($doc,'MaterialIdName'))"
        # Ağaç
        Y "--- Agac (ortak) ---"; foreach ($s in (Agac)) { Y "  $s" }
        Y "--- Agac (tam) ---"; Y ([DenetimAkYt]::Agac($doc))
        Y "--- Delik tanımları ---"
        $f = [Sw]::Call($doc, 'FirstFeature')
        while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -match 'HoleWzd') { Y "  $([Sw]::Get($f,'Name')): $([Delik]::Tanim2($f))" }; $f = [Sw]::Call($f, 'GetNextFeature') }
        Y "--- Denklemler ---"; Y ([DenetimAkYt]::Denklemler($doc))
        Y "--- Gövde ---"; Y ([DenetimAkYt]::GovdeDenetim($doc))
        $k = [Yuzey]::KesinKutu($doc, 0)
        Y ("KesinKutu: X {0:0.####}…{1:0.####} Y {2:0.####}…{3:0.####} Z {4:0.####}…{5:0.####}" -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000))
        Y ("Hacim (Sw): {0:0.###} mm3; Hacim (Yuzey): {1:0.###}" -f [Sw]::Hacim($doc), [Yuzey]::Hacim($doc))
        Y "--- Yüzler ---"; Y ([DenetimAkYt]::Yuzler($doc))
        Y "--- Rapor3 ---"; Y ([Kontrol]::Rapor3($doc, $false, $true))
        Y "--- BoyutDenetim ---"; Y ([Kontrol]::BoyutDenetim($doc, $true))
        Y "kirli (rapor sonrası): $([Sw]::Call($doc,'GetSaveFlag'))"
        $dosya = Join-Path $Cikti ("denetim_" + ($p.Ad -replace '[^A-Za-z]', '') + ".txt")
        [IO.File]::WriteAllText($dosya, $out.ToString(), [Text.UTF8Encoding]::new($true))
        Write-Host "yazıldı: $dosya"
        if (-not $acikOnce) {
            if ([string]::IsNullOrWhiteSpace($baslik)) { throw 'boş başlık' }
            [void][Sw]::Call($script:app, 'CloseDoc', $baslik); Write-Host "kapatıldı: $baslik"
        } else { Write-Host "önceden açıktı, açık bırakıldı: $baslik" }
    }
} finally { Birak-Kilit }
