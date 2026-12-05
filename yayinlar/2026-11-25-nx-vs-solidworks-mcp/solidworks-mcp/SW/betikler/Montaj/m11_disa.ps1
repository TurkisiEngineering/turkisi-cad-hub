# Montaj 11: değişen parçaların STL'leri (STL\, aynı adlar), parça Boyut ↔ kesin kutu denetimi, montajı tasarım konumunda kaydet,
# SONRA montaj STEP AP214 (tarih sırası SLDASM ≤ STEP). STEP son işlemi ayrı (step_ascii.py, python -I).
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m11.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m11-disa' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    $inv = [Globalization.CultureInfo]::InvariantCulture
    $asmYol = Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'
    $asm = Belge-Yol $asmYol; if (-not $asm) { throw 'montaj açık değil (önce m8)' }
    $B = Bilesenler $asm
    foreach ($k in $B.Keys) { $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }; $sp = Xf-Sapma $B[$k] $tz; if ($sp[0] -gt 1e-9 -or $sp[1] -gt 1e-6) { throw "tasarım konumunda değil: $k" } }
    Write-Host 'bileşenler tasarım konumunda: True'
    $fmt = { param([double]$v) $r = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($r - [math]::Round($r)) -lt 1e-9) { '{0:0}' -f $r } else { ($r.ToString('0.0', $inv)).Replace('.', ',') } }

    # ---- STL (değişen parçalar: Yan Tuş, Tekerlek, Üst Kabuk, Sağ Tuş, Sol Tuş, DPI Tuşu; Alt Kabuk 01:17'den beri değişmedi)
    $satirlar = New-Object System.Collections.Generic.List[string]
    foreach ($k in @('YanTus', 'Tekerlek', 'UstKabuk', 'SagTus', 'SolTus', 'DPI')) {
        $pd = Belge-Yol $P[$k]; if (-not $pd) { throw "parça açık değil: $($P[$k])" }
        [void][Sw]::Call($pd, 'ForceRebuild3', $false); [void][Sw]::Call($pd, 'ClearSelection2', $true)
        $script:doc = $pd
        $kk = [Yuzey]::KesinKutu($pd, 0)
        $gs = @([Sw]::Call($pd, 'GetBodies2', 0, $true)).Count
        $mp = [Sw]::Call([Sw]::Get($pd, 'Extension'), 'CreateMassProperty'); $hac = [double][Sw]::Get($mp, 'Volume') * 1e9
        $cpm = DosyaCpm; $v = ''; $bo = ''; [void]$cpm.Get4('Boyut', $false, [ref]$v, [ref]$bo); $rv = ''; $rr = ''; [void]$cpm.Get4('Revizyon', $false, [ref]$rv, [ref]$rr)
        $ol = @((($kk[3] - $kk[0]) * 1000), (($kk[4] - $kk[1]) * 1000), (($kk[5] - $kk[2]) * 1000))
        $parca = @($bo -split 'x' | ForEach-Object { [double]($_.Replace(',', '.')) }) | Sort-Object; $sw = @($ol) | Sort-Object
        $uyum = ($parca.Count -eq 3) -and ([math]::Abs($parca[0] - $sw[0]) -le 1) -and ([math]::Abs($parca[1] - $sw[1]) -le 1) -and ([math]::Abs($parca[2] - $sw[2]) -le 1)
        $kirli0 = [Sw]::Call($pd, 'GetSaveFlag')
        $stl = Join-Path $stlKlasor ([IO.Path]::GetFileNameWithoutExtension($P[$k]) + '.stl')
        $r = [SwStl]::SaveStl($app, $pd, $stl, 2e-5, 0.1, '')
        $gercek = Get-Item -LiteralPath $stl
        if ($gercek.Name -cne [IO.Path]::GetFileName($stl)) { $ara = "$stl.tmp"; Rename-Item -LiteralPath $gercek.FullName -NewName ([IO.Path]::GetFileName($ara)); Rename-Item -LiteralPath $ara -NewName ([IO.Path]::GetFileName($stl)); Write-Host "  uzantı düzeltildi: $($gercek.Name) → $([IO.Path]::GetFileName($stl))" }
        Write-Host ("STL {0}: {1}" -f $k, $r)
        Write-Host ("  gövde {0}, hacim {1:0.####} mm³; SW kesin kutu x {2}…{3}, y {4}…{5}, z {6}…{7} → {8:0.###} x {9:0.###} x {10:0.###}; Boyut '{11}' ({12}); Revizyon '{13}'; kirli önce {14} sonra {15}" -f $gs, $hac, (Mm $kk[0]), (Mm $kk[3]), (Mm $kk[1]), (Mm $kk[4]), (Mm $kk[2]), (Mm $kk[5]), $ol[0], $ol[1], $ol[2], $bo, $(if ($uyum) { 'kutuyla uyumlu ±1' } else { 'KUTUYLA UYUMSUZ' }), $rr, $kirli0, [Sw]::Call($pd, 'GetSaveFlag'))
        $satirlar.Add([string]::Format($inv, "{0}`t{1:0.####}`t{2:0.####}`t{3:0.####}`t{4:0.####}`t{5:0.####}`t{6:0.####}", $stl, $kk[0]*1000, $kk[3]*1000, $kk[1]*1000, $kk[4]*1000, $kk[2]*1000, $kk[5]*1000))
    }
    [IO.File]::WriteAllLines("$bd\stl_sw_kutu_m11.txt", $satirlar.ToArray(), [Text.UTF8Encoding]::new($false))

    # ---- montaj kaydı (tasarım konumu), sonra STEP
    $e = [FareMontaj30]::Etkinlestir($app, $asm); Write-Host "montaj etkin: '$e'"
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    Write-Host "GetWhatsWrongCount: $([Sw]::Call([Sw]::Get($asm, 'Extension'), 'GetWhatsWrongCount'))"
    $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "montaj kaydı: $s"
    if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $s" }
    $fa = Get-Item -LiteralPath $asmYol; Write-Host ("montaj dosyası: {0} bayt, {1:yyyy-MM-dd HH:mm:ss.fff}" -f $fa.Length, $fa.LastWriteTime)
    Start-Sleep -Milliseconds 1100
    $stepYol = [IO.Path]::ChangeExtension($asmYol, '.step')
    $ap = [Sw]::Call($app, 'GetUserPreferenceIntegerValue', 75)
    try {
        [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 75, 214)
        Write-Host "tercih 75: $ap → $([Sw]::Call($app, 'GetUserPreferenceIntegerValue', 75))"
        [void][Sw]::Call($asm, 'ClearSelection2', $true)
        $r = [SwStl]::SaveStep($app, $asm, $stepYol, '')
        Write-Host "STEP: $r"
    } finally { [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 75, $ap); Write-Host "tercih 75 geri: $([Sw]::Call($app, 'GetUserPreferenceIntegerValue', 75))" }
    $fs = Get-Item -LiteralPath $stepYol; Write-Host ("STEP dosyası: {0} bayt, {1:yyyy-MM-dd HH:mm:ss.fff}; SLDASM ≤ STEP: {2}" -f $fs.Length, $fs.LastWriteTime, ($fa.LastWriteTime -le $fs.LastWriteTime))
    Write-Host "montaj kirli (STEP sonrası): $([Sw]::Call($asm, 'GetSaveFlag'))"
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
