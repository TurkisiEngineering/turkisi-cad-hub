# Tutucu · 69 kontrol satırı

[Modele dön](README.md) · [Kaydedilen CAD değerleri](measured-r1.json) · [Girişim taraması](GIRISIM.md)

Taslak ölçüm tablosu yalnızca nominal geometriyi kapsar. D45 ve D46 satırlarındaki sıfır değerleri şartnamenin hedefidir. D180 sınır dışı denemedir.


### h = 30 mm (kapalı konumdan döndükten sonra)

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D11 | Pim-Ortak ekseni X, h = 30 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Ortak: gövde silindiri yüz 1 (F58:side) eksen origin X, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D12 | Pim-Ortak ekseni Y, h = 30 | 30.000000 | 30.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Ortak: gövde silindiri yüz 1 (F58:side) eksen origin Y, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D13 | Pim-Sag ekseni X, h = 30 | 40.000000 | 40.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sag: gövde silindiri yüz 1 (F63:side) eksen origin X, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D14 | Pim-Sag ekseni Y, h = 30 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sag: gövde silindiri yüz 1 (F63:side) eksen origin Y, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D15 | Pim-Sol ekseni X, h = 30 | -40.000000 | -40.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sol: gövde silindiri yüz 1 (F68:side) eksen origin X, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D16 | Pim-Sol ekseni Y, h = 30 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sol: gövde silindiri yüz 1 (F68:side) eksen origin Y, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D17 | net iç açıklık, h = 30 | 60.000000 | 60.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces: Cene-Sag yüz 6 (F31:-x) merkez X eksi Cene-Sol yüz 16 (F41:+x) merkez X, işaretli. Çapraz kontrol inspect.measure iki yüz mesafesi 59.9999999999815 mm, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D18 | açıklık merkezi X, h = 30 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces: Cene-Sag yüz 6 (F31:-x) ve Cene-Sol yüz 16 (F41:+x) merkez X ortalaması, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D19 | kavrama yüzleri arası paralellik sapması, h = 30 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces: dışa bakan normaller Cene-Sag yüz 6 (F31:-x) [-1.0, 0.0, 0.0] ve Cene-Sol yüz 16 (F41:+x) [1.0, 0.0, 0.0] arası açının 180'den farkı (atan2 ile), inspect.measure açısı 180.0, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D20 | Cene-Sag kavrama yüzü normalinin X ekseninden sapması, h = 30 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces Cene-Sag yüz 6 (F31:-x): arccos(abs(nx)/n), normal [-1.0, 0.0, 0.0], h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D21 | Cene-Sol kavrama yüzü normalinin X ekseninden sapması, h = 30 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces Cene-Sol yüz 16 (F41:+x): arccos(abs(nx)/n), normal [1.0, 0.0, 0.0], h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D181 | Cene-Sag alt yüz Z, h = 30 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 1 (F30:-z), h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D182 | Cene-Sol alt yüz Z, h = 30 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 1 (F40:-z), h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D183 | Surgu-Orta alt yüz Z, h = 30 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Surgu-Orta: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 7 (F50:-z), h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D184 | Cene-Sag araba iç uç yüzü X, h = 30 | 32.000000 | 32.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: araba iç uç yüz 8 (F30:-x) X değeri, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D185 | Cene-Sag araba dış uç yüzü X, h = 30 | 56.000000 | 56.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: araba dış uç yüz 13 (F30:+x) X değeri, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D186 | Cene-Sol araba iç uç yüzü X, h = 30 | -32.000000 | -32.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: araba iç uç yüz 12 (F40:+x) X değeri, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |
| D187 | Cene-Sol araba dış uç yüzü X, h = 30 | -56.000000 | -56.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: araba dış uç yüz 7 (F40:-x) X değeri, h = 30, önce h_close - h_open'a sürülüp dönüldükten sonra, sürücü orta-surgu ifadesi '0 mm' (eklem 0.0 mm) |

