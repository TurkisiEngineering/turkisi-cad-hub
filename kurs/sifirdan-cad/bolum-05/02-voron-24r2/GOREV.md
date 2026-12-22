# VORON 2.4r2 • Dört köşeyi aynı anda hızlandır

**İzleyiciye soru**
Motor kasnağını 16 dişten 20 dişe büyütürsek mevcut 188 mm kayış hâlâ takılabilir mi? Çıkış milini oynatmadan bu değişikliği dört köşeye nasıl uygularız?

[Çıplak aktarma](Aktarma.png) · [Komple modül](Modul.png) · [Tek köşe STEP](01-Z-Drive-A.step) · [Dört köşe STEP](02-Z-Drive-4.step) · [Tam makine (ZIP)](kaynak/Voron_2.4r2_Assembly_STEP.zip)

## CAD ajanına verilecek görev

VORON 2.4r2 yazıcının dört Z tahrikinde motorun bir devrinde oluşan doğrusal hareketi 8 mm'den 10 mm'ye çıkar. Çıkış mili, 80 dişli kasnak, rulmanlar, 9 mm kayışa çalışan 20 dişli çıkış kasnağı ile gövdenin makineye bağlandığı noktalar sabit kalsın. Aynı NEMA17 motoru ve 6 mm eninde, 188 mm nominal boyda kapalı GT2 kayışı kullan. Tüm geometriyi milimetre cinsinden çalış.

1. **Ölçüm ekibi** tek köşe montajını açsın. Motor ve çıkış milinin eksenlerini silindirik yüzeylerden çıkarsın. Mevcut eksen aralığını, kayış düzlemini ve aktarım oranını ölçsün. Motor kasnağıyla çıkış kasnağını renklerle ayırsın.
2. **Tasarım ekibi** 20 dişli motor kasnağını Ø5 mm delik ve 6 mm kayış için tasarlasın. Kayışın hatve doğrusu boyunca gereken mil aralığını hesaplasın. Motor plakasını, gergiyi ve gerekirse yerel muhafaza boşaltmalarını bu konuma göre revize etsin. Gergi mekanizması nominal konumun iki yanında en az 1 mm mekanik ayar sağlayabilsin.
3. **Montaj ekibi** iki öneriyi montajda birleştirsin. Sabit eksenleri ve 1 mm yükseklik farkını koruyarak motoru tek köşe koordinat sisteminde yalnız Y yönünde konumlandırsın. Aktarmayı diğer üç köşeye kendi yerel yönlerine göre taşısın. Dört köşeye aynı global ötelemeyi vermenin sonucunu göstererek kontrol etsin.
4. Yeni kayış yolunu iki teğet ve iki yayla üret. Motoru 0–360° arasında 5° aralıklarla sür. Dişli temaslarını ve tasarlanmış geçmeleri ayrı raporla. Kasnak flanşlarını, kayışı, gergiyi, gövdeyi ve bağlantı elemanlarını istenmeyen çakışmalar açısından karşılaştır.
5. Kaynak dosyaları koru. Değişen parçaları düzenlenebilir model ve STEP olarak, tek köşe ile dört köşe revizyonlarını ayrı montajlar olarak teslim et. Önce–sonra görünüşleri, malzeme listesindeki farkları, kullanılan kısıtları ve sayısal kanıtları ekle. Kontrol yazılımı için dört Z motorunu kapsayan öneriyi bir metin dosyasında açıkla. Canlı makineye yükleme yapma.

## Yayındaki karar kapıları

| Zaman | Ekranda göster | Kabul ölçütü |
|---|---|---|
| 0–3 dk | Çıplak tahrik ve tam montaj | Turuncu motor kasnağı ile mavi çıkış kasnağı doğru tanımlanıyor. |
| 3–7 dk | İki kasnak ekseni ve kayış kesiti | Ölçülen mil aralığı ve ideal hatve hesabı ayrı ayrı gösteriliyor. |
| 7–15 dk | Yeni kasnak, motor plakası ve gergi | Kayış nominal hatve boyu 188,00 ± 0,05 mm. Kasnakların kayış orta düzlemleri en fazla 0,10 mm şaşıyor. |
| 15–20 dk | Dört köşede yerel ötelemeler | Sabit mil ve makine bağlantı konumları en fazla 0,02 mm değişiyor. Tüm köşeler aynı doğrusal ilerlemeyi üretiyor. |
| 20–25 dk | Hareket ve çakışma raporu | 73 örnekte istenmeyen yeni katı kesişimi yok. Bir motor devrinde 10,00 ± 0,01 mm ilerleme hesaplanıyor. |

Toleranslar yayın alıştırmasının değerlendirme hedefleridir. Aynı devir ve aynı motor momentinde hız kazancının karşılığını tartışın. Kayış ön gerilimi, motor yükü, tutma momenti ve gerçek kasnak profili doğrulanmadan üretim onayı vermeyin.

**Sunucu için** [Çözüm anahtarı ve ölçüm raporu](DOGRULAMA.md) · [Kaynak ve lisans](KAYNAK.md)
