# PCB STEP'i 3D Interconnect kapalı, "çok gövdeli parça" eşlemesiyle içe aktarır; '261125-NNN PCB Referans.SLDPRT' olarak kaydeder (KiCad çerçevesi korunur).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-pcb-kaydet' 6
$eski77 = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    if (Var-Olan 'PCB Referans' 'SLDPRT') { throw "PCB Referans zaten var: $(Var-Olan 'PCB Referans' 'SLDPRT')" }
    # Önceki denemelerden açık kalan içe aktarma belgeleri (yalnız bunlar)
    foreach ($b in (Acik-Belgeler)) { if ($b -like 'mouse_pcb*') { [void][Sw]::Call($app, 'CloseDoc', $b); Write-Host "Eski içe aktarma kapatıldı: $b" } }
    $once = Acik-Belgeler
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $eski691 = [Sw]::Call($app, 'GetUserPreferenceToggle', 691)
    $eski579 = [Sw]::Call($app, 'GetUserPreferenceIntegerValue', 579)
    Write-Host "Eski ayarlar: 3D Interconnect=$eski691, montaj eşleme=$eski579"
    [void][Sw]::Call($app, 'SetUserPreferenceToggle', 691, $false)
    [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 579, 2)
    try {
        $hata = 0
        $p = [Sw]::Import($app, "$calisma\00 Girdi\mouse_pcb.step", [ref]$hata)
    } finally {
        [void][Sw]::Call($app, 'SetUserPreferenceToggle', 691, $eski691)
        [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 579, $eski579)
    }
    if (-not $p) { throw "içe aktarma başarısız, hata $hata" }
    $tur = [Sw]::Call($p, 'GetType'); $pb = [string][Sw]::Call($p, 'GetTitle')
    Write-Host "İçe aktarılan: tür $tur, başlık '$pb', yol '$([Sw]::Call($p,'GetPathName'))', hata $hata"
    if ($tur -eq 2) {
        # Montaj → parça (tüm bileşenler): tercih 201 = 1 geçici
        $kod = Siradaki-Kod
        $script:yol = "$proje\$kod PCB Referans.SLDPRT"
        $eski201 = [Sw]::Call($app, 'GetUserPreferenceIntegerValue', 201)
        [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 201, 1)
        try { $s = [Sw]::SaveChecked($p, $script:yol, $false); Write-Host "  montaj→parça: $s" }
        finally { [void][Sw]::Call($app, 'SetUserPreferenceIntegerValue', 201, $eski201) }
        [void][Sw]::Call($app, 'CloseDoc', $pb)
        if (-not (Test-Path -LiteralPath $script:yol)) { throw 'parça dosyası oluşmadı' }
        Ensure-Doc $script:yol; $p = $script:doc
        $pb = [string][Sw]::Call($p, 'GetTitle')
    } else { $kod = Siradaki-Kod; $script:yol = "$proje\$kod PCB Referans.SLDPRT" }
    $bodies = @([Sw]::Call($p, 'GetBodies2', 0, $true)); Write-Host "Gövde sayısı: $($bodies.Count)"
    $script:doc = $p
    $cpm = DosyaCpm
    [void][Sw]::SetProp($cpm, 'HM Malzeme', 'Sarf Malzeme')
    [void][Sw]::SetProp($cpm, 'Adet', '1')
    [void][Sw]::SetProp($cpm, 'Revizyon', '0')
    [void][Sw]::Call($cpm, 'Add3', 'Tanım', 30, 'Fare PCB 49.8x61.7x1.6 (KiCad STEP, referans; basılmaz)', 2)
    Kaydet
    $bx = [Sw]::Call($p, 'GetPartBox', $true)
    Write-Host ('Parça kutusu (mm): X {0:0.###}…{1:0.###}  Y {2:0.###}…{3:0.###}  Z {4:0.###}…{5:0.###}' -f ($bx[0]*1000), ($bx[3]*1000), ($bx[1]*1000), ($bx[4]*1000), ($bx[2]*1000), ($bx[5]*1000))
    $pb = [string][Sw]::Call($p, 'GetTitle')
    if ($pb -and ($once -notcontains $pb)) { [void][Sw]::Call($app, 'CloseDoc', $pb) }
    Write-Host "Kapatıldı: $pb ; dosya var: $(Test-Path -LiteralPath $script:yol)"
    Write-Host "Kalan açık belgeler (mouse*): $((Acik-Belgeler | Where-Object { $_ -like 'mouse*' }) -join ', ')"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw }
finally { if ($eski77 -ne $null) { [Yuzey]::SorunNeGeri($app, $eski77) }; Birak-Kilit }
