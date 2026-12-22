# MODEL_LOG · opus56-mechanical-automation

- Program: SolidCraft 0.59.0, açık uygulama penceresi, MCP GUI köprüsü. Bütün modelleme komutları açık belgeye gönderildi.
- Dosya: `opus56-mechanical-automation-r1.sc`
- Kurulum betikleri: `kurulum/a00…a73`. Her betik bir küçük aşamadır; komutlar partiler halinde canlı pencerede çalışır.

## r1 · kurulum sırası

| aşama | betik | yapılan | ölçülerek görülen |
|---|---|---|---|
| 1 | a00, a01 | 55 ana parametre, taban, dikmeler, üst tabla | zarf X -300..330, Y -290..290 |
| 2 | a02–a07 | altı yarıklı dış Cenevre, dik mil, tabla, yuvalar, kilit yayı | merkez mesafesi 100,00 mm |
| 3 | a08–a15 | ana mil, dokuz kam (matematiksel profil), yataklar, düz ve helis dişliler | kam profilleri `hesap/kamlar.py` ile aynı ifade |
| 4 | a16–a29 | robot: kolon, kremayer-pinyon, kaldırma, iki çeneli kavrayıcı; ilk eklem denemeleri | dönüş 90°, kaldırma 50 mm |
| 5 | a30–a39 | toggle pres: iki kol, koç, kılavuz, çekme çubuğu, alt kiriş ve örs | koç stroku 35 mm |
| 6 | a40–a44 | üst platform, burç besleme, parça magazini, tahliye ve oluk | statik çakışma taraması |
| 7 | a45–a48 | hesap bulguları K1, K2, K3, K7, K8: HTD8M kayış, Ø20 mil, tork sınırlayıcı, yaylı çekme çubuğu, uzun göbekler | `raporlar/YAPILAN_DEGISIKLIKLER.md` |
| 8 | a49–a51 | bilyalı mandal, muhafaza, iş parçaları ve taşıyıcı kopyaları | |
| 9 | a52–a55 | bütün eklemler, `Tum_makine` hareket çalışması; iki kamda takipçi yönü düzeltildi | tek sürücü `J_ana` |
| 10 | a56, a57 | hareketli çakışmaların düzeltilmesi: muhafaza dikmesi, arka panel, kaldırıcı çatalı, bıçak, burç kulesi | dinamik tarama |
| 11 | a58, a59 | malzeme ataması | bütün gövdelerde malzeme var |
| 12 | a60–a63 | dokuz kam kapama yayı, tablaları, pimleri ve platform yay köprüsü | 511 kapalı gövde |
| 13 | a65 | parça kulesi vidaları: delik konumu iş parçası çapına bağlıydı, vidalar sabitti; delikler robot eksenine bağlandı (a73) | Ø45 denemesinde 8 çakışma 0'a indi |
| 14 | a67, a68 | parça numarası, malzeme sınıfı, satın alma bilgisi, patlatılmış görünüm | parça listesi 315 satır |
| 15 | a71 | mandal bilyası geri çekilmiş konuma alındı, yayı kısaltıldı | tabla dönerken 15,5 mm³ kayıt 0'a indi |
| 16 | a73 | kule vidası deliklerinin X konumu `robot_x` ifadesine bağlandı | 511 gövde önceki dosyayla aynı; Ø40 ve Ø45'te tam tarama temiz |

## Karşılaşılan sorunlar ve çözümler

| sorun | neden | çözüm |
|---|---|---|
| Kayış kasnağı diş diş kesilince komut zaman aşımına düştü | 36 ve 72 ayrı kesim | tek eskiz profiliyle kuruldu |
| Magazin ve tahliye itme çubukları 180° ters fazda gitti | takipçi kamın öteki yanına oturdu | `joint.cam` içinde `flip` |
| Kam çözücüsü bazı tam derecelerde temas noktasını kaybetti | profil parçalarının ek yeri tam dereceye denk geliyor | bütün olaylara ortak 0,137° faz |
| Kavrama yayı çekirdek tarafından reddedildi | teller teğet | 10,5 sarım yerine 9,5 |
| Platform kolunun burç yeri kuyrukla doldu | birleştirme deliği kapattı | delik yeniden açıldı, tam taramada 0 çakışma |
| Uzak açıya tek komutla gidince sahte çakışmalar | `joint.drive` büyük sıçramada yanlış çözüme oturuyor (0°'dan 1020°'ye) | en çok 24° adımla yürünür; bu yolla 55 konum temiz ve kuramla uyumlu |
| Mandal bilyası dönen tablayla 15,5 mm³ örtüştü | bilya dışarıda sabit çizilmişti | geri çekilmiş konumda çizildi |

## Bilinen sınırlar

- Uygulamanın aynı anda en çok 16 bağlantısı var ve bilgisayardaki başka oturumlar da kullanıyor. Bu yüzden aynı MCP sunucusu tek bağlantı tutan küçük bir köprü betiğiyle (`araclar/kopru.py`) kullanıldı.
- Çakışma, kinematik ve zarf ölçümleri kaydedilmiş dosyanın kopyasında, salt okunur olarak `solidcraft-cli` ile yapıldı. Bu yolla geometri üretilmedi.
- Tabla, Cenevre yasasını taşıyan bağlantı eklemiyle döner; pim ile yarık arasındaki temas çözücüyle değil çakışma ölçümüyle denetlendi.
- İş parçaları taşıyıcıdan taşıyıcıya eklemle geçmez. Her taşıyıcıda bir kopya vardır, görünürlüğü yalnız ana mil açısından hesaplanır.
- Yaylar montajda şekil değiştirmez; en sıkışık boyda çizildi.
- Şartnameden sapmalar: `raporlar/YAPILAN_DEGISIKLIKLER.md`.

## Son durum

- Dosya özeti (sha256, ilk 16): `e56e6114e0df4289`; 511 kapalı gövde, hatalı özellik 0.
- İlk tur taraması a70 dosyasında yapıldı. Sonraki dosyalarda yalnız mandal bilyası ve yayının geometrisi değişti (`raporlar/tarama_esdegerlik.json`).
