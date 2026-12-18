# P19 döner tekerlek (4 in, toplam kilit pedallı) · notlar

## Güncel durum

- 11 ayrı parça, 12 bileşenli statik montaj kaydedildi. Her dosyanın STEP'i yanında.
- Bütün gövdeler kabul sınırlarının içinde. En büyük sapmalar: hacim %0,036, alan %0,034, ağırlık merkezi 0,0001 in, kutu 0,0001 in.
- Teslim STEP'i SolidCraft'ta ayrıca ölçüldü: 12 bileşen, hacimler SolidWorks ile aynı (en büyük fark %0,01'in altında).
- Teknik resim yok (görevde istenmedi).

Model birimi mm; şartname değerleri ×25,4. Global çerçeve şartnamedeki gibi: +Y yukarı, göbek ekseni Y, tekerlek ekseni x = 1,515, y = −0,75 in.

## Kabul tablosu karşılaştırması

Hacim mm³, alan in², ağırlık merkezi ve kutu sütunları en büyük mutlak fark (in).

| ID | Dosya | V şartname | V ölçülen | ΔV % | A şartname | A ölçülen | ΔA % | ΔAM | ΔKutu | Yüz şartn. | Yüz |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | 261218-047 Çatal | 83041,35 | 83044,10 | +0,003 | 50,1952 | 50,1961 | +0,002 | 0,0001 | 0,0000 | 111 | 95 |
| P02 | 261218-048 Üst Plaka | 13634,85 | 13633,99 | -0,006 | 18,5321 | 18,5311 | -0,005 | 0,0000 | 0,0000 | 45 | 36 |
| P03 | 261218-049 Göbek Pimi | 3780,80 | 3780,65 | -0,004 | 3,1492 | 3,1488 | -0,013 | 0,0000 | 0,0000 | 33 | 20 |
| P04 | 261218-050 Yatak Pulu | 2129,02 | 2129,02 | +0,000 | 4,2445 | 4,2445 | +0,000 | 0,0000 | 0,0000 | 8 | 5 |
| P05 | 261218-051 Altıgen Yatak Bileziği | 1188,77 | 1188,77 | +0,000 | 2,7849 | 2,7849 | +0,000 | 0,0000 | 0,0000 | 12 | 10 |
| P06 | 261218-052 Fren Pedalı | 31213,86 | 31213,82 | -0,000 | 11,7309 | 11,7310 | +0,001 | 0,0000 | 0,0000 | 72 | 70 |
| P07 | 261218-053 Tekerlek Lastiği | 96555,90 | 96590,52 | +0,036 | 35,5529 | 35,5650 | +0,034 | 0,0000 | 0,0000 | 10 | 6 |
| P08 | 261218-054 Tekerlek Ara Halkası | 9902,14 | 9902,14 | +0,000 | 25,1375 | 25,1375 | +0,000 | 0,0000 | 0,0001 | 6 | 4 |
| P09 | 261218-055 Tekerlek Göbek Diski | 73729,17 | 73729,17 | +0,000 | 20,3420 | 20,3420 | +0,000 | 0,0000 | 0,0001 | 4 | 3 |
| P10-a | 261218-056 Tekerlek Yan Flanşı | 48038,63 | 48037,49 | -0,002 | 17,8824 | 17,8823 | -0,001 | 0,0000 | 0,0001 | 11 | 6 |
| P10-b | 261218-056 Tekerlek Yan Flanşı | 48038,63 | 48037,49 | -0,002 | 17,8824 | 17,8823 | -0,001 | 0,0000 | 0,0001 | 11 | 6 |
| H1 | 261218-057 Aks Pimi | 9581,73 | 9581,73 | +0,000 | 4,4636 | 4,4636 | +0,000 | 0,0000 | 0,0000 | 4 | 3 |

Montaj (261218-058): 12 bileşen; toplam hacim 25,6830 in³ (şartname 25,68092), alan 211,909 in² (211,8978), hacim ağırlıklı ağırlık merkezi (1,4678; 0,0359; 0,0000) (şartname 1,4678; 0,0360; 0), kutu X −1,8125…4,2985, Y −2,75…2,75, Z −1,25…1,25.

Girişim: yalnız göbek diski × aks pimi, 2895,83 mm³ (şartname 2895,83; bilerek öyle). Başka girişim yok.

Yüz sayısı bilgi amaçlıdır. SolidWorks tam silindir, koni ve torusu tek yüz sayıyor; farkın nedeninin bu olduğu düşünülüyor, yüz yüz eşleştirilmedi.

## Unsur ağacı

**261218-047 Çatal (P01):** Çatal Gövdesi → Arka Yuvarlak R1,029 → Dış Bant → Bant Arka Yuvarlağı R1,133 → Çatal Boşluğu → Boşluk Arka Yuvarlağı R0,83 → Göbek Pimi Deliği Ø1,0 → Aks Deliği Ø0,6 → Bacak Ucu Radyusları R0,125 → Dış Kenar Radyusları R0,06 → Bant Radyusları R0,04

**261218-048 Üst Plaka (P02):** Plaka Gövdesi → Bağlantı Slotları 0,3125x0,4375 → Göbek Boşluğu Ø1,5 → Preslenmiş Göbek → Köşe Radyusları R0,25

**261218-049 Göbek Pimi (P03):** Pim Gövdesi → Alt Kör Delik Ø0,472 → Dönme Engelleyici Tırnak

**261218-050 Yatak Pulu (P04):** Pul Gövdesi → Konik Delik

**261218-051 Altıgen Yatak Bileziği (P05):** Altıgen Gövde AA1,51 → Konik Delik

**261218-052 Fren Pedalı (P06):** Ayak Plakası → Ayak Plakası Çevre Kesimi → Ayak Plakası Radyusları R0,04 → Pedal Gövdesi → Gövde Tutuş Çizgileri R0,025 → Ayak Tutuş Çizgileri R0,025

**261218-053 Tekerlek Lastiği (P07):** Lastik Gövdesi Ø4,0 → İç Çap Ø3,1275 → Dış Kenar Radyusları R0,2

**261218-054 Tekerlek Ara Halkası (P08):** Halka Gövdesi Ø3,1275 → İç Çap Ø3,0275

**261218-055 Tekerlek Göbek Diski (P09):** Disk Gövdesi Ø3,0275

**261218-056 Tekerlek Yan Flanşı (P10):** Aks Düzlemi → Flanş Gövdesi → Göbek Deliği Ø0,61 → Kenar Radyusları R0,02

**261218-057 Aks Pimi (H1):** Aks Gövdesi Ø0,6

Radyuslar ağacın sonunda; tek istisna Fren Pedalı: ayak plakası radyusları gövde eklenmeden verildi (gövdeyle birleşen arka yüzü radyussuz bırakmak için).

## Kararlar

1. **Malzeme:** çatal ve pedal için şartname yalnız "plastic" diyor; tekerlek çatalında yaygın olduğu için PA Tip 6 seçildi. Ara halka, göbek diski ve yan flanş PP Kopolimer; lastik Kauçuk; plaka Galvanize Çelik; pim, pul, bilezik ve aks AISI 1020. `HM Malzeme` şartnamedeki sözcüklerin Türkçesi, aks piminde `Sarf Malzeme`.
2. **Yan flanş tek dosya (Adet 2):** dönel parça olduğu için P10-b'nin ayna görüntüsü, X ekseni çevresinde 180° döndürülmüş hâliyle aynıdır. Montajda ikinci örnek döndürülerek kondu.
3. **Preslenmiş göbek konisi:** şartnamenin 4–5 basamağa yuvarlanmış koni noktaları plaka, pul ve altıgen bilezikte hafif farklı açılar veriyor, 0,14 ve 0,15 mm³ girişim çıkıyordu. Üç parçada da koni, şartnamenin dairelerine tam teğet hesaplandı (34,458°). Nokta farkı 0,0001 in'den küçük.
4. **Küçük birleşme yamaları:** bacak ucunda önce düşey kenara R0,125, sonra bütün çevreye R0,06; şartname "aynı yarıçapta her düzgün geçiş olur" diyor.
5. **Boyut:** montajdaki dış ölçü (mm). Sipariş ölçüsü şartnamede yok.
6. **Adet:** P10 için 2, ötekiler 1.

## Sapmalar

- **Tekerlek lastiği (P07) hacmi +%0,036.** Şartname metnindeki ölçülerle elle hesap 5,89432 in³ veriyor, model de aynı. Kabul tablosundaki 5,89220 metinle tutmuyor; ölçü metne göre bırakıldı.
- **Taslaklar sabitleme ilişkisiyle (fixed) tam tanımlı,** ölçüyle değil: şartname koordinat veriyor. Kalınlık, derinlik ve radyus ölçüleri adlı ve değiştirilebilir, profil ölçüleri değiştirilemez. Ölçü değiştirerek tasarım amacı sınaması yapılmadı.
- Delikler Delik Sihirbazı ile değil, kesme ile açıldı (pim ve aks geçme çapları, slotlar).
- Yatay ayna ya da desen kullanılmadı; simetrik profiller Ön Düzlem'e göre iki yöne ekstrüzyon.

## Kontrol

11 parçada `Kontrol.Rapor3`: sorun bulunmadı (yeniden kurma hatası, eksik tanımlı taslak, varsayılan ad, adsız ölçü yok). Montajda bütün bileşenler sabit, durum "Tam Tanımlı".
