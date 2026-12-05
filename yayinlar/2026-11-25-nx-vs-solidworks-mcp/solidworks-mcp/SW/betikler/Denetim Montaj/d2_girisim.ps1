# Denetim 2: tasarım konumunda girişim (A/B/C), tasarım konumunda kritik boşluklar, sensör optik ekseni. KAYDETMEZ.
$ErrorActionPreference = 'Stop'
$dd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj'
Start-Transcript -Path "$dd\d2.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'montaj-denetci-d2' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd\dortak.ps1"
    $asm = Montaj-Ac
    $B = Bilesen-Sozluk $asm
    foreach ($k in $B.Keys) { $a = [MontajDenetci30Bag]::BilesenXf($B[$k]); $tz = if ($k -eq 'YanTus2') { 0.01778 } else { 0 }; $s = 0.0; for ($i = 0; $i -lt 9; $i++) { $s = [math]::Max($s, [math]::Abs($a[$i] - @(1,0,0,0,1,0,0,0,1)[$i])) }; $t = [math]::Abs($a[9]) + [math]::Abs($a[10]) + [math]::Abs($a[11] - $tz); if ($s -gt 1e-9 -or $t -gt 1e-9) { throw "tasarım konumunda değil: $k" } }
    Write-Host 'bütün bileşenler tasarım konumunda'
    $t0 = Get-Date
    Write-Host '--- A: bileşenler arası (çakışık girişim değil, çok gövde parça içi hariç)'
    Write-Host ([MontajDenetci30Bag]::Girisim($asm, $false, $false))
    Write-Host '--- B: çok gövdeli parça içi dahil'
    Write-Host ([MontajDenetci30Bag]::Girisim($asm, $true, $false))
    Write-Host '--- C: çakışık yüzler girişim sayılır (temaslar)'
    Write-Host ([MontajDenetci30Bag]::Girisim($asm, $false, $true))
    Write-Host "  girişim süresi $([math]::Round(((Get-Date) - $t0).TotalSeconds, 1)) sn"

    # ---- tasarım konumunda boşluklar (geçici gövde kopyaları, IEntity.GetDistance)
    function Mesafe([object[]]$a, [object[]]$b, [string]$etiket, [double]$pay = 0.005) {
        $ad = ''; $r = [MontajDenetci30Bag]::MinMesafe($a, $b, $pay, [ref]$ad)
        if ($r[0] -gt 1) { Write-Host ("  {0}: > {1} mm" -f $etiket, ($pay * 1000)); return 1e9 }
        Write-Host ("  {0}: {1} mm ({2}; p1 ({3}, {4}, {5}) p2 ({6}, {7}, {8}))" -f $etiket, (Mm $r[0]), $ad, (Mm $r[1]), (Mm $r[2]), (Mm $r[3]), (Mm $r[4]), (Mm $r[5]), (Mm $r[6]))
        return $r[0]
    }
    $pcb = $B['PCB']
    $G = @{}; foreach ($k in $B.Keys) { $G[$k] = [MontajDenetci30Bag]::Gecici($app, $B[$k], $null, '') }
    $plunger = @{}; $d2f = @{}
    foreach ($n in 1..6) { $plunger[$n] = [MontajDenetci30Bag]::Gecici($app, $pcb, $null, "SW$n Plunger"); $d2f[$n] = [MontajDenetci30Bag]::Gecici($app, $pcb, $null, "SW$n D2F") }
    $ec = @(([MontajDenetci30Bag]::Gecici($app, $pcb, $null, 'Enkoder Gövde')) + ([MontajDenetci30Bag]::Gecici($app, $pcb, $null, 'Enkoder Göbek')))
    Write-Host '--- tasarım konumu boşlukları'
    foreach ($k in @('SagTus', 'SolTus', 'YanTus1', 'YanTus2', 'DPI', 'Tekerlek')) {
        foreach ($n in 1..6) { [void](Mesafe $G[$k] $plunger[$n] "$k ↔ SW$n Plunger" 0.003) }
    }
    foreach ($k in @('SolTus', 'SagTus', 'UstKabuk', 'Tekerlek')) { [void](Mesafe $G[$k] $ec "$k ↔ EC10E (gövde + göbek)" 0.005) }
    foreach ($k in @('SagTus', 'SolTus', 'YanTus1', 'YanTus2', 'DPI', 'Tekerlek')) { [void](Mesafe $G[$k] $G['UstKabuk'] "$k ↔ Üst Kabuk" 0.003) }
    [void](Mesafe $G['Tekerlek'] $G['AltKabuk'] 'Tekerlek ↔ Alt Kabuk' 0.005)
    [void](Mesafe $G['SagTus'] $G['SolTus'] 'Sağ Tuş ↔ Sol Tuş' 0.02)
    [void](Mesafe $G['SolTus'] $G['Tekerlek'] 'Sol Tuş ↔ Tekerlek' 0.005)
    [void](Mesafe $G['SagTus'] $G['Tekerlek'] 'Sağ Tuş ↔ Tekerlek' 0.005)
    [void](Mesafe $G['AltKabuk'] $G['PCB'] 'Alt Kabuk ↔ PCB' 0.005)

    # ---- sensör optik ekseni (x 0, z +10.927): eksen üstündeki noktaların her bileşene en kısa mesafesi
    Write-Host '--- sensör optik ekseni x 0, z 10.927'
    foreach ($y in @(0.0, 0.0004, 0.0008, 0.0014, 0.002, 0.0024, 0.003, 0.004, 0.005, 0.0058)) {
        $satir = "  y $(Mm $y):"
        foreach ($k in @('AltKabuk', 'PCB', 'UstKabuk')) { $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($G[$k], 0, $y, 0.010927, [ref]$ad); $satir += (" {0} {1} mm ({2}; en yakın ({3}, {4}, {5}))" -f $k, (Mm $r[0]), $ad, (Mm $r[1]), (Mm $r[2]), (Mm $r[3])) }
        Write-Host $satir
    }
    # Alt Kabuk lens penceresi kenarları: pencere ortasından ±X, ±Z yönünde en yakın yüz noktası
    $ad = ''; $r = [MontajDenetci30Bag]::NoktaMesafe($G['AltKabuk'], 0, 0.0014, 0.010927, [ref]$ad); Write-Host ("  pencere ortası (y 1.4) → en yakın Alt Kabuk yüzü {0} mm, nokta ({1}, {2}, {3})" -f (Mm $r[0]), (Mm $r[1]), (Mm $r[2]), (Mm $r[3]))
    foreach ($p in @(@(0.009, 0.0014, 0.010927), @(-0.009, 0.0014, 0.010927), @(0, 0.0014, 0.0209), @(0, 0.0014, 0.0009))) { $r = [MontajDenetci30Bag]::NoktaMesafe($G['AltKabuk'], $p[0], $p[1], $p[2], [ref]$ad); Write-Host ("  nokta ({0}, {1}, {2}) → Alt Kabuk {3} mm, en yakın ({4}, {5}, {6})" -f (Mm $p[0]), (Mm $p[1]), (Mm $p[2]), (Mm $r[0]), (Mm $r[1]), (Mm $r[2]), (Mm $r[3])) }
    $sen = [MontajDenetci30Bag]::Gecici($app, $pcb, $null, 'PMW3360')
    foreach ($yn in @(@(1,0,0), @(-1,0,0), @(0,1,0), @(0,-1,0), @(0,0,1), @(0,0,-1))) { $p = [MontajDenetci30Bag]::UcNokta($sen, $yn[0], $yn[1], $yn[2]); Write-Host ("  PMW3360 uç ({0},{1},{2}): ({3}, {4}, {5})" -f $yn[0], $yn[1], $yn[2], (Mm $p[0]), (Mm $p[1]), (Mm $p[2])) }
    [MontajDenetci30Bag]::Temizle()
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
