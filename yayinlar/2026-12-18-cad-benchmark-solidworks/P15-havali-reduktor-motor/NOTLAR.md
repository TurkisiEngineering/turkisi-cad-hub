# P15 Havalı redüktör motor: notlar

## Güncel durum
- Üç gövde, şartnamedeki konumda ayrı SLDPRT olarak kuruldu. Montajda sabitlendiler.
- Dört dosyanın dördü de kabul tablosunu tutuyor: hacim, alan, ağırlık merkezi ve kutu. Yüz sayısı şartnamede yalnız bilgi olarak verilmiş ve tutmuyor.
- Model birimi mm. Şartnamedeki inç değerleri ×25,4 ile çevrildi: kurucu (MB.cs) inç alıp SolidWorks'e metre veriyor.
- Kurulum, şartname okuma dahil yaklaşık 35 dk sürdü (tavan 90 dk).

| Kod | Dosya | Şartname | Malzeme (SW / HM Malzeme) |
|---|---|---|---|
| 261218-029 | `261218-029 Hava Motoru Gövdesi.SLDPRT` + `.STEP` | P01 | atanmadı / Şartnamede belirtilmemiş |
| 261218-030 | `261218-030 Susturucu 1-4 NPT.SLDPRT` + `.STEP` | P02 (satın alınan) | atanmadı / Sarf Malzeme |
| 261218-031 | `261218-031 Redüktör Gövdesi.SLDPRT` + `.STEP` | P03 | Gri Dökme Demir / Demir (döküm) |
| 261218-032 | `261218-032 Havalı Redüktör Motor Montajı.SLDASM` + `.STEP` (montaj STEP'i, 3 katı) | montaj | Muhtelif |

Dosya düzeyindeki özellikler: `Kod` (yalnız kod), `Adet` 1, `Revizyon` 0, `Tanım`, `HM Malzeme` ve `Boyut`. `Boyut` dış ölçüdür (mm): 88,9x87,38x148,84 / 43,69x61,26x43,69 / 154,94x167,89x200,91 / montaj 154,94x185,17x295,15. Sipariş ölçüsü şartnamede yok.

## Kabul tablosu karşılaştırması
Ölçüm doğruluğu en yüksek düzeyde (GetMassProperties2, doğruluk 2). Montaj satırı bileşen hacimleriyle hesaplanan hacim ağırlıklı CoM'dur.

| Gövde | | Hacim in³ (mm³) | Alan in² | CoM x | CoM y | CoM z | Kutu | Yüz |
|---|---|---|---|---|---|---|---|---|
| P01 | şartname | 34,0273 (557607) | 67,663 | 0,0000 | 0,0375 | −6,2685 | X ±1,75 Y ±1,72 Z −8,99..−3,13 | 101 |
| | model | 34,02724 (557606,5) | 67,6624 | 0,0000 | 0,0375 | −6,2685 | aynı | 63 |
| P02 | şartname | 2,59752 (42565,8) | 12,6167 | 1,2500 | 2,9808 | −6,3800 | X 0,39..2,11 Y 1,3182..3,73 Z −7,24..−5,52 | 70 |
| | model | 2,59753 (42565,9) | 12,6165 | 1,2500 | 2,9808 | −6,3800 | aynı | 34 |
| P03 | şartname | 118,3418 (1939275) | 189,963 | 0,0000 | −0,2105 | −2,8678 | X ±3,05 Y −3,56..3,05 Z −5,28..2,63 | 196 |
| | model | 118,34183 (1939275,1) | 189,9623 | 0,0000 | −0,2105 | −2,8678 | aynı | 105 |
| Montaj | şartname | 154,967 | 270,242 | 0,0210 | −0,1026 | −3,6734 | X ±3,05 Y −3,56..3,73 Z −8,99..2,63 | |
| | model | 154,9666 | 270,241 | 0,0210 | −0,1026 | −3,6734 | aynı | |

Hacim farkları %0,0001'in altında, alan farkları %0,001'in altında.

Diş fazı nokta sondalarıyla doğrulandı (küçük küp ∩ gövde: 0 = boşluk, 1 = dolu):
- **P01:** iki portta da +X yarı düzleminde d = 0,01692 + kP'de yiv boş, d + P/2'de tepe dolu; +Z yönünde d + P/4'te yiv boş (sağ el).
- **P02:** +X'te y = 1,41933 + kP'de tepe dolu, y + P/2'de yiv boş; +Z'de y + P/2 − P/4'te yiv boş. k = 7'de (y ≈ 1,84) yiv 15° çıkış konisinin içinde kaldığı için dolu çıkıyor; şartnameye göre de dolu olmalı.
- **P03 (0; 1,25) deliği:** +Y'de 0,003125 + kP'de yiv boş, +X'te 0,015625 + kP'de yiv boş. (1,25; 0) deliği −90° döndürülmüş kopyadır: +X'te yiv boş, −Y'de +P/4'te yiv boş.

Montaj girişimi: P01 × P02 13,25 mm³. Bu, şartname §7'de yazan diş bindirmesidir ("they do not mate exactly"). P01 ile P03 arasında girişim yok, yalnız temas var.

## Unsur ağaçları
**261218-029 Hava Motoru Gövdesi (P01)**
1. Gövde Profili Taslağı → Motor Gövdesi: F1 döndürme, Üst Düzlem'de (r, z) profili.
2. Arka Altıgen Taslağı → Arka Altıgen (AA 1,25): halka kesimi, altıgenle R1 arasında, z −9,1..−8,615; köşeler ±Y'de.
3. Üst Çıkıntı Taslağı → Üst Çıkıntı: yuvarlak uçlu dikdörtgen, y 0..1,72, **ayrı gövde**.
4. Üst Çıkıntı Alt Radyusu (R0,05): çıkıntı gövdesinin alt kenarları.
5. Gövde ve Üst Çıkıntı Birleşimi (Birleştir, ekle).
6. Üst Çıkıntı Üst Radyusu (R0,05): birleşik gövdede üst kenar zinciri. Ortada R0,05 doğrudan gövde yüzeyine geçiyor (yuvarlanan top).
7. Port Ekseni Düzlemi (z = −6,38) ve Port Dişi Başlangıç Düzlemi (y = 1,8142); ikisi de gizli.
8. Her port için (+X, −X) sırayla: Port Deliği ve Havşası (diş tepe konisi + 45° havşa, taban y = 1,3182) → Port Dişi Helisi (konik 1,7831°, hatve 1/18, 10 tur, sağ el, +X'ten başlar) → Port Dişi Yiv Profili → Port Dişi 1-4 NPT (süpürme kesme) → Port Taban Dolgusu (y 1,2..1,3182; tabanın altına taşan yivi doldurur, taban düz kalır).

**261218-030 Susturucu 1-4 NPT (P02)**
1. Susturucu Ekseni Düzlemi (z = −6,38) → Susturucu Profili Taslağı → Susturucu Gövdesi (F1 döndürme). Nipel diş tepe konisinde çizildi. Altıgen bölgesinde r 0,28125 silindiri ve 44,7° üst konisi var.
2. Altıgen (AA 0,5625): köşeler ±X'te, y 1,96835..2,29648.
3. Altıgen Alt Pahı (60 derece): döndürerek kesme.
4. Diş Başlangıç Düzlemi → Diş Helisi (1-4 NPT): konik, 11,87 tur, sağ el, +X'ten başlar → Nipel Dişi (1-4 NPT) (süpürme kesme).
5. Diş Çıkış Konisi (15 derece): koni + boyun yeniden dolduruluyor. Koni içi kesilmemiş olur, yiv y ≈ 1,77..1,9128'de söner.

**261218-031 Redüktör Gövdesi (P03)**
1. Gövde Profili Taslağı → Redüktör Gövdesi ve Çıkış Mili: F1 döndürme. Arka kademeli yuva profilde, şartnamedeki gibi.
2. Kaide: x ±1,75, z −4,015..−2,015, y −3,51..−2,0.
3. Ayaklar: iki kutu, y −3,56..−3,06.
4. Kama Yuvası (0,25 in): z 0,57'den uca, taban y = 0,359.
5. Dişli Delik ve Havşası: (0; 1,25), Sağ Düzlem'de profil, taban z = −0,44.
6. Delik Dişi Başlangıç Düzlemi → Delik Dişi Helisi (1-4-20 UNC) → Delik Dişi Yiv Profili → Delik Dişi (1-4-20 UNC) → Delik Taban Dolgusu.
7. Mil Ekseni → Dişli Delik Deseni (4 adet): 5. ve 6. maddedeki üç unsur, 4 × 90°.
8. Ayak Delikleri (Ø0,34).
9. Ayak Dikey Köşe Radyusları (R0,125): 8 dış köşe + 4 içbükey (kaide ucu × ayak iç yüzü).
10. Ayak Üst Kenar Radyusları (R0,125): ayak üst dış kenarları + kaide yan ve uç yüzleriyle içbükey kenarlar.

**261218-032 montaj:** üç bileşen `AddComponents3` ile birim dönüşümle eklendi ve sabitlendi. Statik montaj, mate yok.

Bütün taslaklar tam tanımlı (sgFIXED). Referans düzlem, eksen ve helisler gizli. Kontrol.Rapor3 sonuçları:
- P03: sorun yok.
- P01 ve P02: 1 sorun, "malzeme atanmamış". Şartnamede malzeme olmadığı için bu beklenen sonuç.

## Kararlar
1. **Malzeme:** P03 için şartname yalnız "iron housing" diyor, aile adı. Proje kuralına göre Gri Dökme Demir seçildi, `HM Malzeme` = "Demir (döküm)". P01 ve P02'nin malzemesi şartnamede yok, malzeme atanmadı. P02 satın alınan parça olduğu için `HM Malzeme` = "Sarf Malzeme". P01'de `HM Malzeme` = "Şartnamede belirtilmemiş".
2. **P01 üst çıkıntı:** şartname alt radyusun y = 0 düzlemine teğet olduğunu söylüyor (y 0,004..0,05 şeridi). Üst radyusun ise ortada gövdeye yuvarlanan top geçişi yaptığını söylüyor. Bu yüzden çıkıntı önce ayrı gövde olarak kuruldu: alt kenarı radyuslandı, sonra birleştirildi, üst kenar birleşik gövdede radyuslandı.
3. **Modellenmiş diş yöntemi (üç parçada aynı):**
   - Delik ya da gövde, diş tepe konisinde döndürüldü. Havşa ya da pah tam koni olarak eklendi; şartnamedeki "r 0,26484 / d 0,01117" gibi uç noktalar +X yarı düzlemindeki kesişimlerdir.
   - Yiv (kök düzü + iki 30° yanak + tepe ötesine 0,004 taşma), helis boyunca süpürülerek kesildi.
   - Helisin yönü, eli, konikliği ve başlangıç açısı her seferinde sondayla seçildi.
   - İç dişlerde taban altına taşan yiv dolgu ekstrüzyonuyla kapatıldı ("taban dişi keser").
4. **P01'in iki portu**, doğrusal desen yerine aynı işlevle iki kez kuruldu (öteleme). Faz her portun kendi yarı düzlemlerinde aynı.
5. **P03'ün dört dişli deliği** tek delik + dairesel desen (4 × 90°) olarak kuruldu. Diş, desenle birlikte döner (şartname: −90, 180, +90 döndürülmüş kopyalar).
6. **P03 ayak radyusları:**
   - Sıra: önce dikey kenarlar, sonra üst kenarlar. Bu sıra şartnamedeki küresel köşeleri ve R0,25 merkez çemberli torus yamalarını verir.
   - SolidWorks teğet yayılımı dışbükey zincirden içbükey kaide-ucu kenarlarına geçmedi. İlk denemede bu kenarlar radyussuz kaldı: V −0,0038, A +0,043.
   - Bu kenarlar seçime açıkça eklenince değerler tuttu.
7. **Dosya ve unsur adlarında** "1/4" yerine "1-4" yazıldı (dosya adında `/` olmaz).

## Kuraldan sapmalar
- **Delik Sihirbazı kullanılmadı.** Şartname dişleri belirli faz ve profille modellenmiş istiyor; Delik Sihirbazı'nın kozmetik ya da standart dişi bu geometriyi vermez. Ayak delikleri de aynı nedenle düz kesimle açıldı (Ø0,34). Kullanıcı standardı (§4 "bütün delikler Delik Sihirbazı") bu benchmark işinde uygulanmadı.
- P03'ün arka kademeli yuvası ve P01'in profili, şartnamenin F1 tarifine uymak için ana döndürme profilinde. Kullanıcı standardındaki "dolu gövde + ayrı iç çap" kuralı uygulanmadı.
- P01'de çıkıntı önce ayrı gövde olarak kuruldu, sonra birleştirildi. Bunun nedeni 2. karardaki geometri.

## Bilinen sınırlamalar / açık kalanlar
- **Yüz sayıları** şartnameden düşük: 63 / 34 / 105, şartnamede 101 / 70 / 196. SolidWorks süpürülmüş diş yüzlerini tur başına bölmeden tek yüz yapıyor; kaynaktaki bölünme kurgusu bilinmiyor. Şartnamede bu değer yalnız bilgi amaçlı.
- **Konik helis boyunca süpürmede** profil yolu izleyerek taşınıyor. Kök düzü koniye çok küçük bir açıyla oturuyor. Etkisi ölçülen V ve A'da görünmüyor.
- **P01 üst yüzü** gövdeye (r 1,72) tek noktada teğet. SolidWorks bunu hatasız kurdu.
