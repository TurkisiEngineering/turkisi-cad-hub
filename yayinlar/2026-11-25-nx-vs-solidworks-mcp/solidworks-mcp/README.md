# DIY oyuncu faresi kabuğu: SolidWorks 2024 (Claude Code + COM API) sürümü

**Toplam süre:** 25 Kasım 2026 21:10 → 26 Kasım 05:25 (Türkiye saati), yaklaşık 8 sa 15 dk (oturum kayıtlarından; çalışma klasöründeki dosya saatleriyle tutarlı). Kullanıcı başta 4 soruyu yanıtladı (PLA, hareketli montaj, M2 ısıl insert, ayrı tuş parçaları; `SW/tasarim/kararlar.md`). Sonrası kullanıcı müdahalesi olmadan özerk yürüdü.

Bu teslim, `mouse_pcb.step` girdisinden (SHA-256 `da66ded6…f439` doğrulandı) sıfırdan, **SolidWorks 2024** ile kuruldu.
SolidWorks'e yalnız COM API ile erişildi: PowerShell betikleri ve derlenen C# yardımcıları, aynı anda tek erişim için bir süreç kilidi (`sw-kilit.ps1`). **SolidWorks MCP araçları kullanılmadı.**
Claude Code (Opus 5.5) çoklu ajan: işi bir lider ajan yönetti, paralel alt ajanlar çalıştı:

1. girdi analizi (STEP ayrıştırma, veri sayfası araştırması, SolidWorks araç zinciri envanteri)
2. tasarım şartnamesi: Python ölçü üreteci `olcu_uret.py` ve 280 denetimlik boşluk/hareket/montaj yolu denetimi `denetle.py`
3. parça başına modelleme ajanları
4. hareketli montaj, girişim ve uç konum ölçümleri
5. bağımsız denetçiler (parça grupları ve montaj)
6. 3 düzeltme turu, teslim ve render

Parçaların hepsi geçmişli ve parametriktir: ortak ölçüler SolidWorks global değişkenleri, bağlar denklemlerdir. Bütün parçalar aynı küresel çerçevede çizildi, montaja birim dönüşümle eklendi.

