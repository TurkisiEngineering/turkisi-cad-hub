$DosyaAdi = '261217-003 Bağlama Kolu'; $Kod = '261217-003'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Çelik'; $Adet = '1'
$Tanim = 'Havalı mengene çatallı bağlama kolu (P03)'
function Kur {
    # F1 çatallı kol plan profili, Üst düzlem, y 1.7885..2.5755
    $mb.Begin($mb.PTop, 'xz', 0)
    # sağ yarı: [tip, (via), uç]
    $sag = @(
        @('L', 0.157, 0.396), @('A', 0.1597, 0.4163, 0.1675, 0.4352), @('L', 0.3049, 0.6741), @('A', 0.3449, 0.7708, 0.3585, 0.8746),
        @('L', 0.3585, 3.213), @('A', 0.2742, 3.4439, 0.0611, 3.5662), @('L', 0.02, 3.413), @('A', 0.1490, 3.3479, 0.201, 3.213),
        @('L', 0.201, 0.862), @('A', 0.1942, 0.8101, 0.1742, 0.7618), @('L', 0.0209, 0.4953), @('A', 0.0053, 0.4575, 0, 0.417))
    $mb.M(0.157, -0.3)
    foreach ($g in $sag) { if ($g[0] -eq 'L') { $mb.Ln($g[1], $g[2]) } else { $mb.A3($g[1], $g[2], $g[3], $g[4]) } }
    # sol yarı: aynası, ters sırada
    $bas = @(, @(0.157, -0.3))
    for ($i = 0; $i -lt $sag.Count - 1; $i++) { $g = $sag[$i]; if ($g[0] -eq 'L') { $bas += , @($g[1], $g[2]) } else { $bas += , @($g[3], $g[4]) } }
    for ($i = $sag.Count - 1; $i -ge 0; $i--) {
        $g = $sag[$i]; $p0 = $bas[$i]
        if ($g[0] -eq 'L') { $mb.Ln(-$p0[0], $p0[1]) } else { $mb.A3(-$g[1], $g[2], -$p0[0], $p0[1]) }
    }
    $mb.Close()
    $s = $mb.End('Çatallı Kol Taslağı')
    $mb.Extrude($s, 0, 1.7885, 2.5755, $true, 'Çatallı Kol') | Out-Null
    $mb.Measure('F1') | Out-Null
    # F2 pivot başı, Sağ düzlem, x -0.157..0.157
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(0, 1.7885); $mb.Ln(-0.0032, 1.7885); $mb.A3(-0.0548, 1.7812, -0.1022, 1.7597); $mb.A3(-0.2611, 1.694, -0.4328, 1.686)
    $mb.Ln(-1.6631, 1.8417); $mb.A3(-1.8773, 1.9552, -1.963, 2.182); $mb.A3(-1.8773, 2.4088, -1.6631, 2.5223); $mb.Ln(-0.4328, 2.678)
    $mb.A3(-0.2611, 2.67, -0.1022, 2.6043); $mb.A3(-0.0548, 2.5828, -0.0032, 2.5755); $mb.Ln(0, 2.5755); $mb.Close()
    $s = $mb.End('Pivot Başı Taslağı')
    $mb.Extrude($s, 0, -0.157, 0.157, $true, 'Pivot Başı') | Out-Null
    $mb.Measure('F2') | Out-Null
    # F3 delikler
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(-1.62, 2.182, 0.189); $mb.Circ(-0.37, 2.182, 0.189); $s = $mb.End('Pivot Delikleri Taslağı')
    $mb.Cut($s, 0, 0, 0, $false, $true, 'Pivot Delikleri R0,189') | Out-Null
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(0.126, 2.182, 0.0885); $s = $mb.End('Sağ Kör Delik Taslağı')
    $mb.Cut($s, 0, -0.0628, 0.2, $false, $false, 'Sağ Kör Delik R0,0885') | Out-Null
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(0.126, 2.182, 0.0875); $s = $mb.End('Sol Kör Delik Taslağı')
    $mb.Cut($s, 0, -0.2, -0.1256, $false, $false, 'Sol Kör Delik R0,0875') | Out-Null
}
# Beklenen: V 1.3272 | A 18.398 | CoM (-0.0001, 2.182, 0.9406) | X ±0.3585 Y 1.682..2.682 Z -1.963..3.5662 | 44 yüz
