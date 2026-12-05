# Montaj 6: montaj ekran görüntüleri (scratchpad), sonra yalnız bu işte açılan belgeleri kapat (montaj önce; kaydedilmemiş montajda dur).
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
$scr = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad'
Start-Transcript -Path "$bd\m6.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m6' 4
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    $asm = Montaj-Belgesi
    $e = [FareMontaj30]::Etkinlestir($app, $asm); Write-Host "etkinleştirme: '$e'"
    [void][Sw]::Call($asm, 'ClearSelection2', $true)
    [void][Sw]::Call($asm, 'ShowNamedView2', '*İzometrik', 7); [void][Sw]::Call($asm, 'ViewZoomtofit2'); [void][Sw]::Call($asm, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\montaj_izometrik.png"
    [void][Sw]::Call($asm, 'ShowNamedView2', '*Alt', 6); [void][Sw]::Call($asm, 'ViewZoomtofit2'); [void][Sw]::Call($asm, 'GraphicsRedraw2')
    & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' "$scr\montaj_alt.png"
    [void][Sw]::Call($asm, 'ShowNamedView2', '*İzometrik', 7); [void][Sw]::Call($asm, 'ViewZoomtofit2')

    $kirli = [Sw]::Call($asm, 'GetSaveFlag'); Write-Host "montaj kaydedilmemiş değişiklik: $kirli"
    if ($kirli) {
        $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "kayıt: $s"
        if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız, kapatılmadı: $s" }
    }
    Write-Host "açık belgeler (önce): $((Acik-Belgeler) -join ' | ')"
    $liste = @(Get-Content -LiteralPath $durumDosyasi -Encoding UTF8 | Where-Object { $_.Trim() -ne '' } | Select-Object -Unique)
    $sirali = @($liste | Where-Object { $_ -match '\.SLDASM$' }) + @($liste | Where-Object { $_ -notmatch '\.SLDASM$' })
    foreach ($y in $sirali) {
        $d = Belge-Yol $y
        if (-not $d) { Write-Host "  zaten kapalı: $y"; continue }
        $t = [string][Sw]::Call($d, 'GetTitle')
        if ([string]::IsNullOrWhiteSpace($t)) { throw "boş başlık, kapatılmadı: $y" }
        $kf = [Sw]::Call($d, 'GetSaveFlag')
        [void][Sw]::Call($app, 'CloseDoc', $t)
        $hala = Belge-Yol $y
        Write-Host "  kapatıldı: $t (kirli bayrağı $kf; hâlâ açık: $([bool]$hala))"
    }
    Write-Host "açık belgeler (sonra): $((Acik-Belgeler) -join ' | ')"
    Remove-Item -LiteralPath $durumDosyasi -Force
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
