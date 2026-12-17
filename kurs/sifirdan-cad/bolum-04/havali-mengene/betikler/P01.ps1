$DosyaAdi = '261217-001 Taban Braketi'; $Kod = '261217-001'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Çelik Sac 0,122 in'; $Adet = '1'
$Tanim = 'Havalı mengene taban braketi (P01)'
function Kur {
    # F1 U profil, Ön düzlem, z -4.22..0
    $mb.Begin($mb.PFront, 'xy', 0)
    $mb.M(-1.312, 0); $mb.Ln(1.312, 0); $mb.AC(1.312, 0.12, 1.432, 0.12); $mb.Ln(1.432, 3.2); $mb.Ln(1.31, 3.2); $mb.Ln(1.31, 0.182)
    $mb.AC(1.25, 0.182, 1.25, 0.122); $mb.Ln(-1.25, 0.122); $mb.AC(-1.25, 0.182, -1.31, 0.182); $mb.Ln(-1.31, 3.2); $mb.Ln(-1.432, 3.2)
    $mb.Ln(-1.432, 0.12); $mb.AC(-1.312, 0.12, -1.312, 0); $mb.Close()
    $s = $mb.End('Taban U Profili Taslağı')
    $mb.Extrude($s, 0, -4.22, 0, $true, 'Taban U Profili') | Out-Null
    $mb.Measure('F1') | Out-Null
    # F2 yan duvar dış hattı (kesişim)
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(0, 0); $mb.Ln(0, 0.122); $mb.AC(-0.12, 0.122, -0.0495, 0.2191); $mb.Ln(-3.5693, 2.7719)
    $mb.A3(-3.81, 2.85, -4.22, 2.44); $mb.Ln(-4.22, 0); $mb.Close()
    $s = $mb.End('Yan Duvar Hattı Taslağı')
    $mb.Cut($s, 0, 0, 0, $true, $true, 'Yan Duvar Hattı Kesimi') | Out-Null
    $mb.Measure('F2') | Out-Null
    # F3 muylu yuvası (+X), sonra ayna
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(-3.81, 2.44, 0.2235); $s = $mb.End('Muylu Boynu Taslağı')
    $f2 = $mb.Extrude($s, 0, 1.297, 1.31, $true, 'Muylu Boynu')
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(-3.81, 2.44, 0.31); $s = $mb.End('Muylu Halkası Taslağı')
    $f1 = $mb.Extrude($s, 0, 1.162, 1.297, $true, 'Muylu Halkası')
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(-3.81, 2.44, 0.157); $s = $mb.End('Muylu Deliği Taslağı')
    $f3 = $mb.Cut($s, 0, 1.162, 1.432, $false, $false, 'Muylu Deliği R0,157')
    $mb.Mirror($mb.PRight, @($f2, $f1, $f3), 'Muylu Aynası') | Out-Null
    $mb.Measure('F3') | Out-Null
    # F4 bağlantı delikleri (oval), +X, sonra ayna
    $mb.Begin($mb.PTop, 'xz', 0)
    foreach ($zc in @(-0.38, -1.63)) {
        $mb.M(0.893, $zc + 0.17); $mb.A3(1.063, $zc, 0.893, $zc - 0.17); $mb.Ln(0.890, $zc - 0.17); $mb.A3(0.720, $zc, 0.890, $zc + 0.17); $mb.Close()
    }
    $s = $mb.End('Bağlantı Delikleri Taslağı')
    $f4 = $mb.Cut($s, 0, 0, 0, $false, $true, 'Bağlantı Delikleri 0,34 Oval')
    $mb.Mirror($mb.PRight, @($f4), 'Bağlantı Delikleri Aynası') | Out-Null
}
# Beklenen: V 3.0572 | CoM (0, 0.6531, -2.4906) | X ±1.432 Y 0..2.85 Z -4.22..0 | 58 yüz
