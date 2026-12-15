# Görünüşler · bilet-gisesi · r1

- **Program** SolidCraft 0.59.0 (program kartı `draft`)
- **Model** [bilet-gisesi-r1.sc](bilet-gisesi-r1.sc)
- **Şartname** DESIGN_SPEC.md · r1
- **Tarih** 2026-12-15
- **Hazırlayan** renderer

Önden bakıldığında giriş solda, kapalı panel sağdadır. Yan görünüşlerde bankonun çıkıntısı ön tarafı gösterir. Afiş alanı ile perde notu ayrı görsellerde işaretlenmiştir. Sağ giriş yalnızca yön karşılaştırmasında gösterilen bir parametre denemesidir.

| Dosya | Görünüş | Bakış yönü | Kesit düzlemi (mm) | İlgili satır | Not |
|---|---|---|---|---|---|
| [bilet-gisesi-r1-sunum.png](views/bilet-gisesi-r1-sunum.png) | Ön sol perspektif | −X, −Y, +Z köşesinden merkeze | — | R8, D10–D17 | Servis penceresi, banko ve açık giriş |
| [bilet-gisesi-r1-izo.png](views/bilet-gisesi-r1-izo.png) | İzometrik | +X, −Y, +Z köşesinden merkeze | — | D13–D17, D33–D34 | Ön, kapalı yan ve üst kayıtlar |
| [bilet-gisesi-r1-on.png](views/bilet-gisesi-r1-on.png) | Ön | +Y | — | D13–D21, D40 | Servis açıklığından görünen arka paneller açık tonda |
| [bilet-gisesi-r1-sag.png](views/bilet-gisesi-r1-sag.png) | Sağ | −X | — | D4–D9, D56–D58 | Kapalı P06 paneli, ön taraf solda |
| [bilet-gisesi-r1-sag-afis.png](views/bilet-gisesi-r1-sag-afis.png) | Sağ, afiş alanı | −X | — | R8, D15–D16, D56–D58 | Kesik çizgi boş afiş alanını sınırlar |
| [bilet-gisesi-r1-giris.png](views/bilet-gisesi-r1-giris.png) | Sol | +X | — | D10–D12, D53–D55 | Girişten görünen karşı panel açık tonda, ön taraf sağda |
| [bilet-gisesi-r1-giris-perde.png](views/bilet-gisesi-r1-giris-perde.png) | Sol, giriş açıklığı | +X | — | R8, D10–D12, D37 | Perde notu açık geçişi işaretler |
| [bilet-gisesi-r1-arka.png](views/bilet-gisesi-r1-arka.png) | Arka | −Y | — | D30–D32 | Arka dikmeler ve yatay kayıt sıraları |
| [bilet-gisesi-r1-ust.png](views/bilet-gisesi-r1-ust.png) | Üst | −Z | — | D4, D33–D34 | Çevre kuşağı, tavan ek yeri ve enine kayıtlar |
| [bilet-gisesi-r1-kesit-x1218.png](views/bilet-gisesi-r1-kesit-x1218.png) | Boyuna kesit | −X | X=1218 | D7, D23–D26 | Banko, raf ve orta destekler |
| [bilet-gisesi-r1-kesit-y70.png](views/bilet-gisesi-r1-kesit-y70.png) | Enine kesit | +Y | Y=70 | D13–D16, D24–D25, D34 | Raf gözleri, dikme dönüşleri ve üst kayıtlar |
| [bilet-gisesi-r1-kesit-z1524.png](views/bilet-gisesi-r1-kesit-z1524.png) | Yatay kesit | −Z | Z=1524 | D10–D11, D13, D30–D32 | Sol giriş, servis açıklığı ve arka takviyeler |
| [bilet-gisesi-r1-yonler.png](views/bilet-gisesi-r1-yonler.png) | Plan karşılaştırması | −Z | Z=1300 | R4, D10–D11, D53–D58 | Solda kayıtlı `entry_right=0`, sağda `entry_right=1` denemesi |

## Görsellerin kaynağı

- **Ana görünüşler ve kesitler** SolidCraft `snapshot` ile ortografik, 1450 × 1450 piksel. Cephelerde +Z yukarı, üstte ve yatay kesitte +Y yukarıdır. Açıklıkları ayırt etmek için ön görünüşte P09 ve P10, sol görünüşte P06 açık tonda gösterildi. İzometri ve taralı üç kesit REVIEW_R1.md içindeki dosyalarla aynıdır.
- **İşaretli yan görünüşler** SolidCraft `export-snapshot` yüz köşelerinin YZ düzlemine dik izdüşümü, 1450 × 1450 piksel. Yüzlerin konumları `eval` sınırlarıyla karşılaştırıldı. Çizgiler ve yazılar System.Drawing ile oluşturuldu. R8 uyarınca 27″ × 40″ alan, P06 üzerinde Y=266.70…952.50 ve Z=1016.00…2032.00 mm aralığına yerleştirildi. Perde ve afiş modele katı olarak eklenmedi.
- **Sunum** SolidCraft `export-snapshot` ile alınan 53 gövdenin üçgen ağları, Blender 5.3.1 Cycles ile perspektif olarak görüntülendi. Çözünürlük 2304 × 2160 piksel. Renkler ve yüzey dokuları temsilidir.
- **Giriş yönleri** İki parametre ayarında SolidCraft `eval` ile elde edilen eksenel sınır kutularından çizildi. Çözünürlük 3400 × 1900 piksel. Kesit düzleminin altındaki taban ve banko, konumlarını göstermek üzere açık renklerle belirtildi.

Listedeki 13 PNG ayrı ayrı açıldı. Model, kesit taramaları ve açıklamalar kadraj içinde görünür. PNG'ler ölçekli çıktı değildir. Boyutlar için [ölçüm tablosunu](kontrol/OLCUMLER.md) kullanın.
