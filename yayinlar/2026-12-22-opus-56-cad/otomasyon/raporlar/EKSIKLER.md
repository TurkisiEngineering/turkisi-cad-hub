# EKSİK VE DOĞRULANAMAYAN ÖZELLİKLER

Bu liste bilerek ayrıntılıdır. Buradaki hiçbir madde "yapıldı" sayılmamalıdır.

## Tasarımda açık kalanlar

| no | konu | durum | etkisi |
|---|---|---|---|
| E1 | Burç geçmesi | r3'te burç POM-C, geçme en çok 1 371 N ister (`GUNCEL_HESAP.md` 8). Elastisite modülü ve sürtünme değeri tahmindir. | POM zamanla gevşer; kalıcı tutuş ve gerçek pres kuvveti deneyle doğrulanmalı. |
| E2 | Tek kol sıkışması | r3'te yedi kolun makara pimi Ø12 oldu; en elverişli açıda gerilme 211–293 MPa, sınır 300 (`GUNCEL_HESAP.md` 11). Kol başına kaçma elemanı yok, kaldırıcı ve platform kamında Hertz basıncı 1 237–1 384 MPa ile 1 200 sınırını aşar. | Sıkışmada kam yüzeyinde iz kalabilir; strok uçlarında kuvvet daha büyüktür. |
| E3 | Durdurma anahtarları | Magazin boşalınca, pres yayı esneyince, kesme pimi kırılınca ya da oluk dolunca makineyi durduran anahtar yok. | Makine boş ya da hatalı çevrim yapar. |
| E4 | Frenli motor | Yalnız satın alma notu; modelde fren yok. | Güç kesilince yaylar mili döndürebilir (en çok 17 N·m). |
| E5 | Muhafaza kalınlığı | 3, 4 ve 4,9 mm; şartname r3'te panel panel yazıldı. | Darbe dayanımı hesaplanmadı. |
| E6 | Yağlama, kablo, elektrik panosu | Modelde yok. | Ayrıntı tasarımı gerekir. |
| E7 | Cenevre kilidinin uçları | θ = 121–155° ve 325–359° arasında kilit yalnız tek yönde tutar; mandal tutmasaydı tabla 0,72°'ye kadar oynardı. Robot parçayı bu aralıkta (133–150°) bırakır. | r3'te mandal pimi konik yuvaya boşluksuz oturur ve yuva ağzı 1,05 mm yakalar; o andaki oynama en çok 0,44 mm. 1,08 N·m tutma torku hesaptır, denenmedi. |
| E8 | Makara yatakları | Kam makaraları doğrudan pim üstünde çizildi; iğne burç yok. | Makara ömrü hesabı iğne burç varsayar. |
| E9 | Kam değiştirme | Kamlar tek parça, milden eksenel çıkar. | Bir kam için ana mil sökülür. |
| E10 | S5 kontrolünün sonucu | Prob eksik, alçak ya da yüksek burcu göstergede ayırır (r3), ama hatalı parçayı ayıran ya da makineyi durduran bir düzen yok. | Kararı operatör gözle verir. |
| E11 | Başka parça ölçüleri | 40 ve 45 mm denendi; üç çarpışma r3'te giderildi (`PARAMETRE_TESTI.md`). Burç ölçüsü, parça yüksekliği ve ara çaplar denenmedi. | Başka ölçüye geçmeden önce tarama tekrarlanmalı. |
| E12 | Burcun yönü | Burcun yalnız bir ucu kılavuzludur. Magazine ters konursa bunu engelleyen bir şey yok. | Ters burç S3'te zımbayı sıkıştırır; tork sınırlayıcı kayar ama kol ve kam yüklenir (E2). |
| E13 | Çekme çubuğunun üst çatalı | Çubuk ekseni üst çatalın ortasından 0,4 mm kaçık; iki pim tam alt alta değil. | En büyük 3 070 N'da çatala 1,2 N·m ek eğilme gelir (analitik); çatal dayanımı ayrıca hesaplanmadı. |
| E14 | S5 prob yayı kısa (RV2-01) | Pres koruması açılır ve burç basılmadan kalırsa, S5'te prob 17 mm geri çekilmek zorunda. Yay 5 sarımdır ve en çok 14,4–16 mm sonra kapanır; 1–2,6 mm eksik. | Yalnız böyle bir arızadan sonraki turda kol ve burç zorlanır. Çözüm: kovanı en az 3 mm kısaltmak ya da yayı 3 sarıma indirmek. Modelde yapılmadı. |
| E15 | Çekme çubuğunun boy ayarı (RV2-03) | Gergi somununun altı M16, üstü M14. Boyu değiştirmesi için bir ucun sol dişli olması gerekir; modelde bu seçilmedi. Kontra somun kutudan 0,20, gergi somunundan 0,80 mm uzakta çizildi. | Çubuk ayarı bu hâliyle tanımsız. Strok sonu koç ucunun M12 dişi ve kontra somunuyla ayarlanır. |
| E16 | Malzeme kayıtları (RV2-02) | Ürün burcunun modeldeki malzemesi hâlâ bronz CuSn8, şartnamede POM-C. S2, S5 ve mandal yaylı takımlarının sekiz gövdesinde malzeme atanmamış. | Bu gövdelerin kütlesi yanlış okunur; makine kütlesine etkisi küçüktür. Hesaplar POM-C ile yapıldı. |

