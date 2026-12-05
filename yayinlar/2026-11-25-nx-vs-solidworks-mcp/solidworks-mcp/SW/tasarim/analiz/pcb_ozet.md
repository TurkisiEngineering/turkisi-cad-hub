# mouse_pcb.step: PCB geometri özeti

- **Kaynak:** `00 Girdi/mouse_pcb.step` (KiCad 9 / OCC 7.9, AP214). SHA-256 `da66ded6…f439` doğrulandı.
- **Yöntem:** Kendi STEP metin ayrıştırıcım kullanıldı (`03 Betikler/analiz/step_ayristir.py`, `pcb_analiz.py`), OCC kullanılmadı. Montaj yapısı NAUO → CDSR → ITEM_DEFINED_TRANSFORMATION (AXIS2_PLACEMENT_3D) zinciriyle okundu. Kutular, B-rep kenarlarından hesaplandı: köşe noktaları, örneklenmiş daire yayları ve B-spline kontrol noktaları.
- **Montaj:** 53 örnek var: 1 kart ve 52 bileşen. Tüm bileşenler **üst yüzde** (yerleşim Z ekseni +Z). **Alt yüzde hiç bileşen yok.**
- **Birim ve eksen:** Birim mm. Koordinatlar KiCad global sistemindedir: +X sağa, +Y KiCad ekranının üstüne, +Z kart normaline bakar. Kartın alt yüzü z = 0.
- **Ayrıntılar:** Tüm sayılar `pcb_geometri.json` dosyasında, görsel `pcb_ustten.svg` dosyasında.

## 1. Kart, koordinat sistemi ve kontur

| Özellik | Değer |
|---|---|
| Global kutu | X 14.478 … 64.262, Y −76.454 … −14.732 |
| Boyut | **49.784 × 61.722 mm** |
| Kalınlık | STEP'teki kart gövdesi **1.51 mm** (z 0 … 1.51). Bileşenler **z = 1.595**'e oturtulmuş: aradaki 0.085 mm bakır ve maske payı. Nominal kalınlık 1.6 mm. |
| Kart merkezi (global) | (39.370, −45.593) |
| **Önerilen "kart" koordinatı** | Orijin kart merkezinde, alt yüzde: global (39.370, −45.593, 0). Eksenler global ile aynı (dönme yok). Dönüşüm: `kart = global − (39.370, −45.593, 0)`. +Y farenin ön yönüdür (tahmin, bkz. §2). |
| Köşe referansı (alternatif) | Sol-arka-alt köşe global (14.478, −76.454, 0) → `köşe = global − (14.478, −76.454, 0)` |

**Kontur:** 16 doğru parçasından oluşur; yay veya B-spline yok.

- Dış köşelerde 0.508 × 45° pah var.
- **Çentik var:** ön kenarın (y = −14.732) ortasında **tekerlek yuvası** açılmış.
  - X: 33.02 … 45.72 (genişlik **12.70**, merkez x = 39.37 = kart orta çizgisi).
  - Y: −14.732 … −39.37 (derinlik **24.638**).
  - Ağız köşelerinde 0.508, dip köşelerinde 1.27 × 45° pah var.
- **İç kesik:** sensör lens açıklığı. Dikdörtgen **8.60 × 17.26 mm**, X 35.07 … 43.67, Y −65.88 … −48.62, merkez (39.37, −57.25).

## 2. Kartın yönü (ön/arka tahmini)

- **USB başlığı (USB1, PinHeader 1x04, dikey):**
  - Yeri: **arka kenar (y min = −76.454)**, sol-arka köşe.
  - Pinler y = −74.676 hattında, x = 20.33 / 22.87 / 25.41 / 27.95.
  - Plastik gövde x 19.06 … 29.22, y −75.946 … −73.406. Üst ucu z = **10.135**.
  - Pinler yukarı bakıyor; kablo konnektörü üstten takılır.
- **Ön kenar = y max (−14.732).** Dayanaklar:
  - tekerlek yuvası bu kenara açılıyor;
  - sol ve sağ tık D2F'leri bu kenarda;
  - sensör kartın arka yarısında, orta çizgi üzerinde.
- **Sonuç:** USB başlığı **farenin arkasında**. Kablonun ya arkadan çıkması ya da kabuk içinde öne yönlendirilmesi gerekir. 10.1 mm yüksek başlık ve kablo soketi için üst kabukta yer bırakılmalı.

## 3. Omron D2F anahtarları (6 adet)

- **Model:** STEP'teki D2F bir yer kaplama gövdesi:
  - gövde 5.8 × 12.8 × 5.0 mm;
  - üstünde **ayrı bir prizmatik plunger** var: 2.9 × 1.2 × 1.0 mm, yerel konumu (0, −3.21) mm;
  - 3 THT pin, montaj düzleminin 3.5 mm altına iniyor.
