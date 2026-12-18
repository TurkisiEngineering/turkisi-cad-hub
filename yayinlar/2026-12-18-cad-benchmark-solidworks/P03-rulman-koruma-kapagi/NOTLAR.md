# 261218-008 Rulman Koruma Kapağı — notlar

## Güncel durum
- Dosyalar: `261218-008 Rulman Koruma Kapağı.SLDPRT`, `261218-008 Rulman Koruma Kapağı.STEP` (AP203, tek katı, 145 yüz).
- Kaynak: `spec.md` (P3 moulded bearing guard). Değerler inç; model birimi mm, girişler ×25,4 (kurucu inç girdili). Global çerçeve aynen: +Y yukarı, flanş altı y = −1,53125 in, X uzun yön, Z genişlik.
- Kutu birebir, alan −%0,0085, hacim −%0,040 (−54 mm³), ağırlık merkezi y −0,019 mm. Hacim farkının nedeni bulunamadı (aşağıda "Sapmalar").
- `[Kontrol]::Rapor3($doc, $false, $true)`: sorun yok (rebuild hatası yok, varsayılan ad yok, taslaklar tam tanımlı, adsız ölçü yok, tek gövde).

## Unsur ağacı
| # | Unsur | Ne yapar |
|---|---|---|
| 1 | Çadır Profili Taslağı / Çadır Gövdesi | Ön Düzlem'de çadır profili (uç duvarlar 4° eğimli, eğimli yüzler, R1,9375 tepe yayı; merkez (0, −0,09375)); Z boyunca ±1,0 in |
| 2 | Çadır Yan Duvar Taslağı / Çadır Yan Duvarları | Sağ Düzlem'de yan duvar yamuğu 0,069756 y + 0,997564 \|z\| = 0,860129; dışını kes, iki yönde tümünden |
| 3 | Çadır Yan Radyusları R0,375 | Yan duvarların alt dışındaki 10 kenarı (uç duvar, eğim, tepe; sürekli radyus) |
| 4 | Hörgüç Profili Taslağı / Hörgüç Gövdesi | Ön Düzlem'de U profili (4° bacaklar, R1,3125 kemer, teğet); Z boyunca ±1,8 in, birleşik |
| 5 | Hörgüç Uç Yüz Taslağı / Hörgüç Uç Yüzleri | 0,069756 y + 0,997564 \|z\| = 1,608303 yamuğunun dışını kes (çadıra değmez) |
| 6 | Hörgüç Uç Radyusları R0,375 | Uç yüzlerin alt dışındaki 6 kenarı (bacak ve kemer) |
| 7 | Hörgüç Birleşim Radyusu R0,125 | Hörgüç ile çadır yan duvarlarının kesişimindeki 6 iç köşe kenarı (yüzün ait olduğu unsura göre seçildi) |
| 8 | Et Kalınlığı 0,125 (Kabuk) | Alt yüz açık, içe 0,125 in kabuk: iç yüzler dış yüzlerin 0,125 ofseti (iç radyuslar R0,25, iç köşe R0,25) |
| 9 | Flanş Taslağı / Flanş | Üst Düzlem'de 16 adımlı flanş çevresi + kabuğun alt iç halkasının dönüştürülmüş kenarları (24 kenar); y −1,53125…−1,40625 ekstrüzyon |
| 10 | Ağız Radyusu R0,1 | Alt yüzün iç halkası (24 kenar), dış bükey R0,1 |
| 11 | Üst Kabartma Taslağı / Üst Kabartma Ø0,8125 | Y ekseninde Ø0,8125 pul, tepe y = 1,93125, y = 1,76'ya kadar (et içinde) |
| 12 | Üst Kabartma Dip Radyusu R0,1 | Pul yan yüzünün tepe dışındaki 4 kenarı |
| 13 | Üst Kabartma Cebi Taslağı / Üst Kabartma Cebi Ø0,5625 | Boşluk tarafından Ø0,5625 cep, düz dip y = 1,80625 |
| 14 | Eğik Kabartma Tepe Düzlemi Ekseni / Eğik Kabartma Tepe Düzlemi | 3B taslak çizgisi (eksen yönü n = (0,721392, 0,692527, 0)) + tepe düzlemi n·p = 1,960076 (gizli) |
| 15 | Eğik Kabartma Taslağı / Eğik Kabartma Ø0,8125 | Eksen (1,369085; 1,277826; 0) noktasından, tepe düzleminden −n yönünde 0,1475 in |
| 16 | Eğik Kabartma Dip Radyusu R0,1 | Pul tabanı; eğim tarafında torus (tüp merkezi çemberi R0,50625, eğim düzleminden 0,1 yukarıda; doğrulandı) |
| 17 | Eğik Kabartma Cep Düzlemi Ekseni / Eğik Kabartma Cep Düzlemi / Eğik Kabartma Cebi Taslağı / Eğik Kabartma Cebi Ø0,5625 | Cep dibi n·p = 1,835076, boşluğa doğru 0,2 in kesim |
| 18 | Eğik Kabartma Aynası | 15–17'nin Sağ Düzlem'e (x = 0) göre aynası |

