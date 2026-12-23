# Kaynak kılavuzu

Model elle çizilmedi. Buradaki Python betikleri SolidCraft komutlarını yazar, SolidCraft da modeli penceresiz kurar. Bir ölçüyü değiştirmek için betiği değiştirip modeli yeniden kurun; `.sc` dosyasını elle düzenlerseniz bir sonraki kurulum onu geri alır.

## Gerekenler

- SolidCraft 0.59.0. `solidcraft-cli` komutu PATH içinde olmalı; değilse `sc.py` içindeki `CLI` satırına tam yolunu yazın.
- Python 3.12 ve `numpy`, `scipy`, `trimesh`, `python-fcl`, `manifold3d`, `matplotlib`. Yalnız `kam_temas.py` için `build123d`.
- 16 GB bellek. Kurulum aşama aşama kaydedilir; bellek yetmezse aynı komut kaldığı yerden sürer.
- `PMC_INSA` ortam değişkeni ara dosyaların klasörüdür. Proje klasörünün dışında bir yer verin.

## Dosyalar

| dosya | iş |
|---|---|
| `tasarim.py` | bütün ortak ölçüler, sınıfları (B/Ö/H/V) ve kaynakları; hareket yasaları `T.Y` |
| `sc.py` | SolidCraft komut yazıcısı, koordinat çerçeveleri, kam profilleri |
| `iskelet.py` | ana mil, taret mafsalları, istasyon milleri, ortak kam yardımcıları |
| `modul/*.py` | makinenin bölümleri; her biri `kur(m)` ile kendini çizer, `DV` ölçü listesini ve varsa `IZIN` temaslarını verir |
| `oyuk.py` | yatak, cıvata ve pim yuvaları; her modül çizildikten sonra kesilir |
| `kur.py` | bütün modeli kurar, katı sayısını komutlardan sayılan sayıyla karşılaştırır |
| `kinematik.py` | ana mili çevirir, mafsal değerlerini parçaların gerçek konumundan ölçüp hareket yasalarıyla karşılaştırır |
| `yon.py` | dönen kopyaların gerçekten doğru yerde ve yönde durduğunu ölçer |
| `cakisma.py` | tam çevrim çakışma denetimi; şüpheli çiftleri en derin üç açıda kesin yüzeylerle yeniden ölçer |
| `temas_agi.py` | havada duran parçaları, bir gövdenin birbirine değmeyen parçalarını ve desteksiz parça gruplarını listeler |
| `revizyon.py` | revizyon adı ve her revizyonda kapatılan bulgular; şartname ve model günlüğü buradan okur |
| `step_oku.py` | STEP dosyasını ikinci bir CAD çekirdeğinde (OCCT) geri okur, kaynakla karşılaştırır, `EXCHANGE` raporunu yazar |
| `durgun.py` | verilen çiftlerin ev konumundaki kesin ortak hacmi |
| `kam_temas.py` | globoid kam yanakları ile makaralar arasındaki boşluk |
| `atalet.py`, `hesap.py`, `hesaplar.py` | taret ataletleri, hesaplar ve `HESAPLAR.md` |
| `kuvvet.py` | yaylı izleyicilerin kütlesini ve ivmesini modelden alır; yayın makarayı kamda tutup tutmadığını ve yay gerilmesini hesaplar |
| `belge.py`, `diyagram.py`, `goruntuleyici.py`, `gorsel.py` | ölçü listesi, zamanlama diyagramı, 3B görüntüleyici, `views/` görselleri |
| `ek-kaynaklar.csv` | `girdi/kaynak-dosyalar.csv` listesinde olmayan kaynak dosyanın özeti |
| `onyapi.py`, `sartname.py`, `gunluk.py` | şartnamenin beklenen hacmi, `DESIGN_SPEC.md` ve `MODEL_LOG.md` |

## Yeniden kurma ve denetleme

```
python kur.py C:/gecici/pmc.sc
python kinematik.py C:/gecici/pmc.sc C:/gecici/kinematik.json --klasor C:/gecici
python yon.py C:/gecici/ag.glb C:/gecici/hareket.json
python cakisma.py C:/gecici/pmc.sc C:/gecici C:/gecici/cakisma.json
python temas_agi.py C:/gecici/ag.glb 0.4 C:/gecici/hareket.json
python kuvvet.py C:/gecici/ag.glb C:/gecici/hareket.json C:/gecici/kuvvet.json
```

`kur.py` tek bölümü de kurar: `python kur.py C:/gecici/ds.sc --yalniz dip_son`.

## Kurallar

- `J_ana` SolidCraft'ta küçük adımlarla (en çok 5-10°) sürülür. Tek komutla büyük bir açıya atlanırsa çözücü yolda durabiliyor; hata vermiyor, yanıtta yalnız `held` alanı görünüyor.
- Tek girdi `J_ana`, yani ana mildir. θ = 360° bir bardaktır. Durak 0-200°, taret endeksi 200-360°.
- Geometri θ = 0 konumunda çizilir ve bütün mafsallar orada 0'dır.
- Birlikte hareket eden parçalar tek bileşendir. Gövde adı parça adıdır, bölüm önekiyle başlar (`DS_`, `MT_` ...).
- Hareket mekanizmadan gelir: yasa kam profiline işlenir, takipçi o profile bağlanır. Mafsala doğrudan hareket yazılmaz.
- Kam sınırları: öteleme kamında basınç açısı 30°, salınımda 45°.
- Tek yüzlü kamla sürülen her izleyicinin bir yayı olmalı. Hareket denetimi eksik yayı göstermez; yay eklendiğinde ya da kütle değiştiğinde `kuvvet.py` çalıştırılmalıdır.
- Bütün çevrimde sıkışan yay `yay_takimi` ile çizilir: sarımlar ayrı ayrı bileşendir, her biri hareketli ucun yolunun kendi payı kadarını alır.
- Kaynağı olmayan her sayı V sınıfıdır.
- `component.pattern`, kopyalara sonradan verilen ev konumunu geri alır. Dönen kopyalar bu yüzden `m.kopya` ile tek tek yerleştirilir.
- Bileşen içinde `solid.pattern` ile çoğaltılan gövdeler o bileşenin sonraki kopyalarına geçmez. Kopyalanacak bileşende parçaları tek tek çizin.
- `joint.cam` kamı 1° aralıkla okur. Çok çevrimli bir diskte hızlı geçiş, yasadan 0,1 mm kadar sapabilir; geçiş açısını uzatmak bunu giderir.

## Ana mil üzerindeki yerleşim

`s`, ana mil boyunca mm olarak uzaklıktır; 0 mandren taretinin altıdır. Yatak merkezleri −760, −625, −455, −131, 260, 376, 745 ve 1090. Ana mil Ø65, ekseni Z = −334.
