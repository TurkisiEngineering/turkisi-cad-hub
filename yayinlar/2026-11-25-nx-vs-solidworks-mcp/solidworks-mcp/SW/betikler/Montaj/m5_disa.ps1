# Montaj 5: montaj özellikleri, Rapor3, kayıt; STEP AP214 (montaj); basılacak 7 parça için STL; SW kesin kutuları stl_sw_kutu.txt'ye.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m5.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m5' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    $inv = [Globalization.CultureInfo]::InvariantCulture
    $asm = Montaj-Belgesi
    $B = Bilesenler $asm
    foreach ($k in $B.Keys) { $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }; $sp = Xf-Sapma $B[$k] $tz; if ($sp[0] -gt 1e-9 -or $sp[1] -gt 1e-6) { throw "tasarım konumunda değil: $k" } }

    # ---- montaj kesin kutusu → Boyut
    $k6 = @(1e9, 1e9, 1e9, -1e9, -1e9, -1e9); $govde = 0
    foreach ($k in $B.Keys) {
        $bk = [FareMontaj30]::BilesenKutu($B[$k]); for ($i = 0; $i -lt 3; $i++) { if ($bk[$i] -lt $k6[$i]) { $k6[$i] = $bk[$i] }; if ($bk[3 + $i] -gt $k6[3 + $i]) { $k6[3 + $i] = $bk[3 + $i] } }
        $govde += @([Sw]::Call($B[$k], 'GetBodies2', 0)).Count
    }
    $fmt = { param([double]$v) $r = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($r - [math]::Round($r)) -lt 1e-9) { '{0:0}' -f $r } else { ($r.ToString('0.0', $inv)).Replace('.', ',') } }
    $boyut = '{0}x{1}x{2}' -f (& $fmt (($k6[3] - $k6[0]) * 1000)), (& $fmt (($k6[4] - $k6[1]) * 1000)), (& $fmt (($k6[5] - $k6[2]) * 1000))
    Write-Host "montaj kesin kutu: x $(Mm $k6[0])…$(Mm $k6[3]), y $(Mm $k6[1])…$(Mm $k6[4]), z $(Mm $k6[2])…$(Mm $k6[5]); Boyut $boyut; bileşen gövdeleri toplam $govde"

    # ---- özellikler (dosya düzeyi) + konfigürasyon Tanım
    $script:doc = $asm
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'PLA'), @('Adet', '1'), @('Boyut', $boyut), @('Revizyon', '0'))) { Write-Host "  özellik $($kv[0]) = $($kv[1]): $([Sw]::SetProp($cpm, $kv[0], $kv[1]))" }
    $konf = [Sw]::Call($asm, 'GetActiveConfiguration'); $kcpm = [Sw]::Get($konf, 'CustomPropertyManager')
    $kn = @([Sw]::Call($kcpm, 'GetNames'))
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if ($kn -contains $ad) { Write-Host "  konf. düzeyi $ad silindi: $([Sw]::Call($kcpm, 'Delete2', $ad))" } }
    Write-Host "  konf. ($([Sw]::Get($konf, 'Name'))) Tanım: $([Sw]::Call($kcpm, 'Add3', 'Tanım', 30, 'DIY oyuncu faresi montajı: kabuklar, ana tuşlar, tekerlek, 2 yan tuş, DPI tuşu, PCB referansı (hareketli; 3B baskı, PLA)', 2))"
    $adlar = @([Sw]::Call($cpm, 'GetNames')); Write-Host "  dosya özellikleri: $($adlar -join ', ')"

    # ---- Kontrol (montajda Rapor kısmı atlanır; EkDenetim çalışır)
    $rap = ''
    try { $rap = [Kontrol]::Rapor3($asm, $false, $true) } catch { $rap = "Rapor3 istisna: $_" }
    Write-Host "--- Rapor3 (montaj):`n$rap"
    Write-Host "mate'ler:`n$([FareMontaj30]::MateListesi($asm))"
    foreach ($k in @('AltKabuk', 'PCB', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus1', 'YanTus2', 'DPI')) { Write-Host "  $([Montaj]::Durum($B[$k])) sabit=$([Sw]::Call($B[$k], 'IsFixed'))" }
    $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "kayıt: $s"
    if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $s" }
    Write-Host "montaj dosyası: $((Get-Item -LiteralPath $asmYol).Length) bayt; bileşen 9, gövde $govde"

    # ---- STEP AP214 (montaj)
    $stepYol = [IO.Path]::ChangeExtension($asmYol, '.step')
    $ap = [Sw]::Call($app, 'GetUserPreferenceIntegerValue', 75)
    try {
        [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 75, 214)
        Write-Host "tercih 75: $ap → $([Sw]::Call($app, 'GetUserPreferenceIntegerValue', 75))"
        [void][Sw]::Call($asm, 'ForceRebuild3', $false); [void][Sw]::Call($asm, 'ClearSelection2', $true)
        $r = [SwStl]::SaveStep($app, $asm, $stepYol, '')
        Write-Host "STEP: $r"
    } finally { [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 75, $ap); Write-Host "tercih 75 geri: $([Sw]::Call($app, 'GetUserPreferenceIntegerValue', 75))" }
    if (Test-Path -LiteralPath $stepYol) {
        $metin = [IO.File]::ReadAllText($stepYol)
        Write-Host "STEP boyut $((Get-Item -LiteralPath $stepYol).Length) bayt; ilk satırlar:"
        ($metin -split "`n" | Select-Object -First 8) | ForEach-Object { Write-Host "    $($_.TrimEnd())" }
        foreach ($desen in @('MANIFOLD_SOLID_BREP\s*\(', 'ADVANCED_FACE\s*\(', 'NEXT_ASSEMBLY_USAGE_OCCURRENCE\s*\(', 'PRODUCT\s*\(', 'AUTOMOTIVE_DESIGN', 'CONFIG_CONTROL_DESIGN')) { Write-Host "    $desen : $([regex]::Matches($metin, $desen).Count)" }
        Write-Host "    son satır: $(($metin.TrimEnd() -split "`n")[-1])"
        $urunler = [regex]::Matches($metin, "PRODUCT\s*\(\s*'([^']*)'") | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique
        Write-Host "    ürünler: $($urunler -join ' | ')"
    }

    # ---- STL: basılacak parçalar
    $basilan = @('UstKabuk', 'AltKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus', 'DPI')
    $satirlar = New-Object System.Collections.Generic.List[string]
    foreach ($k in $basilan) {
        $pd = Ac-Yol $P[$k]
        [void][Sw]::Call($pd, 'ForceRebuild3', $false); [void][Sw]::Call($pd, 'ClearSelection2', $true)
        $kk = [Yuzey]::KesinKutu($pd, 0)
        $gs = @([Sw]::Call($pd, 'GetBodies2', 0, $true)).Count
        $stl = Join-Path $stlKlasor ([IO.Path]::GetFileNameWithoutExtension($P[$k]) + '.stl')
        $r = [SwStl]::SaveStl($app, $pd, $stl, 2e-5, 0.1, '')
        Write-Host ("STL {0}: {1} | gövde {2}; SW kesin kutu x {3}…{4}, y {5}…{6}, z {7}…{8}" -f $k, $r, $gs, (Mm $kk[0]), (Mm $kk[3]), (Mm $kk[1]), (Mm $kk[4]), (Mm $kk[2]), (Mm $kk[5]))
        $satirlar.Add([string]::Format($inv, "{0}`t{1:0.####}`t{2:0.####}`t{3:0.####}`t{4:0.####}`t{5:0.####}`t{6:0.####}", $stl, $kk[0]*1000, $kk[3]*1000, $kk[1]*1000, $kk[4]*1000, $kk[2]*1000, $kk[5]*1000))
    }
    [IO.File]::WriteAllLines("$bd\stl_sw_kutu.txt", $satirlar.ToArray(), [Text.UTF8Encoding]::new($false))
    $e = [FareMontaj30]::Etkinlestir($app, $asm); Write-Host "montaj yeniden etkin: '$e'"
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