Ölçü adları: `Derinlik`, `Derinlik2`, `BaslangicOfseti`, `Yaricap`, `EtKalinligi`, `FlansKalinligi`. Taslaklar şartname koordinatlarından, `sgFIXED` ile tam tanımlı (durum 3); flanş taslağındaki dönüştürülmüş halka kenara bağlı, sabitlenmedi. 3B taslaklar sabitlendi (durum 3).

## Kabul tablosu karşılaştırması
| Değer | Şartname | Model (SW, doğruluk 2) | SolidCraft (STEP) | Fark |
|---|---|---|---|---|
| Hacim mm³ | 136628 (8,3375 in³) | 136573,7 (8,3342 in³) | 136573,77 | −54 mm³, −%0,040 |
| Alan mm² | 87451 (135,55 in²) | 87443,6 (135,538 in²) | 87443,56 | −7,4 mm², −%0,0085 |
| CoM x | 0,000 | 0,0000 | 0,000 | 0 |
| CoM y mm | −9,229 | −9,248 | −9,2476 | −0,019 mm |
| CoM z mm | −0,142 | −0,142 | −0,1423 | 0 |
| X | ±98,8434 | ±98,8434 | ±98,8434 | 0 |
| Y | −38,8938…49,0538 | −38,8938…49,0538 | −38,89375…49,05375 | 0 |
| Z | ±65,8953 | ±65,8953 | ±65,8953 | 0 |
| Yüz (bilgi) | 174 (+108 boş) | 145 | 145 | −29 |
| Gövde | 1 | 1 | 1 | — |

Unsur unsur ölçüm (in³ / in², varsayılan doğruluk): çadır prizması V 30,1940; yan duvar kesimi 26,3788; çadır radyusları 25,8489; hörgüç prizması 38,0142; hörgüç uç yüzleri 35,7988; hörgüç radyusları 35,4152; iç köşe radyusu 35,4598; kabuk 6,1257 (A 100,181); flanş 8,2706 (kutu X ±3,8915, Z ±2,5943); ağız radyusu 8,2403; üst kabartma 8,2913 (Ymax 1,93125); dip radyusu 8,2951; üst cep 8,2719; eğik kabartma 8,3212; dip radyusu 8,3259; eğik cep 8,3030; ayna 8,3341. Her unsurdan sonra gövde 1; kabartma tepe ve cep dibi düzlem yüzleri beklenen konumda bulundu (yön denetimi).

Denetim değerleri: et 0,125 (kabuk); iç uç duvarlar y = −0,40625'te 5,625 aralıklı (profil köşe noktaları); flanş 0,125; toplam yükseklik 3,4625 (−1,53125…1,93125); pul Ø0,8125, cep Ø0,5625; bütün duvarlar 4°.

