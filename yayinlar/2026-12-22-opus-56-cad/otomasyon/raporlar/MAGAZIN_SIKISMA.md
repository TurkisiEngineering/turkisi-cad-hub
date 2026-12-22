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
| kule boşalır | sekizinci parçadan sonra besleme biter | makine boş çevrim yapar, çarpışma olmaz | **doluluk algılama yok**; elektronik istenmediği için mekanik bayrak önerilir |
| sürgü sıkışınca kam zorlanır | sınırlayıcı bütün mil içindir | ana milde 110 N·m sınırlayıcı | tek kola kesme pimi yok (K9, açık) |
