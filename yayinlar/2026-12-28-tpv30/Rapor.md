# MİHENK 30 · Teknik karar ve doğrulama raporu

**Türkişi Engineering • TPV30 • C • 28 Aralık 2026**

Dış ölçü 2120 × 650 × 2187 mm. Çıkış ekseni yerden 1000 mm. Kovan tepesindeki yarıklar soğutma egzozu olarak korunur. HMI, operatör tarafında tahrik bölmesine yakın durur. Kalıp sağa açılır, sökme hattı panelin önünden geçmez. Kurutucu ve fan bağlantılarının nihai bina tesisatı bu ölçülerin dışındadır.

## 1 · Mimari

30 araştırma görevi on kapasite dalgasında yürütüldü. İçerik ve birincil bağlantılar [araştırma dizininde](01_Arastirma/Kapsam.md). Teknik hacim, imalat, otomasyon ve doğrulama için daha sonra 24 görev yürütüldü. Ürün videolarının erişilebilen açıklamaları yardımcı bilgi sağladı. Makine boyutları ve arayüzler katalog veya sayısal tasarım verisinden gelir. Bazı kataloglar arşiv kopyalarıdır. Müşteri siparişinde güncel üretici teyidi gerekir.

| Karar | İncelenen alternatif | Seçim gerekçesi ve açık konu |
|---|---|---|
| Düz giriş, üç bölümlü sağ helis | Yivli boğaz ve bariyer kanadı | Düşük hedef debi, ısıl yük ve Ø30 kesitte temizlenebilirlik için ilk numunede klasik vida. Katı taşıma veya erime kararsızlığında ikinci vida karşılaştırması. |
| Soğuk boğaz, gravite besleme | Kayıp ağırlık besleme, eriyik pompası | Başlangıçta basit malzeme yolu. 5 dk debi CV değeri %2’yi geçerse köprüleşme ve basınç etkisi ayrıştırıldıktan sonra dozaj deneyi. |
| Eksenel helisel redüktör ve ayrı baskı yatağı | Entegre ekstrüder redüktörü, servo | Piyasada bulunabilen B5 arayüzleri, servis edilebilir baskı yatağı ve bağımsız yük yolu. Uzunluk bedeli motorun eksenel uzanımı. |
| 60 L entegre kurutma | Ara deponun harici kurutucudan beslenmesi | Önceki 20,26 L hacim 3 saat stok için yetmiyor. Yeni köprü makineyi yükseltiyor. Kaldırma ve devrilme kontrolü gerekli. |
| Tek EC fan ve klapeler | Üç küçük bağımsız fan | Z3’te tek küçük fanın serbest debisi bile hedefi karşılamadı. Ortak fan basınç rezervi sunuyor. Arızası tüm bölgeleri etkiler, dal debileri ayrı izlenir. |

[Avrupa](01_Arastirma/R04.md), [Kuzey Amerika](01_Arastirma/R05.md) ve [Asya](01_Arastirma/R06.md) emsalleri arasında Toyo Seiki ER-1 aynı nominal çap ile L/D'yi, HPE-125A benzer tahrik sınıfını gösteriyor. Farklı reçine ve ölçüm koşullarındaki katalog debileri bu makinenin kabul verisi olamaz.

## 2 · Vida, akış ve ısı

