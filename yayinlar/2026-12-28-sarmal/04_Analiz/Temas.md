# D01 · Koldaki eğrilik ve temas

**Hesap, insan deneyi değil.** Kolların kökleri (±275,10) mm. Yön +Y. Manken, R24'teki dokuz genişlik ve derinlik birleşiminin her biri için −40, 0, +40 mm yana taşınan rijit elipstir. Merkez yüksekliği y = 35 + derinlik/2. Tarama nüfus kapsaması vermiyor.

Her kolda 12 × 36 mm uzunluk, dört hücrelik üç bölgede k = 650, 530, 440 N·mm/rad ve M₀ = 0, 30, 65 N·mm varsayıldı. Tek taraflı ön yük ve 0–17° açı sınırı gerçek kuponla ölçülmelidir. Her hücre sabit eğrilikte, teğetin orta nokta entegrasyonu 6 mm adımlı. Tel ekseni 22 mm içeride. Her kolun çekişi u = 22 Σq, q radyan. İdeal hareketli makara gerilimleri eşitler. Tambur stroku s = (uR+uL)/2.

L-BFGS-B çözümü her kolda Σ[kq²/2 + (M₀−22T)q] + Σ[K Δl δ²/2] toplamını yerel olarak küçültür. K = 0,008 N/mm² birim boydaki varsayımsal yay katsayısı. δ, 48 mm yarıçaplı kol ile en yakın elips noktası arasındaki pozitif ezilme. Uç örneklerde yarım trapez ağırlığı kullanılır. FR ve FL normal kuvvet büyüklüklerinin koldaki toplamıdır. Vektörel bileşke, gerilim veya basınç olarak okunmamalı. T = 0…8 N, 0,25 N artımlı. Her adımda önceki denge başlangıç kabul edildi. İlk sınır ihlali gerilimde 18 kez aralık yarıladıktan sonra son kabul edilebilir duruşla kesildi. Limitler ortalama 54 mm çekiş ve her kol için merkeze en az 58 mm eksen açıklığıdır. İkincisi sanal sınırdır. Gerçek donanımda bağımsız algılama, pay ve duruş doğrulaması gerekir.

**A taraması** 7 çift taraflı, 8 tek taraflı, 6 temassız ve 6 giriş engelli yerleşim verdi. Giriş engelli 420 mm genişlik ve ±40 mm ötelenmiş modeller açık durumda dahi yaklaşık 23 mm çakıştı. Bunların hesaplanan yükleri çalışma noktası sayılamaz. 330 × 300 mm, +40 mm örneğinde ilk pozitif sağ yük 1,5 N, sol 3,25 N tel adımındadır. 3 N'da sağ 9,08 mm, sol 15,11 mm çekilir. 8 N'da 30,55 ve 32,71 mm, ortalama 31,63 mm, normal yükler 0,659 ve 0,429 N. Son durumda iki kolun yay enerjileri toplamı 0,234 J civarındadır. Bu değer kılıfı, hareketli tahriki ve ezilme enerjisini içermez.

**B taraması** için `08_Kod/contact.py` içindeki `sensitivity()` y tabanını 90 mm yapar ve kol başına 34 mm çekişte durur. Giriş engelli örnekler dışarıda, negatif kaçıklık pozitifin aynasıdır. `Mesafe.csv` içinde pullR ve pullL sütunları B sürümünü belirtir. `Duyarlilik.csv` A örneğinin örnekleme ve dolgu katsayısı taramasıdır.

**Kapsam** Düzlem dışı sehim, burulma, sürtünme, tendon uzaması, atalet, geri sıçrama, histerezis, solunum ve doku modeli yoktur. Sanal temaslar geçiş boyunca sürekli çarpışma garantisi vermez. Her iki kolda yük hücresi, işaretli eklemler, basınç haritası ve hareketli mankenle eşzamanlı ölçüm yapılmadan bu sayılar güvenlik kanıtı olamaz.

Tekrar çalıştırmak için proje kökünde `.venv\Scripts\python.exe 08_Kod\contact.py` ve ardından `python 08_Kod\contact_plot.py` kullanılır.
