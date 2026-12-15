# Model günlüğü · bilet-gisesi · r1

- SolidCraft CLI 0.59.0 · program kartı draft · birim mm
- Model [bilet-gisesi-r1.sc](bilet-gisesi-r1.sc)
- Şartname [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- 2026-12-15 · cad-modeler

## r1 · Tek gişe

İlk kurulumda önceki revizyon bulgusu yok. Ön sol taban köşesi (0, 0, 0). +X sağa, +Y arkaya, +Z yukarı. Ön görünüş −Y tarafında, giriş önden bakınca solda. Bir gişenin tüm bileşenleri aynı montaj koordinatlarında ayrı katılardır. 53 kutu özelliği 13 klasöre ayrıldı.

### Kurulum ve ara ölçümler

Her aşama bir önceki kayıtlı dosyayı temel alır. İlk aşamada kullanıcı parametreleri de tanımlanır. Her katı için alt köşe eksen aralıklarının ilk ucudur. Boylar sırasıyla X, Y ve Z aralıklarının üst ucundan alt ucu çıkararak kurulur. Yüz veya kenar seçimi yoktur. Her eklemeden sonra kaydedilen aşama, SolidCraft `eval --validation each_feature` ile yeniden açıldı. SMLib çıktısında her katının kapanması, tek kabuğu, altı düz yüzü, on iki kenarı, sekiz köşesi, adı, hacmi ve altı sınırı denetlendi.

Tablo birikimlidir. Hedef hacim önceden hesaplanan prizma hacimlerinin toplamıdır. Ölçülen hacim `volume_mm3` değerlerinin toplamı, sınırlar `bbox` değerlerinin en küçük ve en büyük uçlarıdır. Tüm aşamalarda öngörülen kutu sınırları ve yüz adetleri ölçülenlerle gösterilen hassasiyette aynıdır. Karşılaştırmalar yuvarlamadan önce yapıldı.

| Grup | Eklenen | Katı | Yüz | Hedef mm³ | Ölçülen mm³ | X mm | Y mm | Z mm |
|---|---|---:|---:|---:|---:|---|---|---|
| Taban | P01–P02 | 2 | 12 | 56020533.1 | 56020533.1 | 0.00..2438.40 | 0.00..1276.35 | 0.00..18.00 |
| Ön bitişler ve yanlar | P03–P06 | 6 | 36 | 114107112.7 | 114107112.7 | 0.00..2438.40 | 0.00..1276.35 | 0.00..2032.00 |
| Ön ve arka kaplamalar | P07–P10 | 10 | 60 | 244845281.5 | 244845281.5 | 0.00..2438.40 | 0.00..1276.35 | 0.00..2032.00 |
| Raf ve banko | P11–P16 | 16 | 96 | 288150895.8 | 288150895.8 | 0.00..2438.40 | -76.20..1276.35 | 0.00..2032.00 |
| Servis penceresi | P17–P20 | 20 | 120 | 297016918.2 | 297016918.2 | 0.00..2438.40 | -76.20..1276.35 | 0.00..2032.00 |
| Arka dikmeler | P21–P25 | 25 | 150 | 311209576.2 | 311209576.2 | 0.00..2438.40 | -76.20..1276.35 | 0.00..2032.00 |
| Arka alt kayıtlar | P26–P29 | 29 | 174 | 319167048.6 | 319167048.6 | 0.00..2438.40 | -76.20..1276.35 | 0.00..2032.00 |
| Arka orta kayıtlar | P30–P33 | 33 | 198 | 327124521.0 | 327124521.0 | 0.00..2438.40 | -76.20..1276.35 | 0.00..2032.00 |
| Arka üst kayıtlar | P34–P37 | 37 | 222 | 335081993.4 | 335081993.4 | 0.00..2438.40 | -76.20..1276.35 | 0.00..2032.00 |
| Tavan ve alınlık | P38–P43 | 43 | 258 | 444600456.1 | 444600456.1 | 0.00..2438.40 | -76.20..1277.40 | 0.00..2438.40 |
| Alt çevre kuşağı | P44–P47 | 47 | 282 | 451937112.1 | 451937112.1 | 0.00..2438.40 | -76.20..1295.40 | 0.00..2438.40 |
| Üst çevre kuşağı | P48–P51 | 51 | 306 | 459273768.1 | 459273768.1 | 0.00..2438.40 | -76.20..1295.40 | 0.00..2438.40 |
| Enine kayıtlar | P52–P53 | 53 | 318 | 463484472.1 | 463484472.1 | 0.00..2438.40 | -76.20..1295.40 | 0.00..2438.40 |

### Kayıtlı model ve giriş yönü

SolidCraft `timeline.compute_all` sonucu 53 özellik ve 0 hata. `parameters.list` çıktısında 32 kullanıcı parametresi, 0 hatalı ifade ve 0 döngü var. `textconv` ile 53 özelliğin adı, karşılık gelen gövde, etkinlik durumu, görünümü ve grup sayısı kontrol edildi. Kayıtlı .sc yeniden ölçüldü.

Sağ deneme sol girişli modelden üretildi. Geri dönüş, sağ denemedeki dosyada giriş ayarını tekrar 0 yaparak gerçekleştirildi. Değişiklikler yalnız deneme kopyalarındadır.

| Durum | entry_right | P05 X mm | P06 X mm | Katı | Hacim mm³ | Yüz temaslı çift |
|---|---:|---|---|---:|---:|---:|
| Kaynak | 0 | 0.00..18.00 | 2420.40..2438.40 | 53 | 463484472.1 | 171 |
| Sağ deneme | 1 | 2420.40..2438.40 | 0.00..18.00 | 53 | 463484472.1 | 171 |
| Geri dönüş | 0 | 0.00..18.00 | 2420.40..2438.40 | 53 | 463484472.1 | 171 |

İlk değişiklikte yalnız P05 ile P06 konum değiştirdi. Geri dönüşte tüm kutular ve hacim toplamı kaynak ile aynı çıktı. Eksenel dikdörtgen prizmalarda 1378 çiftin ölçülen ortak boyları incelendi. Üç eksende birden pozitif örtüşen çift sayısı 0. İki eksende pozitif boy ve diğer eksende sıfır aralıkla bulunan yüz temasları 53 parçayı tek grupta birleştirdi. Giriş ve servis boşluklarında pozitif örtüşen parça sayısı her iki yönde de 0. Bu işlemde yalnızca sayısal artığı ayırmak için 0.0000001 mm eşiği kullanıldı. Şartname toleransları aynıdır.

### Kullanıcı parametreleri

Değerler kayıtlı modelde `parameters.list` sorgusundan gelir. İlk 22 parametre sürücüdür, kalan 10 parametre türetilmiştir. D satırları ifadenin doğrudan veya türetmeler üzerinden kullanıldığı ölçüleri belirtir.

| Ad | Açıklama | İfade | Değer | Birim | D satırları |
|---|---|---|---:|---|---|
| `width` | Ön genişlik | `2438.4 mm` | 2438.40 | mm | D1, D18–D19, D28–D29, D41, D44, D47, D50, D53, D56, D59, D62, D65, D68, D71, D74, D77, D80, D83, D86, D89, D92, D95, D98, D101, D104, D107, D110, D113, D116, D119, D122, D125, D128, D131, D134, D137, D140, D143, D146, D149, D152, D155, D158, D161, D167, D170, D173, D179, D182, D185, D191, D194, D197 |
| `depth` | Gövde derinliği, arka panel iç yüzüne kadar | `1219.2 mm` | 1219.20 | mm | D2, D5–D6, D9, D11, D27, D42, D45, D57, D66, D69, D102, D105, D108, D111, D114, D117, D120, D123, D126, D129, D132, D135, D138, D141, D144, D147, D150, D153, D156, D159, D162, D165, D168, D171, D174, D177, D180, D183, D186, D189, D192, D195, D198 |
| `height` | Toplam yükseklik | `2438.4 mm` | 2438.40 | mm | D3, D17, D160, D163, D166, D169, D184, D187, D190, D193, D196, D199 |
| `crown_depth` | Alınlık dış derinliği | `1371.6 mm` | 1371.60 | mm | D4–D6, D27, D153, D156, D159, D162, D165, D168, D171, D174, D177, D180, D183, D186, D189, D192, D195, D198 |
| `desk_top` | Banko üst yüzü | `1016 mm` | 1016.00 | mm | D12, D15–D17, D24, D49, D52, D55, D58, D61, D64, D67, D70, D73, D76, D79, D82, D85, D88, D91, D94, D97, D100, D103, D106, D109, D112, D115, D154, D157, D160, D163, D166, D169, D172, D175, D178, D181 |
| `window_h` | Servis penceresi net yüksekliği | `1016 mm` | 1016.00 | mm | D12, D14, D16–D17, D49, D52, D55, D58, D67, D70, D91, D94, D97, D100, D103, D106, D109, D112, D115, D154, D157, D160, D163, D166, D169, D172, D175, D178, D181 |
| `window_w` | Servis penceresi net genişliği | `2095.5 mm` | 2095.50 | mm | D13, D18–D19, D28–D29, D47, D50, D59, D62, D83, D86, D89, D92, D95, D98 |
| `post_w` | Ön dikme genişliği | `152.4 mm` | 152.40 | mm | D18–D21, D28–D29, D47, D50, D59, D62, D83, D86, D89, D92, D95, D98 |
| `wing` | Giriş tarafı dolu bölüm, önden ölçülür | `381 mm` | 381.00 | mm | D10–D11, D23, D26, D54, D72, D75, D78, D81 |
| `projection` | Banko ön çıkması | `76.2 mm` | 76.20 | mm | D7, D26, D84, D87 |
| `rear_depth` | Arka panel ve takviyelerin toplam derinliği | `57.15 mm` | 57.15 | mm | D8–D9, D27, D42, D45, D102, D105, D108, D111, D114, D117, D120, D123, D126, D129, D132, D135, D138, D141, D144, D147, D150 |
| `panel` | Düz panel nominal kalınlığı | `18 mm` | 18.00 | mm | D12, D22–D24, D28–D29, D43, D46, D48–D49, D51–D58, D60–D61, D63–D64, D66–D67, D69–D82, D84–D85, D87–D88, D90, D93, D95–D96, D98–D99, D102–D103, D105–D106, D108–D109, D111–D112, D114–D115, D117–D118, D120–D121, D123–D124, D126–D127, D129, D132, D135, D138, D141, D144, D147, D150, D152–D159, D161–D162, D164–D165, D167–D168, D171, D174, D176–D177, D179–D180, D183, D186, D188–D189, D191–D192, D194–D195, D197–D198 |
| `entry_right` | Giriş yönü, önden bakışta 0 sol veya 1 sağ | `0` | 0.00 | 0 / 1 | D53, D56 |
| `shelf_recess` | Alt rafın banko arka kenarından geri çekilmesi | `0 mm` | 0.00 | mm | D23, D72, D75, D78 |
| `shelf_gap` | Rafın üzerinde kalan net yükseklik | `180 mm` | 180.00 | mm | D24–D25, D73, D76, D79 |
| `return_depth` | Dikme arkasında kalan dönüşün derinliği | `90 mm` | 90.00 | mm | D96, D99 |
| `lip_h` | Banko ön kaydı yüksekliği | `36 mm` | 36.00 | mm | D88 |
| `rear_stud` | Arka dikme genişliği | `36 mm` | 36.00 | mm | D101, D104, D107, D110, D113, D116, D119, D122, D125, D128, D131, D134, D137, D140, D143, D146, D149 |
| `rail_h` | Arka yatay kayıt yüksekliği | `90 mm` | 90.00 | mm | D118, D121, D124, D127, D130, D133, D136, D139, D142, D145, D148, D151 |
| `rail_step` | Arka ara kayıtlar için düşey eksen aralığı | `762 mm` | 762.00 | mm | D130, D133, D136, D139, D142, D145, D148, D151 |
| `trim_h` | Alınlık çevre kuşaklarının yüksekliği | `54 mm` | 54.00 | mm | D172, D175, D178, D181, D184, D187, D190, D193 |
| `cross_h` | Üst enine kayıt yüksekliği | `90 mm` | 90.00 | mm | D196, D199 |
| `finish` | Kalan ön genişliğin her iki bitişe eşit payı | `(width-window_w-2*post_w)/2` | 19.05 | mm | D18–D19, D28–D29, D47, D50, D59, D62, D83, D86, D89, D92, D95, D98 |
| `head` | Alınlık alt kotu | `desk_top+window_h` | 2032.00 | mm | D12, D16–D17, D49, D52, D55, D58, D67, D70, D91, D94, D97, D100, D103, D106, D109, D112, D115, D154, D157, D160, D163, D166, D169, D172, D175, D178, D181 |
| `overhang` | Alınlıkta ön ve arka taşma | `(crown_depth-depth)/2` | 76.20 | mm | D5–D6, D27, D153, D156, D159, D162, D165, D168, D171, D174, D177, D180, D183, D186, D189, D192, D195, D198 |
| `rear_end` | Taban arka ucu | `depth+rear_depth` | 1276.35 | mm | D9, D42, D45, D102, D105, D108, D111, D114, D117, D120, D123, D126, D129, D132, D135, D138, D141, D144, D147, D150 |
| `half_w` | Orta birleşim ekseni | `width/2` | 1219.20 | mm | D41, D44, D59, D62, D65, D68, D71, D77, D152, D155 |
| `shelf_end` | Alt raf arka ucu | `wing-shelf_recess` | 381.00 | mm | D23, D72, D75, D78 |
| `shelf_top` | Alt raf üst yüzü | `desk_top-panel-shelf_gap` | 818.00 | mm | D24, D73, D76, D79 |
| `rear_pitch` | Arka dikme eksen aralığı, dört göz | `(width-rear_stud)/4` | 600.60 | mm | D101, D104, D107, D110, D113, D116, D119, D122, D125, D128, D131, D134, D137, D140, D143, D146, D149 |
| `entry_x` | Giriş tarafındaki panelin en küçük X değeri | `entry_right*(width-panel)` | 0.00 | mm | D53 |
| `closed_x` | Kapalı yan panelin en küçük X değeri | `(1-entry_right)*(width-panel)` | 2420.40 | mm | D56 |

D30–D40, tekil gövdelerin sayım ve konum sonuçlarıdır. D30–D32 P21–P37 arka çerçeveden, D33 P44–P51 çevre kuşaklarından, D34 P52–P53 kayıtlarından ve D40 P17–P18 dikmelerinden elde edilir. D35–D39 tüm parçalarda geçerlilik, çiftler, açıklıklar ve bağlı grupları sınar. Bu sayımlar bağımsız birer geometrik sürücü olarak verilmemiştir.

### Özellikler ve bağlı ifadeler

Her satır bir `solid.box` ve aynı adlı ayrı gövdedir. Her aralığın uçları sırayla X, Y, Z için belirtilen üç D satırına bağlıdır.

| Özellik ve gövde | D | X | Y | Z |
|---|---|---|---|---|
| `p01-taban-sol` | D41–D43 | `0 .. half_w` | `0 .. rear_end` | `0 .. panel` |
| `p02-taban-sag` | D44–D46 | `half_w .. width` | `0 .. rear_end` | `0 .. panel` |
| `p03-bitis-sol` | D47–D49 | `0 .. finish` | `0 .. panel` | `panel .. head` |
| `p04-bitis-sag` | D50–D52 | `width-finish .. width` | `0 .. panel` | `panel .. head` |
| `p05-yan-giris` | D53–D55 | `entry_x .. entry_x+panel` | `panel .. wing` | `panel .. head` |
| `p06-yan-kapali` | D56–D58 | `closed_x .. closed_x+panel` | `panel .. depth` | `panel .. head` |
| `p07-on-sol` | D59–D61 | `finish .. half_w` | `0 .. panel` | `panel .. desk_top-panel` |
| `p08-on-sag` | D62–D64 | `half_w .. width-finish` | `0 .. panel` | `panel .. desk_top-panel` |
| `p09-arka-sol` | D65–D67 | `0 .. half_w` | `depth .. depth+panel` | `panel .. head` |
| `p10-arka-sag` | D68–D70 | `half_w .. width` | `depth .. depth+panel` | `panel .. head` |
| `p11-raf-alt-destek` | D71–D73 | `half_w-panel/2 .. half_w+panel/2` | `panel .. shelf_end` | `panel .. shelf_top-panel` |
| `p12-raf-alt` | D74–D76 | `panel .. width-panel` | `panel .. shelf_end` | `shelf_top-panel .. shelf_top` |
| `p13-raf-ara-destek` | D77–D79 | `half_w-panel/2 .. half_w+panel/2` | `panel .. shelf_end` | `shelf_top .. desk_top-panel` |
| `p14-banko-ic` | D80–D82 | `panel .. width-panel` | `panel .. wing` | `desk_top-panel .. desk_top` |
| `p15-banko-burun` | D83–D85 | `finish .. width-finish` | `-projection .. panel` | `desk_top-panel .. desk_top` |
| `p16-banko-kayit` | D86–D88 | `finish .. width-finish` | `-projection .. -projection+panel` | `desk_top-panel-lip_h .. desk_top-panel` |
| `p17-dikme-sol` | D89–D91 | `finish .. finish+post_w` | `0 .. panel` | `desk_top .. head` |
| `p18-dikme-sag` | D92–D94 | `width-finish-post_w .. width-finish` | `0 .. panel` | `desk_top .. head` |
| `p19-donus-sol` | D95–D97 | `finish+post_w-panel .. finish+post_w` | `panel .. panel+return_depth` | `desk_top .. head` |
| `p20-donus-sag` | D98–D100 | `width-finish-post_w .. width-finish-post_w+panel` | `panel .. panel+return_depth` | `desk_top .. head` |
| `p21-arka-dikme-1` | D101–D103 | `0*rear_pitch .. 0*rear_pitch+rear_stud` | `depth+panel .. rear_end` | `panel .. head` |
| `p22-arka-dikme-2` | D104–D106 | `1*rear_pitch .. 1*rear_pitch+rear_stud` | `depth+panel .. rear_end` | `panel .. head` |
| `p23-arka-dikme-3` | D107–D109 | `2*rear_pitch .. 2*rear_pitch+rear_stud` | `depth+panel .. rear_end` | `panel .. head` |
| `p24-arka-dikme-4` | D110–D112 | `3*rear_pitch .. 3*rear_pitch+rear_stud` | `depth+panel .. rear_end` | `panel .. head` |
| `p25-arka-dikme-5` | D113–D115 | `4*rear_pitch .. 4*rear_pitch+rear_stud` | `depth+panel .. rear_end` | `panel .. head` |
| `p26-arka-alt-1` | D116–D118 | `0*rear_pitch+rear_stud .. 1*rear_pitch` | `depth+panel .. rear_end` | `panel .. panel+rail_h` |
| `p27-arka-alt-2` | D119–D121 | `1*rear_pitch+rear_stud .. 2*rear_pitch` | `depth+panel .. rear_end` | `panel .. panel+rail_h` |
| `p28-arka-alt-3` | D122–D124 | `2*rear_pitch+rear_stud .. 3*rear_pitch` | `depth+panel .. rear_end` | `panel .. panel+rail_h` |
| `p29-arka-alt-4` | D125–D127 | `3*rear_pitch+rear_stud .. 4*rear_pitch` | `depth+panel .. rear_end` | `panel .. panel+rail_h` |
| `p30-arka-orta-1` | D128–D130 | `0*rear_pitch+rear_stud .. 1*rear_pitch` | `depth+panel .. rear_end` | `rail_step-rail_h/2 .. rail_step+rail_h/2` |
| `p31-arka-orta-2` | D131–D133 | `1*rear_pitch+rear_stud .. 2*rear_pitch` | `depth+panel .. rear_end` | `rail_step-rail_h/2 .. rail_step+rail_h/2` |
| `p32-arka-orta-3` | D134–D136 | `2*rear_pitch+rear_stud .. 3*rear_pitch` | `depth+panel .. rear_end` | `rail_step-rail_h/2 .. rail_step+rail_h/2` |
| `p33-arka-orta-4` | D137–D139 | `3*rear_pitch+rear_stud .. 4*rear_pitch` | `depth+panel .. rear_end` | `rail_step-rail_h/2 .. rail_step+rail_h/2` |
| `p34-arka-ust-1` | D140–D142 | `0*rear_pitch+rear_stud .. 1*rear_pitch` | `depth+panel .. rear_end` | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` |
| `p35-arka-ust-2` | D143–D145 | `1*rear_pitch+rear_stud .. 2*rear_pitch` | `depth+panel .. rear_end` | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` |
| `p36-arka-ust-3` | D146–D148 | `2*rear_pitch+rear_stud .. 3*rear_pitch` | `depth+panel .. rear_end` | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` |
| `p37-arka-ust-4` | D149–D151 | `3*rear_pitch+rear_stud .. 4*rear_pitch` | `depth+panel .. rear_end` | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` |
| `p38-tavan-sol` | D152–D154 | `2*panel .. half_w` | `-overhang+2*panel .. depth+overhang-2*panel` | `head .. head+panel` |
| `p39-tavan-sag` | D155–D157 | `half_w .. width-2*panel` | `-overhang+2*panel .. depth+overhang-2*panel` | `head .. head+panel` |
| `p40-alinlik-on` | D158–D160 | `panel .. width-panel` | `-overhang+panel .. -overhang+2*panel` | `head .. height` |
| `p41-alinlik-arka` | D161–D163 | `panel .. width-panel` | `depth+overhang-2*panel .. depth+overhang-panel` | `head .. height` |
| `p42-alinlik-sol` | D164–D166 | `panel .. 2*panel` | `-overhang+2*panel .. depth+overhang-2*panel` | `head .. height` |
| `p43-alinlik-sag` | D167–D169 | `width-2*panel .. width-panel` | `-overhang+2*panel .. depth+overhang-2*panel` | `head .. height` |
| `p44-kusak-alt-on` | D170–D172 | `0 .. width` | `-overhang .. -overhang+panel` | `head .. head+trim_h` |
| `p45-kusak-alt-arka` | D173–D175 | `0 .. width` | `depth+overhang-panel .. depth+overhang` | `head .. head+trim_h` |
| `p46-kusak-alt-sol` | D176–D178 | `0 .. panel` | `-overhang+panel .. depth+overhang-panel` | `head .. head+trim_h` |
| `p47-kusak-alt-sag` | D179–D181 | `width-panel .. width` | `-overhang+panel .. depth+overhang-panel` | `head .. head+trim_h` |
| `p48-kusak-ust-on` | D182–D184 | `0 .. width` | `-overhang .. -overhang+panel` | `height-trim_h .. height` |
| `p49-kusak-ust-arka` | D185–D187 | `0 .. width` | `depth+overhang-panel .. depth+overhang` | `height-trim_h .. height` |
| `p50-kusak-ust-sol` | D188–D190 | `0 .. panel` | `-overhang+panel .. depth+overhang-panel` | `height-trim_h .. height` |
| `p51-kusak-ust-sag` | D191–D193 | `width-panel .. width` | `-overhang+panel .. depth+overhang-panel` | `height-trim_h .. height` |
| `p52-ust-enine-1` | D194–D196 | `1*width/3-panel/2 .. 1*width/3+panel/2` | `-overhang+2*panel .. depth+overhang-2*panel` | `height-cross_h .. height` |
| `p53-ust-enine-2` | D197–D199 | `2*width/3-panel/2 .. 2*width/3+panel/2` | `-overhang+2*panel .. depth+overhang-2*panel` | `height-cross_h .. height` |

### Görünüm

Renkler parçaları ekranda ayırmak için kullanıldı. Fiziksel malzeme, yoğunluk ve kütle belirlenmedi. Afiş ve perde çizim notudur.

| Görünüm | Renk | Parça numaraları |
|---|---|---|
| Petrol yeşili | `#176562` | P7–P8, P40–P43 |
| Kırık beyaz | `#F3EAD6` | P44–P51 |
| Koyu ceviz | `#92603F` | P1–P2, P14–P16 |
| Bal meşe | `#CB9059` | P3–P4, P17–P37, P52–P53 |
| Açık huş | `#E1BC89` | P5–P6, P9–P13, P38–P39 |

### Yeniden üretim

Çalıştırılan tam kod [bilet-gisesi-r1.py](bilet-gisesi-r1.py) dosyasındadır. Bu betik ile [nominals.json](nominals.json) aynı klasörde tutulur. Python 3.11 ve üstü ile SolidCraft CLI 0.59.0 gerekir. Betiğin bulunduğu klasörde şu komut yeniden üretim kopyası oluşturur.

```sh
python -X utf8 bilet-gisesi-r1.py
```

İlk kayıt için kullanılan komut `python -X utf8 bilet-gisesi-r1.py --source --snapshots` idi. Bu seçenek, betiğin yanına yalnız ilk kurulumda dosya ekler ve mevcut modelin üzerine yazmayı reddeder. Varsayılan çağrı her seferinde `tmp/model/` altında yeni bir alt klasörde çalışır.

Windows CP1252 ortamında yönlendirilmiş çıktıda Türkçe yazım hatası saptandı. Konsol çıktısı UTF-8 olarak ayarlandı. Geometri kodu ve .sc dosyası değişmedi. Varsayılan çağrı `python bilet-gisesi-r1.py` ile yeniden sınandı. 53 gövdeye ait sınırlar, hacim toplamı ve temas sonuçları ilk kayıttaki değerlerle aynı çıktı.

| Dosya | SHA-256 |
|---|---|
| bilet-gisesi-r1.sc | `3b295ce3c5c7896d3bb477b27cd8dd08a22498595a631e8c5f73e65bc8bb86c4` |
| bilet-gisesi-r1.py | `b76ef149640838cb9c9802609267073c0ac2fc1b1194434e307a3aee40611778` |
| nominals.json | `fc7060976ffd0450284a650844ce2543f9b6b0344471ed15b780a32d46811570` |