**Durum: teslim edildi.** `denetle.py` 280 / 280 GEÇTİ; montajda gerçek girişim yok; durda plunger basılmaları 0.6…0.75 aralığında. Fiziksel baskı denenmedi. Doğrulanmamış ölçüler ve riskler: [Açık noktalar](#açık-noktalar--varsayımlar).

![SolidWorks fare](renders/01_hero_iso.png)

## Klasör

| Yol | İçerik |
|---|---|
| `mouse_assembly_step.zip` | Montaj STEP (AP214), zip içinde `261125-016 Oyuncu Faresi Montajı.step`: PCB referansı + bütün parçalar, adlandırılmış bileşenler (9 PRODUCT, 27 gövde). Türkçe adlar ISO 10303-21 `\X2\` kaçışıyla, dosya saf ASCII |
| [`STL/`](STL/) | Basılan 7 parça için birer STL (ikili, mm). **Montaj koordinatında**, baskı yönünde değil: dilimleyicide aşağıdaki baskı yönüne çevirin. Yan Tuş 2 adet basılır |
| SolidWorks dosyaları | Yerel `.SLDPRT` / `.SLDASM` dosyaları bu pakete konmadı: içlerinde kayıt ortamına ait gömülü şablon ve klasör yolları var. Geometri STEP ve STL olarak eksiksiz; model `SW/betikler/` ile yeniden kurulabilir ([SolidWorks kurgusu](#solidworks-kurgusu-yeniden-üretim)) |
| [`SW/betikler/`](SW/betikler/) | Modeli kuran, ölçen ve dışa aktaran betikler (PowerShell + C#, Python), parça başına `notlar.md` ve günlükler (`*.log`) |
| [`SW/tasarim/`](SW/tasarim/) | Tasarım şartnamesi (`tasarim_sartnamesi.md`), bütün ölçüler (`olculer.json`), denetim çıktısı (`denetim_cikti.txt`), denetçi bulguları ve yanıtları, kullanıcı ve lider kararları, üç görünüş (`gorunus.svg`), dersler (`dersler.md`) |
| [`SW/tasarim/analiz/`](SW/tasarim/analiz/) | Girdi analizi: PCB geometrisi (`pcb_geometri.json`, `pcb_ozet.md`, `pcb_ustten.svg`), veri sayfası araştırması (`arastirma.md`), SolidWorks araç zinciri envanteri (`sw_arac_zinciri.md`) |
| [`SW/araclar/`](SW/araclar/) | Betiklerin yüklediği ortak yardımcılar: `SwCom.cs` (COM sarmalayıcı), `SwHelpers.ps1`, `Delik.cs`, `Kontrol.cs`, `Yuzey.cs`, `Montaj.cs`, `SwStl.cs`, `Kaynak.cs`, `ekran.ps1`, `sw-kilit.ps1` |
| [`renders/`](renders/) | SolidWorks görüntüleri (2560 × 1440): kahraman izometrik, üst, sol yan (başparmak), alt, patlatılmış, orta kesit, röntgen |
| [`CHECKS.md`](CHECKS.md) | Ölçülmüş bütün kontroller |

## Parçalar

| Parça | Dosya | Not |
|---|---|---|
| Alt kabuk | `261125-008 Alt Kabuk` | Düz taban 2.0 (alt yüz masadan 0.40), üst kabuğa 0.2 kayar geçen iç dudak, 4 kart direği Ø5 + 0.3 ayar pulu, 4 × M2 havşa (ISO 7046-1), tümünden lens penceresi 19.1 × 21.4, 4 PTFE ayak cebi (0.25 derin), tekerlek cebi 9 × 9 × 0.6 |
| PCB referans | `261125-009 PCB Referans` | **Basılmaz.** Montaj ve girişim denetimi için 19 gövdeli sade referans: kart, 6 × D2F (gövde + plunger), EC10E kutusu + göbek (Ø3.6 delik), PMW3360, RP2040, USB başlığı, Dupont fiş. STEP içe aktarılmadı; ölçüler STEP'ten Python ile ayrıştırıldı |
| Tekerlek | `261125-010 Tekerlek` | Ø22 × 7, 24 kavrama oluğu. Tek parça aks: Ø3.40 D-düz saplama (EC10E göbeğine 2.2 girer), iki eksenel dayama omzu, Ø3 askı aksı, Ø1.6 orta tık ucu ve ucunda Ø2.071 × 0.3 dur bileziği |
| Yan tuş (2 adet) | `261125-011 Yan Tuş` | Aynı parça, ikinci örnek +17.78 Z'de. Sol yan pencereden çıkan ped (çıkıntı ileri 1.45 / geri 0.99), Ø2.0 pim deliği (eksen x −26, y 14, Z'ye paralel), kol nubu SW5/SW6'ya basar, kol durdurucu, sol tuşa boşluk pahı |
| DPI tuşu | `261125-012 DPI Tuşu` | Ø3.6 sap (uçta R1.5), Ø6.4 tutucu flanş, altında Ø5.4 / Ø4.0 dur halkası; üst kabuktaki Ø4.0 kılavuzda kayar |
| Üst kabuk | `261125-013 Üst Kabuk` | Kubbe, et 2.0. İki tuş penceresi, tekerlek yarığı 8.2 × 19.2, 4 insert kulesi (kartı yukarıdan sıkar), tekerlek askısı (alttan açık U oluk), DPI kılavuz tüpü, 3 yan pim kulağı, 4 menteşe kulağı, 2 yan tuş penceresi, arkada yarım-açık kablo yuvası Ø4.5. 82 unsur |
| Sağ / sol tuş | `261125-014 Sağ Tuş`, `261125-015 Sol Tuş` | Dış yüz üst kabukla aynı fonksiyondan (et 1.6). Ø2.5 nub, Ø3.0 strok durdurucu, 2 menteşe kulağı + Ø2.0 delik (eksen y 33, z 18), üst dur dili ve bağı. Sol tuş sağın aynası; aynı betiklerle ayrı parça olarak kuruldu |
| Montaj | `261125-016 Oyuncu Faresi Montajı` | 9 bileşen, 18 mate. **Hareketli:** ana tuşlar menteşede, yan tuşlar pimde, tekerlek milde döner, DPI kayar; Alt Kabuk sabit, PCB ve Üst Kabuk tam tanımlı. Orta tıktaki eğik aks mate ile değil, ölçümde dönüşümle sınandı |

Ölçüler: dış zarf 122.0 × 64.0 mm, yükseklik masadan 39.0 mm (PTFE ayaklar dahil). Montaj kesin kutusu 64.39 × 38.6 × 122 (yan tuş pedleri kabuktan 0.39 çıkık). Kabuk eti 2.0, tuş plakası 1.6, taban 2.0. Sağ el; tutuş **pençe** (yan tuş ped merkezleri burundan 49.2 / 67.0 mm). Modelleme sırasında avuç/pençe varsayımıyla yerleştirildi (S9); kullanıcı teslimden sonra pençe olarak onayladı (S20), yerleşim değişmedi.

## Malzeme ve baskı ayarları (öneri)

- **PLA**, bütün parçalar (kullanıcı kararı). Kabuk eti 2.0, 0.4 nozulla 5 çevreye denk gelir.
- Baskı yönleri (`SW/betikler/Montaj/notlar.md` §6, şartname §10):

| Parça | Yön | Destek |
|---|---|---|
| Üst kabuk | ağız (birleşim yüzü) tablada, kubbe yukarı | iç tavana ağaç destek; yan tuş pencere üst kenarı (köprü 14.7), kulak altları, kule ağları, askının alt ucu ve DPI tüpünün alt ağzı destek ister. Ağızdaki 0.4 pah fil ayağını karşılar |
| Alt kabuk | alt yüz tablada | gerekmez |
| Sağ / sol tuş | dış yüz yukarı | iç yüze ağaç destek (nub, durdurucu, kulaklar, üst dur dili) |
| Tekerlek | aks yatay, D yüzü aşağı, oluklar yanlarda | sırt ve aks altına ağaç destek |
| Yan tuş (2 adet) | Z dikey, kol düzlemi tablada | kol altı ve ped çıkıntısına küçük destek |
| DPI tuşu | dur halkası tablada | gerekmez |

- **Delik toleransı:** yatay basılan Ø1.8 / Ø2.0 pim delikleri ve askı oluğu FDM'de küçülür. Baskıdan sonra kabuk kulakları Ø1.7 (sıkı), tuş ve yan tuş delikleri Ø2.0 (serbest) matkapla açılır. Modelde ölçüler değiştirilmedi.

## Satın alınacaklar (BOM)

`SW/betikler/Montaj/notlar.md` §7, şartname §11. Satın alınan parçalar montaja konmadı.

| Adet | Parça |
|---|---|
| 2 | M2 × 10 havşa başlı vida, ISO 7046-1 / DIN 965 H (arka kuleler) |
| 2 | M2 × 16 havşa başlı vida, ISO 7046-1 / DIN 965 H (ön kuleler) |
| 4 | M2 × 3 ısıl insert (dış ≈ Ø3.5–3.6). Delik Ø3.2: ön kulelerde üstten 4.0 derin, arka kulelerde alttan kör 3.5 |
| 4 | M2 pul DIN 433 (Ø2.2 / Ø4.5 × 0.3): direk ile kart arasında, kart yüksekliği ayarı ±0.3 |
| 4 | Ø1.75 PLA filament pim: 2 × 11.5 (ana tuş menteşeleri) + 2 × 16.34 (yan tuşlar) |
| 4 | PTFE ayak 0.65 mm (yapışkanlı levhadan): 28 × 6, 30 × 6, 2 × (4 × 18), köşe R2. Kalınlık lens yüksekliğini belirler |
| 1 | PixArt LM19-LSI lens (modellenmedi) |
| 1 | 4 telli kablo (dış çap ≤ Ø4.3) + Dupont 1×4 dişi fiş |
| – | D2F-01 × 6, EC10E, PMW3360: PCB ile gelir |

## Montaj sırası

Şartname §9a.

1. Üst kabuğu **ters** (kubbe aşağı) koyun. Ön kulelerin ısıl insert'lerini üstten (tuş pencerelerinden) basın; kule altını düz bir takozla destekleyin. Arka kulelerin insert'lerini içten basın. Insert'ler omza kadar iner; bu adım tuşlardan önce yapılır.
2. DPI tuşunu içten tüpe sokun. Ters kabukta flanş tüp altına oturur, düşmez.
3. İki yan tuşu içten pencerelere yerleştirin. Ön pimi önden, arka pimi arkadan itin; uçlar orta kulakta buluşur.
4. Sağ ve sol tuşu dıştan takın: burun aşağı eğik, üst dur dili ön bandın altına sokulur, arka kısım döndürülerek indirilir (kulaklar kabuk kulaklarının arasına). Menteşe pimlerini içten (x −9 … 9 arasından) itin.
5. Kart elde: tekerleği +X'e 2.4 kaydırılmış olarak kart çentiğine indirin, sonra −X'e itip saplamayı EC10E göbeğine sokun.
6. Kartı ters çevirip üst kabuğa indirin: aksın Ø3 bölümü askının U oluğuna alttan girer (0.5 giriş pahı), kart kule alt yüzlerine oturur ve DPI tuşunun altını kapatır.
7. Direklere DIN 433 pulları koyun, alt kabuğu yerleştirin (dudak üst kabuğun içine girer). Pul sayısıyla kart yüksekliği ayarlanır.
8. 4 vidayı alttan takın: arka iki kule M2 × 10, ön iki kule M2 × 16. Kart, direk + pul ile kule arasında sıkışır.
9. PTFE ayakları ceplere yapıştırın.

## Ölçülen temel değerler (ayrıntı `CHECKS.md`)

- `denetle.py` (analitik model, `olculer.json` + PCB geometrisi): **280 denetim, 280 GEÇTİ, 0 KALDI.**
- Bütün nub / durdurucu ile plunger arası boşluk tasarım konumunda **0.200 mm** (SW1–SW6). Ana tuşun dinlenme konumu üst dur diliyle belirlenir; SolidWorks montajında nub boşluğu ≈ 0.245.
- Durdurucular ≈ 0.9 inişte D2F gövdesine oturur (`Strok`). SolidWorks'te ölçülen plunger basılması (en çok / en az): ana tuşlar 0.7244 / 0.6973, yan tuşlar 0.7441 / 0.6066, orta tık 0.7405 / 0.6130, DPI 0.700. Hepsi 0.6…0.75 aralığında (PT 0.5 + OT ≥ 0.25 sınırı).
- Montaj girişimi (tasarım konumu): **0 girişim**; PCB referansı içinde 2 bilinçli örtüşme, 8 hacimsiz temas. Üç uç konumda (iki ana tuş basılı; sol tuş + iki yan tuş basılı; orta tık + DPI basılı) yalnız plunger basılmaları ve dur temasları var. En dar yer: sol tuş ↔ yan tuş 1, ikisi basılıyken 0.457.
- Tekerlek kabuk üstünde 2.39 taşar. Tekerlek – taban 1.645 (tam orta tıkta 1.129).
- Lens penceresi merkezi optik merkezde (fark 0.000); pencere kartın lens kesiğini her yanda 1.34 aşar.
- Insert kulesi etleri: ön 1.20, sağ-arka 1.20, sol-arka 0.60 (lider sapması). Arka insert deliği uç konisi – kule tepesi 0.839.
- STEP SolidWorks'e geri okundu: 9 bileşen, 27 gövde, kutu 64.39 × 38.6 × 122, kaynak montajla birebir. STL kutuları SolidWorks kesin kutusundan en çok 0.011 mm farklı.

## SolidWorks kurgusu (yeniden üretim)

- **Çerçeve:** SolidWorks Y yukarı, Üst Düzlem = masa (Y 0), X = kart X (farenin sağı), Z = −kart Y (önü −Z). PCB dönüşümü `xs = xg − 39.370 ; ys = zg + 5.85 ; zs = −(yg + 45.593)`.
- **Ölçü kaynağı:** bütün sayılar `SW/tasarim/olculer.json` içinde; `SW/betikler/tasarim/olcu_uret.py` üretir, `denetle.py` denetler (`denetim_cikti.txt`), `kubbe_geo.py` kubbe ve sırt radyusu eşini modeller, `gorunus.py` üç görünüşü çizer.
- **Unsur ağacı ilkeleri:**
  - Türkçe unsur ve taslak adları, ASCII ölçü adları; taslaklar tam tanımlı.
  - Sıra: gövde → ek gövde → delik → kesim → radyus/pah. Gerekçeli iki sapma: radyuslar kabuktan önce (kabuk iç yüzü dış formu izlesin), üst kabukta tuş pencereleri ve tekerlek yarığı ek gövdelerden önce.
  - Karşı duvardaki eş kesimler aynayla; delikler Delik Sihirbazı ile; ofset düzlemler teslimde gizli.
- **Ortak dış yüzey:** `ortak.ps1` içindeki `Dis-Govde` fonksiyonu (Ayrım Düzlemi, Gövde Kütüğü, Yan Siluet Kesimi, Kesit Kesimi, Sırt Radyusu R7.5, Üst Kenar Radyusları R6, Kabuk). Üst Kabuk `-Et 2.0`, iki tuş `-Et 1.6` ile çağırır; dış yüzleri birebir aynıdır.
- **Global değişkenler** (`Dis-Govde` yazar; alt kabuk, tekerlek, yan tuş ve DPI kendi gerekenlerini ekler): `Et` 2, `TusEt` 1.6, `TusBosluk` 0.35, `TekerYarikBosluk` 0.6, `Kayar` 0.2, `PlungerBosluk` 0.2, `Strok` 0.9, `AyrimY` 2.4, `TabanAltY` 0.4, `KartAltY` 5.85, `KartUstY` 7.445, `EksBosluk` 0.25, `PenOfset` 3, `TusOfset` = PenOfset + TusBosluk, `PulT` 0.3, `CentikPayUSB` 0.15, `KabloY` = AyrimY + 4.5/2, `DurBilezikCap` 2.
- **Denklemler:** pencere ve tuş çizgisi yayları kontura (`PenOnR = OnR − PenOfset`), delikler kulelere ve direklere, üst kabuktaki Siluet Tekrar Kesimi'nin 13 ölçüsü yan siluete bağlı. Durdurucu, nub, flanş ve dur bileziği yükseklikleri `Strok` ve `PlungerBosluk`'tan hesaplanır. Denklem sayıları: Üst Kabuk 46, Sağ / Sol Tuş 39, Yan Tuş 17, Tekerlek 11, DPI Tuşu 5.
- **Betik sırası** (`SW/betikler/`, her betik kilit alır ve ayrı süreçte çalışır):
  1. `analiz/` (`step_ayristir.py`, `pcb_analiz.py`) → `tasarim/` (`olcu_uret.py`, `denetle.py`)
  2. `PCB Referans/pcb1…pcb6`, `Alt Kabuk/ak0…ak5`, `Tekerlek/tek1…tek4`, `Yan Tuş/yt1…yt4`, `DPI Tuşu/dpi1…dpi2`
  3. `ust_kabuk/uk1…uk7`; `Sağ Tuş/tus1…tus3` (sol tuş aynı betiklerle `-Taraf Sol`)
  4. `Montaj/m1_kur … m7_yeniden_ac`
  5. bağımsız denetimler: `Denetim AK-YT`, `Denetim TK-DPI-YT`, `Denetim UK`, `Denetim Tuşlar`, `Denetim Montaj`
  6. düzeltme turu 3: `Düzeltme 3/` (`yt5`, `tek5`, `tek6`, `dpi3`, `m1_olcum`), `ust_kabuk/uk8_duzeltme3.ps1`, `Sağ Tuş/tus4_duzeltme3.ps1`
  7. `Montaj/m8_guncelle … m13`: güncelleme, uç konumlar, STL + STEP dışa aktarma, `step_ascii.py` (STEP ASCII son işlemi + doğrulama)
- **Araçlar:** `SW/araclar/` içindeki C# yardımcılarını `ortak.ps1` (ve Alt Kabuk / Yan Tuş'ta `yardim.ps1`, `Kaynak.cs` için) `Add-Type` ile derleyip yükler; `ekran.ps1` ve `sw-kilit.ps1` dot-source ile çağrılır. `SwCom.cs` COM sarmalayıcıdır; `Yuzey.cs` (kesin kutu, kenar/yüz seçimi, kabuk, desen), `Delik.cs` (Delik Sihirbazı), `Kontrol.cs` (teslim denetimi `Rapor3`), `Montaj.cs` (mate), `SwStl.cs` (STL/STEP), `Kaynak.cs`, `ekran.ps1` (ekran görüntüsü), `sw-kilit.ps1` (süreç kilidi).
- **Mutlak yollar:** betikler `C:\Claude SolidWorks Örnekleri\_araçlar` (`$arac`) ve `C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi` (`$proje`) yollarına sabittir; şablon yolları da `ortak.ps1` başındadır. Bunlar bizim makinemize ait; klasörleri bu yollara koyun ya da `ortak.ps1` başındaki değişkenleri değiştirin. Günlüklerde ve bazı betiklerde oturumun geçici klasörü (`...\AppData\Local\Temp\claude\...\scratchpad`) geçer; o dosyalar depoya girmedi. Metin dosyalarında gizlenenler: PowerShell transkript başlıklarındaki kullanıcı ve makine adı (`<gizlendi>`), yollardaki Windows kullanıcı klasörü (`C:\Users\<kullanıcı>\...`) ve SolidWorks şablon adlarındaki firma adı (`<firma> Parça.PRTDOT`, `<firma> Montaj.ASMDOT`). Şablon yollarını kendi şablonlarınızla değiştirin.

## Açık noktalar / varsayımlar

- **Lens penceresi** (tümünden 21.4 × 19.1) LM19-LSI çizimiyle doğrulanmadı. Lens tabana oturmaz, karttan asılı durur. Lens yüksekliği kart altının masadan 5.85 olmasına bağlıdır (tahmin); pulla ±0.3 ayarlanır. PTFE kalınlığı (0.65, cebe 0.25 gömülü) bu zincirin parçasıdır.
- **D2F strok:** `Strok` 0.9 = 0.2 boşluk + 0.5 PT + 0.2 OT. D2F çalışma konumu toleransı (±0.3) en kötü yönde gelirse pay −0.10 olur ve tık kaçabilir. Gerçek D2F ölçülünce tek global değişkenden (`Strok`) değiştirilir; parametrik test edildi.
- **EC10E göbek deliği** Ø3.6 ve saplamanın D yüzü doğrulanmadı. Orta tıkta tekerlek eğilince saplama ile göbek arası 0.05'e iner; Ø3.40 saplama büyük basılırsa göbekte sürtebilir.
- **Orta tık ucu:** Ø1.6 uç tek parça (kökte R0.4), Ø2.071 × 0.3 dur bileziği FDM çözünürlük sınırında. Baskıdan sonra ölçün; yorulma görülürse ayrı çelik uç önerilir.
- **Sol-arka insert kulesi:** USB/Dupont çentiği yüzünden insert eti 0.60 (kural 0.8, lider sapması). Insert düşük sıcaklıkta yavaş basılmalı.
- **Ön kuleler:** SW1/SW2 çentiğinin üstünde her kulede 0.80 mm² aşağı bakan çıkıntı kaldı. Baskıdan sonra bakın, sarkarsa temizleyin.
- **Menteşe pimi** kabuğun ikinci kulağında yalnız 1.0 mm tutunur (birinci kulakta 2.0); pim deliği uç konisi eti 0.359.
- **Takma hareketleri** montajda sınanmadı: tuşun üst dur diliyle takılması ve tekerleğin +X kaydırılarak takılması. Hareket sınırları limit mate ile kurulmadı; montajda tuşlar sınırsız döner.
- **Sırt radyusu:** R12 / R10 / R8 SolidWorks'te kurulamadı, R7.5 kullanıldı. Ön uçta dar bir radyus şeridi var (görsel denetim önerilir). `TepeY` değiştirilirse R7.5 ve R6 kurulamıyor; siluet değişecekse dış gövde yeniden kurulmalı.
- **Doğrulanmamış diğer ölçüler:** Dupont fiş gövdesi (10.16 × 2.54, 14 mm), kablo en çok Ø4.3. STEP başka bir CAD okuyucusunda (OCC / FreeCAD) açılarak denenmedi.
- **Kütle:** SolidWorks'te PLA olmadığı için PET vekil malzeme atandı (`HM Malzeme` özelliği PLA); SolidWorks'ün verdiği kütleler yaklaşıktır.
- Fiziksel baskı denenmedi.
