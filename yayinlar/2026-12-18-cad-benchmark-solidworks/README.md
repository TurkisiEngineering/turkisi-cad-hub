# CAD benchmark P00–P20: SolidWorks ile 20 şartname

Her parça **yalnız yazılı bir şartnameden** kuruldu; görsel ya da teknik resim verilmedi. Claude, SolidWorks 2024'ü API üzerinden sürdü. Şartnameler: [turkisi-cad · benchmark/specs](https://github.com/TurkisiEngineering/turkisi-cad/tree/main/benchmark/specs).

<table>
<tr>
<td align="center"><a href="P00-kalibrasyon-levhasi/"><img src="P00-kalibrasyon-levhasi/gorunus.png" width="210" alt="Kalibrasyon levhası"></a><br><sub>P00 · Kalibrasyon levhası</sub></td>
<td align="center"><a href="P01-ic-disli-60-dis/"><img src="P01-ic-disli-60-dis/gorunus.png" width="210" alt="İç dişli, 60 diş"></a><br><sub>P01 · İç dişli, 60 diş</sub></td>
<td align="center"><a href="P02-krank-kolu/"><img src="P02-krank-kolu/gorunus.png" width="210" alt="Krank kolu"></a><br><sub>P02 · Krank kolu</sub></td>
<td align="center"><a href="P03-rulman-koruma-kapagi/"><img src="P03-rulman-koruma-kapagi/gorunus.png" width="210" alt="Rulman koruma kapağı"></a><br><sub>P03 · Rulman koruma kapağı</sub></td>
</tr>
<tr>
<td align="center"><a href="P04-abs-elektronik-kutusu/"><img src="P04-abs-elektronik-kutusu/gorunus.png" width="210" alt="ABS elektronik kutusu"></a><br><sub>P04 · ABS elektronik kutusu</sub></td>
<td align="center"><a href="P05-rotil-basi/"><img src="P05-rotil-basi/gorunus.png" width="210" alt="Rotil başı"></a><br><sub>P05 · Rotil başı</sub></td>
<td align="center"><a href="P06-flansli-rulman-yatagi/"><img src="P06-flansli-rulman-yatagi/gorunus.png" width="210" alt="Flanşlı rulman yatağı"></a><br><sub>P06 · Flanşlı rulman yatağı</sub></td>
<td align="center"><a href="P07-kollu-pres/"><img src="P07-kollu-pres/gorunus.png" width="210" alt="Kollu pres"></a><br><sub>P07 · Kollu pres</sub></td>
</tr>
<tr>
<td align="center"><a href="P09-konumlama-kizagi/"><img src="P09-konumlama-kizagi/gorunus.png" width="210" alt="Konumlama kızağı"></a><br><sub>P09 · Konumlama kızağı</sub></td>
<td align="center"><a href="P10-tirtilli-topuz/"><img src="P10-tirtilli-topuz/gorunus.png" width="210" alt="Tırtıllı topuz"></a><br><sub>P10 · Tırtıllı topuz</sub></td>
<td align="center"><a href="P11-sonsuz-vida/"><img src="P11-sonsuz-vida/gorunus.png" width="210" alt="Sonsuz vida"></a><br><sub>P11 · Sonsuz vida</sub></td>
<td align="center"><a href="P12-capraz-helis-disli/"><img src="P12-capraz-helis-disli/gorunus.png" width="210" alt="Çapraz helis dişli"></a><br><sub>P12 · Çapraz helis dişli</sub></td>
</tr>
<tr>
<td align="center"><a href="P13-sogutma-plakasi/"><img src="P13-sogutma-plakasi/gorunus.png" width="210" alt="Soğutma plakası"></a><br><sub>P13 · Soğutma plakası</sub></td>
<td align="center"><a href="P14-bilyali-vida/"><img src="P14-bilyali-vida/gorunus.png" width="210" alt="Bilyalı vida"></a><br><sub>P14 · Bilyalı vida</sub></td>
<td align="center"><a href="P15-havali-reduktor-motor/"><img src="P15-havali-reduktor-motor/gorunus.png" width="210" alt="Havalı redüktör motor"></a><br><sub>P15 · Havalı redüktör motor</sub></td>
<td align="center"><a href="P16-konik-disli/"><img src="P16-konik-disli/gorunus.png" width="210" alt="Konik dişli"></a><br><sub>P16 · Konik dişli</sub></td>
</tr>
<tr>
<td align="center"><a href="P17-kanca-anahtar/"><img src="P17-kanca-anahtar/gorunus.png" width="210" alt="Kanca anahtar"></a><br><sub>P17 · Kanca anahtar</sub></td>
<td align="center"><a href="P18-talas-siperi/"><img src="P18-talas-siperi/gorunus.png" width="210" alt="Talaş siperi"></a><br><sub>P18 · Talaş siperi</sub></td>
<td align="center"><a href="P19-doner-tekerlek/"><img src="P19-doner-tekerlek/gorunus.png" width="210" alt="Döner tekerlek"></a><br><sub>P19 · Döner tekerlek</sub></td>
<td align="center"><a href="P20-darbe-valfi/"><img src="P20-darbe-valfi/gorunus.png" width="210" alt="Darbe valfi"></a><br><sub>P20 · Darbe valfi</sub></td>
</tr>
</table>

## Sonuçlar

