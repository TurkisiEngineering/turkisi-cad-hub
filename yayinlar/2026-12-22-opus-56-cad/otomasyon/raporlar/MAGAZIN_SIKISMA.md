# MAGAZİN VE AYIRICI: SIKIŞMA DEĞERLENDİRMESİ

Ölçüler CAD'den (θ = 0) okundu ya da ana parametredir. Değerlendirme analitik ve deneyime dayalıdır; prototip denemesi yapılmadı.

## Neden bir çevrimde iki parça çıkmaz

- Parça kulesinde parçalar üst üste durur. Sürgünün itici yüzü yalnız **en alttaki** parçanın yüksekliğindedir (parça 20 mm).
- Sürgü ileri giderken üst yüzü kulenin altını kapatır, yani bir sonraki parça sürgünün üstünde bekler. Sürgü tam geri çekilmeden yığın inemez.
- Strok kamla sabittir (65 mm). Hareket zaman ayarlı değil, ana mil açısına bağlıdır: aynı turda ikinci itme olamaz.
- Burç kulesi aynı ilkeyle çalışır, ayrı kamı vardır (`Kam_burc_itici`).

## Riskler

| risk | neden | modeldeki önlem | kalan açık |
|---|---|---|---|
| parça kulede kasılır | Ø40 x 20 parça kısa (boy/çap 0,5), eğilirse köşeden tutar | kule deliği Ø40,6 (parçadan 0,6 mm büyük); kasılma için parçanın eğilmesi gereken açı küçük kalır | gerçek çap toleransı ±0,1 mm'yi geçerse delik yeniden boyutlanır |
| iki parça birbirine takılır | çapaklı alın yüzü | sürgü üst yüzü Z 399,5, parça üstünden 0,5 mm aşağıda; sürgü ikinci parçanın yan yüzüne değmez | çapaksız parça şartı satın alma notudur |
| parça tam inmeden sürgü gelir | düşme süresi yetmez | sürgü 232° ile 90° arasında arkada, yani 218° = 1,21 s boş; 20 mm serbest düşme 0,064 s | kirli kulede sürtünme artar |
| burç yan yatar | Ø20 x 20 burç, boy/çap 1,0 | kule deliği Ø20,4 (burçtan 0,4 mm büyük) | - |
| burç kanalda düşmez | çapak ya da kir | delik Ø20,2, düşme yolu 28 mm; S3 zımbası takılan burcu yerine iter | gövdesi eğik takılan burçta zımbanın kuvveti yaylı değildir |
| burç ters doldurulur | r3'ten beri burcun bir ucu kılavuzludur | yok | **açık:** ters burç deliğe girmez, üstü Z 420'de kalır; S3 zımbası Z 415'e indiği için sıkışır. Kule ağzına yön kontrolü (örneğin Ø19,9 mastar halkası) ya da iki ucu kılavuzlu burç gerekir |
| burç hiç gelmez ya da eksik basılır | kule boş, burç takıldı | S5 probu: burç yoksa gösterge kalkmaz, 0,2 mm sapmada ibre sınır dışına çıkar | karar gözle verilir, hatalı parça ayrılmaz |
| kule boşalır | sekizinci parçadan sonra besleme biter | makine boş çevrim yapar, çarpışma olmaz | **doluluk algılama yok**; elektronik istenmediği için mekanik bayrak önerilir |
| sürgü sıkışır | parça ya da talaş yolu kapatır | ileri strok yayla yapılır, yani itme kuvveti yay kuvvetiyle sınırlıdır (100–130 N yay, kolun oranıyla) ve kam zorlanmaz | geri strokta kam zorlar; tek kola kesme pimi yok (pim gerilmesi sınırın altında, `GUNCEL_HESAP.md` 11). Ana sınırlayıcı ara mildedir, ana mil karşılığı 110 N·m |
| parça sürgüden önce fırlar | sürgü yavaşlarken parça sürtünmeyi yenip ileri kayar | alma noktasında `Magazin_yatagi` üzerinde sabit dayama var | dayamaya çarpma ve geri sekme hesaplanmadı |
| parça kulede geri kaçar | sürgü geri dönerken en alttaki parçayı sürükler | sürgü üst yüzü ile parça arasında 0,5 mm fark var, kule duvarı parçayı tutar | sürtünmeyle sürüklenme denenmedi |
| parça yuvaya eksik oturur | kavrayıcı merkez kaçıklığı ya da çapak | yuva ağzında 1 mm pah var (r3); S2'de pilot deliğe 0,02 mm boşlukla girer, yaylı halka parçayı yuvaya bastırır | parça tam oturmazsa makineyi durduran algılama yok |
| burç eğik girer | S3'te burç yalnız ön yerleştirilir | burcun ilk 5 mm'si Ø19,80 kılavuz ve 1 mm pahlı (parçada pah yok); zımba omzu burcu Z 415'e kadar iter, S4'te koç ucu bastırır | eğik burçta pres kuvveti artar; pres yayı 16,6 mm esner, sınıra kadar 28,8 mm yolu var |
| parça S6'da yuvada kalır | sıkı oturma, yağ filmi | kaldırıcı parçayı alttan iter, yayla değil kamla yükselir | kaldırma kuvveti hesaplanmadı |
| parça olukta durur | eğim 20°; tan 20° = 0,36 | çelik–çelik kuru sürtünme 0,15–0,20 kabul edilirse parça kayar | yağlı ya da çapaklı parçada denenmedi; oluk dolarsa durduran anahtar yok |

## Sayısal dayanak

- Sürgü 232° ile 90° arasında arkada bekler: 218°, 30 dev/dk'da 1,21 s. Parçanın 20 mm düşmesi 0,064 s sürer.
- Bütün satırlar analitik değerlendirmedir. Sıkışma, sürtünme ve sekme için dinamik benzetim ya da deney yapılmadı.
