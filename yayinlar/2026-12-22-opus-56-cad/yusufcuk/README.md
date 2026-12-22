# Dört kanatlı yusufçuk · B1

[← Yayının tüm projeleri](../README.md) · [SolidCraft kaynak modeli](cad/r1/model.sc) · [Montaj STEP](cad/r1/montaj.step) · [Kanatlar ve orta yüzeyler](cad/r1/) · [Ölçüm tablosu](rapor/r1/b1_olcum.csv)

Ön ve arka kanat çiftleri farklı fazlarda çırpıldığında uçların nereden geçtiğini incelemek için dört hareket çalışması hazırladık. Animasyonda arka çift, ön çiftten çeyrek çevrim önce hareket ediyor. 30 Hz test girdisi ekranda 30 kat yavaşlatılarak gösteriliyor.

![Ön ve arka kanatların çeyrek çevrim faz farkıyla hareketi](cad/r1/yusufcuk-hareket.gif)

Claude 3D Builds ile hazırlanan [Dragonfly X4](../dragonfly-x4/) aynı yayın için geliştirilen ayrı bir tasarım. X4 klasöründe etkileşimli tarayıcı uygulaması ve motorlu krank modeli bulunuyor.

## Modeli incelemek

SolidCraft'ta `model.sc` dosyasını açıp aşağıdaki çalışmalardan birini oynatın. STEP dosyaları nötr konumu taşır. Hareket kayıtları her kanadın kökünü, yönelim matrisini ve uç konumunu içerir. Çırpma ve kök dönüşü açıları eklem komutlarıdır. CAD'de ölçülmeyen açısal hız sütunları boş bırakıldı.

| Çalışma | Arka çiftin fazı | CAD kaydı |
|---|---|---|
| B1_p090 | 90° önde | [+90° CSV](solver/gerceklesen_hareket_p090.csv) |
| B1_p000 | Eş zamanlı | [0° CSV](solver/gerceklesen_hareket_p000.csv) |
| B1_p180 | Ters faz | [180° CSV](solver/gerceklesen_hareket_p180.csv) |
| B1_m090 | 90° geride | [−90° CSV](solver/gerceklesen_hareket_m090.csv) |

STEP uzunlukları milimetre, hareket kayıtları metre, saniye ve radyan cinsindedir. +X buruna, +Y sola, +Z yukarı bakar. Her çalışmada 361 kare ve her karede dört satır bulunur. Son kare çevrimi kapatır. Döngüde ilk 360 kareyi oynatın. [Bileşen tablosu](solver/bilesen_eslemesi.csv) dört kanadı, köklerini ve dosyalarını eşleştirir.

## Kontrol sonuçları

FreeCAD 26.3 ile dokuz STEP dosyasını yeniden açtık. Montaj 15 katı içeriyor. Ön kanatların her birinde 371,83 mm², arka kanatların her birinde 511,37 mm² orta yüzey alanı ölçtük. Alan ve açıklık hedefleri [biyolojik referansın 1. tablosuna](https://www.mdpi.com/2075-4450/17/5/529) dayanıyor.

Dört fazda beşer anda yapılan [80 kanat kontrolü](rapor/r1/b1_olcum.csv) uç ve hücum kenarı için 0,10 mm, yönelim için 0,10° sınırını karşıladı. [Boşluk taramasında](rapor/r1/bosluk_olcum.csv) iki kanat arasında ölçülen en küçük aralık 1,0376 mm, kanat ile gövde arasında 0,4955 mm oldu. Bu değerler taranan konumlarla sınırlıdır. [Çevrim özeti](rapor/r1/hareket_ozet.json) simetri ve kapanış farklarını verir.

**Kapsam** · B1 eklemlere tanımlanmış hareketi gösterir. Fiziksel tahrik, pasif esneme, akış çözümü, kaldırma kuvveti ve uçuş başarımı bu çalışmada doğrulanmadı.
