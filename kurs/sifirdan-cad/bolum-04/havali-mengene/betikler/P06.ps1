$DosyaAdi = '261217-006 Piston Mili'; $Kod = '261217-006'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Çelik'; $Adet = '1'
$Tanim = 'Havalı mengene piston mili, yassı çatal uçlu (P06); yerel çerçeve: Z = mil ekseni, orijin çatal pim merkezi'
function Kur {
    # 1 mil gövdesi, Sağ düzlemde (w, r) profili, Z ekseni etrafında döndürme
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(-5.1732, 0); $mb.Ln(-5.1732, 0.1606); $mb.Ln(-5.1370, 0.19685); $mb.Ln(-4.3661, 0.19685); $mb.Ln(-4.3661, 0.31496)
    $mb.Ln(-0.6839, 0.31496); $mb.Ln(-0.6496, 0.29528); $mb.Ln(0.0197, 0.29528); $mb.AC(0.0197, 0, 0.31498, 0)
    $mb.CLine(0.31498, 0, -5.1732, 0)
    $s = $mb.End('Mil Profili Taslağı')
    $mb.Revolve($s, $false, 'Mil Gövdesi') | Out-Null
    $mb.Measure('gövde') | Out-Null
    # 2 çatal yassılığı (+u), sonra ayna
    $mb.Begin($mb.PTop, 'xz', 0)
    $mb.Poly(@(0.124, -0.4749, 0.124, 0.5, 0.4, 0.5, 0.4, -0.6462, 0.29528, -0.6462))
    $s = $mb.End('Çatal Yassılığı Taslağı')
    $f = $mb.Cut($s, 0, 0, 0, $false, $true, 'Çatal Yassılığı')
    $mb.Mirror($mb.PRight, @($f), 'Çatal Yassılığı Aynası') | Out-Null
    # 3 çapraz pim deliği
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(0, 0, 0.188); $s = $mb.End('Çatal Pim Deliği Taslağı')
    $mb.Cut($s, 0, 0, 0, $false, $true, 'Çatal Pim Deliği R0,188') | Out-Null
}
# Beklenen: V 1.3683 | A 10.315 | yerel CoM w ≈ -2.4866 | yerel kutu u ±0.315 w -5.1732..0.315 | 20 yüz
