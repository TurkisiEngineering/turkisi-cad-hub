# Bağımsız denetim (salt okunur): Tekerlek, DPI Tuşu, Yan Tuş. Diske yazmaz/kaydetmez; yalnız kendi açtığını kaydetmeden kapatır.
# Yan Tuş denklem bağlılık testi yalnız belgeyi bu betik açtıysa bellekte yapılır, eski değere döndürülür, belge kaydedilmeden kapatılır.
param([string]$Cikti = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad', [string[]]$Sadece = @())
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit 'denetim:Tekerlek+DPI+Yan Tuş' 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    if (-not ('DenetimTdy' -as [type])) { Add-Type -Path "$PSScriptRoot\DenetimTdy.cs" }
    $AY = 14.445; $AZ = -17.693; $DX = 0.67; $DZ = -2.413
    function Rad([double]$r, [double]$deg) { return @(($AY + $r * [Math]::Cos($deg * [Math]::PI / 180)), ($AZ + $r * [Math]::Sin($deg * [Math]::PI / 180))) }
    $c1 = Rad 10.8 7.5
    $parcalar = @(
        @{ Ad = 'Tekerlek'; Yol = "$proje\261125-010 Tekerlek.SLDPRT"; Isinlar = @(
            @('Ø22 dikey (oluk dışı z+0.8)', 0, 40, ($AZ + 0.8), 0, -1, 0),
            @('oluk ortası dikey (0°/180°)', 0, 40, $AZ, 0, -1, 0),
            @('saplama D x-8.0', -8.0, 40, $AZ, 0, -1, 0),
            @('saplama D x-7.3', -7.3, 40, $AZ, 0, -1, 0),
            @('saplama yatay z (D yok yönü) x-8.0', -8.0, $AY, ($AZ - 10), 0, 0, 1),
            @('saplama ucu pah x-9.5 yatay z', -9.5, $AY, ($AZ - 10), 0, 0, 1),
            @('göbek omzu x-5', -5, 40, $AZ, 0, -1, 0),
            @('sağ omuz x4.0', 4.0, 40, $AZ, 0, -1, 0),
            @('askı aksı x6', 6, 40, $AZ, 0, -1, 0),
            @('orta tık ucu x10', 10, 40, $AZ, 0, -1, 0),
            @('dur bileziği x13.35', 13.35, 40, $AZ, 0, -1, 0),
            @('eksen boyunca +X', -20, $AY, $AZ, 1, 0, 0),
            @('r 0.9 boyunca +X (R0.4, bilezik)', -20, ($AY + 0.9), $AZ, 1, 0, 0),
            @('r 1.35 boyunca +X (pah, omuzlar)', -20, ($AY - 1.35), $AZ, 1, 0, 0),
            @('r 8 boyunca +X (teker eni)', -20, ($AY - 8), $AZ, 1, 0, 0),
            @('r 10.8 @7.5° boyunca +X (kenar pahı)', -20, $c1[0], $c1[1], 1, 0, 0),
            @('oluk tabanı çevresel z yönü y=AY+10.7', 0, ($AY + 10.7), ($AZ - 15), 0, 0, 1),
            @('oluklar arası teker yatay y=AY', 0, $AY, ($AZ - 15), 0, 0, 1)
        )},
        @{ Ad = 'DPI Tuşu'; Yol = "$proje\261125-012 DPI Tuşu.SLDPRT"; Isinlar = @(
            @('eksen aşağı', $DX, 40, $DZ, 0, -1, 0),
            @('r 1.7 aşağı (R1.5)', ($DX + 1.7), 40, $DZ, 0, -1, 0),
            @('r 2.35 aşağı (halka)', ($DX + 2.35), 40, $DZ, 0, -1, 0),
            @('r 3.0 aşağı (flanş)', ($DX + 3.0), 40, $DZ, 0, -1, 0),
            @('sap yatay y20 +X', -10, 20, $DZ, 1, 0, 0),
            @('sap yatay y20 +Z', $DX, 20, ($DZ - 10), 0, 0, 1),
            @('halka yatay y13.5 +X', -10, 13.5, $DZ, 1, 0, 0),
            @('flanş yatay y14.1 +Z', $DX, 14.1, ($DZ - 10), 0, 0, 1)
        )},
        @{ Ad = 'Yan Tuş'; Yol = "$proje\261125-011 Yan Tuş.SLDPRT"; Isinlar = @(
            @('nub ekseni aşağı', -18.38, 30, 5.207, 0, -1, 0),
            @('durdurucu ortası aşağı', -21.25, 30, 5.207, 0, -1, 0),
            @('kol x-20.0 aşağı', -20.0, 30, 5.207, 0, -1, 0),
            @('nub yatay y13.9 +X', -30, 13.9, 5.207, 1, 0, 0),
            @('nub yatay y13.9 +Z', -18.38, 13.9, -10, 0, 0, 1),
            @('durdurucu yatay y13.5 +X', -30, 13.5, 5.207, 1, 0, 0),
            @('durdurucu yatay y13.5 +Z', -21.25, 13.5, -10, 0, 0, 1),
            @('göbek+delik yatay y13.9 z2.857 +X', -40, 13.9, 2.857, 1, 0, 0),
            @('göbek+delik dikey x-26 z2.857', -26, 30, 2.857, 0, -1, 0),
            @('pim ekseni +Z', -26, 14, -20, 0, 0, 1),
            @('göbek duvarı r1.5 +Z', -24.5, 14, -20, 0, 0, 1),
            @('ped yatay y21 z1.207 +X', -40, 21, 1.207, 1, 0, 0),
            @('ped dikey x-29 z1.207', -29, 30, 1.207, 0, -1, 0),
            @('ped R0.8 dikey x-32.29', -32.29, 30, 1.207, 0, -1, 0),
            @('ped boyu +Z x-29 y21', -29, 21, -20, 0, 0, 1),
            @('kol boyu +Z x-20 y15', -20, 15, -20, 0, 0, 1),
            @('bağlantı +X y16 z0', -40, 16, 0, 1, 0, 0)
        )}
    )
    foreach ($p in $parcalar) {
        if ($Sadece.Count -gt 0 -and $Sadece -notcontains $p.Ad) { continue }
        $out = New-Object System.Text.StringBuilder
        function Y([string]$s) { [void]$out.AppendLine($s); Write-Host $s }
        $baslik = [IO.Path]::GetFileName($p.Yol)
        $fi = Get-Item -LiteralPath $p.Yol
        $once = @{ L = $fi.Length; T = $fi.LastWriteTimeUtc }
        Y "=== $($p.Ad) === $($p.Yol)"
        Y "dosya: $($fi.Length) bayt, $($fi.LastWriteTime), dizin $($fi.DirectoryName)"
        # Açık belgeler: aynı başlık başka yoldaysa dokunma
        $acikOnce = $false; $catisma = $null
        $d = [Sw]::Call($app, 'GetFirstDocument')
        while ($d) {
            $t = [string][Sw]::Call($d, 'GetTitle'); $pn = [string][Sw]::Call($d, 'GetPathName')
            if ($pn -and ($pn -ieq $p.Yol)) { $acikOnce = $true }
            elseif ($t -ieq $baslik) { $catisma = $pn }
            $d = [Sw]::Call($d, 'GetNext')
        }
        if ($catisma) { Y "ATLANDI: aynı başlıklı başka belge açık: $catisma"; continue }
        Y "önceden açık: $acikOnce"
        Ensure-Doc $p.Yol
        $doc = $script:doc
        $pn = [string][Sw]::Call($doc, 'GetPathName')
        if ($pn -ine $p.Yol) { Y "HATA: eşlenen belge yolu farklı: $pn"; continue }
        Y "başlık: $([Sw]::Call($doc,'GetTitle')); yol: $pn; kirli: $([Sw]::Call($doc,'GetSaveFlag'))"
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
        Y "MaterialIdName: $([Sw]::Call($doc,'MaterialIdName'))"
        Y "unsur sayısı (GetFeatureCount): $([Sw]::Call($doc,'GetFeatureCount'))"
        Y "--- Agac (tam) ---"; Y ([DenetimTdy]::Agac($doc))
        Y "--- Delik tanımları ---"
        $f = [Sw]::Call($doc, 'FirstFeature')
        while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -match 'HoleWzd') { Y "  $([Sw]::Get($f,'Name')): $([Delik]::Tanim2($f))" }; $f = [Sw]::Call($f, 'GetNextFeature') }
        Y "--- Denklemler ---"; Y ([DenetimTdy]::Denklemler($doc))
        Y "--- Gövde ---"; Y ([DenetimTdy]::GovdeDenetim($doc))
        function KK { $k = [Yuzey]::KesinKutu($doc, 0); return ("X {0:0.####}…{1:0.####} Y {2:0.####}…{3:0.####} Z {4:0.####}…{5:0.####} ({6:0.####} x {7:0.####} x {8:0.####})" -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000), (($k[3]-$k[0])*1000), (($k[4]-$k[1])*1000), (($k[5]-$k[2])*1000)) }
        $kk0 = KK; $v0 = [Yuzey]::Hacim($doc)
        Y "ÖNCE  KesinKutu: $kk0"
        Y ("ÖNCE  Hacim (Sw): {0:0.####} mm3; Hacim (Yuzey): {1:0.####}" -f [Sw]::Hacim($doc), $v0)
        $rb = [Sw]::Call($doc, 'ForceRebuild3', $false)
        $kk1 = KK; $v1 = [Yuzey]::Hacim($doc)
        Y "ForceRebuild3: $rb"
        Y "SONRA KesinKutu: $kk1"
        Y ("SONRA Hacim (Yuzey): {0:0.####}  (fark {1:0.######})" -f $v1, ($v1 - $v0))
        Y "--- Işınlar ---"
        foreach ($i in $p.Isinlar) { Y ("  [{0}] ({1:0.###},{2:0.###},{3:0.###}) yön ({4},{5},{6}): {7}" -f $i[0], $i[1], $i[2], $i[3], $i[4], $i[5], $i[6], [DenetimTdy]::Isin($doc, $i[1], $i[2], $i[3], $i[4], $i[5], $i[6])) }
        Y "--- Yüzler ---"; Y ([DenetimTdy]::Yuzler($doc))
        Y "--- Rapor3 ---"; Y ([Kontrol]::Rapor3($doc, $false, $true))
        Y "--- BoyutDenetim ---"; Y ([Kontrol]::BoyutDenetim($doc, $true))
        if ($p.Ad -eq 'Yan Tuş') {
            Y "--- Denklem bağlılık testi (bellekte) ---"
            if ($acikOnce) { Y "ATLANDI: belge önceden açıktı (başkasının belgesi değiştirilmez)" }
            else {
                $em = [Sw]::Call($doc, 'GetEquationMgr')
                $n = [int][Sw]::Get($em, 'GetCount')
                $ix = @{}
                for ($j = 0; $j -lt $n; $j++) { $e = [string][Sw]::Call($em, 'Equation', $j); if ($e -match '^\s*"(Strok|PlungerBosluk)"\s*=') { $ix[$Matches[1]] = @($j, $e) } }
                function Olc([string]$etiket) {
                    $dy = [Sw]::Get([Sw]::Call($doc, 'Parameter', 'DurYukseklik@Kol Durdurucu'), 'SystemValue') * 1000
                    $ka = [Sw]::Get([Sw]::Call($doc, 'Parameter', 'KolAltY@Kol Taslağı'), 'SystemValue') * 1000
                    Y ("  {0}: DurYukseklik {1:0.######}, KolAltY {2:0.######}, hacim {3:0.####}, kutu {4}" -f $etiket, $dy, $ka, [Yuzey]::Hacim($doc), (KK))
                    Y ("    durdurucu ışını: " + [DenetimTdy]::Isin($doc, -21.25, 30, 5.207, 0, -1, 0))
                    Y ("    nub ışını: " + [DenetimTdy]::Isin($doc, -18.38, 30, 5.207, 0, -1, 0))
                    $hk = @(); $ff = [Sw]::Call($doc, 'FirstFeature'); while ($ff) { $u = Uyari $ff; if ($u -notmatch 'hata kodu 0,') { $hk += "$([Sw]::Get($ff,'Name')): $u" }; $ff = [Sw]::Call($ff, 'GetNextFeature') }
                    Y ("    hatalı unsur: " + $(if ($hk.Count) { $hk -join '; ' } else { 'yok' }))
                }
                function DenklemYaz([int]$j, [string]$metin) {
                    try { [void][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::SetProperty, $null, $em, @($j, $metin)) } catch { Y "  Equation set hata: $($_.Exception.InnerException.Message)" }
                    $okunan = [string][Sw]::Call($em, 'Equation', $j); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
                    Y "  denklem[$j] yazıldı: '$metin' → okunan '$okunan'"
                }
                Y "  indeksler: Strok $($ix['Strok'][0]) '$($ix['Strok'][1])'; PlungerBosluk $($ix['PlungerBosluk'][0]) '$($ix['PlungerBosluk'][1])'"
                Olc 'başlangıç'
                if ($ix.ContainsKey('Strok')) { DenklemYaz $ix['Strok'][0] '"Strok" = 1.0'; Olc 'Strok 1.0'; DenklemYaz $ix['Strok'][0] $ix['Strok'][1]; Olc 'Strok geri' }
                if ($ix.ContainsKey('PlungerBosluk')) { DenklemYaz $ix['PlungerBosluk'][0] '"PlungerBosluk" = 0.3'; Olc 'PlungerBosluk 0.3'; DenklemYaz $ix['PlungerBosluk'][0] $ix['PlungerBosluk'][1]; Olc 'PlungerBosluk geri' }
                Y "--- Denklemler (test sonrası) ---"; Y ([DenetimTdy]::Denklemler($doc))
            }
        }
        Y "kirli (sonda): $([Sw]::Call($doc,'GetSaveFlag'))"
        if (-not $acikOnce) {
            if ([string]::IsNullOrWhiteSpace($baslik)) { throw 'boş başlık' }
            [void][Sw]::Call($script:app, 'CloseDoc', $baslik); Y "kapatıldı (kaydedilmeden): $baslik"
        } else { Y "önceden açıktı, açık bırakıldı: $baslik" }
        $fi2 = Get-Item -LiteralPath $p.Yol
        Y ("dosya sonra: {0} bayt, değişti mi: {1}" -f $fi2.Length, (($fi2.Length -ne $once.L) -or ($fi2.LastWriteTimeUtc -ne $once.T)))
        $dosya = Join-Path $Cikti ("denetim3_" + ($p.Ad -replace '[^A-Za-z]', '') + ".txt")
        [IO.File]::WriteAllText($dosya, $out.ToString(), [Text.UTF8Encoding]::new($true))
        Write-Host "yazıldı: $dosya"
    }
} finally { Birak-Kilit }
