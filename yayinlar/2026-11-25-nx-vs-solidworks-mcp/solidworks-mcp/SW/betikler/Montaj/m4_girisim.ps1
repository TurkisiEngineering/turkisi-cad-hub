# Montaj 4: girişim denetimi tasarım konumunda (InterferenceDetectionManager). A: bileşenler arası (çok gövde parça içi hariç); B: parça içi dahil.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m4.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m4' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    $asm = Montaj-Belgesi
    $B = Bilesenler $asm
    $hepsi = $true
    foreach ($k in $B.Keys) { $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }; $sp = Xf-Sapma $B[$k] $tz; if ($sp[0] -gt 1e-9 -or $sp[1] -gt 1e-6) { $hepsi = $false } }
    Write-Host "tasarım konumunda: $hepsi"
    if (-not $hepsi) { throw 'bileşenler tasarım konumunda değil' }
    $e = [FareMontaj30]::Etkinlestir($app, $asm); Write-Host "etkinleştirme: '$e'"
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $t0 = Get-Date
    Write-Host "--- A: bileşenler arası (IncludeMultibodyPartInterferences = false)"
    Write-Host ([FareMontaj30]::Girisim($asm, $false))
    Write-Host "  süre $([math]::Round(((Get-Date) - $t0).TotalSeconds, 1)) sn"
    $t0 = Get-Date
    Write-Host "--- B: çok gövdeli parça içi dahil (IncludeMultibodyPartInterferences = true)"
    Write-Host ([FareMontaj30]::Girisim($asm, $true))
    Write-Host "  süre $([math]::Round(((Get-Date) - $t0).TotalSeconds, 1)) sn"
    $t0 = Get-Date
    Write-Host "--- C: temaslar (TreatCoincidenceAsInterference = true, parça içi hariç; bilgi)"
    Write-Host ([FareMontaj30]::Girisim($asm, $false, $true))
    Write-Host "  süre $([math]::Round(((Get-Date) - $t0).TotalSeconds, 1)) sn"
    # montajın kesin dış kutusu (bileşen gövdelerinin uç noktaları, montaj koordinatı)
    $k6 = @(1e9, 1e9, 1e9, -1e9, -1e9, -1e9)
    foreach ($k in $B.Keys) {
        $bk = [FareMontaj30]::BilesenKutu($B[$k])
        Write-Host ("  kutu {0}: x {1}…{2}, y {3}…{4}, z {5}…{6}" -f $k, (Mm $bk[0]), (Mm $bk[3]), (Mm $bk[1]), (Mm $bk[4]), (Mm $bk[2]), (Mm $bk[5]))
        for ($i = 0; $i -lt 3; $i++) { if ($bk[$i] -lt $k6[$i]) { $k6[$i] = $bk[$i] }; if ($bk[3 + $i] -gt $k6[3 + $i]) { $k6[3 + $i] = $bk[3 + $i] } }
    }
    Write-Host ("MONTAJ KESİN KUTU: x {0}…{1}, y {2}…{3}, z {4}…{5} → {6} x {7} x {8}" -f (Mm $k6[0]), (Mm $k6[3]), (Mm $k6[1]), (Mm $k6[4]), (Mm $k6[2]), (Mm $k6[5]), (Mm ($k6[3]-$k6[0])), (Mm ($k6[4]-$k6[1])), (Mm ($k6[5]-$k6[2])))
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
