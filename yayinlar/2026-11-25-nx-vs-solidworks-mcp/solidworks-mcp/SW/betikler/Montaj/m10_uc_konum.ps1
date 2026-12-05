# Montaj 10: uç konumlarda girişim ve en kısa mesafeler (m9_dur.json'daki dur dönüşümleriyle). Bileşenler Transform2 ile konuma alınır,
# ölçülür, sonra tasarım konumuna geri alınır. Uç konumlar KAYDEDİLMEZ (montaj bu betikte kaydedilmez; tasarım konumunda kayıt m11'de).
#  (a) Sol + Sağ Tuş tam strok; (b) Sol Tuş + Yan Tuş 1 + Yan Tuş 2 tam strok; (c) Tekerlek tam orta tık (eğik aks, EgilmeMerkeziX) + DPI tam basılı.
# (a)(b): menteşe/pim dönmesi serbest → Rebuild(4) sonrası konum korunur. (c): tekerlek eğilmesi mate'e aykırı (göbek ekseni eş merkezli) →
# Rebuild YAPILMAZ; ölçümden sonra dönüşüm yeniden okunur. Ölçüler: GetInterferences (bileşenler arası), geçici gövde Parasolid kesişimi
# (mate'ten bağımsız), Measure en kısa mesafe (MontajDenetci30Bag.Olc, 3 mm pay: '> 3' = 3 mm içinde yüz çifti yok).
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m10.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m10-uc-konum' 5
$tasarim = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj\dortak.ps1'
    $asmYol = Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'
    $asm = Belge-Yol $asmYol; if (-not $asm) { throw 'montaj açık değil (önce m8)' }
    $ext = [Sw]::Get($asm, 'Extension'); $mu = [Sw]::Call($app, 'GetMathUtility')
    $e = [FareMontaj30]::Etkinlestir($app, $asm); Write-Host "etkinleştirme: '$e'"
    $B = Bilesen-Sozluk $asm
    $tasarim = @{}; foreach ($k in $B.Keys) { $tasarim[$k] = [MontajDenetci30Bag]::BilesenXf($B[$k]) }
    $dur = Get-Content -LiteralPath "$bd\m9_dur.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    function Koy($c, [double[]]$a) { [Sw]::Set($c, 'Transform2', [Sw]::Call($script:mu, 'CreateTransform', $a)) }
    function Hedef([string]$k) { return [MontajDenetci30Bag]::Bilesim($script:tasarim[$k], [double[]]@($script:dur.$k.xf)) }
    function Ayni([double[]]$a, [double[]]$b) { for ($i = 0; $i -lt 12; $i++) { if ([math]::Abs($a[$i] - $b[$i]) -gt 1e-9) { return $false } }; return $true }
    $pcbAdlar = @(@([Sw]::Call($B['PCB'], 'GetBodies2', 0)) | ForEach-Object { [string][Sw]::Get($_, 'Name') } | Where-Object { $_ -notmatch 'Plunger' })
    function Mesafe([string]$ka, [string]$kb, [string]$fb) {
        $bilgi = ''; $r = [MontajDenetci30Bag]::Olc($script:asm, $script:B[$ka], '', $script:B[$kb], $fb, 0.003, [ref]$bilgi)
        if ($r[0] -gt 1) { return @('> 3', '') } else { return @(('{0:0.###}' -f ($r[0] * 1000)), $bilgi) }
    }
    $durumlar = @(
        @{ ad = '(a) Sol + Sağ Tuş tam strok'; b = @('SolTus', 'SagTus'); rebuild = $true }
        @{ ad = '(b) Sol Tuş + Yan Tuş 1 + Yan Tuş 2 tam strok'; b = @('SolTus', 'YanTus1', 'YanTus2'); rebuild = $true }
        @{ ad = '(c) Tekerlek tam orta tık (eğik aks) + DPI tam basılı'; b = @('Tekerlek', 'DPI'); rebuild = $false }
    )
    $ozet = [ordered]@{}
    foreach ($d in $durumlar) {
        $t0 = Get-Date
        Write-Host "==================== $($d.ad)"
        foreach ($k in $d.b) { Koy $B[$k] (Hedef $k) }
        if ($d.rebuild) { [void][Sw]::Call($ext, 'Rebuild', 4) } else { [void][Sw]::Call($asm, 'GraphicsRedraw2') }
        foreach ($k in $d.b) { Write-Host ("  {0} konumda (ölçüm öncesi): {1}" -f $k, (Ayni ([MontajDenetci30Bag]::BilesenXf($B[$k])) (Hedef $k))) }
        Write-Host '--- girişim (bileşenler arası, çakışık hariç):'
        Write-Host ([FareMontaj30]::Girisim($asm, $false, $false))
        Write-Host '--- geçici gövde kesişimi (hareketli gövdeler ↔ öteki bütün gövdeler, > 1e-6 mm³):'
        $l = @(); foreach ($o in $B.Keys) { if ($d.b -notcontains $o) { $l += [MontajDenetci30Bag]::Gecici($app, $B[$o], $null, '') } }
        foreach ($k in $d.b) { Write-Host "  [$k]"; Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($app, $B[$k], $null, ''), $l, 1e-6)) }
        if ($d.b.Count -gt 1) { for ($i = 0; $i -lt $d.b.Count; $i++) { for ($j = $i + 1; $j -lt $d.b.Count; $j++) {
            Write-Host "  [$($d.b[$i]) ↔ $($d.b[$j])]"; Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($app, $B[$d.b[$i]], $null, ''), [MontajDenetci30Bag]::Gecici($app, $B[$d.b[$j]], $null, ''), 0)) } } }
        Write-Host '--- en kısa mesafe (Measure, mm):'
        $m = [ordered]@{}
        foreach ($k in $d.b) {
            foreach ($o in @('AltKabuk', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus1', 'YanTus2', 'DPI')) {
                if ($o -eq $k) { continue }
                if ($d.b -contains $o -and [array]::IndexOf($d.b, $o) -lt [array]::IndexOf($d.b, $k)) { continue }
                $r = Mesafe $k $o ''; Write-Host ("  {0} ↔ {1}: {2} {3}" -f $k, $o, $r[0], $r[1]); $m["$k ↔ $o"] = $r[0]
            }
            foreach ($pa in $pcbAdlar) { $r = Mesafe $k 'PCB' $pa; if ($r[0] -ne '> 3') { Write-Host ("  {0} ↔ PCB/{1}: {2} {3}" -f $k, $pa, $r[0], $r[1]); $m["$k ↔ PCB/$pa"] = $r[0] } }
        }
        foreach ($k in $d.b) { Write-Host ("  {0} konumda (ölçüm sonrası): {1}" -f $k, (Ayni ([MontajDenetci30Bag]::BilesenXf($B[$k])) (Hedef $k))) }
        $ozet[$d.ad] = $m
        foreach ($k in $d.b) { Koy $B[$k] $tasarim[$k] }
        [void][Sw]::Call($ext, 'Rebuild', 4)
        Write-Host ("  süre {0:0.0} sn" -f ((Get-Date) - $t0).TotalSeconds)
    }
    $ozet | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath "$bd\m10_sonuc.json" -Encoding UTF8
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw
} finally {
    try {
        if ($tasarim) {
            foreach ($k in $tasarim.Keys) { Koy $B[$k] $tasarim[$k] }; [void][Sw]::Call($ext, 'Rebuild', 4)
            $hepsi = $true; foreach ($k in $B.Keys) { if (-not (Ayni ([MontajDenetci30Bag]::BilesenXf($B[$k])) $tasarim[$k])) { $hepsi = $false } }
            Write-Host "geri alındı, hepsi tasarım konumunda: $hepsi; kirli $([Sw]::Call($asm, 'GetSaveFlag'))"
        }
        [MontajDenetci30Bag]::Temizle()
    } catch { Write-Host "geri alma hatası: $_" }
    Birak-Kilit; Stop-Transcript | Out-Null
}