[Üretici kılavuzunun şekil 6 ve 9'u](https://www.exxonmobilchemical.com/-/media/project/wep/exxonmobil-chemicals/chemicals/solutions-by-industry/automotive/weatherseals/santoprene_extrusion_guide_enpdf.pdf#page=7) ve [121-67W175 veri föyü](https://sufa-tj.com/upload/portal/20240902/e3d1a0497c7236c028b2b22eb8d642d7.pdf) başlangıç dayanağı. Alternatifler ve patent kapsamının teknik özeti [R03](01_Arastirma/R03.md) ve [R07](01_Arastirma/R07.md) içinde. Patent incelemesi ticari kullanım izni değerlendirmesi içermez.

S01 sağ helis, 30 mm sabit hatve, 17,66° dış hatve açısı, 3 mm eksenel kanat, R1,25 takım kökü. Etkin bölüm 180 + 240 + 420 = 840 mm. 29,92 mm tepe ve 30 mm delik nominal soğuk radyal aralığı 40 µm yapar. A sürümündeki Ø19,72 kök, yük incelemesinden sonra Ø20,92'ye çıktı. Ø26,52 ölçüm kökü korundu. Çelik kanal derinliği oranı 4,50 / 1,70 = 2,647. Ek pimli karıştırıcı kullanılmadı. Küçük kesitte akışı kısma ve artık tutma riskine karşı önce basit helis, elek ve kırıcı plaka denenir.

**Hesaplanan nokta** 840 kg/m³ eriyik yoğunluğunda 7 kg/sa, 2,315 cm³/s hacimsel akıştır. Düz kanal ve yan duvar düzeltmesi yaklaşık 75,9 dev/dk veriyor. Ø3 × 36 mm kalıp paraleli 47,8 bar, 37 × Ø3 mm delikli plaka 6,5 bar, giriş ve elek varsayımı 15 bar. Toplam yaklaşık 69,3 bar. Temsilî kanal kayma hızı 65 s⁻¹. [Akış raporu](02_Hesap/Debi.md) ve [duyarlılık matrisi](02_Hesap/Senaryolar.csv) hesap girdilerini ve kalış süresini verir. Yaklaşık toplam 83 s stok süresine kafa için 50 cm³ varsayımı dahildir.

**Sınır** Akış üssü ve kıvam katsayısı farklı TPV formülasyonundaki iki noktadan tahmin edildi. [R08](01_Arastirma/R08.md) deney aralığını ve kayma düzeltmesini açıklıyor. Sürükleme %20 azalırsa tahmin 95,4 dev/dk, 1440/15,3 = 94,1 dev/dk anma sınırını aşar. İlk deneyde devir ve kalıp direncini ayrı değiştirerek gerçek eğrileri ölçün. Veriler yeterli olmadığında 7 kg/sa iddiasında bulunmayın.

**Sayısal ısıl model** Üç bağımsız kovan çevrimi 175/180/190 °C. Kafa ve kalıp için iki ek çevrim 195 °C. Toplam elektrikli ısıtma 3,6 kW. Z1’de boğazın ısı çekmesi nedeniyle 300 W'lık üç bandın ortalama güç payları %66/22/12 olarak denenecek. Tek PID'nin azami toplamı bu oranlarla yaklaşık 455 W. [Isıl model](02_Hesap/Isil.md) tam yük taramasında Z2 ve Z3 için yaklaşık 303 ve 620 W soğutma öngörüyor. Hedef ısı atımı paylı olarak 500 ve 750 W. 200 m³/sa, 450 Pa fan teklif noktası için [Rev C kayıp taraması](02_Hesap/TekFan.md) 291–428 Pa verdi. Gerçek fan eğrisi, kanal kaçakları ve kanatçık temasını eşzamanlı deneyle doğrulayın.

**Kurutma** [motan teknik tablosu](https://www.motan.com/fileadmin/data/products/pdf/drying/luxor-ca-s/tr_LUXOR-CA-S.pdf#page=11) 60 L, yağsız ve susuz 5–7 bar beslemeyi ve 10–25 m³/sa proses havasını tanımlar. 0,55 kg/L ve %80 etkin hacim 26,4 kg, ideal ortalama 3,77 sa sağlar. İlk çıkış süresi daha kısa olabilir. 82 °C’de 3 saatlik nem alıcılı kurutma gereğinin basınçlı kuru hava ile sağlandığı lot nemi ve tanecik izleme deneyiyle gösterilmeli. Uygunluk sağlanana kadar reçine üreticisinin nem alıcılı yöntemi korunmalı.

## 3 · Yük yolu ve arızalar

3 kW MX3-100L2-4, CHC35 i=15,3 ve ROTEX SH48 üzerinden D16'ya bağlı. 0,25 kWh/kg motor boyutlandırma referansı 1,75 kW veya 220 Nm mertebesi verir. Enerji sayacıyla alınacak değer ısıtıcılar, sürücü, yardımcılar, kurutucu ve tesis basınçlı havası ayrı ölçülerek kapanmalıdır. Özgül elektrik tüketimi için toplam kWh satılabilir kuru kg'a bölünür.

D18 tek yönlü SKF 51408, mil omzundan D20 sabit dayamasına eksenel yük aktarır. İki 6008 radyal kılavuzdur. 69,3 barın Ø30 izdüşümündeki karşılığı 4,90 kN. 200 bar inceleme yükünde 14,14 kN, saf eksenel temel ömür tahmini yaklaşık 67.900 sa. Basınçsız başlangıçta minimum yük, karşı tutma, AF24 yuvanın hangi alın yüzünde yük taşıyacağı ve yağlama teyit edilmelidir. [Mekanik hesap](02_Hesap/Mekanik.md) ve [bağımsız denetim](08_Dogrulama/Denetim_Mekanik.md).

**Sıcak çalışma için kritik engel** Serbest konsol varsayımı 1,25 mm sehim verir. Kovan ve malzemenin sağladığı desteği içermeyen burkulma taramasında ilk özdeğer yaklaşık 119 bar eşdeğeridir. Bu değer aday 140 bar bağımsız kesmeden düşük. Yükün dağılımı, gerçek yanal destek, sıcak hâlde temas, yorulma ve duruş basınç artışı doğrulanmadan eşikler serbest bırakılamaz. 200 bar tasarım incelemesidir. İzin verilen çalışma basıncı henüz belirlenmedi.

[Emniyet incelemesi](08_Dogrulama/Emniyet.md) ve [28 hata senaryosu](06_Otomasyon/Kilit_test.csv) basınç kanallarını, mekanik tahliyeyi, ısıtıcı kontaktörlerini, soğuk başlatmayı, sürücü arızasını, ortak fan kaybını, kilit ve yeniden başlatmayı kapsıyor. STO enerjiyi ayırmaz. Kalıp, elek, vida ve besleme müdahalelerinde kalan basınç, sıcaklık ve hareket öncelikle güvenceye alınmalıdır. Gerçek tıkama ile koruma deneyi öngörülmüyor.

## 4 · Sayısal doğrulama ve teslim sınırı

- SolidCraft'ta B01 ölçüye bağlı özelliklerle oluşturuldu. Diğer modüller adlandırılmış STEP alt montajları. Sabit parçalar gövdeye, vida aktarma miline bağlandı. X eklemli dönme çalışması 120 adımda −910,8° hareket tanımlar. İki saniyelik hız eşdeğeridir. Fiziksel yük simülasyonu içermez.
- [Modül kontrolü](08_Dogrulama/Carpisma.md), [düzeltmeler](08_Dogrulama/Revizyon.md) ve [C taraması](08_Dogrulama/RevC_Kontrol.md) ayrı kapsamdadır. Dört dişin nominal zarf örtüşmesi pilot deliği temsilinden gelir. Kullanıcı arayüzündeki iki tutamak ve kartuş köşeleri son STEP geri okuma testiyle düzeltildi. Sonraki küçük değişiklikler için tüm üretim toleranslarıyla dinamik geçiş simülasyonu yapılmadı.
- [STEP geri okuma](08_Dogrulama/STEP_dogrulama.json) 324 kayıt, 330 katı, aynı dış sınırlar ve beş hareket örneğini kontrol eder. İki HMI grafik kaydında birden fazla katı var. Çizimler ön mühendislik düzeyindedir. Birleşim kaynakları, kablo ve hortum güzergâhları, sertifikalı portlar, konektörler, somun kilitleme ve katalog iç işlevlerinin tamamı modellenmedi.
- [Kabul testi](08_Dogrulama/Kabul.md) üç bağımsız başlangıç, her birinde 12 × 300 s kuru net tartım, zaman kaydı ve belirsizlik gerektirir. Her koşuda q − U ≥ 7,00 kg/sa, CV ≤ %2 ve ilk/son yarım saat farkı ≤ %2 proje ölçütüdür. Hedef numune yaklaşık 583,3 g'dır. Sentetik hesap testleri fiziksel kabul yerine geçmez.
- Tek prototip [bütçesi](07_Kilavuz/Maliyet.md) 68.713 EUR baz, %20 rezervle 82.456 EUR. 10 adet ilk üretimde 51.193 EUR/adet tahmin edildi. Fiyatı dayanaklı beş kalem dışındaki tutarlar teklif bekliyor. KDV hariç.

