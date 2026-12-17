$DosyaAdi = '261217-009 Eyer Pul'; $Kod = '261217-009'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Sarf Malzeme'; $Adet = '2'
$Tanim = 'Eyer pul, kol çatalına oturan dudaklı pul (H2); yerel çerçeve: Y = oturma yüzü dış normali, orijin oturma yüzü merkezi'
function Kur {
    $mb.Begin($mb.PFront, 'xy', 0)
    $mb.M(-0.375, 0); $mb.Ln(0.375, 0); $mb.AC(0.4713, 0.0013, 0.4688, -0.095); $mb.Ln(0.4688, -0.002); $mb.AC(0.3628, -0.0128, 0.375, 0.093)
    $mb.Ln(-0.375, 0.093); $mb.AC(-0.3628, -0.0128, -0.4688, -0.002); $mb.Ln(-0.4688, -0.095); $mb.AC(-0.4713, 0.0013, -0.375, 0); $mb.Close()
    $s = $mb.End('Pul Kesiti Taslağı')
    $mb.Extrude($s, 0, -0.6, 0.6, $true, 'Pul Kesiti') | Out-Null
    $mb.Begin($mb.PTop, 'xz', 0); $mb.Circ(0, 0, 0.5); $s = $mb.End('Pul Dış Çapı Taslağı')
    $mb.Cut($s, 0, 0, 0, $true, $true, 'Pul Dış Çapı R0,5') | Out-Null
    $mb.Begin($mb.PTop, 'xz', 0); $mb.Circ(0, 0, 0.2055); $s = $mb.End('Pul Deliği Taslağı')
    $mb.Cut($s, 0, 0, 0, $false, $true, 'Pul Deliği R0,2055') | Out-Null
}
# Beklenen: V 0.0643 | A 1.832 | yerel CoM v 0.0364 | kutu u ±0.4688 v -0.095..0.093 w ±0.5 | 13 yüz
