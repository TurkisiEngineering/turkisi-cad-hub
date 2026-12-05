# Dış Gövde DENEME: şablondan yeni parça, Dis-Govde (DG1–DG8), ölçüm, KAYDETMEDEN kapatma.
param([double]$Et = 2.0, [string]$EtDegisken = 'Et', [double]$SirtR = 7.5, [switch]$Ters, [switch]$KabukYok, [switch]$TaniModu, [switch]$TegetAcik)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'; Al-Kilit 'fare-A-dis-govde-deneme' 20
$baslik = $null; $eski77 = $null; $once = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    if (-not (Get-Command Dis-Govde -ErrorAction SilentlyContinue)) { throw 'ortak.ps1 içinde Dis-Govde yok' }
    $eski77 = [Yuzey]::SorunNeKapat($app)
    $once = Acik-Belgeler
    Write-Host "açık belgeler (önce): $($once -join ' | ')"
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); if ($null -eq $doc) { throw 'yeni belge açılmadı' }
    $script:doc = $doc; $baslik = [string][Sw]::Call($doc, 'GetTitle')
    if ([string]::IsNullOrWhiteSpace($baslik) -or ($once -contains $baslik)) { $b2 = $baslik; $baslik = $null; throw "yeni belge başlığı şüpheli: '$b2'" }
    Write-Host "deneme belgesi: $baslik  (Et $Et, $EtDegisken, SirtR $SirtR, ters $Ters, teğet açık $TegetAcik)"
    $t0 = Get-Date
    $r = Dis-Govde -Et $Et -Onek '' -EtDegisken $EtDegisken -SirtR $SirtR -RadyusSiraTers:$Ters -KabukYok:$KabukYok -TaniModu:$TaniModu -SirtTegetYayilim:$TegetAcik
    Write-Host ("Dis-Govde süresi {0:0.0} sn" -f ((Get-Date) - $t0).TotalSeconds)
    Write-Host "SONUÇ kutu: $($r.KutuMetni)"
    Write-Host ("SONUÇ hacim: {0:0.0} mm³ (dolu {1:0.0}, radyussuz {2:0.0})" -f $r.Hacim, $r.HacimDolu, $r.HacimRadyussuz)
    Write-Host "SONUÇ yüzler (dolu): $($r.YuzDolu)"
    Write-Host "SONUÇ yüzler (son): $($r.Yuz)"
    Write-Host "SONUÇ DG6: $($r.Kenar6)"
    Write-Host "SONUÇ DG7: $($r.Kenar7)"
    # Radyus yüzlerinin dökümü (uçlarda beklenmeyen yüz var mı)
    foreach ($ad in @([string]::Format([Globalization.CultureInfo]::InvariantCulture, 'Sırt Radyusu R{0}', $SirtR), 'Üst Kenar Radyusları R6')) {
        $f = [Sw]::Call($doc, 'FeatureByName', $ad); if ($null -eq $f) { Write-Host "$ad yok"; continue }
        $yz = [Sw]::Call($f, 'GetFaces'); Write-Host "$ad yüz sayısı $(@($yz).Count)"
        foreach ($y in $yz) {
            $s = [Sw]::Call($y, 'GetSurface'); $tip = if ([Sw]::Call($s, 'IsCylinder')) { 'silindir' } elseif ([Sw]::Call($s, 'IsTorus')) { 'torus' } elseif ([Sw]::Call($s, 'IsPlane')) { 'düzlem' } elseif ([Sw]::Call($s, 'IsSphere')) { 'küre' } elseif ([Sw]::Call($s, 'IsCone')) { 'koni' } else { "diğer($([Sw]::Call($s, 'Identity')))" }
            $bx = [Sw]::Call($y, 'GetBox')
            Write-Host ("   {0,-10} alan {1,9:0.00} mm²  x {2:0.0}…{3:0.0} y {4:0.0}…{5:0.0} z {6:0.0}…{7:0.0}" -f $tip, ([double][Sw]::Call($y, 'GetArea') * 1e6), ($bx[0]*1000), ($bx[3]*1000), ($bx[1]*1000), ($bx[4]*1000), ($bx[2]*1000), ($bx[5]*1000))
        }
    }
    Write-Host 'Ağaç:'; foreach ($s in (Agac)) { Write-Host "   $s" }
    $em = [Sw]::Call($doc, 'GetEquationMgr'); $ne = [Sw]::Call($em, 'GetCount'); Write-Host "denklemler ($ne):"
    for ($i = 0; $i -lt $ne; $i++) { Write-Host ("   {0} → {1}" -f [System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)), [System.__ComObject].InvokeMember('Value', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i))) }
} catch {
    Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($script:DisGovde) { }
} finally {
    if ($baslik -and $once -and -not ($once -contains $baslik)) { [void][Sw]::Call($app, 'CloseDoc', $baslik); Write-Host "deneme belgesi kaydedilmeden kapatıldı: $baslik" }
    if ($null -ne $eski77) { [Yuzey]::SorunNeGeri($app, $eski77) }
    try { Write-Host "açık belgeler (sonra): $((Acik-Belgeler) -join ' | ')" } catch {}
    Birak-Kilit
}
