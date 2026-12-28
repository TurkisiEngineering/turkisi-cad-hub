# SARMAL · Ürün görselleştirmesi

**Açık** ve **kapanmış** görseller aynı kolların iki pozunu gösterir. Kapalı poz, 330 × 300 mm kesitli, merkezden +40 mm ötelenmiş deney mankeni için hesaplanan son denge konumudur. Silüetin okunabilmesi için manken gösterilmez.

Blender sahnesindeki gövde, kapak, ayaklar, ön yastık ve kumandalar CAD modelinin F03–F11 ağlarından gelir. Her kolda sayısal modelin 13 istasyonu arasına kübik eğri yerleştirilir. Bu hat üzerinde örme kılıf, bilezikler ve pişmiş toprak tonundaki yuvarlak uçlar modellenir. Kumaş, baskı, dikiş, renkler ve yüzey kabartmaları endüstriyel tasarım önerisidir. Kumaşın gerçek buruşması, kolun düşey sarkması ve emniyet piminin kapalı pozdaki erişimi burada hesaplanmadı.

**Yeniden üretim** için proje dizininde Blender 5.3 ile aşağıdaki komut kullanılabilir. Çalıştırma aynı adlı stüdyo dosyalarını günceller.

```powershell
& 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' --background --factory-startup --threads 3 --python-exit-code 2 --python .\08_Kod\studio.py -- open close
```

Sondaki iki poz adından önce `draft` eklenirse düşük çözünürlüklü önizlemeler üretilir. Kaynak ölçüler milimetre, Blender sahnesinin birimi metredir.
