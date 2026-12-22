# Marvin Max · Değiştirilebilir robot tabanı

Tek parça taban aşındığında şasiyi sökmeden iki ayrı pabucu değiştirmek istiyoruz. Birini çıkarırken diğeri yerinde kalmalı. Sağ ve sol ayağın her ikisinde de bunu göster.

[26 parçalı çalışma montajı](Ayaklar.step) · [Tam robot (ZIP)](marvin_bot_max.step.zip) · [Ölçüm sonuçları](ayak-test.json) · [Kaynaklar ve kusurlar](KAYNAK.md)

## Yayında CAD ajanına verilecek görev

`Ayaklar.step` dosyasını bir çalışma kopyası olarak aç. Yalnızca `left_foot_sole`, `left_foot_base`, `right_foot_sole` ve `right_foot_base` bileşenlerini yeniden tasarla. Diğer 22 parçayı adlarıyla, ölçüleriyle ve montaj konumlarıyla koru. Mevcut boşluklara, delikli plakadaki kirişlere ve bağlantı ayaklarına göre tasarım yap.

1. **Arayüzü çıkar.** Dünya koordinatında ölçü birimini, zemini, eş parçaları ve yük taşıyan yüzeyleri belirle. Orijinal şasi ile taban arasında ne kadar boşluk var? Bu boşlukta hangi özelliklerin birbirine temas edeceğini kesitte göster.
2. **Servis kartuşunu tasarla.** Her ayakta ön ve arka aşınma pabuçları, bunları yönlendiren bir taşıyıcı, şasiye işlenmiş karşılık ve bağımsız sökülebilir tutucular kullan. Güvenilir bir geometrik durdurma ve yanlış yönde takılmayı önleyen asimetrik anahtar ekle. Kilitli ve bakım konumlarında bağlantıyı göster. Tek büyük blok ya da birbirine kaynatılmış parçalar kabul edilmez.
3. **Dış sınırı koru.** Ayak merkezleri Y = ±100 mm. Yeni parçaların her biri X = −90…150 mm, merkezden Y = ±55 mm ve Z = 0…7,5 mm sınırında kalsın. Zemine iki pabuç da Z = 0 düzleminde bassın. Yalnız pabuçlar zemine değsin. Dış hatlarda orijinal ayak izini aşma. Kirişlerin Z = 7,5 mm düzlemindeki oturma yüzeylerini ve mevcut montaj eksenlerini koru.
4. **Değişim sırasını kanıtla.** Her pabucu sırayla çıkarıp tak. Kilitlerin sökülüşünü de modelle. Kılavuz boyunca kayar yüzeylerde taraf başına 0,20–0,30 mm hedef boşluk kullan. İstenen oturma ve durdurucu temaslarını ayır. Her doğrusal hareketi en çok 1 mm adımla kontrol et. Kritik aralıkta adımı küçült. Sadece başlangıç ve son pozların görüntüsü yeterli olmaz.
5. **Ayna ve bütçe kontrolü yap.** Yeni sol parçaları Y = 0 düzleminden aynalayıp sağ karşılıklarıyla karşılaştır. Parça başına hacim farkı en çok %0,1 olsun. Ana referans noktaları 0,05 mm içinde eşleşsin. Başlangıçtaki iki katmanın toplam hacmini ve aşağıdaki varsayımsal kütle bütçesini aşma. Tüm yeni tutucuları ve bağlantı elemanlarını hesaba kat.
6. **Bileği denetle.** Yeni şasi ve kilitlerle bilek artısı arasındaki nötr minimum mesafe en az 37,5 mm, pabuçlarla en az 42,0 mm olsun. Altta tarif edilen dokuz deney konumunda en yakın noktaları da işaretle. Yeni ve değiştirilen parçalarla diğer katılar arasında çift başına 0,01 mm³ üstünde ortak hacim olmasın. Önceden var olan model kusurlarını ayrı bildir.
7. **Teslim et ve tekrar aç.** Düzenlenebilir CAD modeli, isimli ve ayrı katılar içeren `Marvin-Ayak-R1.step`, sağ/sol parça listesi, kilit kesiti, sökme sırası ve karşılaştırmalı sonuç tablosu ver. Çıktı STEP’i yeni oturumda tekrar oku. Her yeni parçada pozitif hacim, kapalı ve geçerli geometri, seçilen arayüz ölçüleri ve pozisyonları kontrol et.

