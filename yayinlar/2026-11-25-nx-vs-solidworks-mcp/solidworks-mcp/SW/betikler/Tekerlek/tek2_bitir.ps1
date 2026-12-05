# Tekerlek 2/2: Tekerlek Kenar Pahları 0.5, Saplama Uç Pahı 0.3, Uç Kök Radyusu R0.4; malzeme, özellikler, amaç testi, düzlemi gizle, Kontrol, kayıt.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-tek2' 5 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $script:yol = Var-Olan 'Tekerlek' 'SLDPRT'; if (-not $script:yol) { throw 'Tekerlek dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc
    $agac0 = Agac; if ($agac0.Count -ne 7) { throw "beklenmeyen ağaç: $($agac0 -join ' | ')" }
    $fm = [Sw]::Get($doc, 'FeatureManager')
    function Kenarlar([scriptblock]$kosul) { $s = @(); foreach ($e in @([Sw]::Call(((GB-Govdeler)[0]), 'GetEdges'))) { if (& $kosul $e) { $s += $e } }; return , $s }
    function Cember($e) { $c = [Sw]::Call($e, 'GetCurve'); if (-not [Sw]::Call($c, 'IsCircle')) { return $null }; return [Sw]::Get($c, 'CircleParams') }
    $V0 = [Sw]::Hacim($doc)

    # W6 Tekerlek Kenar Pahları 0.5: sırtın iki dış kenarı (oluklarla bölünmüş Ø22 yayları, x = ±3.5)
    $ks = Kenarlar { param($e) $p = Cember $e; ($p -ne $null) -and ([math]::Abs($p[6] - 0.011) -lt 1e-7) -and ([math]::Abs([math]::Abs($p[0]) - 0.0035) -lt 1e-7) }
    Write-Host "  sırt kenarı: $($ks.Count) (beklenen 48)"; if ($ks.Count -ne 48) { throw 'sırt kenar sayısı' }
    Clear-Sel; $ilk = $true; foreach ($e in $ks) { [Sw]::SelMarked($doc, $e, (-not $ilk), 0); $ilk = $false }
    $f = [Sw]::Chamfer($doc, 0.0005); Name-Feature $f 'Tekerlek Kenar Pahları 0.5'; Clear-Sel
    [void][Sw]::RenameDim($doc, 'D1@Tekerlek Kenar Pahları 0.5', 'KenarPah'); [void][Sw]::RenameDim($doc, 'D2@Tekerlek Kenar Pahları 0.5', 'KenarPahAci')
    GB-UnsurDenetle $f 'Tekerlek Kenar Pahları 0.5'
    $V1 = [Sw]::Hacim($doc); $dV = $V0 - $V1
    $tahmin = 2 * 2 * [math]::PI * (11 - 0.5 / 3) * 0.125 * ((2 * [math]::PI * 11 - 24 * 1.0) / (2 * [math]::PI * 11))
    Write-Host ("  pah kaldırdı {0:0.###} mm³ (yaklaşık beklenen {1:0.###}: yalnız yay boyu, köşe etkisi hariç)" -f $dV, $tahmin)
    if ($dV -lt 0.8 * $tahmin -or $dV -gt 1.25 * $tahmin) { throw 'kenar pahı hacmi mantıksız' }
    GB-KutuDenetle @(-9.59, 3.456, -28.682, 13.5, 25.434, -6.704) 'Kenar pahları' 0.01

    # Saplama Uç Pahı 0.3: saplama uç yüzünün iki kenarı (Ø3.40 yay + D yüzü kirişi), x = −9.59
    $ku = Kenarlar { param($e) $cp = [Sw]::Call($e, 'GetCurveParams2'); ([math]::Abs($cp[0] + 0.00959) -lt 1e-7) -and ([math]::Abs($cp[3] + 0.00959) -lt 1e-7) }
    Write-Host "  uç kenarı: $($ku.Count) (beklenen 2)"; if ($ku.Count -ne 2) { throw 'uç kenar sayısı' }
    Clear-Sel; [Sw]::SelMarked($doc, $ku[0], $false, 0); [Sw]::SelMarked($doc, $ku[1], $true, 0)
    $f = [Sw]::Chamfer($doc, 0.0003); Name-Feature $f 'Saplama Uç Pahı 0.3'; Clear-Sel
    [void][Sw]::RenameDim($doc, 'D1@Saplama Uç Pahı 0.3', 'UcPah'); [void][Sw]::RenameDim($doc, 'D2@Saplama Uç Pahı 0.3', 'UcPahAci')
    GB-UnsurDenetle $f 'Saplama Uç Pahı 0.3'
    $V2 = [Sw]::Hacim($doc); $dV = $V1 - $V2
    Write-Host ("  uç pahı kaldırdı {0:0.###} mm³ (yaklaşık 0.4)" -f $dV); if ($dV -lt 0.2 -or $dV -gt 0.7) { throw 'uç pahı hacmi mantıksız' }

    # Uç Kök Radyusu R0.4: Askı Aksı (Ø3) ucu ile Orta Tık Ucu (Ø1.6) arasındaki iç köşe, x = 8.0
    $kk = [Sw]::FindCircularEdge($doc, 0.008, 0.014445, -0.017693, 0.0008); if (-not $kk) { throw 'kök kenarı yok' }
    Clear-Sel; [Sw]::SelMarked($doc, $kk, $false, 0)
    $f = [Sw]::Fillet($fm, 0.0004); Name-Feature $f 'Uç Kök Radyusu R0.4'; Clear-Sel
    [void][Sw]::RenameDim($doc, 'D1@Uç Kök Radyusu R0.4', 'KokR')
    GB-UnsurDenetle $f 'Uç Kök Radyusu R0.4'
    $Rr = 0.4; $rc = 0.8 + $Rr * (10 - 3 * [math]::PI) / (12 - 3 * [math]::PI); $Vk = 2 * [math]::PI * $rc * (1 - [math]::PI / 4) * $Rr * $Rr
    $V3 = GB-HacimDenetle ($V2 + $Vk) 'Uç Kök Radyusu' 0.005

    # Malzeme: PLA kütüphanede yok → PET (vekil)
    [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'PET')
    $mid = [string][Sw]::Get($doc, 'MaterialIdName'); Write-Host "  malzeme: $mid"
    if ($mid -notlike '*|PET|*') { [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'ABS'); $mid = [string][Sw]::Get($doc, 'MaterialIdName'); Write-Host "  PET yok, ABS: $mid" }

    # Tasarım amacı testi: UcBoy 5.2 → 5.5 (bilezik ve kök radyusu izlemeli), geri al
    $dm = [Sw]::Call($doc, 'Parameter', 'UcBoy@Tekerlek Taslağı'); [void][Sw]::Call($dm, 'SetSystemValue3', 0.0055, 1, $null); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $k = GB-Kutu; $hata = [string][Yuzey]::HataliUnsurlar($doc)
    Write-Host ("  amaç testi UcBoy 5.5: x üst {0:0.###} (beklenen 13.8); hatalı unsur: '{1}'" -f $k[3], $hata)
    $ok = ([math]::Abs($k[3] - 13.8) -lt 1e-3) -and ($hata -eq 'yok')
    [void][Sw]::Call($dm, 'SetSystemValue3', 0.0052, 1, $null); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    if (-not $ok) { throw 'amaç testi başarısız' }
    [void](GB-HacimDenetle $V3 'geri dönüş' 0.001)

    $k = GB-Kutu; $tr = [Globalization.CultureInfo]::GetCultureInfo('tr-TR')
    $boyut = (@(($k[3]-$k[0]), ($k[4]-$k[1]), ($k[5]-$k[2])) | ForEach-Object { ([math]::Round($_, 1)).ToString('0.#', $tr) }) -join 'x'
    $cpm = DosyaCpm
    foreach ($kv in @(@('HM Malzeme', 'PLA'), @('Adet', '1'), @('Boyut', $boyut), @('Revizyon', '0'))) { [void][Sw]::SetProp($cpm, $kv[0], $kv[1]) }
    $kcpm = [Sw]::Get([Sw]::Call($doc, 'GetActiveConfiguration'), 'CustomPropertyManager')
    foreach ($ad in @('HM Malzeme', 'Adet', 'Boyut')) { if (@([Sw]::Call($kcpm, 'GetNames')) -contains $ad) { [void][Sw]::Call($kcpm, 'Delete2', $ad) } }
    [void][Sw]::SetProp($kcpm, 'Tanım', 'Fare tekerleği Ø22x7, 24 oluk; tek parça aks (D saplama, orta tık ucu)')
    Write-Host "  Boyut = $boyut"
    Clear-Sel; [void][Sw]::SelectById($doc, 'Tekerlek Düzlemi', 'PLANE', $false); [void][Sw]::Call($doc, 'BlankRefGeom'); Clear-Sel

    Write-Host '--- Kontrol Rapor3($doc,$false,$true) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $false, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' }) -join "`n")
    Kaydet
    $fi = Get-Item -LiteralPath $script:yol; Write-Host "  dosya $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count), hacim $([Sw]::Hacim($doc)), kesin kutu $(GB-KutuMetni)"
    Write-Host "  ağaç: $((Agac) -join ' | ')"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    try { $bb = [string][Sw]::Call($script:doc, 'GetTitle'); if ($bb -like '261125-* Tekerlek*') { [void][Sw]::Call($app, 'CloseDoc', $bb); Write-Host "kaydedilmemiş değişikliklerle '$bb' kapatıldı (disk sürümü korunur)" } } catch {}
    throw } finally { Birak-Kilit }
