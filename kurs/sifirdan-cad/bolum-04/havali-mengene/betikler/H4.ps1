$DosyaAdi = '261217-011 Port Tapası'; $Kod = '261217-011'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Sarf Malzeme'; $Adet = '1'
$Tanim = 'Konik port tapası, altıgen lokma yuvalı (H4); yerel çerçeve: Z = dış eksen, orijin üst yüz merkezi'
function Kur {
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(0, 0); $mb.Ln(0, 0.2053); $mb.Ln(-0.026, 0.2045); $mb.Ln(-0.026, 0.1744)
    $tep = @(@(-0.0445, 0.2039), @(-0.0823, 0.2027), @(-0.1201, 0.2016), @(-0.1579, 0.2004), @(-0.1957, 0.1992), @(-0.2335, 0.1980), @(-0.2713, 0.1969))
    $dip = @(@(-0.0634, 0.1726), @(-0.1012, 0.1714), @(-0.1390, 0.1703), @(-0.1768, 0.1691), @(-0.2146, 0.1679), @(-0.2524, 0.1667), @(-0.2901, 0.1656))
    for ($i = 0; $i -lt 7; $i++) { $mb.Ln($tep[$i][0], $tep[$i][1]); $mb.Ln($dip[$i][0], $dip[$i][1]) }
    $mb.Ln(-0.2901, 0); $mb.CLine(-0.2901, 0, 0, 0)
    $s = $mb.End('Tapa Profili Taslağı')
    $mb.Revolve($s, $false, 'Tapa Gövdesi') | Out-Null
    $mb.Begin($mb.PFront, 'xy', 0); $mb.Hex(0, 0, 0.1875 / [math]::Sqrt(3), 90); $s = $mb.End('Lokma Yuvası Taslağı')
    $mb.Cut($s, 0, -0.0725, 0, $false, $false, 'Lokma Yuvası AA0,1875') | Out-Null
}
# Beklenen: V 0.0297 | A 0.921 | yerel CoM w -0.1485 | kutu r 0.2053 w -0.2901..0 | 40 yüz
