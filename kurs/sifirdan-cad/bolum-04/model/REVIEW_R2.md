KARAR: APPROVED
# Tasarım incelemesi · pnomatik-mengene · r2

- Program: SolidCraft 0.53.0 (program kartı durumu: draft)
- Model: [mengene-r2.sc](mengene-r2.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) r2
- Tarih: 2026-12-17
- Hazırlayan: design-reviewer

Onay, kapalı konumdaki montajın boyutsal kabulüne ve §4.2 faz sınırına ilişkindir. Arka dişlerin düzlükleri ve profil açısı kaynak değerlerinden farklıdır. H1 merkez sapması ve temaslar R5 ve R6'da açıklanmıştır. Üretim ve hareket kapsam dışıdır.

## R1

REQUEST.md, §1–3 ve §6. Git 83e5f745. MODEL_LOG.md içinde SolidCraft MCP ile ilk 66 grup ve revizyon adımları bulunuyor. Yeni başsız MCP oturumunda kayıtlı dosyayı açtım. SHA-256 BEB8055F2A110931B7194FF3F33C9EC3B9DC75DB4E05827AA02ECA6AEE75885E. inspect_design 172 etkin özellikte uyarı veya hata bildirmedi. V0–V5 ve [ham ölçüm](rev2-raw.json) 11 tipte 13 ayrı kapalı tek kabuklu katı veriyor. Z uçlarından uzunluk 300.745982 mm, toplam hacim 394528.303233 mm³, toplam yüzey alanı 126475.164796 mm², hacim ağırlıklı merkez (0.182683,46.619510,−99.839628) mm. +Y yukarı, +Z çatal yönü, taban Y=0 ve ön yüz Z=0.

## R2

§4 P01–P02. [Taban](rev2-P01.json) 72.7456 × 107.188 mm. D91–92 için her silindir yüz alanını yay uzunluğuna böldüm. İki gövdede de geçiş boyu 3.0988 mm. Z=−9.652 ve −41.402 mm satırlarının ikisinde de P01 yarım yayları X=±22.606 ve ±22.6822 mm, P02 eksenleri ±22.6822 mm, çapların tamamı 8.636 mm. Aralıklar X boyunca 45.2882 ve 45.3644 mm, Z boyunca 31.75 mm. P01 iç/dış büküm merkezleri sağda (31.75,4.6228) ve (33.3248,3.048) mm. İki yatak deliği R3.9878. [P02](rev2-P02.json) bükümleri R6.096 ve R6.1468. R4.826 eğik disk +X tarafında ve ekseni (0.85777,−0.40838,−0.31219).

## R3

§4 P03–P05. [Çatal](rev2-P03.json) açık, altı Y=45.4279, uç Z=90.58148 mm. İç düzlemler arası 10.2108 mm. Üç noktadan geçen yaylar arasında 59.719983 mm, hedeften +0.004583 mm. Kör dipler X=−1.59512 ve −3.19024 mm. [P04](rev2-P04.json) üst oyuk R7.874, tepe Y=96.3168, alt dudak R0.762 geçişli, iç yüz düzleştirilmiş. [P05](rev2-P05.json) iki şeridi ve iki birleşik pimiyle tek kabuk. Pim başları ve kademeler Z=−9.398 kesitinde görünüyor.

## R4

§4 P06–P07 ve DESIGN_SPEC §4.2. [Mil](rev2-P06.json) ve [yuva](rev2-P07.json) çapı 15.999968 mm. Eksen eğimi atan2(0.277081309,0.960846475)=16.086085°. Mil uç düzlemleri arası 6.2992 mm. Tüp kesitinde iki T, iki anahtar deliği oluğu var. Muylular R3.937, üç gömme baş R3.50012, ön port silindiri R4.27736, iki arka matkap deliği R3.32232.

**RV1-01 kapandı.** Üst portun +X yönünde k=22 kökü h=20.959793 ile 20.995654 mm arasında. Orta değer 20.977723 mm, hedeften −0.000493 mm. 20.9274156–21.0290156 mm aralığında. Komşu köklere adımlar 0.94074075 ve 0.94074075 mm. Birinci turdaki yaklaşık 0.364 mm faz kayması giderilmiş. İki porttaki kök ve tepe yarıçapları aşağıda verilen seviyelerde konik tarifi izliyor.

