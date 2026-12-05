# Denetim 4: hareketli bileşenleri montajda dur konumlarına al (serbest serbestlikler), Measure ile boşluklar, girişim; geri al; montajı KAYDETMEDEN kapat.
$ErrorActionPreference = 'Stop'
$dd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj'
Start-Transcript -Path "$dd\d4.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'montaj-denetci-d4' 5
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
    Write-Host '--- Measure öz sınaması (tasarım konumu; şartname: nub–plunger 0.200, kol nubu 0.200, DPI flanşı 0.200, aks ucu 0.200)'
    [void](Olc 'SagTus' '' 'PCB' 'SW2 Plunger' 'Sağ Tuş ↔ SW2 Plunger')
    [void](Olc 'SolTus' '' 'PCB' 'SW1 Plunger' 'Sol Tuş ↔ SW1 Plunger')
    [void](Olc 'YanTus1' '' 'PCB' 'SW5 Plunger' 'Yan Tuş 1 ↔ SW5 Plunger')
    [void](Olc 'DPI' '' 'PCB' 'SW4 Plunger' 'DPI ↔ SW4 Plunger')
    [void](Olc 'Tekerlek' '' 'PCB' 'SW3 Plunger' 'Tekerlek ↔ SW3 Plunger')
    [void](Olc 'SolTus' '' 'PCB' 'Enkoder' 'Sol Tuş ↔ EC10E (tasarım)' 0.004)
    [void](Olc 'UstKabuk' '' 'PCB' 'Enkoder' 'Üst Kabuk ↔ EC10E (şartname kubbe iç yüzü 1.43)' 0.004)

    # ---- dur konumlarına al
    function Koy($c, [double[]]$a) { [Sw]::Set($c, 'Transform2', [Sw]::Call($script:mu, 'CreateTransform', $a)) }
    $hedef = @{}
    foreach ($k in @('SagTus', 'SolTus', 'YanTus1', 'YanTus2')) {
        $o = $dur.$k; $u = [double[]]$o.u; $p = [double[]]$o.p
        $hedef[$k] = [MontajDenetci30Bag]::Bilesim($tasarim[$k], [MontajDenetci30Bag]::Don($u[0], $u[1], $u[2], $p[0], $p[1], $p[2], [double]$o.th))
    }
    $hedef['DPI'] = [MontajDenetci30Bag]::Bilesim($tasarim['DPI'], [MontajDenetci30Bag]::Otele(0, -[double]$dur.DPI.s, 0))
    foreach ($k in $hedef.Keys) { Koy $B[$k] $hedef[$k] }
    [void][Sw]::Call($ext, 'Rebuild', 4)
    foreach ($k in $hedef.Keys) { $a = [MontajDenetci30Bag]::BilesenXf($B[$k]); $m = 0.0; for ($i = 0; $i -lt 12; $i++) { $m = [math]::Max($m, [math]::Abs($a[$i] - $hedef[$k][$i])) }; Write-Host ("  {0} dur konumunda (rebuild sonrası en büyük fark {1:0.#########})" -f $k, $m); if ($m -gt 1e-7) { throw "$k dur konumunda kalmadı" } }
    Write-Host "WhatsWrong: $([Sw]::Call($ext, 'GetWhatsWrongCount'))"
    Write-Host '--- tam basılı boşluklar (Measure)'
    [void](Olc 'SolTus' '' 'PCB' 'Enkoder Gövde' 'Sol Tuş (basılı) ↔ EC10E gövde kutusu' 0.004)
    [void](Olc 'SolTus' '' 'PCB' 'Enkoder Göbek' 'Sol Tuş (basılı) ↔ EC10E göbek silindiri' 0.004)
    [void](Olc 'SagTus' '' 'PCB' 'Enkoder' 'Sağ Tuş (basılı) ↔ EC10E' 0.004)
    [void](Olc 'SolTus' '' 'Tekerlek' '' 'Sol Tuş (basılı) ↔ Tekerlek' 0.004)
    [void](Olc 'SagTus' '' 'Tekerlek' '' 'Sağ Tuş (basılı) ↔ Tekerlek' 0.004)
    [void](Olc 'SagTus' '' 'PCB' 'Kart' 'Sağ Tuş (basılı) ↔ Kart' 0.004)
    [void](Olc 'SolTus' '' 'PCB' 'Dupont' 'Sol Tuş (basılı) ↔ Dupont' 0.004)
    [void](Olc 'SolTus' '' 'PCB' 'USB' 'Sol Tuş (basılı) ↔ USB' 0.004)
    [void](Olc 'SagTus' '' 'UstKabuk' '' 'Sağ Tuş (basılı) ↔ Üst Kabuk' 0.002)
    [void](Olc 'SolTus' '' 'UstKabuk' '' 'Sol Tuş (basılı) ↔ Üst Kabuk' 0.002)
    [void](Olc 'SagTus' '' 'SolTus' '' 'Sağ Tuş ↔ Sol Tuş (ikisi basılı)' 0.002)
    [void](Olc 'YanTus1' '' 'UstKabuk' '' 'Yan Tuş 1 (basılı) ↔ Üst Kabuk' 0.002)
    [void](Olc 'YanTus2' '' 'UstKabuk' '' 'Yan Tuş 2 (basılı) ↔ Üst Kabuk' 0.002)
    [void](Olc 'YanTus1' '' 'PCB' 'Kart' 'Yan Tuş 1 (basılı) ↔ Kart' 0.004)
    [void](Olc 'DPI' '' 'UstKabuk' '' 'DPI (basılı) ↔ Üst Kabuk' 0.002)
    Write-Host '--- girişim, hepsi basılı (A: bileşenler arası)'
    Write-Host ([MontajDenetci30Bag]::Girisim($asm, $false, $false))
    # ---- geri al
    foreach ($k in $hedef.Keys) { Koy $B[$k] $tasarim[$k] }
    [void][Sw]::Call($ext, 'Rebuild', 4); [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $hepsi = $true; foreach ($k in $B.Keys) { $a = [MontajDenetci30Bag]::BilesenXf($B[$k]); for ($i = 0; $i -lt 12; $i++) { if ([math]::Abs($a[$i] - $tasarim[$k][$i]) -gt 1e-9) { $hepsi = $false } } }
    Write-Host "geri alındı, hepsi tasarım konumunda: $hepsi | WhatsWrong $([Sw]::Call($ext, 'GetWhatsWrongCount'))"
    Write-Host '--- girişim, tasarım konumu (A, tekrar)'
    Write-Host ([MontajDenetci30Bag]::Girisim($asm, $false, $false))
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
