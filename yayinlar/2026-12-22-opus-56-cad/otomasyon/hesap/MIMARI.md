# MIMARI · opus56-mechanical-automation (ilk tasarım taslağı)

> **Not:** Bu dosya ilk tahrik taslağını anlatır, r6 modelini değil. Modelde kayış HTD8M 36:72'dir. Değişiklikler [YAPILAN_DEGISIKLIKLER.md](../raporlar/YAPILAN_DEGISIKLIKLER.md), geçerli sayılar [GUNCEL_HESAP.md](../raporlar/GUNCEL_HESAP.md) dosyasındadır.

mm, derece, N. Z yukarı, zemin Z=0, orijin tabla ekseni. Ana mil +X etrafında +θ döner, 30 dev/dk, 1 tur = 1 çevrim = 2 s.

## Güç yolu
4 kutuplu AC motor (1350 dev/dk varsayım) + eksenel helis redüktör i=7,5 → 180 dev/dk (eksen X, y=-150, z=110)
→ HTD5M kayış 20:40 (15 mm geniş, x=-255 düzlemi, eksen aralığı ~174,6, ayarlı yarıklı motor plakası) → ara mil Ø20 (y=20, z=150)
→ düz dişli m2 z20:z60, genişlik 20 (a=80) → ana kam mili Ø30 (y=100, z=150, x -232..302, yatak x=-225, -154, 120, 290; 6006) = 30 dev/dk.
Ana mil → 1:1 çapraz helis dişli (mn=2, z=16, β=45° sol/sol, a=45,2548, genişlik 20, x=83,68) → dik Cenevre mili Ø20 (83,684; 54,745), 2x6004 (z=100..112, 207..219).
Cenevre: C=100, pim yarıçapı 50, makara Ø16, 6 yarık, çark R=86,60, kilit R=37,9, çark kalınlığı 12. Tabla mili Ø45/Ø24, 2x6009 (z=278..294, 304..320).
Döner takım: alüminyum tabla Ø270x15, 6 yuva (Ø50/Ø60, ~0,2 kg), 6 parça (çelik Ø40/Ø20x20), istasyon yarıçapı 100, çelik çark Ø173x12 ve mil.

## Kamlar (hepsi ana milde, 12 mm kalın, temel daire R56, makara Ø24, a=60 mm makara kolu, yay kapamalı)
Üst pivot mili Ø20 (y=180, z=205): pres (x=-87/-100), burç itici (-38/-50), kaldırıcı (38/50), salınım (183/170), kavrayıcı (200/213,1), kaldırma (228/240).
Alt pivot mili (y=180, z=95): platform (12/0). Öteleme takipçili: tahliye itici (x=148) ve parça ayırıcı (x=262), ön pivot (y=-230, z=95), alt kol 55, üst kol 326 ve 294,5.
Çıkış kolları: kaldırma, kavrayıcı ve platform kolu 180 mm; kaldırıcı 266,6; salınım 140 (yukarı); burç 229 (yukarı); pres arka kol 85.

## Mekanizmalar
Robot: kolon Ø25 (213,137; 0), kol yarıçapı 113,137, kaldırılan kütle ~3,5 kg (varsayım), kremayer m2 + pinyon z24 (r=24, strok 37,7), dönen atalet ~0,03 kg·m² (varsayım, hesapla).
Kavrayıcı: orta çubuk Ø12, 8 mm dikey strok → 45° yarık → radyal çubuk 8 mm → eğik yarık (5/8) → çene başına 5 mm. Yay kapatır, kam açar. Kavrama kuvveti hedefi 60 N, V çeneler 120°.
Pres: toggle 55+55, α 47,1°→3°, koç kütlesi ~1,2 kg, kuvvet son 15 mm'de geçme boyuyla doğrusal artıp 1500 N olur; çekme çubuğu zinciri kinematik.py içinde. Pimler Ø12 (çift kesme), O-çerçeve 2x10 mm sac, örs tabla altında.
Üst platform (y=0 merkez çubuğu Ø20, strok 32, ~2,5 kg): S2 pilot, S3 zımba, S5 yaylı prob.
Magazin: 8 parça (0,148 kg/adet), sürgü 65 mm; burç magazini 8+ burç, itici 45 mm. Tahliye: kaldırıcı 39,5 mm, itici 62 mm.

## Malzeme varsayımları
Miller C45 (Re 370 MPa), pimler 100Cr6/16MnCr5 sert (izin verilen kesme 120 MPa), kam 42CrMo4 nitrürlü (izin verilen Hertz 1200 MPa), sac S235 (235 MPa).
