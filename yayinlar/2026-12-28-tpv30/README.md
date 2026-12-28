# MİHENK 30 · TPV profil ekstrüderi

**Türkişi Engineering · Rev C · 28 Aralık 2026**

<a href="11_Medya/Mihenk30.mp4">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="09_Gorsel/10_Mihenk.png">
    <img src="11_Medya/Mihenk30.gif" alt="MİHENK 30 · 324 bileşenin patlatılmış görünümü, dönen vida ve montaj" width="100%">
  </picture>
</a>

[8 saniyelik filmi aç](11_Medya/Mihenk30.mp4) · [GIF’i indir](11_Medya/Mihenk30.gif?raw=true) · [Sabit ürün görseli](09_Gorsel/10_Mihenk.png) · [Animasyonun Python kaynağı](11_Medya/Vitrin.py)

Ø30 mm tek vidalı, 28D etkili çalışma boyu ve üç bağımsız kovan ısıtma bölgesi olan pilot ekstrüder. Referans işlem, Santoprene 121-67W175 granülünden değiştirilebilir Ø3 × 36 mm test kalıbına akıştır. **7 kg/sa hedefi henüz fiziksel prototipte doğrulanmadı.** Dosyalar mühendislik incelemesi içindir. Satın alma, imalat ve sıcak devreye alma onayı bekliyor.

[SolidCraft montajını indir](03_CAD/MIHENK_30_RevC.sc) · [Komple STEP](04_STEP/MIHENK_30.step) · [Parça STEP dosyaları](04_STEP/Parca) · [Teknik rapor](Rapor.md) · [Kaynak kodla yeniden üretim](KAYNAKLAR.md)

## Makinenin içine bakın

Filmde önce 324 CAD bileşeni ayrılıyor. Kamera 840 mm boyunca dönen vidayı izlerken besleme, sıkıştırma ve ölçüm bölgeleri sırasıyla vurgulanıyor. Hareketler tanıtım amaçlıdır. [Bağımlılıkları](requirements.txt) kurduktan sonra Windows’ta proje klasöründen `python 11_Medya/Vitrin.py` komutuyla MP4 ve GIF dosyalarını yeniden oluşturabilirsiniz. Betik yerel STL dosyalarını, Arial, Segoe UI ve Consolas yazı tiplerini kullanır.

| Patlatılmış görünümden montaja | Vida dönüşü ve TPV akışı |
|---|---|
| [![Montaj](09_Gorsel/Patlatma.png)](09_Gorsel/Patlatma.mp4) | [![Kesit](09_Gorsel/Kesit.png)](09_Gorsel/Kesit.mp4) |
| [Montaj videosu](09_Gorsel/Patlatma.mp4) | [Kesit videosu](09_Gorsel/Kesit.mp4) |

SolidCraft'ta **TPV 75.9 rpm | 2 s** çalışmasını açın. Dönüşü görebilmek için Barrel, Feed, Shroud, Zone1–3 ve Enclosure gruplarını geçici olarak gizleyin. Patlatılmış görünümün adı **Servis • alt montajlar**. Basitleştirilmiş satın alma modellerinin iç mekanizmaları harekete katılmaz. Montaj videosu parçaların konumunu anlatır. Güvenli işlem sırası için bakım kılavuzunu kullanın. Vida kesitindeki B etiketi, C'de de kullanılan vida revizyonudur. Malzeme hareketi şematiktir.

### İzleyici geri bildirimiyle yapılan değişiklikler

* Üst mazgallar korundu. Kalıp tarafındaki tek EC fan üç bağımsız motorlu klapeyi besliyor. [Fan seçimi ve ölçüm planı](02_Hesap/TekFan.md).
* Granül deposu yerine 60 L basınçlı kuru hava ile çalışan kurutucu hazne ve taşıyıcı köprü eklendi. [Kurutucu ve bağlantılar](05_Resim/Feed.md).
* D18 baskı yatağı **SKF 51408**. İtme yükünün yolu D16 mil omzundan sabit dayama ve D25 sehpasına uzanıyor. [Tahrik kesiti](05_Resim/MIHENK_30_D_Tahrik.pdf).

![Muhafazalar kaldırıldığında montaj](09_Gorsel/11_Servis.png)

## Mühendislik dosyaları

| Başlık | İçerik |
|---|---|
| Araştırma | [30 araştırma notu](01_Arastirma) · [Karar gerekçeleri](Rapor.md) |
| Hesap | [Akış ve kalış](02_Hesap/Debi.md) · [Mekanik](02_Hesap/Mekanik.md) · [Isıl model](02_Hesap/Isil.md) · [Senaryolar](02_Hesap/Senaryolar.csv) |
| CAD | [Vida kaynağı](03_CAD/vidab.py) · [Kovan kaynağı](03_CAD/barrel.py) · [Parametrik kovan](03_CAD/B01_Kovan.sc) · [Alt montajlar](04_STEP/Modul) |
| Resimler | [Genel yerleşim](05_Resim/MIHENK_30_GA.pdf) · [Vida ve kovan](05_Resim/MIHENK_30_Imalat_S01B_B01.pdf) · [Kafa ve kalıp](05_Resim/MIHENK_30_H01_H04.pdf) · [324 parçanın ölçü atlası](05_Resim/Parca_Atlas.pdf) |
| Otomasyon | [Elektrik](06_Otomasyon/Elektrik.md) · [Kontrol akışı](06_Otomasyon/Durum.md) · [Giriş çıkış](06_Otomasyon/IO.csv) · [Hata testleri](06_Otomasyon/Kilit_test.csv) |
| İmalat ve servis | [Parça listesi](07_Kilavuz/Parca_listesi.csv) · [Maliyet](07_Kilavuz/Maliyet.md) · [Montaj ve bakım](07_Kilavuz/Montaj_Bakim.md) |
| Doğrulama | [Mekanik denetim](08_Dogrulama/Denetim_Mekanik.md) · [Çakışma](08_Dogrulama/Carpisma.md) · [C değişiklikleri](08_Dogrulama/RevC_Kontrol.md) · [Emniyet](08_Dogrulama/Emniyet.md) · [Kabul](08_Dogrulama/Kabul.md) |
| Görseller | [Blender sahnesi](09_Gorsel/MIHENK_30.blend) · [Tek fanlı soğutma](09_Gorsel/12_TekFan.png) · [Çevrimdışı proje sayfası](INDEX.html) |

### İmalat öncesi bekleyen işler

Yatay vidanın gerçek film desteği ve sıcak yorulması, ısı atımı, kurutma eşdeğerliği, basınç tahliyesi, emniyet işlevleri ve gerçek sınıfa ait akış eğrisi deney gerektiriyor. Parça atlası dış ölçü kontrolü içindir. Her parça için üretime serbest bırakılmış toleranslı resim, sertifikalı elektrik projesi veya doğrulanmış PLC programı sunulmuyor. Prototipin %20 rezervli maliyet tahmini **82.456 EUR**, KDV hariç. Tedarikçi teklifleri bekleniyor.
