# Bölüm 3 · Paftadan STEP kontrolüne

[Bölüm sayfası](README.md) · [Ajanlarla çalış](AJANLAR.md) · [Canlı yayını izle](https://youtu.be/-xk1bCAbWKs)

Bu çalışmayı iki kez yapabilirsin. İlk turda yalnız başlangıç dosyalarını aç ve kendi ölçü tablonu oluştur. İkinci turda tam paketi **ayrı bir klasöre** çıkarıp sonuçlarını R1 ile karşılaştır. İki arşivi aynı klasöre açarsan örnek çözüm ilk denemene karışır.

## 1 · Çizmeden önce planı oku

[Rev C paftasını](seramik-karo/girdi/02-sartname/karo-rev-c.pdf) aç. Soldaki planda ölçü oklarının hangi kenara ulaştığını izle. Sağdaki fotoğrafı yüzlerin sırasını anlamak için kullan. Bir parlamayı ya da koyu gölgeyi ölçü kabul etme.

1. Sol alt köşeyi başlangıç al. X sağa, Y yukarı, Z sana doğru artsın. Alt ve sağ kenardaki zincirleri ayrı ayrı topla.
2. 0 yazan üç bölgeyi bul. Hangi düzlem arka yüz, hangisi görünen en alçak yüz? Her bölgenin arkasında ne kadar malzeme kalır?
3. Planı sekiz bölgeye ayır. Her birine bir harf ver. İzdüşüm alanlarını hesapla. Aynı alanın iki farklı satıra girmediğini kontrol et.
4. Eğik bandın uçlarını yatay ve düşey ölçülerle konumlandır. Paftadaki iki eğik boyu son kontrol için sakla.

<details>
<summary>Kontrol noktası 1 · Zincirleri ve kotları karşılaştır</summary>

- Alt sıra soldan sağa 31 + 69 + 50 = 150 mm.
- Sağ sıra alttan üste 47 + 37 + 39 + 27 = 150 mm.
- Düz arka yüz Z = 0 mm. En düşük görünen ön yüz Z = 7 mm. Bu yüzü pafta 0 olarak etiketliyor.
- 7 + 0, 7 + 2, 7 + 4 ve 7 + 5 işlemleri 7, 9, 11 ve 12 mm toplam kalınlık verir.

![Pafta kotları ile arka yüzden kalınlıkların karşılığı](seramik-karo/kontrol/kotlar.png)

</details>

<details>
<summary>Kontrol noktası 2 · Alanlar neden tam 22.500 mm² ediyor?</summary>

[Rapordaki harfli planı](seramik-karo/seramik-karo-r1-rapor.pdf) aç. B bölgesinin büyük üçgeni F dikdörtgeninin bir parçasını da içeriyor. Bu ortak kısmı B’den bir kez çıkar.

```text
A    21 × 18                                    =   378 mm²
B    91 × 84 / 2 − 48 × (84 − 55)               = 2 430 mm²
C    50 × 47 / 2                                = 1 175 mm²
D    98 × 18 + 71 × 21                          = 3 255 mm²
E    119 × 27                                   = 3 213 mm²
F    48 × 50                                    = 2 400 mm²
G    31 × 150                                   = 4 650 mm²
H    119 × 84 − 91 × 84 / 2 − 50 × 47 / 2       = 4 999 mm²
```

| Bölge | Pafta kotu (mm) | Alan (mm²) | Toplam kalınlık (mm) | Hacim (mm³) |
|---|---:|---:|---:|---:|
| A + B + C | 0 | 3 983 | 7 | 27 881 |
| D | +2 | 3 255 | 9 | 29 295 |
| E + F | +4 | 5 613 | 11 | 61 743 |
| G + H | +5 | 9 649 | 12 | 115 788 |
| **Toplam** | | **22 500** | | **234 707** |

İkinci bir yöntemle sonucu sına. Bütün tabanı bir kez say, sonra yalnızca üstündeki kabartmaları ekle.

```text
22 500 × 7 + 3 255 × 2 + 5 613 × 4 + 9 649 × 5 = 234 707 mm³
```

Bu hesap CAD öncesi nominal beklentidir. [Bölge köşeleri](seramik-karo/PARAM_TABLE.md) ve [ham CAD ölçümleri](seramik-karo/kontrol/kaynak.json) ile karşılaştır.

</details>

## 2 · STEP’i kendi bilgisayarında ölç

[Üç sayfalık rapor](seramik-karo/seramik-karo-r1-rapor.pdf) ve [kesitler](seramik-karo/VIEWS.md) kurulum gerektirmez. Aşağıdaki alıştırma için tam paketteki `atolye.py` dosyasının bulunduğu klasörde terminal aç. Python 3.12 ve build123d 0.14.0 kullanıldı. İlk kurulum internet bağlantısı gerektirir.

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "build123d==0.14.0"
.\.venv\Scripts\python.exe -X utf8 atolye.py
```

**macOS veya Linux**

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install "build123d==0.14.0"
.venv/bin/python -X utf8 atolye.py
```

[Alıştırma betiği](atolye.py) STEP’i açar. A–H bölgelerinin içinde birer düşey doğru parçası geçirip katının alt ve üst noktalarını ölçer. Üst Z’den alt Z’yi çıkardığında toplam kalınlığı, üst Z’den A yüzünün Z değerini çıkardığında pafta kotunu bulursun. Dosyada değişiklik yapmaz.

**İlk satırı yorumla.** A için X = 40 ve Y = 114 mm konumunda alt Z = 0, üst Z = 7, kot = 0 ve kalınlık = 7 mm görmelisin. H için aynı işlemi tekrarla. Sonuçları [bağımsız çıktı incelemesiyle](seramik-karo/OUTPUT_REVIEW_R1.md) karşılaştır.

## 3 · Kaynağı çalıştır ve bir hatayı yakala

Aşağıdaki komutlar PowerShell içindir. macOS ve Linux’ta `.\.venv\Scripts\python.exe` yerine `.venv/bin/python` kullan ve dosya yollarını düz eğik çizgiyle yaz.

```powershell
.\.venv\Scripts\python.exe -X utf8 seramik-karo/seramik-karo-r1.py
.\.venv\Scripts\python.exe -X utf8 seramik-karo/kontrol/dogrula.py
.\.venv\Scripts\python.exe -X utf8 seramik-karo/kontrol/cikti.py step
```

İlk komut modeli yeniden kurar. Her satırda aşama, katı sayısı, geçerlilik, her kenarın iki yüze bağlanıp bağlanmadığı, yüz ve kenar sayıları, hacim ve sınırlar görünür. İkinci komut kaynak geometriyi ölçer. Üçüncü komut ayrı bir süreçte STEP’i ve kesitlerini ölçer.

> **Deney** · Bir katı var ve hacim doğru. Buna rağmen neden aktarım sorun çıkartabilir? [Ajan rehberindeki karşı testi](AJANLAR.md#3--bir-karşı-test-yap) açmadan önce [model günlüğündeki](seramik-karo/MODEL_LOG.md) iki `h-band` satırında değişen sütunları bul.

**İsteğe bağlı parametre deneyi.** Orta dikdörtgenin genişliği 48 mm’den 46 mm’ye indiğinde hangi iki komşu bölgenin alanı artar? [Örnek Python kodunu](seramik-karo/TESLIM.md) `seramik-karo/deneme.py` adıyla kaydet. Örnek, kaynak dosyasını geçerli klasörde arar. `atolye.py` klasöründeyken şu komutları kullan.

```powershell
Set-Location seramik-karo
..\.venv\Scripts\python.exe -X utf8 deneme.py
Set-Location ..
```

macOS ve Linux için aynı deneyi `(cd seramik-karo && ../.venv/bin/python -X utf8 deneme.py)` ile çalıştırabilirsin. Bu işlem `karo-deneme.step` oluşturur. Aynı adda dosyan varsa önce örnek kodda farklı bir çıktı adı seç. Tahminini [karşı testle](seramik-karo/REVIEW_R1.md#karşı-test) karşılaştır. R1 onayı deneme dosyasını kapsamaz.

## 4 · Kayıtları takip et

| Sorun veya amaç | Ne yapabilirsin? |
|---|---|
| Kendi ajanlarımla başlamak istiyorum | [Başlangıç istemi ve rol dağılımı](AJANLAR.md) ile ilerle. Koordinatörün çalışma dizini [CAD ajanı deposu](https://github.com/TurkisiEngineering/turkisi-cad-agent) olmalı. |
| 45 kontrolün nereden geldiğini merak ediyorum | [Şartnamenin](seramik-karo/DESIGN_SPEC.md) 39 boyutunu ve 6 genel kontrolünü [ölçüm tablosuyla](seramik-karo/VERIFY_R1.md) karşılaştır. |
| STEP ve kaynak hacimleri son basamakta farklı | [Aktarım tablosunda](seramik-karo/EXCHANGE_R1.md) yuvarlanmamış sayılara bak. Kabulü önce fark ve toleransla değerlendir. |
| Doğrulamada dosya özeti uyuşmuyor | Paketi yeni bir klasöre çıkar. Doğrulanan dosyalarda satır sonlarının değişmesi bile özeti değiştirir. |
| Mevcut çıktının üzerine yazılamıyor | `aktarim.py yaz`, `paket.py` ve `dogrula.py --kaydet` mevcut dosyaları korur. Alıştırma bunları gerektirmez. |
| PNG veya PDF’leri yeniden üreteceğim | [Yardımcı betiklerde](seramik-karo/kontrol/) Windows Segoe UI yolları kullanılıyor. Görseller için Pillow ve NumPy, köşe detayı için Shapely, PDF için ReportLab gerekir. Ayrı bir çalışma kopyası kullan. |

**İsteğe bağlı kayıt kontrolü.** [Derste kullanılan sürümün](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/ed5c911a295d1468f5161e0c9903ba4400498de2) kökünde aşağıdaki komutu çalıştır. Son bağımsız değişkeni tam paketten çıkardığın `seramik-karo` klasörünün gerçek yoluyla değiştir.

```sh
python tools/workflow.py check "seramik-karo-klasorunun-yolu"
```

`READY` ve çıkış kodu 0, kayıtlı dosyaların denetimden geçtiğini gösterir. Bu komut CAD’i açmaz. Açık ders kopyasındaki [iş akışında](seramik-karo/WORKFLOW.json) sekiz oturumun kimlikleri ayrı takma değerlerle gizlendi. Bu kayıtlar yeni bir çalışmaya onay olarak taşınamaz.

[Bölüme dön](README.md) · [Ajanların görevlerine geç](AJANLAR.md)
