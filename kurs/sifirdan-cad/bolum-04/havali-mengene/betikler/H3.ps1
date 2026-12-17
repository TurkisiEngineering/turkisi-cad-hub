$DosyaAdi = '261217-010 Altıgen Somun 3-8-16'; $Kod = '261217-010'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Sarf Malzeme'; $Adet = '2'
$Tanim = 'Altıgen somun 3/8-16, AA 0,56 in, düz delik diş iç çapında (H3); yerel çerçeve: Z = eksen, orijin alt yüz merkezi'
function Kur {
    $mb.Begin($mb.PFront, 'xy', 0); $mb.Hex(0, 0, 0.56 / [math]::Sqrt(3), 90); $s = $mb.End('Altıgen Gövde Taslağı')
    $mb.Extrude($s, 0, 0, 0.22, $true, 'Altıgen Gövde AA0,56') | Out-Null
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(-0.05, 0); $mb.Ln(-0.05, 0.2375); $mb.Ln(0.0339, 0.1536); $mb.Ln(0.1861, 0.1536); $mb.Ln(0.27, 0.2375); $mb.Ln(0.27, 0); $mb.CLine(0.27, 0, -0.05, 0)
    $s = $mb.End('Somun Deliği Taslağı')
    $mb.Revolve($s, $true, 'Somun Deliği R0,1536 ve Havşalar') | Out-Null
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.Poly(@(0, 0.28, 0.03215, 0.4, -0.05, 0.4, -0.05, 0.28)); $mb.Poly(@(0.22, 0.28, 0.18785, 0.4, 0.27, 0.4, 0.27, 0.28)); $mb.CLine(-0.05, 0, 0.27, 0)
    $s = $mb.End('Köşe Pahları Taslağı')
    $mb.Revolve($s, $true, 'Köşe Pahları 75°') | Out-Null
}
# Beklenen: V 0.0421 | A 0.985 | yerel CoM w 0.11 | kutu u ±0.28 v ±0.3233 w 0..0.22 | 26 yüz
