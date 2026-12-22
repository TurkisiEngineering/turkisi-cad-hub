# Opus 5.6 ile canlı CAD testi

**22 Aralık 2026** · [Yayını izle](https://www.youtube.com/watch?v=BYmoY9qsriU) · [turkisi-cad-agent](https://github.com/TurkisiEngineering/turkisi-cad-agent) · [Tüm yayınlar](../README.md)

Krank çeyrek tur döndüğünde piston strokun ortasını 3,175 mm geçmişti. Robot tutucuda çeneler 60 mm’den 20 mm’ye kapanırken kavrama merkezi yerinde kaldı. Bu iki sonucu, hareketi oluşturan montajlarla ve CAD ölçümleriyle birlikte inceleyebilirsiniz.

| [Pistonlu pompa](pompa/) | [Robot tutucu](tutucu/) |
|---|---|
| ![Krank ve biyel](pompa/opus56-pompa-r1.gif) | ![Simetrik çeneler](tutucu/opus56-tutucu-r1.gif) |
| [Altı istasyonlu burç montaj makinesi](otomasyon/) | [Dört kanatlı yusufçuk](yusufcuk/) |
| ![Robot, döner tabla ve pres](otomasyon/gorseller/genel.gif) | ![Ön ve arka kanatların hareketi](yusufcuk/cad/r1/yusufcuk-hareket.gif) |

## Modeller ve sonuçlar

| Proje | Nereden başlamalı? |
|---|---|
| [Pistonlu pompa tahriki](pompa/) | [Kaynak](pompa/opus56-pompa-r1.sc) · [STEP](pompa/opus56-pompa-r1.step) · [50 mm strokun ölçümü](pompa/OLCUM.md) |
| [Simetrik robot tutucu](tutucu/) | [Kaynak](tutucu/opus56-tutucu-r1.sc) · [STEP](tutucu/opus56-tutucu-r1.step) · [Çene girişim testi](tutucu/GIRISIM.md) |
| [Burç montaj makinesi](otomasyon/) | [Ana STEP](otomasyon/opus56-mechanical-automation-r1.step) · [13 alt montaj](otomasyon/alt_montajlar/) · [Dokuz GIF](otomasyon/gorseller/) · [Açık tasarım konuları](otomasyon/raporlar/EKSIKLER.md) |
| [Yusufçuk B1](yusufcuk/) | [15 katılı montaj](yusufcuk/cad/r1/montaj.step) · [Dört fazın hareket verileri](yusufcuk/solver/) · [Ölçümler](yusufcuk/rapor/r1/b1_olcum.csv) |
| [ReCADBench Open](recadbench-open/) | [10 parçalık özgün gönderim ZIP’i](recadbench-open/submission.zip) · [Nokta bulutu ve STEP karşılaştırması](recadbench-open/recadbench-opus56.mp4) |
| [P26 İğne valf](../2026-12-22-p26-igne-valf/) | [Claude 3D Builds kaynakları](../2026-12-22-p26-igne-valf/kaynak/) · [Montaj ve kesit videosu](../2026-12-22-p26-igne-valf/P26-Igne-Valf.mp4) |

## Dosyaları açarken

SolidCraft’ta parametreleri ve hareket etütlerini incelemek için `.sc` dosyasını açın. Diğer CAD uygulamalarında geometri için STEP’i kullanın. P26’nın düzenlenebilir kaynakları kendi klasöründe Partdown biçimindedir.

Burç makinesinde geometrik ve kinematik sonuçlar verildi. Üretim ve yük doğrulaması açık. Yusufçuk B1’de kanat hareketi mafsallara tanımlanmıştır. Uçuş ve CFD deneyi yapılmadı. ReCADBench’in on parçalık gönderimi format kontrolünü geçti. Dokuz parça bağımsız incelemede onaylandı, termoblokta iki düzeltme açık kaldı.
