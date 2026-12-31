# Tüp dolum ve kapatma makinası

[← Tüm yayınlar](../README.md) · [60 saniyelik film](gorsel/film.mp4) · [Zamanlama diyagramı](zamanlama.svg) · [Patlatılmış görünüş](gorsel/patlatilmis.jpg)

<picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/genel.jpg"><img src="gorsel/genel.webp" width="100%" alt="Tüp dolum makinası çalışıyor: döner tabla adım adım ilerliyor, tüpler kasetten iniyor, doluyor, kapatılıyor ve tünele kayıyor"></picture>

Tabla her adımda 36° döner ve durur. O duruşta on istasyon aynı anda çalışır, makinadan dolu ve kapalı bir tüp çıkar. Plastik ve lamine tüplere 50–150 ml krem ya da jel doldurmak için tasarlandı. Montajda 1.566 parça var, hepsi SolidWorks 2024'te kuruldu.

**Bu bir tasarım çalışmasıdır, imalata hazır değildir.** Prototip yapılmadı; hız, dolum ve sıcaklık değerleri hesaptır, ölçülmedi.

## Boş tüpten dolu tüpe

<picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/tup-yolu.jpg"><img src="gorsel/tup-yolu.webp" width="100%" alt="Makina gizli, yalnız tüpler görünüyor: kasetten inen tüp dikiliyor, tabla çevresinde ilerliyor, ucu yassılıyor ve devrilip çıkıyor"></picture>

Makina gizlenince bir tüpün yolu ortaya çıkıyor. Sağdaki kasette yatan boş tüp saat yönünün tersine bütün tablayı dolaşıyor ve ucu yassılmış hâlde öne devriliyor.

1. **Yükleme.** Ayırıcı kasetten tek tüp bırakır. Beşik tüpü 90° dikip yuvanın üstüne getirir, itici yuvaya basar.
2. **Bastırma.** Tüp yuvasına oturtulur, içi havayla temizlenir.
3. **Yönlendirme.** Tüp en çok bir tur döner, algılayıcı baskı işaretini bulunca durur. Böylece dikiş hep baskının aynı yerine gelir.
4. **Dolum.** Nozul yerinde durur, tüp yuvasıyla birlikte ona kalkar. Servo motorlu piston ürünü basar.
5. **Isıtma** (5 ve 6). Sıcak hava memesi tüpün içine iner ve ağzın iç yüzünü ısıtır. Dıştaki su soğutmalı halka baskıyı korur.
6. **Kapatma** (7 ve 8). Çeneler ısınan ağzı sıkıp kaynatır ve kodu basar. İkinci çift, dikiş soğurken onu bir kez daha bastırır.
7. **Kesme** (9). Dikişin fazla ucu düz kesilir.
8. **Çıkış** (10). Tüp alttan itilir, süpürücü onu oluğa devirir. Sağlam tüp tünelden, hatalı tüp kuyudan çıkar.

## Yakından bakın

| Yükleme: kaset, beşik ve itici | Dolum: tüp nozula kalkıyor |
|---|---|
| <picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/yukleme.jpg"><img src="gorsel/yukleme.webp" width="100%" alt="Kasetten inen tüp beşikle dikiliyor, itici onu yuvaya basıyor"></picture> | <picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/dolum.jpg"><img src="gorsel/dolum.webp" width="100%" alt="Tüp yuvasıyla birlikte sabit nozula kalkıyor, dolunca iniyor"></picture> |
| **Isıtma: iki istasyon, bir araba** | **Kapatma ve kesme** |
| <picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/isitma.jpg"><img src="gorsel/isitma.webp" width="100%" alt="İki sıcak hava memesi yan yana iki tüpün içine iniyor ve geri kalkıyor"></picture> | <picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/kapatma.jpg"><img src="gorsel/kapatma.webp" width="100%" alt="Saydam gösterilen modüllerin içinde çeneler tüpün ağzını sıkıyor, üçüncü modül ucunu kesiyor"></picture> |
| **Çıkış: tünel, ret kapağı ve kuyu** | **Tablanın altı: kaldırma ve indeksleyici** |
| <picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/cikis-yakin.jpg"><img src="gorsel/cikis-yakin.webp" width="100%" alt="Turuncu kapak kapalıyken tüp tünelden çıkıyor, kapak kalkınca tüp alttaki kuyuya düşüyor"></picture> | <picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/tabla-alti.jpg"><img src="gorsel/tabla-alti.webp" width="100%" alt="Tablanın altında kaldırma mili tüpü nozula çıkarıyor, indeksleyici tablayı döndürüyor"></picture> |

