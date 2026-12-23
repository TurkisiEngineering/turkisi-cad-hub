"""Modelin revizyon geçmişi. Şartname ve model günlüğü buradan okunur."""
GECMIS=[
 (1,"2026-12-23","İlk tam montaj.",[]),
 (2,"2026-12-23","r1 iki denetimde kaldı: STEP dosyası ikinci bir CAD çekirdeğinde (OCCT) geri okununca gövde hataları çıktı, bağımsız doğrulamada D62 bir girişim buldu. İkisi de düzeltildi. Ana ölçüler değişmedi; hareket yasalarından yalnız kıskaç makarasının halka kam rampasının sonundaki yolu 0,1 mm'den az düzeldi.",[
  "`IK_ayar_radyal` (5 adet): pimin başı gövdesinden 4,4 mm ayrıktı, gövde 5 mm uzatıldı",
  "`MT_kiskac_kaldirma_civatasi` (7 adet): cıvatanın başı gövdesinden 0,15 mm ayrıktı, gövde 1,1 mm uzatıldı",
  "`TT_ray_ayagi` (3 adet): kam rayının altında 2 mm boşluk vardı, ayaklar raya kadar uzatıldı",
  "`BS_pim_kopru`: bacaklar yan yüze tam teğetti, köprü her yanda 1 mm genişletildi",
  "`SR_CubukA/B_alt_goz`, `_rot_basi`, `SR_KanatA/B_pim`, külbütör uç pimleri: küreler deliğin kendi ekseni etrafında döndürülerek yeniden çizildi (Ø21,2 ve Ø21 değişmedi)",
  "`MT_manifold`: Ø8 delikler 8 mm yarığa tam teğetti, Ø7 yapıldı",
  "D62: `MT_segman_parcasi` kalkarken köşesi θ = 261-265° arasında ayrılan kıskaç makarasına 0,054 mm giriyordu. Çıkış kenarına 2,5 x 1 mm pah verildi",
  "`MT_halka_rampa`: rampanın sonunda kıskaç makarasının dış kenarı kama 0,044 mm giriyordu (doğrulayıcı ortalama 0,018 mm ölçtü). Makaranın yolu artık bütün genişliğine göre hesaplanıyor; rampa, yüksek yüz ve segman makaradan 0,03 mm aşağıda",
  "`DI/DI1_hortum`: hortumun ucu hava girişine 0,005 mm gömülü; hortum oraya takılı olduğu için izin listesine yazıldı",
  "D62 daha sıkı ölçülüyor: kesin ölçüme gönderme eşiği 0,03 mm'den 0,01 mm'ye indi, hareketli çiftler üç açıda ölçülüyor. D14 ve D58 satırlarının ölçüm tarifi netleştirildi",
  "`cakisma.py` her çiftin en kötü anını artık en derin yere göre seçiyor; hacme göre seçmek yukarıdaki köşeyi kaçırmıştı",
  "`temas_agi.py` artık gövde içi kopukluğu ve bileşen desteğini de arıyor; `step_oku.py` eklendi",
  "`IK_makara_plaka`: radyal ayar cıvatalarının yuvaları uzayan gövdeyle yeniden açıldı, hacmi 620 mm³ azaldı"]),
 (3,"2026-12-24","r2'nin bağımsız ölçümünde 69 satırın hepsi geçti, ama bağımsız tasarım incelemesi modeli geri çevirdi: beş izleyicinin makarasını kamda tutan bir yay yoktu, dip son işlem yayı da üretim hızında yetmiyordu. Hareket denetimi bunu göstermez, çünkü modelde teması kam bağlantısı sağlar. Bu revizyonda her yaylı izleyici hesaplandı; eksik yaylar eklendi, zayıflar büyütüldü. Hareket yasaları ve kamlar değişmedi. (r2'nin ölçüm ve inceleme kayıtları `gecmis/r2` klasöründedir. İnceleyici ölçümle aynı anda çalıştırıldığı için sıra kuralı bozulmuştu; bu yüzden ikisi WORKFLOW.json'a yazılmadı. r3'ün hareketi, mafsalları ve yayları ölçüldü; bağımsız ölçüm, bağımsız inceleme ve tam çevrim çakışma taraması r3'te yinelenmedi.)",[
  "Sarma kanatları: külbütörlere çekme çubuğu, yay konsolu ve uzun yay eklendi (`SR_CekmeA/B`, `SR_YayKanatA/B_*`, `SR_A/B_aski1`). Düzen INST 98.1 çizimi 503-716'daki yay çubuğu, uzun yay, pul ve somundan (parça 9, 31, 38, 58); ölçüler hesaptan",
  "Kağıt pabucu kızağı: kızağın içine üç yay, sabit bloklar ve kilit plakaları (`SR_YayKizak*`, `SR_yay_blogu1-3`, `SR_yay_kilidi1-2`)",
  "Sarma istasyonunun açma pimi: pimin çevresine yay ve bilezik (`SR_YayPim_*`, `SR_pim_yay_bilezigi`); kılavuz 15 mm kısaldı",
  "Besleme istasyonunun açma pimi: iki kılavuz direğine yay ve somun (`BS_YayPim*`, `BS_pim_yay_somunu1-2`); direk aralığı 58'den 64 mm'ye çıktı",
  "Dip son işlem yayları: tel Ø5'ten Ø7'ye çıktı, belgelenen dış ölçü (Ø38,1 x 175,5) aynı kaldı",
  "Tampon-yağlama: yay kartuşu içindeki yayla birlikte yeniden çizildi (`AI_YG_kartus*`, `AI_YG_Yay_*`); önceki kartuşa yeterli yay sığmıyordu",
  "Dikiş kıskacı yayı tel Ø4,2'den Ø5'e, kıskaç segmanı yayı Ø3,2'den Ø3,6'ya çıktı",
  "Redüktör: çıkış göbeği ve dişlisi ana mile bağlandı, giriş milinin alt yatağı çizildi (`TH_red_cikis_gobegi`). Redüktör satın alınan kapalı birim sayıldı",
  "`SR_pim_pabucu`, `BS_pim_pabuc`: üst yüzleri 0,01 mm aşağı alındı. Tutucu makarası durakta bu yüzlere en çok 0,0026 mm giriyordu; eşiğin altında kaldığı için D62'ye sayılmamıştı",
  "Sarma çubukları: alt göz kardan mafsal oldu (`SR_KureA/B`, `SR_CubukA/B_kardan_pimi1-2`). İki ucu da küreselken çubuk kendi ekseninde serbestti ve her çevrimde 0,06-0,09° dönüyordu; 35 çevrim sonunda rot başı kanat pimine değiyordu",
  "Yeni `kuvvet.py`: bütün yaylı izleyicilerin kütlesini ve ivmesini modelin kendisinden alıp yayları denetler. Şartnameye D64-D66 ve Ek C eklendi",
  "`kaynak/ek-kaynaklar.csv`: kaynak listesinde eksik kalan `PMC-1002/Yerlesim.dxf` özeti. İş akışı `girdi/` klasörünü iş boyunca kilitlediği için ayrı dosyada durur"])]
REV=GECMIS[-1][0]; AD=f"pmc-1002-r{REV}"
