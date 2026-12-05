# Bağımsız denetim (salt okunur): Sağ Tuş / Sol Tuş. Diske yazmaz/kaydetmez; yalnız bu betiğin açtığı belgeleri kaydetmeden kapatır.
param([ValidateSet('Sag','Sol')][string]$Taraf = 'Sag', [string]$Cikti = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad', [switch]$KabukYuzler)
$tusAd = if ($Taraf -eq 'Sag') { 'Sağ Tuş' } else { 'Sol Tuş' }
$s = if ($Taraf -eq 'Sag') { 1.0 } else { -1.0 }
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit "denetim:$tusAd" 20
$out = New-Object System.Text.StringBuilder
function Y([string]$m) { [void]$out.AppendLine($m); Write-Host $m }
$script:acilan = @()
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    if (-not ('DenetimTdy' -as [type])) { Add-Type -Path "$calisma\03 Betikler\Denetim TK-DPI-YT\DenetimTdy.cs" }
    if (-not ('DenetimTus' -as [type])) { Add-Type -Path "$PSScriptRoot\DenetimTus.cs" }
    function Belge-Ac([string]$yol) {
        $baslik = [IO.Path]::GetFileName($yol); $once = $false; $cat = $null
        $d = [Sw]::Call($app, 'GetFirstDocument')
        while ($d) {
            $t = [string][Sw]::Call($d, 'GetTitle'); $pn = [string][Sw]::Call($d, 'GetPathName')
            if ($pn -and ($pn -ieq $yol)) { $once = $true } elseif ($t -ieq $baslik) { $cat = $pn }
            $d = [Sw]::Call($d, 'GetNext')
        }
        if ($cat) { throw "aynı başlıklı başka belge açık: $cat" }
        Ensure-Doc $yol
        $pn = [string][Sw]::Call($script:doc, 'GetPathName')
        if ($pn -ine $yol) { throw "eşlenen yol farklı: $pn" }
        if (-not $once) { $script:acilan += $baslik }
        Y "AÇ: $baslik önceden açık=$once kirli=$([Sw]::Call($script:doc,'GetSaveFlag'))"
        return $script:doc
    }
    $tusYol = "$proje\" + $(if ($Taraf -eq 'Sag') { '261125-014 Sağ Tuş.SLDPRT' } else { '261125-015 Sol Tuş.SLDPRT' })
    $ukYol = "$proje\261125-013 Üst Kabuk.SLDPRT"; $pcbYol = "$proje\261125-009 PCB Referans.SLDPRT"
    $fi = Get-Item -LiteralPath $tusYol; $script:once = @{ L = $fi.Length; T = $fi.LastWriteTimeUtc }
    Y "=== $tusAd === $tusYol ($($fi.Length) bayt, $($fi.LastWriteTime))"
    Y ("proje kökündeki 261125 dosyaları: " + ((Get-ChildItem -LiteralPath $proje -File -Filter '261125-*' | ForEach-Object Name) -join ' | '))
    $doc = Belge-Ac $tusYol
    $tus = $doc
    $cpm = DosyaCpm
    Y "dosya özellikleri:"
    foreach ($a in @([Sw]::Call($cpm, 'GetNames'))) { if ($a) { Y ("  {0} = '{1}' (ham '{2}')" -f $a, [Sw]::GetPropResolved($cpm, $a), [Sw]::GetPropRaw($cpm, $a)) } }
    $konf = [Sw]::Call($doc, 'GetActiveConfiguration'); $kad = [Sw]::Get($konf, 'Name')
    $kcpm = [System.__ComObject].InvokeMember('CustomPropertyManager', [Reflection.BindingFlags]::GetProperty, $null, [Sw]::Get($doc, 'Extension'), @($kad))
    Y "konfigürasyon '$kad' özellikleri:"
    foreach ($a in @([Sw]::Call($kcpm, 'GetNames'))) { if ($a) { Y ("  {0} = '{1}'" -f $a, [Sw]::GetPropResolved($kcpm, $a)) } }
    Y "konfigürasyon sayısı: $([Sw]::Call($doc,'GetConfigurationCount')); MaterialIdName: $([Sw]::Call($doc,'MaterialIdName'))"
    Y "unsur sayısı: $([Sw]::Call($doc,'GetFeatureCount'))"
    Y "--- Ağaç ---"; Y ([DenetimTdy]::Agac($doc))
    Y "--- Delik tanımları ---"
    $f = [Sw]::Call($doc, 'FirstFeature')
    while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -match 'HoleWzd') { Y "  $([Sw]::Get($f,'Name')): $([Delik]::Tanim2($f))" }; $f = [Sw]::Call($f, 'GetNextFeature') }
    Y "--- Denklemler ---"; Y ([DenetimTdy]::Denklemler($doc))
    Y "--- Gövde ---"; Y ([DenetimTdy]::GovdeDenetim($doc)); Y ([DenetimTus]::GovdeKutulari($doc))
    function KK($d) { $k = [Yuzey]::KesinKutu($d, 0); return ("X {0:0.####}…{1:0.####} Y {2:0.####}…{3:0.####} Z {4:0.####}…{5:0.####} ({6:0.####} x {7:0.####} x {8:0.####})" -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000), (($k[3]-$k[0])*1000), (($k[4]-$k[1])*1000), (($k[5]-$k[2])*1000)) }
    Y "ÖNCE KesinKutu: $(KK $doc); Hacim (Yuzey) $('{0:0.####}' -f [Yuzey]::Hacim($doc)); (Sw) $('{0:0.####}' -f [Sw]::Hacim($doc))"
    if ($script:acilan -contains [IO.Path]::GetFileName($tusYol)) {
        $rb = [Sw]::Call($doc, 'ForceRebuild3', $false)
        Y "ForceRebuild3 (bellekte): $rb; SONRA KesinKutu: $(KK $doc); Hacim $('{0:0.####}' -f [Yuzey]::Hacim($doc))"
        $hk = @(); $ff = [Sw]::Call($doc, 'FirstFeature'); while ($ff) { $u = Uyari $ff; if ($u -notmatch 'hata kodu 0, uyarı False') { $hk += "$([Sw]::Get($ff,'Name')): $u" }; $ff = [Sw]::Call($ff, 'GetNextFeature') }
        Y ("rebuild sonrası hata/uyarılı unsur: " + $(if ($hk.Count) { $hk -join '; ' } else { 'yok' }))
    }
    Y "--- Rapor3 ---"; Y ([Kontrol]::Rapor3($doc, $false, $true))
    Y "--- BoyutDenetim ---"; Y ([Kontrol]::BoyutDenetim($doc, $true))
    Y "--- Yüzler (tuş) ---"; Y ([DenetimTdy]::Yuzler($doc))
    function ZR([double]$R, [double]$x) { return 32 - [Math]::Sqrt($R * $R - $x * $x) }
    function I([string]$ad, $d, [double]$x, [double]$y, [double]$z, [double]$dx, [double]$dy, [double]$dz) { Y ("  [{0}] ({1:0.###},{2:0.###},{3:0.###}) yön ({4:0.###},{5:0.###},{6:0.###}): {7}" -f $ad, $x, $y, $z, $dx, $dy, $dz, [DenetimTus]::VurusMetni($d, $x, $y, $z, $dx, $dy, $dz)) }
    Y "--- Normal et (beklenen 1.6) ---"
    foreach ($p in @(@(12,-35),@(20,-30),@(15,-10),@(25,-5),@(10,10),@(22,15),@(26,-25),@(9,-20),@(18,5),@(27,0),@(14,-42),@(23,-38))) { Y ("  ({0},{1}): {2}" -f ($s*$p[0]), $p[1], [DenetimTus]::NormalEt($doc, $s*$p[0], $p[1])) }
    Y "--- Işınlar (tuş) ---"
    I 'nub ekseni aşağı' $doc ($s*19.05) 45 -22.063 0 -1 0
    I 'nub r1.3 aşağı' $doc ($s*20.35) 45 -22.063 0 -1 0
    I 'nub çapı +X y14.5' $doc ($s*15) 14.5 -22.063 $s 0 0
    I 'nub çapı +Z y14.5' $doc ($s*19.05) 14.5 -27 0 0 1
    I 'durdurucu ekseni aşağı' $doc ($s*19.05) 45 -17.5 0 -1 0
    I 'durdurucu çapı +X y15' $doc ($s*15) 15 -17.5 $s 0 0
    I 'durdurucu çapı +Z y15' $doc ($s*19.05) 15 -22 0 0 1
    I 'menteşe ekseni +X' $doc ($s*10) 33 18 $s 0 0
    I 'menteşe y33.9 +X (delik içi)' $doc ($s*10) 33.9 18 $s 0 0
    I 'menteşe y34.1 +X (delik dışı)' $doc ($s*10) 34.1 18 $s 0 0
    I 'kulak iç x12.3 aşağı z18' $doc ($s*12.3) 45 18 0 -1 0
    I 'kulak dış x18.2 aşağı z18' $doc ($s*18.2) 45 18 0 -1 0
    I 'kulak iç x12.3 +Z y33' $doc ($s*12.3) 33 10 0 0 1
    I 'kulak dış x18.2 +Z y33' $doc ($s*18.2) 33 10 0 0 1
    I 'kulak iç x12.3 +Z y36' $doc ($s*12.3) 36 10 0 0 1
    I 'kulaklar +X y31.5 z17' $doc ($s*5) 31.5 17 $s 0 0
    foreach ($R in @(77.3, 76.55, 76.1)) { I "dil/bağ x16 R$R aşağı" $doc ($s*16) 45 (ZR $R 16) 0 -1 0 }
    $ux = 16 / 74; $uz = ((ZR 74 16) - 32) / 74
    I 'radyal x16 yönü y15.27 (dil)' $doc ($s*16) 15.27 (ZR 74 16) ($s*$ux) 0 $uz
    I 'radyal x16 yönü y17 (bağ)' $doc ($s*16) 17 (ZR 74 16) ($s*$ux) 0 $uz
    I 'dil x yönü y15.27 R77' $doc ($s*10) 15.27 (ZR 77 16) $s 0 0
    I 'iç kenar -X y28 z0' $doc ($s*12) 28 0 (-$s) 0 0
    I 'arka kenar +Z x20 y36' $doc ($s*20) 36 10 0 0 1
    # ---- Üst Kabuk ----
    $uk = Belge-Ac $ukYol
    Y "Üst Kabuk denklemleri:"; Y ([DenetimTdy]::Denklemler($uk))
    Y "--- Üst Kabuk: dil üstü bant iç yüzü (dil üstü 15.77; beklenen fark >= 0.05) ---"
    foreach ($x in @(13.05, 14.5, 16, 17.5, 18.95)) { foreach ($R in @(77.02, 77.3, 77.54)) {
        $l = [DenetimTus]::Vurus($uk, $s*$x, 45, (ZR $R $x), 0, -1, 0)
        $ys = ($l | ForEach-Object { '{0:0.####}' -f $_[2] }) -join ' '
        $alt = if ($l.Count -ge 2) { $l[1][2] } else { [double]::NaN }
        Y ("  x {0} R {1}: y vuruşları {2} | iç yüz − 15.77 = {3:0.####}" -f ($s*$x), $R, $ys, ($alt - 15.77))
    } }
    Y "--- Üst Kabuk ışınları (pencere/kulak) ---"
    I 'UK menteşe ekseni +X' $uk ($s*5) 33 18 $s 0 0
    I 'UK menteşe y33.85 +X' $uk ($s*5) 33.85 18 $s 0 0
    I 'UK pencere iç kenar -X z0 y28' $uk ($s*12) 28 0 (-$s) 0 0
    I 'UK pencere arka +Z x20 y36' $uk ($s*20) 36 10 0 0 1
    if ($KabukYuzler) { Y "--- Yüzler (Üst Kabuk) ---"; Y ([DenetimTdy]::Yuzler($uk)) }
    Y "--- Kontrol: tuş ∩ tuş (beklenen = tuş hacmi) ---"; Y ([DenetimTus]::Kesisim($tus, $tus))
    Y "--- Kesişim tuş ∩ Üst Kabuk (beklenen 0) ---"; Y ([DenetimTus]::Kesisim($tus, $uk))
    $pcb = Belge-Ac $pcbYol
    Y "--- PCB Referans gövdeleri ---"; Y ([DenetimTus]::GovdeKutulari($pcb))
    Y "--- Kesişim tuş ∩ PCB (beklenen 0) ---"; Y ([DenetimTus]::Kesisim($tus, $pcb))
    foreach ($d in @($tus, $uk, $pcb)) { Y "kirli (sonda) $([Sw]::Call($d,'GetTitle')): $([Sw]::Call($d,'GetSaveFlag'))" }
} catch { Y "HATA: $($_.Exception.Message) @ $($_.InvocationInfo.ScriptLineNumber)" }
finally {
    foreach ($b in $script:acilan) { if (-not [string]::IsNullOrWhiteSpace($b)) { [void][Sw]::Call($script:app, 'CloseDoc', $b); Y "kapatıldı (kaydedilmeden): $b" } }
    try { $fi2 = Get-Item -LiteralPath $tusYol; Y ("tuş dosyası değişti mi: {0}" -f (($fi2.Length -ne $script:once.L) -or ($fi2.LastWriteTimeUtc -ne $script:once.T))) } catch {}
    [IO.File]::WriteAllText((Join-Path $Cikti "denetim_tus_$Taraf.txt"), $out.ToString(), [Text.UTF8Encoding]::new($true))
    Birak-Kilit
}
