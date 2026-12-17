# 261217-001…012 Havalı mafsallı mengene (P08), notlar

## Güncel durum (2026-12-17)

- 11 parça + 1 montaj kuruldu, kaydedildi (`261217-001` … `261217-012`). 13 gövde şartname §5'teki sıkılı konumda.
- Kullanıcı kararları: kayıt bu klasöre, proje dışı tarih kodu; malzeme AISI 1020, silindir (P07) 6061 Alaşım; teknik resim yok. Montaj ilk kurulumda statikti; kullanıcı isteğiyle hareketli mekanizma yapıldı (1 serbestlik, "Mate ve hareket").
- **Açık soru:** `Boyut` (ham malzeme sipariş ölçüsü) şartnamede yok, boş bırakıldı.

## Dosyalar

| Kod | Dosya | Şartname | Malzeme (SW / HM Malzeme) | Adet |
|---|---|---|---|---|
| 261217-001 | Taban Braketi | P01 | AISI 1020 / Çelik Sac 0,122 in | 1 |
| 261217-002 | Kol Yükseltici | P02 | AISI 1020 / Çelik Sac 0,122 in | 1 |
| 261217-003 | Bağlama Kolu | P03 | AISI 1020 / Çelik | 1 |
| 261217-004 | Bağlantı Lamı | P04 | AISI 1020 / Çelik Sac 0,122 in | 1 |
| 261217-005 | Yan Bağlantılar | P05 | AISI 1020 / Çelik | 1 |
| 261217-006 | Piston Mili | P06 | AISI 1020 / Çelik | 1 |
| 261217-007 | Hava Silindiri | P07 | 6061 Alaşım / Alüminyum | 1 |
| 261217-008 | Baskı Vidası 3-8-16x2,75 | H1 | AISI 1020 / Sarf Malzeme | 1 |
| 261217-009 | Eyer Pul | H2 | AISI 1020 / Sarf Malzeme | 2 |
| 261217-010 | Altıgen Somun 3-8-16 | H3 | AISI 1020 / Sarf Malzeme | 2 |
| 261217-011 | Port Tapası | H4 | AISI 1020 / Sarf Malzeme | 1 |
| 261217-012 | Havalı Mengene Montajı | 13 gövde | — | 1 |

Her dosyada dosya düzeyinde `Kod`, `HM Malzeme`, `Adet`, `Tanım`, `Revizyon` = 0 var.

## Kurgu

