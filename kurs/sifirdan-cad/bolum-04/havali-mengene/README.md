# Havalı mafsallı mengene · tek bir design-spec.md'den 13 gövdelik montaj

**Sıfırdan Yapay Zekâ ile CAD · Bölüm 4** · [Bölüm sayfası](../README.md) · [Serinin tüm bölümleri](../../README.md)

![Havalı mengene: kol sıkılı konumdan 96°'ye açılıp kapanıyor](views/havali-mengene-hareket.gif)

600 lb tutma kapasiteli havalı, mafsallı bir mengeneyi **yalnızca [`DESIGN_SPEC.md`](DESIGN_SPEC.md) dosyasından** yeniden çizdik. Şartnamede görsel ya da teknik resim yok. Her ölçü özgün 3B modelden okunmuş koordinat, profil ve çerçeve olarak yazılı. Claude, SolidWorks'ü API üzerinden sürdü: 11 parça, 13 gövdelik montaj, helisel dişler, mate'ler ve hareket.

| Sıkılı konum (şartname §5) | Açık konum (kol 96°) |
|:---:|:---:|
| ![Sıkılı konum](views/havali-mengene-kapali.png) | ![Açık konum](views/havali-mengene-acik.png) |

## Şartname neden işe yaradı?

İyi bir `design-spec.md` modelciye karar bırakmaz, her kararı ölçülebilir yazar. Bu şartnamede:

- **Tek çerçeve, tek birim:** inç, `Y = 0` bağlama yüzü, `Z = 0` taban önü. Silindir için ayrı bir C çerçevesi (U, V, W vektörleriyle) verilmiş.
- **Profiller nokta nokta:** her yay "merkez + uç" ya da "üç nokta" olarak yazılmış, yorum gerektirmiyor.
- **Kasıtlı tuhaflıklar açıkça işaretli:** eş merkezli olmayan büküm yayları, modellenmeyen pim, tıpanın sırtları ("kaynakta olduğu gibi").
- **Kabul ölçütü tablo halinde:** her gövdenin hacmi, alanı, ağırlık merkezi ve dış kutusu, toleransıyla birlikte.
- **Çelişkiler ve belirsizlikler ayrı bölümde:** katalog ile 3B farkları ve "belirlenemez" maddeler (§7).

## Sonuç: şartnamedeki kabul tablosu ile karşılaştırma

| Gövde | Hacim in³ (şartname) | Ağırlık merkezi in (şartname) | Durum |
|---|---|---|---|
| P01 Taban braketi | 3,0572 (3,0572) | 0 / 0,6531 / −2,4906 (aynı) | ✅ |
| P02 Kol yükseltici | 1,2612 (1,2612) | 0,0008 / 0,8561 / −1,0974 (0,0007 / …) | ✅ |
| P03 Bağlama kolu | 1,3273 (1,3272) | −0,0001 / 2,182 / 0,9407 | ✅ |
| P04 Bağlantı lamı | 0,3142 (0,3142) | 0 / 2,8604 / −0,2483 (aynı) | ✅ |
| P05 Yan bağlantılar | 0,5771 (0,5771) | 0 / 2,2738 / −0,37 | ✅ |
| P06 Piston mili | 1,3683 (1,3683) | 0 / 2,743 / −2,7593 (aynı) | ✅ |
| P07 Hava silindiri | 15,6172 (15,6145) | 0,0110 / 1,979 / −5,4029 | ✅ +%0,02 |
| H1 Baskı vidası (helisel diş) | 0,3107 (0,3114) | **0** / 2,5206 / 3,2101 (**0,0288** / …) | ⚠️ x sapması |
| H2 Eyer pul ×2 | 0,0643 (0,0643) | aynı | ✅ |
| H3 Somun ×2 | 0,0421 (0,0421) | aynı | ✅ |
| H4 Port tapası | 0,0297 (0,0297) | aynı | ✅ |
| **Montaj** | **24,0755 (24,0734)** | 0,0072 / 1,8354 / −3,9307 | dış kutu birebir |

Girişim denetimi de konumları doğruladı: tapa ↔ silindir 67,2 mm³ (şartname 67,2), bağlantı lamı ↔ yan bağlantılar 6,04 (6,04), taban ↔ yükseltici 0,74 (0,74).

**Şartnameden ayrılan iki nokta:**

- H1'in ağırlık merkezi x'i: şartname 0,0288 diyor ve bunu kaynaktaki serbest yüzeyli diş bitişine bağlıyor. Aynı şartname o bitişi "belirlenemez" sayıyor (§7).
- Vida ↔ üst somun girişimi şartnamede 701 mm³. Bu, somunun tamamından (689 mm³) büyük, yani şartname kendi içinde tutarsız. Modelde ~45 mm³.

## Hareket

Montaj 21 mate ile **tek serbestlikli** bir mekanizma. Sıkılı konumda alt pim, kol-lam mafsalı ve üst pim aynı doğruda; mafsallı kilidin ölü noktası tam bu. Bu yüzden kolu doğrudan döndürmek çözücüyü kilitler. Mekanizmayı gerçek mengenedeki gibi silindir tarafından, yan bağlantının açısından sürdük:

| Yan bağlantı | 15° | 25° | 35° | 45° | 55° |
|---|---|---|---|---|---|
| Kol açısı | 4° | 14° | 32° | 62° | 96° |

Kol, katalogdaki 95° açılmaya yan bağlantı ≈ 54°'deyken varıyor; piston mili 2,19 in geri çekiliyor.

## Dosyalar

| Dosya | Ne işe yarar |
|---|---|
| [`DESIGN_SPEC.md`](DESIGN_SPEC.md) | Tek girdi: şartname (İngilizce, özgün metin) |
| [`havali-mengene.sc`](havali-mengene.sc) | SolidCraft dosyası (montaj STEP'inden içe aktarıldı, 13 gövde, hacim aynı) |
| [`havali-mengene.step`](havali-mengene.step) | Montaj STEP AP203, sıkılı konum |
| [`solidworks/`](solidworks/) | SolidWorks 2024 parçaları ve montajı (mate'li, unsur ağaçları Türkçe adlı) |
| [`NOTLAR.md`](NOTLAR.md) | Unsur ağaçları, kontrol tablosu, sapmalar, mate düzeni |
| [`betikler/`](betikler/) | Modeli kuran PowerShell + C# (SolidWorks API) betikleri |
| [`views/`](views/) | GIF ve görünüşler |

> **Betikler hakkında:** `betikler/` modelin nasıl kurulduğunu göstermek için burada. Çalıştırmak için SolidWorks 2024 ve yazarın kendi araç takımı (`SwCom.cs`, `SwHelpers.ps1`, `sw-kilit.ps1`) gerekir; bunlar bu depoda yok. `<proje-klasoru>` ve `<calisma-klasoru>` yer tutucudur.

**Malzeme:** çelik parçalar AISI 1020, silindir 6061 alüminyum (şartname yalnız "çelik / alüminyum" diyor; kalite seçimi bizim).
