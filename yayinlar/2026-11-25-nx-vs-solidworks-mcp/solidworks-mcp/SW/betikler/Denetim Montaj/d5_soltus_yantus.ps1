# Denetim 5 (sol tuş – yan tuş, ek): hareketli bileşenleri montajda dur konumlarına al (serbest serbestlikler), Measure ile boşluklar, girişim; geri al; montajı KAYDETMEDEN kapat.
$ErrorActionPreference = 'Stop'
$dd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj'
Start-Transcript -Path "$dd\d5.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'montaj-denetci-d5' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd\dortak.ps1"
    $asm = Montaj-Ac
    $B = Bilesen-Sozluk $asm
    $ext = [Sw]::Get($asm, 'Extension'); $mu = [Sw]::Call($app, 'GetMathUtility')
    $dur = Get-Content -LiteralPath "$dd\dur_konumlari.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $tasarim = @{}; foreach ($k in $B.Keys) { $tasarim[$k] = [MontajDenetci30Bag]::BilesenXf($B[$k]) }
    function Olc([string]$ka, [string]$fa, [string]$kb, [string]$fb, [string]$etiket, [double]$pay = 0.003) {
        $bilgi = ''; $t0 = Get-Date
        $r = [MontajDenetci30Bag]::Olc($script:asm, $script:B[$ka], $fa, $script:B[$kb], $fb, $pay, [ref]$bilgi)
        $s = if ($r[0] -gt 1) { "> $($pay * 1000) mm" } else { "$(Mm $r[0]) mm" }
        Write-Host ("  {0}: {1} ({2} çift, {3:0.0} sn) {4} {5}" -f $etiket, $s, $r[1], ((Get-Date) - $t0).TotalSeconds, $bilgi, [MontajDenetci30Bag]::OlcumHata)
        return $r[0]
    }

    function Koy($c, [double[]]$a) { [Sw]::Set($c, 'Transform2', [Sw]::Call($script:mu, 'CreateTransform', $a)) }
    $hedef = @{}
    foreach ($k in @('SolTus', 'YanTus1', 'YanTus2')) { $o = $dur.$k; $u = [double[]]$o.u; $p = [double[]]$o.p; $hedef[$k] = [MontajDenetci30Bag]::Bilesim($tasarim[$k], [MontajDenetci30Bag]::Don($u[0], $u[1], $u[2], $p[0], $p[1], $p[2], [double]$o.th)) }
    function Durum([string[]]$basili, [string]$etiket) {
        foreach ($k in @('SolTus', 'YanTus1', 'YanTus2')) { if ($basili -contains $k) { Koy $script:B[$k] $script:hedef[$k] } else { Koy $script:B[$k] $script:tasarim[$k] } }
        [void][Sw]::Call($script:ext, 'Rebuild', 4)
        Write-Host "--- $etiket"
        [void](Olc 'SolTus' '' 'YanTus1' '' '  Sol Tuş ↔ Yan Tuş 1' 0.003)
        [void](Olc 'SolTus' '' 'YanTus2' '' '  Sol Tuş ↔ Yan Tuş 2' 0.003)
    }
    Durum @() 'tasarım konumu'
    Durum @('YanTus1', 'YanTus2') 'yalnız yan tuşlar basılı'
    Durum @('SolTus') 'yalnız sol tuş basılı'
    Durum @('SolTus', 'YanTus1', 'YanTus2') 'sol tuş ve yan tuşlar basılı'
    # geçici gövdeyle kesişim derinliği (sol tuş + yan tuş 1 basılı)
    $g1 = [MontajDenetci30Bag]::Gecici($app, $B['SolTus'], $null, ''); $g2 = [MontajDenetci30Bag]::Gecici($app, $B['YanTus1'], $null, ''); $g3 = [MontajDenetci30Bag]::Gecici($app, $B['YanTus2'], $null, '')
    Write-Host ([MontajDenetci30Bag]::KesisimListesi($g1, @($g2 + $g3), 0))
    Write-Host ([MontajDenetci30Bag]::Girisim($asm, $false, $false))
    # yan tuş açısı taraması (sol tuş basılı): temas başlayan yan tuş açısı
    $o = $dur.YanTus1; $u = [double[]]$o.u; $p = [double[]]$o.p
    $r = [MontajDenetci30Bag]::DurAciK($app, $B['YanTus1'], '', $u[0], $u[1], $u[2], $p[0], $p[1], $p[2], -0.2, $g1, 1e-7, 20)
    Write-Host ("  sol tuş basılıyken (montajdaki konum: yan tuş zaten dur konumunda) yan tuş 1'in ek dönmesiyle ilk temas: {0} rad (hacim {1} / {2})" -f $r[0], $r[1], $r[2])
    foreach ($k in @('SolTus', 'YanTus1', 'YanTus2')) { Koy $B[$k] $tasarim[$k] }
    [void][Sw]::Call($ext, 'Rebuild', 4)
    $g1 = [MontajDenetci30Bag]::Gecici($app, $B['SolTus'], [MontajDenetci30Bag]::Don(1, 0, 0, 0, 0.033, 0.018, [double]$dur.SolTus.th), '')
    $r = [MontajDenetci30Bag]::DurAciK($app, $B['YanTus1'], '', $u[0], $u[1], $u[2], $p[0], $p[1], $p[2], [double]$o.th, $g1, 1e-7, 20)
    Write-Host ("  sol tuş tam basılı, yan tuş 1 tasarımdan döndürülürken ilk temas açısı: {0} rad (dur açısı {1}) hacim {2} / {3}" -f $r[0], $o.th, $r[1], $r[2])
    $hepsi = $true; foreach ($k in $B.Keys) { $a = [MontajDenetci30Bag]::BilesenXf($B[$k]); for ($i = 0; $i -lt 12; $i++) { if ([math]::Abs($a[$i] - $tasarim[$k][$i]) -gt 1e-9) { $hepsi = $false } } }
    Write-Host "geri alındı, hepsi tasarım konumunda: $hepsi"
    [MontajDenetci30Bag]::Temizle()
    # ---- kapat (yalnız bu denetim açtıysa), KAYDETMEDEN
    $fi0 = (Get-Item -LiteralPath $asmYol).LastWriteTime
    if ((Test-Path -LiteralPath $acanDosya) -and ((Get-Content -LiteralPath $acanDosya -Raw -Encoding UTF8).Trim() -eq $asmYol)) {
        $t = [string][Sw]::Call($asm, 'GetTitle'); if ([string]::IsNullOrWhiteSpace($t)) { throw 'boş başlık' }
        Write-Host "kapatılıyor (kaydedilmeden; kirli $([Sw]::Call($asm, 'GetSaveFlag'))): $t"
        [void][Sw]::Call($app, 'CloseDoc', $t)
        Remove-Item -LiteralPath $acanDosya -Force
    } else { Write-Host 'montajı bu denetim açmadı; açık bırakıldı' }
    Write-Host "açık belgeler (sonra):"; (Belgeler-Yol) | ForEach-Object { Write-Host "  $_" }
    $fi = Get-Item -LiteralPath $asmYol
    Write-Host ("montaj dosyası: {0} bayt, {1:yyyy-MM-dd HH:mm:ss} (önce {2:yyyy-MM-dd HH:mm:ss})" -f $fi.Length, $fi.LastWriteTime, $fi0)
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; try { if ($hedef -and $tasarim) { foreach ($k in $hedef.Keys) { Koy $B[$k] $tasarim[$k] }; [void][Sw]::Call($ext, 'Rebuild', 4); Write-Host 'hata sonrası tasarım konumuna geri alındı' } } catch { Write-Host "geri alma hatası: $_" }; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