- Birim: model mm (Harezmind şablonu); bütün koordinatlar şartnamedeki inç değerleri × 25,4.
- P01–P05 global çerçevede (parça orijini = şartname orijini, montajda birim dönüşüm).
- P06, P07 silindir çerçevesi C'de: parça X = u, Y = v, Z = w. Montajda U, V, W ve orijin şartname §1'den.
- H1–H4 kendi yerel çerçevelerinde (Z = W ekseni; H2'de Y = V). Montaj dönüşümleri şartname §5 tablosundan.
- Montaj: 13 bileşen `AddComponents3` ile şartname dönüşümüyle eklendi, hepsi **sabit** (statik montaj, mate yok).
- "Profille kesiştir" adımları (P01 F2, P02 F2–F3, P04 F2, P05 F2, P07 ve H2 çap kesimi) profilin dışını iki yönde tümünden kesen kesme unsurlarıdır.

### Unsur ağaçları (özet)

- **001 Taban Braketi:** Taban U Profili → Yan Duvar Hattı Kesimi → Muylu Boynu → Muylu Halkası → Muylu Deliği R0,157 → Muylu Aynası → Bağlantı Delikleri 0,34 Oval → Bağlantı Delikleri Aynası.
- **002 Kol Yükseltici:** Köşebentler → Dikme Yan Hattı Kesimi → Flanş Plan Hattı Kesimi → Perçin Pimi (z = −1,62 düzleminde döndürme) → Flanş Delikleri R0,17 + Aynası → Dikme Delikleri R0,125 ve R0,0945 → Sağ Dikme Deliği R0,19 → Zımba Pulu (3B eksen + dik düzlem üzerinde, eğik).
- **003 Bağlama Kolu:** Çatallı Kol → Pivot Başı → Pivot Delikleri R0,189 → Sağ Kör Delik R0,0885 → Sol Kör Delik R0,0875.
- **004 Bağlantı Lamı:** U Kanal → Lam Yan Hattı Kesimi → Gövde Alt Dili → Gövde Üst Kesimi R0,31 → Pim Delikleri.
- **005 Yan Bağlantılar:** Kademeli Lamalar → Stadyum Hattı Kesimi → Üst Pim R0,188 → Alt Pim R0,125.
- **006 Piston Mili:** Mil Gövdesi (döndürme) → Çatal Yassılığı + Aynası → Çatal Pim Deliği R0,188.
- **007 Hava Silindiri:** Boru → Boru Kanalları (2 T + 2 anahtar deliği) → Kafa Bloğu → Arka Kapak Yassılıkları → Alt Düz Kesim → Mil Yuvası → Muylu Pimi + Lokma Yuvası + Aynası → Vida Havşaları / Başları / Lokma Yuvaları → Ön Port Konik → Arka Port Delik ve Havşa → Port Dişi Helisi + Arka Port Konik Dişi 1-8 NPT (helisel süpürme kesme) → Arka Port Deseni 45° (ikinci port).
- **008 Baskı Vidası:** Şaft ve Uç Pahı → Vida Diş Helisi UNC + Helisel Diş 3-8-16 UNC (süpürme kesme; modellenmiş dişte pah dişten önce) → Altıgen Baş AA0,56.
- **009 Eyer Pul:** Pul Kesiti → Pul Dış Çapı R0,5 → Pul Deliği R0,2055.
- **010 Altıgen Somun:** Altıgen Gövde → Somun Deliği ve Havşalar → Köşe Pahları 75°.
- **011 Port Tapası:** Tapa Gövdesi (halka sırtlı döndürme) → Lokma Yuvası AA0,1875.

Unsur ölçüleri adlı: `Derinlik`, `Derinlik2`, `BaslangicOfseti`, `Aci`, `Ofset`, helislerde `Yukseklik / Hatve / Tur / KonikAci / BaslangicAci`, desende `Adet / Aci`.

## Kuraldan sapmalar (skill'e göre)

1. **Taslaklar ölçüyle değil "Sabit" ilişkisiyle tam tanımlı** (hepsi durum 3). Şartname yüzlerce ölçülmüş koordinat veriyor; tasarım amacı ve değişken ölçü yok. Ölçü değiştirme ile tasarım amacı testi bu yüzden yapılmadı.
2. **Sac parçalar (P01, P02, P04) sac metal unsuru değil, ekstrüzyon + kesişim.** Şartname eş merkezli olmayan büküm yayları veriyor ("kaynakta olduğu gibi"); sac metal unsuru bunu üretemez.
3. **Delikler Delik Sihirbazı değil, kesme unsuru.** Şartname delikleri inç yarıçapıyla veriyor (pim yatakları, oval delik, kör delikler); standart delik değiller.
4. **P05 iki lama ve P02 iki köşebent tek taslakta** (sol, sağın simetriği). Ayrı gövdeyi aynalamak SolidWorks'te hata vermeden boş kaldı (P01 deneyi); P02'de köşebentler şartnamede de simetrik değil.
5. **P04 F3 (gövde alt dili)** "F1'in bölge içindeki kısmı" yerine gövde kalınlığında (z 0,13…0,252) ekstrüzyon. İç büküm yayı köşesindeki ihmal edilebilir dilim (~4·10⁻⁷ in³) eksik.
6. ~~Montaj mate'siz, bileşenler sabit.~~ Eskidi, güncel durum: montaj hareketli, aşağıda "Mate ve hareket" (kullanıcı isteği, 2026-12-17).
7. **P07 ikinci arka port** üst portun 45° dairesel deseni. Diş fazı şartnamede "belirlenemez".

## Kontrol değerleri (montajda, inç)

| Gövde | Hacim (şartname) | Alan (şartname) | Ağırlık merkezi (şartname) | Kutu |
|---|---|---|---|---|
| P01 | 3,0572 (3,0572) | 53,522 (53,522) | 0 / 0,6531 / −2,4906 (aynı) | aynı |
| P02 | 1,2612 (1,2612) | 23,915 (23,915) | 0,0008 / 0,8561 / −1,0974 (0,0007 / 0,8561 / −1,0974) | aynı |
| P03 | 1,3273 (1,3272) | 18,398 (18,398) | −0,0001 / 2,182 / 0,9407 (−0,0001 / 2,182 / 0,9406) | aynı |
| P04 | 0,3142 (0,3142) | 6,821 (6,821) | 0 / 2,8604 / −0,2483 (aynı) | aynı |
| P05 | 0,5771 (0,5771) | 10,306 (10,306) | 0 / 2,2738 / −0,37 (0 / 2,2739 / −0,37) | aynı |
| P06 | 1,3683 (1,3683) | 10,315 (10,315) | 0 / 2,743 / −2,7593 (aynı) | aynı |
| P07 | 15,6172 (15,6145, +%0,02) | 60,043 (60,111, −%0,11) | 0,0110 / 1,979 / −5,4029 (0,0111 / 1,979 / −5,4029) | aynı |
| H1 | 0,3107 (0,3114, −%0,2) | 6,049 (6,045) | **−0,0001** / 2,5206 / 3,2101 (**0,0288** / 2,5179 / 3,2181) | aynı |
| H2-a / H2-b | 0,0643 (0,0643) | 1,832 (1,832) | 0 / 2,6119 / 3,21 ; 0 / 1,7521 / 3,21 (aynı) | aynı |
| H3-a / H3-b | 0,0421 (0,0421) | 0,985 (0,985) | 0 / 2,7785 / 3,21 ; 0 / 1,5855 / 3,21 (aynı) | aynı |
| H4 | 0,0297 (0,0297) | 0,921 (0,921) | 0 / 3,3216 / −3,9823 (aynı) | Ymax 3,5211 (3,5212) |
| **Toplam** | 24,0755 (24,0734) | 195,924 (195,989) | 0,0072 / 1,8354 / −3,9307 (0,0076 / 1,8354 / −3,9302) | X ±1,6014, Y 0…4,2255, Z −8,1304…3,71 (aynı) |

Girişimler (mm³): H4 × P07 67,2 (67,2) · P04 × P05 6,04 (6,04) · P01 × P02 0,74 (0,74) · H1 × H3-b 45,6 (38,4) · H1 × H3-a 45,5 (**701,1**).

## Mate ve hareket (2026-12-17, kullanıcı isteği: "mate'leri düzenle, hareketini göster")

Montaj **hareketli mekanizma**: tam tanımlı değil, bilerek **1 serbestlik** açık (kolun açılması = piston mili stroku). Kayıtlı konum sıkılı konumdur (şartname §5, konum farkı 0).

| Bileşen | Mate'ler | Serbestlik |
|---|---|---|
| 001 Taban Braketi | Sabit (zemin) | — |
| 002 Kol Yükseltici | Ön / Üst / Sağ Düzlem tabanla çakışık | tam tanımlı |
| 003 Bağlama Kolu | Kol Pivotu (R0,189 delik ↔ perçin pimi, eş merkezli) + Kol Orta Düzlemi | mafsal |
| 005 Yan Bağlantılar | Yan Bağlantı Alt Pimi (yükseltici deliğinde) + Orta Düzlem | mafsal |
| 004 Bağlantı Lamı | Lam-Kol Mafsalı + Lam-Üst Pim Mafsalı + Orta Düzlem | kapalı döngü |
| 007 Hava Silindiri | Silindir Muylusu (taban deliğinde) + Orta Düzlem | salınım |
| 006 Piston Mili | Mil Çatal Mafsalı (üst pimde) + Mil-Silindir Kızağı (yuvada eş merkezli) + Orta Düzlem | kayma |
| H1, H2 ×2, H3 ×2 | Kola kilit | kolla birlikte |
| H4 | Silindire kilit | silindirle birlikte |

Hiçbir mate'te hata yok. Kurulumda bileşenler şartname konumundan kaymadı.

**Ölü nokta:** sıkılı konumda yan bağlantı ile bağlantı lamı aynı doğruda (alt pim, kol-lam ve üst pim z = −0,37'de hizalı). Mafsallı kilit budur: koldan sürülünce çözücü kımıldamaz (hata 51). Mekanizma silindir tarafından, yani yan bağlantı açısından sürülmeli.

**Hareket sınaması** (geçici açı mate'iyle yan bağlantı 0→55°, sonra mate silindi):

| Yan bağlantı | 5° | 15° | 25° | 35° | 45° | 55° |
|---|---|---|---|---|---|---|
| Kol açısı | 0,4° | 4,3° | 13,6° | 32,1° | 62,0° | 96,1° |

Kol 95°'ye (katalog açılma açısı) yan bağlantı ~54,4°'de varır. Mil pim–muylu mesafesi 3,580 → 1,394 in (geri çekme 2,19 in), silindir eğimi 16,1° → −3,1°. Animasyon: [`views/havali-mengene-hareket.gif`](views/havali-mengene-hareket.gif).

**Dikkat:** kol ~52°'yi geçince milin arka ucu modellenen yuva dibini (w = −3,3858) aşar, 95°'de ~0,39 in. Şartnamede piston ve gerçek silindir iç hacmi modellenmediği için bu bir model sadeleştirmesi. Gerçek strok sınırı bilinmiyor.

## Bilinen sınırlamalar

- **H1 ağırlık merkezi x:** şartname 0,0288, model 0,0000. Şartname bunu kaynaktaki serbest yüzeyli diş bitişine bağlıyor (§7: "belirlenemez"). Modelde diş baş yüzünden başlayıp uç pahından düzgün çıkıyor. Hacim ve alan %0,2 içinde.
- **H1 × H3-a girişimi:** şartnamedeki 701,1 mm³ somunun tüm hacminden (689,3 mm³) büyük, bu yüzden fiziksel olarak tutarsız. Modelde iki somunda da yalnız diş yanakları çakışıyor (~45 mm³).
- P07 arka port dişinin bitişi (omuzda) ve 45° portun fazı şartnamede belirsiz: diş yivi omuzun 0,016 in üstünde biter.
- Yüz sayıları şartnameden azdır (kaynak serbest yüzeylerle bölünmüş); şartnameye göre "yalnız bilgi".
