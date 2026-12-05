# Boş çıkan PCB Referans parçasını kapatıp siler; STEP'i 3D Interconnect kapalı içe aktarır ve sanal bileşenli montaj olarak kaydeder.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-pcb-montaj' 6
$eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    # 1) boş parça
    $bos = Var-Olan 'PCB Referans' 'SLDPRT'
    if ($bos) {
        $t = [IO.Path]::GetFileName($bos)
        if ((Acik-Belgeler) -contains $t) { [void][Sw]::Call($app, 'CloseDoc', $t) }
        if ((Get-Item -LiteralPath $bos).Length -lt 100000) { Remove-Item -LiteralPath $bos -Force; Write-Host "Boş parça silindi: $t" } else { throw "PCB parça dosyası boş değil, silinmedi: $bos" }
    }
    foreach ($b in (Acik-Belgeler)) { if ($b -like 'mouse_pcb*' -or $b -match '^Montaj\d+$') { Write-Host "Açık kalan içe aktarma: $b" } }
    $once = Acik-Belgeler
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $eski691 = [Sw]::Call($app, 'GetUserPreferenceToggle', 691)
    [void][Sw]::Call($app, 'SetUserPreferenceToggle', 691, $false)
    try { $hata = 0; $a = [Sw]::Import($app, "$calisma\00 Girdi\mouse_pcb.step", [ref]$hata) }
    finally { [void][Sw]::Call($app, 'SetUserPreferenceToggle', 691, $eski691) }
    if (-not $a) { throw "içe aktarma başarısız $hata" }
    $ab = [string][Sw]::Call($a, 'GetTitle')
    $comps = @([Sw]::Call($a, 'GetComponents', $false))
    $sanal = @($comps | Where-Object { [Sw]::Call($_, 'IsVirtual') }).Count
    Write-Host "Montaj '$ab': bileşen (tümü) $($comps.Count), sanal $sanal"
    $bx = [Sw]::Call($a, 'GetBox', 0)
    Write-Host ('Kutu (mm): X {0:0.###}…{1:0.###}  Y {2:0.###}…{3:0.###}  Z {4:0.###}…{5:0.###}' -f ($bx[0]*1000), ($bx[3]*1000), ($bx[1]*1000), ($bx[4]*1000), ($bx[2]*1000), ($bx[5]*1000))
    $kod = Siradaki-Kod
    $script:yol = "$proje\$kod PCB Referans.SLDASM"; $script:doc = $a
    $cpm = DosyaCpm
    [void][Sw]::SetProp($cpm, 'HM Malzeme', 'Sarf Malzeme')
    [void][Sw]::SetProp($cpm, 'Adet', '1')
    [void][Sw]::SetProp($cpm, 'Revizyon', '0')
    [void][Sw]::Call($cpm, 'Add3', 'Tanım', 30, 'Fare PCB 49.8x61.7x1.6 (KiCad STEP, referans; basılmaz)', 2)
    Kaydet
    Write-Host "Dosya boyutu: $((Get-Item -LiteralPath $script:yol).Length) bayt"
    $ab = [string][Sw]::Call($a, 'GetTitle'); [void][Sw]::Call($app, 'CloseDoc', $ab); Write-Host "Kapatıldı: $ab"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw }
finally { if ($eski77 -ne $null) { [Yuzey]::SorunNeGeri($app, $eski77) }; Birak-Kilit }
