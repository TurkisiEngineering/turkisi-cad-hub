$DosyaAdi = '261217-004 Bağlantı Lamı'; $Kod = '261217-004'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Çelik Sac 0,122 in'; $Adet = '1'
$Tanim = 'Havalı mengene U kesitli bağlantı lamı (P04)'
function Kur {
    # F1 U kanal plan profili, Üst düzlem, y 1.8..3.9
    $mb.Begin($mb.PTop, 'xz', 0)
    $mb.M(0.2865, -0.68); $mb.Ln(0.2865, 0.132); $mb.AC(0.1665, 0.132, 0.1665, 0.252); $mb.Ln(-0.1665, 0.252); $mb.AC(-0.1665, 0.132, -0.2865, 0.132)
    $mb.Ln(-0.2865, -0.68); $mb.Ln(-0.1645, -0.68); $mb.Ln(-0.1645, 0.1); $mb.AC(-0.1345, 0.1, -0.1345, 0.13); $mb.Ln(0.1345, 0.13)
    $mb.AC(0.1345, 0.1, 0.1645, 0.1); $mb.Ln(0.1645, -0.68); $mb.Close()
    $s = $mb.End('U Kanal Taslağı')
    $mb.Extrude($s, 0, 1.8, 3.9, $true, 'U Kanal') | Out-Null
    # F2 yan hat (kesişim)
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(-0.06, 2.182); $mb.Ln(-0.06, 2.515); $mb.AC(0.06, 2.515, 0.06, 2.635); $mb.Ln(0.4, 2.635); $mb.Ln(0.4, 3.505); $mb.Ln(0.0591, 3.505)
    $mb.A3(-0.0391, 3.7092, -0.25, 3.792); $mb.Ln(-0.37, 3.792); $mb.A3(-0.5892, 3.7012, -0.68, 3.482); $mb.Ln(-0.68, 2.182)
    $mb.A3(-0.37, 1.872, -0.06, 2.182)
    $s = $mb.End('Lam Yan Hattı Taslağı')
    $mb.Cut($s, 0, 0, 0, $true, $true, 'Lam Yan Hattı Kesimi') | Out-Null
    $mb.Measure('F2') | Out-Null
    # F3 gövde alt dili (y 2.605'e iner), gövde kalınlığında
    $mb.Begin($mb.PFront, 'xy', 0)
    $mb.M(-0.155, 2.635); $mb.AC(-0.155, 2.605, -0.125, 2.605); $mb.Ln(0.125, 2.605); $mb.AC(0.155, 2.605, 0.155, 2.635); $mb.Ln(0.155, 2.7); $mb.Ln(-0.155, 2.7); $mb.Close()
    $s = $mb.End('Gövde Alt Dili Taslağı')
    $mb.Extrude($s, 0, 0.13, 0.252, $true, 'Gövde Alt Dili') | Out-Null
    # F4 gövde üst kesimi
    $mb.Begin($mb.PFront, 'xy', 0); $mb.Circ(0, 3.475, 0.31); $s = $mb.End('Gövde Üst Kesimi Taslağı')
    $mb.Cut($s, 0, 0.0591, 1.0, $false, $false, 'Gövde Üst Kesimi R0,31') | Out-Null
    # F5 pim delikleri
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(-0.37, 2.182, 0.1265); $mb.Circ(-0.37, 3.432, 0.188); $s = $mb.End('Pim Delikleri Taslağı')
    $mb.Cut($s, 0, 0, 0, $false, $true, 'Pim Delikleri R0,1265 ve R0,188') | Out-Null
}
# Beklenen: V 0.3142 | A 6.821 | CoM (0, 2.8604, -0.2483) | X ±0.2865 Y 1.872..3.792 Z -0.68..0.252 | 40 yüz
