# Denetim yanıtları: bulgu → karar (şartname sürüm 2)

> **Sürüm 3+ durumu: S1–S16 karara bağlandı (`lider_yanitlari.md`).** Aşağıdaki "Lidere soru" satırları tarihseldir; güncel değerler şartname sürüm 3.2'dedir (düzeltme turu 3, 2026-11-26: U10 kör 11.6 / pim 11.5, U9 kör 3.5, T7 dış ilmek x ±40 / z −55 … 80, tuş sırası T6 → T5, tuş kutusu y 13.276 … 38.547 / z −44.453 … 20).

Tarih 2026-11-26. Hazırlayan: tasarım alt ajanı. SolidWorks'e dokunulmadı.
Kaynak bulgular: denetçi 1 (`03 Betikler\tasarim\denetci_mekanik.py`, B/A bölümleri) ve denetçi 2 (şartname okuması). Aynı konuyu iki denetçi de bulduysa iki satır ayrı yazıldı, karar aynıdır.
Değişen dosyalar: `tasarim_sartnamesi.md` (sürüm 2), `olculer.json` (`olcu_uret.py` ile yeniden üretildi), `denetim_cikti.txt`, `gorunus.svg`, `03 Betikler\tasarim\denetle.py`, `olcu_uret.py`, `kubbe_geo.py` (tam R12 eşi `R12Tam` eklendi), `gorunus.py`.

**Karar türleri:** Düzeltildi · Kısmen (bir kısmı uygulandı, kalan kısım gerekçeyle reddedildi ya da lidere soruldu) · Lidere soru (lider kararıyla çelişiyor; uygulanmadı) · Reddedildi.

## Özet

| Karar | Adet |
|---|---|
| Düzeltildi | 31 |
| Kısmen | 10 |
| Lidere soru (uygulanmadı) | 4 |
| Reddedildi (tamamen) | 0 |
| **Toplam** | **45** |

Kısmen satırlarında reddedilen öneriler: R12 için kesit/siluet parametre ayarı (geometrik olarak olanaksız), ped çıkıntısı 2.0 / 1.6 (araştırma aralığını aşar), orta tık ucu Ø2.0 (eksen yüksekliği izin vermez), kule–kart 0.1 ön yük (yerine ayar pulu), tekerleği Ø21.5 yapmak (yerine tabanda cep).

Denetim (`denetim_cikti.txt`): **243 denetim, 238 GEÇTİ, 5 KALDI**; 5 KALDI'nın hepsi lider sorusuna bağlı (4 × [S1] durdurucu–OT, 1 × [S2] sol-arka kule). Lider kararına bağlı olmayan KALDI yok.

## Bulgu – karar tablosu

