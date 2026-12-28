# D19 · Karşı dönüşlü rotorlar için R2 kumanda kafası

**Karar** — [D08’in sabit hatveli taşıyıcısı](drone_mech.md) yerine, her rotora ayrı bir kumanda tablası yerleştiren bir seçenek hazırladım. Bu seçenek [ana montaj](../cad/KIZILIZ.step) ve görev filminden bağımsızdır. Alt ve üst rotor kotları sırasıyla 489 ve 565 mm. Pala bağlantıları, dönme merkezinden 40 mm’de sonlanır. [D12’deki](flight_R11.md) palaların başlangıç yarıçapı korunur.

![Alt tabla, bileşenler ve örnek komut](../gorsel/pitch.png)

## Kinematik zincir

Sabit iç boru iki motor dayanağını ve toplam altı doğrusal servo yuvasını taşır. Her rotor için 120° aralıklı üç piston turuncu dış tablaya bağlanır. Üçünün eşit hareketi kolektif hatveyi, aralarındaki farklar iki yöndeki tabla eğimini belirler. Çatal, dış tablanın gövdeye göre dönmesini sınırlar. Yatak üzerinden iç tabla döner. Karşılıklı iki kısa bağlantı, 8 mm kollara ve çift yataklı pala köklerine hareket aktarır. Üst rotorun hatve kolları ters taraftadır. İki tablanın ortak kolektifi düşey itki, fark kolektifi sapma momenti için adaydır. Devir ve kolektif arasındaki gerçek dağılım henüz belirlenmedi.

Hesapta rotor açısı ψ için ek hatve θ = θ₀ + θc cos ψ + θs sin ψ. Karşı kök için ψ + π kullanılır. Koldaki bağlantı noktası 13,5 mm eksenel, ±8 mm teğetsel açıklıkta. Tabla bağlantı yarıçapı 15,69 mm. Servo yarıçapı 20 mm. Geometrik faz kayması ±30,65°. Tabla düzlemine kolektif için 8 sin θ₀, çevrimsel için yaklaşık 8 cos θ₀ × (θc cos ψ + θs sin ψ) mm uygulanır. Üst rotorun yönü ters çevrilir. Çevrimsel açılar radyan cinsindedir. Sabit uzunluğu 11,9 mm kabul edilen bağlantının kapanışı sayısal kök çözümüyle kontrol edildi. Tabla eğiminden doğan ikinci derece yatay kaçıklık ihmal edildi.

| Örnek giriş ve çıkış | Sonuç |
|---|---|
| Kolektif, boyuna ve yanal çevrimsel | 2,00°, 0,76°, 0,50° |
| Alt rotor servo komutları | +0,350 / +0,370 / +0,118 mm |
| Üst rotor servo komutları | −0,441 / −0,205 / −0,192 mm |
| İki kökün bir turdaki hatve aralığı | 1,091° – 2,910° |
| 2 × 361 örnekte en büyük sayısal sapma | 0,00033° altında |

Bu son değer yalnızca ideal model içindeki uyumu gösterir. ±0,8 mm strok seçimi bir varsayımdır. 0,1° hedef hata, 8 mm kol ucunda yaklaşık 14 µm harekete karşılık gelir. 2.600 dev/dak için kökler 43,3 Hz çevrim görür. Sabit çevrimsel komutta bu değişimi dönen tabla üretir. Bu frekansı servoların her turda izlemesi gerekmez.

## Kütle ve doğrulama

[D11](budgets.md) iyimser modül değerleri ile [D17’nin](review_mass.md) bulgularına göre 1,95 kg için aşağıdaki **hedef dağılımı** öneriyorum.

| Uçan modül | Hedef, g |
|---|---:|
| Dört pala | 190 |
| Hücreler ve paket | 320 |
| Tahrik, iki kumanda kafası, altı servo ve güç sürücüleri | 510 |
| Elektronik, algılayıcılar ve haberleşme | 300 |
| Gövde ve iniş takımı | 320 |
| Panel | 135 |
| Isıl donanım ve kablolar | 150 |
| Büyüme payı | 25 |
| **Toplam** | **1.950** |

510 g içindeki ön dağılım iki motor için 260 g, kafa ve yataklar için 100 g, altı servo için 90 g, güç sürücüleri için 60 g. Dolu zarf hesabı 99,16 g verdi. Zarf motor ve servo temsillerini de içeriyor. Gerçek sargılar, mıknatıslar, elektronik, kablo ve dişli kütlelerinin yerine bu değeri koymak çift sayım veya eksik tahmin yaratır. 25 g büyüme payı yalnızca %1,28. Nominal uçan araç 2,41 kg iken önerilen %20 itki payı koşulu 16 g/m³ yoğunlukta sağlanmıyor. Tartım, itki ve güç deneylerine dek kalkış izni verilmemeli.

**Katı kontrolü.** 31 ayrı geometri, 117 STEP katısı. İlk nötr kontrolde çatal mesnetleri ve göbek üst kapağı çevresinde 12 girişim bulundu. Çatal kolu kaydırıldı ve kapak dış yarıçapı 7,60 mm’den 5,25 mm’ye indirildi. Güncel STEP yeniden açıldı. 117 katı geçerlilik kontrolünü geçti. Üçgen sınır kutularıyla ön elemeden sonra incelenen nötr çiftlerde 0,0001 mm³ üzerinde ortak hacim görülmedi.

**Açık konular.** Mafsal gözleri ve servo gövdeleri yerleşim zarflarıdır. Kök omuzlarının yük yolu, mafsal pimleri, iç tablanın dönme kılavuzu, yatak ön yükü ve soğuk yağlama üretim detayına indirilmelidir. 76 mm rotor aralığının esneyen palalarla korunması, karşı tork yetkisi, denetleyici faz ayarı ve servo takılması dinamik tezgâhta sınanmalıdır. D17’nin hafif pala varsayımıyla en az 8 saniyelik devir rampası ayrıca değerlendirilmelidir.

[R2 STEP](../cad/variant/PITCH_R2.step) · [Parametrik Python](../src/pitch.py) · [Açı kayıtları](../cad/variant/Hatve.csv) · [Parça ve eklem verileri](../cad/variant/pitch.json)
