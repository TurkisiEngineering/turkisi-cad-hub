# CANLI GÖSTERİM · r6

r6 modeli açık SolidCraft penceresinde `Tum_makine` çalışmasıyla, `motion.play` ve `preview:true` ile oynatıldı. Sürülen tek girdi `J_ana` ekleminin açısıdır. Kamera her sahnede sabittir. Kare sayısı ve süre `araclar/canli.py` çıktısından alındı.

| sahne | θ aralığı | kare | süre [s] |
|---|---|---|---|
| Cenevre, alttan | 0–360° | 73 | 38,4 |
| kam ve takipçiler | 0–360° | 73 | 42,8 |
| paralel kavrayıcı | 140–380° | 61 | 34,5 |
| transfer robotu | 0–360° | 73 | 43,1 |
| toggle pres | 130–370° | 61 | 34,2 |
| magazin ayırıcı | 80–300° | 56 | 39,9 |
| tahliye | 140–360° | 56 | 43,7 |
| üstten tabla indeksleme | 0–360° | 73 | 54,9 |
| saydam muhafazanın içinden | 0–360° | 73 | 53,2 |
| bütün makine, genel | 0–455° | 66 | 55,9 |
| bütün makine, muhafazanın içinden | 1081–1515° | 63 | 56,3 |
| bütün makine, kesintisiz altı çevrim | 0–2160° | 271 | 147,0 |

- Gerçek makinede bir çevrim 2 saniyedir; ekrandaki oynatma bundan yavaştır.
- İki "bütün makine" sahnesi 55 saniyelik sınırda kesildi. Altı çevrimin tamamı son satırdadır.
- Çözülen, yasayla verilen ve yalnız gösterilen hareketlerin ayrımı `KINEMATIK_TABLO.md` ve `EKSIKLER.md` içindedir.
- Bağımsız inceleyiciler pencereyi görmedi; bu kayıt modeli kuran oturumundur.