### h = 40 mm

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D22 | Pim-Ortak ekseni X, h = 40 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Ortak: gövde silindiri yüz 1 (F58:side) eksen origin X, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D23 | Pim-Ortak ekseni Y, h = 40 | 40.000000 | 40.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Ortak: gövde silindiri yüz 1 (F58:side) eksen origin Y, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D24 | Pim-Sag ekseni X, h = 40 | 30.000000 | 30.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sag: gövde silindiri yüz 1 (F63:side) eksen origin X, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D25 | Pim-Sag ekseni Y, h = 40 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sag: gövde silindiri yüz 1 (F63:side) eksen origin Y, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D26 | Pim-Sol ekseni X, h = 40 | -30.000000 | -30.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sol: gövde silindiri yüz 1 (F68:side) eksen origin X, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D27 | Pim-Sol ekseni Y, h = 40 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sol: gövde silindiri yüz 1 (F68:side) eksen origin Y, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D28 | net iç açıklık, h = 40 | 40.000000 | 40.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces: Cene-Sag yüz 6 (F31:-x) merkez X eksi Cene-Sol yüz 16 (F41:+x) merkez X, işaretli. Çapraz kontrol inspect.measure iki yüz mesafesi 40.00000000313356 mm, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D29 | açıklık merkezi X, h = 40 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces: Cene-Sag yüz 6 (F31:-x) ve Cene-Sol yüz 16 (F41:+x) merkez X ortalaması, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D30 | kavrama yüzleri arası paralellik sapması, h = 40 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces: dışa bakan normaller Cene-Sag yüz 6 (F31:-x) [-1.0, 0.0, 0.0] ve Cene-Sol yüz 16 (F41:+x) [1.0, 0.0, 0.0] arası açının 180'den farkı (atan2 ile), inspect.measure açısı 180.0, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D31 | Cene-Sag kavrama yüzü normalinin X ekseninden sapması, h = 40 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces Cene-Sag yüz 6 (F31:-x): arccos(abs(nx)/n), normal [-1.0, 0.0, 0.0], h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D32 | Cene-Sol kavrama yüzü normalinin X ekseninden sapması, h = 40 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces Cene-Sol yüz 16 (F41:+x): arccos(abs(nx)/n), normal [1.0, 0.0, 0.0], h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D188 | Cene-Sag alt yüz Z, h = 40 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 1 (F30:-z), h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D189 | Cene-Sol alt yüz Z, h = 40 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 1 (F40:-z), h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D190 | Surgu-Orta alt yüz Z, h = 40 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Surgu-Orta: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 7 (F50:-z), h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D191 | Cene-Sag araba iç uç yüzü X, h = 40 | 22.000000 | 22.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: araba iç uç yüz 8 (F30:-x) X değeri, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D192 | Cene-Sag araba dış uç yüzü X, h = 40 | 46.000000 | 46.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: araba dış uç yüz 13 (F30:+x) X değeri, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D193 | Cene-Sol araba iç uç yüzü X, h = 40 | -22.000000 | -22.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: araba iç uç yüz 12 (F40:+x) X değeri, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |
| D194 | Cene-Sol araba dış uç yüzü X, h = 40 | -46.000000 | -46.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: araba dış uç yüz 7 (F40:-x) X değeri, h = 40, sürücü orta-surgu ifadesi '40 mm - h_open' (eklem 10.0 mm) |

