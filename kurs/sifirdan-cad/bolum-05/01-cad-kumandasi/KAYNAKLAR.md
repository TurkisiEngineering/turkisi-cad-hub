# Bileşenler ve doğrulama

Kaynak klasöründeki üç STEP dosyası özgün içeriğini korur. Yerel dosya adları kısaltıldı. Altı dosyanın Git nesne kimliği sabitlenen sürümdeki GitHub ağaç kayıtlarıyla karşılaştırıldı. Hepsi eşleşti. Özetler ve SHA-256 değerleri [kontrol.json](kontrol.json) içinde.

## Adafruit Industries

Sürüm [0be074c1c4855bdb660f1d18809d5897756d6f3c](https://github.com/adafruit/Adafruit_CAD_Parts/commit/0be074c1c4855bdb660f1d18809d5897756d6f3c) · [MIT lisansı](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/LICENSE) · [Yerel lisans](kaynak/Adafruit-MIT.txt)

- [QT Py RP2040 #4900](https://www.adafruit.com/product/4900) · [Özgün STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/4900%20QTPy%20RP2040/4900%20QTPY-RP2040.step) · [Yerel dosya](kaynak/QT-Py-RP2040.step). Kart üzerindeki bileşenlerle 17,78 × 21,757 × 5,87 mm, 72 katı. Kaynakta kartın alt yüzü Z = 0 ve USB-C +Y’ye bakıyor. Montaj ötelemesi (−23,89 / 5,83 / 5).
- [I²C STEMMA QT enkoder #5880](https://www.adafruit.com/product/5880) · [Özgün STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/5880%20Rotary%20Encoder%20I2C%20STEMMA%20QT/5880%20Rotary%20Encoder%20I2C%20STEMMA%20QT.step) · [Yerel dosya](kaynak/Enkoder-5880.step). 25,4 × 25,4 × 25,93 mm, 46 katı. Ürünle gelen anahtarlı PEC11 tipi enkoderin ekseni X = Y = 12,7. Mil kaynakta −Z yönünde. Montajda orijinden geçen X ekseni çevresinde 180° döndürülüp (17,3 / 13,7 / 8) ötelendi.

## KiSwitch

Sürüm [aefcf65038d48d2666ff14530d482be3c350fa6e](https://github.com/kiswitch/kiswitch/commit/aefcf65038d48d2666ff14530d482be3c350fa6e) · [Projenin lisans açıklaması](https://github.com/kiswitch/kiswitch/blob/aefcf65038d48d2666ff14530d482be3c350fa6e/README.md#license)

- Cherry MX Plate · [Özgün STEP](https://github.com/kiswitch/kiswitch/blob/aefcf65038d48d2666ff14530d482be3c350fa6e/library/3dmodels/3d-library.3dshapes/SW_Cherry_MX_Plate.stp) · [Yerel dosya](kaynak/Cherry-MX-Plate.step). Her biri 15,6 × 15,6 × 18,6 mm, 7 katı. Anahtar artısı +Z’ye bakıyor. Kaynak merkez yaklaşık (−0,00709 / −0,00709), omuz Z ≈ 5,04252. Üç kopya bu merkez ile plaka omzu ölçülerek konumlandırıldı.
- Depo [MIT](https://github.com/kiswitch/kiswitch/blob/aefcf65038d48d2666ff14530d482be3c350fa6e/LICENSE-MIT) ve [CC BY-SA 4.0](https://github.com/kiswitch/kiswitch/blob/aefcf65038d48d2666ff14530d482be3c350fa6e/LICENSE-CC-BY-SA) seçenekleri sunuyor. Elektronik tasarım istisnasının tam metniyle [yerel MIT](kaynak/KiSwitch-MIT.txt) ve [yerel CC BY-SA](kaynak/KiSwitch-CC-BY-SA.txt) dosyaları kaynaklarla birlikte saklandı.

## Yeniden üretim

Özgün dosyalardan yalnızca modele ve lisansa ait veriler alındı. Yerleşim ile görselin kodu bu çalışma için yazıldı. Renkler bileşenleri ayırmak amacıyla verildi. Üretici renklerini temsil etmiyor.

Hazır [referans.step](referans.step) FreeCAD 26.3 ile yeniden açılarak kapalı katı sayısı ve dış zarfı kontrol edildi. Beş ayrı ürün adı korundu. [Görsel](referans.png) FreeCAD’den alınan üçgen ağların Blender 5.3 renderıdır.

Bu klasörde PowerShell ile çevrimdışı yeniden üretmek için aşağıdaki komutlar kullanılabilir. İlk komut montajı, ölçüm raporunu ve geçici ağları yeniler. Yalnızca STEP ile ölçüm isteniyorsa `--render` kaldırılabilir.

```powershell
& "$env:LOCALAPPDATA\Programs\FreeCAD 26.3\bin\python.exe" -B -X utf8 .\yerlesim.py --render
& "$env:ProgramFiles\Blender Foundation\Blender 5.3\blender.exe" --background --factory-startup --disable-autoexec --python-exit-code 1 --python .\render.py
```
