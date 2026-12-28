# R2 · Olay sırası ve hata deneyi

İniş kaydı 100 Hz hızla tekrar okundu. Hesap, arka halat yükünü 0,483'e bölerek toplam askı yükü tahmini yapıyor. İki yanın ideal teker yükleri ve ayrı bir mekanik izin anahtarı zemin temasından üretiliyor. Bu anahtar fiziksel olarak uygulanıp test edilmedi. Uçuş bilgisayarı için bağımsız kanala ihtiyaç var.

| Olay | Önkoşul ve deney |
|---|---|
| Halatları bırak | 6,99 m açılım, kızak kilidi, sağ ve sol yüklerin ayrı ayrı %25'i geçmesi, toplam gerilimin %15'in altına inmesi, 0–80 mm arası radar, düşey hızın mutlak değerinin 0,06 m/s altında kalması ve geçerli veri. Koşulların hepsi kesintisiz 450 ms ve bağımsız temas izni gerektirir. |
| Kademe engeli | Kademenin ayrıldığı doğrulanana kadar direk ve kol katlı kalır. Denetim dışı açmada 30 çakışma gözlendi. |
| Hava aracını indir | Kalkan bırakılır ve gezici 4,15 m ilerler. Kalkan taşınırken 43 mm düşey harekette ayak teması vardır. Manuel inceleyici 0,5 mm pay korur. 295 mm tam indirme için bırakma senaryosu kullanılır. |
| Rotoru başlat | Araç merkezleri yerde 3 m ayrılır. Hareket zarfı, kumanda yeterliliği, güç, enerjinin dönüş payı, en yüksek yükte %20 itki fazlası ve fiziksel yeterlilik aranır. Güncel çalışma tahmini geçemez. |

13 kesme deneyi ve 11 durum geçişi, olumlu ve hatalı örnekleri birlikte değerlendirir. Olağan temas 48,859 s ve kesme 49,45 s oldu. Kısa veri boşluğu, tek yandan kayıp, açık kalmış anahtar, geçersiz ölçüm ve aşırı askı yükü kesmeyi engelledi. Çoklu sensör arızasında bağımsız anahtar olmazsa 45,45 s'de hatalı kesme komutu çıktı. Mekanik izin bu örneği engelliyor. Aynı arıza anahtarın kapalı takılmasıyla birleşirse erken kesme tekrar oluşuyor. Gerçek donanımda ortak nedenlerin ayrıştırılması gerekir.

Bu deneyler hareket yöneticisi için çalıştırılabilir koşullardır. SolidCraft'taki elle sürülen mafsalların tüm komutlarına uygulanan bir güvenlik sistemi yoktur. Görselleştirme senaryosu, henüz izin verilmeyen uçuşu da gösterebilir.

[Deney kodu](../src/events.py) · [Sonuçlar](../kontrol/events.json) · [R2 iniş verisi](../sim/descent.csv) · [Önceki arıza incelemesi](autonomy.md)

