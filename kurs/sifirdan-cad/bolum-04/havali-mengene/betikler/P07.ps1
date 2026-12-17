$DosyaAdi = '261217-007 Hava Silindiri'; $Kod = '261217-007'
$SwMalzeme = '6061 Alaşım'; $HmMalzeme = 'Alüminyum'; $Adet = '1'
$Tanim = 'Çift etkili hava silindiri: boru, kafa bloğu, arka kapak, muylular, vida başları, portlar tek gövde (P07); yerel çerçeve C: Z = silindir ekseni, orijin muylu ekseni merkezi'
function Kanal-Nokta([double]$aci, [double]$s, [double]$t) {
    $r = $aci * [math]::PI / 180
    return @(($s * [math]::Cos($r) - $t * [math]::Sin($r)), ($s * [math]::Sin($r) + $t * [math]::Cos($r)))
}
function Kanal-Poly([double]$aci, $st) {
    $l = @(); for ($i = 0; $i -lt $st.Count; $i += 2) { $l += Kanal-Nokta $aci $st[$i] $st[$i + 1] }; $mb.Poly($l)
}
function Y-Helis($taslak, [double]$v0, [double]$v1, [double]$wc, [bool]$sagEl, [double]$hatve, [double]$konikAci, [string]$ad) {
    foreach ($rev in @($false, $true)) { foreach ($cw in @($false, $true)) {
        $h = $mb.Helix($taslak, $rev, $cw, $true, $false, [math]::Abs($v1 - $v0), $hatve, $konikAci, 0, $ad)
        $p = $mb.HelixProbe($h)
        if ([math]::Abs($p[1] - $v0) -lt [math]::Abs($p[4] - $v0)) { $bas = $p[0..2]; $yak = $p[6..8]; $son = $p[3..5] } else { $bas = $p[3..5]; $son = $p[0..2]; $yak = $null }
        $ilerle = $son[1] - $bas[1]
        $okY = (($ilerle -gt 0) -eq ($v1 -gt $v0))
        if ($yak -eq $null) { $okEl = $false } else {
            $cy = ($bas[2] - $wc) * $yak[0] - $bas[0] * ($yak[2] - $wc)
            $okEl = ((($cy -gt 0) -eq ($ilerle -gt 0)) -eq $sagEl)
        }
        $rb = [math]::Sqrt($bas[0] * $bas[0] + ($bas[2] - $wc) * ($bas[2] - $wc)); $rs = [math]::Sqrt($son[0] * $son[0] + ($son[2] - $wc) * ($son[2] - $wc))
        Write-Host ("  helis rev={0} cw={1}: baş ({2:0.####},{3:0.####},{4:0.####}) r {5:0.#####} → son v {6:0.####} r {7:0.#####} | Y {8} el {9}" -f $rev, $cw, $bas[0], $bas[1], $bas[2], $rb, $son[1], $rs, $okY, $okEl)
        if ($okY -and $okEl) { return $h }
        $mb.DeleteFeature($h)
    } }
    throw "uygun helis bulunamadı"
}
function Kur {
    $R = 1.04331
    # F1 boru
    $mb.Begin($mb.PFront, 'xy', 0); $mb.Circ(0, 0, $R); $s = $mb.End('Boru Taslağı')
    $mb.Extrude($s, 0, -4.2126, -0.3937, $true, 'Boru') | Out-Null
    $mb.Begin($mb.PFront, 'xy', 0)
    foreach ($a in @(167, 193)) { Kanal-Poly $a @(0.8584, -0.128, 0.9855, -0.128, 0.9855, -0.1024, 1.2, -0.1024, 1.2, 0.1024, 0.9855, 0.1024, 0.9855, 0.128, 0.8584, 0.128) }
    foreach ($a in @(10, -10)) {
        $sk = 0.9451 + [math]::Sqrt(0.0827 * 0.0827 - 0.06 * 0.06)
        $p1 = Kanal-Nokta $a $sk 0.06; $p2 = Kanal-Nokta $a 1.2 0.06; $p3 = Kanal-Nokta $a 1.2 -0.06; $p4 = Kanal-Nokta $a $sk -0.06; $pv = Kanal-Nokta $a (0.9451 - 0.0827) 0
        $mb.M($p1[0], $p1[1]); $mb.Ln($p2[0], $p2[1]); $mb.Ln($p3[0], $p3[1]); $mb.Ln($p4[0], $p4[1]); $mb.A3($pv[0], $pv[1], $p1[0], $p1[1])
    }
    $s = $mb.End('Boru Kanalları Taslağı')
    $mb.Cut($s, 0, -4.2126, -0.3937, $false, $false, 'Boru Kanalları (2 T + 2 Anahtar Deliği)') | Out-Null
    $mb.Measure('F1') | Out-Null
    # F2 kafa bloğu
    $cx = 1.1614 - 0.2362; $cy = $R - 0.2362
    $mb.Begin($mb.PFront, 'xy', 0)
    $mb.M(-$cx, $R); $mb.Ln($cx, $R); $mb.AC($cx, $cy, 1.1614, $cy); $mb.Ln(1.1614, -$cy); $mb.AC($cx, -$cy, $cx, -$R); $mb.Ln(-$cx, -$R)
    $mb.AC(-$cx, -$cy, -1.1614, -$cy); $mb.Ln(-1.1614, $cy); $mb.AC(-$cx, $cy, -$cx, $R)
    $s = $mb.End('Kafa Bloğu Taslağı')
    $mb.Extrude($s, 0, -0.3937, 0.5512, $true, 'Kafa Bloğu') | Out-Null
    $mb.Measure('F2') | Out-Null
    # F3 arka kapak yassılıkları
    $mb.Begin($mb.PFront, 'xy', 0)
    $mb.Poly(@(-0.36, 0.9843, 0.36, 0.9843, 0.36, 1.3, -0.36, 1.3))
    Kanal-Poly 135 @(0.9843, -0.36, 1.3, -0.36, 1.3, 0.36, 0.9843, 0.36)
    $s = $mb.End('Arka Kapak Yassılıkları Taslağı')
    $mb.Cut($s, 0, -4.2126, -3.5827, $false, $false, 'Arka Kapak Yassılıkları') | Out-Null
    # F4 alt düz kesim (global düzlem, yerel çerçevede)
    $k = 0.269630 / 0.962963
    $va = -0.767716 - $k * (-4.6 + 4.212595); $vb = -0.767716 - $k * (-2.5 + 4.212595)
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Poly(@(-4.6, $va, -2.5, $vb, -2.5, -2.0, -4.6, -2.0)); $s = $mb.End('Alt Düz Kesim Taslağı')
    $mb.Cut($s, 0, 0, 0, $false, $true, 'Alt Düz Kesim') | Out-Null
    $mb.Measure('F4') | Out-Null
    # F5 mil yuvası
    $mb.Begin($mb.PFront, 'xy', 0); $mb.Circ(0, 0, 0.31496); $s = $mb.End('Mil Yuvası Taslağı')
    $mb.Cut($s, 0, -3.3858, 0.5512, $false, $false, 'Mil Yuvası R0,31496') | Out-Null
    # F6 muylu (+u) + altıgen lokma, ayna
    $mb.Begin($mb.PFront, 'xy', 0)
    $mb.M(1.1614, 0); $mb.Ln(1.1614, 0.155); $mb.Ln(1.5875, 0.155); $mb.Ln(1.6014, 0.1411); $mb.Ln(1.6014, 0); $mb.CLine(1.6014, 0, 1.1614, 0)
    $s = $mb.End('Muylu Pimi Taslağı')
    $fm1 = $mb.Revolve($s, $false, 'Muylu Pimi R0,155')
    $mb.Begin($mb.PRight, 'zy', 0); $mb.Hex(0, 0, 0.161 / [math]::Sqrt(3), 0); $s = $mb.End('Muylu Lokma Yuvası Taslağı')
    $fm2 = $mb.Cut($s, 0, 1.4414, 1.7, $false, $false, 'Muylu Lokma Yuvası AA0,161')
    $mb.Mirror($mb.PRight, @($fm1, $fm2), 'Muylu Aynası') | Out-Null
    $mb.Measure('F6') | Out-Null
    # F7 üç vida başı
    $vb3 = @(@(0, -0.9055), @(0.6403, 0.6403), @(-0.6403, 0.6403))
    $mb.Begin($mb.PFront, 'xy', 0); foreach ($c in $vb3) { $mb.Circ($c[0], $c[1], 0.1575) }; $s = $mb.End('Vida Havşaları Taslağı')
    $mb.Cut($s, 0, 0.3543, 0.5512, $false, $false, 'Vida Havşaları R0,1575') | Out-Null
    $mb.Begin($mb.PFront, 'xy', 0); foreach ($c in $vb3) { $mb.Circ($c[0], $c[1], 0.1378) }; $s = $mb.End('Vida Başları Taslağı')
    $mb.Extrude($s, 0, 0.3543, 0.5276, $true, 'Vida Başları R0,1378') | Out-Null
    $mb.Begin($mb.PFront, 'xy', 0); foreach ($c in $vb3) { $mb.Hex($c[0], $c[1], 0.1575 / [math]::Sqrt(3), 90) }; $s = $mb.End('Vida Lokma Yuvaları Taslağı')
    $mb.Cut($s, 0, 0.4528, 0.5276, $false, $false, 'Vida Lokma Yuvaları AA0,1575') | Out-Null
    $mb.Measure('F7') | Out-Null
    # F8 ön tapa portu (düz konik)
    $w8 = 0.0787
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M($w8, 1.1); $mb.Ln($w8 + 0.25919, 1.1); $mb.Ln($w8 + 0.1775, 1.0183); $mb.Ln($w8 + 0.1684, 0.7283); $mb.Ln($w8 + 0.1684, 0.6575); $mb.Ln($w8, 0.5602); $mb.CLine($w8, 0.5602, $w8, 1.1)
    $s = $mb.End('Ön Port Taslağı')
    $mb.Revolve($s, $true, 'Ön Port Konik') | Out-Null
    # F9 arka dişli port (üst), sonra 45° desen
    $w9 = -3.9173
    $mb.Begin($mb.PRight, 'zy', 0)
    $mb.M($w9, 1.05); $mb.Ln($w9 + 0.2864, 1.05); $mb.Ln($w9 + 0.185092, 0.948692); $mb.Ln($w9 + 0.177985, 0.7204); $mb.Ln($w9 + 0.1308, 0.7204)
    $mb.Ln($w9 + 0.1308, 0.5118); $mb.Ln($w9, 0.4363); $mb.CLine($w9, 0.4363, $w9, 1.05)
    $s = $mb.End('Arka Port Taslağı')
    $fp1 = $mb.Revolve($s, $true, 'Arka Port Delik ve Havşa')
    $mb.Measure('F9 port') | Out-Null
    $fp = @($fp1)
    try {
        $tn = [math]::Tan(1.783 * [math]::PI / 180); $P = 1.0 / 27; $hc = 0.0111 + 27 * $P; $hEnd = 0.7204 + 0.0162
        $rRoot = 0.2107 + (($hc - 0.9843) * $tn); $rCrest = 0.1862 + (($hc - 0.9843) * $tn); $rMid = ($rRoot + $rCrest) / 2
        $hp = $mb.OffsetPlane($mb.PTop, $hc, 'Port Dişi Başlangıç Düzlemi')
        $mb.Begin($hp, 'xz', $hc); $mb.Circ(0, $w9, $rMid); $hs = $mb.End('Port Dişi Helisi Taslağı')
        $hx = Y-Helis $hs $hc $hEnd $w9 $true $P 1.783 'Port Dişi Helisi 1-8 NPT'
        $pp = $mb.OffsetPlane($mb.PFront, $w9, 'Port Dişi Profil Düzlemi')
        $rin = $rCrest - 0.003; $hw = 0.0162037 + 0.003 * 0.5669
        $mb.Begin($pp, 'xy', $w9)
        $mb.Poly(@($rRoot, ($hc - 0.0023148), $rRoot, ($hc + 0.0023148), $rin, ($hc + $hw), $rin, ($hc - $hw)))
        $ps = $mb.End('Port Dişi Yivi Taslağı')
        $fp2 = $mb.SweepCut($ps, $hx, 'Arka Port Konik Dişi 1-8 NPT')
        $fp += $fp2
        $mb.HideRef($hp); $mb.HideRef($pp); $mb.HideRef($hx)
        $mb.Measure('F9 diş') | Out-Null
    } catch { Write-Host "DİŞ KURULAMADI: $($_.Exception.Message)" }
    $ax = $mb.AxisFromPlanes($mb.PTop, $mb.PRight, 'Silindir Ekseni')
    $o = $mb.MassIn()
    $mb.CircPattern($ax, $fp, 2, 45, $false, 'Arka Port Deseni 45°') | Out-Null
    $n = $mb.MassIn(); $dv = $o[3] - $n[3]
    Write-Host ("desen kaldırılan {0:0.00000} in3, merkez ({1:0.###}, {2:0.###}, {3:0.###})" -f $dv, (($o[3]*$o[0]-$n[3]*$n[0])/$dv), (($o[3]*$o[1]-$n[3]*$n[1])/$dv), (($o[3]*$o[2]-$n[3]*$n[2])/$dv))
    $mb.HideRef($ax)
}
# Beklenen: V 15.6145 | A 60.111 | yerel CoM (0.0111, -0.0016, -1.6583) | u ±1.6014 | 167 yüz
