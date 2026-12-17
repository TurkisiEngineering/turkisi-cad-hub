$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'mengene-p08' 20
try {
    . "$PSScriptRoot\ortak.ps1"
    $asmAd = '261217-012 Havalı Mengene Montajı.SLDASM'; $asmYol = "$klasor\$asmAd"
    foreach ($t in (Acik-Belgeler)) { Write-Host "açık: $t" }
    $asm = [Sw]::Call($app, 'OpenDoc', $asmYol, 2); [Sw]::Call($app, 'ActivateDoc', $asmAd) | Out-Null
    $mb.Attach($asm)
    $ad = @{ P01 = '261217-001 Taban Braketi-1'; P02 = '261217-002 Kol Yükseltici-1'; P03 = '261217-003 Bağlama Kolu-1'; P04 = '261217-004 Bağlantı Lamı-1'
             P05 = '261217-005 Yan Bağlantılar-1'; P06 = '261217-006 Piston Mili-1'; P07 = '261217-007 Hava Silindiri-1'; H1 = '261217-008 Baskı Vidası 3-8-16x2,75-1'
             H2a = '261217-009 Eyer Pul-1'; H2b = '261217-009 Eyer Pul-2'; H3a = '261217-010 Altıgen Somun 3-8-16-1'; H3b = '261217-010 Altıgen Somun 3-8-16-2'; H4 = '261217-011 Port Tapası-1' }
    $c = @{}; foreach ($k in $ad.Keys) { $c[$k] = $mb.Comp($asm, $ad[$k]) }
    $once = @{}; foreach ($k in $c.Keys) { $once[$k] = $mb.Xf($c[$k]) }
    function Kayma { $m = 0; $kim = ''; foreach ($k in $c.Keys) { $x = $mb.Xf($c[$k]); for ($i = 0; $i -lt 12; $i++) { $d = [math]::Abs($x[$i] - $once[$k][$i]); if ($i -ge 9) { $d = $d / 0.0254 }; if ($d -gt $m) { $m = $d; $kim = $k } } }; return "en büyük kayma $([math]::Round($m, 6)) ($kim)" }
    $hareketli = @('P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'H1', 'H2a', 'H2b', 'H3a', 'H3b', 'H4')
    $mb.Unfix($asm, [object[]]@($hareketli | ForEach-Object { $c[$_] }))
    Write-Host ($mb.FixAll($asm, [object[]]@($c['P01'])))
    $X = @(1, 0, 0)
    function Sil($k, $r, $y, $z) { return $mb.CylFace($c[$k], $r, 0, $y, $z, 1, 0, 0) }
    # yükseltici tabana rijit (aynı global çerçeve)
    foreach ($p in @('Ön Düzlem', 'Üst Düzlem', 'Sağ Düzlem')) { $mb.AddMate($asm, 0, $mb.CPlane($c['P02'], $p), $mb.CPlane($c['P01'], $p), 0, "Yükseltici $p") | Out-Null }
    # kol pivotu
    $mb.AddMate($asm, 1, (Sil 'P03' 0.189 2.182 -1.62), (Sil 'P02' 0.1265 2.182 -1.62), 0, 'Kol Pivotu') | Out-Null
    $mb.AddMate($asm, 0, $mb.CPlane($c['P03'], 'Sağ Düzlem'), $mb.CPlane($c['P01'], 'Sağ Düzlem'), 0, 'Kol Orta Düzlemi') | Out-Null
    # yan bağlantılar alt pim
    $mb.AddMate($asm, 1, (Sil 'P05' 0.125 0.932 -0.37), (Sil 'P02' 0.125 0.932 -0.37), 0, 'Yan Bağlantı Alt Pimi') | Out-Null
    $mb.AddMate($asm, 0, $mb.CPlane($c['P05'], 'Sağ Düzlem'), $mb.CPlane($c['P01'], 'Sağ Düzlem'), 0, 'Yan Bağlantı Orta Düzlemi') | Out-Null
    # bağlantı lamı
    $mb.AddMate($asm, 1, (Sil 'P04' 0.1265 2.182 -0.37), (Sil 'P03' 0.189 2.182 -0.37), 0, 'Lam-Kol Mafsalı') | Out-Null
    $mb.AddMate($asm, 1, (Sil 'P04' 0.188 3.432 -0.37), (Sil 'P05' 0.188 3.432 -0.37), 0, 'Lam-Üst Pim Mafsalı') | Out-Null
    $mb.AddMate($asm, 0, $mb.CPlane($c['P04'], 'Sağ Düzlem'), $mb.CPlane($c['P01'], 'Sağ Düzlem'), 0, 'Lam Orta Düzlemi') | Out-Null
    Write-Host (Kayma)
    # silindir muylusu
    $mb.AddMate($asm, 1, $mb.CylFace($c['P07'], 0.155, 0, 0, 0, 1, 0, 0), (Sil 'P01' 0.157 2.44 -3.81), 0, 'Silindir Muylusu') | Out-Null
    $mb.AddMate($asm, 0, $mb.CPlane($c['P07'], 'Sağ Düzlem'), $mb.CPlane($c['P01'], 'Sağ Düzlem'), 0, 'Silindir Orta Düzlemi') | Out-Null
    # piston mili: çatal pimde, silindir yuvasında kayar
    $mb.AddMate($asm, 1, $mb.CylFace($c['P06'], 0.188, 0, 0, 0, 1, 0, 0), (Sil 'P05' 0.188 3.432 -0.37), 0, 'Mil Çatal Mafsalı') | Out-Null
    $mb.AddMate($asm, 1, $mb.CylFace($c['P06'], 0.31496, 0, 0, -2, 0, 0, 1), $mb.CylFace($c['P07'], 0.31496, 0, 0, -1, 0, 0, 1), 0, 'Mil-Silindir Kızağı') | Out-Null
    $mb.AddMate($asm, 0, $mb.CPlane($c['P06'], 'Sağ Düzlem'), $mb.CPlane($c['P01'], 'Sağ Düzlem'), 0, 'Mil Orta Düzlemi') | Out-Null
    Write-Host (Kayma)
    # hazır parçalar: kola ve silindire kilit
    foreach ($k in @('H1', 'H2a', 'H2b', 'H3a', 'H3b')) { $mb.AddMate($asm, 16, $c[$k], $c['P03'], 0, "$k Kola Kilit") | Out-Null }
    $mb.AddMate($asm, 16, $c['H4'], $c['P07'], 0, 'Tapa Silindire Kilit') | Out-Null
    [Sw]::Call($asm, 'EditRebuild3') | Out-Null
    Write-Host $mb.TakeLog()
    Write-Host (Kayma)
    Write-Host ($mb.MateErrors($asm))
    foreach ($k in $hareketli) { Write-Host ("  $k durum " + [Sw]::Call($c[$k], 'GetConstrainedStatus')) }
    Kaydet-Parca $asm $asmYol
} finally { Birak-Kilit }