SolidCraft view.pick ile her port için 790 ışın kullandım. Eksenel adım 0.005 mm. Kesit düzlemi W=−3.9173 inç. [Üst portta](rev2-port0.json) +U, [eğik portta](rev2-port1.json) (U+V)/√2 yönünde taradım. Her yüz boyunca h ve r değerlerine ayrı doğru uydurup kesişimlerden düzlük uçlarını belirledim. Son basamaklar bu hesabın çıktısıdır. Hedef yarıçaplar §4.2 formülünden, genişlik hedefi 0.9407398/8=0.117592475 mm. Giriş pahı ve dip omzu örnekleme dışında. Tüm uzunluklar mm.

| Port ve yüz | h başlangıç | h bitiş | h orta | R ölçülen | R hedef | ΔR | Düzlük | Δ genişlik | Açı ° |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Üst kök | 20.019052 | 20.054913 | 20.036982 | 5.195606 | 5.197247 | -0.001641 | 0.035861 | -0.081731 | 57.782 |
| Üst tepe | 20.391339 | 20.610152 | 20.500745 | 4.589354 | 4.589384 | -0.000030 | 0.218813 | +0.101220 | 57.782 |
| Üst kök | 20.959793 | 20.995654 | 20.977723 | 5.226364 | 5.226531 | -0.000168 | 0.035861 | -0.081731 | 57.782 |
| Üst tepe | 21.332880 | 21.550064 | 21.441472 | 4.618636 | 4.618668 | -0.000032 | 0.217184 | +0.099591 | 57.782 |
| Üst kök | 21.900533 | 21.936394 | 21.918464 | 5.257121 | 5.255816 | +0.001305 | 0.035861 | -0.081731 | 57.782 |
| Üst tepe | 22.274421 | 22.489976 | 22.382199 | 4.647918 | 4.647952 | -0.000034 | 0.215555 | +0.097963 | 57.782 |
| Üst kök | 22.841274 | 22.877135 | 22.859205 | 5.287879 | 5.285101 | +0.002779 | 0.035861 | -0.081731 | 57.782 |
| Üst tepe | 23.215962 | 23.429889 | 23.322926 | 4.677200 | 4.677236 | -0.000036 | 0.213926 | +0.096334 | 57.782 |
| Eğik kök | 20.019052 | 20.054913 | 20.036982 | 5.195606 | 5.197247 | -0.001641 | 0.035861 | -0.081731 | 57.782 |
| Eğik tepe | 20.391339 | 20.610152 | 20.500745 | 4.589354 | 4.589384 | -0.000030 | 0.218813 | +0.101220 | 57.782 |
| Eğik kök | 20.959793 | 20.995654 | 20.977723 | 5.226364 | 5.226531 | -0.000168 | 0.035861 | -0.081731 | 57.782 |
| Eğik tepe | 21.332880 | 21.550064 | 21.441472 | 4.618636 | 4.618668 | -0.000032 | 0.217184 | +0.099591 | 57.782 |
| Eğik kök | 21.900533 | 21.936394 | 21.918464 | 5.257121 | 5.255816 | +0.001305 | 0.035861 | -0.081731 | 57.782 |
| Eğik tepe | 22.274421 | 22.489976 | 22.382199 | 4.647918 | 4.647952 | -0.000034 | 0.215555 | +0.097963 | 57.782 |
| Eğik kök | 22.841274 | 22.877135 | 22.859205 | 5.287879 | 5.285101 | +0.002779 | 0.035861 | -0.081731 | 57.782 |
| Eğik tepe | 23.215962 | 23.429889 | 23.322926 | 4.677200 | 4.677236 | -0.000036 | 0.213926 | +0.096334 | 57.782 |

