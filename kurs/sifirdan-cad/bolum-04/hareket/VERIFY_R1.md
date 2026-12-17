# DOĞRULAMA · Hareketli pnömatik mengene · r1

- Program: SolidCraft 0.53.0 (program kartı durumu: draft)
- Model: [hareket-r1.sc](hareket-r1.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) r1
- Tarih: 2026-12-17
- Hazırlayan: verifier

**Fiziksel sınır.** Mil açık pozda kör yuva dibini 9.7817 mm geçiyor. Bu geometrik girişim nedeniyle 95° çevrimi yalnız ideal mafsal hareketini gösterir. Hesap gerçek çalışma strokunu veya çarpışmasızlığı doğrulamaz.

## Ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Açık P03 açısı | 95 | ±0.05 | 95.00 | 0.00 | derece | GEÇTİ | SolidCraft motion.play, çözülen AB yönünde en büyük atan2(ΔY, ΔZ) |
| D2 | Geri dönüş P03 açısı | 0 | ±0.05 | 0.00 | 0.00 | derece | GEÇTİ | SolidCraft motion.play, dönüşün son adımında AB doğrultusundan atan2(ΔY, ΔZ) |
| D3 | Başlangıç P03 açısı | 0 | ±0.05 | 0.00 | 0.00 | derece | GEÇTİ | SolidCraft component.list, kayıtlı dönüşümlerde A ve B merkezlerinden atan2(ΔY, ΔZ) |
| D4 | Döner ilişki | 6 | 0 | 6 | 0 | adet | GEÇTİ | SolidCraft joint.list, etkin revolute çiftleri A, B, C1, C2, D, T |
| D5 | Kızak ilişkisi | 1 | 0 | 1 | 0 | adet | GEÇTİ | SolidCraft joint.list, P07–P06 arasında etkin slider |
| D6 | Bağımsız giriş | 1 | 0 | 1 | 0 | adet | GEÇTİ | SolidCraft motion.play, tüm adımlarda anahtarlanan tekil sürücüler ve çözülen hareket |
| D7 | Serbest zincir | 0 | 0 | 0 | 0 | adet | GEÇTİ | SolidCraft joint.list, her motion.play sonrası en yüksek floating sayısı |
| D8 | Çelişkili ilişki | 0 | 0 | 0 | 0 | adet | GEÇTİ | SolidCraft motion.play ve joint.list, tüm adımlarda en yüksek conflicts sayısı |
| D9 | Rijit bağlı ikincil gövdeler | 7 | 0 | 7 | 0 | adet | GEÇTİ | SolidCraft joint.list rigid ikincil gövdeleri, motion.play boyunca taşıyıcıya göre dönüşüm farkı denetimi |
| D10 | Sabit taban grubu | 1 | 0 | 1 | 0 | adet | GEÇTİ | SolidCraft component.list grounded, joint.list fixed ve P01–P02 grubunun hareketsizliği |
| D11 | Açık pozda P05 açısı | 54.6489958 | ±0.05 | 54.65 | 0.00 | derece | GEÇTİ | SolidCraft motion.play, P03 en açıkken DC doğrultusundan atan2(−ΔZ, ΔY) |
| D12 | Açık pozda mil yer değiştirmesi | -55.3182201 | ±0.05 | -55.32 | 0.00 | mm | GEÇTİ | SolidCraft motion.play, açık TC merkez mesafesi eksi kayıtlı TC |
| D13 | Geri dönüşte mil yer değiştirmesi | 0 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | SolidCraft motion.play, son TC merkez mesafesi eksi kayıtlı TC |
| V0 | katı sayısı | 13 | 0 | 13 | 0 | adet | GEÇTİ | SolidCraft measure kapalı ve pozitif hacimli gövde sayısı |
| V1 | hacim | 394492.6 | ±2108.583 | 394528.3 | 35.7 | mm³ | GEÇTİ | SolidCraft measure volume_mm3 toplamı, kesişimler çıkarılmadı |
| V2 | sınır kutusu X | -40.67556..40.67556 | ±0.127 | -40.68..40.68 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft measure kapalı konum bbox X uçları |
| V3 | sınır kutusu Y | 0..107.3277 | ±0.127 | 0.00..107.33 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft measure kapalı konum bbox Y uçları |
| V4 | sınır kutusu Z | -206.51216..94.234 | ±0.127 | -206.51..94.23 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft measure kapalı konum bbox Z uçları |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | SolidCraft measure closed ve pozitif hacim, inspect_design hata taraması |

