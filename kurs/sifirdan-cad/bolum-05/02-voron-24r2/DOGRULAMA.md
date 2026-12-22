# Sunucu için çözüm anahtarı

## Doğrulanan kaynak montaj

Orijinal VORON 2.4r2 dosyasındaki STEP ürün ağacında 1.438 ürün tanımı ve 1.551 montaj ilişkisi bulundu. Ürün tanımı sayısı ile kullanılan katı sayısı farklı kavramlardır. 241.522.213 baytlık tam dosyada ürün ağacı incelendi. OCP 8.0.1.1 ile geometri kontrolü tahrik alt montajlarında yapıldı.

| STEP | XCAF bileşen konumu | Katı | Geçersiz bileşen | Sınır kutusu X × Y × Z, mm |
|---|---:|---:|---:|---|
| [Tek köşe](01-Z-Drive-A.step) | 45 | 51 | 0 | 77,700 × 90,008 × 90,000 |
| [Dört köşe](02-Z-Drive-4.step) | 180 | 204 | 0 | 411,399 × 410,000 × 90,000 |

Aynı fiziksel köşe iki dosyada temsil edilir. Sayılar toplanmamalıdır. XCAF ağacının uç şekilleri sayıldı ve her biri BRepCheck_Analyzer ile denetlendi. Bir bileşenin birden çok katı içermesi mümkündür. [Tek modül ölçüleri](01-Z-Drive-A.csv) ve [dört köşe ölçüleri](02-Z-Drive-4.csv) montaj adlarını, katı sayılarını, geçerliliği ve sınır kutularını içerir.

## A modülünde nereden ölçülür?

Yerel X ekseni millere paralel. Aşağıdaki eksen merkezleri Ø5 mm silindirik deliklerden bulundu. Flanş dış çapı ile hatve çapını karıştırmayın.

| Sıra | Bileşen | Ölçülen değer |
|---:|---|---|
| 1 | GT2 16T motor kasnağı | Delik Ø5,000 mm. Flanş Ø13,900 mm. Y −40,1529 ve Z 143,0523 mm. |
| 3 | Z Motor Mount | Sınır kutusu 30,700 × 42,000 × 51,000 mm. |
| 7 | Belt Tensioner | Sınır kutusu 20,000 × 35,700 × 8,800 mm. |
| 16 | GT2 20T 9mm | Delik Ø5,000 mm. 80T ile eş eksenli. Bu parça çıkışta kalacak. |
| 18 | GT2 80T Pulley Powge | Delik Ø5,000 mm. Flanş Ø55,000 mm. Y 0,8471 ve Z 144,0523 mm. |
| 24 | GT2 188mm Belt Loop | STEP adında nominal 188 mm. Ölçülen en 6,000 mm, orta düzlem X 57,15856 mm. |

İlk eksen aralığı √(41² + 1²) = **41,012193 mm**. Motor gövdesinin geometrik kutu merkezi, kablo çıkıntısı yüzünden mil merkezini tam vermiyor.

## Kayış neden uymuyor?

GT2 için hatve 2 mm. Küçük ve büyük hatve yarıçapları sırasıyla r = z₁ / π ve R = 80 / π. Açık iki kasnaklı düzenekte α = asin((R − r) / C) ve hatve boyu L = 2C cos α + π(R + r) + 2(R − r)α.

| Durum | Merkez aralığı C | İdeal hatve boyu |
|---|---:|---:|
| Kaynak CAD konumunda 16T | 41,012193 mm | 188,369043 mm |
| Aynı konumda 20T | 41,012193 mm | 191,090568 mm |
| İdeal 188 mm kayışlı 16T | 40,799406 mm | 188,000000 mm |
| İdeal 188 mm kayışlı 20T | **39,255081 mm** | **188,000000 mm** |

Kaynak geometrisi ile ideal 16T modeli arasında 0,369 mm boy farkı var. Montajın gösterim detayları, toleranslar ve gerilme bilinmediğinden bu farkı ön gerilime atfetmeyin. Yeni konum sıfır gerilime göre hesaplanan teorik merkezdir.

**Birinci köşe** için Z farkını sabit tutunca yeni Y ayrımı √(39,255081² − 1²) = 39,242341 mm olur. Motor +Y yönünde **1,757659 mm** taşınır ve yeni Y değeri −38,39522 mm olur. Küçük kasnak sarımı 121,775° ve yaklaşık 6,765 diştir. 2 mm hatveli 20T motor kasnağında hatve çapı 12,7324 mm'dir. 20T çıkış kasnağı 9 mm kayış içindir, doğrudan kopyalanması motor tarafındaki 6 mm şartını çözmez.

**Dört köşe** dosyasında miller global Y'ye paraleldir. Yönleri A ve B (1) için +X, B ve A (1) için −X seçin. Montaj ağacındaki yerel dönüşlerden teyit edin.

| Kinematik | Önce | Sonra |
|---|---:|---:|
| Çıkış devrine karşı motor devri | 5 | 4 |
| Motor turu başına ilerleme | 8 mm | 10 mm |
| Aynı motor devrinde hız | %100 | %125 |
| Eşit verim ve motor momentinde ideal çıkış momenti | %100 | %80 |

[Resmî dört Z bölümü](https://github.com/VoronDesign/Voron-2/blob/7b32e405f0719881cca782500c822e01e3b16bf2/firmware/klipper_configurations/SKR_1.4/Voron2_SKR_14_Config.cfg) çıkıştaki 20T kasnak için rotation_distance = 40 ve gear_ratio = 80:16 kullanıyor. Revizyon taslağında Z, Z1, Z2 ve Z3 için rotation_distance = 40 korunur, gear_ratio = 80:20 önerilir. Motor sürücülerine müdahale edilmedi.

**Kapsam**
Bunlar orijinal geometri ve yeni oran için hesaplanmış kabul hedefleridir. Revize edilmiş bir kasnak, gergi veya hareket simülasyonu henüz üretilmedi. Geometri geçerliliği tek başına çakışmasız çalışmayı veya yük kapasitesini kanıtlamaz. Örneklenmiş 73 konum arasında sürekli çakışmasızlık ayrıca gösterilmelidir.

**Tekrar kontrol**
Bu klasörde `python -B -X utf8 hesap.py` komutu kayıtlı OCP verileri üzerinde boyutları ve kinematiği denetler. `olc.py` iki alt montajı yeniden açıp ölçü tablolarını üretir. Ayrıntılı silindirler [tek modül JSON](01-Z-Drive-A.json) ve [dört modül JSON](02-Z-Drive-4.json) dosyalarındadır.
