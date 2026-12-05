# Düzeltme turu 3 / DPI Tuşu (261125-012, tam yolla): S16 devamı, geometri değişmeden: global Strok 0.9, PlungerBosluk 0.2;
# FlansAltY = 13.445 + PlungerBosluk (flanş altı = plunger üstü + boşluk); HalkaYukseklik = FlansAltY − 12.445 − Strok (Strok inişte halka SW4 gövdesine oturur);
# SapBoy = 31.3 − FlansAltY − FlansKalinlik (sap ucu kabuk dışında y 31.3'te kalsın). Önce/sonra hacim ve kutu aynı.
# Testler: Strok 1.0 (halka 0.2), PlungerBosluk 0.3 (flanş 0.1 yukarı, sap ucu yerinde) → geri. Rapor3 → kaydet → yeniden aç.
$ErrorActionPreference = 'Stop'
$dd3 = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Düzeltme 3'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-d3-dpi' 10
$benimBaslik = $null; $benAcdim = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd3\d3ortak.ps1"
    $script:yol = Var-Olan 'DPI Tuşu' 'SLDPRT'; if (-not $script:yol) { throw 'DPI Tuşu dosyası yok' }
    "dosya: $script:yol ($((Get-Item -LiteralPath $script:yol).Length) bayt, $((Get-Item -LiteralPath $script:yol).LastWriteTime))"
    $benAcdim = Belge-Yolla $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    "belge: $benimBaslik (bu betik açtı: $benAcdim)"
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0)
    "  önce: hacim {0:0.####}, kutu {1}; özellikler: {2}" -f $V0, (KutuM $K0), (Ozellik-Oku)
    "  mevcut denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    "  ölçüler:"; Olcu-Dok @('Flanş Düzlemi', 'Flanş', 'Dur Halkası', 'Sap')
    $FA = 'FlansAltY@Flanş Düzlemi'; $HY = 'HalkaYukseklik@Dur Halkası'; $FK = 'FlansKalinlik@Flanş'; $SB = 'SapBoy@Sap'
    $gerekli = [ordered]@{ $FA = 13.645; $HY = 0.3; $FK = 1.0; $SB = 16.655 }
    foreach ($k in $gerekli.Keys) { $v = Deger $k; "  ölçü $k = $v"; if ($null -eq $v -or [math]::Abs($v - $gerekli[$k]) -gt 1e-5) { throw "ölçü beklenenle uyuşmuyor: $k" } }
    if ((Denklem-Indeks 'Strok') -ge 0) { throw 'Strok zaten var (betik yeniden çalıştırılmaz)' }
    Denklem-Yaz 'Strok' '"Strok" = 0.9'
    Denklem-Yaz 'PlungerBosluk' '"PlungerBosluk" = 0.2'
    Denklem-Yaz $FA ('"{0}" = 13.445 + "PlungerBosluk"' -f $FA)
    Denklem-Yaz $HY ('"{0}" = "{1}" - 12.445 - "Strok"' -f $HY, $FA)
    Denklem-Yaz $SB ('"{0}" = 31.3 - "{1}" - "{2}"' -f $SB, $FA, $FK)
    Yeniden
    $V1 = [Sw]::Hacim($doc); $K1 = [Yuzey]::KesinKutu($doc, 0)
    "  denklemlerden sonra: hacim {0:0.####} (fark {1:0.######}); kutu {2}; FlansAltY {3}, HalkaYukseklik {4}, SapBoy {5}; hatalı '{6}'" -f $V1, ($V1 - $V0), (KutuM $K1), (Deger $FA), (Deger $HY), (Deger $SB), (Hatali)
    if ([math]::Abs($V1 - $V0) -gt 1e-4 -or (Hatali) -ne 'yok') { throw 'denklemler geometriyi değiştirdi' }
    for ($j = 0; $j -lt 6; $j++) { if ([math]::Abs($K1[$j] - $K0[$j]) -gt 1e-8) { throw 'kutu değişti' } }
    $halkaA = [math]::PI / 4 * (5.4 * 5.4 - 4.0 * 4.0)
    Denklem-Yaz 'Strok' '"Strok" = 1.0'; Yeniden
    $V2 = [Sw]::Hacim($doc); $K2 = [Yuzey]::KesinKutu($doc, 0)
    "  Strok 1.0: HalkaYukseklik {0} (beklenen 0.2), hacim {1:0.####} (beklenen {2:0.####}), kutu y alt {3:0.####} (beklenen 13.445); hatalı '{4}'" -f (Deger $HY), $V2, ($V1 - 0.1 * $halkaA), ($K2[1] * 1000), (Hatali)
    if ([math]::Abs((Deger $HY) - 0.2) -gt 1e-9 -or [math]::Abs($V2 - ($V1 - 0.1 * $halkaA)) -gt 0.002 -or [math]::Abs($K2[1] * 1000 - 13.445) -gt 1e-6) { throw 'Strok testi kaldı' }
    Denklem-Yaz 'Strok' '"Strok" = 0.9'; Yeniden
    Denklem-Yaz 'PlungerBosluk' '"PlungerBosluk" = 0.3'; Yeniden
    $K3 = [Yuzey]::KesinKutu($doc, 0)
    "  PlungerBosluk 0.3: FlansAltY {0}, HalkaYukseklik {1}, SapBoy {2}, kutu {3}; hatalı '{4}'" -f (Deger $FA), (Deger $HY), (Deger $SB), (KutuM $K3), (Hatali)
    if ([math]::Abs($K3[4] * 1000 - 31.3) -gt 1e-6 -or [math]::Abs($K3[1] * 1000 - 13.345) -gt 1e-6 -or (Hatali) -ne 'yok') { throw 'PlungerBosluk testi kaldı' }
    Denklem-Yaz 'PlungerBosluk' '"PlungerBosluk" = 0.2'; Yeniden
    $V4 = [Sw]::Hacim($doc); "  geri: hacim {0:0.####}" -f $V4; if ([math]::Abs($V4 - $V1) -gt 1e-4) { throw 'geri alınamadı' }
    "  son denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    $rap = [Kontrol]::Rapor3($doc, $false, $true); "KONTROL RAPORU:`n$rap"
    "  özellikler: $(Ozellik-Oku)"
    $s = [Sw]::SaveChecked($doc, $script:yol, $true); "  $s"; if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt: $s" }
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $null = Belge-Yolla $script:yol; $doc = $script:doc
    "  yeniden açılınca: hacim {0:0.####}, HalkaYukseklik {1}, denklem {2}, gövde '{3}', kirli {4}, hatalı '{5}'" -f ([Sw]::Hacim($doc)), (Deger $HY), (Denklemler).Count, ([Sw]::Get((Govdeler)[0], 'Name')), ([Sw]::Call($doc, 'GetSaveFlag')), (Hatali)
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $benimBaslik = $null
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benAcdim -and $benimBaslik -and $benimBaslik.Trim() -ne '' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
