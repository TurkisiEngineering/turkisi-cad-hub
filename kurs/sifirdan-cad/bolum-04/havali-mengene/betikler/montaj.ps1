$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'mengene-p08' 20
try {
    . "$PSScriptRoot\ortak.ps1"
    foreach ($t in (Acik-Belgeler)) { Write-Host "açık: $t" }
    $asmYol = "$klasor\261217-012 Havalı Mengene Montajı.SLDASM"
    if (Test-Path -LiteralPath $asmYol) { throw "montaj zaten var" }
    $c = @(0, 0.960846, -0.277081); $w = @(0, 0.277081, 0.960846)
    $liste = @(
        @('261217-001 Taban Braketi', @(1,0,0), @(0,1,0), @(0,0,1), @(0,0,0)),
        @('261217-002 Kol Yükseltici', @(1,0,0), @(0,1,0), @(0,0,1), @(0,0,0)),
        @('261217-003 Bağlama Kolu', @(1,0,0), @(0,1,0), @(0,0,1), @(0,0,0)),
        @('261217-004 Bağlantı Lamı', @(1,0,0), @(0,1,0), @(0,0,1), @(0,0,0)),
        @('261217-005 Yan Bağlantılar', @(1,0,0), @(0,1,0), @(0,0,1), @(0,0,0)),
        @('261217-006 Piston Mili', @(1,0,0), $c, $w, @(0,3.432,-0.37)),
        @('261217-007 Hava Silindiri', @(1,0,0), $c, $w, @(0,2.44,-3.81)),
        @('261217-008 Baskı Vidası 3-8-16x2,75', @(1,0,0), @(0,0,-1), @(0,1,0), @(0,1.2255,3.21)),
        @('261217-009 Eyer Pul', @(1,0,0), @(0,1,0), @(0,0,1), @(0,2.5755,3.21)),
        @('261217-009 Eyer Pul', @(1,0,0), @(0,-1,0), @(0,0,-1), @(0,1.7885,3.21)),
        @('261217-010 Altıgen Somun 3-8-16', @(1,0,0), @(0,0,-1), @(0,1,0), @(0,2.6685,3.21)),
        @('261217-010 Altıgen Somun 3-8-16', @(1,0,0), @(0,0,-1), @(0,1,0), @(0,1.4755,3.21)),
        @('261217-011 Port Tapası', @(1,0,0), @(0,-0.277081,-0.960846), @(0,0.960846,-0.277081), @(0,3.464256,-4.02346))
    )
    $yollar = @(); $xf = New-Object System.Collections.Generic.List[double]
    foreach ($e in $liste) {
        $yol = "$klasor\$($e[0]).SLDPRT"; $yollar += $yol

        $d = [Sw]::Call($app, 'OpenDoc', $yol, 1); if (-not $d) { throw "açılamadı: $yol" }
        foreach ($v in $e[1] + $e[2] + $e[3]) { $xf.Add([double]$v) }
        foreach ($v in $e[4]) { $xf.Add([double]$v * 0.0254) }
        foreach ($v in @(1, 0, 0, 0)) { $xf.Add([double]$v) }
    }
    $asm = [Sw]::Call($app, 'NewDocument', $sablonAsm, 0, 0, 0)
    $baslik = [Sw]::Call($asm, 'GetTitle'); Write-Host "montaj belgesi: $baslik"
    $comps = $mb.AddComps($asm, [string[]]$yollar, [double[]]$xf.ToArray())
    Write-Host "eklenen bileşen: $($comps.Count)"
    Write-Host ($mb.FixAll($asm, $comps))
    [Sw]::Call($asm, 'ForceRebuild3', $false) | Out-Null
    Write-Host "BİLEŞEN|gövde|V|A|CoMx|CoMy|CoMz|Xmin|Xmax|Ymin|Ymax|Zmin|Zmax"
    Write-Host ($mb.CompReport($asm))
    Write-Host "girişimler:"; Write-Host ($mb.Interference($asm))
    Ozellik $asm 'Kod' '261217-012'
    Ozellik $asm 'Revizyon' '0'
    Ozellik $asm 'Tanım' 'Havalı mafsallı mengene 600 lb, sıkılı konum (P08 şartnamesi)'
    Ozellik $asm 'Adet' '1'
    Kaydet-Parca $asm $asmYol
} finally { Birak-Kilit }