### h = 10√21 = 45.825757 mm

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D33 | Pim-Ortak ekseni X, h = 10√21 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Ortak: gövde silindiri yüz 1 (F58:side) eksen origin X, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D34 | Pim-Ortak ekseni Y, h = 10√21 | 45.825757 | 45.825757 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Ortak: gövde silindiri yüz 1 (F58:side) eksen origin Y, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D35 | Pim-Sag ekseni X, h = 10√21 | 20.000000 | 20.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sag: gövde silindiri yüz 1 (F63:side) eksen origin X, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D36 | Pim-Sag ekseni Y, h = 10√21 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sag: gövde silindiri yüz 1 (F63:side) eksen origin Y, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D37 | Pim-Sol ekseni X, h = 10√21 | -20.000000 | -20.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sol: gövde silindiri yüz 1 (F68:side) eksen origin X, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D38 | Pim-Sol ekseni Y, h = 10√21 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Pim-Sol: gövde silindiri yüz 1 (F68:side) eksen origin Y, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D39 | net iç açıklık, h = 10√21 | 20.000000 | 20.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces: Cene-Sag yüz 6 (F31:-x) merkez X eksi Cene-Sol yüz 16 (F41:+x) merkez X, işaretli. Çapraz kontrol inspect.measure iki yüz mesafesi 20.000000000369177 mm, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D40 | açıklık merkezi X, h = 10√21 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces: Cene-Sag yüz 6 (F31:-x) ve Cene-Sol yüz 16 (F41:+x) merkez X ortalaması, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D41 | kavrama yüzleri arası paralellik sapması, h = 10√21 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces: dışa bakan normaller Cene-Sag yüz 6 (F31:-x) [-1.0, 0.0, 0.0] ve Cene-Sol yüz 16 (F41:+x) [1.0, 0.0, 0.0] arası açının 180'den farkı (atan2 ile), inspect.measure açısı 180.0, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D42 | Cene-Sag kavrama yüzü normalinin X ekseninden sapması, h = 10√21 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces Cene-Sag yüz 6 (F31:-x): arccos(abs(nx)/n), normal [-1.0, 0.0, 0.0], h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D43 | Cene-Sol kavrama yüzü normalinin X ekseninden sapması, h = 10√21 | 0.000000 | 0.000000 | 0.000000 | ±0.10 | derece | GEÇTİ | model.faces Cene-Sol yüz 16 (F41:+x): arccos(abs(nx)/n), normal [1.0, 0.0, 0.0], h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D195 | Cene-Sag alt yüz Z, h = 10√21 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 1 (F30:-z), h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D196 | Cene-Sol alt yüz Z, h = 10√21 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 1 (F40:-z), h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D197 | Surgu-Orta alt yüz Z, h = 10√21 | 11.000000 | 11.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Surgu-Orta: -Z normalli alt yüz parçaları Z 11.0 ve 11.0, 11'den en uzak olan yüz 7 (F50:-z), h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D198 | Cene-Sag araba iç uç yüzü X, h = 10√21 | 12.000000 | 12.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: araba iç uç yüz 8 (F30:-x) X değeri, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D199 | Cene-Sag araba dış uç yüzü X, h = 10√21 | 36.000000 | 36.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: araba dış uç yüz 13 (F30:+x) X değeri, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D200 | Cene-Sol araba iç uç yüzü X, h = 10√21 | -12.000000 | -12.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: araba iç uç yüz 12 (F40:+x) X değeri, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |
| D201 | Cene-Sol araba dış uç yüzü X, h = 10√21 | -36.000000 | -36.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: araba dış uç yüz 7 (F40:-x) X değeri, h = 10√21, sürücü orta-surgu ifadesi 'h_close - h_open' (eklem 15.8257569496 mm) |

### Kullanıcının verdiği parça ölçüleri

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D1 | Kol-Sag pim merkezleri arası | 50.000000 | 50.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Kol-Sag: delik silindirleri yüz 8 (F76:side) ile yüz 9 (F77:side) eksen origin XY farkının boyu, kayıtlı duruş (sürmeden) |
| D2 | Kol-Sol pim merkezleri arası | 50.000000 | 50.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Kol-Sol: delik silindirleri yüz 8 (F83:side) ile yüz 9 (F84:side) eksen origin XY farkının boyu, kayıtlı duruş (sürmeden) |
| D3 | Cene-Sag pim ekseninden kavrama yüzüne, merkeze doğru | 10.000000 | 10.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sag: pim yuvası yüz 4 (F34:side) eksen X eksi kavrama yüzü yüz 6 (F31:-x) merkez X, merkeze doğru pozitif işaretli, kayıtlı duruş (sürmeden) |
| D4 | Cene-Sol pim ekseninden kavrama yüzüne, merkeze doğru | 10.000000 | 10.000000 | 0.000000 | ±0.10 | mm | GEÇTİ | model.faces Cene-Sol: pim yuvası yüz 4 (F44:side) eksen X eksi kavrama yüzü yüz 16 (F41:+x) merkez X, merkeze doğru pozitif işaretli, kayıtlı duruş (sürmeden) |