Hacimler SolidWorks'ün kendi okuması değildir: teslim edilen STEP dosyaları SolidCraft'a alınıp yeniden ölçüldü. Çok gövdeli görevlerde değer, gövdelerin toplamıdır.

| Görev | Parça | Düzey | Gövde | Ölçülen hacim (mm³) | Şartname (mm³) | Fark |
|---|---|---|---:|---:|---:|---:|
| P00 | [Kalibrasyon levhası](P00-kalibrasyon-levhasi/) | şekil | 1 | 57 535,13 | 57 535,13 | %0,000 |
| P01 | [İç dişli, 60 diş](P01-ic-disli-60-dis/) | şekil | 1 | 6 272,17 | 6 272,10 | +%0,001 |
| P02 | [Krank kolu](P02-krank-kolu/) | şekil | 1 | 39 618,50 | 39 620,00 | −%0,004 |
| P03 | [Rulman koruma kapağı](P03-rulman-koruma-kapagi/) | şekil | 1 | 136 573,80 | 136 628,00 | −%0,040 |
| P04 | [ABS elektronik kutusu](P04-abs-elektronik-kutusu/) | zor | 3 | 16 149,92 | 16 149,05 | +%0,005 |
| P05 | [Rotil başı](P05-rotil-basi/) | zor | 2 | 21 076,96 | 21 085,04 | −%0,038 |
| P06 | [Flanşlı rulman yatağı](P06-flansli-rulman-yatagi/) | zor | 6 | 70 220,40 | 70 221,04 | −%0,001 |
| P07 | [Kollu pres](P07-kollu-pres/) | çok zor | 25 | 2 931 739,87 | 2 931 708,00 | +%0,001 |
| P08 | [Havalı mengene](../../kurs/sifirdan-cad/bolum-04/havali-mengene/) | çok zor | 13 | | | Bölüm 4'te yayında |
| P09 | [Konumlama kızağı](P09-konumlama-kizagi/) | çok zor | 12 | 137 878,17 | 137 878,00 | %0,000 |
| P10 | [Tırtıllı topuz](P10-tirtilli-topuz/) | şekil | 3 | 46 943,58 | 46 944,09 | −%0,001 |
| P11 | [Sonsuz vida](P11-sonsuz-vida/) | şekil | 2 | 5 456,70 | 5 457,00 | −%0,005 |
| P12 | [Çapraz helis dişli](P12-capraz-helis-disli/) | şekil | 1 | 3 771,25 | 3 771,33 | −%0,002 |
| P13 | [Soğutma plakası](P13-sogutma-plakasi/) | zor | 2 | 134 649,23 | 134 649,24 | %0,000 |
| P14 | [Bilyalı vida](P14-bilyali-vida/) | şekil | 1 | 178 089,87 | 178 065,80 | +%0,014 |
| P15 | [Havalı redüktör motor](P15-havali-reduktor-motor/) | zor | 3 | 2 539 448,60 | 2 539 448,00 | %0,000 |
| P16 | [Konik dişli](P16-konik-disli/) | şekil | 1 | 8 494,83 | 8 494,85 | %0,000 |
| P17 | [Kanca anahtar](P17-kanca-anahtar/) | şekil | 1 | 3 416,72 | 3 416,72 | %0,000 |
| P18 | [Talaş siperi](P18-talas-siperi/) | zor | 11 | 224 068,07 | 224 066,88 | +%0,001 |
| P19 | [Döner tekerlek](P19-doner-tekerlek/) | zor | 12 | 420 868,92 | 420 834,84 | +%0,008 |
| P20 | [Darbe valfi](P20-darbe-valfi/) | zor | 6 | 25 327,25 | 25 326,93 | +%0,001 |

Bu klasörde 20 görev ve toplam 95 gövde var. En büyük toplam hacim farkı %0,040 (P03).

## Bilmeniz gerekenler

- **Bu bir lig puanı değil.** Modeller şartnamelerdeki kabul tablolarıyla karşılaştırıldı, ligin [değerlendirme kodu](https://github.com/TurkisiEngineering/turkisi-cad/tree/main/benchmark/degerlendirme) çalıştırılmadı.
- **Yüz sayıları çoğu parçada şartnameden düşük.** Şartnamelerde bu sütun yalnız bilgi amaçlı; CAD programları helis ve silindir yüzlerini farklı bölüyor.
- **Nedeni bulunamayan farklar var:** P03'ün hacmi ve P07'nin volan tutamağı. Ayrıntı ilgili sayfalarda.
- **Montajlar statik:** bileşenler şartnamedeki konuma sabitlendi. Hareketli örnek: [P08 havalı mengene](../../kurs/sifirdan-cad/bolum-04/havali-mengene/).
- **Malzeme kalitesi çoğunlukla bizim seçimimiz.** Şartname "çelik" gibi yalnız aile adı verdiğinde makul bir kalite atandı, hiç yazmadığında malzeme atanmadı.
- **Taslakların çoğu ölçüyle değil, sabitleme ilişkisiyle tam tanımlı.** Profil ölçüsünü değiştirmek için önce sabitlemeyi kaldırmak gerekir.

## Klasör düzeni

Her görev klasöründe `README.md` (sonuç ve dosya listesi), `NOTLAR.md` (unsur ağacı, kararlar, sapmalar), `gorunus.png`, `step/` ve `solidworks/` bulunur. SolidWorks dosyalarının içindeki yerel klasör yolları gizlilik için maskelendi; geometri değişmedi.
