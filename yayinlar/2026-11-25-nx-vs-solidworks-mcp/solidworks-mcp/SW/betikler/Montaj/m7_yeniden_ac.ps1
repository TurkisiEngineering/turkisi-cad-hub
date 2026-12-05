# Montaj 7: kaydet-kapat-aç denetimi: montajı diskten aç, bileşen/mate/konum/girişim denetle, değiştirmeden kapat.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m7.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m7' 4
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    Write-Host "açık belgeler (önce): $((Acik-Belgeler) -join ' | ')"
    foreach ($k in $P.Keys) { Write-Host ("  parça dosyası {0}: {1:yyyy-MM-dd HH:mm:ss}, {2} bayt" -f $k, (Get-Item -LiteralPath $P[$k]).LastWriteTime, (Get-Item -LiteralPath $P[$k]).Length) }
    $y = Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'
    if (Belge-Yol $y) { throw 'montaj zaten açık' }
    $asm = Ac-Yol $y
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $B = Bilesenler $asm
    Write-Host "bileşen sayısı: $(@([Sw]::Call($asm, 'GetComponents', $true)).Count); anahtarlar: $(($B.Keys | Sort-Object) -join ', ')"
    Write-Host "mate'ler:`n$([FareMontaj30]::MateListesi($asm))"
    $ext = [Sw]::Get($asm, 'Extension'); Write-Host "GetWhatsWrongCount: $([Sw]::Call($ext, 'GetWhatsWrongCount'))"
    foreach ($k in @('AltKabuk', 'PCB', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus1', 'YanTus2', 'DPI')) {
        $tz = if ($k -eq 'YanTus2') { $YanTus2Z } else { 0.0 }; $sp = Xf-Sapma $B[$k] $tz
        Write-Host ("  {0} | sabit {1} | sapma dönme {2:0.#########}, öteleme {3:0.#######} mm" -f ([Montaj]::Durum($B[$k])), [Sw]::Call($B[$k], 'IsFixed'), $sp[0], $sp[1])
    }
    Write-Host "girişim (bileşenler arası): $([FareMontaj30]::Girisim($asm, $false))"
    $cpm = [System.__ComObject].InvokeMember('CustomPropertyManager', [Reflection.BindingFlags]::GetProperty, $null, $ext, @(''))
    foreach ($ad in @([Sw]::Call($cpm, 'GetNames'))) { $v = ''; $rv = ''; $a = @($ad, $v, $rv); Write-Host "  özellik $ad = $([Sw]::Call($cpm, 'Get', $ad))" }
    $t = [string][Sw]::Call($asm, 'GetTitle')
    if ([string]::IsNullOrWhiteSpace($t)) { throw 'boş başlık' }
    Write-Host "kapatmadan önce kirli: $([Sw]::Call($asm, 'GetSaveFlag')) (kaydedilmeden kapatılır; diskteki dosya değişmez)"
    [void][Sw]::Call($app, 'CloseDoc', $t)
    Write-Host "açık belgeler (sonra): $((Acik-Belgeler) -join ' | ')"
    if (Test-Path -LiteralPath $durumDosyasi) { Remove-Item -LiteralPath $durumDosyasi -Force }
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
