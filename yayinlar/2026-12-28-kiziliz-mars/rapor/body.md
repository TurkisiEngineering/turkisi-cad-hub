# Şasi, ekipman erişimi ve haberleşme

## Yük yolu

2000 × 1400 mm ana tablanın alt ve üst kotları 650 ve 1100 mm. Üst ve alt düzlemdeki 100 × 58 × 4 mm kutu profiller yandaki yükleri taşır. 86 × 58 × 4 mm enine profiller iki yanı bağlar. Ön askılar, x = 760 mm dikmelerine oturur. Arka askı x = −850 mm enine kirişini ortadan yükler. Diferansiyel geçişinde x = ±100 mm ve z = 750–950 mm bölgesini şasi parçalarından arındırdık. Kızak yükleri dış yan ankrajlardan kirişlere geçer. Kolun ön konsolunda iki üçgen payanda ve merkezleme bileziği var. Kol arayüzünün merkezi (1160, −400, 800) mm, dış yarıçapı 90 mm.

## Askı ön hesabı

Üç çatalın pim ekseni Y doğrultusunda. Nominal Ø36 mm geçişi modelde 32 kenarlı çevrel çokgen temsil ediyor. Ø35 mm pim iki adet 16 mm kalınlığındaki kulaktan geçer. Montaj aralığı 64 mm. Üretim için yuvaları raybalanmış silindirik delik olarak tanımlamak gerekir.

820 kg, 3,71 m/s², merkezde kütle izdüşümü ve düşey askılar varsayımıyla statik ağırlık 3042 N. Ön bağlantı başına 3042 × 850 / (2 × 1610) = 803 N, arkaya 1436 N düşer. Arka pimin çift kesmedeki ortalama gerilmesi 1436 / (2 × π × 17,5²) = 0,75 MPa. Arka kulakların ortalama yatak basıncı 1436 / (2 × 16 × 35) = 1,28 MPa. Aynı kütleyle Dünya'da karşılıkları 1,98 ve 3,39 MPa. Bu değerler ivme, pim eğilmesi, ip açısı, eksantrik yük, kabin burulması veya bağlantıların yerel gerilmesini içermez. Askı bırakma darbesi altında fiziksel yük ölçümü ve cıvatalı birleşimlerin ayrıntılı hesabı gerekir.

## Erişim ve ısıl düzen

İki batarya modülü, yedekli uçuş bilgisayarları, dağıtım birimleri ve güç regülatörleri iki yanda yer alır. Güç ve veri kabloları z = 979 mm düzleminde ayrık hat çiftleri olarak gösterildi. Gerçek kablo demetlerinin bükülme yarıçapı, ekranlama ve kuvvetten kurtarma parçaları sonraki tasarımda boyutlandırılmalı.

Dört üst servis penceresinin her biri 416 × 422 mm. Yerde bakım için önce güç ve ısıl bağlantıları emniyete alın, direği çalışma alanından uzaklaştırın, flanşlı kapağı kaldırın. Demet köprüsünü iki dirsek fişinden ayırın. Modül kayışları ve ısı yayıcı pabuç söküldükten sonra kaset dikey çıkar. 388 × 368 mm tabanın yatay açıklığı merkezdeyken yanda 14 ve 27 mm. Ön kasetin 8 mm merkez kaçıklığı dar kenar payını 6 mm'ye indirir. Bu açıklık için eldivenli erişim ve servis aparatı deneyi gerekir. Üst kapaklar yerde sökülen bağlantılardır.

Arkadaki jeneratörün harici mekanik zarfı sekiz radyal kanat içerir. En alçak nokta z ≈ 581 mm. Gerçek ısı boruları, güç kaynağı iç yapısı ve ısıl emniyet mesafeleri bu ön modelin dışında. Karın altında hava aracı bırakılırken jeneratörün geçtiği bölge ayrıca ölçülmeli.

## Haberleşme ve kontrol

X bandı düzlemsel dizinin park yönü +Z. Azimut sınırı ±160°, yükseliş mafsalı zenit çevresinde ±21°. Bu sınırlı açıklıkla Dünya'ya doğrudan erişim yalnız uygun görüş pencerelerinde mümkün. Yörünge rölesi ana kanal. 188 mm UHF monopolu, yaklaşık 400 MHz için serbest uzay çeyrek dalga boyutu. Yer düzlemi, uyumlama ve gölgelenme ayrıca sınanmalı. Hesap bağlamı araştırma notları 21–26'da.

## Sayısal doğrulama

Bellekte 215 parça yerleşimi ve 86 farklı katı geometri üretildi. OpenCascade geçerlilik denetiminde 86 katının hacmi pozitif çıktı. İlk kesişim taramasında kablolar ve köşe çıtalarında bulunan hataları düzelttik. Son taramada park durumundaki gövde alt montajı içinde sınırlayıcı kutuları üç eksende 0,0001 mm'den fazla örtüşen çiftlere hacimsel kesişim uygulandı. 0,0001 mm³ üzerinde kesişim görülmedi. Bu tarama diğer alt sistemlerin hareketlerini veya gerçek üretim toleranslarını kapsamaz. Kutu modülleri ekipman hacimlerini gösterir, kütleleri bütçeden alınmalıdır.