Profil açısı yaklaşık 57.78° ve 60° hedeften −2.22° sapıyor. Diş kökü düzlüğü daha dar, tepesi daha geniş. Tepe konisi yaklaşık 1.783°. Tam diş profili eşdeğerliği onaylanmadı. §4.2 yalnızca üst portun fazına yerel kabul aralığı tanımlıyor. Diğer farklara bu toleransı uygulamadım.

## R5

§4 H1–H4 ve §5–7. [H1](rev2-H1.json) ekseni X=0, Z=81.534 mm, altıgen baş altta Y=31.1277 mm. Sağ heliste 75 ve 78 kenarları ardışık iki yarım turda 1.5875 mm ilerliyor. +X kesitinde 668 ve 669 kenarları R3.73126 kökte 0.198438 mm, R4.7625 tepede 0.198290 mm düzlük veriyor. Kök orta Y=50.47742 mm. Üst ve alt rondelalar Y=65.4177 ve 45.4279 mm düzlemlerinde birbirine bakan etekler taşıyor. İki somun iki yandan pahlı, düz delik R3.90144. H4 yedi tepeli ve alyan yuvalı.

Kaynak H1 merkezi X=+0.73152 ±0.508 mm. Ölçülen −0.001964, fark −0.733484 mm ile tolerans dışında. DESIGN_SPEC §5.1'deki gerekçe uyarınca ayrı kaydedildi, geçti sayılmadı. Vida ekseni korunmuş.

## R6

§2 ve §5. Kesitlerde açık ara mafsal, kör mil yuvası ve boş montaj delikleri bulunuyor. Piston, conta, iç hava kanalları ve kauçuk uç eklenmemiş. [Bağımsız inspect.interference](rev2-int.json) 13 gövdeyi taradı, atlanan aday yok. Beş sonuç contacts-r2.json ile eşit.

| Çift | Ölçülen mm³ | Kaynak mm³ |
|---|---:|---:|
| P01/P02 | 0.740518 | 0.74 |
| P04/P05 | 6.043410 | 6.04 |
| P07/H4 | 67.213983 | 67.2 |
| H1/H3-a | 45.567403 | 701.1 |
| H1/H3-b | 45.567400 | 38.4 |

Üst somunun 689.484054 mm³ hacmi, kaynakta verilen 701.1 mm³ kesişimi olanaksız kılıyor. Alt somunda +7.1674 mm³ fark var. §5.1 uyarınca tanısal.

## Karşı test

Hacimleri koruyacak eksen kaymalarını aradım. P02/P03, P03/P04, P05 alt ve P05 üst ile P06 silindirlerinin YZ eksenlerini her gövdede ayrı okudum. Sırasıyla (55.4228,−41.148), (55.4228,−9.398), (23.6728,−9.398), (87.1728,−9.398) mm. P02 piminde radyal boşluk 4.8006−3.2131=1.5875 mm, P05 alt ve üstte sıfır. Muylularda 3.9878−3.937=0.0508 mm. D97'nin yakalayamayacağı faz kaymasını ayrıca R4 kesitiyle sınadım.

## Ölçüm farkı

[Bağımsız 104 ölçüm](rechecked-r2.json) tam hassasiyette measured-r2.json ile aynı. Yeniden sorgulanan 11 değişmemiş gövdede yüz ve kenar verileri de ilk revizyonla aynı. P07 ve H1 için ayrı kesit ve kenar ölçümleri yukarıda.

[İzometrik](views/mengene-r2-izo.png) · [X](views/mengene-r2-kesit-x0.png) · [Y](views/mengene-r2-kesit-y55.4228.png) · [Z](views/mengene-r2-kesit-z-9.398.png) · [Tüp](views/mengene-r2-kesit-z-150.png)