## Modelde gerçekte olduğu gibi çözülmeyenler

| no | konu | nasıl gösterildi |
|---|---|---|
| G1 | Cenevre pim–yarık teması | Tabla, Cenevre yasasını taşıyan eşdeğer eğriyle döner. Temas çözülmez; pim ile çark ayrıca çakışma taramasıyla denetlendi. |
| G2 | Dişli, kremayer ve kayış | Oranla bağlıdır; diş teması ve boşluk çözülmez. |
| G3 | Parçanın ve burcun el değiştirmesi | Her taşıyıcıda ayrı kopya; hangisinin göründüğü ana mil açısından hesaplanır. Kavrama sürtünmesi çözülmez. S3'te burcun düşmesi (θ = 185–199°) tek ara konumla gösterilir; sekme hesaplanmadı. |
| G4 | Oluktan kayma | Parça olukta tek ara konumda gösterilir (θ = 262–345°) ve 345°'de kaybolur. Kayma süresi ve sıçrama hesaplanmadı. |
| G5 | Yaylar | Şekil değiştirmez, çevrimdeki en sıkışık boyda sabit. Açıldığında görüntüde boşluk kalır. S2, S5 ve mandal yayları iki boyda çizildi. |
| G6 | Yaylı takımlar: S2 halkası, S5 probu, mandal pimi | Temas çözülmez. Serbest ve temas konumu iki örnektir; hangisinin göründüğü ana mil açısından hesaplanır. Temas konumu parçanın yüzeyinden, serbest konum platformdan gelir. |
| G7 | Kasnak dişleri | Sadeleştirilmiş trapez; gerçek HTD8M profili değil. Kayış yekpare, dişsizdir. |
| G8 | Motor ve redüktör | Zarf modeli, içi yok. Redüktörün çıkış mili ünitenin parçasıdır; redüktör içindeki kaması ve yatağı çizilmedi. |

## Doğrulanamayanlar

- Dinamik: titreşim, darbe, kayış esnemesi, kol esnekliği ve makara sıçraması hesaplanmadı. Sonlu elemanlar analizi yok.
- Motor gücü, tork, Hertz, kesme ve yay sonuçları **analitik hesaptır**; sürtünme ve verim değerleri tahmindir.
- Yayların yorulma ömrü hesaplanmadı, yalnız statik gerilme denetlendi.
- Rulman, kayış, yay, motor, disk yay ve sınırlayıcı değerleri tipik değerdir; katalogdan doğrulanmadı. Kesme piminin pirinç dayanımı da tahmindir.
- Tolerans zinciri, cıvata ön yükü, oluk kaynağı ve rulman geçmeleri hesaplanmadı. r5 ve r6'da eklenen vidaların ölçüsü standarttan seçildi, yük hesabı yapılmadı.
- 2° adımların arasındaki konumlar taranmadı.
- `workpiece_diameter` dışındaki parametreler değiştirilerek denenmedi. Pres kollarının sekiz konum değeri `hesap/kinematik.py` dosyasından gelir, ifadeyle bağlı değildir.
- STEP dosyası yalnız SolidCraft'ta yeniden açıldı; başka bir CAD programında denenmedi.
- Bakım erişimi modelde takım gövdesiyle denenmedi (`MONTAJ_BAKIM.md`).
- Canlı oynatma gerçek zamanlı değildir: bir çevrim gerçekte 2 s sürer, uygulamada altı çevrim 147 s sürdü. Görüntüdeki hız makinenin hızını göstermez.
- Prototip yok; sıkışma ve besleme güvenilirliği denenmedi.
