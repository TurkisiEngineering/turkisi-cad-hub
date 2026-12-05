# Düzeltme turu 3 / Yan Tuş (261125-011, tam yolla): (1) durdurucu: en çok basılan plunger kenarında iniş = Strok + KenarEk (0.944) olacak
# kesin rijit dönme denklemi ("DurEgim" = dur açısının tanjantı, sqr ile); (2) Sol Tuş boşluk pahı: ped üst-ön köşesinde, x −29.5'ten içe
# (kabuk içinde; ped dış yüzü ve yeri değişmez) 1.2 (z) × 0.6 (y) üçgen Kes-Ekstrüzyon, Ped Kenar Radyusları'ndan önce (rollback);
# kaydet → kapat → aç → pah taslağı köşe denklemleri → Strok 1.0 testi → geri → Rapor3 → kaydet → yeniden aç denetimi.
$ErrorActionPreference = 'Stop'
$dd3 = 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Düzeltme 3'
. 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
Al-Kilit 'fare-d3-yan-tus' 10
$benimBaslik = $null; $benAcdim = $false
try {
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\ortak.ps1'
    . 'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Yan Tuş\yardim.ps1'
    . "$dd3\d3ortak.ps1"
    $script:yol = Var-Olan 'Yan Tuş' 'SLDPRT'; if (-not $script:yol) { throw 'Yan Tuş dosyası yok' }
    "dosya: $script:yol ($((Get-Item -LiteralPath $script:yol).Length) bayt, $((Get-Item -LiteralPath $script:yol).LastWriteTime))"
    $benAcdim = Belge-Yolla $script:yol; $doc = $script:doc; $benimBaslik = [string][Sw]::Call($doc, 'GetTitle')
    "belge: $benimBaslik (bu betik açtı: $benAcdim); kirli: $([Sw]::Call($doc, 'GetSaveFlag'))"
    $V0 = [Sw]::Hacim($doc); $K0 = [Yuzey]::KesinKutu($doc, 0)
    "  önce: hacim {0:0.####}, kutu {1}; özellikler: {2}" -f $V0, (KutuM $K0), (Ozellik-Oku)
    "  mevcut denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    $G = 'Göbek ve Bağlantı Taslağı'
    $gerekli = [ordered]@{ "PimX@$G" = 26.0; "PimY@$G" = 14.0; 'DurX@Kol Durdurucu Taslağı' = 22.0; 'DurEn@Kol Durdurucu Taslağı' = 1.5; 'DurYukseklik@Kol Durdurucu' = 1.050394
        'KolAltY@Kol Taslağı' = 14.145; 'PedAltY@Ped Taslağı' = 18.25; 'PedBoy@Ped Taslağı' = 5.5; 'PedBasZ@Ped Düzlemi' = 5.793 }
    foreach ($k in $gerekli.Keys) { $v = Deger $k; "  ölçü $k = $v"; if ($null -eq $v -or [math]::Abs($v - $gerekli[$k]) -gt 1e-5) { throw "ölçü beklenenle uyuşmuyor: $k" } }
    if ((Denklem-Indeks 'KenarEk') -ge 0) { throw 'KenarEk zaten var (betik yeniden çalıştırılmaz)' }

    # 1) durdurucu denklemi (kesin rijit dönme; olcu_uret.py ve Düzeltme 3\hesap.py ile aynı bağıntı)
    $Lc = '("PimX@{0}" - 17.78)' -f $G; $E = '("Strok" + "KenarEk")'
    Denklem-Yaz 'KenarEk' '"KenarEk" = 0.044'
    Denklem-Yaz 'DurEgim' ('"DurEgim" = ({0} - ("PimY@{1}" - 13.445 - "PlungerBosluk") * ({0} / {2}) ^ 2 / 2) / {2}' -f $E, $G, $Lc)
    Denklem-Yaz 'DurYukseklik@Kol Durdurucu' ('"DurYukseklik@Kol Durdurucu" = "KolAltY@Kol Taslağı" - "PimY@{0}" - "DurEgim" * ("PimX@{0}" - "DurX@Kol Durdurucu Taslağı" + "DurEn@Kol Durdurucu Taslağı") + ("PimY@{0}" - 12.445) * sqr(1 + "DurEgim" ^ 2)' -f $G)
    Yeniden; Yeniden
    $dur = Deger 'DurYukseklik@Kol Durdurucu'; $beklDur = 1.080106
    $V1 = [Sw]::Hacim($doc); $K1 = [Yuzey]::KesinKutu($doc, 0); $hB = $V0 + 1.5 * 4 * ($dur - 1.050394)
    "  durdurucu: DurYukseklik {0:0.######} (beklenen {1:0.######}); hacim {2:0.####} (beklenen {3:0.####}); kutu {4}; hatalı '{5}'" -f $dur, $beklDur, $V1, $hB, (KutuM $K1), (Hatali)
    if ([math]::Abs($dur - $beklDur) -gt 2e-6 -or [math]::Abs($V1 - $hB) -gt 0.002 -or (Hatali) -ne 'yok') { throw 'durdurucu denklemi beklenmedik sonuç' }
    for ($j = 0; $j -lt 6; $j++) { if ([math]::Abs($K1[$j] - $K0[$j]) -gt 1e-8) { throw 'kutu değişti (durdurucu)' } }
    $altY = 14.145 - $dur
    $yuz = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -$altY / 1000, -0.02125, $altY / 1000, 0.005207, $false); Clear-Sel
    "  durdurucu alt yüzü y {0:0.######}'da: {1}" -f $altY, $yuz; if (-not $yuz) { throw 'durdurucu alt yüzü yok' }

    # 2) Sol Tuş boşluk pahı (Ped Kenar Radyusları'ndan önce)
    $fm = [Sw]::Get($doc, 'FeatureManager')
    [void][Sw]::Call($fm, 'EditRollback', 3, 'Ped Kenar Radyusları R0.8')
    $Vr = [Sw]::Hacim($doc); "  rollback (radyustan önce): hacim {0:0.####}" -f $Vr
    $null = Ofset-Duzlem 'Sağ Düzlem' 29.5 $true 'Pah Kesim Düzlemi' 'PahKesimX' 9 -29.5
    Open-SketchOnPlane 'Pah Kesim Düzlemi'
    $xx = -29.5
    DB $true
    $l1 = Sk-Cizgi @($xx, 23.75, -5.793) @($xx, 23.75, -4.593)
    $l2 = Sk-Cizgi @($xx, 23.75, -5.793) @($xx, 23.15, -5.793)
    $l3 = Sk-Cizgi @($xx, 23.75, -4.593) @($xx, 23.15, -5.793)
    DB $false
    Bagla $l1 $l2; Bagla $l1 $l3; Bagla $l2 $l3
    HV $l1; HV $l2
    $pKose = BasN $l1
    "  köşe noktası: $((Nokta-Model $pKose) -join '; ')"
    $null = Olcu @($pKose, 'ORIGIN') 'h' @($xx, 26, -3) 5.793 'PahKoseZ'
    $null = Olcu @($pKose, 'ORIGIN') 'v' @($xx, 20, -8) 23.75 'PahKoseY'
    $null = Olcu @($l1) 'a' @($xx, 24.6, -5.2) 1.2 'PahZ'
    $null = Olcu @($l2) 'a' @($xx, 23.4, -6.6) 0.6 'PahY'
    "  noktalar (ölçüden sonra): $((Nokta-Model (BasN $l1)) -join '; ') / $((Nokta-Model (SonN $l1)) -join '; ') / $((Nokta-Model (SonN $l2)) -join '; ')"
    $st = Sk-Status; "  pah taslağı durumu: $st"; if ($st -ne 3) { throw "pah taslağı tam tanımlı değil ($st)" }
    Close-Sketch 'Sol Tuş Boşluk Pahı Taslağı'
    $f = [Sw]::Cut($doc, 1, 0.0, $true); Name-Feature $f 'Sol Tuş Boşluk Pahı'
    $V2 = [Sw]::Hacim($doc); $kal = $Vr - $V2
    "  pah: kaldırılan {0:0.####} mm³ (beklenen +X yönünde 0.36 × 3.5 = 1.26); hatalı '{1}'" -f $kal, (Hatali)
    if ([math]::Abs($kal - 1.26) -gt 0.003) {
        "  yön yanlış görünüyor: unsur silinip ters yönle yeniden kesiliyor"
        Clear-Sel; if (-not [Sw]::SelectById($doc, 'Sol Tuş Boşluk Pahı', 'BODYFEATURE', $false)) { throw 'pah unsuru seçilemedi' }
        [void][Sw]::Call([Sw]::Get($doc, 'Extension'), 'DeleteSelection2', 0); Clear-Sel
        if (-not [Sw]::SelectById($doc, 'Sol Tuş Boşluk Pahı Taslağı', 'SKETCH', $false)) { throw 'pah taslağı seçilemedi' }
        $f = [Sw]::Cut($doc, 1, 0.0, $false); Name-Feature $f 'Sol Tuş Boşluk Pahı'
        $V2 = [Sw]::Hacim($doc); $kal = $Vr - $V2
        "  pah (ters): kaldırılan {0:0.####} mm³" -f $kal
        if ([math]::Abs($kal - 1.26) -gt 0.003) { throw 'pah hacmi tutmadı' }
    }
    [void][Sw]::Call($fm, 'EditRollback', 1, '')
    Yeniden
    $V3 = [Sw]::Hacim($doc); $K3 = [Yuzey]::KesinKutu($doc, 0); $hB3 = $V1 - 1.26
    "  sona alındı: hacim {0:0.####} (beklenen {1:0.####}); kutu {2}; gövde {3}; hatalı '{4}'" -f $V3, $hB3, (KutuM $K3), (Govdeler).Count, (Hatali)
    if ([math]::Abs($V3 - $hB3) -gt 0.003 -or (Hatali) -ne 'yok' -or (Govdeler).Count -ne 1) { throw 'son durum tutmadı' }
    for ($j = 0; $j -lt 6; $j++) { if ([math]::Abs($K3[$j] - $K0[$j]) -gt 1e-8) { throw 'kutu değişti (pah)' } }
    $f = [Sw]::Call($doc, 'FeatureByName', 'Sol Tuş Boşluk Pahı'); "  pah unsuru: $(Uyari $f)"
    "  pah unsuru ölçüleri:"; Olcu-Dok @('Sol Tuş Boşluk Pahı', 'Sol Tuş Boşluk Pahı Taslağı', 'Pah Kesim Düzlemi')
    Clear-Sel; [void][Sw]::SelectById($doc, 'Pah Kesim Düzlemi', 'PLANE', $false); [void][Sw]::Call($doc, 'BlankRefGeom'); Clear-Sel
    "ağaç:"; (Agac) | ForEach-Object { "  $_" }
    $s = [Sw]::SaveChecked($doc, $script:yol, $true); "  $s"; if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt: $s" }
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı (atıflı denklemler yeniden açınca eklenecek): $benimBaslik"

    # 3) yeniden aç: pah taslağı köşesini ped'e denklemle bağla
    $null = Belge-Yolla $script:yol; $doc = $script:doc; $benAcdim = $true
    $Va = [Sw]::Hacim($doc); "  yeniden açıldı: hacim {0:0.####}" -f $Va
    Denklem-Yaz 'PahKoseY@Sol Tuş Boşluk Pahı Taslağı' '"PahKoseY@Sol Tuş Boşluk Pahı Taslağı" = "PedAltY@Ped Taslağı" + "PedBoy@Ped Taslağı"'
    Denklem-Yaz 'PahKoseZ@Sol Tuş Boşluk Pahı Taslağı' '"PahKoseZ@Sol Tuş Boşluk Pahı Taslağı" = "PedBasZ@Ped Düzlemi"'
    Yeniden
    $V4 = [Sw]::Hacim($doc); "  köşe denklemleri: hacim {0:0.####} (fark {1:0.######}); hatalı '{2}'" -f $V4, ($V4 - $Va), (Hatali)
    if ([math]::Abs($V4 - $Va) -gt 1e-4 -or (Hatali) -ne 'yok') { throw 'köşe denklemleri geometriyi değiştirdi' }

    # 4) Strok testi
    Denklem-Yaz 'Strok' '"Strok" = 1.0'; Yeniden; Yeniden
    $d2 = Deger 'DurYukseklik@Kol Durdurucu'; $V5 = [Sw]::Hacim($doc); $hB5 = $V4 - 1.5 * 4 * ($dur - 1.015799)
    $nubUc = [Sw]::SelectPlanarFaceAt($doc, 0, -1, 0, -0.013645, -0.01838, 0.013645, 0.005207, $false); Clear-Sel
    "  Strok 1.0: DurYukseklik {0:0.######} (beklenen 1.015799); hacim {1:0.####} (beklenen {2:0.####}); nub ucu y 13.645'te {3}; hatalı '{4}'" -f $d2, $V5, $hB5, $nubUc, (Hatali)
    if ([math]::Abs($d2 - 1.015799) -gt 2e-6 -or [math]::Abs($V5 - $hB5) -gt 0.002 -or -not $nubUc) { throw 'Strok testi kaldı' }
    Denklem-Yaz 'Strok' '"Strok" = 0.9'; Yeniden; Yeniden
    $V6 = [Sw]::Hacim($doc); "  geri (Strok 0.9): DurYukseklik {0:0.######}, hacim {1:0.####}" -f (Deger 'DurYukseklik@Kol Durdurucu'), $V6
    if ([math]::Abs($V6 - $V4) -gt 1e-4) { throw 'Strok geri alınamadı' }
    "  son denklemler:"; (Denklemler) | ForEach-Object { "    $_" }
    $rap = [Kontrol]::Rapor3($doc, $false, $true); "KONTROL RAPORU:`n$rap"
    "  özellikler: $(Ozellik-Oku)"
    $kk = [Yuzey]::KesinKutu($doc, 0); "  kesin kutu: $(KutuM $kk); hacim {0:0.####}" -f ([Sw]::Hacim($doc))
    $s = [Sw]::SaveChecked($doc, $script:yol, $true); "  $s"; if (-not $s.StartsWith('KAYIT TAMAM')) { throw "kayıt: $s" }
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $null = Belge-Yolla $script:yol; $doc = $script:doc
    "  yeniden açılınca: hacim {0:0.####}, DurYukseklik {1:0.######}, PahKoseY {2}, denklem {3}, gövde '{4}', kirli {5}, hatalı '{6}'" -f ([Sw]::Hacim($doc)), (Deger 'DurYukseklik@Kol Durdurucu'), (Deger 'PahKoseY@Sol Tuş Boşluk Pahı Taslağı'), (Denklemler).Count, ([Sw]::Get((Govdeler)[0], 'Name')), ([Sw]::Call($doc, 'GetSaveFlag')), (Hatali)
    [void][Sw]::Call($app, 'CloseDoc', $benimBaslik); "kapatıldı: $benimBaslik"
    $benimBaslik = $null
} catch {
    "HATA: $_ @ satır $($_.InvocationInfo.ScriptLineNumber)"
    if ($benAcdim -and $benimBaslik -and $benimBaslik.Trim() -ne '' -and $script:yol -and $script:yol.EndsWith($benimBaslik)) {
        try { [void][Sw]::Call($script:app, 'CloseDoc', $benimBaslik); "kaydedilmeden kapatıldı: $benimBaslik" } catch { }
    }
    throw
} finally { Birak-Kilit }
