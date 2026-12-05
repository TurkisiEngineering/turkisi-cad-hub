# PCB STEP içe aktarma denemesi: türü, bileşen sayısı, kutu. KAYDETMEZ, sonunda yalnız kendi belgesini kapatır.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-pcb-ice-aktar' 6
$eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $once = Acik-Belgeler
    Write-Host "Açık belgeler (önce): $($once -join ' | ')"
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $step = "$calisma\00 Girdi\mouse_pcb.step"
    $hata = 0
    $t0 = Get-Date
    $d = [Sw]::Import($app, $step, [ref]$hata)
    Write-Host ("İçe aktarma: {0:0.0} sn, hata {1}, belge {2}" -f ((Get-Date) - $t0).TotalSeconds, $hata, ($d -ne $null))
    if ($d) {
        $tur = [Sw]::Call($d, 'GetType'); $baslik = [string][Sw]::Call($d, 'GetTitle')
        Write-Host "Tür $tur (1 parça, 2 montaj), başlık '$baslik', yol '$([Sw]::Call($d,'GetPathName'))'"
        if ($tur -eq 2) {
            $comps = [Sw]::Call($d, 'GetComponents', $true)
            Write-Host "Üst düzey bileşen: $(@($comps).Count)"
            $i = 0; foreach ($c in $comps) { if ($i -lt 6) { Write-Host "  $([Sw]::Get($c,'Name2'))  sanal=$([Sw]::Call($c,'IsVirtual'))" }; $i++ }
            $bx = [Sw]::Call($d, 'GetBox', 0)
        } else {
            $bodies = [Sw]::Call($d, 'GetBodies2', 0, $true); Write-Host "Gövde: $(@($bodies).Count)"
            $bx = [Sw]::Call($d, 'GetPartBox', $true)
        }
        Write-Host ('Kutu (mm): X {0:0.###}…{1:0.###}  Y {2:0.###}…{3:0.###}  Z {4:0.###}…{5:0.###}' -f ($bx[0]*1000), ($bx[3]*1000), ($bx[1]*1000), ($bx[4]*1000), ($bx[2]*1000), ($bx[5]*1000))
        if ($once -notcontains $baslik -and $baslik) { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "Kapatıldı: $baslik" }
    }
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw }
finally { if ($eski77 -ne $null) { [Yuzey]::SorunNeGeri($app, $eski77) }; Birak-Kilit }
