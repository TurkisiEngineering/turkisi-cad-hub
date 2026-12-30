# DUOTAKT ONE · Rotorsuz sıvı soğutma pompası

**Türkişi Engineering · SolidCraft · 30 Aralık 2026**

<a href="gorsel/film.mp4">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/patlatma.jpg">
    <img src="gorsel/patlatma.gif" alt="Pompanın kapakları, valf plakaları, yayları ve çelik çanakları ayrılıp yeniden birleşiyor" width="100%">
  </picture>
</a>

[20 saniyelik filmi aç](gorsel/film.mp4) · [SolidCraft dosyasını indir](cad/pompa.sc?raw=true) · [Kızak ve braketli montajı indir](cad/pompa-kizakli-set.sc?raw=true)

Oyuncu bilgisayarlarının sıvı soğutma döngüsü için tasarlanmış elektromanyetik titreşimli pompa. Rotor, mil ve rulman yok. Tek sabit bobin iki çelik çanağı zıt yönde titreştiriyor, valfler akışı tek yöne çeviriyor.

> **Bu bir CAD ve render çalışmasıdır.** Prototip yapılmadı, hiçbir başarım değeri ölçülmedi. Dosyalar inceleme ve sergileme içindir, imalat onayı taşımaz.

## İçinde ne var?

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/kesit.jpg">
  <img src="gorsel/kesit.gif" alt="Kesit görünümde iki çelik çanak bakır bobinin iki yanında zıt yönde titreşiyor" width="100%">
</picture>

Kesitteki bakır renkli kareler sabit bobindir. Üstündeki ve altındaki çanaklar spiral kollu yaylara asılı durur ve aynı anda zıt yöne gider. Böylece titreşimlerinin birbirini dengelemesi amaçlanıyor. Animasyondaki strok modelden gelir, zaman yaklaşık 184 kat yavaşlatıldı.

![Motorun parçaları: spiral yaylar, çelik çanaklar ve ortada bakır bobin](gorsel/motor.jpg)

| | Değer | Dayanak |
|---|---|---|
| Dış ölçü, iki G1/4 port dahil | 62,6 × 42,0 × 18,9 mm | CAD ölçümü |
| Montaj | 23 çeşit, 52 bileşen | CAD |
| Çakışma taraması | 165 çift, beklenmeyen çakışma yok | CAD |
| Debi hedefi | 1,0 L/dk @ 15 kPa | Model, ölçülmedi |
| Giriş gücü hedefi, ışık hariç | en çok 3 W (sıvı 40 °C) | Model, ölçülmedi |

## Görseller

| | |
|:---:|:---:|
| [![Koyu zeminde pompa](gorsel/genel.jpg)](gorsel/genel.jpg) | [![Açık zeminde pompa](gorsel/genel-acik.jpg)](gorsel/genel-acik.jpg) |
| [![Işık çubuğu ve G1/4 port yakın planı](gorsel/detay.jpg)](gorsel/detay.jpg) | [![Silikon kızak ve fan deliği braketi](gorsel/kizakli.jpg)](gorsel/kizakli.jpg) |
| [![Pompa kasanın içinde, hortumlara bağlı](gorsel/kullanim.jpg)](gorsel/kullanim.jpg) | [![Patlatılmış görünüm](gorsel/patlatma.jpg)](gorsel/patlatma.jpg) |

## Nasıl yapıldı?

Parçalar ve montaj Claude ile SolidCraft'ta kuruldu, renderlar ve film Blender'da hazırlandı.

Soru ve yorumlar için: [Projelerimiz](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions/categories/projelerimiz).
