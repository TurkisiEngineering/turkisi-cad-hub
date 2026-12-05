# Düzeltme turu 3 / Tekerlek 2. betik: tek5'in TekerEn testinde Denklem-Yaz yanlışlıkla eklediği '"TekerEn@Tekerlek Taslağı" = 7' denklemini siler
# (sürücü ölçü denklemle kilitlenmesin); TekerEn testinde saplama uç pahı hata verdi (D yüzü taslağı mutlak x'teydi) → D yüzünü zincire bağlar:
# DYuzuX = TekerSolX + OmuzBoy (göbek omzu sol ucu), DYuzuY = EksenY + 1.3 (düz yüz eksenden 1.3 = D 3.0 − Ø3.4/2). Geometri değişmez.
# TekerEn 8 testi (ölçü doğrudan) → geri → Rapor3 → kaydet → yeniden aç.
$ErrorActionPreference = 'Stop'
$dd3 = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Düzeltme 3'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-d3-tekerlek-2' 10
$benimBaslik = $null; $benAcdim = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . "$dd3\d3ortak.ps1"
    $script:yol = Var-Olan 'Tekerlek' 'SLDPRT'; if (-not $script:yol) { throw 'Tekerlek dosyası yok' }
    $benAcdim = Belge-Yolla $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    "belge: $benimBaslik (bu betik açtı: $benAcdim)"
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0); "  önce: hacim {0:0.####}, kutu {1}" -f $V0, (KutuM $K0)
    $T = 'Tekerlek Taslağı'
    "  D yüzü ölçüleri:"; Olcu-Dok @('Saplama D Yüzü Taslağı', 'Saplama D Yüzü')
    $i = Denklem-Indeks "TekerEn@$T"
    if ($i -ge 0) { $em = [Sw]::Call($doc, 'GetEquationMgr'); $r = [Sw]::Call($em, 'Delete', $i); "  silindi [$i] TekerEn denklemi (Delete → $r)"; Yeniden }
    if ((Denklem-Indeks "TekerEn@$T") -ge 0) { throw 'TekerEn denklemi silinemedi' }
    $V1 = [Sw]::Hacim($doc); "  TekerEn {0}, hacim {1:0.####}" -f (Deger "TekerEn@$T"), $V1; if ([math]::Abs($V1 - $V0) -gt 1e-4) { throw 'silme geometriyi değiştirdi' }
    $DX = 'DYuzuX@Saplama D Yüzü Taslağı'; $DY = 'DYuzuY@Saplama D Yüzü Taslağı'
    if ([math]::Abs((Deger $DX) - 7.14) -gt 1e-6 -or [math]::Abs((Deger $DY) - 15.745) -gt 1e-6) { throw 'D yüzü ölçü adları/değerleri beklenenle uyuşmuyor' }
    Denklem-Yaz $DX ('"{0}" = "TekerSolX@{1}" + "OmuzBoy@{1}"' -f $DX, $T)
    Denklem-Yaz $DY ('"{0}" = "EksenY@{1}" + 1.3' -f $DY, $T)
    Yeniden
    $V2 = [Sw]::Hacim($doc); $K2 = [Yuzey]::KesinKutu($doc, 0)
    "  D yüzü bağları: hacim {0:0.####} (fark {1:0.######}); kutu {2}; hatalı '{3}'" -f $V2, ($V2 - $V0), (KutuM $K2), (Hatali)
    if ([math]::Abs($V2 - $V0) -gt 1e-4 -or (Hatali) -ne 'yok') { throw 'D yüzü bağları geometriyi değiştirdi' }
    $p = [Sw]::Call($doc, 'Parameter', "TekerEn@$T")
    [void][Sw]::Call($p, 'SetSystemValue3', 0.008, 1, $null); Yeniden
    $k = [Yuzey]::KesinKutu($doc, 0)
    "  TekerEn 8: TekerSolX {0}, DYuzuX {1}, kutu {2}, DurBilezikCap {3:0.######}; hatalı '{4}'" -f (Deger "TekerSolX@$T"), (Deger $DX), (KutuM $k), (Deger "DurBilezikCap@$T"), (Hatali)
    $ok = ([math]::Abs($k[0] * 1000 + 10.09) -lt 1e-6 -and [math]::Abs($k[3] * 1000 - 14.0) -lt 1e-6 -and (Hatali) -eq 'yok')
    [void][Sw]::Call($p, 'SetSystemValue3', 0.007, 1, $null); Yeniden
    $V3 = [Sw]::Hacim($doc); "  geri (TekerEn 7): hacim {0:0.####}" -f $V3
    if (-not $ok) { throw 'TekerEn simetri testi kaldı' }
    if ([math]::Abs($V3 - $V0) -gt 1e-4) { throw 'TekerEn geri alınamadı' }
    "  son denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    $rap = [Kontrol]::Rapor3($doc, $false, $true); "KONTROL RAPORU:`n$rap"
    "  özellikler: $(Ozellik-Oku)"
    $s = [Sw]::SaveChecked($doc, $script:yol, $true); "  $s"; if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt: $s" }
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $null = Belge-Yolla $script:yol; $doc = $script:doc
    "  yeniden açılınca: hacim {0:0.####}, DurBilezikCap {1:0.######}, denklem {2}, kirli {3}, hatalı '{4}'" -f ([Sw]::Hacim($doc)), (Deger "DurBilezikCap@$T"), (Denklemler).Count, ([Sw]::Call($doc, 'GetSaveFlag')), (Hatali)
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $benimBaslik = $null
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benAcdim -and $benimBaslik -and $benimBaslik.Trim() -ne '' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
