# Lider yanıtları (denetim_yanitlari.md "Lider soruları" S1–S12) — 2026-11-26

Bağlayıcıdır; `lider_tasarim_kararlari.md` ile çelişirse bu dosya geçerlidir.

| # | Karar |
|---|---|
| S1 | **Kabul.** Nub/uç inişi 0.9 (0.2 boşluk + 0.5 PT + 0.2 OT). `STROK` sabiti 0.9; dört parçanın durdurucusu buna göre. Orta tıkta uç ucunda Ø≈2.0 dur bileziği önerin uygulanır. Gerçek D2F ölçülünce kesinleşir (raporda belirtilecek). |
| S2 | **(a) uygulanır:** Dupont/USB çentiğinin payı 0.3 → 0.15 (4'lü gövde 10.16 × 2.54 nominal, Dupont gövde toleransı küçük). Ortaya çıkan et ≈0.6 kabul (kural 0.8'den sapma; insert düşük sıcaklıkta yavaş basılır notu). Denetim satırı eşiği bu kule için ≥ 0.55 "lider sapması" etiketiyle. Kullanıcı kararı (4 × ısıl insert) korunur. |
| S3 | **Kabul.** Kablo çıkışı merkezi y ≥ 4.65; alt teğet birleşim çizgisinde, yalnız üst kabukta yarım-açık yuva (alt kabuk düz kalır). Kablo en çok Ø4.3. |
| S4 | **Tümünden pencere 21.4 × 19.1** (lens karttan asılı, tabana oturmaz). Cep + 12 × 10 geçiş, LM19-LSI çizimiyle doğrulanınca revizyon. Raporda "doğrulanmadı". |
| S5 | **Onay.** ISO 7046-1 / DIN 965 H; ön iki vida M2×16, arka iki vida M2×10. |
| S6 | **Onay.** Modelde Ø1.8, baskı sonrası Ø1.7 matkap notu. |
| S7 | **Onay.** Saplama Ø3.40, 2.2 sokma, iki dayama omzu, tek parça aks. |
| S8 | **Tek parça kalsın**, kökte R0.4. Ayrı çelik uç yalnız raporda öneri. |
| S9 | Kullanıcı şu an ulaşılamaz: **avuç/pençe varsayımı** (önden 49.2 / 67.0) ile modellenir; raporda kullanıcıya sorulacak. |
| S10 | **Onay** (İSTİSNA 3: radyuslar kabuktan önce; SAPMA 1: pencereler/yarık ek gövdelerden önce). Parça notlarına "Kuraldan sapmalar" olarak yazılır. |
| S11 | **Onay.** R12 → sıra değişimi → R10 → R8 → dur ve lidere bildir. |
| S12 | **Onay.** Yan tuş pencere alt kenarı temaslı dinlenme dayanağı. |

## Ek kararlar — 2026-11-26 (modelleme turu 1 sonrası)

| # | Karar |
|---|---|
| S13 (DG6) | R12/R10/R8 SW'de kurulamadı (iki sırada da; kardeş proje de bağımsız doğruladı). **SirtR = 7.5, teğet yayılım kapalı** dene; uçlarda beklenmeyen yüz/hata varsa **SirtR = 7** (bu projede R7 + DG7 R6 + Kabuk kanıtlı: Et 2.0 hacim 27 897, Et 1.6 22 518.6). Seçilen değerle `olcu_uret.py` (R12Tam → genel SirtR eşi) ve `denetle.py` yeniden çalıştırılır; menteşe kulakları yeni yüzeye göre; 0 KALDI hedef. R7'nin altına inilmez; olmazsa dur. |
| S14 | Şartname DG6 seçim ölçütü "2 kenar" → "10 kenar / 2 zincir" (yüz sınırlarında bölünme). |
| S15 | Yan Tuş Y7 pim deliği "tümünden" kabul (geometri kör 9.3 ile aynı; skill boydan boya kuralı). |
| S16 | Tek gövdeli parçalarda gövde adı parça adı olur (Tekerlek, DPI Tuşu …). Yan Tuş'a `Strok`, `PlungerBosluk` global değişkenleri eklenir ve durdurucu/nub ölçüleri denkleme bağlanır. |

## Ek kararlar — 2026-11-26 (düzeltme turu 3 sonrası)

| # | Karar |
|---|---|
| S17 | **Onay.** Menteşe pimi kulak 2 tutunma eşiği 1.2 → 1.0 (uç konisi eti ≥ 0.3 ile en çok 1.16 olabiliyor; kulak 1'de 2.0 tutunma var, pim Ø1.75 × 11.5). |
| S18 | **Onay.** Arka insert delikleri kör 3.5 (3.6 tepe etini 0.739'a düşürüyordu); kule yükseltilmez. Ön kule çentik üstü 0.80 mm² çıkıntı olduğu gibi kalır, raporda "baskıdan sonra bak" notu. |
| S19 | **Onay.** Yan Tuş'a kabuk içinde kalan 1.2 × 0.6 "Sol Tuş Boşluk Pahı"; Sol Tuş kesilmez (görünür yüz, Sağ Tuş aynası). |
| S20 | **Kullanıcı kararı (2026-11-26):** tutuş biçimi **pençe**. S9 varsayımı (önden 49.2 / 67.0) kesinleşti; yan tuş yerleşimi değişmez. |
