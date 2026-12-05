# Montaj 8 (düzeltme turu 3 sonrası güncelleme): montajı TAM YOLLA aç (parçalar diskten yeni sürümleriyle), ForceRebuild3,
# mate hataları, GetWhatsWrongCount, bileşen durumları, tasarım konumu, montaj kesin kutusu → Boyut (değiştiyse), Rapor3,
# tasarım konumunda girişim A/B/C, kaydet (KAYIT TAMAM). Montaj ve parçalar sonraki betikler için AÇIK bırakılır (acilan_belgeler.txt).
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m8.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m8-guncelle' 8
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    $inv = [Globalization.CultureInfo]::InvariantCulture
    Write-Host "açık belgeler (önce):"; $d = [Sw]::Call($app, 'GetFirstDocument'); while ($d) { Write-Host "  $([Sw]::Call($d, 'GetTitle')) <$([Sw]::Call($d, 'GetPathName'))>"; $d = [Sw]::Call($d, 'GetNext') }
    foreach ($k in $P.Keys) { $fi = Get-Item -LiteralPath $P[$k]; Write-Host ("  parça {0}: {1} bayt, {2:yyyy-MM-dd HH:mm:ss}" -f $fi.Name, $fi.Length, $fi.LastWriteTime) }
    $fi0 = Get-Item -LiteralPath (Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'); Write-Host ("  montaj (önce): {0} bayt, {1:yyyy-MM-dd HH:mm:ss}" -f $fi0.Length, $fi0.LastWriteTime)
    $t0 = Get-Date
    $asm = Montaj-Belgesi
    Write-Host ("montaj belgesi: {0} ({1:0.0} sn)" -f [Sw]::Call($asm, 'GetPathName'), ((Get-Date) - $t0).TotalSeconds)
    $ext = [Sw]::Get($asm, 'Extension')
    $e = [FareMontaj30]::Etkinlestir($app, $asm); Write-Host "etkinleştirme: '$e'"
    $rb = [Sw]::Call($asm, 'ForceRebuild3', $false); Write-Host "ForceRebuild3: $rb"
    $ww = [Sw]::Call($ext, 'GetWhatsWrongCount'); Write-Host "GetWhatsWrongCount: $ww"
    $ml = [FareMontaj30]::MateListesi($asm); Write-Host "mate'ler:`n$ml"
    $mHata = ([regex]::Matches($ml, 'hata (\d+)') | Where-Object { $_.Groups[1].Value -ne '0' }).Count
    $mSay = ([regex]::Matches($ml, 'hata \d+')).Count
    Write-Host "mate sayısı $mSay, hatalı $mHata"
    $B = Bilesenler $asm
    Write-Host "bileşenler: $($B.Keys.Count)"
    $hepsi = $true
    foreach ($k in @('AltKabuk', 'PCB', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus1', 'YanTus2', 'DPI')) {
        $c = $B[$k]; $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }; $sp = Xf-Sapma $c $tz
        if ($sp[0] -gt 1e-9 -or $sp[1] -gt 1e-6) { $hepsi = $false }
        Write-Host ("  {0}: {1}; sabit={2}; sapma dönme {3:G3} öteleme {4:G3} mm; {5}" -f $k, [Montaj]::Durum($c), [Sw]::Call($c, 'IsFixed'), $sp[0], $sp[1], [IO.Path]::GetFileName([string][Sw]::Call($c, 'GetPathName')))
    }
    Write-Host "tasarım konumunda: $hepsi"
    if (-not $hepsi) { throw 'bileşenler tasarım konumunda değil' }
    # PCB gövde adları (sonraki ölçümler için)
    $pg = @([Sw]::Call($B['PCB'], 'GetBodies2', 0)); Write-Host "PCB gövdeleri ($($pg.Count)): $(($pg | ForEach-Object { [Sw]::Get($_, 'Name') }) -join ' | ')"

    # ---- montaj kesin kutusu → Boyut
    $k6 = @(1e9, 1e9, 1e9, -1e9, -1e9, -1e9); $govde = 0
    foreach ($k in $B.Keys) {
        $bk = [FareMontaj30]::BilesenKutu($B[$k])
        Write-Host ("  kutu {0}: x {1}…{2}, y {3}…{4}, z {5}…{6}" -f $k, (Mm $bk[0]), (Mm $bk[3]), (Mm $bk[1]), (Mm $bk[4]), (Mm $bk[2]), (Mm $bk[5]))
        for ($i = 0; $i -lt 3; $i++) { if ($bk[$i] -lt $k6[$i]) { $k6[$i] = $bk[$i] }; if ($bk[3 + $i] -gt $k6[3 + $i]) { $k6[3 + $i] = $bk[3 + $i] } }
        $govde += @([Sw]::Call($B[$k], 'GetBodies2', 0)).Count
    }
    $fmt = { param([double]$v) $r = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($r - [math]::Round($r)) -lt 1e-9) { '{0:0}' -f $r } else { ($r.ToString('0.0', $inv)).Replace('.', ',') } }
    $boyut = '{0}x{1}x{2}' -f (& $fmt (($k6[3] - $k6[0]) * 1000)), (& $fmt (($k6[4] - $k6[1]) * 1000)), (& $fmt (($k6[5] - $k6[2]) * 1000))
    Write-Host "MONTAJ KESİN KUTU: x $(Mm $k6[0])…$(Mm $k6[3]), y $(Mm $k6[1])…$(Mm $k6[4]), z $(Mm $k6[2])…$(Mm $k6[5]); Boyut $boyut; bileşen gövdeleri $govde"
    $script:doc = $asm
    $cpm = DosyaCpm
    $ozl = @{}; foreach ($a in @('HM Malzeme', 'Adet', 'Boyut', 'Revizyon')) { $v = ''; $r = ''; [void]$cpm.Get4($a, $false, [ref]$v, [ref]$r); $ozl[$a] = $r; Write-Host "  özellik $a = '$r'" }
    if ($ozl['Boyut'] -ne $boyut) { Write-Host "  Boyut güncellendi: '$($ozl['Boyut'])' → '$boyut': $([Sw]::SetProp($cpm, 'Boyut', $boyut))" } else { Write-Host "  Boyut değişmedi ($boyut)" }
    if ($ozl['Revizyon'] -ne '0') { Write-Host "  UYARI: Revizyon '$($ozl['Revizyon'])' (0 bekleniyordu); dokunulmadı" }

    # ---- Kontrol
    $rap = ''; try { $rap = [Kontrol]::Rapor3($asm, $false, $true) } catch { $rap = "Rapor3 istisna: $_" }
    Write-Host "--- Rapor3 (montaj):`n$rap"
    Write-Host "GetWhatsWrongCount (Rapor3 sonrası): $([Sw]::Call($ext, 'GetWhatsWrongCount'))"

    # ---- girişim (tasarım konumu)
    foreach ($g in @(@('A: bileşenler arası', $false, $false), @('B: çok gövdeli parça içi dahil', $true, $false), @('C: temaslar (çakışık = girişim; bilgi)', $false, $true))) {
        $t0 = Get-Date; Write-Host "--- $($g[0])"
        Write-Host ([FareMontaj30]::Girisim($asm, $g[1], $g[2]))
        Write-Host ("  süre {0:0.0} sn" -f ((Get-Date) - $t0).TotalSeconds)
    }

    # ---- kayıt
    $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "kayıt: $s"
    if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $s" }
    $fi = Get-Item -LiteralPath $asmYol; Write-Host ("montaj dosyası: {0} bayt, {1:yyyy-MM-dd HH:mm:ss}" -f $fi.Length, $fi.LastWriteTime)
    Write-Host "açık bırakıldı (bu işin açtıkları): $((Get-Content -LiteralPath $durumDosyasi -Encoding UTF8 -ErrorAction SilentlyContinue) -join ' | ')"
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
