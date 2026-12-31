# Tüp dolum ve kapatma makinası

**Türkişi Engineering · SolidWorks · 31 Aralık 2026**

<a href="gorsel/film.mp4">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/patlatma.jpg">
    <img src="gorsel/patlatma.webp" alt="Makina gruplarına ayrılıyor, yeniden birleşiyor ve kabin üstüne iniyor" width="100%">
  </picture>
</a>

[60 saniyelik tanıtım filmini aç](gorsel/film.mp4)

Plastik ve lamine tüplere krem ya da jel dolduran 10 istasyonlu bir makina. Boş tüpü kasetten alıyor, dolduruyor, ağzını sıcak havayla kapatıyor, ucunu kesiyor ve hatalı tüpü ayırıyor.

> **Bu bir tasarım çalışmasıdır, imalata hazır değildir.** Prototip yapılmadı, hız ve dolum değerleri ölçülmedi.

## Nasıl çalışıyor?

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/genel.jpg">
  <img src="gorsel/calisma.gif" alt="Tüpler kasetten iniyor, döner tablada dolup kapatılıyor ve tünelden çıkıyor" width="70%">
</picture>

| İstasyon | Ne oluyor? |
|---|---|
| 1 · Yükleme | Kasetten tek tüp ayrılır, dikilir ve yuvaya itilir |
| 2 · Bastırma | Tüp yuvaya oturtulur, içi havayla temizlenir |
| 3 · Yönlendirme | Tüp döndürülür, baskı yönü bulunur |
| 4 · Dolum | Tüp sabit nozula kalkar, servo motorlu piston doldurur |
| 5–6 · Isıtma | Sıcak hava tüpün ağzını içeriden ısıtır |
| 7–8 · Kapatma | Ağız sıkılıp kaynatılır, ikinci çene soğutarak bastırır |
| 9 · Kesme | Fazla uç kesilir |
| 10 · Çıkış | Sağlam tüp tünelden çıkar, hatalı tüp kapalı kuyuya düşer |

### Sağlam ve hatalı tüp nasıl ayrılıyor?

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/genel.jpg">
  <img src="gorsel/cikis.gif" alt="Turuncu kapak kapalıyken tüp tünelden çıkıyor, kapak kalkınca tüp altındaki kuyuya düşüyor" width="55%">
</picture>

Tünelin tabanında bir kapak var. Kapalıyken tüp üstünden kayıp çıkıyor, kalkınca tüp alttaki kuyuya düşüyor. Hava kesilirse yay kapağı açık tutacak şekilde tasarlandı, böylece denetlenmemiş tüp sağlamların arasına karışmaz.

## Özellikler

| | Değer | Dayanak |
|---|---|---|
| Tüp | Plastik ve lamine, Ø30, 35, 40 ve 50 mm | Tasarım |
| Dolum hacmi | 50–150 ml | Tasarım |
| Hız | 50 ml'de 40, 100 ml'de 34, 150 ml'de 29 tüp/dakika | Hesap, ölçülmedi |
| Dış ölçü | 1439 × 2163,5 × 2051,5 mm | CAD ölçümü |
| Ağırlık | 1.081 kg | CAD |
| Montaj | 8 ana grup, 1.566 parça | CAD |

## Görseller

| | |
|:---:|:---:|
| [![Kabinli makina](gorsel/kabinli.jpg)](gorsel/kabinli.jpg) | [![Kabinsiz makina: şase, döner tabla, hazne, kaset ve çıkış tüneli](gorsel/genel.jpg)](gorsel/genel.jpg) |
| Kabinli görünüş | Kabinsiz görünüş |

<details>
<summary>Patlatılmış görünüş</summary>

[![Sekiz ana grup birbirinden ayrılmış](gorsel/patlatilmis.jpg)](gorsel/patlatilmis.jpg)

</details>

## Nasıl yapıldı?

Araştırmayı, hesabı ve SolidWorks 2024 modelini Claude oturumlarından oluşan bir ekip yaptı. İstekleri ve ana kararları Ahmet Talha Olmuştur verdi. İlk istekten çizimin kapanmasına kadar yaklaşık 27 saat geçti. Modeli, parçaları çizmeyen ayrı ajanlar da ölçerek denetledi.

Görseller ve film aynı modelden Blender'da hazırlandı. Tüpler yalnız görsellerde var. Turuncu kapak ve saydam yüzeyler, içerisi görünsün diye böyle gösterildi.

Soru ve yorumlar için: [Projelerimiz](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions/categories/projelerimiz).
