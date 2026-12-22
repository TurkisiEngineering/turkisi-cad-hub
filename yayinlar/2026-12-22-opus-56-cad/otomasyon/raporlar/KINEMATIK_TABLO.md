# KİNEMATİK KARŞILAŞTIRMA

Tek sürücü `J_ana`. 72 konum (θ = 0°..355°). CAD değerleri kayıtlı `.sc` dosyasında `joint.drive` + `joint.list` ile okundu; kuram `hesap/kinematik.py`.

## Kuram ile CAD farkı

| çıkış | CAD eklemi | CAD bunu nasıl hesaplıyor | en büyük fark | açı θ | sınır | sonuç |
|---|---|---|---|---|---|---|
| tabla (°) | `J_tasiyici + J_tabla` | Cenevre hareket yasası (pim teması çözülmez) | 0,0005 | 35° | ±0,10° | GEÇTİ |
| robot kaldırma (mm) | `J_kaldirma_kovani` | kam teması (joint.cam) | 0,0020 | 150° | ±0,10 mm | GEÇTİ |
| robot dönüş (°) | `J_robot_donme` | kam teması + kremayer-pinyon oranı | 0,0030 | 40° | ±0,10° | GEÇTİ |
| çene 1 (mm) | `J_cene_1` | kam teması + pim-yarık çevrimi | 0,0023 | 55° | ±0,10 mm | GEÇTİ |
| çene 2 (mm) | `J_cene_2` | kam teması + pim-yarık çevrimi | 0,0023 | 55° | ±0,10 mm | GEÇTİ |
| üst platform (mm) | `J_platform` | kam teması + pim-yarık çevrimi | 0,0021 | 195° | ±0,10 mm | GEÇTİ |
| pres koçu (mm) | `J_koc` | kam teması + toggle çevrimi | 0,0024 | 140° | ±0,10 mm | GEÇTİ |
| burç itici (mm) | `J_burc_itici` | kam teması + pim-yarık çevrimi | 0,0031 | 125° | ±0,10 mm | GEÇTİ |
| parça sürgüsü (mm) | `J_parca_surgusu` | kam teması + pim-yarık çevrimi | 0,0262 | 210° | ±0,10 mm | GEÇTİ |
| kaldırıcı (mm) | `J_kaldirici` | kam teması + pim-yarık çevrimi | 0,0031 | 125° | ±0,10 mm | GEÇTİ |
| tahliye itici (mm) | `J_itici_arabasi` | kam teması + pim-yarık çevrimi | 0,0182 | 285° | ±0,10 mm | GEÇTİ |

## Kuramsal hız ve ivme (30 dev/dk, analitik)

0,05° adımla sayısal türev. CAD'den türetilmedi.

| çıkış | en büyük hız | en büyük ivme |
|---|---|---|
| tabla | 3,14 rad/s | 13,3 rad/s² |
| robot kaldırma | 0,326 m/s | 3,46 m/s² |
| robot dönüş | 7,34 rad/s | 60,6 rad/s² |
| çene | 0,075 m/s | 1,77 m/s² |
| üst platform | 0,180 m/s | 1,66 m/s² |
| pres koçu | 0,174 m/s | 1,63 m/s² |
| burç itici | 0,270 m/s | 2,55 m/s² |
| parça sürgüsü | 0,391 m/s | 3,68 m/s² |
| kaldırıcı | 0,247 m/s | 2,53 m/s² |
| tahliye itici | 0,373 m/s | 3,51 m/s² |

## Hangi hareket gerçekten çözülüyor?

| hareket | sınıf | açıklama |
|---|---|---|
| kam → makara → kol ya da çubuk (dokuz kam) | çözülen | `joint.cam`: makara, kam profiline değecek konumda çözülür |
| kol → kızak, eğik yarıklı kavrayıcı çeneleri | çözülen | dönel, kızak ve pim-yarık (`pin_slot`) eklemlerinden oluşan kapalı çevrimler; oran ya da ifade verilmedi |
| toggle pres (çan kolu, çekme çubuğu, iki kol, koç) | çözülen | dönel ve kızak eklemlerinden kapalı çevrim |
| kayış, düz dişli 20:60, helis dişli 1:1, kremayer-pinyon | oranla | `joint.gear`, `joint.motion_link`, `joint.rack_pinion`; diş teması çözülmez |
| Cenevre tablası | hareket yasasıyla | dik milden tablaya, Cenevre denklemini taşıyan `cenevre_kanunu` eğrisi ve 1:6 taşıyıcı oranı; **pim-yarık teması çözülmez**, konumlar çakışma ölçümüyle denetlendi |
| iş parçası ve burcun el değiştirmesi | hesaplanan gösterim | her taşıyıcıda ayrı kopya; görünürlük yalnız θ'dan hesaplanır |
| yaylar | hareketsiz gösterim | şekil değiştirmez |
| mandal pimi, S2 bastırma halkası, S5 probu | iki konumlu gösterim | serbest ve temas konumu ayrı örneklerdir; hangisinin göründüğü θ'dan hesaplanır, yay teması çözülmez |

## Altı çevrim, tek girdi

Canlı pencerede 0..2160° kesintisiz sürüldü: 271 kare, 147 s, adım 8°. Tam turlarda eklem değerleri okundu.

