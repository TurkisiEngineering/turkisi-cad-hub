# D09 · AÇI hareketli algılayıcı direği

## Mekanik düzen

Kolonun tabanı ön sol güverteye oturur. Menteşe merkezinin yüksekliği, katlandığında optik başlık ile servis kapakları arasında boşluk bırakmak için 1.230 mm seçildi. Direk borusu karbon kompozit, uç bağlantıları titanyum ve alüminyum adayıdır. Dış çapı 70 mm, iç çapı 63 mm olan borudaki birincil kablo kanalı ve kelepçeli dış yedek hat ayrı güzergâhlardadır. Çift taraflı alt yatak, içi boş mil ve kama kilidi, motor üzerindeki sürekli tutma yükünü azaltmayı amaçlar. Rulman iç elemanları, dişli profilleri, hareketli kablo kıvrımları ve kilidin iç hareketi ayrıntılandırılmamıştır.

| Grup | Sabit üst grup | Açık durum eksen noktası, mm | Hareket |
|---|---|---|---|
| MAST | BODY | (650, 330, 1230) | +Y etrafında −90° park, 0° açık |
| PAN | MAST | (650, 330, 1980) | Yerel +Z etrafında ±175° |
| TILT | PAN | (650, 330, 2180) | Yerel +Y etrafında −40° yukarıdan +65° aşağıya |

Menteşeden eğim eksenine 950 mm vardır. Başlıkta alıcı ile eş eksenli lidar, iki spektral kamera ve 340 mm tabanlı stereo çift bulunur. Nötr pozda ışın (756, 330, 2180) mm noktasından +X yönünde çıkar. Azimut ve eğim sıfırda kilitlenmeden katlanmaya izin verilmez. İniş sistemi uzaklaştıktan ve araç durduktan sonra park kilidi serbest kalır. Katlama tahriki direği dik konuma getirir. İki bağımsız konum bilgisi ve kilit sensörü uyuşursa tarama başlar. Tutarsızlıkta hareket kesilir. Kablo birikimini önlemek için azimut yazılımla sınırlandırılır. Tam çevre için arka 10° sektörde aracın yön değiştirmesi gerekir.

## Geometrik denetim

100 katı bileşen, 58 geometrik tanım ve üç mafsal üretildi. OpenCascade ile katı geçerliliği kontrol edildi. Başlık parkta X = −372…−232 mm, Y = 75…585 mm, Z = 1152…1343 mm aralığında kalır. Gövde üzerindeki servis kapağı tutucularının üst sınırı 1.111 mm olduğundan düşey fark en az 41 mm’dir. Katlanma −90° ile 0° arasında 15° adımlı yedi pozda incelendi. Azimut ve eğim sıfırken direk içindeki ve şasiyle arasındaki sınırlayıcı kutuları örtüşen adaylara toplam 250 ortak hacim işlemi uygulandı. 0,001 mm³ üzerinde katı çakışması görülmedi. Bu kontrol diğer sistemleri, sürekli hareketi, toleransları, kablo bükülmesini veya titreşimi kapsamaz.

## Derinlik ve tarama hesabı

[Stereo araştırması](../arastirma/18.md) ve [lidar araştırması](../arastirma/19.md) doğrultusunda paralel optik eksenler için merkez açısal adımı 310 µrad/piksel ve eşleme belirsizliği 0,5 piksel varsayıldı. Doğrultulmuş stereo görüntüde uzaklık belirsizliği σZ ≈ Z² × 0,000310 × 0,5 / 0,340 olur. Lidar örnek aralığı, ışına dik yüzey için Z tan(Δθ) bağıntısıyla hesaplanır.

| Menzil | Stereo σZ | Lidar 0,2° | Lidar 0,08° |
|---|---|---|---|
| 5 m | 11,4 mm | 17,5 mm | 7,0 mm |
| 10 m | 45,6 mm | 34,9 mm | 14,0 mm |
| 20 m | 182,4 mm | 69,8 mm | 27,9 mm |

20 m uzakta 100 mm genişliğindeki bir engel ince taramada yaklaşık 3,6 örnek aralığı kaplar. Açısal örnekleme tek başına menzil doğruluğunu veya engel tespitini kanıtlamaz. Başlık kaba yönelmeyi, iç tarayıcı ince süpürmeyi üstlenir. 60° × 20° pencereyi 0,2° adımla, uç noktalar dahil taramak 301 × 101 = 30.401 ölçüm gerektirir. Saniyede 20.000 geçerli dönüş hedefiyle salt toplama süresi en az 1,52 saniyedir. Aynı pencereyi 0,08° ile taramak 9,43 saniyeye çıkar. Bu nedenle ayrıntılı tarama şüpheli hücrelerle sınırlanır. Bekleme, ayna dönüşü ve eksik veriler süreyi artırır.

Senkron enkoder ve atalet verileriyle ölçümler araç çerçevesine taşınır. Tozdan erken dönüş, düşük doku veya çelişen derinlik durumunda hücre bilinmeyen sayılır ve koridor yeniden taranır. Optik pencere kirlenmesini havadaki tozdan ayırmak için düşük basınçlı CO₂ odasında açık ve koyu hedefler, farklı geliş açıları ve ayrı kirlenme seviyeleri gerekir. Soğukta açılma torku, kilit tekrar edilebilirliği, odak kayması, kör alan, yanlış alarm ve engel kaçırma oranları fiziksel deney bekler.