- **Plunger kaynağı:** Plunger konumu STEP geometrisinden doğrudan çıkarıldı, **tahmin değil**. Model yaklaşık olduğu için gerçek parçada ±0.5 mm fark olabilir.
- **Yön:** **Altısı da dikey.** Plunger +Z'ye bakıyor, basma yönü −Z. Kenara bakan (yatay) D2F yok.
- **Plunger yüksekliği:** üst yüzü z = **7.595** (kart üst yüzünden 6.085, montaj düzleminden 6.0). Gövde üstü z = 6.595.

| Ref. | Gövde merkezi (yerleşim) | Dönüş | Gövde kutusu XY | **Plunger üst merkezi (global)** | Plunger (kart koord.) | İşlev tahmini |
|---|---|---|---|---|---|---|
| SW1 | (20.32, −20.32) | 0° | x 17.42…23.22, y −31.80…−19.00 | **(20.32, −23.53, 7.595)** | (−19.05, 22.06) | **Sol tık** (ön-sol) |
| SW2 | (58.42, −20.32) | 0° | x 55.52…61.32, y −31.80…−19.00 | **(58.42, −23.53, 7.595)** | (19.05, 22.06) | **Sağ tık** (ön-sağ) |
| SW3 | (50.80, −24.765) | 0° | x 47.90…53.70, y −36.245…−23.445 | **(50.80, −27.975, 7.595)** | (11.43, 17.62) | **Orta tık** (tekerlek mili ucunun altında) |
| SW4 | (36.83, −43.18) | 90° | x 35.51…48.31, y −46.08…−40.28 | **(40.04, −43.18, 7.595)** | (0.67, 2.41) | **DPI** (tekerleğin hemen arkası, orta çizgide) |
| SW5 | (17.78, −50.80) | 90° | x 16.46…29.26, y −53.70…−47.90 | **(20.99, −50.80, 7.595)** | (−18.38, −5.21) | **Yan tuş: İleri** (sol kenar, öndeki) |
| SW6 | (17.78, −68.58) | 90° | x 16.46…29.26, y −71.48…−65.68 | **(20.99, −68.58, 7.595)** | (−18.38, −22.99) | **Yan tuş: Geri** (sol kenar, arkadaki) |

**Notlar:**
- **SW3 (orta tık):** Plunger'ı y = −27.975'te; EC10E mil ekseniyle (y = −27.90) 0.075 mm farkla aynı hatta. Tekerlek yuvası merkezine uzaklığı 11.43 mm. Tekerlek mili bir uçta encoder'a giriyor, diğer uçta veya bir taşıyıcı kolla SW3'e basıyor: orta tık için klasik "mil ucu ile basma" düzeni.
- **SW4 (DPI):** Gövdesinin ön ucu (y −40.28) yuva dibine (y −39.37) yalnız 0.91 mm uzakta.
- **SW5/SW6 (yan tuşlar):** Plunger'ları dikey olduğu için yan tuşlar doğrudan yandan basamaz. Kabukta yandan basılıp aşağı dönen bir **kol/menteşe** gerekir. Plunger'lar kartın sol kenarından (x 14.478) 6.51 mm içeride. Sağ el faresi düşünülürse başparmak tarafı soldur.

## 4. Alps EC10E encoder (Encoder1)

