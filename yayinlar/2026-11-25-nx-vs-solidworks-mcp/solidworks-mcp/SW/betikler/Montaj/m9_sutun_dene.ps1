# Montaj 9 ön deneme: (1) ICreateBodyFromBox2 ile geçici sütun gövdesi, (2) GetProjectedPointOn ışını; Sağ Tuş tasarım konumunda
# SW2 plunger ortası üstünde alt yüz yüksekliği (beklenen 13.645 = plunger tepe 13.445 + PlungerBosluk 0.2). Montaja dokunmaz.
$ErrorActionPreference = 'Stop'
$bd = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj'
Start-Transcript -Path "$bd\m9_sutun_dene.log" -Force | Out-Null
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-montaj-m9-sutun' 2
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$bd\mortak.ps1"
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Denetim Montaj\dortak.ps1'
    if (-not ('FareKose30' -as [type])) { Add-Type -Path "$bd\FareKose30.cs" -ReferencedAssemblies 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\api\redist\SolidWorks.Interop.sldworks.dll' }
    $asm = Belge-Yol (Var-Olan 'Oyuncu Faresi Montajı' 'SLDASM'); if (-not $asm) { throw 'montaj açık değil' }
    $B = Bilesen-Sozluk $asm
    $g = [MontajDenetci30Bag]::Gecici($app, $B['SagTus'], $null, '')
    $col = [FareKose30]::Sutun($app, 0.01905, 0.0115, -0.022063, 0.00001, 0.004)
    Write-Host "sütun: $($null -ne $col) not '$([FareKose30]::Not)'"
    if ($col) { $k = [double[]][Sw]::Call($col, 'GetBodyBox'); Write-Host ('  kutu x {0:0.####}…{1:0.####} y {2:0.####}…{3:0.####} z {4:0.####}…{5:0.####} mm' -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000))
        $kk = [MontajDenetci30Bag]::Kesisim($g[0], $col); Write-Host ("  kesişim {0:G4} mm³, alt y {1:0.####} ({2})" -f $kk[0], $kk[2], [MontajDenetci30Bag]::KesisimNot) }
    $y = [FareKose30]::IsinAltY($app, $g, 0.01905, 0.0115, -0.022063); Write-Host ("ışın alt y: {0:0.####} mm" -f ($y * 1000))
    $y = [FareKose30]::IsinAltY($app, $g, 0.0176, 0.0115, -0.022663); Write-Host ("ışın alt y (köşe 17.6; −22.663): {0:0.####} mm" -f ($y * 1000))
    [MontajDenetci30Bag]::Temizle()
} catch { Write-Host "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit; Stop-Transcript | Out-Null }
