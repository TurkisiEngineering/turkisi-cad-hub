# 10 · Petek tekerin rijitliği ve kaya yükü

**Tasarım kararı.** İki petek levha, yükü düzlemlerinde taşırken oldukça rijit kaldı. Genişliğin ortasına gelen tek kaya, levhalar arasındaki ince kuşağı enine eğebilir. İlk prototipte kuvveti iki levhaya taşıyacak içi boş, enine nervürlü pabucu mevcut dolu pabuçla karşılaştırın. Tekerin engeli sarma kabiliyeti henüz gösterilmedi.

![Yük altında enine kesit](../gorsel/flex.png)

## Model ve dayanaklar

[Hesap kodu](../src/flex.py) boşlukları doğrudan [CAD kaynağından](../src/wheels.py) okur. Her biri 8 mm kalınlıktaki iki NiTi levhada 20'şer hücreli iki sıra vardır. Dış sıra yarım adım kaydırılmıştır. Tek levhanın 151 mm iç yarıçapı sabit kabul edildi. 285–287 mm kuşak, 230 mm genişliğin tamamı yük taşır varsayımıyla 120 kenarlı halka olarak bağlandı. Her iki levhanın aynı hareketi yaptığı kabul edildi. Hareketi poyraya göre ölçüyoruz.

Düzlem gerilme çözümü ikinci dereceden altı düğümlü üçgenler ve üç noktalı alan integrasyonu kullanır. Her iki malzemede Poisson oranı 0,33 varsayıldı. [NiTi tel verilerinden](https://www.lidsen.com/journals/rpm/rpm-03-01-009) örnek doğrusal modül olarak 40 GPa, duyarlılık hesabı için 75 GPa ve yoğunluk için 6,45 g/cm³ seçildi. [Ti-6Al-4V veri sayfası](https://maher.com/media/pdfs/ti-6al-4v-datasheet-rev-01.pdf#page=2) oda sıcaklığında 114 GPa ve 4,43 g/cm³ verir. Levha stoğunun Mars sıcaklığındaki dönüşüm eğrileri ölçülmelidir.

Kaya ve geniş iz senaryolarında sırasıyla 22 ve 95 mm boyunca kosinüs biçimli düşey yük dağıtıldı. Genişlikler varsayımdır. Yükün tek pabuçtan kuşağa nasıl aktarıldığı ayrıca modellenmelidir. Sonuçlar Δ = Fᵀu / ΣF ile bulunan, temas yükleriyle ağırlıklandırılmış sehimdir.

## Hesaplanan duyarlılık

| Tek teker yükü | Dar iz, mm | Geniş iz, mm |
|---|---:|---:|
| 281 N, rota alt değeri | 0,0314 | 0,0305 |
| 507 N, 820 kg Mars eşit dağılım | 0,0566 | 0,0550 |
| 619 N, rota üst değeri | 0,0691 | 0,0672 |
| 1.340 N, Dünya eşit dağılım | 0,1496 | 0,1455 |

Sabit iz biçiminde doğrusal ölçekleme kullanıldı. 619 N altında dar izde 75 GPa kabulü sehimi 0,0381 mm'ye indiriyor. 20.804 düğümden 43.620 düğüme geçişte dar iz sehimi %1,86 arttı. Reaksiyon dengesi 0,0001 N içinde sağlandı. Aynı karşılaştırmada NiTi'nin en yüksek eleman merkezi eşdeğer gerilmesi 9,59 MPa’dan 17,07 MPa’ya çıktı. Keskin köşe tepe değerleri yakınsamadı. Bu gerilmeyle yorulma ömrü veya emniyet katsayısı verilemez.

| Altıgen boyut katsayısı | İki levha, kg | Teker, kg | Dar izde 619 N, mm | Geniş izde 619 N, mm |
|---|---:|---:|---:|---:|
| 0,900 | 6,61 | 17,18 | 0,0329 | 0,0314 |
| **0,932 · CAD** | **5,72** | **16,29** | **0,0691** | **0,0672** |
| 0,950 | 5,21 | 15,78 | 0,1252 | 0,1228 |

Hücre merkezleri sabitken radyal ve açısal boyut birlikte değişir. Kütleler wheels modülündeki parça hacimlerinin toplamıdır. Alüminyum 2,70 ve çelik 7,75 g/cm³ kabul edildi. Motor, mil, yataklar ve mobility modülündeki tahrik flanşı hariç altı teker yaklaşık 97,74 kg gelir. En ince aday yalnız 0,51 kg kazandırıyor ve dar iz sehimini %81 artırıyor. Soğukta yorulma verisi gelene kadar 0,932 başlangıç kesiti korundu.

## İki ayrı kararsızlık incelemesi

1. İç sıradaki iki komşu boşluk arasında seçilen yaklaşık 3,72 × 8 mm kesitli 33,55 mm boydaki tek bağ için mafsallı Euler yükü π²EI/L² ≈ 12,05 kN. Bağ, narin bir kolon olmayabilir ve iç eksenel kuvveti teker tepkisinden farklıdır. Bu ideal değer tüm tekerin burkulma kapasitesini vermez. Faz dönüşümü, eksantriklik, yerel levha burkulması ve kusurlar dikkate alınmalıdır.
2. Enine eğilmenin önemini görmek için kuşağın 95 mm genişlikte bir şeridini 180 mm açıklıkta basit mesnetli düz kiriş kabul ettik. Ortada 619 N ile PL³/(48EI) yaklaşık 10,4 mm, PL/(4I) × 1 mm yaklaşık 440 MPa çıkar. 22 mm şerit varsayımı 45 mm sehim verir ve küçük yer değiştirme yaklaşımını zorlar. Bu hesap pabuç desteğini, eğriliği ve çevresel yük yayılımını ihmal eder. Sonuçlar kuşak modelinin hassasiyetini gösterir ve düzlem çözümüne eklenemez.

## Sonraki deney

NiTi levhaları tel erozyonla kesip yeniden katılaşan yüzey tabakasını kaldırın. Köşe yarıçapını ve ısıl işlemden sonra dönüşüm sıcaklıklarını ölçün. Isı döngülü mekanik tutucuları, Ti kuşak ve pabuç bağlantısını birlikte sınayın. 281, 507 ve 619 N altında düz plaka, pabuç merkezi ve iki pabuç arası kaya konumlarında iki levhayı ve kuşak ortasını ayrı izleyin. Elektrikli sürüşte toz, kayma, sıcaklık ve kalıcı şekil değişimini kaydedin. [R08](../arastirma/08.md) ve [R11](../arastirma/11.md) uyarınca ağırlık telafisi gevşek zeminin yerçekimi duyarlılığını gidermez.

[Deformasyon alanı](../sim/flex.json) milimetre cinsinden X–Z düğümleri, üçgen bağlantıları ve 619 N altındaki iki yer değiştirme alanını içerir. Yalnız çizimde hareket 101 kat büyütüldü.
