# Montaj 12: (1) bu işin açtığı belgeleri kapat (montaj önce; kaydedilmemiş montajda dur), (2) son işlenmiş STEP'in scratchpad'deki
# ASCII adlı kopyasını SW'de içe aktar (LoadFile4, [Sw]::Import), bileşen/gövde sayısı ve kesin kutuları oku, (3) içe aktarılan belgeleri
# KAYDETMEDEN kapat (yalnız bu betikte yeni açılanlar). Proje dosyalarına yazmaz.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
$scr = 'C:\Users\<kullanıcı>\AppData\Local\Temp\claude\c5c9f59a6380552f\909a1c12-d428-407f-ad78-5cdad5b29eeb\scratchpad'
Start-Transcript -Path "$bd\m12.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m12-step-dogrula' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    function Belgeler { $l = @(); $d = [Sw]::Call($script:app, 'GetFirstDocument'); while ($d) { $l += , @([string][Sw]::Call($d, 'GetTitle'), [string][Sw]::Call($d, 'GetPathName'), $d); $d = [Sw]::Call($d, 'GetNext') }; return , $l }
    # ---- (1) bu işin açtıklarını kapat
    $asmYol = Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'
    $asm = Belge-Yol $asmYol
    if ($asm -and [Sw]::Call($asm, 'GetSaveFlag')) { throw 'montajda kaydedilmemiş değişiklik var; kapatılmadı' }
    $liste = @(Get-Content -LiteralPath $durumDosyasi -Encoding UTF8 | Where-Object { $_.Trim() -ne '' } | Select-Object -Unique)
    $sirali = @($liste | Where-Object { $_ -match '\.SLDASM$' }) + @($liste | Where-Object { $_ -notmatch '\.SLDASM$' })
    foreach ($y in $sirali) {
        $d = Belge-Yol $y
        if (-not $d) { Write-Host "  zaten kapalı: $y"; continue }
        $t = [string][Sw]::Call($d, 'GetTitle'); if ([string]::IsNullOrWhiteSpace($t)) { throw "boş başlık, kapatılmadı: $y" }
        $kf = [Sw]::Call($d, 'GetSaveFlag')
        [void][Sw]::Call($app, 'CloseDoc', $t)
        Write-Host "  kapatıldı: $t (kirli bayrağı $kf; diskteki dosya değişmedi; hâlâ açık: $([bool](Belge-Yol $y)))"
    }
    Remove-Item -LiteralPath $durumDosyasi -Force
    foreach ($k in $P.Keys) { $fi = Get-Item -LiteralPath $P[$k]; Write-Host ("  parça dosyası {0}: {1} bayt, {2:yyyy-MM-dd HH:mm:ss}" -f $fi.Name, $fi.Length, $fi.LastWriteTime) }
    $once = Belgeler; Write-Host "açık belgeler (içe aktarmadan önce): $(($once | ForEach-Object { $_[0] }) -join ' | ')"

    # ---- (2) içe aktar
    $stepYol = [IO.Path]::ChangeExtension($asmYol, '.step')
    $kopKlas = Join-Path $scr 'step_ice'; New-Item -ItemType Directory -Force -Path $kopKlas | Out-Null
    Get-ChildItem -LiteralPath $kopKlas -File | Remove-Item -Force
    $kopya = Join-Path $kopKlas 'fare_montaj_dogrula.step'; Copy-Item -LiteralPath $stepYol -Destination $kopya -Force
    Write-Host ("kopya: {0} ({1} bayt; kaynak {2})" -f $kopya, (Get-Item -LiteralPath $kopya).Length, $stepYol)
    $t0 = Get-Date; $hata = 0
    $imp = [Sw]::Import($app, $kopya, [ref]$hata)
    Write-Host ("LoadFile4: belge {0}, hata {1} ({2:0.0} sn)" -f $(if ($imp) { [Sw]::Call($imp, 'GetTitle') } else { 'null' }), $hata, ((Get-Date) - $t0).TotalSeconds)
    $sonra = Belgeler
    $yeni = @($sonra | Where-Object { $t = $_[0]; -not ($once | Where-Object { $_[0] -eq $t }) })
    Write-Host "yeni açılan belgeler ($($yeni.Count)): $(($yeni | ForEach-Object { '{0} <{1}>' -f $_[0], $_[1] }) -join ' | ')"
    if ($imp) {
        $tip = [int][Sw]::Call($imp, 'GetType'); Write-Host "belge tipi: $tip (2 montaj)"
        if ($tip -eq 2) {
            $comps = @([Sw]::Call($imp, 'GetComponents', $false)); $ust = @([Sw]::Call($imp, 'GetComponents', $true))
            Write-Host "bileşen: tüm $($comps.Count), üst düzey $($ust.Count)"
            $k6 = @(1e9, 1e9, 1e9, -1e9, -1e9, -1e9); $gt = 0
            foreach ($c in $ust) {
                $gv = @([Sw]::Call($c, 'GetBodies2', 0)); $gt += $gv.Count
                $bk = [FareMontaj30]::BilesenKutu($c)
                $a = [double[]][Sw]::Get([Sw]::Get($c, 'Transform2'), 'ArrayData')
                Write-Host ("  {0}: gövde {1}; öteleme ({2:0.###}, {3:0.###}, {4:0.###}); kesin kutu x {5}…{6}, y {7}…{8}, z {9}…{10}" -f [Sw]::Get($c, 'Name2'), $gv.Count, ($a[9]*1000), ($a[10]*1000), ($a[11]*1000), (Mm $bk[0]), (Mm $bk[3]), (Mm $bk[1]), (Mm $bk[4]), (Mm $bk[2]), (Mm $bk[5]))
                for ($i = 0; $i -lt 3; $i++) { if ($bk[$i] -lt $k6[$i]) { $k6[$i] = $bk[$i] }; if ($bk[3 + $i] -gt $k6[3 + $i]) { $k6[3 + $i] = $bk[3 + $i] } }
            }
            Write-Host "İÇE AKTARILAN MONTAJ: üst düzey bileşen $($ust.Count), gövde $gt; kesin kutu x $(Mm $k6[0])…$(Mm $k6[3]), y $(Mm $k6[1])…$(Mm $k6[4]), z $(Mm $k6[2])…$(Mm $k6[5]) → $(Mm ($k6[3]-$k6[0])) x $(Mm ($k6[4]-$k6[1])) x $(Mm ($k6[5]-$k6[2]))"
            Write-Host "GetWhatsWrongCount: $([Sw]::Call([Sw]::Get($imp, 'Extension'), 'GetWhatsWrongCount'))"
        }
    }
    # ---- (3) yalnız yeni açılanları kaydetmeden kapat (montaj önce)
    $yeniSirali = @($yeni | Where-Object { [int][Sw]::Call($_[2], 'GetType') -eq 2 }) + @($yeni | Where-Object { [int][Sw]::Call($_[2], 'GetType') -ne 2 })
    foreach ($b in $yeniSirali) {
        $t = $b[0]; if ([string]::IsNullOrWhiteSpace($t)) { Write-Host "  boş başlıklı belge atlandı"; continue }
        $hala = (Belgeler) | Where-Object { $_[0] -eq $t }   # (Belgeler): ', $l' dönüşünü aç; 'Belgeler |' tek öğe gönderir (ilk çalıştırmada kapatmayı atlatan hata)
        if (-not $hala) { Write-Host "  zaten kapandı: $t"; continue }
        [void][Sw]::Call($app, 'CloseDoc', $t); Write-Host "  kapatıldı (kaydedilmeden): $t"
    }
    Write-Host "açık belgeler (sonra): $(((Belgeler) | ForEach-Object { '{0} <{1}>' -f $_[0], $_[1] }) -join ' | ')"
    Write-Host "scratchpad içe aktarma klasörü: $((Get-ChildItem -LiteralPath $kopKlas | ForEach-Object { $_.Name }) -join ', ')"
    $fs = Get-Item -LiteralPath $stepYol; $fa = Get-Item -LiteralPath $asmYol
    Write-Host ("STEP {0} bayt {1:yyyy-MM-dd HH:mm:ss}; SLDASM {2} bayt {3:yyyy-MM-dd HH:mm:ss}; SLDASM ≤ STEP: {4}" -f $fs.Length, $fs.LastWriteTime, $fa.Length, $fa.LastWriteTime, ($fa.LastWriteTime -le $fs.LastWriteTime))
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
