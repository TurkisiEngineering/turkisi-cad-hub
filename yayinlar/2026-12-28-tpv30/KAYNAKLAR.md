# MİHENK 30 · Kaynaktan çalıştırma

## Hazır dosyalar

Ana montaj **03_CAD/MIHENK_30_RevC.sc**. SolidCraft 0.59.0 ile oluşturuldu. STEP montajı **04_STEP/MIHENK_30.step**. Dışarıdan ek bir üretici modeli gerekmez. B01 parametrik kovanın özellik ağacını izlemek için **03_CAD/B01_Kovan.sc** dosyasını açın.

Python ile modelin ana kaydı 03_CAD/lib.py üzerinden oluşur. Birim mm. Sağ el koordinatlarında vida +X yönünde uzanır, operatör −Y tarafında ve zemin Z = −1000 düzlemindedir. STEP parçaları dünya koordinatında kaydedildi. Tümünü aynı başlangıçta içe almak montaj konumunu korur. Montajı tek dosyada açmak renkleri ve grupları korur.

**Sınırlar** SolidCraft'ta kovan yerel özelliklerden, vida dahil diğer modüller düzenlenebilir içe aktarma bileşenlerinden oluşur. Vidada parametre değişikliği için vidab.py içindeki screw fonksiyonunu düzenleyin. Tepe, hatve ve kök değerleri SolidCraft parametre tablosunda referans niteliğindedir. Python'daki vida bu değerleri canlı izlemez. Kovan ölçüsü değişecekse barrel.py ve Montaj_SC.json içindeki eşdeğer özellikleri birlikte güncelleyin. Tanımlı ölçüler arası uyumu yeniden sınayın. Şaft, kovan, uç ve dişlerde imalat kabulleri için resimler ile prototip testlerine bakın.

## Yeniden oluşturma

Çalışmayı bir proje kopyasında yapın. Aşağıdaki komutlar üretilen STEP, BREP, parça listesi ve ilişki kayıtlarını yeniler. Windows, Python 3.12, SolidCraft CLI 0.59.0 ve Blender 5.3.1 kullanıldı. Windows Arial ve Segoe UI fontları teknik çıktılar içindir.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe 03_CAD\yeniden.py --vida
```

- Seçeneksiz çağrı var olan modül STEP'lerinden yeni SolidCraft montajını kurar. CLI çalıştırma dosyası, yol değerlerini proje köküne göre düzenler.
- `--cad` tüm modülleri mevcut S01B.brep ile üretir. `--vida` önce helis kesici kesitlerini yeniler, ardından tüm modeli kurar. Elde edilen dosya Yeni_MIHENK_30.sc olur.
- 02_Hesap içindeki debi.py, mekanik.py, isil.py ve tekfan.py ayrı hesapları üretir. Girdi varsayımlarını ilgili Markdown sayfaları açıklar.
- 05_Resim içinde atlas.py, Baski.py, Paftalar.py, Detay.py, Yerlesim.py ve Kafa_paftalari.py çizim kaynaklarıdır. Atlas betiği manifest ve Mesh klasörünü kullanır.
- 09_Gorsel içindeki Kesit.py ve Patlatma.py videoları üretir. Blender'ın kendi Python ortamında studio.py ürün sahnesini ve görselleri üretir. Blender sahnesi ve animasyonlar sunum içindir. En son STEP düzeltmeleri tutamakların arka bağlantısı ve kartuş köşe radyüsündedir. Üretimde referans güncel STEP ve ölçülü resimlerdir.
- 08_Dogrulama/teslim.py, STEP'i Open CASCADE ile geri okur. Kayıt sayısı, toplam hacim, dış ölçü, beş hareket örneği ve eşleşmeler için denetim dosyaları üretir. Geçmiş revizyonların test betikleri ve raporları ait oldukları geometriye özeldir.

## Dış kaynaklar

[SEVA-tec motor](https://www.seva-tec.de/en/products/three-phase-motor-mx3-100l-3-kw-4-pole-b5), [CHC serisi](https://shop.atti.it/it/Files/serveFile/249_cat_riduttori_coassiali_Chiaravalli_CHC.pdf#page=18), [Gefran basınç algılama](https://www.gefran.com/products/pressure-sensors/melt-high-temperature/ie-plc-impact-fluid-free-output-420ma/) ve [motan kurutma](https://www.motan.com/fileadmin/data/products/pdf/drying/luxor-ca-s/tr_LUXOR-CA-S.pdf#page=11) için üretici bağlantılarını kullanın. Üretici belgeleri, fontlar, sanal ortam ve yerel yayın izleyicisi dağıtım paketinin dışında tutuldu. Parça listesinde ticari elemanlar, kendi çizdiğimiz montaj zarflarıyla yer alıyor.
