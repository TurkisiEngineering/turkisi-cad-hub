# P14 bilyalı vida mili: notlar

## Güncel durum

- Bitti. Kabul tablosundaki hacim, alan, ağırlık merkezi ve kutu tutuyor. Yüz sayısı tutmuyor; şartname bunu yalnız bilgi olarak veriyor.
- Dosyalar (bu klasörde): `261218-011 Bilyalı Vida Mili.SLDPRT` ve aynı adla `.STEP` (AP203, mm, 1 katı, 8 yüz).
- Teknik resim yok. Geometri şartnamenin global çerçevesinde kuruldu: Z vida ekseni, Z = −457,2 … +457,2 mm (±18 in). Model birimi mm; inç değerler ×25,4 ile çevrildi.

## Unsur ağacı

| # | Unsur | Ne yapıyor |
|---|---|---|
| 1 | Mil Gövdesi Taslağı / **Mil Gövdesi ve Uç Pahları** (döndürme) | F1: Üst Düzlem'de (r, z) profili, Z ekseni etrafında 360°. Ø16,637 silindir, iki uçta 1,6637x45° pah (0,0655 in); uç yüzler r 6,6548'lik tam daire. |
| 2 | **Helis Başlangıç Düzlemi** (gizli) | Ön Düzlem'e paralel, Z = −466,8012 (k = −49 kanal merkezi, θ = 0). |
| 3 | Kanal Helisi Taslağı / **Kanal Helisi (hatve 9,5504)** (gizli) | r 8,3185 (kanal merkezi = dış çap), hatve 9,5504 (0,376 in), 97 tur, yükseklik 926,3888, Z −466,80 → +459,59; iki uçtan da gövdenin dışına taşar. Başlangıç noktası (8,3185, 0, −466,8012), yani θ = 0. Sağ el: +Z'ye ilerlerken +Z'den bakınca saat yönünün tersine döner. |
| 4 | Bilya Kanalı Profili Taslağı / **Bilya Kanalı (1. ağız)** (süpürme kesim) | F2: Y = 0 yarım düzleminde (8,3185, −466,8012) merkezli R1,1811 daire (0,0465 in), helis boyunca süpürülerek kesildi. Profil ve helis gövdenin dışında başlar ve biter, kanal iki uçta pahtan çıkar (kanal tabanı r 7,1374 > uç yüz r 6,6548). |
| 5 | **Vida Ekseni** (gizli) | Üst ve Sağ düzlemlerin kesişimi (Z ekseni). |
| 6 | **Bilya Kanalı (2. ağız)** (dairesel desen) | F3: 1. ağzın Z ekseni etrafında 180° döndürülmüş kopyası (2 örnek). |

Ölçü adları: `Aci@Mil Gövdesi ve Uç Pahları`, `HelisBaslangicZ@Helis Başlangıç Düzlemi`, `Yukseklik`, `Hatve`, `Tur`, `BaslangicAcisi@Kanal Helisi (hatve 9,5504)`, `AgizSayisi`, `AgizAcisi@Bilya Kanalı (2. ağız)`. Taslaklar tam tanımlı (durum 3); profil noktaları ve daireler sabit ilişkiyle tutuluyor (kurucunun standart yolu).

## Kabul tablosu karşılaştırması

Ölçüm: SolidWorks `GetMassProperties2`, doğruluk 2 (en yüksek); kesin kutu `Body2.GetExtremePoint`. Varsayılan doğruluk (0) bu B-spline yüzlü gövdede hacmi +%0,29 fazla okuyor (178621,5 mm³; ağırlık merkezi Z 0,394). Bu yüzden karşılaştırmada doğruluk 2 değeri kullanıldı.

| Değer | Şartname (master) | Kesin form (şartname notu / kendi integralim) | Model (doğruluk 2) | Fark |
|---|---|---|---|---|
| Hacim mm³ | 178065,8 (10,8662 in³) | 178089,9 / 178089,88 | 178096,65 | kesin forma +6,8 (+%0,004); mastera +30,8 (+%0,017) |
| Alan mm² | 58535,9 (90,7308 in²) | — | 58539,13 | +3,2 (+%0,006) |
| Ağırlık merkezi mm | (0, 0, 0,043) | (0, 0, 0) | (0,0000, 0,0000, 0,0071) | Z +0,007 (kesin form), −0,036 (master) |
| Kutu X / Y | ±8,3185 | | ±8,3185 | 0 |
| Kutu Z | ±457,2 | | ±457,2 | 0 |
| Yüz sayısı (bilgi) | 394 | | 8 | Bilgi: SolidWorks her kanalı tek helisel yüz, lanları tek silindir yüzü yapıyor; master her lan yarım turunu ayrı yüz yapıyor |

Kontrol değerleri: dış çap 16,637 (0,655 in), kanal tabanı çapı 14,2748 (0,562 in), boy 914,4 (36 in), hatve 9,5504 (0,376 in), adım 4,7752 (0,188 in), 2 ağız, sağ el.

