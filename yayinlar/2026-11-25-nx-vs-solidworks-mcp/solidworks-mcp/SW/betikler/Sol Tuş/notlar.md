# 261125-015 Sol Tuş: parça notu (2026-11-26)

**Durum: TAMAM.** Dosya: `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\261125-015 Sol Tuş.SLDPRT` (Adet 1).
Yöntem (şartname §4): sol tuş sağ tuşun Sağ Düzlem aynasıdır; **ayrı parça, aynı ağaçla** çizildi (parça aynası / Insert Mirror kullanılmadı). Her x işaret değiştirir.

Betikler Sağ Tuş klasöründeki ortak betiklerdir, `-Taraf Sol` ile çalıştırıldı:

```
powershell -NoProfile -ExecutionPolicy Bypass -File "..\Sağ Tuş\tus1_govde.ps1" -Taraf Sol   # → sol_tus1.log
powershell -NoProfile -ExecutionPolicy Bypass -File "..\Sağ Tuş\tus2_kesim.ps1" -Taraf Sol   # → sol_tus2.log
powershell -NoProfile -ExecutionPolicy Bypass -File "..\Sağ Tuş\tus3_teslim.ps1" -Taraf Sol  # → sol_tus3.log
```

Unsur ağacı, ölçü adları, denklemler (39), tasarım amacı ve kuraldan sapmalar Sağ Tuş ile birebir aynıdır: `..\Sağ Tuş\notlar.md`. Sol tarafa özgü farklar:

| Konu | Sol Tuş |
|---|---|
| Menteşe kulağı düzlemleri | Sağ Düzlem ofset 11.3 / 17.2 **ters** (x −11.3 / −17.2); ekstrüzyon `ExtrudeEx(ters = true)` → −X (kulak yüzleri x −13.3 … −11.3 ve −19.2 … −17.2, denetlendi) |
| Nub / durdurucu / delik | (−19.05; −22.063), (−19.05; −17.5); delik iç kulağın x −11.3 yüzünden −X'e, kör 7.9 (→ x −19.2) |
| Tuş çizgisi | kontur sol köşe yayı (Yay3) ve sol yan doğruyla (Çizgi2) eş merkezli / paralel; iç kenar x −7.95 |
| Dil / bağ | x −19 … −13 |

## Kontrol değerleri

Hacim adımları: T0 22 506.787 · Nub +33.131 · Strok Durdurucu +57.798 · Kulak İç +44.311 · Dış +44.244 · Delik −12.567 · Tuş Çizgisi Kesimi → 2 232.162 · Bağ +11.368 · Dil +6.749 (beklenenler Sağ Tuş ile aynı; sağ tuştan farklar ≤ 0.016 mm³).

- **Son hacim 2 250.279 mm³** (sağ: 2 250.294); kesin kutu **x −28.084 … −7.95, y 13.276 … 38.547, z −44.453 … 20 (20.134 × 25.271 × 64.453)**; tek gövde ('Sol Tuş', S16); 55 yüz.
- Testler (tus3): Strok 1.0 → DurY 13.368545, hacim −0.6528 ✓; PlungerBosluk 0.3 → NubY 13.745, −0.4909 ✓; OnR 82 → TusOnR 78.65, DilUcR 79.55, tek gövde, hatasız ✓; hepsi geri alındı.
- Kütle 3.195 g (vekil PET). Özellikler (dosya): HM Malzeme = PLA, Adet = 1, Boyut = 20,1x25,3x64,5, Revizyon = 0; konfigürasyon Tanım = "Fare sol ana tuşu (sağ tuşun Sağ Düzlem aynası; menteşe kulakları, nub, strok durdurucu, üst dur dili), 3B baskı".
- Ofset düzlemleri gizli (6). KAYIT TAMAM, 413 949 bayt, katı gövde 1.

`[Kontrol]::Rapor3($doc, $false, $true)` (tus3):

```
KONTROL: sorun bulunmadı
Rebuild hatası olan unsurlar: yok
Varsayılan adlı unsur/taslak (anlamlı ad ver): yok
Tam tanımlı olmayan taslaklar: yok
Adsız ölçüler (D1 gibi): yok
Delik verisi (unsurlar.md, Delik Sihirbazı): yok
Katı gövde sayısı: 1
Hacim: 2250,279 mm³   Kütle: 0,003 kg
Kesin dış ölçüler: 20,134 x 25,271 x 64,453 mm  (min -28,08,13,28,-44,45; Body2.GetExtremePoint)
Malzeme: solidworks materials|PET|247
Özellikler (dosya): Boyut = 20,1x25,3x64,5; Adet = 1; HM Malzeme = PLA
Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2): yok
Boyut (cam/plastik, dosya): '20,1x25,3x64,5' = kesin dış kutu 20,13 x 25,27 x 64,45 mm (en büyük fark 0,05 mm)
```

Ekran görüntüleri (scratchpad): `sol_tus_izometrik.png`, `sol_tus_alt.png`.

## Revizyon notu (2026-11-26, düzeltme turu 3)

Görev B madde 4 (lider); yöntem ve gerekçe Sağ Tuş revizyon notuyla aynı (`..\Sağ Tuş\notlar.md`). **Revizyon özelliği 0 kaldı.**

- Betik `..\Sağ Tuş\tus4_duzeltme3.ps1 -Taraf Sol`, günlük `sol_tus4.log`.
- Menteşe Deliği Ø2.0: Delik Sihirbazı boyutu `Ø2` (tablo dışı) → **`Ø2.0`** (`ChangeStandard(8, 143, 'Ø2.0')` + `ModifyDefinition`, ikisi de True); Ø2 kör 7.9, uç 118°, tip 22 değişmedi.
- Kontrol: hacim **2 250.279** (fark 0), kesin kutu **x −28.084 … −7.95, y 13.276 … 38.547, z −44.453 … 20** (değişmedi, `Boyut` aynı); hatalı/uyarılı unsur yok; `Rapor3`: **KONTROL: sorun bulunmadı**; KAYIT TAMAM; diskten yeniden açılınca `FastenerSize` `Ø2.0` (`..\ust_kabuk\uk8_dogrula.log`).
- Menteşe pimi şartnamede 11.5 (kabuk deliği kör 11.6); tuş deliğiyle tutarlı (Sağ Tuş notu).
