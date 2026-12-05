# Sağ / Sol Tuş düzeltme turu 3 (2026-11-26, Görev B madde 4): Menteşe Deliği Ø2.0'ın Delik Sihirbazı boyut adı tablo dışı 'Ø2'
# → ISO matkap boyutları tablosundaki 'Ø2.0' (IWizardHoleFeatureData2.ChangeStandard(8, 143, 'Ø2.0'); FastenerSize salt okunur,
# KorDelik sina_k3 A6). Geometri aynı kalmalı: Ø2.0 kör 7.9, uç 118°, hacim ve kesin kutu değişmez. Sonra Rapor3 + kayıt.
# Kullanım: -Taraf Sag | Sol. Belge tam YOLla eşlenir; önceden açık değilse sonda kapatılır (yalnız kendi açtığı).
param([ValidateSet('Sag', 'Sol')][string]$Taraf = 'Sag')
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit "fare-B-tus-duzeltme3-$Taraf" 3
$script:Taraf = $Taraf; $benimBaslik = $null; $acikOnce = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Sağ Tuş\tus_yardim.ps1'
    $yolP = Var-Olan $script:tusAd 'SLDPRT'; if (-not $yolP) { throw "$($script:tusAd) dosyası yok" }
    $baslikP = [IO.Path]::GetFileName($yolP)
    $d = [Sw]::Call($app, 'GetFirstDocument')
    while ($d) {
        $t = [string][Sw]::Call($d, 'GetTitle'); $pn = [string][Sw]::Call($d, 'GetPathName')
        if ($pn -and ($pn -ieq $yolP)) { $acikOnce = $true } elseif ($t -ieq $baslikP) { throw "aynı başlıklı başka belge açık (dokunulmadı): $pn" }
        $d = [Sw]::Call($d, 'GetNext')
    }
    "önceden açık: $acikOnce"
    $benimBaslik = TUS-Ac; $doc = $script:doc; "belge: $benimBaslik ($($script:yol))"
    $W = [Runtime.InteropServices.DispatchWrapper]::new($null)
    function KK { $k = [Yuzey]::KesinKutu($doc, 0); return @(($k[0]*1000), ($k[1]*1000), ($k[2]*1000), ($k[3]*1000), ($k[4]*1000), ($k[5]*1000)) }
    function KKMetin($k) { return (F 'x {0:0.###}…{3:0.###}, y {1:0.###}…{4:0.###}, z {2:0.###}…{5:0.###}' $k[0] $k[1] $k[2] $k[3] $k[4] $k[5]) }
    function Hatalar { $l = @(); $f = [Sw]::Call($doc, 'FirstFeature'); while ($f) { $u = Uyari $f; if ($u -notmatch 'hata kodu 0, uyarı False') { $l += "$([Sw]::Get($f,'Name')): $u" }; $f = [Sw]::Call($f, 'GetNextFeature') }; if ($l.Count) { return ($l -join '; ') } else { return 'yok' } }

    $V0 = [Sw]::Hacim($doc); $K0 = KK
    "ÖNCE: hacim $(F '{0:0.###}' $V0) mm³; kesin kutu $(KKMetin $K0); hata/uyarılı unsur: $(Hatalar)"
    $f = [Sw]::Call($doc, 'FeatureByName', 'Menteşe Deliği Ø2.0'); if (-not $f) { throw 'Menteşe Deliği Ø2.0 yok' }
    "  tanım önce: $([Delik]::Tanim2($f))"
    $dd = [Sw]::Call($f, 'GetDefinition'); [void][Sw]::Call($dd, 'AccessSelections', $doc, $W)
    $r = [Sw]::Call($dd, 'ChangeStandard', 8, 143, 'Ø2.0')
    "  ChangeStandard(8, 143, 'Ø2.0') → $r; ModifyDefinition öncesi: FastenerSize=$([Sw]::Get($dd,'FastenerSize')); HoleDiameter=$([Sw]::Get($dd,'HoleDiameter')*1000); HoleDepth=$([Sw]::Get($dd,'HoleDepth')*1000)"
    # derinlik ve uç açısı korunmalı (sina_k3: ChangeStandard derinliğe dokunmadı); emniyet: yeniden yaz
    [Sw]::Set($dd, 'HoleDepth', ($script:DELIK_DER / 1000)); [Sw]::Set($dd, 'HoleDiameter', ($script:DELIK_CAP / 1000))
    $ok = [Sw]::Call($f, 'ModifyDefinition', $dd, $doc, $W)
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    "  ModifyDefinition $ok; $(Uyari $f)"
    "  tanım sonra: $([Delik]::Tanim2($f))"
    $d1 = [Sw]::Call($f, 'GetDefinition')
    $fs = [string][Sw]::Get($d1, 'FastenerSize'); $cap = [double][Sw]::Get($d1, 'HoleDiameter') * 1000; $der = [double][Sw]::Get($d1, 'HoleDepth') * 1000; $aci = [double][Sw]::Get($d1, 'DrillAngle') * 180 / [math]::PI
    if ($fs -ne 'Ø2.0') { throw "FastenerSize yazılamadı: '$fs'" }
    if ([math]::Abs($cap - 2.0) -gt 1e-6 -or [math]::Abs($der - 7.9) -gt 1e-6 -or [math]::Abs($aci - 118) -gt 1e-6) { throw "geometri değişti: Ø$cap kör $der uç $aci" }
    "  unsur adı: $([Sw]::Get($f,'Name')); alt taslaklar: $((@(& { $s = [Sw]::Call($f,'GetFirstSubFeature'); while ($s) { [string][Sw]::Get($s,'Name'); $s = [Sw]::Call($s,'GetNextSubFeature') } })) -join '; ')"
    $rb = [Sw]::Call($doc, 'ForceRebuild3', $false)
    $Vs = [Sw]::Hacim($doc); $Ks = KK
    "SONRA: ForceRebuild3 $rb; hacim $(F '{0:0.###}' $Vs) (fark $(F '{0:+0.######;-0.######;0}' ($Vs - $V0))); kesin kutu $(KKMetin $Ks); hata/uyarılı unsur: $(Hatalar)"
    if ([math]::Abs($Vs - $V0) -gt 1e-4) { throw 'hacim değişti' }
    for ($i = 0; $i -lt 6; $i++) { if ([math]::Abs($Ks[$i] - $K0[$i]) -gt 0.001) { throw 'kesin kutu değişti' } }
    "Boyut: $([Sw]::GetPropResolved((DosyaCpm), 'Boyut')) (kutu değişmedi); Revizyon: $([Sw]::GetPropResolved((DosyaCpm), 'Revizyon'))"
    "--- Rapor3 ---"
    [Kontrol]::Rapor3($doc, $false, $true)
    Kaydet
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if (-not $acikOnce) { TUS-Hata-Kapat }
    throw
} finally {
    try {
        if ($benimBaslik -and -not $acikOnce) {
            $d = [Sw]::Call($script:app, 'GetFirstDocument')
            while ($d) { if ([string][Sw]::Call($d, 'GetPathName') -eq $script:yol) { $t = [string][Sw]::Call($d, 'GetTitle'); if ($t.Trim() -ne '' -and -not [Sw]::Call($d, 'GetSaveFlag')) { [void][Sw]::Call($script:app, 'CloseDoc', $t); "kapatıldı (kaydedilmiş): $t" }; break }; $d = [Sw]::Call($d, 'GetNext') }
        }
    } catch { "kapatma: $_" }
    Birak-Kilit
}