GIF'ler modelin kendi hareketinden, iki tabla adımını gösteren 60 konumla üretildi. Bir adım gerçekte 2,0 saniye sürecek şekilde hesaplandı; görüntü yaklaşık 1,35 kat yavaştır. İçerisi görünsün diye bazı parçalar saydam ya da gizli, ret kapağı turuncudur. Tüpler yalnız görsellerde var.

<details>
<summary>İstasyon numaralarıyla çalışan makina</summary>

<img src="gorsel/calisma.gif" width="70%" alt="On istasyon numaralı; birinci tüp sağlam olarak tünelden çıkıyor, ikincisi kuyuya düşüyor">

</details>

## Bir çevrimde ne oluyor?

Tabla 0,32 saniyede döner, sonra durur. En uzun iş dolum olduğu için hızı o belirler.

![Bir çevrimde 14 hareketin zamanlaması: tabla döner, sonra yükleme, dolum, ısıtma, kapatma, kesme ve çıkış birlikte çalışır](zamanlama.png)

| Tüp | Hesaplanan hız |
|---|---|
| 50 ml, Ø30 × 110 ve Ø35 × 90 | 40 tüp/dakika |
| 100 ml, Ø35 × 148 | 36 tüp/dakika |
| 100 ml, Ø40 × 125 | 35 tüp/dakika |
| 100 ml, Ø50 × 110 | 34 tüp/dakika |
| 150 ml, Ø40 × 165 | 30 tüp/dakika |
| 150 ml, Ø50 × 130 | 29 tüp/dakika |

Değerler saniyede 150 ml dolum içindir.

## Özellikler

| | Değer | Dayanak |
|---|---|---|
| Tüp | Plastik ve lamine; Ø30, 35, 40 ve 50 mm | Tasarım |
| Tabla | Ø720 mm, 10 istasyon, kamlı indeksleyici | CAD |
| Dozaj | Ø50 mm piston, 90 mm strok, servo motor | CAD ve hesap |
| Hazne | 35 litre | CAD ölçümü |
| Isıtma | Sıcak hava, iki istasyon, 2 × 2 kW | Tasarım |
| Dış ölçü | 1439 × 2163,5 × 2051,5 mm | CAD ölçümü |
| Ağırlık | 1.081 kg | CAD |

**Boy değişince** tek el çarkı bütün üst takımı 120 mm aralıkta kaldırıp indirir; dolum ve çıkış ayar istemez. **Çap değişince** yuva burçları, ısıtma memeleri ve halkaları, beşik oluğu, itici başı ve gerekirse nozul değişir.

### Sekiz ana grup

| Grup | İçindekiler | Parça dosyası |
|---|---|---:|
| Şase | Kaynaklı gövde, göbek plakası, su tavası | 11 |
| Dolum | Tüp kaldırma, piston, yön vanası, nozul, hazne | 41 |
| Tabla | Döner tabla, ray, 10 yuva, çapa göre değişen burçlar | 21 |
| Üst plaka | Kolon, boy ayarı, üst plaka | 17 |
| Isıtma | Araba, memeler, soğutma halkaları | 22 |
| Çene | İki baskı modülü, bir kesme modülü | 15 |
| Yükleme ve çıkış | Kaset, ayırıcı, beşik, itici, süpürücü, oluk | 87 |
| Kabin | Çerçeve, altı kapı, saclar, tünel, ret kuyusu | 34 |

<picture><source media="(prefers-reduced-motion: reduce)" srcset="gorsel/patlatma.jpg"><img src="gorsel/patlatma.webp" width="100%" alt="Makina sekiz grubuna ayrılıyor, yeniden birleşiyor ve kabin üstüne iniyor"></picture>

## Sağlam ve hatalı tüp nasıl ayrılıyor?

Tünelin tabanında bir kapak var. Kapalıyken tüp üstünden kayıp çıkar, kalkınca alttaki kapalı kuyuya düşer. Hava kesilirse yay kapağı kuyuya açık tutacak şekilde tasarlandı. Böylece denetlenmemiş tüp sağlamların arasına karışmaz.

Tünelin ikinci işi güvenlik. Elini çıkıştan sokan biri dönen tablaya ulaşmasın diye tünel 507 mm dışarı uzuyor. Modelde tünelin ucundan tehlikeli bölgeye en kısa yol 863 mm, hedefimiz 850 mm'ydi. Risk değerlendirmesi yapılmadı.

