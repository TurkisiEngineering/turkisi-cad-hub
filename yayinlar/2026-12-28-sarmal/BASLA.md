# SARMAL B2 · Tek motorlu manken tezgâhı

**SARMAL.html** dosyasını tarayıcıda açın. Yerel çalışır. 27 kesit yerleşimini seçin, gerilim kaydırıcısıyla hesaplanan temasları izleyin. Dış yayınlar için internet gerekir. Ana rapor 07_Rapor/SARMAL.pdf, maliyet 07_Rapor/BOM.csv.

## Tasarım durumu

Tasarım incelemesi için üretilmiş bir sayısal pakettir. Cihaz yapılmadı. Enerjili tam düzenek ve insan deneyi için serbest bırakılmadı. Önce 09_Kontrol/D12.md, 07_Rapor/D03.md ve D16.md kayıtlarını okuyun. Bağımsız mekanik kurtarma, göğüs yükü, burulma, sıkışma, güç kesme ve düşük hız torku ölçülmeden insan kullanımına geçilemez. Bu klasörde motoru çalıştıran yazılım yoktur.

## SolidCraft

- **02_CAD/SARMAL_B.sc** B2 ana montajıdır. 230 nominal katı, 24 yerel körük hücresi ve 10 STEP tabanlı bileşen grubu vardır. Ana dosyada tambur ve kızak için iki mafsal, bir hareket bağı ve “Sar - Tut - Birak” çalışması bulunur. Kapak için lid, tel için line grubunu ve F03_wall gövdesini gizleyerek mekanizmayı inceleyin. Hareket sırasında çizili hat ve kollar açık konumda kalır. 0, 50 ve 120. adımlar sırasıyla açık, çekili ve geri dönmüş duruşları verir.
- **02_CAD/Koruk.sc** iki kolun bağımsız parametrik modelidir. Adim 36 mm, Dip 33 mm, Tepe 43 mm, Et 1,3 mm radyal, Omuz 275 mm yarım açıklık, Kok 10 mm başlangıç. XY kesiti Y yönündeki eksen etrafında döner. Her çizim sıfır serbestlikte. Adim = 37 mm denemesiyle her kol 12 mm uzadı, ardından 36 mm’ye döndü. Bu değişiklik iç diskleri ve aktarmayı kendiliğinden taşımaz. Eşleşen parçaları model.py ve drive.py ile yeniden üretin. STEP tabanlı parçaların ayrıntılı parametre kaynağı Python’dur.
- **02_CAD/Manken.sc** montaja 8 katı ekler. Yarı saydam kılıflar, elips, tabla ve ayaklar. Tezgah.sc sadece bu yardımcı elemanlardır. En, Derinlik, Kacis, Mesafe ve DisR değiştirilir. Elips çiziminde En ≥ Derinlik seçin. Daha derin kesitler için eksenleri değiştirin. Varsayılan 330 × 300, x = 40 mm, y = 185 mm. Destek ve temas geometriktir. Tezgâh uyumluluğu, sürtünme ve yük ölçülmedi.
- **C_Birakma.sc / C_Acik.sc** bağımsız tel ucu numunesinin iki duruşudur. B2 içinde veya bütçesinde yoktur. Boyutlar ve eksikler D16’da.
- **03_STEP** çok parçalı ana montajı, alt montajları, seçilmiş parçaları ve tezgâhları içerir. Çakışma kontrolünde tek başına SARMAL_B.step kullanıldı. **05_Cizim** altında kritik imalat detayları ve DXF bulunur. Tüm parçalar için onaylı üretim resimleri yoktur.
- **06_Studio** görüntüler ve Blender kaynakları. Patlatilmis, IcYapi ve Montaj ilk B1 geometrisini resmeder. B2 geometrisi için Kesit.png, SolidCraft.png ve CAD esas alınır. Renderda dış kılıf ve marka gösterilir. Sarilma.mp4 ideal yarı statik konumları gösterir. Film süresi ve serbest açılma temsilidir.

## Kayıtlar

30 araştırma notu ve kaynak dizini 01_Arastirma içindedir. 16 tasarım ve inceleme görevinin çıktıları çalışma klasörlerine dağılmıştır. D01 temas hesabı, D02 kartuş, D03 hata analizi, D04 hareket, D05 detaylar, D06 stüdyo, D07 mekanik, D08 maliyet, D09 esneklik, D10 STEP denetimi, D11 burulma, D12 kaçış, D13 mantık, D14 tabla, D15 bağımsız çözüm denetimi, D16 ayrı kartuş.

B1_D10 eski sürümü gösterir. B2_delta, B1'in yedi çakışmasını etkileyen değişikliklerle ilgili 154 aday çifti kapsar. B2_sweep 18 kızak konumunda katı cisim adaylarını denetler. Deforme olan hat dahil değildir. Mesafe.csv içindeki 260 × 300 ve +40 mm satırını ve aynasını çalışma noktası kabul etmeyin. D15 raporuna bakın. B2 donanım revizyonu ile 35 ve 90 mm sayısal destek karşılaştırmasını karıştırmayın. B2'nin sabit göğüs pedi 35 mm’dedir.

## Yeniden oluşturma

Özgün teslimi saklayın. Kaynakları çalıştırmak aynı adlarla dosya üretir. Bir kopyada proje kökünde Python 3.12, SolidCraft CLI, Blender 5.3 ve Windows Arial yazı tipleri kullanın. Taşınabilir arşive Python ortamı dahil edilmez. Gerekli paketler requirements.txt içinde. Studio ve çizim kodlarında yerel ortam bilgilerini kontrol edin.

1. solidcraft-cli run 08_Kod/koruk.json --save 02_CAD/Koruk.sc --out 03_STEP/Koruk.step
2. python 08_Kod/model.py
3. python 08_Kod/sc_build.py
4. solidcraft-cli run 08_Kod/tezgah.json --in 02_CAD/SARMAL_B.sc --save 02_CAD/Manken.sc --out 03_STEP/Manken.step
5. python 08_Kod/verify.py ile açık konumu yeniden ölçün. python 08_Kod/check_b2.py ile değişen parçalar ve kızak taramasını sınayın.
6. python 08_Kod/contact.py ile sayısal veriyi, contact_plot.py ile grafiği ve hug.py ile temas filmini üretin. explode.py, mesh altındaki gerçek parça ağlarını kullanır. B2’de yeniden çalıştırıldığında güncel geometriler görünür.
7. python 08_Kod/report.py ve python 08_Kod/portal.py raporu ve dizini oluşturur. Tüm teslim dosyalarının mevcut olması gerekir.

Proje ve hesap dosyaları milimetre, newton, radyan veya işaretli yerlerde derece kullanır. Kurulu motor, kavrama, tork ayırıcı ve bağlantı ölçülerinin üretici onayı yoktur. Malzeme atanmamış SolidCraft varsayılan kütle toplamını gerçek kütle saymayın.
