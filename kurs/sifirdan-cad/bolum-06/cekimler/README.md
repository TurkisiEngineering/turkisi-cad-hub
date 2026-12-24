# Bölüm 6 · Claude ile yapılan üç film

[Bölüm 6](../README.md) promptlarının Claude Code (Opus 5.6) ve Blender 5.2.6 ile üretilmiş sonuçları. Üç film de 1920 × 1080, 24 kare/sn ve sessizdir.

| [P26 iğne valf · 6 sn](01-p26/p26_film.mp4) | [Dragonfly X4 · 6 sn](02-x4/x4_film.mp4) | [Burç montaj makinesi · 9 sn](03-burc/burc_film.mp4) |
|:---:|:---:|:---:|
| [![Patlatılmış iğne valf](onizleme/p26.jpg)](01-p26/p26_film.mp4) | [![Kanat uçlarının ışık izleri](onizleme/x4.jpg)](02-x4/x4_film.mp4) | [![Çalışan burç montaj makinesi](onizleme/burc.jpg)](03-burc/burc_film.mp4) |
| [Montaj PNG](01-p26/p26_montaj.png) · [Patlatılmış PNG](01-p26/p26_patlatilmis.png) · [Blender sahnesi](01-p26/p26_film.blend) | [Makro PNG](02-x4/x4_makro.png) · [Dört kanat PNG](02-x4/x4_dort_kanat.png) · [Blender sahnesi](02-x4/x4_film.blend) | [Pres yakın planı PNG](03-burc/burc_pres_kare85.png) · [Blender kurgusu](03-burc/burc_kurgu.blend) |
| [Prompt](../01-p26/AJAN.txt) · [Betik](betikler/p26_sahne.py) | [Prompt](../02-x4/AJAN.txt) · [Betik](betikler/x4_sahne.py) | [Prompt](../03-burc/AJAN.txt) · [Betikler](betikler/) |

Dosyayı açtıktan sonra **Download raw file** ile indir.

> **Durum: taslak.** Üreten ajan kareleri ve ölçüleri kontrol etti. Bağımsız inceleme yapılmadı.

## Ölçülen değerler

| Film | Kontrol | Sonuç |
|---|---|---|
| P26 | Mil ekseni, model koordinatında | x = −0,8128 mm, z = 0 |
| P26 | Topuz, mil ve set vidasının son dönüşü | üçü de 72°, mil yükselmiyor |
| P26 | Tamamlanan gövde hacmi / hedef | 12404,19 / 12405,43 mm³ |
| X4 | Kanat uçlarının CSV'den en büyük sapması | 0,0005 mm |
| X4 | GLB'nin kayıtlı pozu | sıfır değil, 216° fazı |
| X4 | Arka kanatların öne göre fazı | 12 kare, 90° önde |
| Burç | Pres koçunun 1. kareden 85. kareye inişi | 35,0 mm |

## Bilmen gerekenler

- **P26:** STEP dosyası SolidCraft ile GLB'ye çevrilirken gövdenin küresel köşeleri ağa aktarılmadı. Yüzey, `valve_body.part.txt` içindeki ölçülerle tamamlandı. Somunların havadaki dönüşü görseldir, diş adımını göstermez. Film akış veya sızdırmazlık göstermez.
- **X4:** Işık izleri CSV'deki uç konumlarından çizildi. Sunum ayağı ve su yüzeyi sahneye eklendi, tasarımın parçası değildir. Film kinematik bir gösterimdir, uçuş veya aerodinamik sonucu değildir.
- **Burç:** 121 kare yeniden render edilmedi. 16:9 kadraj için yalnız yanlara fon eklendi. Pres yakın planı özgün sahnede yeni kamera ve ışıkla render edildi. Alttaki zamanlama şeridi `hareket.csv` değerlerini izler. Her istasyonda farklı bir parça işlenir.

## Yeniden üret

P26 ve X4 sahneleri doğrudan açılır. Burç kurgusunun ara kareleri boyutları nedeniyle depoda yok, önce onları üret:

1. [Ek arşivlerdeki](../03-burc/ekler/) iki PNG paketini `03-burc/` içine çıkar. `03-burc/frames/0001.png` … `0121.png` oluşmalı.
2. `bolum-06` klasöründe çalıştır. Python 3, NumPy ve Pillow gerekir. Betik Windows'taki Bahnschrift yazı tipini kullanır.

   ```sh
   python cekimler/betikler/burc_malzeme.py 03-burc cekimler/03-burc/kurgu_malzeme
   ```

3. `cekimler/03-burc/burc_kurgu.blend` dosyasını aç.

Her betiğin kullanımı dosyanın başında yazar. `p26_sahne.py` için önce STEP'ten GLB üret:

```sh
solidcraft-cli run --in 01-p26/P26-igne-valf-montaji.step --out p26.glb --chord 0.001 --allow-errors
```
