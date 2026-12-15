# Raf deneyi · Aynı hacim, farklı yerleşim

[Uygulamaya dön](../UYGULAMA.md) · [Ölçülere bak](../kontrol/OLCUMLER.md) · [Kesiti büyüt](../views/bilet-gisesi-r1-kesit-x1218.png)

Bir rafın üzerinde 30 mm daha fazla yer açmak istiyorsun. Bankonun yüksekliği sabit kalacak. Rafı taşıyan iki desteğin boyları nasıl değişmeli?

<img src="../views/bilet-gisesi-r1-kesit-x1218.png" width="420" alt="Boyuna kesitte alt raf, banko ve iki düşey orta destek">

## Üç ölçümü karşılaştır

Aşağıdaki başlıklardan SolidCraft CLI ile alınmış ham ölçümlere geçebilirsin. Dosyalarda `bodies` içinde P kodunun küçük harfli karşılığını bul. `bbox.min[2]` ve `bbox.max[2]` o parçanın alt ve üst Z koordinatını verir. Tablodaki tüm değerler mm cinsinden.

| Parça veya ölçü | [Başlangıç](raf-180.json) | [Deneme](raf-210.json) | [Geri dönüş](raf-geri.json) |
|---|---:|---:|---:|
| P11 · Raf alt desteği | 18 → 800 | 18 → 770 | 18 → 800 |
| P12 · Raf | 800 → 818 | 770 → 788 | 800 → 818 |
| P13 · Raf ile banko arasındaki destek | 818 → 998 | 788 → 998 | 818 → 998 |
| P14 · İç tabla | 998 → 1016 | 998 → 1016 | 998 → 1016 |
| **Rafın üstündeki net boşluk** | **180** | **210** | **180** |

**Önce tahmin et.** Sadece toplam hacme ve katı sayısına bakan biri bu değişikliği fark edebilir mi?

<details>
<summary>Çözümü ve kontrol yöntemini göster</summary>

Rafın kalınlığı her seferinde 18 mm. Denemede iki yüzü de 30 mm aşağı iniyor. P11 kısalıyor, P13 uzuyor. Desteklerin kesitleri eşit olduğu için birinden eksilen 196.020 mm³ diğerine ekleniyor. Hacim ve katı sayısı tek başına konum değişikliğini gösteremiyor.

Doğrudan **D25** ölçüsünü kontrol et. P14 altından P12 üstünü çıkar. İlk durumda 998 − 818 = 180 mm, denemede 998 − 788 = 210 mm. Bankonun üst kotunu kullanırsan tabla kalınlığını da yanlışlıkla sayarsın.

</details>

## Kendi sonucunu sınamak için

Bu sayfanın bulunduğu `deneyler` klasöründe aşağıdaki kodu Python ile çalıştırabilirsin. Yalnızca standart kütüphaneleri kullanır. Başlangıç ve geri dönüşte tüm parçaların sınırlarını karşılaştırır.

```python
import json
from pathlib import Path

def oku(ad):
    veri = json.loads(Path(ad).read_text(encoding="utf-8"))
    return {p["name"][:3]: p["bbox"] for p in veri["bodies"]}

ilk, yeni, son = map(oku, ["raf-180.json", "raf-210.json", "raf-geri.json"])
assert len(ilk) == 53 and ilk == son and ilk.keys() == yeni.keys()
assert {p for p in ilk if ilk[p] != yeni[p]} == {"p11", "p12", "p13"}
for model in [ilk, yeni, son]:
    print(model["p14"]["min"][2] - model["p12"]["max"][2])
```

Sırayla `180.0`, `210.0` ve `180.0` görmelisin. Deney kopyası için yeni pafta veya STEP üretilmedi. Teslim belgeleri ilk ayara aittir.
