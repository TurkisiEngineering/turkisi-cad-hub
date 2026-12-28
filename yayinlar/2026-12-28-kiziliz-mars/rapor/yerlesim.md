# R2E · Genişletilmiş motor ve servo yatağı

![Daha geniş alt motor ve köprü](../gorsel/R2E.png)

D30, R2'nin 260 g motor ve 90 g servo bütçesi ile ayrılmış hacimler arasında tutarsızlık buldu. Motorlar için gereken ortalama yoğunluk yaklaşık 27,6 g/cm³, servolar için 40,4 g/cm³ çıkıyordu. Bu yüzden **iki motorun ve altı servonun yerleşimini ayrı bir belgede yeniden kurduk**. Seçenek, ana modelin kendi hacim testleriyle karışmaması için R2E adıyla izleniyor.

| Aday boyut veya sınama | R2E sonucu |
|---|---|
| İki motorun stator, çan ve kapak hacmi | 66,393 cm³ |
| Motor başına kütle tahsisi | 130 g, ortalama 3,916 g/cm³ |
| Servo kutusu | 20 × 24 × 11 mm, eksenden 43 mm |
| Altı servo kutusunun toplam hacmi | 31,680 cm³, ortalama 2,841 g/cm³ |
| Yeni yük yolu | 43 mm'deki iticiden 20 mm yarıçaptaki tabla ucuna radyal köprü |
| Bağımsız montaj | 229 kapalı katı, 87 geometri, 19 grup, 18 mafsal, 14 hareket ilişkisi |

Önceki hatve eksenleri, iki rotor merkezi ve taşınma bağlantıları korundu. 60 mm dış çaplı çan, 112 mm taşıyıcı ve 23 mm ötelenmiş servo köprüsü eklendi. Kütleye karşılık gelen hacim artık daha makul. Boşluk oranı, sarım, mıknatıs, sargı soğutma yüzeyi, dişli yerleşimi ve yatak ömrü için donanım seçilmedi.

OpenCascade ile yedi açıda 453 aday parça çifti kesiştirildi. 0,0001 mm³ üzerinde ortak hacim bulunmadı. Nötr durumda aynı gruptaki katılar da karşılaştırıldı. STEP yeniden okundu ve 229 katı ayrı ayrı geçerli çıktı. SolidCraft'ta aynı sayıda kapalı katı ölçüldü. Hareketli köprülerin sehimleri, titreşim, üretim toleransı, sürekli süpürülen hacim ve tam araçla bütünleşmiş deneme bu sonuca dahil değildir.

**Karar.** Hacim değişikliği 530 W elektrik sınırını değiştirmez. Yeni taşıyıcı ve köprülerin gerçek kütlesi tartılıp bütçeye işlenmeden R2E ile serbest uçuş önerilmez. Önce sabit tezgâhta sıcaklık, akım, ivme, hatve ve iki rotorun tork farkı ölçülmelidir.

[SolidCraft belgesi](../cad/variant/ONCU_R2E.sc) · [STEP](../cad/variant/ONCU_R2E.step) · [Parçalar](../cad/variant/R2E/parts/) · [Geometrik denetim](../kontrol/drive_kit.json) · [Yerleşim kaynağı](../src/drive_kit.py)

