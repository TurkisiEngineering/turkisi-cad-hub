# MİHENK 30 · Isıl tasarım ve enerji

**Rev C.** Kalıp tarafı arkasındaki tek EC santrifüj fan, ortak hava dağıtıcısı üzerinden üç klapeyi besler. [Tek fan hesabı](TekFan.md) güncel donanımı tanımlar. Aşağıdaki 40 m³/h, 8 W/fan ve CSV içindeki fan kapasiteleri önceki üç fanlı çözümün kıyas verileridir. Kovanın ideal ısı yükleri geçerlidir. Elektrik tablosu eski fanları içerir. 220 Nm için iki 8 W fan yerine örnek 72 W eklenince kurutucu hariç yaklaşık 2,87 kW, 0,41 kWh/kg elde edilir. Gerçek fan noktası, üç servo ve tesis havasına ait enerjiyi ölçün.

F26–34 yerine motan LUXOR CA S 60, 60 L doğrudan bağlı silo öngörülüyor. [Katalogda](https://www.motan.com/fileadmin/data/products/pdf/drying/luxor-ca-s/tr_LUXOR-CA-S.pdf#page=11) 5–7 bar yağsız ve susuz hava, 10–25 m³/h ve 230 V verilmiştir. Bu basınçlı hava sistemini 82 °C, 3 saat kurutma için gerçek reçinenin çıkış nemi ve hava çiy noktasıyla niteleyin. Kurutucu ayarı, besleme ağzında ölçülecek granül sıcaklığından farklı olabilir. 60 °C yerine 82 °C granül girişinde ürün ısı talebi 7/3600 × 2100 × 22 ≈ 90 W azalır. Aynı tork ve dağılım varsayımıyla Z2/Z3 soğutma yüklerine yaklaşık 43/18 W eklenir. Kovanın ısı atım şartları korunmuştur.

**Karar** — İlk prototipte Z1 tek PID çıkışını X yönünde %66 / %22 / %12 oranında üç ayrı SSR’ye dağıtın. Z2 ve Z3’te kendi içinde eşit pay kullanın. Üç bağımsız kovan kontrolü korunur. Z2 ve Z3 soğutma sisteminin gerçek ısı atımını sırasıyla en az 500 ve 750 W düzeyinde doğrulamadan 220 Nm sürekli çalışmayı onaylamayın. Fan, siper ve kovan birlikteliği denenmeli. 220 Nm bir boyutlandırma varsayımıdır. Reçine ve kalıp bu torku gerektiriyor şeklinde yorumlanamaz.

## Sayısal model

[isil.py](isil.py) NumPy ile çalışır, [senaryo özeti](Isil_senaryo.csv) ve [hücre sonuçları](Isil_profil.csv) üretir. Sıcaklıklar kovan metalinin kesit ortalamasını temsil eder. Eriyik sıcaklığı çıkışta **195 °C kabul edilmiştir**. Gerçek eriyik sıcaklığını kalıba yakın J probu ile ölçün. [121-67W175 föyü](https://sufa-tj.com/upload/portal/20240902/e3d1a0497c7236c028b2b22eb8d642d7.pdf) 177–204 °C eriyik aralığını verir. Bu aralığı kovan metali için doğrudan trip eşiği olarak kullanmayın.

1. X = −40…870 mm boyunca Δx = 5 mm sonlu hacimler. Ø70/30 mm kesit, X ≥ 850 mm için Ø130/30 flanş. [1.8550 föyündeki](https://doerrenberg.com/fileadmin/special_steel/files/pdf_en_products_neues_Design/1.8550_en.pdf) 33,7 W/(m K) ve 12,7 µm/(m K) sabit kabul edildi. Hücre denkliği ΣGᵢⱼ(Tᵢ−Tⱼ) + hAᵢ(Tᵢ−25) + Wᵢ(Tᵢ−25) = Pᵢ + Qᵢ. Komşu yarı hücre iletim dirençleri seri, sol uç adyabatik, sağ uç 195 °C kafa düğümüne 2 W/K eşdeğer bağlıdır. Kafa ve kalıp 0,045 ve 0,020 m² eşdeğer açık yüzeyle ayrı 600 ve 300 W kontrol altındadır. Pasif kayıp için 13 W/(m² K) eşdeğer taşınım ve radyasyon kabul edildi.
2. X = −40…80 boğaz su giriş sıcaklığı 25 °C, debi 1,5 L/dk, ısıl kapasite debisi 104,5 W/K. Varsayılan toplam UA = 10 W/K. Yaklaşık ortalama su sıcaklığı düzeltmesiyle ΣWᵢ = UA/(1+UA/209). Z1’den boğaza iletim önemli bir ısı köprüsü oluşturur. Orta senaryoda boğazdan 201 W çıkar, X30 metal 42,9 °C, su çıkışı 26,9 °C olur. UA = 4 W/K durumunda metal 62,9 °C’ye yükselir. Yalnız debi izlemek yetersizdir. Besleme penceresinin sıcak kenarında da sıcaklık haritası çıkarın.
3. Z1/2/3 başlangıçları 80/330/580 mm. Her zonda +40/125/210 mm merkezli 30 mm boyda 300 W bantlar. +82 mm üst kontrol ve arka bağımsız K probu aynı eksenel istasyonda. Sabit durum çözücüsü, ideal PID dengesi için X162/412/662’de 175/180/190 °C koşulunu doğrusal enterpolasyonla uygular. Isıtma bant alanında, soğutma tüm zon boyunca yayılıdır. Her iki yönde güç talebi hesaplanır, sonra donanımla kıyaslanır. Doyum sonrası oluşacak gerçek sıcaklık ve ısınma süresi bu modelin kapsamı dışındadır.
4. Granül 60 °C, görünür özgül ısı 2,1 kJ/(kg K), ek erime entalpisi 30 kJ/kg varsayımıyla 7 kg/h için ürüne 610 W gerekir. Mil gücü 2πnT/60, n = 75,9 dev/dk. Mil gücünün tamamının basınç kaybı dahil sistem içinde ısıya dönüştüğü varsayılır. Z1/2/3 için bu kaynağın %10/40/50, ürün entalpisinin %32/48/20 dağıldığı kabul edilir. İkisinin farkı Qᵢ olarak girer. Bu paylar, gerçek malzeme entalpisi ve kayıp katsayıları kalibre edilmemiştir. Gerçek erime modeli, boğaz deliği, çevresel sıcaklık farkları, vida üzerinden iletim ve temas dirençleri ayrıca incelenmelidir.

## İdeal denge sonuçları

| Senaryo | Z1 W | Z2 W | Z3 W | En sıcak metal °C | Elektrik kW | Özgül kWh/kg |
|---|---:|---:|---:|---:|---:|---:|
| 120 Nm, eşit bantlar | +428 | −45 | −206 | 225,7 | 1,91 | 0,273 |
| 80 Nm, oranlı | +431 | +163 | −70 | 191,2 | 1,67 | 0,238 |
| 120 Nm, oranlı | +401 | +29 | −227 | 190,0 | 1,91 | 0,272 |
| 220 Nm, oranlı | +325 | −303 | −620 | 190,4 | 2,81 | 0,402 |

Pozitif değer ısıtma, negatif değer ısı atma talebidir. Orta senaryoyu 2,5 mm ağla tekrarlamak Z1 gücünü 0,13 W, uzamayı 0,00015 mm'den az değiştirir. Hesapta toplam enerji artığı 10⁻⁶ W altındadır. Bunlar denklemlerin sayısal tutarlılığını kontrol eder. Fiziksel hata payını göstermez.

**Z1** — Eşit paylaşımda X162’de hedef tutarken X290’da yaklaşık 225 °C görülür. %66/22/12 ile 120 Nm’de bantlar 265/88/48 W gerektirir. X205’te 182 ve X290’da 175 °C öngörülür. İlk bant sınırı toplam gücü 300/0,66 = 454,5 W’a çeker. 20 W/(m² K) kayıp halinde 455 W istenir, güç rezervi kalmaz. Satın alınan gerçek direnç ve besleme gerilimiyle sınırı yeniden hesaplayın. İlk ısıtmada doyum önleyin, Z1 her bandını akımdan izleyin ve bir bandın arızasında izni kesin. İki probun aynı X’te bulunması X205–290’daki sıcak noktayı kaçırabilir. Bu aralığa ek bağımsız limit algılaması ve yeterlilik testinde gezici ölçüm önerilir.

**Soğutma** — [R14](../01_Arastirma/R14.md) fanı için tarama sınırı min(ρcpQΔT, hₑₖAΔTmetal). 40 m³/h gerçek hava, 30 K artış, 1,2 kg/m³, 1005 J/(kg K) ile ilk terim 402 W, düz yüzey için varsayılan 25 W/(m² K) ile Z3 ikinci terim 225 W'tır. 120 Nm'de dahi rezerv yoktur. 220 Nm için kanatlı yüzey, bölmeli siper ve basınç kaybına göre seçilen üfleyici gereklidir. Z2/Z3’te 500/750 W için 30 K artışla yaklaşık 50/75 m³/h **çalışma debisi** ve yeterli yüzey iletkenliği gerekir. 64 m³/h serbest debili tek Z3 fanı bu şartı karşılamaz. Isı atımı teklif ve prototipte hava entalpisi veya kalorimetriyle doğrulanmalı. CSV’deki sartname satırı bu kapasite sağlanırsa teorik dengeyi gösterir. guc_yeterli yalnız doğrudan güç karşılaştırmasıdır.

**Elektrik** — Mil / (0,94 × 0,877 × 0,96) + aktif rezistanslar + çalışan fan başına 8 W + 100 W yardımcı kabulü. Gerçek kısmi yük verimleri, büyütülen fanın farkı, harici kurutucu, soğutma tesisi ve çekici ayrıca ölçülür. Kurulu ısıtma 3,6 kW. İlk ısıtma ve bekleme tüketimi sürekli çalışma hesabı dışındadır.

## Genleşme ve devreye alma

−40 mm referansından αΣ(T−20)Δx ile serbest uzama 1,65 mm. Tüm 910 mm'nin 200 °C’ye gelmesi halinde 2,08 mm olur. Kızakta +X yönünde en az 3 mm net hareketi tolerans, başlık ve kablo paylarıyla doğrulayın. Tek sabit dayama boğazda kalmalıdır. Vida tepesi 29,920±0,005 ve kovan 30,000…30,010 mm ise soğuk radyal aralık 37,5–47,5 µm'dir. Vida kovandan 40 K sıcaksa yaklaşık 7,6 µm daralır. Salgı, eğilme, termal gradyan ve yatak kaçıklığı bu hesaptan ayrıdır.

[R30](../01_Arastirma/R30.md) bekleme koşullarını beş kontrol çevrimi için birlikte uygulayın. Sıcaklık limiti, su ve hava kaybı, SSR kapalı komutta iletim, prob arızası ve tahrik kilitlerini ayrı ayrı deneyin. 7 kg/h’ye kademeli yaklaşırken elektrik gücü, tork, zon görevleri, X120/162/205/290 sıcaklıkları, eriyik sıcaklığı, debi ve hava-su sıcaklık farkları eşzamanlı kaydedilmelidir. Sınır aşımı veya doymuş kontrol kalıcı olduğunda deneyi durdurun. Yük dağılımı ve ısı kayıplarını bu verilerle güncellemeden sürekli çalışmayı serbest bırakmayın.
