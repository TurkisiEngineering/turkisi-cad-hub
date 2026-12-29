# ReCADBench Open · Taramadan build123d koduna 10 parça

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="on-parca.jpg">
  <img src="on-parca.gif" width="100%" alt="Taramalardan yeniden modellenen on parça kendi ekseninde dönüyor">
</picture>

[ReCADBench Open](https://huggingface.co/spaces/mikbalarikan/recadbench-open) ajana ham bir 3B tarama veriyor ve karşılığında düzenlenebilir tek bir katı istiyor. On parçayı Claude Opus 5.6 sıfırdan modelledi. Her model, ölçüleri adlandırılmış bir build123d betiği.

## Taramadan CAD'e

Gri taraf ham tarama, mavi taraf yeniden kurulan CAD modeli.

| Termoblok | Debimetre |
|:---:|:---:|
| <img src="termoblok.gif" width="400" alt="Termoblok dönerken ham tarama CAD modeline dönüşüyor"> | <img src="debimetre.gif" width="400" alt="İki hortum uçlu debimetre dönerken ham tarama CAD modeline dönüşüyor"> |
| **Üç yollu vana** | **Demleme contası desteği (alttan)** |
| <img src="uc-yollu-vana.gif" width="400" alt="Üç yollu vana dönerken ham tarama CAD modeline dönüşüyor"> | <img src="conta-destegi.gif" width="400" alt="Conta desteğinin kaburgalı alt yüzü dönerken ham tarama CAD modeline dönüşüyor"> |

## Nasıl yapıldı?

1. Her parçayı bir ajan ölçtü ve build123d ile modelledi.
2. İkinci bir ajan parçayı bağımsız olarak yeniden ölçüp hataları düzeltti.
3. Üç karmaşık parçada küçük ayrıntılar sadeleştirildi.

Geometri için yalnız `input.stl` ve `task.yaml` kullanıldı.

## Ölçüm

Parça başına 50.000 tarama noktasının modele medyan uzaklığı 0,03 ile 0,08 mm arasında. Model önce taramaya hizalandı. Bu değerler tarama gürültüsünü de içerir ve benchmark'ın gizli referansına göre ölçülmedi. **Resmî puan henüz yok.**

Kör delik derinlikleri gibi taramanın görmediği yerler tasarım mantığıyla tamamlandı. Yazılar, logolar ve çok küçük ayrıntılar modellenmedi.

Taramalar: [recadbench-inputs](https://huggingface.co/datasets/mikbalarikan/recadbench-inputs), CC BY 4.0.