Biçim denetimi: iki kanal yüzü 2000 × 40 parametre ızgarasında örneklendi (her yüzde 82 041 nokta). Her noktanın kesin forma uzaklığı hesaplandı. Kesin form şartnamedeki sağ el iki ağızlı vidadır: kanal merkezleri z = 1,1684 + 9,5504·θ/360 + k·4,7752, daire yarıçapı 1,1811. En büyük sapma 0,0029 mm, ortalama 0,0013 mm. Bu değer, şartnamenin master için verdiği spline sapmasıyla (0,003 mm) aynı düzeyde. Böylece θ = 0 / 90 / 180°'deki kontrol deseni, el ve faz doğrulanmış oldu.

Ara ölçümler (doğruluk 0): gövde 198646,55 (elle hesap 198646,55) → 1. ağız 188634,01 → 2. ağız 178621,48 mm³.

`Kontrol.Rapor3`: sorun yok. Malzeme AISI 1020, tek katı gövde, adsız ölçü yok, taslaklar tam tanımlı.

## Kararlar

1. **Kurgu:** şartnamenin sırası uygulandı: F1 döndürme (pahlar döndürme profilinde), F2 süpürme kesim, F3 F2'nin 180° dairesel deseni. Bu, skill'deki "pah sonda" kuralından sapma: şartname F1'i pahlı ham mil olarak tarif ediyor ve kanallar pahtan çıkıyor. Pahlar sonradan unsur olarak eklenseydi, kanal ağızlarının pahla kesiştiği kenarlar seçilmek zorunda kalırdı.
2. **2. ağız** dairesel desenle yapıldı (şartname: "F2, Z etrafında 180° döndürülmüş"). Desenden sonra hacim tam iki katı düştü (−10012,5 mm³, 1. ağızla aynı), yani desen boş kalmadı.
3. **Helis 97 tur, k = −49'dan başlıyor.** Profil dairesi başta ve sonda gövdenin tamamen dışında kalsın diye seçildi. k = −48 ile başlansaydı daire uç pahına değerdi.
4. **Malzeme:** şartnamede "steel" yazıyor. SW malzemesi `AISI 1020` (Türkçe kütüphanede doğrulandı, kütle 1,411 kg), `HM Malzeme` = `Çelik`. Sertlik şartnamede yalnız ürün verisi olarak geçiyor, bu yüzden yazılmadı.
5. **Özellikler** dosya düzeyinde: `Kod` = 261218-011, `Adet` 1, `Revizyon` 0, `Tanım`, `HM Malzeme` = Çelik, `Boyut` = `Ø16,637x914,4`. `Boyut` dış ölçüdür; sipariş (ham malzeme) ölçüsü şartnamede yok.
6. **Kod:** 261218-011, kayıt anında ve kaydetmeyle aynı kilitli betikte belirlendi: iki kök klasörde `261218-*` için en büyük numara + 1.

## Sapmalar ve dersler

- Hacim kesin forma göre +6,8 mm³ (+%0,004), alan +3,2 mm² farklı. Fark, SolidWorks'ün helisel süpürmeyi B-spline ile yaklaşık kurmasından geliyor (kanal yüzü sapması ≤ 0,0029 mm). Şartname kesin formu ve masteri ikisini de tolerans içinde sayıyor; model ikisinin arasında, kesin forma daha yakın.
- **Ders (el denetimi):** kurucunun helis yön denetimi (`HelixProbe`) eli parametre aralığının %1'indeki noktadan okuyordu. 97 turda bu ≈0,97 tura denk geliyor; açı örtüşmesi (aliasing) yüzünden ilk kurulumda sol el helis "sağ" diye seçildi. İki ağızlı vidada sol el kurulum hacmi, alanı ve θ = 0 / 90 / 180°'deki merkez desenini aynen verir, bu yüzden bu denetimlerle yakalanmıyor. Hatayı yüzey örneklemesi yakaladı (θ = 45°'de 1,48 mm sapma). Örnek noktası %0,05'e indirildi (≈0,05 tur), helis doğru seçildi ve yüzey yeniden örneklenerek doğrulandı. Öneri: denetim noktası tur sayısından bağımsız olmalı (ör. 1/(20·tur)), el de yüzey örneklemesiyle doğrulanmalı.
- **Ders (ölçüm):** `Face2.GetClosestPointOn` ve `Surface.GetClosestPointOn`, 97 turluk B-spline yüzde yerel en yakın noktaya takılabiliyor; parametre ızgarasında örnekleme (`Surface.Evaluate`) güvenilir çıktı. `ModelDoc2.RayIntersections` çağrısı RPC_E_SERVERFAULT verdi; SolidWorks çökmedi.
- Yüz sayısı 8 / 394: yalnız bilgi.
- Taslaklar ölçüyle değil sabit ilişkiyle tam tanımlı. Hatve, tur ve ağız sayısı gibi helis ve desen ölçüleri adlı ve değiştirilebilir. Kanal yarıçapı ve dış çap ise sabit noktalarla tutuluyor (benchmark kurulumu; tasarım amacı sınaması yapılmadı).
- Açık kalan yok.
