$DosyaAdi = '261217-005 Yan Bağlantılar'; $Kod = '261217-005'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Çelik'; $Adet = '1'
$Tanim = 'Havalı mengene yan bağlantılar, iki kademeli lama + iki pim (P05)'
function Kur {
    # F1 iki kademeli lama (sağ + simetriği), Ön düzlem, z -0.68..-0.06
    $mb.Begin($mb.PFront, 'xy', 0)
    foreach ($k in @(1, -1)) {
        $mb.M($k * 0.286, 0.5); $mb.Ln($k * 0.286, 1.7073); $mb.AC($k * 0.347, 1.7073, $k * 0.3039, 1.7504); $mb.Ln($k * 0.3901, 1.8367)
        $mb.AC($k * 0.347, 1.8798, $k * 0.408, 1.8798); $mb.Ln($k * 0.408, 2.7342); $mb.AC($k * 0.347, 2.7342, $k * 0.3901, 2.7773)
        $mb.Ln($k * 0.3039, 2.8636); $mb.AC($k * 0.347, 2.9067, $k * 0.286, 2.9067); $mb.Ln($k * 0.286, 3.9); $mb.Ln($k * 0.408, 3.9)
        $mb.Ln($k * 0.408, 2.9573); $mb.AC($k * 0.469, 2.9573, $k * 0.4259, 2.9141); $mb.Ln($k * 0.5121, 2.8279)
        $mb.AC($k * 0.469, 2.7847, $k * 0.53, 2.7847); $mb.Ln($k * 0.53, 1.8293); $mb.AC($k * 0.469, 1.8293, $k * 0.5121, 1.7861)
        $mb.Ln($k * 0.4259, 1.6999); $mb.AC($k * 0.469, 1.6567, $k * 0.408, 1.6567); $mb.Ln($k * 0.408, 0.5); $mb.Close()
    }
    $s = $mb.End('Kademeli Lamalar Taslağı')
    $mb.Extrude($s, 0, -0.68, -0.06, $true, 'Kademeli Lamalar') | Out-Null
    # F2 stadyum hattı (kesişim)
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(-0.68, 0.932); $mb.Ln(-0.68, 3.432); $mb.A3(-0.37, 3.742, -0.06, 3.432); $mb.Ln(-0.06, 0.932); $mb.A3(-0.37, 0.622, -0.68, 0.932)
    $s = $mb.End('Stadyum Hattı Taslağı')
    $mb.Cut($s, 0, 0, 0, $true, $true, 'Stadyum Hattı Kesimi') | Out-Null
    $mb.Measure('F2') | Out-Null
    # F3, F4 pimler, z = -0.37 düzleminde döndürme
    $pp = $mb.OffsetPlane($mb.PFront, -0.37, 'Pim Düzlemi')
    $mb.Begin($pp, 'xy', -0.37)
    $mb.M(-0.44737, 3.432); $mb.Ln(-0.44737, 3.62); $mb.AC(-0.408, 3.62, -0.408, 3.6594); $mb.Ln(-0.408, 3.62); $mb.Ln(0.408, 3.62)
    $mb.Ln(0.408, 3.6594); $mb.AC(0.408, 3.62, 0.44737, 3.62); $mb.Ln(0.44737, 3.432); $mb.CLine(0.44737, 3.432, -0.44737, 3.432)
    $s = $mb.End('Üst Pim Taslağı')
    $mb.Revolve($s, $false, 'Üst Pim R0,188') | Out-Null
    $mb.Begin($pp, 'xy', -0.37)
    $mb.M(-0.4474, 0.932); $mb.Ln(-0.4474, 1.0806); $mb.Ln(-0.4316, 1.0964); $mb.Ln(-0.408, 1.0964); $mb.Ln(-0.408, 1.057); $mb.Ln(0.408, 1.057)
    $mb.Ln(0.408, 1.0964); $mb.Ln(0.4316, 1.0964); $mb.Ln(0.4474, 1.0806); $mb.Ln(0.4474, 0.932); $mb.CLine(0.4474, 0.932, -0.4474, 0.932)
    $s = $mb.End('Alt Pim Taslağı')
    $mb.Revolve($s, $false, 'Alt Pim R0,125') | Out-Null
    $mb.HideRef($pp)
}
# Beklenen: V 0.5771 | A 10.306 | CoM (0, 2.2739, -0.37) | X ±0.53 Y 0.622..3.742 Z -0.68..-0.06 | 64 yüz
