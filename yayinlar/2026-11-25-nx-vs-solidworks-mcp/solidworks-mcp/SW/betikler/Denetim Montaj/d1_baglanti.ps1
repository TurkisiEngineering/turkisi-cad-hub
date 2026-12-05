# Denetim 1: bağlantılar, yeniden oluşturma, mate'ler, özellikler, parça kesin kutuları, serbestlik (sürükleme + geri alma). KAYDETMEZ.
$ErrorActionPreference = 'Stop'
$dd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj'
Start-Transcript -Path "$dd\d1.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'montaj-denetci-d1' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd\dortak.ps1"
    $fi = Get-Item -LiteralPath $asmYol
    Write-Host ("montaj dosyası: {0} | {1} bayt | {2:yyyy-MM-dd HH:mm:ss}" -f $fi.FullName, $fi.Length, $fi.LastWriteTime)
    Write-Host "açık belgeler (önce):"; (Belgeler-Yol) | ForEach-Object { Write-Host "  $_" }
    $asm = Montaj-Ac
    Write-Host "belge yolu: $([Sw]::Call($asm, 'GetPathName')) | başlık: $([Sw]::Call($asm, 'GetTitle')) | tip $([Sw]::Call($asm, 'GetType'))"
    $ext = [Sw]::Get($asm, 'Extension')
    Write-Host "açılışta kirli: $([Sw]::Call($asm, 'GetSaveFlag'))"
    $rb = [Sw]::Call($asm, 'ForceRebuild3', $false)
    Write-Host "ForceRebuild3: $rb | GetWhatsWrongCount: $([Sw]::Call($ext, 'GetWhatsWrongCount'))"
    Write-Host ([MontajDenetci30Bag]::AgacHatalari($asm))
    Write-Host "--- bileşenler"
    Write-Host ([MontajDenetci30Bag]::Bilesenler($asm))
    Write-Host "--- bağımlılıklar (GetDependencies2)"
    $dep = @([Sw]::Call($asm, 'GetDependencies2', $true, $true, $false))
    for ($i = 0; $i -lt $dep.Count; $i += 2) { $p = [string]$dep[$i + 1]; Write-Host ("  {0} <{1}> var: {2}" -f $dep[$i], $p, (Test-Path -LiteralPath $p)) }
    Write-Host "--- mate'ler"
    Write-Host ([MontajDenetci30Bag]::Mateler($asm))
    Write-Host "--- özellikler (dosya)"
    $cpm = [System.__ComObject].InvokeMember('CustomPropertyManager', [Reflection.BindingFlags]::GetProperty, $null, $ext, @(''))
    foreach ($ad in @([Sw]::Call($cpm, 'GetNames'))) { Write-Host "  '$ad' = '$([Sw]::GetPropRaw($cpm, $ad))' (çözülmüş '$([Sw]::GetPropResolved($cpm, $ad))')" }
    $konf = [Sw]::Call($asm, 'GetActiveConfiguration'); $kcpm = [Sw]::Get($konf, 'CustomPropertyManager')
    Write-Host "--- özellikler (konfigürasyon '$([Sw]::Get($konf, 'Name'))')"
    foreach ($ad in @([Sw]::Call($kcpm, 'GetNames'))) { if ($ad) { Write-Host "  '$ad' = '$([Sw]::GetPropRaw($kcpm, $ad))'" } }
    $B = Bilesen-Sozluk $asm
    Write-Host "anahtarlar: $($B.Keys -join ', ')"
    Write-Host "--- parça koordinatında kesin kutular (STL karşılaştırması için)"
    foreach ($k in $B.Keys) { $q = [MontajDenetci30Bag]::ParcaKutu($B[$k]); Write-Host ("  KUTU {0}: x {1} … {2}; y {3} … {4}; z {5} … {6}" -f $k, (Mm $q[0]), (Mm $q[3]), (Mm $q[1]), (Mm $q[4]), (Mm $q[2]), (Mm $q[5])) }
    # montaj kutusu (montaj koordinatı): gövde kopyaları
    $k6 = @(1e9, 1e9, 1e9, -1e9, -1e9, -1e9)
    foreach ($k in $B.Keys) {
        $g = [MontajDenetci30Bag]::Gecici($app, $B[$k], $null, '')
        foreach ($y in @(@(1, 0, 0, 3, 0), @(-1, 0, 0, 0, 0), @(0, 1, 0, 4, 1), @(0, -1, 0, 1, 1), @(0, 0, 1, 5, 2), @(0, 0, -1, 2, 2))) {
            $p = [MontajDenetci30Bag]::UcNokta($g, $y[0], $y[1], $y[2]); $v = $p[$y[4]]
            if ($y[3] -lt 3) { if ($v -lt $k6[$y[3]]) { $k6[$y[3]] = $v } } else { if ($v -gt $k6[$y[3]]) { $k6[$y[3]] = $v } }
        }
    }
    Write-Host ("MONTAJ KESİN KUTU: x {0}…{1}, y {2}…{3}, z {4}…{5} → {6} x {7} x {8}" -f (Mm $k6[0]), (Mm $k6[3]), (Mm $k6[1]), (Mm $k6[4]), (Mm $k6[2]), (Mm $k6[5]), (Mm ($k6[3] - $k6[0])), (Mm ($k6[4] - $k6[1])), (Mm ($k6[5] - $k6[2])))
    [MontajDenetci30Bag]::Temizle()

    # ---------------- serbestlik: Transform2 + Rebuild(4); sonuç tasarım ve uygulanan konumla karşılaştırılır; sonra tasarıma geri
    $mu = [Sw]::Call($app, 'GetMathUtility')
    $tasarim = @{}; foreach ($k in $B.Keys) { $tasarim[$k] = [MontajDenetci30Bag]::BilesenXf($B[$k]) }
    function Fark([double[]]$a, [double[]]$b) { $r = 0.0; for ($i = 0; $i -lt 9; $i++) { $r = [math]::Max($r, [math]::Abs($a[$i] - $b[$i])) }; $t = 0.0; for ($i = 9; $i -lt 12; $i++) { $t = [math]::Max($t, [math]::Abs($a[$i] - $b[$i]) * 1000) }; return @($r, $t) }
    function Koy($c, [double[]]$a) { [Sw]::Set($c, 'Transform2', [Sw]::Call($script:mu, 'CreateTransform', $a)); [void][Sw]::Call($script:ext, 'Rebuild', 4) }
    $ozet = New-Object System.Collections.Generic.List[string]
    function Dene([string]$k, [string]$ad, [double[]]$hareket, [string]$beklenen) {
        $c = $script:B[$k]; $t0 = $script:tasarim[$k]
        $uyg = [MontajDenetci30Bag]::Bilesim($t0, $hareket)
        Koy $c $uyg
        $son = [MontajDenetci30Bag]::BilesenXf($c)
        $ft = Fark $son $t0; $fu = Fark $son $uyg
        $durum = if ($ft[0] -lt 1e-7 -and $ft[1] -lt 1e-4) { 'geri döndü' } elseif ($fu[0] -lt 1e-6 -and $fu[1] -lt 1e-3) { 'kaldı' } else { 'başka konum' }
        $gec = if (($beklenen -eq 'serbest' -and $durum -eq 'kaldı') -or ($beklenen -eq 'kilitli' -and $durum -eq 'geri döndü')) { 'GEÇTİ' } else { 'KALDI' }
        $m = ('{0,-9} {1,-34} beklenen {2,-8} → {3,-11} {4} | tasarımdan dönme {5:0.######} öteleme {6:0.####} mm; uygulanandan {7:0.######} / {8:0.####} mm' -f $k, $ad, $beklenen, $durum, $gec, $ft[0], $ft[1], $fu[0], $fu[1])
        Write-Host "  $m"; $script:ozet.Add($gec)
        Koy $c $t0
        $g = Fark ([MontajDenetci30Bag]::BilesenXf($c)) $t0
        if ($g[0] -gt 1e-7 -or $g[1] -gt 1e-4) { throw "geri alınamadı: $k ($($g[0]), $($g[1]) mm)" }
    }
    $d = [math]::PI / 180
    Dene 'AltKabuk' 'öteleme (1,1,1)' ([MontajDenetci30Bag]::Otele(0.001, 0.001, 0.001)) 'kilitli'
    Dene 'AltKabuk' 'Y çevresinde 3°' ([MontajDenetci30Bag]::Don(0, 1, 0, 0, 0, 0, 3 * $d)) 'kilitli'
    Dene 'PCB' 'öteleme Y 1' ([MontajDenetci30Bag]::Otele(0, 0.001, 0)) 'kilitli'
    Dene 'PCB' 'Z çevresinde 2°' ([MontajDenetci30Bag]::Don(0, 0, 1, 0, 0, 0, 2 * $d)) 'kilitli'
    Dene 'UstKabuk' 'öteleme X 1' ([MontajDenetci30Bag]::Otele(0.001, 0, 0)) 'kilitli'
    Dene 'UstKabuk' 'X çevresinde 2°' ([MontajDenetci30Bag]::Don(1, 0, 0, 0, 0, 0, 2 * $d)) 'kilitli'
    foreach ($k in @('SagTus', 'SolTus')) {
        Dene $k 'menteşe ekseninde −1.5°' ([MontajDenetci30Bag]::Don(1, 0, 0, 0, 0.033, 0.018, -1.5 * $d)) 'serbest'
        Dene $k 'menteşe ekseninde +4°' ([MontajDenetci30Bag]::Don(1, 0, 0, 0, 0.033, 0.018, 4 * $d)) 'serbest'
        Dene $k 'öteleme X 0.5' ([MontajDenetci30Bag]::Otele(0.0005, 0, 0)) 'kilitli'
        Dene $k 'öteleme Z 0.5' ([MontajDenetci30Bag]::Otele(0, 0, 0.0005)) 'kilitli'
        Dene $k 'Y çevresinde 2° (menteşe noktası)' ([MontajDenetci30Bag]::Don(0, 1, 0, 0.019, 0.033, 0.018, 2 * $d)) 'kilitli'
    }
    foreach ($k in @('YanTus1', 'YanTus2')) {
        Dene $k 'pim ekseninde 4°' ([MontajDenetci30Bag]::Don(0, 0, 1, -0.026, 0.014, 0, 4 * $d)) 'serbest'
        Dene $k 'pim ekseninde −6°' ([MontajDenetci30Bag]::Don(0, 0, 1, -0.026, 0.014, 0, -6 * $d)) 'serbest'
        Dene $k 'öteleme Z 0.5' ([MontajDenetci30Bag]::Otele(0, 0, 0.0005)) 'kilitli'
        Dene $k 'öteleme X 0.3' ([MontajDenetci30Bag]::Otele(0.0003, 0, 0)) 'kilitli'
        Dene $k 'X çevresinde 2°' ([MontajDenetci30Bag]::Don(1, 0, 0, -0.026, 0.014, 0, 2 * $d)) 'kilitli'
    }
    Dene 'DPI' 'öteleme Y −0.9' ([MontajDenetci30Bag]::Otele(0, -0.0009, 0)) 'serbest'
    Dene 'DPI' 'öteleme Y +0.5' ([MontajDenetci30Bag]::Otele(0, 0.0005, 0)) 'serbest'
    Dene 'DPI' 'kendi ekseninde 5°' ([MontajDenetci30Bag]::Don(0, 1, 0, 0.00067, 0, -0.002413, 5 * $d)) 'kilitli'
    Dene 'DPI' 'öteleme X 0.3' ([MontajDenetci30Bag]::Otele(0.0003, 0, 0)) 'kilitli'
    Dene 'DPI' 'öteleme Z 0.3' ([MontajDenetci30Bag]::Otele(0, 0, 0.0003)) 'kilitli'
    Dene 'Tekerlek' 'aks çevresinde 20°' ([MontajDenetci30Bag]::Don(1, 0, 0, 0, 0.014445, -0.017693, 20 * $d)) 'serbest'
    Dene 'Tekerlek' 'aks çevresinde −90°' ([MontajDenetci30Bag]::Don(1, 0, 0, 0, 0.014445, -0.017693, -90 * $d)) 'serbest'
    Dene 'Tekerlek' 'öteleme X 0.5' ([MontajDenetci30Bag]::Otele(0.0005, 0, 0)) 'kilitli'
    Dene 'Tekerlek' 'öteleme Y 0.5' ([MontajDenetci30Bag]::Otele(0, 0.0005, 0)) 'kilitli'
    Dene 'Tekerlek' 'Z çevresinde −2° (orta tık)' ([MontajDenetci30Bag]::Don(0, 0, 1, -0.00849, 0.014445, -0.017693, -2 * $d)) 'kilitli'
    $kal = @($ozet | Where-Object { $_ -eq 'KALDI' }).Count
    Write-Host "SERBESTLİK ÖZETİ: $($ozet.Count) deneme, $kal KALDI"
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $hepsi = $true; foreach ($k in $B.Keys) { $g = Fark ([MontajDenetci30Bag]::BilesenXf($B[$k])) $tasarim[$k]; if ($g[0] -gt 1e-7 -or $g[1] -gt 1e-4) { $hepsi = $false; Write-Host "  SAPMA $k" } }
    Write-Host "son durumda hepsi tasarım konumunda: $hepsi | WhatsWrong $([Sw]::Call($ext, 'GetWhatsWrongCount')) | kirli $([Sw]::Call($asm, 'GetSaveFlag')) (kaydedilmeyecek)"
    Write-Host ([MontajDenetci30Bag]::Mateler($asm))
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
