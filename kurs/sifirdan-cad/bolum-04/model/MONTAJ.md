# Pnömatik bağlama düzeneği

[SolidCraft modelini aç](mengene-r2.sc) · [15 aşamayı izle](Adimlar/ADIMLAR.md) · [Ölçüm hedefleri](DESIGN_SPEC.md) · [Yapım günlüğü](MODEL_LOG.md)

![Kapalı konumda montaj, SolidCraft](genel-r2.png)

## SolidCraft’ta inceleme

**History** çubuğuyla yapım sırasını izleyin. **Bodies** altında P01–P07 mekanizmayı, H1–H4 bağlantı elemanlarını gösterir. **Named Views** altında Kapali, Mafsal ve Ust görünümleri kayıtlı. Koordinatlar şartnamedeki gibi +Y yukarı, +Z çatal yönünde. Montaj kapalı konumdadır. Hareket ve yük hesabı yapılmadı.

SolidCraft 13 kapalı katı ölçtü. X, Y, Z sırasıyla dış boyutlar **81,351 × 107,328 × 300,746 mm**. Gövde hacimlerinin toplamı 394528.30 mm³. Bu toplama kesişimler dahildir.

## Kesişimler

SolidCraft `inspect.interference` komutu ile kaydedilmiş dosyada ölçüldü. [Ham sonuçlar](contacts-r2.json)

| Gövde çifti | Kaynak mm³ | Ölçülen mm³ |
|---|---:|---:|
| P01 / P02 | 0.74 | 0.7405 |
| P04 / P05 | 6.04 | 6.0434 |
| P07 / H4 | 67.2 | 67.2140 |
| H1 / H3-b | 38.4 | 45.5674 |
| H1 / H3-a | 701.1 | 45.5674 |

Şartnamedeki üst somun kesişimi somunun hacmini aşıyor. Dişsiz somun delikleri ve vida ekseni tarifteki konumlarında korundu. H1 merkezinin X koordinatı −0,00196 mm ölçüldü. Kaynakta +0,73152 mm verilmiş. Vida profili ve fazı ile arka portların diş farkları için [günlüğe](MODEL_LOG.md) bakın.

## Parametre denemesi

İlk revizyonda ayrı bir oturumda YatakR yarıçapı 4,1 mm yapıldığında taban hacmi 50098.503 mm³ değerinden 50059.401 mm³ değerine indi. İlk değere dönüşte 50098.503 mm³ ölçüldü. [Deneme kayıtları](param-test.json) · [Montaj ölçümleri](mcp-r2.json)

## Diş detayları · r2

İlk montajdaki arka portlar ikinci revizyonda iki yeni kesimle değişti. Üst port diş kökü merkezinin hedefi 20,9782 ± 0,0508 mm. SolidCraft MCP ile +X yönünde 0,0035 mm aralıklarla yapılan tarama, 22. kökün merkezini 20,9773 mm olarak verdi. İlk revizyonda ölçülen yaklaşık 0,36 mm başlangıç kayması giderildi.

| Üst portun eksenel kesiti | Kaynak | Ölçüm |
|---|---:|---:|
| 22. kökte yarıçap | 5,2265 mm | 5,2264 mm |
| Kök düzlüğü | 0,1176 mm | yaklaşık 0,035 mm |
| Tepe düzlüğü | 0,1176 mm | yaklaşık 0,217 mm |
| Diş profil açısı | 60° | yaklaşık 57,78° |

Bu farklar nedeniyle dişler için birebir profil eşleşmesi doğrulanmadı. Eğik portun başlangıcı kaynakta belirtilmediğinden aynı yerel faz kullanıldı. Baskı vidasının baş ve uçtaki serbest biçimli diş bitişleri de tam olarak tanımlı değildi. Mildeki helis, başla birleştirilmeden önce düz tepe ve dipli bir kesiciyle açıldı.

[Üst port ölçümleri](p07-rays-90.json) · [Eğik port ölçümleri](p07-rays-135.json) · [Doğrulama raporu](VERIFY_R2.md) · [İkinci inceleme](REVIEW_R2.md)

