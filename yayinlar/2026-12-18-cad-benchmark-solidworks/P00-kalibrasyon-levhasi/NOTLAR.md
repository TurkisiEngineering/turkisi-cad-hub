# 261217-014 Kalibrasyon Levhası (P00)

## Güncel durum

- Dosyalar: `261217-014 Kalibrasyon Levhası.SLDPRT`, `261217-014 Kalibrasyon Levhası.STEP` (model çerçevesi, AP203, 1 katı, 16 yüz).
- Şartname (`spec.md`) kabul değerlerinin hepsi tuttu (aşağıda "Kontrol değerleri").
- `Kontrol.Rapor3`: 1 sorun, "Malzeme: ATANMAMIŞ". Bu beklenen durum: şartnamede malzeme yok, proje kararıyla SolidWorks malzemesi atanmadı, `HM Malzeme` boş.
- Teknik resim yok (istenmedi).

## Unsur ağacı

| # | Unsur | Ne yapar |
|---|---|---|
| 1 | `Levha Taslağı` | Ön Düzlem (normali +Z); merkez dikdörtgen: 4 kenar, 2 yardımcı köşegen, merkez noktası orijinde. Tam tanımlı |
| 2 | `Levha Gövdesi` | Kör ekstrüzyon, +Z yönünde 10 (Z = 0…10) |
| 3 | `Ø6 Köşe Delikleri` | Delik Sihirbazı, ISO matkap (tip 143), Ø6, tümünden; havşa ve pah yok. Alt taslaklar `Ø6 Köşe Delikleri Konumları` / `Ø6 Köşe Delikleri Profili` |
| 4 | `Orta Cep Taslağı` → `Orta Cep Ø20` | Üst yüzde (Z = 10) daire, merkezi orijin izdüşümünde; Kes-Ekstrüzyon, kör 4, düz taban (Z = 6) |
| 5 | `Köşe Radyusları R3` | 4 düşey köşe kenarı, tek unsur |

## Ölçü tablosu

| Ad | Değer | Yer | Neyi değiştirir |
|---|---|---|---|
| `Uzunluk` | 100 | Levha Taslağı | Levha boyu (X), orijine simetrik |
| `Genislik` | 60 | Levha Taslağı | Levha eni (Y), orijine simetrik |
| `Kalinlik` | 10 | Levha Gövdesi | Levha kalınlığı (Z = 0'dan yukarı) |
| `DelikAraligiX` | 84 | Ø6 Köşe Delikleri Konumları | Delik eksenleri arası X aralığı, orijine simetrik |
| `DelikAraligiY` | 44 | Ø6 Köşe Delikleri Konumları | Delik eksenleri arası Y aralığı, orijine simetrik |
| `CepCap` | 20 | Orta Cep Taslağı | Cep çapı |
| `CepDerinlik` | 4 | Orta Cep Ø20 | Cep derinliği (üst yüzden) |
| `KoseR` | 3 | Köşe Radyusları R3 | Düşey köşe radyusu |

Delik çapı (Ø6) Delik Sihirbazı verisidir. Delik noktaları, konum taslağındaki yardımcı merkez dikdörtgenin (tek yardımcı köşegen, orta noktası orijinde) köşelerine çakışıktır.

## Tasarım amacı

- Levha her zaman orijine ortalı; alt yüz Z = 0'da kalır.
- Delik deseni levha merkezine göre simetrik; levha ölçüsünden bağımsız, yalnız `DelikAraligiX/Y` ile değişir.
- Cep her zaman levha merkezinde.
- Sınama (sonra eski değerlere dönüldü): `Uzunluk` 120 → kutu X ±60, delikler ±42'de, cep ortada, hacim 69535,133 (beklenen); `DelikAraligiX` 70 → delikler ±35'e geçti, hacim değişmedi; geri dönüşte hacim 57535,133, delikler ±42.

## Kontrol değerleri

| Ölçü | Şartname | Model | Fark |
|---|---|---|---|
| Hacim mm³ | 57535,133 | 57535,133 | 0 |
| Alan mm² | 15912,159 | 15912,159 | 0 |
| Ağırlık merkezi | (0; 0; 4,9345) | (0,0000; 0,0000; 4,9345) | 0 |
| Kutu | X ±50, Y ±30, Z 0…10 | X −50…50, Y −30…30, Z 0…10 (kesin kutu da aynı) | 0 |
| Yüz sayısı | 16 | 16 (STEP'te de 16) | 0 |

Unsur unsur elle hesap (mm³): gövde 60000 → delikler 58869,027 → cep 57612,390 → radyus 57535,133; her unsurdan sonra ölçüldü, fark ≤ 0,003.

## Özellikler

- Dosya düzeyi: `Kod` = `261217-014`, `Adet` = 1, `Revizyon` = 0, `Boyut` = `100x60x10`, `HM Malzeme` = boş.
- Konfigürasyon düzeyi: `Tanım` = "Kalibrasyon levhası 100x60x10, 4xØ6, Ø20 cep" (skill standardı: `Tanım` konfigürasyonda).
- SolidWorks malzemesi atanmadı; Rapor3'teki kütle (0,058 kg) yoğunluk 1000 kg/m³ ile hesaplanmıştır, gerçek değil.

## Kuraldan sapmalar ve bilinen sınırlamalar

- **Unsur sırası:** şartname "bu sırayla kur" diyor (F1 blok, F2 radyus, F3 delik, F4 cep). Skill kuralı "radyus ve pah sonda" uygulandı: F1 → F3 → F4 → F2. Geometri aynı.
- Gövde adı şartnamede "P01 Plate"; katı gövde SolidWorks'ün varsayılan adıyla kaldı (kabul ölçütü değil).
- `Boyut` bitmiş ölçüdür; ham malzeme (sipariş) ölçüsü şartnamede yok.
