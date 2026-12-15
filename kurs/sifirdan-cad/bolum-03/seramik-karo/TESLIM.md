# Kabartmalı seramik karo · Rev C / R1

**3B teslim dosyası [seramik-karo-r1.step](seramik-karo-r1.step).** Birim mm. Bu klasörün ZIP kopyası, dersin girdi dosyalarını ve bağımsız denetim kayıtlarını da içeren yerel çalışma arşividir.

| Amaç | Dosya |
|---|---|
| Ölçülere ve alanlara hızlı bakış | [Üç sayfalık Türkçe rapor](seramik-karo-r1-rapor.pdf) |
| Parametreleri düzenleme | [build123d kaynağı](seramik-karo-r1.py) ve [model günlüğü](MODEL_LOG.md) |
| Yüzleri karşılaştırma | [İzometrik](views/seramik-karo-r1-izo.png) · [Üst görünüş](views/seramik-karo-r1-ust.png) · [Görünüş dizini](VIEWS.md) |
| Kotların anlamı | [Ölçülerin kaynağı](kontrol/kotlar.png) · [Dört kotu gösteren kesit](views/seramik-karo-r1-kesit-x110.png) |
| Alt kenarı inceleme | [Büyütülmüş birleşim](kontrol/kose.png) · [Ölçüm tablosu](VERIFY_R1.md) |
| Beklenen hacim ve alanlar | [Kaynak incelemesi](RE_INTAKE.md) · [Bölge hesabı](PARAM_TABLE.md) · [Şartname](DESIGN_SPEC.md) |
| Bağımsız kontroller | [Tasarım incelemesi](REVIEW_R1.md) · [Kaynak sapmaları](DEVIATION_R1.md) · [STEP karşılaştırması](EXCHANGE_R1.md) · [Çıktı incelemesi](OUTPUT_REVIEW_R1.md) |

## Modeli açma ve düzenleme

STEP dosyasını mm birimiyle açın. Düz arka yüz Z=0 düzlemindedir. Yüz planına +Z tarafından bakıldığında X sağa ve Y yukarı yönelir. Paftadaki 0, +2, +4 ve +5 mm etiketleri arkadan 7, 9, 11 ve 12 mm kalınlığa karşılık gelir.

Parametreler Python kaynağındaki `make_tile` işlevindedir. Python 3.12 ve build123d 0.14.0 ile dosya doğrudan çalıştırıldığında modelin yapım aşamaları ölçülür. Özgün revizyonu korumak için değişiklikleri ayrı bir kopyada deneyin. Örneğin aşağıdaki kodu kaynakla aynı klasörde ayrı bir Python betiği olarak çalıştırabilirsiniz.

```python
import runpy
from build123d import export_step

make_tile = runpy.run_path("seramik-karo-r1.py")["make_tile"]
deneme = make_tile(block_w=46.0, trace=True)
export_step(deneme, "karo-deneme.step")
```

Bu örnek, orta dikdörtgenin genişliğini değiştirir. Kontrol kayıtları yalnızca teslim edilen R1 sürümü için geçerlidir.

## Kullanım sınırı

Uzun eğik kenarın alt ucuna, dört yüzün tek kenarı paylaşmasını önlemek için X doğrultusunda 0.001 mm yerel kırpma uygulandı. Girintiler dolu kaldı. Bu ayrım sayısal model içindir.

İç ölçüler fotoğraftan tahmin edilmiş nominal değerlerdir. İlan sahibinden iç yerleşim ve birleşim biçimi, gövde kalınlığı ve arka yüz, kalınlık aralığının referansı, kenar profilleri, radyüsler, çıkma açısı, sır ve pişme payları ile imalat toleransları teyit edilmelidir. R1 kalıp veya seri üretim onayı içermez.