| # | Denetçi | Önem | Parça | Bulgu (kısa) | Karar | Yapılan / gerekçe | Yeni / değişen denetim |
|---|---|---|---|---|---|---|---|
| 1 | D1 (B1) | kritik | Tekerlek + EC10E | 6.0 sokma; çentik yalnız 2.85 kaymaya izin veriyor, tekerlek takılamıyor | Düzeltildi | Sokma **2.2**, saplama ucunda 0.3 pah. Takma: +X'e 2.4 kaydır, çentiğe indir, −X'e it (çentikte pay 0.45, uç ucu–SW2 0.25) | "Takma yolu" 4 satır; eski "sokma ≥ 5.0" kaldırıldı |
| 2 | D1 (B2) | kritik | Orta tık kinematiği | 0.1 çap boşluk + 6.0 sokma → 0.0167 rad; uç en çok 0.365 iner | Düzeltildi (onay **S7**) | Saplama **Ø3.40** (delik Ø3.6, 0.2 boşluk), sokma 2.2: izin verilen 0.087 rad, durda gereken 0.055 rad (×1.59). D yüzü aynı kuralla (delik D − 0.2). Lider "Ø3.5, ölçü doğrulanacak" dediği için sayısal ayrıntı sayıldı | "Eğilme payı: izin / gereken ≥ 1.2", dönme merkezi göbekte (x −8.49) eğik kinematik |
| 3 | D1 (B3) | önemli | Tekerlek eksenel konum | −X'te dayanak yok, 3.89 kayıyor, aks askıdan çıkıyor | Düzeltildi | −X: **Göbek Dayama Omzu Ø5.0** (göbek ucuna 0.25). +X: **Sağ Dayama Omzu Ø4.2** (askıya 0.25). Önerilen "Ø3'ü 6.8'de bitir" çözüm olmaz (Ø3, 3.2'lik oluktan geçer; dayanmaz), bu yüzden omuz kullanıldı. Uç ucu x 13.2 → 13.5 (−X kaymada da plunger'ı örter) | Eksenel dayanak ±X, en az sokma ≥ 1.8, uç–plunger örtüşmesi ve Ø3 omzu–SW3 eksenel kayma dahil |
| 4 | D1 (B5) | önemli | Sol/Sağ tuş menteşe | Üst dur yok; ön uç 3.8 kalkıyor | Düzeltildi | **Üst Dur Dili + Bağı** (T5, T6): ön kenarda x 13–19, kabuk ön bandının 0.55 altına girer, tasarım konumunda kabuğa 0.05. Üst durda nub boşluğu 0.224, ön uç kalkması 0.04. Takma: burun eğik, dil banda, arka döndürülür | Dil–kabuk, bant altı örtüşme, dil–duvar, üst durda nub boşluğu ve ön uç kalkması, tam strokta dil, takma yolu |
| 5 | D1 (B7) | önemli | Strok durdurucular | 1.2 dur OT'yi aşar; denetimdeki satır totoloji | Lidere soru (**S1**) | Lider "≈1.2 (plunger aşırı hareketini korur)". OT_en_az 0.25 ile güvenli dur ≈0.95 (0.2 + 0.5 + 0.25). Değer değiştirilmedi. Totoloji satırı kaldırıldı | 4 gerçek satır: ana tuş, yan tuş, DPI, orta tık "durda basılma ≤ 0.75" → **KALDI [S1]**; ayrıca "≥ PT + 0.1" ve "OP ±0.3 en kötü" |
| 6 | D1 | önemli | Montaj sırası | Sıra yok; DPI düşer; tekerlek takılamadığı için hiçbir sıra çalışmıyor | Düzeltildi | Şartname **§9a Montaj sırası** (9 adım, her adımda "ne tutar"). Askı oluğuna giriş pahı 0.5 | Takma yolu, pim yolları, DPI üst dur denetimleri |
| 7 | D1 (B10) | önemli | Üst kabuk insert kuleleri | Insert takılınca çentikte et 0.36–0.41; ön kuleler tek ağla asılı | Kısmen | **Ön kuleler:** insert D2F gövde üstüne taşındı (y 12.9…16.9, üstten basılır, omuza oturur); alt bölüm Ø2.4 vida geçişi (et 0.96); kule üstü–tuş (tam strok, 3B) 0.54; vida M2×16 (**S5** onay). Ağ z eni 3.0 → 4.0. **Sol-arka kule:** çentik USB başlığı/Dupont'tan, kule boyunca sürer; et 0.45 kalır → **S2** | Insert eti insert dış çapıyla (Ø3.6); vida geçişi eti; omuz–çentik; kule üstü–tuş 3B; ağ z eni; sol-arka **KALDI [S2]** |
| 8 | D1 (B6) | önemli | Yan tuş dinlenme | Ağırlık merkezi dışta; kol ters dönüyor, boşluk 0.68–0.73 | Düzeltildi (onay **S12**) | **Pencere alt kenarı = dinlenme dayanağı:** pencere alt kenarı ped alt yüzüyle aynı (y 18.25). Yerçekimi ped'i buraya oturtur; bu konum tasarım konumu (nub 0.2). Basınca ped dayanaktan kalkar. Sürüm 1'de de ped fiilen bu kenara oturuyordu; şimdi konum tanımlı. Lider "tuş kenarı 0.35" yalnız bu kenarda temasa döndü | Ağırlık merkezi dx < 0, dayanak teması = 0, basınca kalkma |
| 9 | D1 (A1) | önemli | Dış Gövde R12 (DG6) | Kenar z −2…56 duvara ulaşıyor; R12 geri çekilmesi şeritten büyük | Kısmen | Kenar tarifi düzeltildi (z ≈ −2…+59, x ±19.4…±30.8, iki kenar). DG6 **kanıtsız** işaretlendi; önce deneme parçası; yedek sırası (sıra değişimi → R10 → R8 → dur, **S11**). **Reddedilen:** "parametreleri ayarla, kenar duvardan uzakta bitsin" — kesit yan yayı duvarda y ≈ 29–30, siluet tepede 39 olduğundan kenar her parametrede duvara ulaşır | RİSK satırı (sayılmaz): kenarın uçları ve duvara payları |
| 10 | D1 (A2) | küçük | denetle.py kubbe modeli (menteşe) | R12 bölgesinde model 0.2 yüksek; tuş kulağı 2 dış yüz KALIR | Düzeltildi | `kubbe_geo.R12Tam` (morfolojik açma) eklendi; menteşe denetimleri modelle tam eşin kötüsünü alır. Tuş kulağı 2 üstü 37.25 → **37.15**; kabuk kulağı ön parça üstü 34.7 → **34.5** (iki kulak). Kaynaşma payı tuş kulağında 0.2'ye indi (tam eşle 0.3 ve 0.4 birlikte sağlanamıyor) | Menteşe satırları "[tam R12]"; kabuk kulağı ön parça–tuş altı menteşe oynaması 0.125 düşülmüş; pim deliği üstü et |
| 11 | D1 (A3) | küçük | denetle.py kabuk et | "Kabuk et 1.82" model hatası, geçti sayılmamalı | Düzeltildi | Et denetimi sayılan satırlardan çıkarıldı; BİLGİ satırında yer ve "model hatası" olarak raporlanıyor; yakındaki hareketli parçaya pay ≥ 1.0 | BİLGİ satırı |
| 12 | D1 (B8) | küçük | Sol tuş – EC10E | Düşey ölçüm; 3B değer 0.554, menteşe oynamasıyla ≈0.43 | Düzeltildi | Bütün "tuş alt yüzü" denetimleri menteşe çevresinde döndürülmüş 3B uzaklıkla. Menteşe oynaması: tam strokta tuş durdurucuya (z −17.5) oturur, EC10E aynı z bandında; oynamanın etkisi EC10E'de ≈0.003 (hesap satırı). Sonuç: 3B 0.564, oynama dahil 0.563 (hedef ≥ 0.5, GEÇTİ). EC10E yüksekliği STEP yer tutucusundan (olası) | "Tuş alt yüzü (tam strok, 3B)" + "menteşe oynaması dahil" |
| 13 | D1 (B4) | küçük | Orta tık mekanik dur | Eğik aksta uç ucu önce oturur; iniş 1.11 | Düzeltildi | Durdurucu hesabı eğik geometriyle: uç ucu x 13.5 oturur; plunger hizasında iniş 1.087, basılma 0.887 (OT için **S1**) | "Orta tık: durda plunger basılması" iki satır, askıdaki iniş 0.77 (lider ≈0.8) |
| 14 | D1 (B9) | küçük | Pimler | Kör delik dipleri kulak dış yüzünde; Ø1.8 nominal boşluklu; yan pim yolu dar | Kısmen | Menteşe pimi **12.0**, delik kör 12.0 (dip kulak 2 içinde 0.5). Yan pim **iki pim 16.34**, orta kulakta uç uca (yol önde 22, arkada 27). **Uygulanmayan:** Ø1.7 model ölçüsü → lider "kabuk kulağında sıkı Ø1.8" (**S6**); FDM küçülmesi için matkap notu eklendi | Pim dibi, tutunma boyu, takma yolları (ana tuş, iki yan pim) |
| 15 | D1 (B6) | küçük | Yan tuş durdurucu | Gövde kenarına pay 0.41 = D2F toleransı | Düzeltildi | Durdurucu x −22.0…−20.5 (pay 0.91); alt y 13.311 yeniden hesaplandı | "Durdurucu – SW gövdesi kenarından pay ≥ 0.5" |
| 16 | D1 (B11) | küçük | Saplama D yüzü | W3 kesimi 3.25 veriyor, json 3.0 | Düzeltildi | Ø3.40 ile kesim y **15.745** → D 3.0; kesim yalnız saplamada (x −9.8…−7.14), omzu kesmez | "D yüzü: düz yüzden karşı yüze" |
| 17 | D1 | küçük | Vida / kart sıkıştırma | ISO 10642 M2'yi kapsamaz; iki sert temas, kart toleransı | Kısmen | Vida **ISO 7046-1 / DIN 965 H** (geometri aynı; lider listesindeki ad değişti, **S5** onay). Direk 0.3 kısa + **DIN 433 M2 pul 0.3**: kart yüksekliği ve kart kalınlık toleransı pulla ayarlanır. **Reddedilen:** kule–kart 0.1 ön yük: ağ esnemesine dayanır; pul ayarı daha denetimli | "Direk boyu + ayar pulu" |
| 18 | D1 | küçük | Alt kabuk lens penceresi | Lens tabana oturmuyor; ayar payı yok | Kısmen | "Lens tabana oturmaz, karttan asılı" notu yazıldı; pul ile ±0.3 ayar eklendi. Pencere/cep kararı lider boyutuna bağlı → **S4** | – |
| 19 | D2 | kritik | Tekerlek / orta tık | Aks göbekte eğilemiyor; denetim kinematiği tutarsız | Düzeltildi (**S7**) | 2 ile aynı. Ölçüt: boşluk / sokma = 0.2 / 2.2 = 0.091 ≥ 0.06 | 2 ile aynı |
| 20 | D2 | önemli | Tekerlek montajı | Lehimli encoder'a takılamaz | Düzeltildi | 1 ile aynı | 1 ile aynı |
| 21 | D2 | önemli | DG6 R12 (+DG7) | R12 duvara taşar; yedek yol yok; tarif yanlış | Kısmen | 9 ile aynı: deneme parçası, yedek sırası, kenar tarifi, `FaceStats` | RİSK satırı |
| 22 | D2 | önemli | DG6/DG7 kenar seçimi | `KapaliKenarSec` uymuyor; DG6'da yöntem yok | Düzeltildi | DG6: `UnsurlarArasiKenarSec(@('Yan Siluet Kesimi'), @('Kesit Kesimi'))`, beklenen 2. DG7: `UnsurlarArasiKenarSec(@('Gövde Kütüğü'), @('Yan Siluet Kesimi','Kesit Kesimi','Sırt Radyusu R12'))` [yuzey-test 8]. Seçilen kenar sayısı karşılaştırılır (§0.4) | – |
| 23 | D2 | önemli | Strok durdurucular (6 anahtar) | Dur plunger'ı gövde hizasına basar; OT korunmaz | Lidere soru (**S1**) | 5 ile aynı | 5 ile aynı |
| 24 | D2 | önemli | Sol/Sağ tuş dinlenme | Yukarı dayanak yok | Düzeltildi | 4 ile aynı | 4 ile aynı |
| 25 | D2 | önemli | Yan tuş dinlenme | Boşluk ≈0.73 | Düzeltildi (**S12**) | 8 ile aynı | 8 ile aynı |
| 26 | D2 | önemli | Yan tuş ped çıkıntısı | Geri tuş tam basışta yüzeyin altına iniyor | Kısmen | Ped 0.2 dışa: çıkıntı **1.45 / 0.99** (merkezde; uçlarda 1.27–1.64 / 0.80–1.17). Çalışma anında geri tuşta ≈0.4 çıkık kalır. **Reddedilen:** 2.0 / 1.6 — ileri tuş araştırmanın 0.8–1.5 aralığını aşar; iki örnek aynı parça olduğundan fark (0.47) kontur daralmasından gelir | Çıkıntı merkez 0.8–1.5, uçlar 0.6–1.8, çalışma anında ≥ 0.2 |
| 27 | D2 | önemli | Insert kuleleri | Et 0.36–0.41 | Kısmen | 7 ile aynı (önerilen "insert'i D2F üstüne taşı" uygulandı; sol-arka **S2**) | 7 ile aynı |
| 28 | D2 | önemli | Kablo çıkışı | Kablo altı masaya 0.15; tabanı yarıyor | Lidere soru (**S3**) | Lider "birleşim çizgisinde Ø4.5". Konum değiştirilmedi. Kablo en çok Ø4.3 (0.2 çap boşluğu) yazıldı | – |
| 29 | D2 | önemli | Yan pim montajı | İtme yeri yok | Düzeltildi | 14 ile aynı: iki kısa pim; Ø1.9 erişim deliği gerekmedi | Yan pim takma yolları |
| 30 | D2 | önemli | Lens penceresi | Lens oturma yeri yok | Lidere soru (**S4**) | Lider boyutu korundu; not yazıldı | – |
| 31 | D2 | önemli | U1 tuş pencereleri | Tek kesim ONAY 21'e aykırı; §12 ile çelişki | Düzeltildi | U1 yalnız sağ pencere, **U1b Tuş Penceresi Aynası** (SAPMA 1 gereği ek gövdelerden önce); §12 eşitlendi | – |
| 32 | D2 | önemli | U14 / ofset yaylar | Denklemle bağlı değil | Düzeltildi | U14 ölçüleri DG4'e denklemle; pencere/tuş yayları `OnR − PenOfset`, `KoseR − TusOfset` vb.; global `PenOfset`, `TusOfset`. Tasarım amacı testi (TepeY ±1, OnR +2) plana yazıldı | – |
| 33 | D2 | küçük | U5/U6 beklenen kutu | y 40 kuralı durdurur | Düzeltildi | U5–U13 için y ≤ 40.0; U14'ün başarı ölçütü kutunun 39.0'a dönmesi | – |
| 34 | D2 | küçük | T5 "dışını kes" | Hazır yardımcı yok | Düzeltildi | İki ilmekli taslak (büyük dikdörtgen + tuş çizgisi) + `CutTwoDir` Flip = false (şartnamede T7) | – |
| 35 | D2 | küçük | U4/U12/Y2 konturlar | Kesişen kapalı konturlar | Düzeltildi | Her kule (daire + ağ), her çentik ve göbek + bağlantı tek kırpılmış kapalı kontur olarak tarif edildi | – |
| 36 | D2 | küçük | DG2/DG4/DG5 adlar | Kapanış ölçüleri adsız; taslak adı uyumsuz | Düzeltildi | `SilBasZ` = 63, `SilSonZ` = 80, `KesitKapanisY` = 60 (= `KapanisY`); "Gövde Kütüğü Taslağı" | – |
| 37 | D2 | küçük | Tekerlek – taban (orta tık) | Tam tıkta 0.47 / 0.70 | Düzeltildi | Alt kabukta **Tekerlek Cebi** 9 × 9 × 0.6 (taban et 1.4). Cep x ±4.5 (eğik tekerleğin sol alt kenarı x −4.11'e kayar). Eğik aksla tam tıkta 1.007, dinlenmede 1.645. **Reddedilen seçenek:** Ø21.5 (taşma 2.14'e inerdi) | "Tekerlek alt – taban (tam orta tıkta, eğik aks)", "yarık yan boşluğu (tam tıkta)", "taban et (tekerlek cebi altında)" |
| 38 | D2 | küçük | Orta tık ucu Ø1.6 | FDM pim kuralının altında; yorulma | Kısmen (**S8**) | Kökte R0.4; baskı yönü "aks yatay, D yüzü aşağı, oluklar yanlarda". **Reddedilen:** Ø2.0 — eksen y 14.445, uç altı plunger + 0.2 = 13.645 olmalı; dönen uçta yarıçap en çok 0.8. Ayrı aks lider kararına ("aksı tek parça") aykırı → S8 | – |
| 39 | D2 | küçük | Askı oluğu / FDM delikler | Kayar boşluk tutarsız; yatay delikler küçülür | Düzeltildi | Oluk 3.4 (yan başına 0.2), tepe aksın 0.05 üstünde (üst dur). Baskı sonrası matkap notu (Ø1.7 / Ø2.0), lider ölçüleri değişmedi | "Askı oluk genişliği ≥ 0.4", "oluk tepesi – aks üstü 0…0.1" |
| 40 | D2 | küçük | A5 havşa standardı | ISO 10642 M2 yok | Düzeltildi (**S5** onay) | 17 ile aynı | – |
| 41 | D2 | küçük | SAPMA 1 gerekçesi | Sayı yanlış (16.6, 13–14 değil) | Düzeltildi | Gerekçe yeniden yazıldı: en alt iç deri y 16.59 (x 8.0, z −44.6); ön kuleler (16.9) ve menteşe ön parçası bu seviyenin üstünde; yan pim kulaklarına pay 0.09 | – |
| 42 | D2 | küçük | U16/U17/A8/A9 uç koşulları | Kör yerine tümünden olmalı | Kısmen | U16, U17, A8, A9 tek yön tümünden. U10, U11, U15 kör kaldı: eksen hattında kabuk duvarını delerler (U10'da kör dip pimi tutar); §12 madde 4'e yazıldı | – |
| 43 | D2 | küçük | Baskı yönü ve destek | Destek listesi eksik, fil ayağı payı yok | Düzeltildi | §10'a askı altı ve DPI tüpü alt ağzı desteği; **U19 Alt Kenar Pahları 0.4** (iç ve dış) | – |
| 44 | D2 | küçük | Yan tuş yerleşimi | Ön tuş biraz geride, geri tuş tepeye yakın | Düzeltildi (**S9** kullanıcıya) | Ped kol üzerinde kalarak **4 mm öne**: önden 49.2 / 67.0 (araştırma 40–50, +15–20). Tutuş biçimi kullanıcıya sorulacak | Ped–kulak, pencere denetimleri yeni konumla |
| 45 | D2 | küçük | denetle.py kapsamı | 173/173 yanıltıcı; sabit satırlar; hareket/montaj yok | Düzeltildi | Totoloji ve "+0.2" satırları kaldırıldı. Eklenenler: eğik aks, eğilme payı, takma yolu, eksenel dayanaklar, OT, üst dur/dinlenme (yerçekimi), 3B tuş dönmesi, tam R12, insert dış çapı, pim yolları, tam tıkta tekerlek. Lider kararına bağlı KALDI'lar [S#] etiketli. Radyus bölgesi sapması BİLGİ satırında | 243 denetim (sürüm 1: 173) |

## Lider soruları

Her soruda önerim ilk seçenek. Uygulanmamış olanlar şartnamede ve `denetim_cikti.txt`'de [S#] ile işaretli.

| # | Konu | Soru | Önerim | Durum |
|---|---|---|---|---|
| **S1** | Strok durdurucu (ana tuş, yan tuş, DPI, orta tık) | Lider "≈1.2 (plunger aşırı hareketini korur)". 1.2 nub inişinde plunger 1.0 basılır; D2F PT ≤ 0.5 + OT ≥ 0.25 = 0.75. "≈1.2" 0.9'a inebilir mi? | Nub inişi **0.9** (0.2 + 0.5 + 0.2): durdurucu alt yüzleri ≈0.3 yükselir; orta tıkta uç ucunda x 13.2…13.5 arasında Ø≈2.0 dur bileziği (−X kaymada da plunger'ın dışında kalır; SW3 gövdesine plunger hizasında 0.9 inişte oturur). Gerçek D2F'de FP ve gövde yüksekliği ölçüldükten sonra kesinleşir. `olcu_uret.py`'de tek sabit (`STROK`) | **Uygulanmadı**; 4 satır KALDI |
| **S2** | Sol-arka insert kulesi | USB başlığı + Dupont çentiği kule boyunca sürer; insert (dış Ø3.6) çevresinde et 0.45 (kural 0.8). Kullanıcı kararı "4 × ısıl insert" | (a) Dupont fişin gerçek gövdesini ölçüp çentik payını 0.3 → 0.1'e indirmek (et ≈0.65) + insert'i düşük sıcaklıkta yavaş basmak; (b) bu kulede dış çapı Ø3.2 olan M2 insert (et 0.65); (c) yalnız bu kulede kılavuzlu vida (kullanıcı kararı değişir) | Uygulanmadı; 1 satır KALDI |
| **S3** | Kablo çıkışı | Birleşim çizgisinde (merkez y 2.4) Ø4.5 kablonun altı masaya 0.15 kalıyor ve taban arka kenarda yarılıyor. Çıkış yukarı alınabilir mi? | Merkez y ≥ 4.65 (alt teğeti birleşim çizgisinde, yalnız üst kabukta yarım-açık yuva) | Uygulanmadı |
| **S4** | Lens penceresi | Lider boyutu 21.4 × 19.1: tümünden pencere mi, lensin oturduğu cep mi? | 21.4 × 19.1 × 0.6 cep (lens flanşı oturur) + 12 × 10 tümünden geçiş; LM19 çizimiyle doğrulanınca. O zamana kadar tümünden pencere + "lens karttan asılı" | Uygulanmadı (not yazıldı) |
| **S5** | Vidalar | (1) ISO 10642 M2'yi kapsamaz → ISO 7046-1 / DIN 965 H yazıldı (geometri aynı). (2) Ön kulelerde insert D2F üstüne taşındığı için ön iki vida **M2×16**; liste "4 × M2×10" idi | Onay | Uygulandı (onay bekliyor) |
| **S6** | Pim delikleri | Kabuk kulağında "sıkı Ø1.8" Ø1.75 pim için nominalde boşluklu. Model ölçüsü Ø1.7 olsun mu? | Modelde Ø1.8 kalsın (FDM küçülmesi), baskı sonrası Ø1.7 matkapla sıkılık ayarı (şartnamede not) | Lider ölçüsü korundu |
| **S7** | Tekerlek saplaması | Lider "Ø3.5 D-kesik (ölçü doğrulanacak)". Kinematik ve takma için Ø3.40 + 2.2 sokma + iki dayama omzu kullanıldı; tek parça aks korundu | Onay; EC10E delik ölçüsü ölçülünce "saplama = delik − 0.2" kuralıyla güncellenir | Uygulandı (onay bekliyor) |
| **S8** | Orta tık ucu | Ø1.6 uç D2F kuvvetinde σ ≈ 12.5 MPa (PLA yorulma sınırına yakın, olası). Eksen yüksekliği Ø1.6'dan büyüğe izin vermiyor | Tek parça kalsın, kökte R0.4, aks yatay basılsın; denemede kırılırsa ayrı çelik pim ucu (Ø1.5 × 6, tekerleğe gömülü) | Uygulandı (R0.4); ayrı parça sorusu açık |
| **S9** | Yan tuş konumu (kullanıcıya) | Ped merkezleri önden 49.2 / 67.0. Tutuş biçimi avuç / pençe / parmak ucu? | Avuç ve pençe için bu konum; parmak ucu tutuşta 3–5 mm daha öne | Kullanıcıya iletilmeli |
| **S10** | İSTİSNA 3 ve SAPMA 1 | Radyuslar kabuktan önce; pencereler ve yarık ek gövdelerden önce (gerekçe sürüm 2'de düzeltildi) | Onay | Sürüm 1'den beri bekliyor |
| **S11** | DG6 R12 yedek sırası | Deneme parçasında R12 kurulamazsa sıra değişimi, sonra R10 / R8 denenebilir mi? (menteşe kulakları yeniden hesaplanır) | Onay; R8'de de olmazsa dur | Bekliyor |
| **S12** | Yan tuş dinlenme dayanağı | "Tuş kenarı 0.35" yan tuş pedinin alt kenarında temaslı dayanağa döndü (yerçekimi ped'i zaten oraya oturtuyordu) | Onay | Uygulandı (onay bekliyor) |

## Modellemeye hazırlık

- İki kritik bulgu (tekerlek takılamıyor, orta tık eğilemiyor) giderildi; denetimde takma yolu ve eğilme payı geçiyor.
- **Engelleyici açıklar:** S1 (durdurucu yüksekliği dört parçayı etkiler: tuşlar, yan tuş, DPI, tekerlek ucu) ve S2 (sol-arka kule). S1 yanıtı `STROK` sabitiyle tek adımda uygulanır, sonra `olcu_uret.py` → `denetle.py`.
- **Engellemeyen:** S3, S4 (alt kabuk ve kablo; Dış Gövde ve tuşlardan bağımsız), S5–S12 onayları.
- Dış Gövde deneme parçası (DG1–DG8, özellikle DG6) S1 ve S2'den bağımsızdır; lider onayıyla (S10, S11) hemen başlanabilir.
