$DosyaAdi = '261217-008 Baskı Vidası 3-8-16x2,75'; $Kod = '261217-008'
$SwMalzeme = 'AISI 1020'; $HmMalzeme = 'Sarf Malzeme'; $Adet = '1'
$Tanim = 'Baskı vidası 3/8-16 UNC, altıgen baş AA 0,56 in, modellenmiş helisel diş (H1); yerel çerçeve: Z = vida ekseni, orijin baş alt yüzü'
function Yonlu-Helis($taslak, [double]$z0, [double]$z1, [double]$r0, [bool]$artiZ, [bool]$sagEl, [double]$hatve, [bool]$konik, [double]$konikAci, [string]$ad) {
    # artiZ: helis +Z'ye ilerler; sagEl: sağ el (eksen yönüne göre)
    foreach ($rev in @($false, $true)) { foreach ($cw in @($false, $true)) {
        $h = $mb.Helix($taslak, $rev, $cw, $konik, $false, [math]::Abs($z1 - $z0), $hatve, $konikAci, 0, $ad)
        $p = $mb.HelixProbe($h)
        # kenar yönü ters olabilir: z0'a yakın ucu başlangıç say
        if ([math]::Abs($p[2] - $z0) -lt [math]::Abs($p[5] - $z0)) { $bas = $p[0..2]; $yak = $p[6..8]; $son = $p[3..5] } else { $bas = $p[3..5]; $son = $p[0..2]; $yak = $null }
        $ilerle = ($son[2] - $bas[2])
        $okZ = (($ilerle -gt 0) -eq $artiZ)
        # dönüş yönü: başlangıçtan biraz sonraki noktanın açısal ilerlemesi (z eksenine göre)
        if ($yak -eq $null) { $okEl = $false } else {
            $cz = ($bas[0] * $yak[1] - $bas[1] * $yak[0]) # + ise Z'ye göre saat tersi
            $sag = (($cz -gt 0) -eq ($ilerle -gt 0))
            $okEl = ($sag -eq $sagEl)
        }
        Write-Host ("  helis rev={0} cw={1}: baş ({2:0.####},{3:0.####},{4:0.####}) son z {5:0.####} | Z {6} el {7}" -f $rev, $cw, $bas[0], $bas[1], $bas[2], $son[2], $okZ, $okEl)
        if ($okZ -and $okEl) { return $h }
        $mb.DeleteFeature($h)
    } }
    throw "uygun helis bulunamadı"
}
function Kur {
    # gövde (şaft + uç pahı), Z ekseni etrafında
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M(0.25, 0); $mb.Ln(0.25, 0.1875); $mb.Ln(2.9531, 0.1875); $mb.Ln(3.0, 0.1406); $mb.Ln(3.0, 0); $mb.CLine(3.0, 0, 0.25, 0)
    $s = $mb.End('Şaft Profili Taslağı')
    $mb.Revolve($s, $false, 'Şaft ve Uç Pahı') | Out-Null
    $mb.Measure('şaft') | Out-Null
    # helisel diş 3/8-16: helis + yiv profili süpürme kesme
    $P = 0.0625; $w0 = 0.2618 - 2 * $P; $w1 = $w0 + 47 * $P; $rh = 0.1672
    $hp = $mb.OffsetPlane($mb.PFront, $w0, 'Diş Başlangıç Düzlemi')
    $mb.Begin($hp, 'xy', $w0); $mb.Circ(0, 0, $rh); $hs = $mb.End('Diş Helisi Taslağı')
    $hx = Yonlu-Helis $hs $w0 $w1 $rh $true $true $P $false 0 'Diş Helisi 3-8-16'
    $mb.Begin($mb.PTop, 'xz', 0)
    $mb.Poly(@(0.1469, ($w0 - 0.0039063), 0.1905, ($w0 - 0.029076), 0.1905, ($w0 + 0.029076), 0.1469, ($w0 + 0.0039063)))
    $ps = $mb.End('Diş Yivi Profili Taslağı')
    $mb.SweepCut($ps, $hx, 'Helisel Diş 3-8-16 UNC') | Out-Null
    $mb.Measure('diş') | Out-Null
    $mb.HideRef($hp); $mb.HideRef($hx)
    # altıgen baş
    $mb.Begin($mb.PFront, 'xy', 0); $mb.Hex(0, 0, 0.56 / [math]::Sqrt(3), 90); $s = $mb.End('Altıgen Baş Taslağı')
    $mb.Extrude($s, 0, 0, 0.25, $true, 'Altıgen Baş AA0,56') | Out-Null
}
# Beklenen: V 0.3114 | A 6.045 | yerel CoM (0.0288, -0.0081, 1.2924) | yerel kutu u ±0.28 v ±0.3233 w 0..3.0 | 104 yüz
