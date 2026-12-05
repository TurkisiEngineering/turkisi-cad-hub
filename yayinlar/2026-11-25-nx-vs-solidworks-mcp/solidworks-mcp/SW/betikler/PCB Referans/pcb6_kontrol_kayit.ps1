# PCB Referans düzeltme (2. çalıştırma): gövde adlarını denetle, Kontrol, kayıt. (1. çalıştırmada 'RP2040' → 'RP2040 Yongası' yapıldı.)
$ErrorActionPreference = 'Stop'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'grupB-pcb6' 3 20
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Grup B Ortak\yardimci.ps1'
    $script:yol = Var-Olan 'PCB Referans' 'SLDPRT'; if (-not $script:yol) { throw 'PCB Referans dosyası yok' }
    Ensure-Doc $script:yol; $doc = $script:doc
    # Göbek Deliği (iki gövdeli kesim) gövdelere kendi adını verdi; eski adlar SW'de saklı kaldığından yazılamadı → yeni adlar (pcb5 tanısı)
    foreach ($b in (GB-Govdeler)) { $ad = [string][Sw]::Get($b, 'Name'); if ($ad -like 'Göbek Deliği*') { throw "adsız gövde kaldı: $ad" } }
    Write-Host "  gövdeler: $(((GB-Govdeler) | ForEach-Object { [Sw]::Get($_, 'Name') }) -join ', ')"
    Write-Host '--- Kontrol Rapor3($doc,$false,$true) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $false, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' }) -join "`n")
    Write-Host '--- Kontrol Rapor3($doc,$true,$true) (ayrı gövdeler beklenen) ---'
    Write-Host (([Kontrol]::Rapor3($doc, $true, $true) -split "`n" | Where-Object { $_ -notmatch ': yok$' } | Select-Object -First 6) -join "`n")
    Kaydet
    $fi = Get-Item -LiteralPath $script:yol; Write-Host "  dosya $([math]::Round($fi.Length/1KB)) KB, gövde $((GB-Govdeler).Count), hacim $([Sw]::Hacim($doc)), kesin kutu $(GB-KutuMetni)"
} catch { "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"; throw } finally { Birak-Kilit }
