# Lider tasarım kararları (tasarım ajanı bunları sabit alır; sayısal ayrıntıyı o kesinleştirir)

Kaynaklar: `01 Analiz\pcb_ozet.md`, `pcb_geometri.json`, `arastirma.md` (Önerilen Değerler), `sw_arac_zinciri.md`, `kararlar.md`.

## 1. Koordinat sistemi (BÜTÜN parçalar aynı çerçevede çizilir; montajda birim dönüşümle eklenir)
- SW **Y = yukarı** (masa normali), **Üst Düzlem = masa düzlemi** (Y=0 masa yüzeyi).
- SW **X = kart X** (kullanıcı arkadan bakınca farenin sağı +X). **Sağ Düzlem (X=0) = simetri düzlemi.**
- SW **Z = −kart Y** → farenin önü −Z, arkası +Z. (Proper dönme; SW "Ön görünüş" fareyi kullanıcının arkadan gördüğü gibi gösterir.)
- Orijin: masa düzleminde, kart merkezinin altında.
- KiCad global → SW: `xs = xg − 39.370 ; ys = zg + H_PCB ; zs = −(yg + 45.593)`, `H_PCB` = kart alt yüzünün masadan yüksekliği = **5.85** (parametre; lens Z=2.4 hedefi).
- Örnek: sensör optik merkezi SW (0, –, +10.927); tekerlek mil ekseni SW y = 5.85+8.595 = 14.445, z = −17.69, X'e paralel.

## 2. Parça listesi (hepsi PLA; dosya adı `261125-NNN <ad>`)
| Parça | Adet | Not |
|---|---|---|
| Üst Kabuk | 1 | Kubbe; sol/sağ tuş pencereleri, tekerlek yarığı, DPI deliği + kılavuz tüp, iki yan tuş penceresi, 4 × M2 ısıl insert kulesi (kartı yukarıdan sıkar), tuş menteşe kulakları, yan tuş pim kulakları, orta tık aks yatağı (askı), arka kablo çıkışı yarısı |
| Alt Kabuk | 1 | Düz taban plakası (et 2.0, alt yüzü masadan 0.40 = PTFE ayak 0.65 − 0.25 cep), üst kabuğu hizalayan iç dudak, 4 × kart direği (kart altını 5.85'te taşır) + M2 havşa başlı geçiş (alttan), lens penceresi, PTFE ayak cepleri, kablo çıkışı yarısı |
| Sol Tuş, Sağ Tuş | 1+1 | Ayrı parça; kubbe dış yüzeyinden kesilir (aynı ortak dış gövde fonksiyonu), arka uçta menteşe kulağı, Ø1.75 filament pim (delik Ø1.9 tuşta serbest dönme için Ø2.0, kabuk kulağında sıkı Ø1.8), alt yüzde D2F'ye basan nub (ucu Ø2.5, plunger ile 0.2 boşluk), strok durdurucu |
| Tekerlek | 1 | Ø22 × 7 (Ø kesin: masaya/taban plakasına ≥ 0.8 boşluk ve kabuktan ~2.5 taşma), aksı tek parça: encoder tarafı Ø3.5 D-kesik saplama (EC10E içi boş mile, ölçü doğrulanacak), öbür taraf Ø3 saplama askı yatağından geçer, uçta Ø1.6 × ~3 uç SW3 plunger'ının üstünde (0.2 boşluk). Kavrama için eksenel oluklar |
| Yan Tuş | 2 | Aynı parça, iki kez (ileri SW5, geri SW6). Y eksenli (SW Z'ye paralel) pim etrafında dönen kol: dış yüzü kabuk yan penceresinden çıkar (masadan ~21), iç kol plunger'a (kart x −18.38) basar. Pim Ø1.75 filament, ortak tek pim |
| DPI Tuşu | 1 | Kapak + uzun sap, kabuktaki kılavuz tüpten geçer, içte tutucu flanş (içeriden takılır), sap ucu SW4 plunger'ına 0.2 boşluk |
| PCB Referans | 1 | STEP'ten içe aktarma (kanıtsız) ya da sade referans parça (kart + delikler + yer kaplama kutuları) — basılmaz, montaj ve girişim kontrolü için |
| Satın alınan | — | 4 × M2×10 havşa başlı vida (ISO 10642), 4 × M2×3 ısıl insert, Ø1.75 PLA filament pim (3 parça: sol tuş, sağ tuş, yan tuş), PTFE ayaklar — montajda basit model ya da yalnız listede (tasarım ajanı önersin) |

## 3. Değişmez mekanik kararlar
- Kart vidası: alttan havşa başlı M2, taban direğinden + karttan geçer, üst kabuk kulesindeki ısıl insert'e girer → kart direk ile kule arasında sıkışır. Insert delik Ø3.2 × 4, kule Ø6.
- Tuş–plunger boşluğu 0.2; strok sonu mekanik dur ≈ 1.2 (plunger aşırı hareketini korur).
- Hareketli boşluklar: tuş kenarı 0.35, tekerlek–yarık 0.6/yan, kayar geçme 0.2. Et 2.0 (tuş plakası 1.6).
- Orta tık: aks encoder tarafında oturur; öbür uç, üst kabuğun orta şeridinden (tekerlek yarığının yanı) sarkan askıdaki düşey oluklu yatakta 0.8 aşağı oynar; aks ucu SW3 plunger'ına basar; D2F yayı aksı geri iter (oluk üstü = dinlenme konumu = encoder eksen yüksekliği).
- Yan tuşlar: SW5/SW6 plunger'ları dikey → kol mekanizması (pim ekseni SW Z'ye paralel, kartın sol kenarının dışında, x ≈ −26…−27, masadan ≈ 14). Kol oranı ≈ 1.
- DPI: SW4 plunger'ı tekerlek yarığının hemen arkasında (kart y 2.41 → SW z −2.41, x 0.67). Yarık arka kenarı ile DPI deliği arasında ≥ 2.5 et kalmalı (yarığı kabuk İÇ yüzeyindeki kirişe göre boyutla).
- Kablo: USB başlığı kartın sol-arka köşesinde, dikey Dupont; kablo arkadan, iki kabuğun birleşim çizgisinde Ø4.5 çıkıştan çıkar.
- Lens (LM19-LSI) modellenmez; alt kabukta lens penceresi optik merkez (SW z +10.927) etrafında; boyut araştırmadaki 21.4 × 19.1 (tahmin) — "doğrulanacak" diye işaretle.
- Kabuk biçimi: simetrik (iki elle de kavranabilir), yan tuşlar sol yüzde (sağ el baş parmağı). Hedef 122 × 64 × 39 (tasarım ajanı kartı, tekerleği ve yan kolları sığdıracak şekilde kesinleştirsin). Kubbe tepe noktası arka yarıda (avuç), ön uçta tuşlar alçak.
- Kubbe gövdesi SW'de kanıtlı yolla: üstten kontur (yay + çizgi, tam tanımlı) ekstrüzyonu ∩ yan siluet kesimi (Sağ Düzlem) ∩ kesit kesimi (Ön Düzlem'e paralel) + büyük radyuslar + kabuk 2.0. Bu "Dış Gövde" adımları `ortak.ps1` içinde tek fonksiyon olarak yazılır ve üst kabuk, tuşlar (ve gerekiyorsa alt kabuk) aynı fonksiyonla aynı gövdeyi üretir.
- Montaj hareketli: tuşlar menteşe ekseninde 1 dönme, yan tuşlar pim ekseninde 1 dönme, DPI tuşu 1 öteleme, tekerlek aks ekseninde dönme serbest; kabuklar ve PCB tam tanımlı.