## Yeniden ölçüm

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | P01 hacim | 50098.6 | ±0.5% | 50098.5 | -0.1 | mm³ | GEÇTİ | P01 measure hacmi |
| D2 | P01 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | P01 measure merkez X |
| D3 | P01 merkez Y | 16.58874 | ±0.508 | 16.59 | 0.00 | mm | GEÇTİ | P01 measure merkez Y |
| D4 | P01 merkez Z | -63.26124 | ±0.508 | -63.26 | 0.00 | mm | GEÇTİ | P01 measure merkez Z |
| D5 | P01 sınır X | -36.3728..36.3728 | ±0.127 | -36.37..36.37 | 0.00 / 0.00 | mm | GEÇTİ | P01 measure sınırları X |
| D6 | P01 sınır Y | 0..72.39 | ±0.127 | 0.00..72.39 | 0.00 / 0.00 | mm | GEÇTİ | P01 measure sınırları Y |
| D7 | P01 sınır Z | -107.188..0 | ±0.127 | -107.19..0.00 | 0.00 / 0.00 | mm | GEÇTİ | P01 measure sınırları Z |
| D8 | P02 hacim | 20667.8 | ±0.5% | 20667.8 | 0.0 | mm³ | GEÇTİ | P02 measure hacmi |
| D9 | P02 merkez X | 0.01778 | ±0.508 | 0.02 | 0.00 | mm | GEÇTİ | P02 measure merkez X |
| D10 | P02 merkez Y | 21.74494 | ±0.508 | 21.74 | 0.00 | mm | GEÇTİ | P02 measure merkez Y |
| D11 | P02 merkez Z | -27.87396 | ±0.508 | -27.87 | 0.00 | mm | GEÇTİ | P02 measure merkez Z |
| D12 | P02 sınır X | -32.1945..32.1945 | ±0.127 | -32.19..32.19 | 0.00 / 0.00 | mm | GEÇTİ | P02 measure sınırları X |
| D13 | P02 sınır Y | 3.0988..64.0588 | ±0.127 | 3.10..64.06 | 0.00 / 0.00 | mm | GEÇTİ | P02 measure sınırları Y |
| D14 | P02 sınır Z | -49.784..1.016 | ±0.127 | -49.78..1.02 | 0.00 / 0.00 | mm | GEÇTİ | P02 measure sınırları Z |
| D15 | P03 hacim | 21748.6 | ±0.5% | 21749.9 | 1.3 | mm³ | GEÇTİ | P03 measure hacmi |
| D16 | P03 merkez X | -0.00254 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | P03 measure merkez X |
| D17 | P03 merkez Y | 55.4228 | ±0.508 | 55.42 | 0.00 | mm | GEÇTİ | P03 measure merkez Y |
| D18 | P03 merkez Z | 23.89124 | ±0.508 | 23.89 | 0.00 | mm | GEÇTİ | P03 measure merkez Z |
| D19 | P03 sınır X | -9.1059..9.1059 | ±0.127 | -9.11..9.11 | 0.00 / 0.00 | mm | GEÇTİ | P03 measure sınırları X |
| D20 | P03 sınır Y | 42.7228..68.1228 | ±0.127 | 42.72..68.12 | 0.00 / 0.00 | mm | GEÇTİ | P03 measure sınırları Y |
| D21 | P03 sınır Z | -49.8602..90.58148 | ±0.127 | -49.86..90.58 | 0.00 / 0.00 | mm | GEÇTİ | P03 measure sınırları Z |
| D22 | P04 hacim | 5148.1 | ±0.5% | 5148.0 | -0.1 | mm³ | GEÇTİ | P04 measure hacmi |
| D23 | P04 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | P04 measure merkez X |
| D24 | P04 merkez Y | 72.65416 | ±0.508 | 72.66 | 0.00 | mm | GEÇTİ | P04 measure merkez Y |
| D25 | P04 merkez Z | -6.30682 | ±0.508 | -6.31 | 0.00 | mm | GEÇTİ | P04 measure merkez Z |
| D26 | P04 sınır X | -7.2771..7.2771 | ±0.127 | -7.28..7.28 | 0.00 / 0.00 | mm | GEÇTİ | P04 measure sınırları X |
| D27 | P04 sınır Y | 47.5488..96.3168 | ±0.127 | 47.55..96.32 | 0.00 / 0.00 | mm | GEÇTİ | P04 measure sınırları Y |
| D28 | P04 sınır Z | -17.272..6.4008 | ±0.127 | -17.27..6.40 | 0.00 / 0.00 | mm | GEÇTİ | P04 measure sınırları Z |
| D29 | P05 hacim | 9456.3 | ±0.5% | 9456.4 | 0.1 | mm³ | GEÇTİ | P05 measure hacmi |
| D30 | P05 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | P05 measure merkez X |
| D31 | P05 merkez Y | 57.75706 | ±0.508 | 57.76 | 0.00 | mm | GEÇTİ | P05 measure merkez Y |
| D32 | P05 merkez Z | -9.398 | ±0.508 | -9.40 | 0.00 | mm | GEÇTİ | P05 measure merkez Z |
| D33 | P05 sınır X | -13.462..13.462 | ±0.127 | -13.46..13.46 | 0.00 / 0.00 | mm | GEÇTİ | P05 measure sınırları X |
| D34 | P05 sınır Y | 15.7988..95.0468 | ±0.127 | 15.80..95.05 | 0.00 / 0.00 | mm | GEÇTİ | P05 measure sınırları Y |
| D35 | P05 sınır Z | -17.272..-1.524 | ±0.127 | -17.27..-1.52 | 0.00 / 0.00 | mm | GEÇTİ | P05 measure sınırları Z |
| D36 | P06 hacim | 22422.3 | ±0.5% | 22422.3 | 0.0 | mm³ | GEÇTİ | P06 measure hacmi |
| D37 | P06 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | P06 measure merkez X |
| D38 | P06 merkez Y | 69.6722 | ±0.508 | 69.67 | 0.00 | mm | GEÇTİ | P06 measure merkez Y |
| D39 | P06 merkez Z | -70.08622 | ±0.508 | -70.09 | 0.00 | mm | GEÇTİ | P06 measure merkez Z |
| D40 | P06 sınır X | -8.001..8.001 | ±0.127 | -8.00..8.00 | 0.00 / 0.00 | mm | GEÇTİ | P06 measure sınırları X |
| D41 | P06 sınır Y | 46.2153..94.81058 | ±0.127 | 46.22..94.81 | 0.00 / 0.00 | mm | GEÇTİ | P06 measure sınırları Y |
| D42 | P06 sınır Z | -136.78408..-1.41732 | ±0.127 | -136.78..-1.42 | 0.00 / 0.00 | mm | GEÇTİ | P06 measure sınırları Z |
| D43 | P07 hacim | 255876.1 | ±0.5% | 255921.7 | 45.6 | mm³ | GEÇTİ | P07 measure hacmi |
| D44 | P07 merkez X | 0.28194 | ±0.508 | 0.28 | 0.00 | mm | GEÇTİ | P07 measure merkez X |
| D45 | P07 merkez Y | 50.2666 | ±0.508 | 50.27 | 0.00 | mm | GEÇTİ | P07 measure merkez Y |
| D46 | P07 merkez Z | -137.23366 | ±0.508 | -137.23 | 0.00 | mm | GEÇTİ | P07 measure merkez Z |
| D47 | P07 sınır X | -40.67556..40.67556 | ±0.127 | -40.68..40.68 | 0.00 / 0.00 | mm | GEÇTİ | P07 measure sınırları X |
| D48 | P07 sınır Y | 13.59154..91.31808 | ±0.127 | 13.59..91.32 | 0.00 / 0.00 | mm | GEÇTİ | P07 measure sınırları Y |
| D49 | P07 sınır Z | -206.51216..-75.97902 | ±0.127 | -206.51..-75.98 | 0.00 / 0.00 | mm | GEÇTİ | P07 measure sınırları Z |
| D50 | H1 hacim | 5103.2 | ±2% | 5091.7 | -11.5 | mm³ | GEÇTİ | H1 measure hacmi |
| D51 | H1 merkez Y | 63.95466 | ±0.508 | 64.02 | 0.07 | mm | GEÇTİ | H1 measure merkez Y |
| D52 | H1 merkez Z | 81.73974 | ±0.508 | 81.54 | -0.20 | mm | GEÇTİ | H1 measure merkez Z |
| D53 | H1 sınır X | -7.112..7.112 | ±0.127 | -7.11..7.11 | 0.00 / 0.00 | mm | GEÇTİ | H1 measure sınırları X |
| D54 | H1 sınır Y | 31.1277..107.3277 | ±0.127 | 31.13..107.33 | 0.00 / 0.00 | mm | GEÇTİ | H1 measure sınırları Y |
| D55 | H1 sınır Z | 73.32218..89.74582 | ±0.127 | 73.32..89.75 | 0.00 / 0.00 | mm | GEÇTİ | H1 measure sınırları Z |
| D56 | H2-a hacim | 1053.0 | ±2% | 1053.1 | 0.1 | mm³ | GEÇTİ | H2-a measure hacmi |
| D57 | H2-a merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | H2-a measure merkez X |
| D58 | H2-a merkez Y | 66.34226 | ±0.508 | 66.34 | 0.00 | mm | GEÇTİ | H2-a measure merkez Y |
| D59 | H2-a merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | H2-a measure merkez Z |
| D60 | H2-a sınır X | -11.90752..11.90752 | ±0.127 | -11.91..11.91 | 0.00 / 0.00 | mm | GEÇTİ | H2-a measure sınırları X |
| D61 | H2-a sınır Y | 63.0047..67.7799 | ±0.127 | 63.00..67.78 | 0.00 / 0.00 | mm | GEÇTİ | H2-a measure sınırları Y |
| D62 | H2-a sınır Z | 68.834..94.234 | ±0.127 | 68.83..94.23 | 0.00 / 0.00 | mm | GEÇTİ | H2-a measure sınırları Z |
| D63 | H2-b hacim | 1053.0 | ±2% | 1053.1 | 0.1 | mm³ | GEÇTİ | H2-b measure hacmi |
| D64 | H2-b merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | H2-b measure merkez X |
| D65 | H2-b merkez Y | 44.50334 | ±0.508 | 44.50 | 0.00 | mm | GEÇTİ | H2-b measure merkez Y |
| D66 | H2-b merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | H2-b measure merkez Z |
| D67 | H2-b sınır X | -11.90752..11.90752 | ±0.127 | -11.91..11.91 | 0.00 / 0.00 | mm | GEÇTİ | H2-b measure sınırları X |
| D68 | H2-b sınır Y | 43.0657..47.8409 | ±0.127 | 43.07..47.84 | 0.00 / 0.00 | mm | GEÇTİ | H2-b measure sınırları Y |
| D69 | H2-b sınır Z | 68.834..94.234 | ±0.127 | 68.83..94.23 | 0.00 / 0.00 | mm | GEÇTİ | H2-b measure sınırları Z |
| D70 | H3-a hacim | 689.3 | ±2% | 689.5 | 0.2 | mm³ | GEÇTİ | H3-a measure hacmi |
| D71 | H3-a merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | H3-a measure merkez X |
| D72 | H3-a merkez Y | 70.5739 | ±0.508 | 70.57 | 0.00 | mm | GEÇTİ | H3-a measure merkez Y |
| D73 | H3-a merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | H3-a measure merkez Z |
| D74 | H3-a sınır X | -7.112..7.112 | ±0.127 | -7.11..7.11 | 0.00 / 0.00 | mm | GEÇTİ | H3-a measure sınırları X |
| D75 | H3-a sınır Y | 67.7799..73.3679 | ±0.127 | 67.78..73.37 | 0.00 / 0.00 | mm | GEÇTİ | H3-a measure sınırları Y |
| D76 | H3-a sınır Z | 73.32218..89.74582 | ±0.127 | 73.32..89.75 | 0.00 / 0.00 | mm | GEÇTİ | H3-a measure sınırları Z |
| D77 | H3-b hacim | 689.3 | ±2% | 689.5 | 0.2 | mm³ | GEÇTİ | H3-b measure hacmi |
| D78 | H3-b merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | H3-b measure merkez X |
| D79 | H3-b merkez Y | 40.2717 | ±0.508 | 40.27 | 0.00 | mm | GEÇTİ | H3-b measure merkez Y |
| D80 | H3-b merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | H3-b measure merkez Z |
| D81 | H3-b sınır X | -7.112..7.112 | ±0.127 | -7.11..7.11 | 0.00 / 0.00 | mm | GEÇTİ | H3-b measure sınırları X |
| D82 | H3-b sınır Y | 37.4777..43.0657 | ±0.127 | 37.48..43.07 | 0.00 / 0.00 | mm | GEÇTİ | H3-b measure sınırları Y |
| D83 | H3-b sınır Z | 73.32218..89.74582 | ±0.127 | 73.32..89.75 | 0.00 / 0.00 | mm | GEÇTİ | H3-b measure sınırları Z |
| D84 | H4 hacim | 486.9 | ±2% | 486.7 | -0.2 | mm³ | GEÇTİ | H4 measure hacmi |
| D85 | H4 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | H4 measure merkez X |
| D86 | H4 merkez Y | 84.36864 | ±0.508 | 84.37 | 0.00 | mm | GEÇTİ | H4 measure merkez Y |
| D87 | H4 merkez Z | -101.15042 | ±0.508 | -101.15 | 0.00 | mm | GEÇTİ | H4 measure merkez Z |
| D88 | H4 sınır X | -5.21462..5.21462 | ±0.127 | -5.21..5.21 | 0.00 / 0.00 | mm | GEÇTİ | H4 measure sınırları X |
| D89 | H4 sınır Y | 79.74584..89.43848 | ±0.127 | 79.75..89.44 | 0.00 / 0.00 | mm | GEÇTİ | H4 measure sınırları Y |
| D90 | H4 sınır Z | -107.20578..-95.48114 | ±0.127 | -107.21..-95.48 | 0.00 / 0.00 | mm | GEÇTİ | H4 measure sınırları Z |
| D91 | P01 geçişli oval delik | 4 | 0 | 4 | 0 | adet | GEÇTİ | P01 body_topology R4.318 yarım silindir çiftleri, alanla tam geçiş denetimi |
| D92 | P02 flanş deliği | 4 | 0 | 4 | 0 | adet | GEÇTİ | P02 body_topology R4.318 tam silindir alanından boy kontrolü |
| D93 | P03 mafsal deliği | 2 | 0 | 2 | 0 | adet | GEÇTİ | P03 body_topology R4.8006 tam silindir alanından boy kontrolü |
| D94 | P03 kör delik | 2 | 0 | 2 | 0 | adet | GEÇTİ | P03 body_topology ortak YZ noktasındaki farklı düz dipler |
| D95 | P07 muylu | 2 | 0 | 2 | 0 | adet | GEÇTİ | P07 body_topology R3.937 muylu silindirleri |
| D96 | P07 gömme baş | 3 | 0 | 3 | 0 | adet | GEÇTİ | P07 body_topology R3.50012 gömme baş silindirleri |
| D97 | P07 arka port | 2 | 0 | 2 | 0 | adet | GEÇTİ | P07 body_topology R3.32232 arka delik silindirleri |
| D98 | H4 halka | 7 | 0 | 7 | 0 | adet | GEÇTİ | H4 body_topology +X yarı kesitte ardışık çevrim tepe noktaları |
| V0 | katı sayısı | 13 | 0 | 13 | 0 | adet | GEÇTİ | measure gövde sayısı |
| V1 | hacim | 394492.6 | ±2108.583 | 394528.3 | 35.7 | mm³ | GEÇTİ | measure hacimlerinin toplamı |
| V2 | sınır kutusu X | -40.67556..40.67556 | ±0.127 | -40.68..40.68 | 0.00 / 0.00 | mm | GEÇTİ | measure uçlarının zarfı X |
| V3 | sınır kutusu Y | 0..107.3277 | ±0.127 | 0.00..107.33 | 0.00 / 0.00 | mm | GEÇTİ | measure uçlarının zarfı Y |
| V4 | sınır kutusu Z | -206.51216..94.234 | ±0.127 | -206.51..94.23 | 0.00 / 0.00 | mm | GEÇTİ | measure uçlarının zarfı Z |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | measure kapalı, tek kabuklu pozitif hacimler ve hatasız zaman çizelgesi |

Sonuç: 104 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.
