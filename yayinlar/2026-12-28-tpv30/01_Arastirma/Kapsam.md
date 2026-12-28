# Araştırma ve model doğrulama yöntemi
Türkişi Engineering · TPV30 · Rev A · Ön tasarım

Araştırma dalgaları üç eşzamanlı çalışma yuvasını paylaşır. Numaralar konu sırasını gösterir. Her kayıt, o çalışmayı yapan araştırmacının teknik notudur. Kaynakların güven düzeyi aynı değildir. Malzeme föyü ve üretici teknik çizimleri önceliklidir. İkinci el ilanları ve benzer reçinelerin sonuçları yalnız kıyasa girer. Sayısal kabuller ve hesaplar mühendislik dosyalarında ayrı tutulur.

| Görevler | Kapsam |
|---|---|
| R01–03 | İşleme kılavuzu, ticari TPV, alternatif reçineler |
| R04–06 | Avrupa, Kuzey Amerika ve Asya makine katalogları |
| R07–09 | Patent kesitleri, reoloji, debi modelleri |
| R10–12 | Vida geometrisi, kovan ve toleranslar, besleme |
| R13–15 | Kalıp ve elek, ısıtıcı ve soğutma |
| R16–18 | Motor, redüktör ve kaplin |
| R19–21 | Eksenel ve radyal yataklama, basınç ölçümü |
| R22–24 | Sıcaklık ölçümü, otomasyon, makine güvenliği |
| R25–27 | Basınç tahliyesi, bakım, profil kalitesi |
| R28–30 | Maliyet, doğrulama ve servis |

## Yönteme etkisi olan yerel çalışma

Türkişi CAD Agent projesinin turkisi-cad F23 deposunda README, tools/solidcraft ve benchmark/degerlendirme/olc/olc.py incelendi. Buradan parametrik girdi dosyalarını modellerle birlikte teslim etme, modelleme komutlarını yeniden çalıştırabilme ve geometrik karşılaştırmayı dışa aktarılmış dosya üzerinden yapma yöntemi alındı. Özgün bir referans makine mevcut olmadığı için karşılaştırma verisini teknik isterler, arayüzler ve bağımsız kontrol hesapları oluşturur. F23'ün puanı bu makine için kullanılamaz.

[Makine güvenliği için HSE PPIS7 tablosu](https://www.hse.gov.uk/pubns/ppis7.pdf) boğaz erişimi, sökülebilir huni, sıcak yüzey ve sıçrama siperlerini ayrı tehlikeler olarak inceler. Tasarım risk değerlendirmesi ve yerel mevzuat incelemesi ayrıca yapılmalıdır. Katalogda bulunması veya modelde görünmesi güvenlik işlevinin kanıtı sayılmaz.
