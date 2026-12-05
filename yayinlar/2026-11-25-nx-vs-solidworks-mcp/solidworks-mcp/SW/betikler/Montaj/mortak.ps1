# Montaj betikleri ortak başlığı: ortak.ps1'den SONRA, kilit içinde dot-source edilir.
$betikDir = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
if (-not ('FareMontaj30' -as [type])) { Add-Type -Path "$betikDir\FareMontaj30.cs" }
$durumDosyasi = "$betikDir\acilan_belgeler.txt"   # bu iş için açılan belgelerin tam yolları (sonda yalnız bunlar kapatılır)

$parcaAdlari = [ordered]@{ AltKabuk = 'Alt Kabuk'; PCB = 'PCB Referans'; UstKabuk = 'Üst Kabuk'; SagTus = 'Sağ Tuş'; SolTus = 'Sol Tuş'; Tekerlek = 'Tekerlek'; YanTus = 'Yan Tuş'; DPI = 'DPI Tuşu' }
$P = @{}
foreach ($k in $parcaAdlari.Keys) { $y = Var-Olan $parcaAdlari[$k] 'SLDPRT'; if (-not $y) { throw "parça dosyası yok: $($parcaAdlari[$k])" }; $P[$k] = $y }
$YanTus2Z = 0.01778   # ikinci yan tuş (SW6) +17.78 Z

function Belge-Yol([string]$yol) {
    $d = [Sw]::Call($script:app, 'GetFirstDocument')
    while ($d) { if ([string]::Equals([string][Sw]::Call($d, 'GetPathName'), $yol, [StringComparison]::OrdinalIgnoreCase)) { return $d }; $d = [Sw]::Call($d, 'GetNext') }
    return $null
}
# Belgeyi TAM YOLLA bulur; açık değilse açar (Ensure-Doc) ve açtığını durum dosyasına yazar. Aynı başlıklı başka yoldaki belge açıksa durur.
function Ac-Yol([string]$yol) {
    $d = Belge-Yol $yol
    if ($d) { return $d }
    $ad = [IO.Path]::GetFileName($yol); $adUz = [IO.Path]::GetFileNameWithoutExtension($yol)
    $x = [Sw]::Call($script:app, 'GetFirstDocument')
    while ($x) { $t = [string][Sw]::Call($x, 'GetTitle'); if ($t -eq $ad -or $t -eq $adUz) { throw "aynı başlıklı başka belge açık: $([Sw]::Call($x, 'GetPathName'))" }; $x = [Sw]::Call($x, 'GetNext') }
    Ensure-Doc $yol
    $d = Belge-Yol $yol; if (-not $d) { throw "belge açılamadı: $yol" }
    Add-Content -LiteralPath $script:durumDosyasi -Value $yol -Encoding UTF8
    Write-Host "  açıldı (bu iş): $yol"
    return $d
}
function Montaj-Belgesi {
    $y = Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'; if (-not $y) { throw 'montaj dosyası yok' }
    $script:asmYol = $y
    $a = Belge-Yol $y
    if (-not $a) {
        foreach ($k in $script:P.Keys) { [void](Ac-Yol $script:P[$k]) }
        $a = Ac-Yol $y
    }
    $script:asm = $a; return $a
}
# Bileşen sözlüğü: anahtar → Component2 (Yan Tuş: YanTus1 z≈0, YanTus2 z≈+17.78)
function Bilesenler($asm) {
    $s = @{}
    foreach ($c in @([Sw]::Call($asm, 'GetComponents', $true))) {
        $yol = [string][Sw]::Call($c, 'GetPathName')
        foreach ($k in $script:P.Keys) {
            if ([string]::Equals($yol, $script:P[$k], [StringComparison]::OrdinalIgnoreCase)) {
                if ($k -eq 'YanTus') { $a = [double[]][Sw]::Get([Sw]::Get($c, 'Transform2'), 'ArrayData'); if ([math]::Abs($a[11] - $script:YanTus2Z) -lt 0.004) { $s['YanTus2'] = $c } else { $s['YanTus1'] = $c } }
                else { $s[$k] = $c }
            }
        }
    }
    return $s
}
function Xf-Metin($c) {
    $a = [double[]][Sw]::Get([Sw]::Get($c, 'Transform2'), 'ArrayData')
    return ('R=[{0:0.####},{1:0.####},{2:0.####} | {3:0.####},{4:0.####},{5:0.####} | {6:0.####},{7:0.####},{8:0.####}] t=({9:0.####}, {10:0.####}, {11:0.####}) mm' -f $a[0], $a[1], $a[2], $a[3], $a[4], $a[5], $a[6], $a[7], $a[8], ($a[9]*1000), ($a[10]*1000), ($a[11]*1000))
}
# Tasarım dönüşümünden sapma: dönme (en büyük eleman farkı) ve öteleme (mm)
function Xf-Sapma($c, [double]$tz) {
    $a = [double[]][Sw]::Get([Sw]::Get($c, 'Transform2'), 'ArrayData')
    $b = @(1, 0, 0, 0, 1, 0, 0, 0, 1)
    $r = 0.0; for ($i = 0; $i -lt 9; $i++) { $r = [math]::Max($r, [math]::Abs($a[$i] - $b[$i])) }
    $t = [math]::Sqrt($a[9] * $a[9] + $a[10] * $a[10] + ($a[11] - $tz) * ($a[11] - $tz)) * 1000
    return @($r, $t)
}
function Mm([double]$v) { return [string]::Format([Globalization.CultureInfo]::InvariantCulture, '{0:0.###}', $v * 1000) }