Sonuç: 19 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

## Bağımsız çözüm ve gövde karşılaştırması

Kaynağı ve hareketli modeli ayrı başsız SolidCraft MCP oturumlarında ölçtüm. Kaynaktaki 172 özelliğin kimliği, adı ve tipi eşleşti. Gövde başına en büyük mutlak hacim farkı 1.46e-11 mm³. component.list içinde 13 ayrı bileşenin her birinde bir gövde var.

Ac - Kapat 95 çalışmasını motion.play ile sırasıyla 0–140 arasında çözdüm. Her örnekte joint.list ile durumu okudum. motion.export dönüşümleri ile en büyük mutlak katsayı farkı 0. Durma veya çözüm hatası bildiren örnek sayısı 0. Tek sürücü J1 Yan kol. P01 zemine bağlı, P02 ile birlikte hareketsiz. Sabit ilişkilerin taşıyıcı ve izleyen dönüşümleri arasındaki en büyük mutlak katsayı farkı 1.42e-14. TC doğrultusunun P07 ekseninden en büyük yanal sapması 2.34e-11 mm.

### Açılma ve geri dönüş

Her pozda P06 arka uç düzlemi F87:side:l1 ile P07 kör delik tabanı F110:bottom yüz merkezlerini dünya koordinatlarına dönüştürdüm. Uçtan tabanın koordinatlarını çıkarıp farkı tabanın iç boşluğa bakan normali üzerine izdüşürdüm. Açılırken ilk işaret değişimi 42 ve 43. adımlar arasında. Bu iki ölçümle doğrusal ara değer yaklaşık 53.28° kol açısı verir.

| Adım | P03 (°) | P05 (°) | TC (mm) | Mil hareketi (mm) | Eksenel aralık (mm) |
|---|---:|---:|---:|---:|---:|
| 0 | 0.000000 | -0.000000 | 90.936484 | 0.000000 | 45.536524 |
| 35 | 35.206095 | 36.236697 | 51.485816 | -39.450668 | 6.085856 |
| 42 | 52.465102 | 42.128478 | 45.635253 | -45.301231 | 0.235293 |
| 43 | 54.930637 | 42.884765 | 44.921950 | -46.014534 | -0.478010 |
| 70 | 95.000000 | 54.648996 | 35.618264 | -55.318220 | -9.781696 |
| 107 | 54.930637 | 42.884765 | 44.921950 | -46.014534 | -0.478010 |
| 108 | 52.465102 | 42.128478 | 45.635253 | -45.301231 | 0.235293 |
| 140 | 0.000000 | -0.000000 | 90.936484 | 0.000000 | 45.536524 |

### Bileşenlerdeki karşılıklı eklem merkezleri

| Eklem | Taşıyıcılar | 35. adım farkı (mm) | En büyük fark (mm) |
|---|---|---:|---:|
| J1 Yan kol | P02 – P05 | 0 | 3.972e-15 |
| J2 Catal | P02 – P03 | 7.105e-15 | 1.005e-14 |
| J3 Sanal pim | P03 – P04 | 3.182e-09 | 1.221e-08 |
| J4 Muylu | P01 – P07 | 7.105e-15 | 7.105e-15 |
| J6 Ust pim | P05 – P04 | 1.421e-14 | 4.494e-14 |
| J7 Mil ucu | P05 – P06 | 1.099e-12 | 2.456e-11 |