## Ne ölçüldü?

| Denetim | Sonuç |
|---|---|
| Ana montaj | 1.566 parça, hepsi tam tanımlı, yeniden kurmada hata yok |
| Çakışma | Vida dişi ve sıkı geçme dışında parçalar birbirine girmiyor |
| Kasetten yuvaya tüp yolu | Dört çap ve üç boyda (113, 158, 203 mm) açık |
| Çıkışta sağlam tüpün yolu | Hesapta 325–375 mm/s süpürücü hızında 288 denemenin 288'i geçti |
| Vida dişleri | 812 diş tarandı, payı az kalan üçü derinleştirildi |

## Bağımsız denetim ne buldu?

Parçaları çizmeyen ajanlar modeli altı turda kendi ölçümleriyle inceledi ve 115 bulgu yazdı: 11 kritik, 31 orta, 73 küçük. Kritik hataların hepsi düzeltildi. Üçü özellikle öğreticiydi:

- **Vana ters yöndeydi.** Çakışma taraması tertemizdi, ama ürün nozula hiç akmayacaktı. Tarama parçaların çarpışmasını görür, işin yapılıp yapılmadığını görmez.
- **Uzun tüp oluğa girmiyordu.** İlk denetim tüpü bilye gibi kaydırmıştı. Gerçek boyuyla devrilince 203 mm'lik tüp koruma kutusunun üstünde kaldı. Kutu kalktı, yerine tünel geldi.
- **En ince tüp boşluğa düşüyordu.** Ø30 tüp, pim ile oluk arasındaki 33 mm'lik aralıkta sıkışıyordu. Oluğun ucu 13 mm uzatıldı.

**Son düzeltme bağımsız olarak yeniden denetlenmedi.** Uzatılan oluk ucunun boşluklarını çizen ajan ölçtü. GIF'ler ve film bu düzeltmeden hemen önceki modeldendir.

## Bilinen sınırlar

- **Gerçek tüple hiçbir şey denenmedi.** Tüpün devrilişi iki ayrı kesitte hesaplandı, yuvarlanması ve tüpün tüpe çarpması hesapta yok.
- **Çıkışın hız aralığı dar.** Süpürücü 325–375 mm/s arasında kalmalı. Hatalı tüpün yolu yalnız 300 mm/s'de hesaplandı.
- **Kapatma sonucu denemeye bağlı.** Isıtma ve soğuma süreleri tek boyutlu ısı hesabından geliyor.
- **Tesisat yok.** Hortum, kablo, su hattı, pano içi, algılayıcılar ve kapı kilitleri çizilmedi. Kontrol yazılımı yazılmadı.
- **İmalat resmi ve maliyet hesabı yok.**

## Dosyalar

| İnceleme | Dosyalar |
|---|---|
| Film | [60 saniye, müzikli](gorsel/film.mp4) |
| Resimler | [Kabinli](gorsel/kabinli.jpg) · [Kabinsiz](gorsel/genel-kabinsiz.jpg) · [Patlatılmış](gorsel/patlatilmis.jpg) |
| Animasyonlar | [Numaralı istasyonlar](gorsel/calisma.gif) · [Çıkış, açıklamalı](gorsel/cikis.gif) · [öbürleri](gorsel/) |
| Hareket | [Zamanlama diyagramı](zamanlama.svg) |

| | |
|:---:|:---:|
| [![Kabinli makina](gorsel/kabinli.jpg)](gorsel/kabinli.jpg) | [![Kabinsiz makina: şase, tabla, hazne, kaset ve çıkış tüneli](gorsel/genel-kabinsiz.jpg)](gorsel/genel-kabinsiz.jpg) |

## Nasıl yapıldı?

Araştırmayı, hesabı ve modeli Claude oturumlarından oluşan bir ekip yaptı: bir lider, bir araştırmacı, üç çizim üyesi ve ayrı denetçiler. Parçalar SolidWorks'ün programlama arayüzünden betiklerle çizildi. İstekleri ve ana kararları Ahmet Talha Olmuştur verdi. İlk istekten çizimin kapanmasına kadar 27 saat 23 dakika geçti. Görseller ve film aynı modelden Blender'da hazırlandı, filmin müziği de bu iş için üretildi.

Soru ve yorumlar için: [Projelerimiz](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions/categories/projelerimiz).