## Jürinin referans ölçüleri

Her iki ayakta da OCP ile aynı sonuç elde edildi. Sayılar özgün STEP koordinatlarındadır.

| Bileşen | X × Y × Z, mm | Z aralığı, mm | Hacim, mm³ |
|---|---:|---:|---:|
| foot_sole | 240 × 110 × 3 | 0…3 | 68.389,795 |
| foot_base | 230 × 100 × 4 | 3,5…7,5 | 34.476,232 |
| ankle_cross | 44 × 52,6 × 30 | 45…75 | 17.394,651 |

- **Başlangıç boşluğu** taban ile şasi arasında 0,50 mm. Bu değer bağlantı özelliklerinin oturma koşulunu tek başına belirlemez.
- **Bir ayak için hacim üst sınırı** 102.866,03 mm³. Şasi, pabuçlar, taşıyıcı, tutucular ve eklenen bağlantı elemanlarının tamamı sayılır. Önceden var olan 11 sabit parça bu hesaba girmez.
- **Karşılaştırmalı kütle üst sınırı** 175,154 g. Ders varsayımı olarak şasi ve taşıyıcı için 2,70 g/cm³, pabuç için 1,20 g/cm³, çelik bağlantı için 7,85 g/cm³ kullan. Başlangıç değeri 34,476232 × 2,70 + 68,389795 × 1,20 = 175,15358 g. Bu değer gerçek robotun ölçülmüş kütlesi değildir.
- **Bilek deneyinin merkezi** (0, ±100, 60) mm. Kopya ankle_cross gövdesine bu merkez etrafında sabit dünya X ekseninde −8°, 0°, +8°, ardından sabit dünya Y ekseninde −15°, 0°, +15° uygula. Dokuz kombinasyonu her iki tarafta ayrı dene. Yeni taban takımı ile arada en az 28,0 mm kalsın. Geometrik alt sınır yaklaşık 28,15 mm. Hesapta 60 − 15 − 22 sin(15°) − 26,3 sin(8°) − 7,5 kullanıldı. Bu deney yalnız yeni parçalarla bilek artısı arasındaki boşluğu inceler. Gerçek robot hareket limitleri veya yürüyüş onayı sağlamaz.

Sağ arka ayakkabı kapağı kaynakta çok eksik. Mevcut haliyle koru ve eksik kapağın bulunması gereken alanı yeni mekanizma için kullanma. Sol kapağın Y = 0 aynasını ilave engel kabul et. Her iki tarafta da korunan parçaların ve yeni parçaların çakışma denetimini ayrı raporla. Tasarım üretim ve kullanım onayı gerektiren bir eğitim çalışmasıdır.

## Yayın akışı

| Zaman | İşlem |
|---|---|
| 00–05 dk | Tam robotu göster, alt montajı aç ve kaynak kusurunu bul. |
| 05–12 dk | Şasi, taban, 0,5 mm katman aralığı ve ağırlık bütçesini ölç. |
| 12–28 dk | Taşıyıcı ve iki aşınma pabucunu tasarla. Kilit kesitini takipçilere göster. |
| 28–40 dk | Sağ ayağı türet, kilidi sök ve hareket boyunca çakışmaları kontrol et. |
| 40–50 dk | Bilek deneyini ve hacim tablosunu göster. |
| 50–60 dk | STEP’i yeniden aç, tek tek kabul maddelerini değerlendir ve izleyici sorularını al. |

![Sol ayak ve bilek, açıklama için ayrılmış bileşenler](Ayak-Modulu.png)
