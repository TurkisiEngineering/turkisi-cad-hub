# Model günlüğü · seramik-karo · r1

- Program: build123d (kart draft), MCP 0.3.92 üzerinden 0.13.0 ve betik ile 0.14.0
- Model: [seramik-karo-r1.py](seramik-karo-r1.py)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- Tarih: 2026-12-15
- Hazırlayan: cad-modeler

## R1 · Modelin kuruluşu

Orijin düz arka yüzün sol alt köşesi. +Z ön yüze bakar. Önce kesintisiz dikdörtgen taban, ardından +Z yönünde beş prizma birleşimi. A, B, C yüzlerinde taban görünür. İki eğik doğru kendi XY uç çiftlerinden hesaplanır. Saklı boylar ve fotoğraf geometrinin girdisi değildir. Köşe için aşağıdaki yerel düzeltme yapıldı. Önceki inceleme bulgusu yok.

| Parametre | mm | Özellik ve ölçü bağı |
|---|---:|---|
| width | 150 | base-plate, D1, D4, D7, D17, D29 |
| depth | 150 | base-plate, D2, D10, D14, D33 |
| base | 7 | base-plate, D18–D25, D36 |
| low | 2 | d-terrace, D21, D37 |
| mid | 4 | e-crown, f-center, D22, D23, D38 |
| high | 5 | g-strip, h-band, D24, D25, D39 |
| strip_w | 31 | g-strip, D3, D4, D5, D7, D27, D28, D30, D34 |
| band_base | 69 | h-band, D6 nominali, D7, D30 |
| band_top_w | 28 | h-band, D17, D26, D29 |
| triangle_h | 47 | h-band, D8, D10, D31 |
| band_h | 37 | h-band, D9, D10, D31 |
| top_h | 27 | e-crown, D10, D11, D14, D33 |
| block_y | 55 | f-center, D12, D14, D32 |
| block_h | 50 | f-center, D13, D14, D32 |
| recess_w | 21 | d-terrace, D15, D27 |
| block_w | 48 | f-center, D16, D17, D28 |
| corner_trim | 0.001 | h-band, yalnız D6, D34, D35 yerel farkı |

Türetilmiş konumlar ve kontroller betikteki `make_tile` işlevinin başındadır. D36 aynı taban düzlemindeki iki farklı bölgenin farkıdır. Profiller özellik adı ve `-profile` son ekiyle tanımlandı.

## Aşama ölçümleri

Beklenti, [alan hesabı](PARAM_TABLE.md) üzerinden her prizmanın çıplak tabana eklediği hacimdir. Her adımda hedef X ve Y sınırları 0..150, Z alt sınırı 0 mm. Beklenen üst sınırlar sırayla 7, 9, 11, 11, 12 ve 12 mm. Her birleşim sonrası MCP'de `show`, `measure`, doğrudan hacim ve sınır kutusu sorgusu kullanıldı. Betik de her adımı aynı CAD sorgularıyla denetledi. Tablo iki yolda alınan sonuçları gösterir.

| Aşama | Beklenen mm³ | Ölçülen mm³ | X / Y / Z sınırları (mm) | Katı | Yüz / kenar | Geçerli / manifold |
|---|---:|---:|---|---:|---|---|
| base-plate | 157500 | 157500.00000000003 | 0..150 / 0..150 / 0..7 | 1 | 6 / 12 | evet / evet |
| d-terrace | 164010 | 164010.0 | 0..150 / 0..150 / 0..9 | 1 | 12 / 30 | evet / evet |
| e-crown | 176862 | 176862.0 | 0..150 / 0..150 / 0..11 | 1 | 14 / 36 | evet / evet |
| f-center | 186462 | 186462.0 | 0..150 / 0..150 / 0..11 | 1 | 17 / 45 | evet / evet |
| g-strip | 209712 | 209712.0 | 0..150 / 0..150 / 0..12 | 1 | 18 / 48 | evet / evet |
| h-band, ilk deneme | 234707 | 234706.99999999997 | 0..150 / 0..150 / 0..12 | 1 | 24 / 61 | evet / hayır |
| h-band, yerel düzeltme | 234706.9999976923 | 234706.99999769227 | 0..150 / 0..150 / 0..12 | 1 | 24 / 65 | evet / evet |

## Alt birleşimdeki tekil kenar

İlk denemede `corner_trim=0`. Katı sorgusu 1 ve `is_valid=True` olmasına rağmen (31,0,7) ile (31,0,12) arasındaki tek dik kenarı dört yüz paylaştı. 61 kenarın birinde bu sorun görüldü. `is_manifold=False` ve MCP `validate` sonucu FAIL, hem B-rep hem ağda birer çoklu kenar. Bu deneme teslim edilmedi.

G sonrasındaki gövdeden H yeniden kuruldu. H'nin alt sol ucundan X yönünde 0.001 mm kırpıldı. Bu, modelleme için seçilen yerel bir ayrım olup pafta ölçüsü veya imalat toleransı değildir. Dikey kesme düzlemi X=31.001. Üstten bakıldığında H'nin yeni alt ucu (31.001,0) ve aynı eğik doğru üzerindeki başlangıç (31.001,0.0009230769230769232) olarak köşe sorgusundan okundu. Z=7 ve 12 mm'de aynı XY çiftleri bulunuyor. Şerit sınırı (31,0) ve 7 mm taban korunuyor. D6'nın alt kenarı 68.999 mm, D34 farkı +0.001 ve D35 farkı +0.0009230769230769232 mm. H dışındaki ana doğrular değişmedi.

Yerel üçgenin alanı 0.001 × (0.001 × 84 / 91) / 2 = 0.00000046153846 mm². Alan H'den B'ye geçti. Üst yüz sorgusunda H 4998.999999538462, B 2430.0000004615385 mm². Hacim etkisi −5 × 0.00000046153846 ≈ −0.0000023076923 mm³. V1 nominali 234707 mm³ olarak korunur. MCP `validate` yeniden çalıştırıldığında PASS, tek kapalı katı, açık veya çoklu kenar yok. Yüz komşuluğu sorgusunda 65 kenarın her biri tam iki yüze bağlı.

## Yeniden çalıştırma

Depo kökünden `.venv/Scripts/python.exe out/seramik-karo/seramik-karo-r1.py` aşama ölçümlerini gösterir. Betik, dosya yazmadan `part` nesnesini üretir. Aşağıdaki komşuluk sınaması aynı B-rep kenarını paylaşan ayrı yüzleri sayar.

```python
import runpy
model = runpy.run_path("out/seramik-karo/seramik-karo-r1.py")
part = model["part"]
for edge in part.edges():
    count = sum(any(edge.is_same(t) for t in face.edges()) for face in part.faces())
    if count != 2:
        print(tuple(edge.start_point()), tuple(edge.end_point()), count)
for face in part.faces():
    if face.normal_at().Z > 0.99:
        print(face.area, face.bounding_box())
print(model["make_tile"](block_w=46).volume)
```

Ayrı örnekte `block_w=46` ile ölçülen hacim 234390.99999769233 mm³. Ana R1 parametresi 48 mm olarak kaldı. İlk denemeyi yinelemek için `make_tile(corner_trim=0, trace=True)` kullanıldığında betik son adımda ölçümü yazıp çoklu kenar nedeniyle ValueError ile durur. Üretim kararı ve STEP incelemesi bu günlüğün kapsamı dışındadır.
