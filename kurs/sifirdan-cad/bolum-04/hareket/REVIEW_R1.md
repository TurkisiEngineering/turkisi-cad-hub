KARAR: APPROVED
# Kinematik inceleme · mengene-hareket · r1

- Program: SolidCraft 0.53.0 (program kartı durumu: draft)
- Model: [hareket-r1.sc](hareket-r1.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) r1
- Tarih: 2026-12-17
- Hazırlayan: design-reviewer

Onay, kaynak geometrisiyle ideal mafsal hareketinin gösterimini kapsar. **95° konumunda mil kör yuvanın dibini 9.78 mm geçiyor.** Gerçek strok ve çarpışmasız hareket onaylanmadı.

## R1

REQUEST.md, kaynak §3–6 ve DESIGN_SPEC §2. İki dosyayı ayrı başsız MCP oturumlarında yeniden açtım. Hareketli belgenin SHA-256 özeti önce ve sonra DA56010E23899E0BE1B240E09F8BE2440AF8DE42A0FB25E4B5449E4EAC7CAF1D.

[Kaynak](review-source.json) ile [kapalı belge](review-measure.json) karşılaştırmasında 13 gövdeden her birinin yüz ve kenar sayısı aynı. En büyük mutlak hacim farkı 1.46×10⁻¹¹ mm³, alan farkı 5.46×10⁻¹² mm². İlk 172 özelliğin sıra, ad, tür ve kimlikleri aynı. Eklenen 13 özellik gövde aktarımları. [Bileşen listesinde](review-component.list.json) 13 ayrı bileşende birer gövde var. V0–V5 geçti.

## R2

§3 ve kaynak §2, §5. [Eklem listesi](review-joints.json) ile [hareket girişleri](review-motion.list.json) incelendi. J1 tek sürücü, P01 zemine bağlı. G1 ile P02 sabit, G2 ile H4 silindiri izliyor. G3–G7 ile iki rondela, iki somun ve H1 kolu birlikte takip ediyor.

| Eksen | İlişki | Bileşenler | Ölçülen kapalı Y,Z (mm) |
|---|---|---|---|
| A | J2 | P02/P03 | 55.4228, −41.148 |
| B | J3 | P03/P04 | 55.4228, −9.398 |
| C1 | J6 | P05/P04 | 87.1728, −9.398 |
| C2 | J7 | P05/P06 | 87.1728, −9.398 |
| D | J1 | P02/P05 | 23.6728, −9.398 |
| T | J4 | P01/P07 | 61.976, −96.774 |
| TC | J5 | P07/P06 | eksen (0, 0.277081309, 0.960846475) |

141 konumda motion.play sonrasında [joint.list](review-solve.json) çelişki, hata veya serbest zincir döndürmedi. 35. adımda mafsal çiftleri arasında en büyük merkez farkı 3.18×10⁻⁹ mm, tüm çevrimde 1.23×10⁻⁸ mm altında. Rijit çiftlerin konum vektörü farkı 1.59×10⁻¹⁴ mm altında. P06 ve P07 yerel Z birim vektörleri arasındaki fark 1.30×10⁻¹⁶ altında.

## R3

§4–5 ve kaynak §5, §7. [141 pozun dönüşümlerini](review-track.json) motion.export ile aldım. Pim ve delik merkezlerini bileşen konumlarına taşıyıp AB ve DC doğrultularını, TC uzunluğunu ölçtüm. 10–70 adımlarında açılış ile 140–80 adımlarında kapanış karşılaştırıldığında aynı yoldaki en büyük P03 açı farkı 4.84×10⁻⁸° altında. Başlangıç ve açık bekleme aralıkları ayrı tutuldu.

| Adım | P03 ° | P05 ° | TC mm | Kör dip aralığı mm |
|---|---:|---:|---:|---:|
| 0 | 0.0000 | 0.0000 | 90.93648 | +45.53652 |
| 35 | 35.2061 | 36.2367 | 51.48582 | +6.08586 |
| 70 | 95.0000 | 54.6490 | 35.61826 | −9.78170 |
| 105 | 59.7939 | 44.3417 | 43.57767 | −1.82229 |
| 140 | 0.0000 | 0.0000 | 90.93648 | +45.53652 |

## Karşı test

Mafsal çözücüsü kör yuvanın fiziksel sınırını gözden kaçırabilir. [P06](review-P06.json) F87:side:l1 arka uç merkezinden [P07](review-P07.json) F110:bottom dip merkezini çıkardım. Her konumda bu farkın P07 ile dönen dip normalindeki bileşenini aldım. [Tam çevrimin](review-track-values.json) 42. adımında +0.23529, 43. adımında −0.47801 mm ölçtüm. Doğrusal ara hesapla temas yaklaşık 53.28°'de başlıyor. [İkinci çalışmada](review-track53-values.json) 53°'de en az +0.07856 mm kaldı. Bu kontrol yalnız bu iki yüzü kapsar.

## Ölçüm farkı

[Bağımsız ölçümler](rechecked-r1.json) kaydedildikten sonra measured-r1.json, VERIFY_R1.md ve MODEL_LOG.md ile karşılaştırdım. Aşağıda önce doğrulama, sonra bağımsız ölçüm yazılıdır.