### Girişim taraması, serbestlik ve pozitif kontrol

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| D44 | taranan kapanış konumu sayısı | 22 | 22 | 0 | 0 | adet | GEÇTİ | Pim-Ortak ekseni model.faces ile okunan ve inspect.interference ile inspect.clearance sorguları eksiksiz biten konumların sayımı (21 eşit aralık ve h = 40) |
| D45 | çakışan konum sayısı | 0 (hedef) | 0 | 0 | 0 | adet | GEÇTİ | inspect.interference ve inspect.clearance: 22 konumda ortak hacmi 0.01 mm³ üstünde en az bir çift olan konum sayısı. Ön koşul D180 sağlandı |
| D46 | denetlenemeyen çift sayısı, 22 konumun toplamı | 0 (hedef) | 0 | 0 | 0 | adet | GEÇTİ | 22 konumun toplamı: (a) unchecked, pairs_not_checked, skipped_pairs, pairs_excluded ve (b) unchecked_count, pairs_pruned, exact false, 66 eksi pairs_checked |
| D47 | hareketli serbestlik derecesi | 1 | 1 | 0 | 0 | adet | GEÇTİ | joint.list dof: hareketli 8 örneğin her birinde 1. Kopyada yalnız orta-surgu rijitleştirilince (joint.edit type rigid) h = 30, 40 ve 10√21'de bütün örneklerin dof değeri 0, diğer 6 eklem ±5 zorlanınca moved false ve gövde kutuları değişmedi. Tek sürücü kilidiyle sıfırlanan serbestlik sayıldı |
| D180 | pozitif kontrol, h = 48'de ortak hacim | 73.442443 | 73.442442 | 0.000000 | ±1% | mm³ | GEÇTİ | geçici kopyada orta-surgu üst sınırı 48 mm - h_open ifadesine açıldı ve sürüldü, inspect.interference ortak hacim toplamı, çift: Kol-Sag ile Kol-Sol, Pim-Ortak ekseni Y 48.0 |

### Katı sayısı, hacim, sınır kutusu, geçerlilik (h = 30)

| id | büyüklük | hesap | CAD ölçümü | fark | tolerans | birim | sonuç | ölçüm yöntemi |
|---|---|---|---|---|---|---|---|---|
| V0 | katı sayısı | 12 | 12 | 0 | 0 | adet | GEÇTİ | inspect.measure: closed true ve tek kabuklu gövdelerin sayımı, kayıtlı duruş (sürmeden) |
| V1 | toplam hacim, 12 katı | 227321.888606 | 227321.888606 | 0.000000 | ±0.02% | mm³ | GEÇTİ | inspect.measure: 12 gövdenin volume_mm3 toplamı, kayıtlı duruş (sürmeden) |
| V2 | montaj sınır kutusu X, h = 30 | -72.000000..72.000000 | -72.000000..72.000000 | 0.000000 / 0.000000 | ±0.10 | mm | GEÇTİ | inspect.measure: 12 gövdenin bbox X uçları, kayıtlı duruş (sürmeden) |
| V3 | montaj sınır kutusu Y, h = 30 | -60.000000..75.000000 | -60.000000..75.000000 | 0.000000 / 0.000000 | ±0.10 | mm | GEÇTİ | inspect.measure: 12 gövdenin bbox Y uçları, kayıtlı duruş (sürmeden) |
| V4 | montaj sınır kutusu Z, h = 30 | 0.000000..44.000000 | 0.000000..44.000000 | 0.000000 / 0.000000 | ±0.10 | mm | GEÇTİ | inspect.measure: 12 gövdenin bbox Z uçları, kayıtlı duruş (sürmeden) |
| V5 | katı geçerliliği | 1 | 1 | 0 | 0 | adet | GEÇTİ | inspect.measure closed 12 gövdede true ve çekirdeğin tam denetimi (validation each_step) açıkken kopyada timeline.compute_all 0 hata, kayıtlı duruş (sürmeden) |
