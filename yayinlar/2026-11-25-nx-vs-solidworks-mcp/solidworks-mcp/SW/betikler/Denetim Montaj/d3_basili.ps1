# Denetim 3: tam basılı konumlar (geçici gövde kopyaları, Parasolid kesişimi ile dur arama). Montaja DOKUNMAZ, KAYDETMEZ.
$ErrorActionPreference = 'Stop'
$dd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj'
Start-Transcript -Path "$dd\d3.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'montaj-denetci-d3' 5
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd\dortak.ps1"
    $asm = Montaj-Ac
    $B = Bilesen-Sozluk $asm
    $pcb = $B['PCB']
    $D = 'MontajDenetci30Bag' -as [type]
    $d2f = [MontajDenetci30Bag]::Gecici($app, $pcb, $null, 'D2F')
    Write-Host "D2F gövdeleri: $($d2f.Count)"
    foreach ($n in 1..6) {
        $pl = [MontajDenetci30Bag]::Gecici($app, $pcb, $null, "SW$n Plunger"); $gv = [MontajDenetci30Bag]::Gecici($app, $pcb, $null, "SW$n D2F")
        $u1 = [MontajDenetci30Bag]::UcNokta($pl, -1, 0, 0); $u2 = [MontajDenetci30Bag]::UcNokta($pl, 1, 0, 0); $u3 = [MontajDenetci30Bag]::UcNokta($pl, 0, 0, -1); $u4 = [MontajDenetci30Bag]::UcNokta($pl, 0, 0, 1); $u5 = [MontajDenetci30Bag]::UcNokta($pl, 0, 1, 0); $u6 = [MontajDenetci30Bag]::UcNokta($gv, 0, 1, 0)
        Write-Host ("  SW{0} plunger x {1}…{2}, z {3}…{4}, üst y {5}; gövde üst y {6}" -f $n, (Mm $u1[0]), (Mm $u2[0]), (Mm $u3[2]), (Mm $u4[2]), (Mm $u5[1]), (Mm $u6[1]))
    }
    # öz sınama: sağ tuşu 2 mm aşağı ötele, D2F ile kesişim olmalı
    $sk = [MontajDenetci30Bag]::Gecici($app, $B['SagTus'], [MontajDenetci30Bag]::Otele(0, -0.002, 0), '')
    $sv = 0.0; foreach ($h in $d2f) { $kk = [MontajDenetci30Bag]::Kesisim($sk[0], $h); $sv += $kk[0]; Write-Host ("  öz sınama {0}: hacim {1:0.####} mm³, not '{2}'" -f [MontajDenetci30Bag]::GovdeAdi($h), $kk[0], [MontajDenetci30Bag]::KesisimNot) }
    # diğer bileşenlerin gövdeleri (hareketli parça hariç)
    function Digerleri([string[]]$haric) { $l = @(); foreach ($k in $script:B.Keys) { if ($haric -notcontains $k) { $l += [MontajDenetci30Bag]::Gecici($script:app, $script:B[$k], $null, '') } }; return , $l }
    $sonuc = [ordered]@{}
    function Rapor-Don([string]$k, [double[]]$u, [double[]]$p, [double]$thMax, [double[]]$izNokta, [string]$etiket) {
        $t0 = Get-Date
        $r = [MontajDenetci30Bag]::DurAciK($script:app, $script:B[$k], '', $u[0], $u[1], $u[2], $p[0], $p[1], $p[2], $thMax, $script:d2f, 1e-5, 20)
        $th = $r[0]
        Write-Host ("--- {0}: dur açısı θ = {1:0.000000} rad ({2:0.0000}°) (kesişim hacmi alt/üst {3:0.######} / {4:0.######} mm³; {5:0.0} sn)" -f $k, $th, ($th * 180 / [math]::PI), $r[1], $r[2], ((Get-Date) - $t0).TotalSeconds)
        if ([double]::IsNaN($th)) { Write-Host "  DUR BULUNAMADI (θmax $thMax içinde D2F gövdesine temas yok)"; return }
        $xf = [MontajDenetci30Bag]::Don($u[0], $u[1], $u[2], $p[0], $p[1], $p[2], $th)
        $q = [MontajDenetci30Bag]::Uygula($xf, $izNokta[0], $izNokta[1], $izNokta[2])
        Write-Host ("  {0} ({1}, {2}, {3}) → ({4}, {5}, {6}); iniş {7} mm" -f $etiket, (Mm $izNokta[0]), (Mm $izNokta[1]), (Mm $izNokta[2]), (Mm $q[0]), (Mm $q[1]), (Mm $q[2]), (Mm ($izNokta[1] - $q[1])))
        Write-Host '  temas yeri (θ·1.002):'
        $xf2 = [MontajDenetci30Bag]::Don($u[0], $u[1], $u[2], $p[0], $p[1], $p[2], $th * 1.002)
        Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($script:app, $script:B[$k], $xf2, ''), $script:d2f, 0))
        Write-Host '  dur konumunda bütün öteki gövdelerle kesişim:'
        Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($script:app, $script:B[$k], $xf, ''), (Digerleri @($k)), 1e-6))
        $script:sonuc[$k] = @{ tur = 'don'; u = $u; p = $p; th = $th }
    }
    $X = [double[]]@(1, 0, 0); $Z = [double[]]@(0, 0, 1)
    Rapor-Don 'SagTus' $X ([double[]]@(0, 0.033, 0.018)) -0.04 ([double[]]@(0.01905, 0.013645, -0.022063)) 'nub alt merkezi'
    Rapor-Don 'SolTus' $X ([double[]]@(0, 0.033, 0.018)) -0.04 ([double[]]@(-0.01905, 0.013645, -0.022063)) 'nub alt merkezi'
    Rapor-Don 'YanTus1' $Z ([double[]]@(-0.026, 0.014, 0)) -0.2 ([double[]]@(-0.01905, 0.014145, 0.003207)) 'kol ucu (SW5 plunger üstü)'
    Rapor-Don 'YanTus2' $Z ([double[]]@(-0.026, 0.014, 0)) -0.2 ([double[]]@(-0.01905, 0.014145, 0.020987)) 'kol ucu (SW6 plunger üstü)'
    Rapor-Don 'Tekerlek' $Z ([double[]]@(-0.00849, 0.014445, -0.017693)) -0.08 ([double[]]@(0.0043, 0.013645, -0.017693)) 'uç altı (plunger hizası x 4.3)'
    # DPI: −Y öteleme
    $t0 = Get-Date
    $r = [MontajDenetci30Bag]::DurOteleK($app, $B['DPI'], '', 0, -1, 0, 0.0015, $d2f, 1e-5, 20)
    Write-Host ("--- DPI: dur ötelemesi {0} mm (hacim alt/üst {1:0.######} / {2:0.######} mm³; {3:0.0} sn)" -f (Mm $r[0]), $r[1], $r[2], ((Get-Date) - $t0).TotalSeconds)
    Write-Host '  temas yeri (s·1.002):'
    Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($app, $B['DPI'], [MontajDenetci30Bag]::Otele(0, -$r[0] * 1.002, 0), ''), $d2f, 0))
    Write-Host '  dur konumunda bütün öteki gövdelerle kesişim:'
    Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($app, $B['DPI'], [MontajDenetci30Bag]::Otele(0, -$r[0], 0), ''), (Digerleri @('DPI')), 1e-6))
    $sonuc['DPI'] = @{ tur = 'otele'; s = $r[0] }
    # Tekerlek: kaldırma (yukarı dur: askı oluğu tepesi) ve takma için +X kaydırma kontrolü
    Write-Host '--- Tekerlek: tasarım konumunda öteki gövdelerle kesişim (bilgi)'
    Write-Host ([MontajDenetci30Bag]::KesisimListesi([MontajDenetci30Bag]::Gecici($app, $B['Tekerlek'], $null, ''), (Digerleri @('Tekerlek')), 1e-6))
    $r = [MontajDenetci30Bag]::DurOteleK($app, $B['Tekerlek'], '', 0, 1, 0, 0.002, (Digerleri @('Tekerlek')), 1e-5, 20)
    Write-Host ("  tekerlek +Y kalkma payı (öteki gövdelere ilk temas): {0} mm" -f (Mm $r[0]))
    $r = [MontajDenetci30Bag]::DurOteleK($app, $B['Tekerlek'], '', 1, 0, 0, 0.004, (Digerleri @('Tekerlek')), 1e-5, 20)
    Write-Host ("  tekerlek +X kayma payı (ilk temas): {0} mm" -f (Mm $r[0]))
    $r = [MontajDenetci30Bag]::DurOteleK($app, $B['Tekerlek'], '', -1, 0, 0, 0.004, (Digerleri @('Tekerlek')), 1e-5, 20)
    Write-Host ("  tekerlek −X kayma payı (ilk temas): {0} mm" -f (Mm $r[0]))
    $sonuc | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath "$dd\dur_konumlari.json" -Encoding UTF8
    [MontajDenetci30Bag]::Temizle()
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
