# Alt Kabuk 4. betik: kaydet-kapat-aç sonrası global değişkenler ve atıflı denklemler (taslak.md: atıflı denklemler en sona, yeniden açılmış belgede).
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-alt-kabuk' 20
$benimBaslik = $null
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Alt Kabuk\yardim.ps1'
    $script:yol = Var-Olan 'Alt Kabuk' 'SLDPRT'; if (-not $script:yol) { throw 'Alt Kabuk dosyası yok' }
    $baslik = [IO.Path]::GetFileName($script:yol)
    if ((Acik-Belgeler) -contains $baslik) {
        Use-Doc $baslik
        if ([Sw]::Call($script:doc, 'GetSaveFlag')) { throw "$baslik kaydedilmemiş değişiklik taşıyor; kapatılmadı" }
        [void][Sw]::Call($app, 'CloseDoc', $baslik); "kapatıldı (kayıtlı): $baslik"
    }
    Ensure-Doc $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    $eqm = [Sw]::Call($doc, 'GetEquationMgr')
    $mevcut = [int][Sw]::Call($eqm, 'GetCount'); "  mevcut denklem: $mevcut"
    if ($mevcut -gt 0) { throw 'denklemler zaten var (ak4 yeniden çalıştırılmaz)' }
    $V0 = [Sw]::Hacim($doc)
    $liste = @(
        '"TabanAltY" = 0.4', '"AyrimY" = 2.4', '"Et" = 2', '"Kayar" = 0.2', '"DudakIc" = 3.4', '"KartAltY" = 5.85', '"PulT" = 0.3',
        '"TabanAltY@Taban Düzlemi" = "TabanAltY"',
        '"TabanKalinlik@Taban Gövdesi" = "AyrimY" - "TabanAltY"',
        '"DisOnR@Dudak Taslağı" = "OnR@Taban Taslağı" - ( "Et" + "Kayar" )',
        '"DisArkaR@Dudak Taslağı" = "ArkaR@Taban Taslağı" - ( "Et" + "Kayar" )',
        '"IcOnR@Dudak Taslağı" = "OnR@Taban Taslağı" - "DudakIc"',
        '"IcArkaR@Dudak Taslağı" = "ArkaR@Taban Taslağı" - "DudakIc"',
        '"DirekBoy@Kart Direkleri" = "KartAltY" - "PulT" - "AyrimY"',
        '"DelikAraX@M2 Havşa Delikleri Konumları" = "DirekAraX@Direk Taslağı"',
        '"DelikAraZ@M2 Havşa Delikleri Konumları" = "DirekAraZ@Direk Taslağı"',
        '"LensAyakZ@Ayak Cepleri Taslağı" = "LensZ@Lens Penceresi Taslağı"',
        '"KabloAltY@Dudak Kablo Boşluğu Taslağı" = "AyrimY"',
        '"KabloBoslukH@Dudak Kablo Boşluğu Taslağı" = "DudakYukseklik@Dudak"'
    )
    foreach ($e in $liste) {
        $i = [Sw]::Call($eqm, 'Add2', -1, $e, $true)
        "  [$i] $e"
        if ($i -lt 0) { throw "denklem reddedildi: $e" }
    }
    [void][Sw]::Call($eqm, 'EvaluateAll'); [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $n = [int][Sw]::Call($eqm, 'GetCount')
    for ($j = 0; $j -lt $n; $j++) {
        $t = [System.__ComObject].InvokeMember('Equation', [Reflection.BindingFlags]::GetProperty, $null, $eqm, @($j))
        $v = [System.__ComObject].InvokeMember('Value', [Reflection.BindingFlags]::GetProperty, $null, $eqm, @($j))
        "  denklem $j : $t  → $v"
    }
    $V1 = [Sw]::Hacim($doc); "  hacim önce $V0, sonra $V1"
    if ([math]::Abs($V1 - $V0) -gt 0.01) { throw 'denklemler geometriyi değiştirdi' }
    $hat = [Yuzey]::HataliUnsurlar($doc); "  hatalı unsurlar: '$hat'"
    Kaydet-Denetle
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benimBaslik -and $benimBaslik.Trim() -ne '' -and $benimBaslik -like '261125-* Alt Kabuk.SLDPRT') {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
