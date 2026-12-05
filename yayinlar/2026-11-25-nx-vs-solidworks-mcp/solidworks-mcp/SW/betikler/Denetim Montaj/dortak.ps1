# Denetim ortak başlığı: ortak.ps1'den SONRA, kilit içinde dot-source edilir. Montajı DEĞİŞTİRMEZ, KAYDETMEZ.
$dd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj'
$null = [Reflection.Assembly]::LoadFrom('C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\api\redist\SolidWorks.Interop.sldworks.dll')   # çalışma anında çözülsün
if (-not ('MontajDenetci30Bag' -as [type])) { Add-Type -Path "$dd\MontajDenetci30.cs" -ReferencedAssemblies 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\api\redist\SolidWorks.Interop.sldworks.dll' }
$acanDosya = "$dd\acan_ben.txt"   # montajı bu denetim açtıysa yolu burada; son betik yalnız o zaman kapatır
$asmYol = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-016 Oyuncu Faresi Montajı.SLDASM'
function Belgeler-Yol { $l = @(); $d = [Sw]::Call($script:app, 'GetFirstDocument'); while ($d) { $l += ('{0} <{1}>' -f [Sw]::Call($d, 'GetTitle'), [Sw]::Call($d, 'GetPathName')); $d = [Sw]::Call($d, 'GetNext') }; return , $l }
function Belge-Yol([string]$yol) {
    $d = [Sw]::Call($script:app, 'GetFirstDocument')
    while ($d) { if ([string]::Equals([string][Sw]::Call($d, 'GetPathName'), $yol, [StringComparison]::OrdinalIgnoreCase)) { return $d }; $d = [Sw]::Call($d, 'GetNext') }
    return $null
}
function Montaj-Ac {
    if (-not (Test-Path -LiteralPath $script:asmYol)) { throw "montaj dosyası yok: $($script:asmYol)" }
    $a = Belge-Yol $script:asmYol
    if ($a) { Write-Host "montaj zaten açık (yolla eşlendi)"; return $a }
    $ad = [IO.Path]::GetFileName($script:asmYol)
    $x = [Sw]::Call($script:app, 'GetFirstDocument')
    while ($x) { $t = [string][Sw]::Call($x, 'GetTitle'); if ($t -eq $ad -or $t -eq [IO.Path]::GetFileNameWithoutExtension($ad)) { throw "aynı başlıklı başka belge açık: $([Sw]::Call($x, 'GetPathName'))" }; $x = [Sw]::Call($x, 'GetNext') }
    Ensure-Doc $script:asmYol
    $a = Belge-Yol $script:asmYol; if (-not $a) { throw 'montaj açılamadı' }
    Set-Content -LiteralPath $script:acanDosya -Value $script:asmYol -Encoding UTF8
    Write-Host "montaj diskten açıldı (bu denetim): $($script:asmYol)"
    return $a
}
# Bileşen sözlüğü: dosya adına göre anahtar; Yan Tuş: z öteleme ile 1/2
function Bilesen-Sozluk($asm) {
    $s = [ordered]@{}
    foreach ($c in @([Sw]::Call($asm, 'GetComponents', $true))) {
        $ad = [IO.Path]::GetFileNameWithoutExtension([string][Sw]::Call($c, 'GetPathName'))
        $k = switch -regex ($ad) { 'Alt Kabuk$' { 'AltKabuk' } 'PCB Referans$' { 'PCB' } 'Üst Kabuk$' { 'UstKabuk' } 'Sağ Tuş$' { 'SagTus' } 'Sol Tuş$' { 'SolTus' } 'Tekerlek$' { 'Tekerlek' } 'DPI Tuşu$' { 'DPI' } 'Yan Tuş$' { 'YanTus' } default { $ad } }
        if ($k -eq 'YanTus') { $a = [MontajDenetci30Bag]::BilesenXf($c); if ([math]::Abs($a[11]) -gt 0.005) { $k = 'YanTus2' } else { $k = 'YanTus1' } }
        $s[$k] = $c
    }
    return $s
}
function Mm([double]$v) { return [string]::Format([Globalization.CultureInfo]::InvariantCulture, '{0:0.###}', $v * 1000) }
