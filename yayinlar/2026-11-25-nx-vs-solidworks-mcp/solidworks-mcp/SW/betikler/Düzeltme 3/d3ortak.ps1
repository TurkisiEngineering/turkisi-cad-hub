# Düzeltme turu 3 ortak yardımcıları: ortak.ps1'den SONRA, kilit içinde dot-source edilir (yt4_strok_denklem.ps1'deki kanıtlı fonksiyonların kopyası).
function Belge-Yolla([string]$yol) {
    $baslik = [IO.Path]::GetFileName($yol); $acik = $false
    $d = [Sw]::Call($script:app, 'GetFirstDocument')
    while ($d) {
        $t = [string][Sw]::Call($d, 'GetTitle'); $p = [string][Sw]::Call($d, 'GetPathName')
        if ($t -ieq $baslik -or $t -ieq [IO.Path]::GetFileNameWithoutExtension($yol)) {
            if ($p -ine $yol) { throw "aynı başlıklı başka belge açık ($p); dokunulmadı" }
            $acik = $true
        }
        $d = [Sw]::Call($d, 'GetNext')
    }
    Ensure-Doc $yol
    $p2 = [string][Sw]::Call($script:doc, 'GetPathName'); if ($p2 -ine $yol) { throw "yanlış belge: $p2" }
    return (-not $acik)
}
function Govdeler { $g = [Sw]::Call($script:doc, 'GetBodies2', 0, $true); if ($null -eq $g) { return , @() }; return , @($g) }
function KutuM($k) { return ('X {0:0.####} … {1:0.####}, Y {2:0.####} … {3:0.####}, Z {4:0.####} … {5:0.####}' -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000)) }
function Deger([string]$ad) { $p = [Sw]::Call($script:doc, 'Parameter', $ad); if ($null -eq $p) { return $null }; return [double][Sw]::Get($p, 'SystemValue') * 1000 }
function Denklemler { $em = [Sw]::Call($script:doc, 'GetEquationMgr'); $n = [int][Sw]::Call($em, 'GetCount'); $l = @()
    for ($i = 0; $i -lt $n; $i++) { $l += ('[{0}] {1}  → {2}' -f $i, [System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)), [System.__ComObject].InvokeMember('Value', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i))) }
    return , $l }
function Yeniden { $em = [Sw]::Call($script:doc, 'GetEquationMgr'); [void][Sw]::Call($em, 'EvaluateAll'); [void][Sw]::Call($script:doc, 'ForceRebuild3', $false) }
function Hatali { return [string]([Yuzey]::HataliUnsurlar($script:doc)) }
function Denklem-Indeks([string]$solTaraf) {
    $em = [Sw]::Call($script:doc, 'GetEquationMgr'); $n = [int][Sw]::Call($em, 'GetCount')
    for ($i = 0; $i -lt $n; $i++) { $e = [string][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $em, @($i)); if ($e -match ('^\s*"' + [regex]::Escape($solTaraf) + '"\s*=')) { return $i } }
    return -1
}
function Denklem-Yaz([string]$solTaraf, [string]$metin) {
    $em = [Sw]::Call($script:doc, 'GetEquationMgr'); $i = Denklem-Indeks $solTaraf
    if ($i -lt 0) { $j = [int][Sw]::Call($em, 'Add2', -1, $metin, $true); Write-Host "  Add2 → $j : $metin"; if ($j -lt 0) { throw "denklem reddedildi: $metin" } }
    else { [void][System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::SetProperty, $null, $em, @($i, $metin)); Write-Host "  [$i] yeniden yazıldı: $metin" }
}
function Olcu-Dok([string[]]$unsurlar) {
    foreach ($u in $unsurlar) {
        $f = [Sw]::Call($script:doc, 'FeatureByName', $u); if (-not $f) { Write-Host "   $u yok"; continue }
        $dd = [Sw]::Call($f, 'GetFirstDisplayDimension'); while ($dd) { $dm = [Sw]::Call($dd, 'GetDimension'); Write-Host "   $u : $([Sw]::Get($dm, 'FullName')) = $([double][Sw]::Get($dm, 'SystemValue') * 1000)"; $dd = [Sw]::Call($f, 'GetNextDisplayDimension', $dd) }
    }
}
function Ozellik-Oku { $cpm = DosyaCpm; $s = @(); foreach ($a in @('HM Malzeme', 'Adet', 'Boyut', 'Revizyon')) { $v = ''; $r = ''; [void]$cpm.Get4($a, $false, [ref]$v, [ref]$r); $s += "$a = $r" }; return ($s -join '; ') }
