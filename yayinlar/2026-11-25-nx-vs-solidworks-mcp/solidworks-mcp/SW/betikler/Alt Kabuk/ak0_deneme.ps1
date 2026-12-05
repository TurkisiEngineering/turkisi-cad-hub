# Alt Kabuk deneme parçası (KAYDEDİLMEZ): taslak eşlemesi tek nokta, havşa Delik Sihirbazı (tip/hacim), PET malzeme adı, dış ilmek seçimi.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-alt-kabuk-deneme' 20
$benimBaslik = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
    $once = Acik-Belgeler
    "açık belgeler: $($once -join ' | ')"
    $doc = [Sw]::Call($app, 'NewDocument', $sablon, 0, 0.0, 0.0); if (-not $doc) { throw 'yeni parça açılamadı' }
    $script:doc = $doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle'); "deneme belgesi: $benimBaslik"
    if ($once -contains $benimBaslik) { throw 'başlık zaten açık listede' }

    $null = Ofset-Duzlem 'Üst Düzlem' 0.4 $false 'Deneme Düzlemi' '' 10 0.4
    Open-SketchOnPlane 'Deneme Düzlemi'
    "AxisType X=$(AxisType 'X') Z=$(AxisType 'Z')"
    DB $true; $pt = Sk-Nokta 10 0.4 -20; DB $false
    $sx = [Sw]::Num($pt, 'X') * 1000; $sy = [Sw]::Num($pt, 'Y') * 1000
    $mm = Nokta-Model $pt
    "eşleme: model (10; 0.4; -20) → taslak ({0:0.###}; {1:0.###}) → model ({2:0.###}; {3:0.###}; {4:0.###})" -f $sx, $sy, $mm[0], $mm[1], $mm[2]
    # nokta sil, blok 20 x 30 dikdörtgen (Dikdortgen yardımcısının sınaması)
    Clear-Sel; [Sw]::Sel($pt, $false); [void][Sw]::Call([Sw]::Get($doc, 'Extension'), 'DeleteSelection2', 0)
    $r = Dikdortgen @(-10, 0.4, -15) @(10, 0.4, -15) @(10, 0.4, 15) @(-10, 0.4, 15)
    $hz = Eksen-Tur 'Z'; $hxx = Eksen-Tur 'X'
    $null = Olcu @($r.L[0]) 'a' @(0, 0.4, -20) 20 'DenEn'
    $null = Olcu @($r.L[1]) 'a' @(15, 0.4, 0) 30 'DenBoy'
    Iliski @($r.M, 'ORIGIN') 'sgVERTICALPOINTS2D'; Iliski @($r.M, 'ORIGIN') 'sgHORIZONTALPOINTS2D'
    "taslak durumu: $(Sk-Status)"
    Close-Sketch 'Deneme Taslağı'
    $f = [Sw]::Extrude($doc, 0, 0.002); Name-Feature $f 'Deneme Gövdesi'
    $v0 = [Sw]::Hacim($doc); $k = [Yuzey]::KesinKutu($doc, 0)
    "gövde hacim $v0, kutu $([Yuzey]::KutuMetni($k)) y {0:0.###}…{1:0.###}" -f ($k[1]*1000), ($k[4]*1000)

    # Havşa: alt yüz (y 0.4, normal -Y), (5; 0.4; 5), tümünden
    Clear-Sel
    if (-not [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -0.0004, 0.005, 0.0004, 0.005, $false)) { throw 'alt yüz seçilemedi' }
    [Delik]::UseSelection = $true
    try { $h = [Delik]::Countersink($doc, 0.005, 0.0004, 0.005, 'M2', 0.0024, 0.0044, [math]::PI / 2, $true, 0) } finally { [Delik]::UseSelection = $false }
    if (-not $h) { 'HAVŞA: null döndü' } else {
        "havşa: $(Uyari $h); tip adı $([Sw]::Call($h, 'GetTypeName2')); ad $([Sw]::Get($h, 'Name'))"
        $v1 = [Sw]::Hacim($doc); "kaldırılan {0:0.###} (beklenen 13.865)" -f ($v0 - $v1)
        "Tanim2: $([Delik]::Tanim2($h))"
        $def = [Sw]::Call($h, 'GetDefinition')
        foreach ($pr in @('Type', 'Standard2', 'FastenerType2', 'FastenerSize', 'EndCondition', 'ThruHoleDiameter', 'CounterSinkDiameter', 'CounterSinkAngle', 'NearSideCounterSink')) { try { "  $pr = $([Sw]::Get($def, $pr))" } catch { "  $pr = ?" } }
        "kenarlar: alt Ø4.4 $([bool][Sw]::FindCircularEdge($doc, 0.005, 0.0004, 0.005, 0.0022)); üst Ø2.4 $([bool][Sw]::FindCircularEdge($doc, 0.005, 0.0024, 0.005, 0.0012))"
    }
    # Malzeme adı denemesi
    [void][Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', 'PET')
    "malzeme (PET): $([Sw]::Get($doc, 'MaterialIdName'))"
    # Dış ilmek seçimi: alt yüzün döngüleri
    Clear-Sel
    foreach ($g in @([Sw]::Call($doc, 'GetBodies2', 0, $true))) { foreach ($y in @([Sw]::Call($g, 'GetFaces'))) {
        $s = [Sw]::Call($y, 'GetSurface'); if (-not [Sw]::Call($s, 'IsPlane')) { continue }
        $bx = [Sw]::Call($y, 'GetBox'); if ([math]::Abs($bx[1] - 0.0004) -gt 1e-7 -or [math]::Abs($bx[4] - 0.0004) -gt 1e-7) { continue }
        foreach ($lp in @([Sw]::Call($y, 'GetLoops'))) { "  alt yüz döngüsü: dış=$([Sw]::Call($lp, 'IsOuter')) kenar=$([Sw]::Call($lp, 'GetEdgeCount'))" }
    } }
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw }
finally {
    try { if ($benimBaslik -and ($benimBaslik.Trim() -ne '')) { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kapatıldı (kaydedilmeden): $benimBaslik" } } catch { "kapatma hatası: $_" }
    Birak-Kilit
}