| θ | tur | J_ana | tabla açısı | beklenen | fark |
|---|---|---|---|---|---|
| 0° | 0 | 0,000 | 0,0000° | 0° | 0,0000° |
| 360° | 1 | 360,000 | 60,0000° | 60° | 0,0000° |
| 720° | 2 | 720,000 | 120,0000° | 120° | 0,0000° |
| 1080° | 3 | 1080,000 | 180,0000° | 180° | 0,0000° |
| 1440° | 4 | 1440,000 | 240,0000° | 240° | 0,0000° |
| 1800° | 5 | 1800,000 | 300,0000° | 300° | 0,0000° |
| 2160° | 6 | 2160,000 | 360,0000° | 360° | 0,0000° |

## Konum tablosu (CAD eklem değerleri)

| θ | tabla (°) | robot kaldırma (mm) | robot dönüş (°) | çene 1 (mm) | çene 2 (mm) | üst platform (mm) | pres koçu (mm) | burç itici (mm) | parça sürgüsü (mm) | kaldırıcı (mm) | tahliye itici (mm) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0° | 0,000 | 0,000 | -0,000 | 0,000 | -0,000 | 0,000 | 0,000 | -0,000 | 0,000 | -0,000 | -0,000 |
| 15° | 1,299 | 5,014 | -0,000 | -0,001 | 0,001 | 0,000 | -0,000 | -0,000 | 0,001 | 0,000 | 0,000 |
| 30° | 6,141 | 28,358 | -0,000 | -0,001 | 0,001 | 0,000 | -0,000 | -0,000 | 0,000 | 0,000 | -0,000 |
| 45° | 15,836 | 47,963 | -0,364 | -0,001 | 0,001 | 0,000 | -0,000 | -0,000 | 0,000 | -0,000 | 0,000 |
| 60° | 29,863 | 49,999 | -15,031 | -0,000 | 0,000 | -0,000 | -0,000 | -0,000 | 0,001 | 0,000 | -0,001 |
| 75° | 43,940 | 50,000 | -47,015 | -0,001 | 0,001 | 0,000 | -0,000 | 0,000 | -0,000 | 0,000 | 0,000 |
| 90° | 53,729 | 49,999 | -77,786 | -0,000 | 0,000 | 0,000 | -0,000 | -0,000 | 0,005 | 0,000 | -0,000 |
| 105° | 58,649 | 49,071 | -89,901 | -0,001 | 0,001 | 0,000 | 0,000 | -0,000 | 5,758 | 0,000 | 0,000 |
| 120° | 60,000 | 32,355 | -90,000 | -0,001 | 0,001 | -0,000 | 0,000 | -0,000 | 32,204 | 0,000 | 0,000 |
| 135° | 60,000 | 7,546 | -90,000 | -0,001 | 0,001 | 0,000 | 0,000 | -1,243 | 58,946 | 1,343 | -0,000 |
| 150° | 60,000 | -0,002 | -90,000 | -0,001 | 0,001 | 0,000 | -0,471 | -14,967 | 65,003 | 15,482 | 0,000 |
| 165° | 60,000 | -0,001 | -90,000 | -3,259 | 3,259 | 0,000 | -5,688 | -36,062 | 65,000 | 34,054 | -0,000 |
| 180° | 60,000 | 0,181 | -90,000 | -5,001 | 5,001 | -0,000 | -15,980 | -44,818 | 63,199 | 39,498 | -0,003 |
| 195° | 60,000 | 12,734 | -90,000 | -5,030 | 5,030 | 0,002 | -26,111 | -45,000 | 43,366 | 39,501 | -3,670 |
| 210° | 60,000 | 38,366 | -90,001 | -5,011 | 5,011 | -3,230 | -32,232 | -43,757 | 12,932 | 39,500 | -26,602 |
| 225° | 60,000 | 49,900 | -86,545 | -4,970 | 4,970 | -15,862 | -34,507 | -30,033 | 0,265 | 39,500 | -53,913 |
| 240° | 60,000 | 49,999 | -63,409 | -4,969 | 4,969 | -28,616 | -34,972 | -8,938 | 0,001 | 39,501 | -61,981 |
| 255° | 60,000 | 49,999 | -29,329 | -4,969 | 4,969 | -31,998 | -35,000 | -0,182 | 0,000 | 39,262 | -62,000 |
| 270° | 60,000 | 49,999 | -4,601 | -4,969 | 4,969 | -32,000 | -34,972 | -0,000 | 0,001 | 29,524 | -61,299 |
| 285° | 60,000 | 46,767 | -0,000 | -4,983 | 4,983 | -30,908 | -34,115 | -0,000 | 0,000 | 10,292 | -48,111 |
| 300° | 60,000 | 25,247 | -0,000 | -5,034 | 5,034 | -21,043 | -29,171 | -0,000 | 0,001 | 0,278 | -20,995 |
| 315° | 60,000 | 3,451 | 0,000 | -5,011 | 5,011 | -6,816 | -17,262 | -0,000 | 0,001 | 0,000 | -2,479 |
| 330° | 60,000 | -0,000 | 0,000 | -4,969 | 4,969 | -0,175 | -4,278 | -0,000 | 0,000 | 0,000 | -0,001 |
| 345° | 60,000 | -0,001 | 0,000 | -1,388 | 1,388 | 0,000 | -0,012 | -0,000 | 0,001 | 0,000 | -0,000 |
