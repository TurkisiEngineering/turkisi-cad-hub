# Montaj 13: m12'de içe aktarılıp (kapatma döngüsündeki hata yüzünden) açık kalan STEP belgelerini KAYDETMEDEN kapat.
# Yalnız: başlığı 'fare_montaj_dogrula.step.SLDASM' ya da '261125-0NN <ad>.step.SLDPRT' olan ve diskte dosyası OLMAYAN (kaydedilmemiş) belgeler.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m13.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m13-kapat' 2
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    function Belgeler { $l = @(); $d = [Sw]::Call($script:app, 'GetFirstDocument'); while ($d) { $l += , @([string][Sw]::Call($d, 'GetTitle'), [string][Sw]::Call($d, 'GetPathName'), $d); $d = [Sw]::Call($d, 'GetNext') }; return , $l }
    $hedef = @((Belgeler) | Where-Object { ($_[0] -eq 'fare_montaj_dogrula.step.SLDASM' -or $_[0] -match '^261125-0(0[89]|1[0-5]) .+\.step\.SLDPRT$') -and -not (Test-Path -LiteralPath $_[1]) })
    $sirali = @($hedef | Where-Object { $_[0] -like '*.SLDASM' }) + @($hedef | Where-Object { $_[0] -notlike '*.SLDASM' })
    foreach ($b in $sirali) {
        $t = $b[0]
        if (-not ((Belgeler) | Where-Object { $_[0] -eq $t })) { Write-Host "  zaten kapandı: $t"; continue }
        [void][Sw]::Call($app, 'CloseDoc', $t); Write-Host "  kapatıldı (kaydedilmeden): $t <$($b[1])>"
    }
    Write-Host "açık belgeler (sonra): $(((Belgeler) | ForEach-Object { '{0} <{1}>' -f $_[0], $_[1] }) -join ' | ')"
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
