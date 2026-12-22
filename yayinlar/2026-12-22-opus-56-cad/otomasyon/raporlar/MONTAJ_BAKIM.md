# MONTAJ, SÖKÜM VE BAKIM

Değerlendirme model ölçülerine ve deneyime dayanır. Montaj denenmedi. Ölçüler CAD'den, θ = 0°'da okundu.

## Montaj sırası

| sıra | alt montaj | bağlanma | not |
|---|---|---|---|
| 1 | 01 gövde: taban, dikmeler, üst tabla | cıvata ve pim | önce taban düzleme alınır |
| 2 | 04 kam mili: dört yatak levhası, ana mil, kamlar, kollar | tabana cıvata | tezgâhta toplanır, tek parça yerine konur |
| 3 | 02 tahrik: motor, redüktör, ara mil, sınırlayıcı, kayış | motor ve redüktör plakaya alttan M6, plaka tabana 4 x M8 | kayış gergisi motor plakasının kaydırılmasıyla verilir (8 mm yol) |
| 4 | 03 Cenevre ve tabla | merkez yatağı üst tablaya; tabla mil flanşına 6 x M6 | önce kilit yayı, sonra pim açısı ayarlanır; en son Ø2 kesme pimi takılır |
| 5 | 06 pres, 09 üst platform | üst tablaya cıvata ve pim | çekme çubuğunun uçları çatallara M10 dişle takılır ve Ø3 pimle emniyete alınır; strok sonu koç ucunun M12 dişi ve kontra somunuyla ayarlanır; gergi somununun sol diş seçimi açıktır (E15) |
| 6 | 05 robot | üst tablaya | kaldırma kovanı ve kremayer yağlanarak takılır |
| 7 | 07 parça ve 08 burç magazinleri, 10 tahliye | üst tablaya | oluk iki ayağıyla kaynaklı tek parçadır; burç kanalı ayaklarına 4 pimle oturur (arkada 2 x Ø5, önde 2 x Ø3) |
| 8 | 13 kapama yayları | kollar kapalı konumdayken | yaylar ön yüklüdür, sıkıştırma aparatı gerekir |
| 9 | 11 muhafaza | dikme köşebentleri, kiriş vidaları, paneller | paneller tek tek sökülür |

## Bakım erişimi

| iş | nasıl yapılır | CAD'e göre durum |
|---|---|---|
| Parça ve burç doldurma | makine durdurulur, üst sacdaki turuncu kapaklar yana döndürülür, parçalar yukarıdan bırakılır | ağızlar kulelerin tam üstünde: parça için iş parçası çapı + 10 mm (Ø50), burç için Ø28. Kule ağzından saca 139 ve 82 mm serbest düşme var |
| Koç ucu değiştirme | ön kapıdan; uç vidalıdır, kontra somun gevşetilir | Koç ucu θ = 0°'da Z 435–477, altında 35 mm boşluk var |
| Kayış değiştirme | sol alt panel sökülür, motor plakası gevşetilir | kayış sınırlayıcı tarafında, dış yatağın dışındadır; ara mil sökülmez |
| Tork sınırlayıcı ayarı | sol alt panel sökülür, ayar somunu çevrilir | somun ara milin sol ucunda, X −289..−281 |
| Kesme pimi değiştirme | ön alt panel sökülür, tabla 0°'a alınır | pim dik milde Z 168'de; kırık parça zımbayla çıkarılır |
| Yay değiştirme | ilgili alt panelden | kılavuz pimli yaylarda kol geri çekilir |
| Kam değiştirme | ana mil sökülür | **zor iş**: kamlar tek parçadır ve milden eksenel çıkar. Dört yataktan sağ dıştaki sökülür, kollar kaldırılır. İki parçalı kam göbeği bu süreyi kısaltır, yapılmadı |

## Üretim yöntemi

| parça grubu | yöntem | dikkat |
|---|---|---|
| Taban, üst tabla, yatak levhaları | plaka, CNC freze | yatak delikleri tek bağlamada işlenir |
| Kamlar | 42CrMo4 plaka, CNC freze, profil taşlama, nitrürleme | profil `kam_tablosu.csv` noktalarından işlenir |
| Miller | taşlanmış mil, kama kanalı freze | yatak yerleri h6 ya da k6; resimde belirtilecek |
| Cenevre çarkı ve sürücü | 42CrMo4, CNC freze, nitrürleme | pim-yarık boşluğu 0,05 mm |
| Muhafaza | profil boru, polikarbonat levha | takozlar profile kaynaklanır, sonra diş açılır |
| Rulman, segman, vida, kama, kayış, yay, motor | satın alma | tipler parça listesinde; katalog seçimi doğrulanmadı |

## Güvenlik notu

Doldurma ağızları açıkken elin hareketli parçaya uzaklığı yeterli sayılmaz. Kapaklar yalnız makine dururken açılmalıdır; kapak anahtarı modelde yoktur.

## Değerlendirilmeyenler

- Takım (anahtar, çektirme) erişimi modelde takım gövdesiyle denenmedi. Motor plakasının öndeki iki M8 vidası, kayış gerildikten sonra redüktör ve motor gövdesinin altında kalır: baş üstünde yaklaşık 28 mm yer var, düz anahtar üstten girmez, kısa L anahtar gerekir.
- Söküm süreleri ve kaldırma noktaları hesaplanmadı.
- İmalat resmi ve tolerans zinciri çıkarılmadı.
