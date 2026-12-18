# 261218-015 Kanca Anahtar (P17)

## Güncel durum
- Teslim: `261218-015 Kanca Anahtar.SLDPRT` + aynı adla `.STEP` (SolidWorks'ten, mm). Tek gövde, 15 unsur, rebuild hatasız.
- Kabul tablosu: hacim, alan, ağırlık merkezi, kutu ve yüz sayısı (27) şartnameyle tutuyor (aşağıda).
- `Kontrol.Rapor3`: 1 sorun, "Malzeme: ATANMAMIŞ". Beklenen durum: şartnamede malzeme yok (§5 "product data only"), proje kararıyla SW malzemesi atanmadı, `HM Malzeme` boş.

## Global çerçeve
- Model birimi mm; girdiler inç (kurucu MB.cs inç girdili). Şartname çerçevesi aynen: levha Y = −0,06 … +0,06, dış hat XZ düzleminde (Üst Düzlem), sap +X, sapın üst kenarı Z = 0, parça Z ≤ 0.

## Unsur ağacı
| # | Unsur | Ne yapar |
|---|---|---|
| 1 | Anahtar Dış Hat Taslağı (Üst Düzlem) | F1: şartnamedeki 11 segmentli kapalı hat (5 yay, 6 çizgi); segmentler sabit, durum 3 |
| 2 | Anahtar Gövdesi | Ekstrüzyon iki yön, `YariKalinlikOn` = `YariKalinlikArka` = 0,06 in |
| 3 | Askı Deliği Taslağı / Askı Deliği | F2: oval delik, merkezler x 1,918717 ve 1,944702, R0,064965; iki yöne tümünden |
| 4 | Yuvarlatma Başlangıç Düzlemi (gizli) | Sağ Düzlem'e paralel, x = −0,441484 (`YuvarlatmaBaslangicX`) |
| 5 | Yuvarlatma Yolu Taslağı (Üst Düzlem) | Açık yol: üst kenar x −0,441484 → 1,970605, R0,194895 uç yayı, alt kenar geri x −0,441484 |
| 6 | Yuvarlatma Profili Taslağı | x = −0,441484 düzleminde +Y üst köşede R1/64 çeyrek daire dışında kalan köşe bölgesi (dışa 0,005 taşar) |
| 7 | Kol Kenar Yuvarlatması R1-64 Ön Yüz | F3: süpürme kesimi (yolu izler): Y = +0,06 yüzünde üst kenar, uç (torus), alt kenar |
| 8 | Kol Kenar Yuvarlatması R1-64 Arka Yüz | Üst Düzlem'e göre ayna (Y = −0,06 yüzü) |
| 9 | Koni Geçişi Düzlemi (gizli) | Ön Düzlem'e paralel, z = −0,015625 (`YuvarlatmaMerkezZ`; yuvarlatma merkez çizgisinin düzlemi) |
| 10 | Koni Geçişi Taslağı / Yuvarlatma Koni Geçişi | F4: x −0,478189 … −0,441484 arasında 10° koni (r 0,015625 → 0,022097) dışındaki köşe malzemesi; eksen = yuvarlatma merkez çizgisi (y 0,044375, z −0,015625), 90° döndürerek kesme (`SupurmeAcisi`), yalnız köşe çeyreği |
| 11 | Koni Geçişi Arka Aynası | Üst Düzlem'e göre ayna |
| 12 | Kol Orta Düzlemi (gizli) | z = −0,194895 (`KolOrtaZ`, sap orta yüksekliği) |
| 13 | Koni Geçişi Alt Aynası | 10 ve 11'in Kol Orta Düzlemi'ne göre aynası: alt kenardaki iki geçiş → 4 yer |

Taslaklar segment sabitlemesiyle tam tanımlı (durum 3); şartname koordinat listesi verdiği için ölçü yerine sabitleme kullanıldı (önceki benchmark görevleriyle aynı yol).

## Kabul tablosu karşılaştırması (SolidWorks, en yüksek doğrulukla da aynı)
| Büyüklük | Şartname | Model | Fark |
|---|---|---|---|
| Hacim in³ | 0,208501 | 0,208501 | 0 (mm³: 3416,715 / 3416,715) |
| Alan in² | 4,612036 | 4,61203 | −0,000006 (−%0,0001) |
| CoM X | −0,088238 | −0,088237 | +0,000001 |
| CoM Y | 0,000000 | 0,000000 | 0 |
| CoM Z | −0,251719 | −0,251719 | 0 |
| X | −2,165500 … 2,165500 | −2,1655 … 2,1655 (110,007 mm) | 0 |
| Y | ±0,060000 | ±0,0600 (3,048 mm) | 0 |
| Z | −0,707013 … 0 | −0,7070 … 0 (17,958 mm) | 0 |
| Yüz | 27 (+114 boş) | 27 | 0 (boş mikro kutular kaynak kusuru, üretilmedi) |

Unsur unsur ölçüm (V in³): F1 0,211068 → F2 0,209072 (kaldırılan 0,001996 = elle hesap) → F3 ön 0,208787, arka 0,208503 (her yüz 0,0002843) → F4 dört koni geçişi toplam 0,0000024 → 0,208501.

## Kararlar
1. **Kısmi kenar yuvarlatması süpürme kesimiyle.** R1/64 yalnız x ≥ −0,441484 kısmında istendiği için Radyus unsuru kenarı bölmeyi (bölünmüş taslak çizgisi ya da ayırma çizgisi) gerektirirdi; bu, sapın düz yan yüzlerini ikiye bölüp 29 yüz verirdi. Süpürme kesimi aynı geometriyi verdi ve yüz sayısı şartnameyle (27) aynı çıktı.
2. **Koni geçişi** 90° döndürerek kesimle, yalnız köşe çeyreğinde (tam tur kesim gövdenin içine girerdi). Yön ilk denemede doğru çıktı (kaldırılan 6·10⁻⁷ in³; ters yön ~10⁻⁵ verirdi, betik bunu denetliyor).
3. **Malzeme:** şartnamede yok → SW malzemesi atanmadı, `HM Malzeme` boş (proje kuralı).
4. **Özellikler (dosya düzeyi):** `Kod` 261218-015, `Adet` 1, `Revizyon` 0, `Tanım` "Kanca anahtar, yandan yuvalı yuvarlak somun için, düz tek parça levha 0,12 in (P17)", `Boyut` `4,331x0,707x0,12 in (110,01x17,96x3,05 mm)`: dış ölçü; sipariş (ham levha) ölçüsü şartnamede yok.
5. Dosya kodu kayıt anında, aynı kilitli betikte iki kökteki `261218-*` en büyüğü (014) + 1.

## Sapmalar
- Yok (geometri). Ağaçta Radyus unsuru yerine süpürme kesimi var (karar 1).

## Tasarım amacı ve sınırlamalar
- Dış hat koordinatları sabit (şartname koordinat listesi); yeniden boyutlandırma için taslak noktaları değiştirilir. Kalınlık `YariKalinlikOn`/`YariKalinlikArka` ile değişir; kalınlık değişirse yuvarlatma profili (y 0,044375 … 0,06) ve koni taslağı elle güncellenmeli (sabit noktalı).
- Koni geçişi alt kenara Kol Orta Düzlemi aynasıyla taşınır: sapın üst ve alt kenarları z = −0,194895'e göre simetrik olduğu sürece geçerli.
