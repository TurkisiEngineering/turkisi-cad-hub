# GIF kontrolü · 17 Aralık 2026

**Karar — GEÇTİ.** Üç GIF de açılıp kapanıyor ve kesintisiz tekrarlanıyor. Bu inceleme yalnızca animasyon çıktıları içindir. CAD onayı veya fiziksel strok doğrulaması sağlamaz.

Her dosyanın 120 karesini çözdüm. Görüntüler 1080 × 760 piksel, çevrim 6,36 saniye ve tekrar sayısı sınırsız. 61 farklı poz var. Dönüşteki 59 ara kare, açılıştaki eşleriyle piksel düzeyinde aynı. Mekanizma kadraj içinde kalıyor. Kapalı, ara ve açık görünümlerde kol, mil ve bağlantıların hareketi seçiliyor.

| Dosya | Orta poz | Açık poz | Uyarı |
|---|---|---|---|
| mengene-95.gif | 47,5° ve 43,8 mm | 95,0° ve 55,3 mm | “Mil, yuva dibini geçiyor” yazısı 33–87. karelerde görünür. |
| mengene-53.gif | 26,5° ve 35,6 mm | 53,0° ve 45,5 mm | Yuva dibi eşiği aşılmadığı için görünmez. |
| mengene-sade.gif | 95° çalışmasının orta pozu | 95° | Sayaç ve uyarı yok. |

Kare numaraları sıfırdan başlar. `motion.export.json` ve `motion.export53.json` dosyalarının 10–70. örneklerini ve ters sırasını kullandım. P03 yönünden kol açısını, P06 üst mafsalının sabit muyluya uzaklığındaki azalmadan mil çekilmesini hesapladım. Açık pozlarda sırasıyla 55,31822 ve 45,45796 mm elde ettim. İki sayaçlı GIF'in bütün karelerinde tek ondalıklı rakamların beklenen biçimiyle görüntü korelasyonu 0,997 üzerinde kaldı. Üç dosyada da vida ucunun hesaplanan izdüşümü hareket boyunca vida üzerinde kaldı.

95° animasyonunda uyarı, çekilmenin 45,536524 mm sınırını geçtiği 55 karenin tamamında ve yalnızca o karelerde var. Sade sürümü paylaşırken aynı girişimin bulunduğunu ayrıca belirtmek gerekir. 53° sürümünde uyarının olmaması diğer parçaların çarpışmasız çalıştığını göstermez.
