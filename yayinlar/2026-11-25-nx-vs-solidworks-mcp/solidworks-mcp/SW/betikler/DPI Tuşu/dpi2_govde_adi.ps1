# Lider S16: tek gövdeli parçada gövde adı = parça adı. Aç (tam yolla eşle) → gövde adını yaz → hacim/kutu aynı mı →
# Kontrol.Rapor3 → kaydet + denetle → kapat → yeniden aç → ad kalıcı mı → kapat. Kullanım: -Ad 'Tekerlek' (ya da 'DPI Tuşu').
param([Parameter(Mandatory = $true)][string]$Ad)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-govde-adi' 20
$benimBaslik = $null; $benAcdim = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    $script:yol = Var-Olan $Ad 'SLDPRT'; if (-not $script:yol) { throw "$Ad dosyası yok" }
    "dosya: $script:yol"

    # Tam yolla eşle: aynı başlıklı ama başka yoldaki belge açıksa dur (başka projenin belgesine dokunma).
    function Belge-Yolla([string]$yol) {
        $baslik = [IO.Path]::GetFileName($yol); $acik = $false
        $d = [Sw]::Call($script:app, 'GetFirstDocument')
        while ($d) {
            $t = [string][Sw]::Call($d, 'GetTitle'); $p = [string][Sw]::Call($d, 'GetPathName')
            if ($t -ieq $baslik -or $t -ieq [IO.Path]::GetFileNameWithoutExtension($yol)) {
                if ($p -ine $yol) { throw "aynı başlıklı başka belge açık ($p); dokunulmadı" }
                $acik = $true
            }
            $d = [Sw]::Call($d, 'GetNext')
        }
        Ensure-Doc $yol
        $p2 = [string][Sw]::Call($script:doc, 'GetPathName'); if ($p2 -ine $yol) { throw "yanlış belge: $p2" }
        return (-not $acik)
    }
    function Govdeler { $g = [Sw]::Call($script:doc, 'GetBodies2', 0, $true); if ($null -eq $g) { return , @() }; return , @($g) }
    function KutuM($k) { return ('X {0:0.###} … {1:0.###}, Y {2:0.###} … {3:0.###}, Z {4:0.###} … {5:0.###}' -f ($k[0]*1000), ($k[3]*1000), ($k[1]*1000), ($k[4]*1000), ($k[2]*1000), ($k[5]*1000)) }
    function Kaydet-Denetle {
        Kaydet
        $gn = (Govdeler).Count; $boy = (Get-Item -LiteralPath $script:yol).Length
        "  kayıt denetimi: dosya $boy bayt, katı gövde $gn"
        if ($boy -le 0 -or $gn -le 0) { throw "kayıt içeriği boş (boyut $boy, gövde $gn)" }
    }

    $benAcdim = Belge-Yolla $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    "belge: $benimBaslik (bu betik açtı: $benAcdim); kirli: $([Sw]::Call($doc, 'GetSaveFlag'))"
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0)
    $g = Govdeler; if ($g.Count -ne 1) { throw "katı gövde sayısı $($g.Count) (1 beklenir)" }
    $eski = [string][Sw]::Get($g[0], 'Name')
    "  önce: gövde '$eski', hacim {0:0.###}, kutu {1}" -f $V0, (KutuM $K0)
    if ($eski -ne $Ad) {
        $okunan = [Yuzey]::GovdeAdi($g[0], $Ad); "  gövde adı yazıldı, geri okunan: '$okunan'"
        if ($okunan -ne $Ad) { throw "gövde adı yazılamadı (okunan '$okunan')" }
        [void][Sw]::Call($doc, 'SetSaveFlag')
    } else { '  gövde adı zaten doğru' }
    [void][Sw]::Call($doc, 'ForceRebuild3', $false)
    $V1 = [Sw]::Hacim($doc); $K1 = [Yuzey]::KesinKutu($doc, 0)
    for ($i = 0; $i -lt 6; $i++) { if ([math]::Abs($K1[$i] - $K0[$i]) -gt 1e-8) { throw 'kutu değişti' } }
    if ([math]::Abs($V1 - $V0) -gt 0.001) { throw 'hacim değişti' }
    "  sonra: gövde '$([Sw]::Get((Govdeler)[0], 'Name'))', hacim {0:0.###}, kutu {1}" -f $V1, (KutuM $K1)

    $rap = [Kontrol]::Rapor3($doc, $false, $true)
    "KONTROL RAPORU:`n$rap"
    Kaydet-Denetle
    if ($benAcdim) { [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik" }

    # Kalıcılık: yeniden aç, adı oku
    $ben2 = Belge-Yolla $script:yol; $doc = $script:doc
    $g2 = Govdeler; $ad2 = [string][Sw]::Get($g2[0], 'Name')
    "  yeniden açılınca: gövde sayısı $($g2.Count), ad '$ad2', hacim {0:0.###}, kirli {1}" -f ([Sw]::Hacim($doc)), ([Sw]::Call($doc, 'GetSaveFlag'))
    if ($ad2 -ne $Ad) { throw "gövde adı kalıcı değil ('$ad2')" }
    if ($ben2) { [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik" }
    $benimBaslik = $null
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benAcdim -and $benimBaslik -and $benimBaslik.Trim() -ne '' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
