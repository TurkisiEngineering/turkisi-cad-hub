# Montaj 1: parçaları tam yolla aç, montajı şablondan kur, kodla kaydet, bileşenleri birim dönüşümle ekle (AddComponents3), Alt Kabuk sabit.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m1.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m1' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    Write-Host "açık belgeler (önce): $((Acik-Belgeler) -join ' | ')"
    foreach ($k in $P.Keys) { Write-Host "parça $k : $($P[$k])" }

    $mevcut = Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'
    if ($mevcut) { throw "montaj zaten var: $mevcut (yeni kod alınmadı; m1 yerine düzeltme betiği kullan)" }

    foreach ($k in $P.Keys) { [void](Ac-Yol $P[$k]) }

    # ---- kod + ilk kayıt (aynı kilit içinde, kayıttan hemen önce)
    $kod = Siradaki-Kod
    $asmYol = "$proje\$kod Oyuncu Faresi Montajı.SLDASM"
    if (Test-Path -LiteralPath $asmYol) { throw "dosya zaten var: $asmYol" }
    $asm = [Sw]::Call($app, 'NewDocument', $asmSablon, 0, 0.0, 0.0)
    if (-not $asm) { throw 'montaj belgesi oluşturulamadı' }
    $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "ilk kayıt: $s"
    if (-not $s.StartsWith('KAYIT TAMAM')) { throw "ilk kayıt başarısız: $s" }
    Add-Content -LiteralPath $durumDosyasi -Value $asmYol -Encoding UTF8
    Write-Host "kod: $kod; montaj: $asmYol; tür $([Sw]::Call($asm, 'GetType'))"
    $e = [FareMontaj30]::Etkinlestir($app, $asm); Write-Host "etkinleştirme: '$e'"

    # ---- bileşenler (birim dönüşüm; ikinci yan tuş +17.78 Z)
    $sira = @('AltKabuk', 'PCB', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus', 'YanTus', 'DPI')
    $yollar = [string[]]($sira | ForEach-Object { $P[$_] })
    $dz = New-Object System.Collections.Generic.List[double]
    for ($i = 0; $i -lt $sira.Count; $i++) {
        $tz = if ($i -eq 7) { $YanTus2Z } else { 0.0 }
        foreach ($v in @(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, $tz, 1, 0, 0, 0)) { $dz.Add([double]$v) }
    }
    $comps = [FareMontaj30]::Ekle3($asm, $yollar, $dz.ToArray())
    if ($null -eq $comps) { throw 'AddComponents3 null döndü' }
    Write-Host "AddComponents3: $($comps.Length) bileşen"
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $B = Bilesenler $asm
    foreach ($k in @('AltKabuk', 'PCB', 'UstKabuk', 'SagTus', 'SolTus', 'Tekerlek', 'YanTus1', 'YanTus2', 'DPI')) {
        if (-not $B.ContainsKey($k)) { throw "bileşen bulunamadı: $k" }
        Write-Host ("  {0}: {1} {2}" -f $k, [Sw]::Get($B[$k], 'Name2'), (Xf-Metin $B[$k]))
    }
    [Montaj]::Sabitle($asm, $B['AltKabuk'])
    Write-Host "Alt Kabuk sabit: $([Sw]::Call($B['AltKabuk'], 'IsFixed'))"
    # ağaç sırası: ilk bileşen
    $f = [Sw]::Call($asm, 'FirstFeature'); $ilk = $null
    while ($f) { if ([Sw]::Call($f, 'GetTypeName2') -eq 'Reference') { $ilk = [Sw]::Get($f, 'Name'); break }; $f = [Sw]::Call($f, 'GetNextFeature') }
    Write-Host "ağaçtaki ilk bileşen: $ilk"
    [void][Sw]::Call($asm, 'ForceRebuild3', $false)
    $s = [Sw]::SaveChecked($asm, $asmYol, $false); Write-Host "kayıt: $s"
    if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $s" }
    Write-Host "dosya boyutu: $((Get-Item -LiteralPath $asmYol).Length) bayt"
    Write-Host "açık belgeler (sonra): $((Acik-Belgeler) -join ' | ')"
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