| Özellik | Değer |
|---|---|
| Yerleşim | (30.48, −27.90), dönüş 90° (kart koord. (−8.89, 17.69)) |
| Gövde | x 25.78…30.18, y −32.70…−23.10, z 1.595…**12.595**. Kartın en yüksek bileşeni. |
| **Mil ekseni** | **Global X'e paralel**, yani yatay ve kartın sağ-sol yönünde. Tekerlek ön-arka yönde döner. |
| **Mil merkezi** | y = **−27.90**, z = **8.595** global. Kart üst yüzünden (1.51) 7.085, montaj düzleminden 7.0. |
| Mil göbeği | Ø5.2, x 23.98 … 31.98 (iki yana taşıyor). İçinde Ø3.6 delik var (yer kaplama modeli, gerçek D-delik datasheet'ten alınmalı). |
| Yuvaya mesafe | Göbek ucu (x 31.98) yuva iç kenarına (x 33.02) 1.04 mm uzakta. Tekerlek merkezi x = 39.37'ye konmalı. |
| THT | 3 sinyal pini x = 30.48, y −25.4 / −27.9 / −30.4 (oval 0.7 × 1.0). 2 tutucu ayak x = 28.48, y −23.4 / −32.4 (oval 1.8 × 2.05). |

Tekerlek mili için öneri:
- Mil, encoder'dan (x ≈ 24…32) yuvadan geçip SW3 hattına (x ≈ 50.8) kadar uzanır.
- Mil ekseni z = 8.595'tir. Tekerlek yarıçapı 8.6 mm'yi aşarsa tekerlek yuvadan kart altına iner; alt kabukta yer gerekir.

## 5. PMW3360 sensör (U2, PixArt PDIP-16)

- **Yerleşim:** (44.72, −63.10), dönüş 180°. Gövde **kartın üst yüzünde.**
- **Gövde kutusu:** x 34.82…43.92, y −64.62…−48.42, z 1.595…4.895 (9.1 × 16.2 × 3.3).
- **Optik merkez = gövde merkezi:** **(39.370, −56.520)** global, kart koordinatında **(0.000, −10.927)**. Kart orta çizgisi üzerinde, merkezin 10.9 mm arkasında.
- **Lens açıklığı:** Kart kesiğinin merkezi (39.37, −57.25), gövde merkezinden 0.73 mm arkada. Lens STEP'te modellenmemiş. Lens kartın altından açıklıktan aşağı sarkar.
- **Alt kabuk için:**
  - Açıklık ve lens yuvası bu merkez etrafında tasarlanmalı.
  - Lens–zemin mesafesi PMW3360/LM19-LSI datasheet'inden doğrulanmalı.
- **Pinler:** iki sıra, x = 34.02 ve 44.72 (10.7 mm arayla). Adım 1.78 mm, sıralar arası 0.89 mm kaydırmalı.

## 6. Yükseklikler (global z; kart alt yüzü 0, üst yüzü 1.51)

**Üst yüz, en yüksekler:**

| Bileşen | Üst z (mm) |
|---|---|
| EC10E | **12.595** |
| USB başlığı | 10.135 |
| D2F plunger (×6) | 7.595 |
| D2F gövde | 6.595 |
| PMW3360 | 4.895 |
| SOIC-8 (U4) | 3.755 |
| SOT-223 (U1, U10) | 3.295 |
| D_SOD-123 | 2.855 |
| RP2040 (U3) | 2.515 |
| 0603 pasifler | ≤ 2.395 |

**Alt yüz:**
- Bileşen yok.
- Yalnız THT pin uçları çıkıyor:
  - D2F (×6) ve EC10E: **z = −1.905**;
  - PMW3360 ve USB başlığı: z = −1.405.
- Alt kabukta kart altına **≥ 2.5 mm** boşluk bırakılması önerilir (pinler kısaltılabilir).

## 7. Delikler (toplam 58 iç döngü)

- **M2 montaj delikleri (4 adet, Ø2.20, kaplamasız/NPTH: tahmin):**

  | Konum | Global | Kart koordinatı |
  |---|---|---|
  | Sol-ön | (16.510, −16.764) | (−22.86, +28.829) |
  | Sağ-ön | (62.230, −16.764) | (+22.86, +28.829) |
  | Sol-arka | (16.510, −74.422) | (−22.86, −28.829) |
  | Sağ-arka | (62.230, −74.422) | (+22.86, −28.829) |

  Desen 45.72 × 57.658 mm, kart merkezine göre simetrik. Delik merkezleri kart kenarlarından 2.03 mm (x) ve 2.03 mm (y) içeride.
- **THT pin delikleri (48 adet):** kaplamalı (PTH), tahmin.

  | Çap | Adet | Bileşen |
  |---|---|---|
  | Ø1.2 | 18 | D2F |
  | Ø1.0 | 4 | USB başlığı |
  | Ø0.7 | 16 | PMW3360 |
  | Ø0.35 | 9 | RP2040 QFN termal/vias |
  | Ø1.0 | 1 | x 51.308, y −48.387 (test/montaj) |

- **Oval yuvalar (5 adet):** EC10E'ye ait.
- **1 dikdörtgen kesik:** sensör açıklığı.
- **Plating bilgisi:** STEP'te kaplama bilgisi yok. Kaplamalı/kaplamasız değerleri çap ve konumdan tahmin edildi.

## 8. Kabuk tasarımı için kritik noktalar (kart koordinatı, mm)

| Nokta | Koordinat |
|---|---|
| Tekerlek merkezi | (0, 17.69, 8.595) |
| Mil yönü | X |
| Yuva | 12.7 × 24.6 |
| Sol tık plunger | (−19.05, 22.06, 7.595) |
| Sağ tık plunger | (19.05, 22.06, 7.595) |
| Orta tık plunger | (11.43, 17.62, 7.595) |
| DPI plunger | (0.67, 2.41, 7.595) |
| Yan ileri plunger | (−18.38, −5.21, 7.595) |
| Yan geri plunger | (−18.38, −22.99, 7.595) |
| Sensör optik merkezi | (0, −10.93), lens açıklığı merkezi (0, −11.66) |
| USB başlığı | arka-sol, (−19.04, −29.08), üst z 10.135 |
