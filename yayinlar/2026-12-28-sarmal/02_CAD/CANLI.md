# SARMAL · SolidCraft'ta hareketi izleme

**SARMAL_Tam.sc** ana hareket dosyası. SolidCraft açık ve yerel MCP bağlantısı etkin olduğunda proje kökündeki **SARMAL_Oynat.cmd** dört ayrı kamera açısından hareketi tekrarlar. Klavye veya fare otomasyonu yapmaz. Başka sekmeye geçildiğinde oynatıcı sonraki sekme kontrolünde durur. Son poz çalışma dosyasına kaydedilmez.

SolidCraft içinde **SARMAL** hareket çalışması 0–144 adımı kapsıyor. 0 açık, 24 sağ kol erken temasta, 64–80 sarılı, 144 tekrar açık. Dosya açıldığında başlangıç konumundadır. Üst kapak gizlendi. İç yapıyı incelemek için yandan ve üstten görünümler kullanılabilir. SARMAL_Canli.sc iki ek mil bağı öncesindeki ara modeldir. İmalat geometrisi SARMAL_B.sc dosyasında tutulur.

## Gösterilen ilişkiler

- 43 mafsal, 13 hareket bağı. Redüktör çıkışı, kavrama ve tambur normal kavramış durumda 1:1. Rotorun iç dişlileri, ayırma ve kayma arızası canlandırılmıyor.
- Tambur açısı kızak yolunu belirler. Dal bilezikleri dört sabit kasnağın dönüşünü belirler. Yüzer kasnak kendi kızak ekseninde ilerler ve iki dalın farkıyla döner.
- Her kolda 12 eğrilik dilimi ve bir başlık hareketi bulunur. İlk ve son eklem yarım açı, ara eklemler komşu açıların ortalamasını alır. Kollar ve dal çekişleri 330 × 300 mm, +40 mm ötelenmiş manken için 33 denge konumundan anahtarlanmıştır. Tambur tek başına elle çevrildiğinde tüm esnek şekil kendiliğinden yeniden çözülmez. Hepsini izlemek için hareket çalışmasını oynatın.
- Telin değişken görünen düz parçaları üst üste kayan silindirlerle temsil edildi. Kol içi tel ve serbest tel çapları okunabilirlik için büyütüldü. Kıvrılan körüklerin uçları rijit dilim sınırlarında boşluk veya örtüşme gösterebilir. Bu görsel modelden imalat ölçüsü almayın.
- En yüksek çekişte tambur 120,816°, kızak 31,630 mm, sağ bilezik 30,549 mm, sol bilezik 32,711 mm. CAD ve düzlemsel model uçları arasında en fazla 0,307 mm fark ölçüldü. Bu bir kinematik yaklaşım kontrolüdür. Temas fiziği, sürekli malzeme şekil değişimi ve insan güvenliği doğrulaması değildir.

## Kaynaklar

08_Kod içindeki segments.py ve live_drive.py açık pozdaki STEP gruplarını üretir. canli.py hareket çalışmasını kurar. Son adım için proje kökünde aşağıdaki komutu kullanın.

```
solidcraft-cli run 08_Kod/kinematik.json --in 02_CAD/SARMAL_Canli.sc --save 02_CAD/SARMAL_Tam.sc --results --json-out 09_Kontrol/kinematik.json
```
