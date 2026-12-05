# Yan Tuş 3. betik: Boyut özelliğini yukarı yuvarlamayla düzeltir (yt2'de [math]::Round 11.75'i 11.7 yaptı; kesin kutu 15.26 x 11.75 x 14) → kaydet → kapat.
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-yan-tus' 20
$benimBaslik = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Yan Tuş\yardim.ps1'
    $script:yol = Var-Olan 'Yan Tuş' 'SLDPRT'; if (-not $script:yol) { throw 'Yan Tuş dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    $k = [Yuzey]::KesinKutu($doc, 0)
    $fmt = { param([double]$v) $r = [math]::Round($v + 1e-9, 1, [MidpointRounding]::AwayFromZero); if ([math]::Abs($r - [math]::Round($r)) -lt 1e-9) { '{0:0}' -f $r } else { ($r.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture)).Replace('.', ',') } }
    $boyut = '{0}x{1}x{2}' -f (& $fmt (($k[3] - $k[0]) * 1000)), (& $fmt (($k[4] - $k[1]) * 1000)), (& $fmt (($k[5] - $k[2]) * 1000))
    "  Boyut: $boyut (kesin kutu $([Yuzey]::KutuMetni($k)))"
    "  yazıldı: $([Sw]::SetProp((DosyaCpm), 'Boyut', $boyut))"
    "  BoyutDenetim: $([Kontrol]::BoyutDenetim($doc, $true))"
    Kaydet-Denetle
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
