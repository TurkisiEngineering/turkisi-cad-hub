# 02 · VORON 2.4r2 Z tahriki

16 dişli motor kasnağını 20 dişli bir kasnakla değiştir. 80 dişli kasnak ve çıkış ekseni sabit kalırken aktarım oranını 5∶1’den 4∶1’e getir. 188 mm kayış için yeni merkez aralığını bul.

| Başlangıç geometrisi | Kullanım |
|---|---|
| [A köşesi · STEP](01-Z-Drive-A.step) | Önce tek köşede motoru ve kayış düzlemini ölç. |
| [Dört köşe · STEP](02-Z-Drive-4.step) | Değişikliği makine koordinatlarında diğer üç köşeye uygula. |
| [Tam yazıcı · ZIP](kaynak/Voron_2.4r2_Assembly_STEP.zip) | Şasi ve çevre parçalarıyla boşlukları kontrol et. |

![VORON Z tahrikinde motor, kasnaklar ve kayış](Aktarma.png)

[Ajana verilecek metin](AJAN.txt) · [Tasarım görevi](GOREV.md) · [Ölçüler ve kayış hesabı](DOGRULAMA.md) · [Tam modül](Modul.png)

STEP dosyaları 16 dişli başlangıç tasarımını içerir. Alt montajları yeniden üretmek için ZIP içindeki `Voron_2.4r2_Assembly.step` dosyasını `kaynak/Voron_2.4r2.step` adıyla kaydet ve bu klasörde `python ayir.py` çalıştır.

VORON Design · [GPL-3.0](kaynak/LICENSE) · [Kaynak ve değişiklikler](KAYNAK.md) · [Ders sayfası](../)