| Satır | Doğrulama | İnceleme | Açıklama |
|---|---:|---:|---|
| D1 | 95.00000000095 | 94.99999999775 | AB başlangıç dönüşümü, derece |
| D2 | 4.04132×10⁻⁹ | 8.45137×10⁻¹⁰ | AB başlangıç dönüşümü, derece |
| D3 | 6.39242×10⁻⁹ | 3.19624×10⁻⁹ | Kapalı B merkezinin dünya konumu, derece |
| D11 | 54.64899581279516 | 54.648995812795164 | DC merkezlerinin son basamakları, derece |
| D12 | −55.318220089970815 | −55.31822008997015 | Başlangıç TC ölçümü, mm |
| D13 | 0 | 7.81597×10⁻¹³ | Başlangıç TC ölçümü, mm |

D1–D3 farkını yeniden ürettim. body_topology ile gelen P03 merkezi kayıtlı dünya konumunda. Buna kayıtlı dönüşümü tekrar uygulamak 3.1962×10⁻⁹° ekliyor. Bu yüzden D3'ü doğrudan merkezlerden, D1–D2'yi kayıtlı dönüşümü tersine çevirip yerel B noktasına hareket dönüşümü uygulayarak aldım. D11–D13 için motion.play ve kayıtlı ilk konum yerine motion.export 0. adımından itibaren yüz merkezlerinden ölçtüm. Yeniden çözümden doğan farklar 10⁻¹² mm ve 10⁻¹³° altında. Altı fark da ilgili ±0.05 sınırı içinde. Diğer 13 satır aynı.

## Görünümler ve GIF

[İzometrik](views/hareket-r1-izo.png) · [Mil](views/hareket-r1-kesit-x0.png) · [Kol](views/hareket-r1-kesit-y55.4228.png) · [Mafsal](views/hareket-r1-kesit-z-9.398.png)

Üç GIF dosyasını ayrıca açıp 120'şer kareyi çözdüm. Her biri 1080 × 760, 6.36 saniye ve sürekli döngülü. [Kare karşılaştırması](review-gifs.png) sırasıyla mengene-53.gif, mengene-95.gif ve mengene-sade.gif için başlangıç, açılma, tepe ve dönüş sonunu gösterir. Son kareden ilk kareye geçiş kapanışı tamamlıyor. 95° açıklamalı sürümde girişim uyarısı yer alıyor.

## Yeniden ölçüm

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Açık P03 açısı | 95 | ±0.05 | 95.00 | 0.00 | derece | GEÇTİ | motion.export 70. adım, P02 ve P03 delik merkezlerinin AB yön açısı |
| D2 | Geri dönüş P03 açısı | 0 | ±0.05 | 0.00 | 0.00 | derece | GEÇTİ | motion.export 140. adım, P02 ve P03 delik merkezlerinin AB yön açısı |
| D3 | Başlangıç P03 açısı | 0 | ±0.05 | 0.00 | 0.00 | derece | GEÇTİ | body_topology kayıtlı P03 ve P02 silindir merkezleri AB açısı |
| D4 | Döner ilişki | 6 | 0 | 6 | 0 | adet | GEÇTİ | joint.list etkin revolute ve component.list taşıyıcı eşleşmesi |
| D5 | Kızak ilişkisi | 1 | 0 | 1 | 0 | adet | GEÇTİ | joint.list etkin slider ve component.list taşıyıcı eşleşmesi |
| D6 | Bağımsız giriş | 1 | 0 | 1 | 0 | adet | GEÇTİ | motion.list tek J1 sürücüsü ve 141 çözülen poz |
| D7 | Serbest zincir | 0 | 0 | 0 | 0 | adet | GEÇTİ | motion.play sonrası joint.list floating, 141 adımda en büyük adet |
| D8 | Çelişkili ilişki | 0 | 0 | 0 | 0 | adet | GEÇTİ | motion.play sonrası joint.list conflicts, 141 adımda en büyük adet |
| D9 | Rijit bağlı ikincil gövdeler | 7 | 0 | 7 | 0 | adet | GEÇTİ | joint.list etkin rigid ve component.list taşıyıcı eşleşmesi |
| D10 | Sabit taban grubu | 1 | 0 | 1 | 0 | adet | GEÇTİ | component.list grounded ve P01 ile P02 sabit bağlantısı |
| D11 | Açık pozda P05 açısı | 54.6489958 | ±0.05 | 54.65 | 0.00 | derece | GEÇTİ | P05 üst ve P02 alt mafsalları DC yön açısı, adım 70 |
| D12 | Açık pozda mil yer değiştirmesi | -55.3182201 | ±0.05 | -55.32 | 0.00 | mm | GEÇTİ | P06 pim ve P07 muylu merkezleri arası uzunluk farkı, adım 70 ve 0 |
| D13 | Geri dönüşte mil yer değiştirmesi | 0 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | P06 pim ve P07 muylu merkezleri arası uzunluk farkı, adım 140 ve 0 |
| V0 | katı sayısı | 13 | 0 | 13 | 0 | adet | GEÇTİ | measure kapalı konum gövdeleri |
| V1 | hacim | 394492.6 | ±2108.583 | 394528.3 | 35.7 | mm³ | GEÇTİ | measure gövde hacimleri toplamı |
| V2 | sınır kutusu X | -40.67556..40.67556 | ±0.127 | -40.68..40.68 | 0.00 / 0.00 | mm | GEÇTİ | measure min ve maks X |
| V3 | sınır kutusu Y | 0..107.3277 | ±0.127 | 0.00..107.33 | 0.00 / 0.00 | mm | GEÇTİ | measure min ve maks Y |
| V4 | sınır kutusu Z | -206.51216..94.234 | ±0.127 | -206.51..94.23 | 0.00 / 0.00 | mm | GEÇTİ | measure min ve maks Z |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | measure kapalı tek kabuk ve inspect_design hatasız tarihçe |

Sonuç: 19 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.
