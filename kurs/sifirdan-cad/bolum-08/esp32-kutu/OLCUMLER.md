# ESP32 Feather V2 · R2 ölçüm raporu

[Proje ve baskı dosyaları](https://github.com/TurkisiEngineering/turkisi-cad-hub/tree/main/kurs/sifirdan-cad/bolum-08/esp32-kutu) · [Ölçülen model](esp32-kutu-r2.sc)

SolidCraft 0.59.0 ile 31 Aralık 2026 tarihinde ölçüldü. B, L ve PCB sırasıyla alt gövde, kapak ve kart yüzlerine işaret eder. Grup içindeki tekrarlı ölçüler ayrı ayrı denetlendi. Tabloda aynı ölçülerin ilki, ana duvar ile vida omuzlarının en küçük değeri gösterilir. Sonuçlar yuvarlamadan önce hesaplandı. Toleranslar sayısal modeli denetlemek içindir. Gerçek PETG baskının ölçüleri ayrıca sınanmalıdır.

## Şartname karşılaştırması

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Ana cidar | 2.00 | ±0.01 | 2.00 | 0.00 | mm | GEÇTİ | SolidCraft düz cidarlar, iki parçada ±X ve ±Y yönlerinde sekiz paralel yüz çifti, en ince |
| D2 | Kenar payı −X | 0.50 | ±0.01 | 0.50 | 0.00 | mm | GEÇTİ | SolidCraft eval Board bbox ve B35 iç düzlemi arası |
| D3 | Kenar payı +X | 0.50 | ±0.01 | 0.50 | 0.00 | mm | GEÇTİ | SolidCraft eval Board bbox ve B25 iç düzlemi arası |
| D4 | Kenar payı −Y | 0.50 | ±0.01 | 0.50 | 0.00 | mm | GEÇTİ | SolidCraft eval Board bbox ve B27 iç düzlemi arası |
| D5 | Kenar payı +Y | 0.50 | ±0.01 | 0.50 | 0.00 | mm | GEÇTİ | SolidCraft eval Board bbox ve B30 iç düzlemi arası |
| D6 | Kılavuz payı −X alt | 0.25 | ±0.01 | 0.25 | 0.00 | mm | GEÇTİ | SolidCraft L50 dil dışı ile B35 iç düzlemi arası |
| D7 | Kılavuz payı −X üst | 0.25 | ±0.01 | 0.25 | 0.00 | mm | GEÇTİ | SolidCraft L45 dil dışı ile B35 iç düzlemi arası |
| D8 | Kılavuz payı +X | 0.25 | ±0.01 | 0.25 | 0.00 | mm | GEÇTİ | SolidCraft L53 dil dışı ile B25 iç düzlemi arası |
| D9 | Kılavuz payı −Y | 0.25 | ±0.01 | 0.25 | 0.00 | mm | GEÇTİ | SolidCraft L66 dil dışı ile B27 iç düzlemi arası |
| D10 | Kılavuz payı +Y | 0.25 | ±0.01 | 0.25 | 0.00 | mm | GEÇTİ | SolidCraft L59 dil dışı ile B30 iç düzlemi arası |
| D11 | Kart altı | 1.30 | ±0.01 | 1.30 | 0.00 | mm | GEÇTİ | SolidCraft eval Board altı eksi B24 |
| D12 | Taban | 3.20 | ±0.01 | 3.20 | 0.00 | mm | GEÇTİ | SolidCraft B24 ve B14 düzlemleri arası |
| D13 | Kapak tablası | 2.20 | ±0.01 | 2.20 | 0.00 | mm | GEÇTİ | SolidCraft L4 ve L1 düzlemleri arası |
| D14 | İç tavan Z | 8.40 | ±0.01 | 8.40 | 0.00 | mm | GEÇTİ | SolidCraft L1 düzlemi Z |
| D15 | Ayrım Z | 4.995 | ±0.01 | 5.00 | 0.00 | mm | GEÇTİ | SolidCraft B34 ve L21 eşleşen düzlemlerin Z kotu |
| D16 | Üst boşluk | 2.03 | ±0.01 | 2.03 | 0.00 | mm | GEÇTİ | SolidCraft L1 eksi eval JSTPH2_BATT (3) üst kotu |
| D17 | Dış yarıçap | 5.04 | ±0.01 | 5.04 | 0.00 | mm | GEÇTİ | SolidCraft B8 silindir yarıçapı, iki gövdede sekiz köşe karşılaştırıldı |
| D18 | İç yarıçap | 3.04 | ±0.01 | 3.04 | 0.00 | mm | GEÇTİ | SolidCraft B23 silindir yarıçapı, iki gövdede sekiz köşe karşılaştırıldı |
| D19 | Alt dış pah | 0.80 | ±0.01 | 0.80 | 0.00 | mm | GEÇTİ | SolidCraft Base [13, 15, 16, 20] pah yüzleri, 45° normal ve köşe Z farkları |
| D20 | Alt ayrım pahı | 0.35 | ±0.01 | 0.35 | 0.00 | mm | GEÇTİ | SolidCraft Base [1, 3, 6, 31, 32] pah yüzleri, 45° normal ve köşe Z farkları |
| D21 | Üst dış pah | 0.80 | ±0.01 | 0.80 | 0.00 | mm | GEÇTİ | SolidCraft Lid [7, 9, 11, 13] pah yüzleri, 45° normal ve köşe Z farkları |
| D22 | Üst ayrım pahı | 0.35 | ±0.01 | 0.35 | 0.00 | mm | GEÇTİ | SolidCraft Lid [22, 24, 26, 32, 33] pah yüzleri, 45° normal ve köşe Z farkları |
| D23 | USB açıklığı Y | 13.40 | ±0.01 | 13.40 | 0.00 | mm | GEÇTİ | SolidCraft B36–B37 ve L34–L20 açıklıkları, Y farkı |
| D24 | USB açıklığı Z | 8.40 | ±0.01 | 8.40 | 0.00 | mm | GEÇTİ | SolidCraft L19 üst eşiği eksi B38 alt eşiği |
| D25 | USB ekseni Y | 11.415818 | ±0.01 | 11.42 | 0.00 | mm | GEÇTİ | SolidCraft B36–B37 ve L34–L20 yanaklarının Y ortası |
| D26 | USB ekseni Z | 3.195 | ±0.01 | 3.19 | 0.00 | mm | GEÇTİ | SolidCraft L19 ve B38 eşiklerinin Z ortası |
| D27 | Düğme delikleri | 2 | 0 | 2 | 0 | adet | GEÇTİ | SolidCraft L1 iç yüzden tam daire silindir ve koniyle L4 dışına ulaşan delikler |
| D28 | RESET Ø | 2.60 | ±0.01 | 2.60 | 0.00 | mm | GEÇTİ | SolidCraft L2 silindir yarıçapı × 2 |
| D29 | RESET X | 11.748 | ±0.01 | 11.75 | 0.00 | mm | GEÇTİ | SolidCraft L2 silindir ekseni X |
| D30 | RESET Y | 6.35 | ±0.01 | 6.35 | 0.00 | mm | GEÇTİ | SolidCraft L2 silindir ekseni Y |
| D31 | RESET pah | 0.60 | ±0.01 | 0.60 | 0.00 | mm | GEÇTİ | SolidCraft L3 konisi, 45° yarı açı ve iki çember merkezi Z farkı |
| D32 | SW38 Ø | 2.60 | ±0.01 | 2.60 | 0.00 | mm | GEÇTİ | SolidCraft L0 silindir yarıçapı × 2 |
| D33 | SW38 X | 26.226 | ±0.01 | 26.23 | 0.00 | mm | GEÇTİ | SolidCraft L0 silindir ekseni X |
| D34 | SW38 Y | 6.35 | ±0.01 | 6.35 | 0.00 | mm | GEÇTİ | SolidCraft L0 silindir ekseni Y |
| D35 | SW38 pah | 0.60 | ±0.01 | 0.60 | 0.00 | mm | GEÇTİ | SolidCraft L5 konisi, 45° yarı açı ve iki çember merkezi Z farkı |
| D36 | Bağlantı sayısı | 4 | 0 | 4 | 0 | adet | GEÇTİ | SolidCraft B24 üzerindeki dairesel ayaklar, geçiş, yuva ve L1 kuleleri ile tek tek eşleştirildi |
| D37 | A grubu X | 2.54 | ±0.01 | 2.54 | 0.00 | mm | GEÇTİ | SolidCraft B39, B47, B49, L80, L82, PCB135 silindir eksenleri X, ilk yüz değeri |
| D38 | A grubu Y | 2.54 | ±0.01 | 2.54 | 0.00 | mm | GEÇTİ | SolidCraft B39, B47, B49, L80, L82, PCB135 silindir eksenleri Y, ilk yüz değeri |
| D39 | A ayak Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B39 silindir yarıçapı × 2 |
| D40 | A geçiş Ø | 2.40 | ±0.01 | 2.40 | 0.00 | mm | GEÇTİ | SolidCraft B47 silindir yarıçapı × 2 |
| D41 | A baş yuvası Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B49 silindir yarıçapı × 2 |
| D42 | A yuva derinliği | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft B48 baş omzu ile B14 alt yüz arası |
| D43 | A kule Ø | 4.00 | ±0.01 | 4.00 | 0.00 | mm | GEÇTİ | SolidCraft L80 silindir yarıçapı × 2 |
| D44 | A ön delik Ø | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L82 silindir yarıçapı × 2 |
| D45 | B grubu X | 2.54 | ±0.01 | 2.54 | 0.00 | mm | GEÇTİ | SolidCraft B41, B50, B52, L76, L78, PCB23 silindir eksenleri X, ilk yüz değeri |
| D46 | B grubu Y | 20.32 | ±0.01 | 20.32 | 0.00 | mm | GEÇTİ | SolidCraft B41, B50, B52, L76, L78, PCB23 silindir eksenleri Y, ilk yüz değeri |
| D47 | B ayak Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B41 silindir yarıçapı × 2 |
| D48 | B geçiş Ø | 2.40 | ±0.01 | 2.40 | 0.00 | mm | GEÇTİ | SolidCraft B50 silindir yarıçapı × 2 |
| D49 | B baş yuvası Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B52 silindir yarıçapı × 2 |
| D50 | B yuva derinliği | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft B51 baş omzu ile B14 alt yüz arası |
| D51 | B kule Ø | 4.00 | ±0.01 | 4.00 | 0.00 | mm | GEÇTİ | SolidCraft L76 silindir yarıçapı × 2 |
| D52 | B ön delik Ø | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L78 silindir yarıçapı × 2 |
| D53 | C grubu X | 48.26 | ±0.01 | 48.26 | 0.00 | mm | GEÇTİ | SolidCraft B43, B53, B55, L72, L74, PCB160 silindir eksenleri X, ilk yüz değeri |
| D54 | C grubu Y | 2.54 | ±0.01 | 2.54 | 0.00 | mm | GEÇTİ | SolidCraft B43, B53, B55, L72, L74, PCB160 silindir eksenleri Y, ilk yüz değeri |
| D55 | C ayak Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B43 silindir yarıçapı × 2 |
| D56 | C geçiş Ø | 2.40 | ±0.01 | 2.40 | 0.00 | mm | GEÇTİ | SolidCraft B53 silindir yarıçapı × 2 |
| D57 | C baş yuvası Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B55 silindir yarıçapı × 2 |
| D58 | C yuva derinliği | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft B54 baş omzu ile B14 alt yüz arası |
| D59 | C kule Ø | 4.00 | ±0.01 | 4.00 | 0.00 | mm | GEÇTİ | SolidCraft L72 silindir yarıçapı × 2 |
| D60 | C ön delik Ø | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L74 silindir yarıçapı × 2 |
| D61 | D grubu X | 48.26 | ±0.01 | 48.26 | 0.00 | mm | GEÇTİ | SolidCraft B45, B56, B58, L68, L70, PCB159 silindir eksenleri X, ilk yüz değeri |
| D62 | D grubu Y | 20.32 | ±0.01 | 20.32 | 0.00 | mm | GEÇTİ | SolidCraft B45, B56, B58, L68, L70, PCB159 silindir eksenleri Y, ilk yüz değeri |
| D63 | D ayak Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B45 silindir yarıçapı × 2 |
| D64 | D geçiş Ø | 2.40 | ±0.01 | 2.40 | 0.00 | mm | GEÇTİ | SolidCraft B56 silindir yarıçapı × 2 |
| D65 | D baş yuvası Ø | 4.80 | ±0.01 | 4.80 | 0.00 | mm | GEÇTİ | SolidCraft B58 silindir yarıçapı × 2 |
| D66 | D yuva derinliği | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft B57 baş omzu ile B14 alt yüz arası |
| D67 | D kule Ø | 4.00 | ±0.01 | 4.00 | 0.00 | mm | GEÇTİ | SolidCraft L68 silindir yarıçapı × 2 |
| D68 | D ön delik Ø | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L70 silindir yarıçapı × 2 |
| D69 | Ayak Z | -1.30..0 | ±0.01 | -1.30..0.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft Dört ayakta alt ve üst daire merkezlerinin Z kotları, ilk çift |
| D70 | Kule ve pilot Z | 1.57..8.40 | ±0.01 | 1.57..8.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft Dört kule ve dört pilotta iki sınır çemberinin Z kotları, ilk çift |
| D71 | Kılavuz adedi | 5 | 0 | 5 | 0 | adet | GEÇTİ | SolidCraft L21 altındaki dikdörtgen uçlardan L1’e uzanan dört yan yüzlü dil grupları |
| D72 | Kılavuz Z | 3.495..8.40 | ±0.01 | 3.50..8.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft Beş dilin yirmi yan yüzündeki köşe Z sınırları, ilk çift |
| D73 | −Y dil X | 18..42 | ±0.01 | 18.00..42.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L63 ve L65 düzlemlerinin X kotları |
| D74 | −Y dil Y | -0.25..1.25 | ±0.01 | -0.25..1.25 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L64 ve L66 düzlemlerinin Y kotları |
| D75 | +Y dil X | 18..42 | ±0.01 | 18.00..42.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L58 ve L60 düzlemlerinin X kotları |
| D76 | +Y dil Y | 21.61..23.11 | ±0.01 | 21.61..23.11 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L59 ve L61 düzlemlerinin Y kotları |
| D77 | +X dil X | 49.55..51.05 | ±0.01 | 49.55..51.05 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L53 ve L55 düzlemlerinin X kotları |
| D78 | +X dil Y | 6..17 | ±0.01 | 6.00..17.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L54 ve L56 düzlemlerinin Y kotları |
| D79 | −X alt dil X | -0.25..0.95 | ±0.01 | -0.25..0.95 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L48 ve L50 düzlemlerinin X kotları |
| D80 | −X alt dil Y | 4.15..5.65 | ±0.01 | 4.15..5.65 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L49 ve L51 düzlemlerinin Y kotları |
| D81 | −X üst dil X | -0.25..0.95 | ±0.01 | -0.25..0.95 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L43 ve L45 düzlemlerinin X kotları |
| D82 | −X üst dil Y | 17.21..18.71 | ±0.01 | 17.21..18.71 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft L44 ve L46 düzlemlerinin Y kotları |
| D83 | Hava yarığı adedi | 5 | 0 | 5 | 0 | adet | GEÇTİ | SolidCraft L1 ve L4 arasında iki düz kenar ve iki yarım daire içeren kapalı çevrimler |
| D84 | Yarık 1 X | 33 | ±0.01 | 33.00 | 0.00 | mm | GEÇTİ | SolidCraft L86, L88, L87 silindirlerinin ortak X değeri |
| D85 | Yarık 1 Y | 11.43 | ±0.01 | 11.43 | 0.00 | mm | GEÇTİ | SolidCraft L86, L88, L87 iki uç yay merkezi Y ortalaması |
| D86 | Yarık 1 en | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L86, L88, L87 yarıçap × 2, L84 ve L85 arasıyla kontrol |
| D87 | Yarık 1 boy | 6 | ±0.01 | 6.00 | 0.00 | mm | GEÇTİ | SolidCraft L86, L88, L87 merkezlerin Y farkı + iki uç yarıçapı |
| D88 | Yarık 2 X | 36.5 | ±0.01 | 36.50 | 0.00 | mm | GEÇTİ | SolidCraft L91, L92, L93 silindirlerinin ortak X değeri |
| D89 | Yarık 2 Y | 11.43 | ±0.01 | 11.43 | 0.00 | mm | GEÇTİ | SolidCraft L91, L92, L93 iki uç yay merkezi Y ortalaması |
| D90 | Yarık 2 en | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L91, L92, L93 yarıçap × 2, L89 ve L90 arasıyla kontrol |
| D91 | Yarık 2 boy | 9 | ±0.01 | 9.00 | 0.00 | mm | GEÇTİ | SolidCraft L91, L92, L93 merkezlerin Y farkı + iki uç yarıçapı |
| D92 | Yarık 3 X | 40 | ±0.01 | 40.00 | 0.00 | mm | GEÇTİ | SolidCraft L96, L97, L98 silindirlerinin ortak X değeri |
| D93 | Yarık 3 Y | 11.43 | ±0.01 | 11.43 | 0.00 | mm | GEÇTİ | SolidCraft L96, L97, L98 iki uç yay merkezi Y ortalaması |
| D94 | Yarık 3 en | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L96, L97, L98 yarıçap × 2, L94 ve L95 arasıyla kontrol |
| D95 | Yarık 3 boy | 12 | ±0.01 | 12.00 | 0.00 | mm | GEÇTİ | SolidCraft L96, L97, L98 merkezlerin Y farkı + iki uç yarıçapı |
| D96 | Yarık 4 X | 43.5 | ±0.01 | 43.50 | 0.00 | mm | GEÇTİ | SolidCraft L101, L102, L103 silindirlerinin ortak X değeri |
| D97 | Yarık 4 Y | 11.43 | ±0.01 | 11.43 | 0.00 | mm | GEÇTİ | SolidCraft L101, L102, L103 iki uç yay merkezi Y ortalaması |
| D98 | Yarık 4 en | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L101, L102, L103 yarıçap × 2, L99 ve L100 arasıyla kontrol |
| D99 | Yarık 4 boy | 9 | ±0.01 | 9.00 | 0.00 | mm | GEÇTİ | SolidCraft L101, L102, L103 merkezlerin Y farkı + iki uç yarıçapı |
| D100 | Yarık 5 X | 47 | ±0.01 | 47.00 | 0.00 | mm | GEÇTİ | SolidCraft L106, L107, L108 silindirlerinin ortak X değeri |
| D101 | Yarık 5 Y | 11.43 | ±0.01 | 11.43 | 0.00 | mm | GEÇTİ | SolidCraft L106, L107, L108 iki uç yay merkezi Y ortalaması |
| D102 | Yarık 5 en | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft L106, L107, L108 yarıçap × 2, L104 ve L105 arasıyla kontrol |
| D103 | Yarık 5 boy | 6 | ±0.01 | 6.00 | 0.00 | mm | GEÇTİ | SolidCraft L106, L107, L108 merkezlerin Y farkı + iki uç yarıçapı |
| D104 | Ayak ile taban birleşiminde en küçük omuz eti | 1.60 | ±0.01 | 1.60 | 0.00 | mm | GEÇTİ | SolidCraft B24 iç tabanından B48, B51, B54, B57 omuzlarına Z farklarının en küçüğü, D12 eksi her yuva derinliğiyle kontrol |
| V0 | Plastik katı sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | SolidCraft eval, tek kabuklu kapalı gövdeler |
| V1 | Toplam plastik hacmi | 11387.370568 | ±0.05 | 11387.4 | 0.0 | mm³ | GEÇTİ | SolidCraft eval, Base ve Lid volume_mm3 toplamı |
| V2 | X sınırları | -2.50..53.30 | ±0.01 | -2.50..53.30 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft eval, iki bbox için en küçük ve en büyük X |
| V3 | Y sınırları | -2.50..25.36 | ±0.01 | -2.50..25.36 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft eval, iki bbox için en küçük ve en büyük Y |
| V4 | Z sınırları | -4.50..10.60 | ±0.01 | -4.50..10.60 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft eval, iki bbox için en küçük ve en büyük Z |
| V5 | Geçerlilik | 1 | 0 | 1 | 0 | adet | GEÇTİ | SolidCraft eval, SMLib kapalı tek kabuk, pozitif hacim, geometri ve işlem tanıları |

Sonuç: 110 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

## D104 · Dört taşıyıcı omuz

Dört vida yuvası ayrı ölçüldü. Doğrudan ölçümde iç taban ve vida başı omzunun Z koordinatları çıkarıldı. Taban kalınlığından yuva derinliğini çıkararak ve silindirlerin sınır çemberlerini ölçerek aynı dört değer tekrar kontrol edildi. D104 için doğrudan ölçümlerin en küçüğü kullanıldı.

| Grup | Omuz yüzü | B24 iç taban Z (mm) | Omuz Z (mm) | Et (mm) | Çapraz kontrol | Farktan et (mm) | Çemberlerden et (mm) | Sonuç |
|---|---|---|---|---|---|---|---|---|
| A | B48 | -1.30 | -2.90 | 1.60 | D12 − D42 | 1.60 | 1.60 | GEÇTİ |
| B | B51 | -1.30 | -2.90 | 1.60 | D12 − D50 | 1.60 | 1.60 | GEÇTİ |
| C | B54 | -1.30 | -2.90 | 1.60 | D12 − D58 | 1.60 | 1.60 | GEÇTİ |
| D | B57 | -1.30 | -2.90 | 1.60 | D12 − D66 | 1.60 | 1.60 | GEÇTİ |

## Kaynak kartla eşleşme

Kaynak STEP’te 148 kapalı gövde ölçüldü. Her grupta ayak, geçiş, vida başı yuvası, kule ve pilotun XY ekseni PCB deliğiyle karşılaştırıldı. En büyük düzlemsel merkez sapması aşağıda gösterilmiştir.

| Konum | PCB yüzü | Delik çapı (mm) | X (mm) | Y (mm) | En büyük eksen sapması (mm) |
|---|---|---|---|---|---|
| A | PCB135 | 2.50 | 2.54 | 2.54 | 2.22e-15 |
| B | PCB23 | 2.50 | 2.54 | 20.32 | 5.35e-15 |
| C | PCB160 | 2.54 | 48.26 | 2.54 | 1.15e-14 |
| D | PCB159 | 2.54 | 48.26 | 20.32 | 7.94e-15 |

USB-C girişindeki dış silindir eksenlerinden Y=11.415818 ve Z=3.195000 mm bulundu. Pencere merkeziyle YZ uzaklığı 2.51e-15 mm ölçüldü. Kartın KMR2 basma yüzleri ve kapak geçişleri arasındaki XY eksen sapmaları RESET için 0.00e+00 mm, SW38 için 1.07e-14 mm.
