$DosyaAdi = '261217-002 Kol Yükseltici'; $Kod = '261217-002'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Çelik Sac 0,122 in'; $Adet = '1'
$Tanim = 'Havalı mengene kol yükseltici, iki köşebent + perçin pimi (P02)'
function Kur {
    # F1 iki köşebent kesiti, Ön düzlem, z -1.96..0.14
    $mb.Begin($mb.PFront, 'xy', 0)
    $mb.M(-0.1575, 2.6); $mb.Ln(-0.2795, 2.6); $mb.Ln(-0.2795, 0.364); $mb.AC(-0.3995, 0.364, -0.3995, 0.244); $mb.Ln(-1.2675, 0.244)
    $mb.Ln(-1.2675, 0.122); $mb.Ln(-0.3975, 0.122); $mb.AC(-0.3975, 0.362, -0.1575, 0.362); $mb.Close()
    $mb.M(0.1575, 2.6); $mb.Ln(0.1575, 0.364); $mb.AC(0.3995, 0.364, 0.3995, 0.122); $mb.Ln(1.2675, 0.122); $mb.Ln(1.2675, 0.244)
    $mb.Ln(0.3995, 0.244); $mb.AC(0.3995, 0.364, 0.2795, 0.364); $mb.Ln(0.2795, 2.6); $mb.Close()
    $s = $mb.End('Köşebent Kesiti Taslağı')
    $mb.Extrude($s, 0, -1.96, 0.14, $true, 'Köşebentler') | Out-Null
    $mb.Measure('F1') | Out-Null
    # F2 dikme yan hattı (kesişim)
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(-1.96, 0); $mb.Ln(-1.96, 2.182); $mb.A3(-1.7563, 2.4935, -1.3893, 2.4317); $mb.Ln(-0.0918, 1.2332)
    $mb.A3(0.0391, 0.9595, -0.054, 0.6708); $mb.Ln(-0.054, 0); $mb.Close()
    $s = $mb.End('Dikme Yan Hattı Taslağı')
    $mb.Cut($s, 0, 0, 0, $true, $true, 'Dikme Yan Hattı Kesimi') | Out-Null
    # F3 flanş plan hattı (kesişim)
    $mb.Begin($mb.PTop, 'xz', 0)
    $mb.M(-0.5, 0.2); $mb.Ln(0.5, 0.2); $mb.Ln(0.5, -0.054); $mb.Ln(1.018, -0.054); $mb.AC(1.018, -0.304, 1.2675, -0.2879)
    $mb.Ln(1.2675, -1.7261); $mb.AC(1.018, -1.71, 1.018, -1.96); $mb.Ln(-1.018, -1.96); $mb.AC(-1.018, -1.71, -1.2675, -1.7261)
    $mb.Ln(-1.2675, -0.2879); $mb.AC(-1.018, -0.304, -1.018, -0.054); $mb.Ln(-0.5, -0.054); $mb.Close()
    $s = $mb.End('Flanş Plan Hattı Taslağı')
    $mb.Cut($s, 0, 0, 0, $true, $true, 'Flanş Plan Hattı Kesimi') | Out-Null
    $mb.Measure('F3') | Out-Null
    # F6 perçin pimi, z = -1.62 düzleminde döndürme
    $pp = $mb.OffsetPlane($mb.PFront, -1.62, 'Perçin Pimi Düzlemi')
    $mb.Begin($pp, 'xy', -1.62)
    $mb.M(-0.31887, 2.182); $mb.Ln(-0.31887, 2.3085); $mb.AC(-0.2795, 2.3085, -0.2795, 2.3479); $mb.Ln(-0.2795, 2.3085)
    $mb.Ln(0.2795, 2.3085); $mb.Ln(0.2795, 2.3479); $mb.AC(0.2795, 2.3085, 0.31887, 2.3085); $mb.Ln(0.31887, 2.182)
    $mb.CLine(0.31887, 2.182, -0.31887, 2.182)
    $s = $mb.End('Perçin Pimi Taslağı')
    $mb.Revolve($s, $false, 'Perçin Pimi') | Out-Null
    $mb.HideRef($pp)
    # F4 delikler
    $mb.Begin($mb.PTop, 'xz', 0); $mb.Circ(0.893, -0.38, 0.17); $mb.Circ(0.893, -1.63, 0.17); $s = $mb.End('Flanş Delikleri Taslağı')
    $fd = $mb.Cut($s, 0, 0, 0, $false, $true, 'Flanş Delikleri R0,17')
    $mb.Mirror($mb.PRight, @($fd), 'Flanş Delikleri Aynası') | Out-Null
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(-0.37, 0.932, 0.125); $mb.Circ(-1.477, 1.619, 0.0945); $s = $mb.End('Dikme Delikleri Taslağı')
    $mb.Cut($s, 0, 0, 0, $false, $true, 'Dikme Delikleri R0,125 ve R0,0945') | Out-Null
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Circ(-1.24, 0.8837, 0.19); $s = $mb.End('Sağ Dikme Deliği Taslağı')
    $mb.Cut($s, 0, 0, 0.5, $false, $false, 'Sağ Dikme Deliği R0,19') | Out-Null
    $mb.Measure('F4') | Out-Null
    # F5 eğik zımba pulu (+X dikme)
    $a = @(0.8578, -0.4084, -0.3122); $c = @(0.3699, 0.8533, -1.2515)
    $aa = $a[0]*$a[0] + $a[1]*$a[1] + $a[2]*$a[2]; $ac = $a[0]*$c[0] + $a[1]*$c[1] + $a[2]*$c[2]
    $kb = (0.2482 - $ac) / $aa; $kt = (0.3596 - $ac) / $aa
    $pb = @(0..2 | ForEach-Object { $c[$_] + $kb * $a[$_] }); $pt = @(0..2 | ForEach-Object { $c[$_] + $kt * $a[$_] })
    $kal = ($kt - $kb) * [math]::Sqrt($aa)
    Write-Host ("pul alt merkez ({0:0.####}, {1:0.####}, {2:0.####}), kalınlık {3:0.####}" -f $pb[0], $pb[1], $pb[2], $kal)
    $r = $mb.PlaneNormalAt($pb[0], $pb[1], $pb[2], $pt[0], $pt[1], $pt[2], 'Zımba Pulu Düzlemi')
    $pl = $r[0]
    $x = $mb.PlaneXf($pl); $dot = $x[6]*$a[0] + $x[7]*$a[1] + $x[8]*$a[2]
    Write-Host "düzlem normali · a = $dot"
    $mb.Begin($pl, 'xy', 0); $mb.Circ3($pb[0], $pb[1], $pb[2], 0.19); $s = $mb.End('Zımba Pulu Taslağı')
    $o = $mb.MassIn()
    if ($dot -gt 0) { $mb.Extrude($s, 0, 0, $kal, $true, 'Zımba Pulu') | Out-Null } else { $mb.Extrude($s, 0, -$kal, 0, $true, 'Zımba Pulu') | Out-Null }
    $n = $mb.MassIn(); $dv = $n[3] - $o[3]
    Write-Host ("pul eklenen {0:0.00000} in3, merkez ({1:0.###}, {2:0.###}, {3:0.###})" -f $dv, (($n[3]*$n[0]-$o[3]*$o[0])/$dv), (($n[3]*$n[1]-$o[3]*$o[1])/$dv), (($n[3]*$n[2]-$o[3]*$o[2])/$dv))
    $mb.HideRef($pl)
}
# Beklenen: V 1.2612 | A 23.915 | CoM (0.0007, 0.8561, -1.0974) | X ±1.2675 Y 0.122..2.522 Z -1.96..0.04 | 61 yüz
