# P16 Konik dişli (miter, m1,5 z20, düz delikli): notlar

## Güncel durum

- Şartname: `spec.md` (P16, birim mm). Çerçeve şartnamedeki gibi: dişli/delik ekseni Y, arka yüz y = 0, dişler +Y'ye bakar, +Z'de diş boşluğu ortası.
- Dosyalar (proje dışı tarih kodu, kayıt anında aynı kilitli betikte en büyük `261218-*` + 1):

| Kod | Dosya | Şartname ID | SW malzemesi | `HM Malzeme` |
|---|---|---|---|---|
| 261218-010 | `261218-010 Konik Dişli m1,5 z20.SLDPRT` + `.STEP` | P01 | AISI 1045 Çelik, soğuk çekilmiş | 1045 Karbon Çeliği |

- Özellikler (dosya düzeyinde): `Kod` = 261218-010, `Adet` = 1, `Revizyon` = 0, `Tanım`, `HM Malzeme`, `Boyut` = `Ø32,77x19,33` (dış ölçü: topuktaki dış çap x toplam boy; sipariş ölçüsü şartnamede yok).
- Kabul tablosu tutuyor (aşağıda). `Kontrol.Rapor3`: sorun yok. Teknik resim yok (görev gereği).

## Unsur ağacı

1. `Gövde Profili Taslağı` (Ön Düzlem, şartname A bölümündeki 9 köşeli (r, y) çokgeni + Y ekseninde merkez çizgisi, sgFIXED, durum 3) → `Dişli Gövdesi` (360° döndürme). Ara ölçüm V 9774,524 mm³, A 3243,024 mm² (Pappus elle hesabı 9774,524 / 3243,024).
2. `Diş Boşluğu Kesiti A (Topuk)`, `Diş Boşluğu Kesiti B (Burun Ötesi)`: 3B taslaklar; her biri 6 segment, zincir şartnamedeki sırayla (sol yan, sol radyus, kök, sağ radyus, sağ yan, kapama çizgisi). B-spline'lar şartnamenin kutupları ve düğüm vektörleriyle birebir (`SketchManager.CreateSplinesByEqnParams2`, `SplineParamData` boyut 3, derece 3; geri okunan kutuplar ve düğümler girdiyle aynı). Sol yarı = sağ yarının x → −x aynası, kutup sırası şartnamedeki gibi ters. sgFIXED, durum 3.
3. `Diş Boşluğu Yan Yüzeyleri`: iki kesit arası loft yüzeyi (kılavuzsuz, uç koşulsuz; bağlayıcı kapama çizgisinin +X ucundan) = cetvel yüzey.
4. `Diş Boşluğu Topuk Kapağı`, `Diş Boşluğu Burun Kapağı`: açık uçlara dolgu yüzeyleri (ikisi de gövdenin dışında, sonuca etkisi yok).
5. `Diş Boşluğu Takımı`: örme → katı takım gövdesi (V 149,58 mm³).
6. `Dişli Ekseni` (Ön ∩ Sağ düzlem = Y ekseni, gizli).
7. `Diş Boşluğu Takımları (20x18°)`: takım gövdesinin dairesel gövde deseni (ölçüler `Adet` = 20, `Aci` = 18°).
8. `Diş Boşlukları (Gövdeden Çıkar)`: birleştir/çıkar, ana gövdeden 20 takım gövdesi → tek katı gövde.

Ölçü adları: `Aci@Dişli Gövdesi` (360°), `Adet` ve `Aci@Diş Boşluğu Takımları (20x18°)`.

## Kabul tablosu karşılaştırması (SW, kütle özellikleri doğruluk 2; kutu `Body2.GetExtremePoint`)

| Ölçü | Şartname | Model | Fark |
|---|---|---|---|
| Hacim mm³ | 8494,85 | 8494,771 | −0,08 (−0,001 %) |
| Alan mm² | 3858,30 | 3858,186 | −0,11 (−0,003 %) |
| CoM (x, y, z) | 0, 9,030, 0 | 0,0000, 9,0300, 0,0000 | 0 |
| X | −16,281..16,281 | −16,2811..16,2811 | 0 |
| Y | 0..19,330 | 0..19,330 | 0 |
| Z | −16,281..16,281 | −16,2811..16,2811 | 0 |
| Yüz (bilgi) | 134 | 48 | −86 |

- Varsayılan doğrulukta hacim 8494,363 (−0,49): B-spline yüzlü gövdede SW varsayılan ölçümü az okuyor; kabul değeri doğruluk 2 ile okundu.
- Yüz sayısı farkı bilgi niteliğinde: SolidWorks loft yüzeyinde teğet sürekli beş segmenti (sol yan, sol radyus, kök, sağ radyus, sağ yan) her boşlukta tek B-spline yüzde birleştiriyor (20 yüz). Modelde: 20 boşluk yüzü + 20 tepe şeridi (tepe konisi) + arka koni 1 + burun konisi 1 + 2 pah konisi + göbek ve delik silindiri 2 + arka ve ön yüz 2 = 48.
- STEP: 1 katı, 48 yüz, 20 B_SPLINE_SURFACE (SwStl.SaveStep, hata 0).

## Kararlar

- **Malzeme:** şartname "1045 carbon steel" kalitesini veriyor; genel "çelik → AISI 1020" eşlemesi yerine SW kütüphanesindeki `AISI 1045 Çelik, soğuk çekilmiş` atandı (Türkçe sldmat'te doğrulandı). `HM Malzeme` = `1045 Karbon Çeliği`. Kütle 0,067 kg.
- **Diş boşluğu yolu:** şartname "iki kesit arası cetvel katı" diyor. İlk deneme kes-loft (iki 3B taslak profil) idi: hata 0 verdi ama gövdeyi ikiye böldü ve yalnız 0,017 mm³ kaldırdı; aynı profillerle katı loft hiç oluşmadı (düzlemsel olmayan kapalı 3B profiller katı loft'ta çalışmadı). Bu yüzden takım gövdesi yüzey yoluyla kuruldu: loft yüzeyi (cetvel yüzey) + iki dolgu kapak + örme → katı, gövde deseni, birleştir/çıkar. Sonuç kabul tablosunu %0,001 içinde tutturdu; bu, loft'un şartnamedeki "aynı eğri parametresinde doğru çizgilerle eşleme"yi verdiğini gösteriyor.
- **Taslak tanımı:** gövde profili ve iki kesit taslağı sgFIXED ile tam tanımlı (ölçüsüz). Kesit kutupları şartnamenin sayılarıdır, parametre olarak sürülmez; değişiklik betikle yeniden kurulur.
- **Dosya adı:** `261218-010 Konik Dişli m1,5 z20`.
- **Boyut:** `Ø32,77x19,33` (topuktaki dış çap; kesin kutu 32,562 çünkü ±X/±Z'de diş boşluğu var). Sipariş (ham malzeme) ölçüsü şartnamede yok.

## Sapmalar ve sınırlamalar

- Kalan fark hacimde −0,08 mm³, alanda −0,11 mm² (şartnamenin B-rep/üçgen farkı 0,012 %'den küçük). Nedeni ayrıştırılmadı (loft'un parametre eşlemesi ya da yüz birleştirme).
- Takım gövdesi yüzey + örme ile kurulduğu için ağaçta kes-loft yerine 5 yüzey/katı unsuru ve bir birleştir unsuru var; tasarım amacı açısından boşluk tek takım gövdesinden desenleniyor (değişiklik: kesit taslakları).
- Unsur ağacının ekran görüntüsü alınmadı (görev betikle yürüdü; proje denetimi STEP ölçümüyle).