## Özellikler (dosya düzeyi)
Kod `261218-008`, HM Malzeme `Sarı ABS`, Adet `1`, Revizyon `0`, Tanım `Kalıplanmış rulman koruma kapağı, et 0,125 in (P03)`, Boyut `197,69x87,95x131,79` (plastik kalıp ürünü: kesin dış kutu mm; sipariş ölçüsü şartnamede yok). SW malzemesi `ABS` (Plastikler), kütle 0,139 kg.

## Kararlar
- Malzeme: şartnamede "yellow ABS" (ürün verisi) → SW `ABS`, `HM Malzeme` = `Sarı ABS`.
- Kurgu: şartnamenin "iç yüzler dış yüzlerin 0,125 ofseti = alt yüzü açık içe kabuk" eşdeğerliği kullanıldı: dış katı (çadır + hörgüç + radyuslar) → kabuk → flanş → ağız radyusu → kabartmalar ve cepler. İç değerler (R0,25 iç radyus ve iç köşe, iç düzlemler) kabuktan kendiliğinden çıkar.
- Kabartmalar kabuktan sonra kuruldu: kabuk kabartmayı ofsetlese cep Ø0,5625 silindir yerine R0,225 ağızlı çanak olurdu; şartname düz dipli Ø0,5625 cep istiyor.
- Hörgüç uç radyusları birleşimden sonra verildi (şartname "birleştirmeden önce" diyor): radyus bölgesi |z| > 1,1'de, çadır |z| < 0,98'de; geometri aynı, tek gövdede kaldı.
- Flanş, kabuğun alt iç halkası dönüştürülerek delikli çevreyle çekildi: iç duvarlar yukarı doğru daraldığı için boşluk flanş dilimine taşmaz.
- Eğik kabartmaların taban düzlemi 3B taslak çizgisine dik referans düzlemle (eksen yönü şartnameden) kuruldu; +x tarafı kurulup aynalandı.
- 3.7 kaynak koşulları: sabit yarıçaplı radyus kuruldu; 18 boş kabuk kurulmadı.

## Kuraldan sapmalar
- Radyuslar sonda değil: kabuk ve iç radyus/iç köşe değerleri ancak radyuslar kabuktan önce verilirse şartnameyle aynı çıkar (R0,375 → R0,25, R0,125 → R0,25).
- Taslaklar ölçü ve ilişkiyle değil, `sgFIXED` ile tam tanımlı (şartname koordinat kopyası).
- Delik Sihirbazı yok: cepler kalıp parçasının kör cepleri (düz dipli silindir), Kes-Ekstrüzyon.

## Sapmalar ve bilinen sınırlamalar
- **Hacim −54 mm³ (−%0,040), CoM y −0,019 mm.** İki bağımsız ölçüm (SW B-rep doğruluk 2 ve SolidCraft STEP) aynı değeri verdi; fark ölçümden değil geometriden. CoM kayması eksik malzemenin ortalama y ≈ 1,48 in'de (kabartmalar bölgesi, eğik kabartmalar ~1,3 ile üst kabartma ~1,85'in ortalaması) olduğunu gösteriyor. Denetlenenler: pul hacmi elle hesapla tutuyor (üst pul 0,0509 in³), eğik pul radyusu şartnamenin torusu (R0,50625 / r0,1, merkez P + 0,1n), cep dipleri doğru düzlemde, yan duvar ve hörgüç kesişim kenar sayıları beklenen. Neden bulunamadı; bir aday 3.7'deki kaynak düzensizliği (x ≈ 0'da radyusların 0,02'ye kadar alçak olması), denetlenmedi.
- Yüz sayısı 145 (şartname 174 + 108 boş): SolidWorks eş yüzeyli komşu yüzleri birleştiriyor ve dönel yüzleri dikişte bölmüyor (bilgi değeri).
- Tasarım amacı: şartnameden birebir yeniden üretim; ölçüler adlı (radyuslar, et, flanş kalınlığı, derinlikler) değiştirilebilir, profiller sabit koordinatlı.
