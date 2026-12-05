# Bağımsız montaj denetimi: 261125-016 Oyuncu Faresi Montajı (2026-11-26)

Montaj yalnız okundu: tam yolla açıldı, sürükleme ve basılı konum denemelerinden sonra tasarım konumuna geri alındı, **kaydedilmeden** kapatıldı (dosya 548 480 bayt, 03:25:33, değişmedi). Parça dosyaları ve STL/STEP değişmedi.

Betikler (kilitli, UTF-8 BOM): `d1_baglanti.ps1` (bağlantı, rebuild, mate, özellik, kesin kutu, 36 serbestlik denemesi), `d2_girisim.ps1` (girişim A/B/C, sensör ekseni), `d3_basili.ps1` (geçici gövde + Parasolid kesişimiyle dur konumları), `d4_basili_montaj.ps1` (montajda dur konumları, Measure boşlukları, basılı girişim, kapatma), `d5_soltus_yantus.ps1` (sol tuş – yan tuş ek ölçümü). Ortak: `dortak.ps1`; C# `MontajDenetci30.cs` (tip `MontajDenetci30Bag`, tipli interop). Günlükler `d1.log` … `d5.log`, dur açıları `dur_konumlari.json`. STL/STEP denetimi: scratchpad `dosya_denetim.py`, `step_ascii.py` (python -I -X utf8).

## Ölçülen sonuçlar
- 9 bileşen, hepsi proje kökündeki doğru dosyalara bağlı, dosyalar var, model yüklü, bastırma 2, 8 bağımlılık var; ForceRebuild3 True, GetWhatsWrongCount 0, 25 üst düzey unsur hatasız; 18 mate hata 0, varlıklar rapordakiyle aynı.
- Serbestlik: 36 denemenin 34'ü beklendiği gibi; 2 "KALDI" sabit Alt Kabuk'ta: Transform2 sabit bileşeni de taşıyor (API davranışı, montaj kusuru değil; geri alındı).
- Girişim (tasarım): A 0, B 2 (PCB içi, bilerek: 154.838 / 48.657 mm³), C liste null / sayı 8.
- Dur konumları: ana tuş θ −0.022632 rad (nub ortası iniş 0.902), yan tuş −0.119714 rad, orta tık −0.045687 rad, DPI 0.9 mm. Plunger kutusunda en büyük basılma: ana tuş 0.725, yan tuş 0.791, orta tık 0.778, DPI 0.700.
- Tam basılı: Sol Tuş – EC10E gövde 0.864 (≥ 0.5), göbek 2.16; tuş – Üst Kabuk 0.287; yan tuş – Üst Kabuk 0.35; DPI – Üst Kabuk 0.2.
- Sol tuş + yan tuş 1 birlikte tam basılı: girişim 0.0001 mm³ (x −27.407…−27.339, y 23.93…23.989, z −5.793…−5.663). Yalnız sol tuş basılı: 0.164; yalnız yan tuşlar basılı: 0.518; tasarım 0.742.
- Sensör ekseni (x 0, z 10.927): Alt Kabuk penceresi açık, kenarlar x ±9.55, z 0.227 … 21.627 (19.1 × 21.4).
- STL: 7 dosya ikili, üçgen > 0, kutular SW kesin kutusuyla en çok 0.011 farklı. STEP: 2 453 028 bayt, AP214 / AUTOMOTIVE_DESIGN, 9 PRODUCT, 9 NAUO, 26 MSB, 789 ADVANCED_FACE; başlıkta 1, veri bölümünde 68 ASCII dışı bayt.

## Kanıtlanan / çürütülen API davranışları
- `IEntity.GetDistance` (geçici gövde yüzleri arasında): güvenilmez; açıkça ayrık gövdelerde 0 mm ve sınır dışı noktalar verdi (yüzlerden biri sınırsız yüzey gibi). Kullanılmadı.
- `IMeasure.Calculate(object[]{yüz, yüz})` bileşen yüzlerinde montaj bağlamında doğru (5 çiftte nub–plunger 0.200); kesişen yüzlerde 0 vermiyor (o çift atlanıyor): örtüşmeyi Measure ile değil, kesişim ya da girişimle ara.
- `Body2.Copy` + `ApplyTransform` + `Operations2(15901)` geçici gövdelerde çalışıyor; `GetMassProperties(1.0)` hacim veriyor.
- `Face2.GetClosestPointOn` sınırlı yüzü dikkate alıyor.
- Sabit bileşene `Transform2` yazınca bileşen yeni konumda kalıyor; `Rebuild(4)` geri çekmiyor.
- `TreatCoincidenceAsInterference = true` iken önce çağrılan `GetInterferences` null, sonra çağrılan `GetInterferenceCount` 8 döndü (önceki ajanda sıra ters, sonuç da ters).
- Tipli interop için `Add-Type -ReferencedAssemblies` yetmez; önce `[Reflection.Assembly]::LoadFrom(interop dll)`.
- PowerShell değişkenleri büyük/küçük harf duyarsız: döngüdeki `$b`, bileşen sözlüğü `$B`'yi ezdi.
