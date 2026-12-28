# SARMAL · Tek motorlu sarılma makinesi

**Bir kol mankene önce değdiğinde öteki nasıl ilerler?** Tek motor tamburu çevirip yüzer makarayı çeker. Makara hem ilerler hem döner. Böylece telin iki kolu farklı miktarlarda çekilebilir. Her körüğün içinden geçen tel, kolun iç tarafını kısaltır. Geri dönüşte tambur teli salar ve modeldeki kollar yeniden açılır.

**[SARMAL’ı tüm kaynaklarıyla indir (ZIP)](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-sarmal/SARMAL_B2.zip)** · [Mühendislik raporu](07_Rapor/SARMAL.pdf) · [Parça listesi ve maliyet](07_Rapor/BOM.csv) · [Araştırma kaynakları](01_Arastirma/Kaynaklar.md)

| 1 · Üç boyutlu hareket | 2 · Üstten makara ve tel yolları |
|:---:|:---:|
| [![Körüklü kollar mankeni sarıyor ve yeniden açılıyor](02_CAD/SARMAL_Sarilma_3B.gif)](02_CAD/SARMAL_Sarilma_3B.gif) | [![Üstten görünüşte kollar farklı miktarlarda bükülüyor](02_CAD/SARMAL_Sarilma_Dongusu.gif)](02_CAD/SARMAL_Sarilma_Dongusu.gif) |

> **Yalnızca sayısal tasarım ve manken incelemesi.** Fiziksel prototip ve bağımsız güvenlik doğrulaması yok. İnsan üzerinde denemeyin. Animasyondaki geri dönüş, güç kesildiğinde mekanizmanın güvenle açılacağını kanıtlamaz. [Arıza analizi](07_Rapor/D03.md) · [Kilitli tamburda ayrılma](09_Kontrol/D12.md) · [Bırakma kartuşu](07_Rapor/D16.md)

## Nereden başlayayım?

ZIP’i bir klasöre çıkartın. Dosyaların birbirine erişebilmesi için klasör yapısını koruyun.

| Amacınız | Açılacak dosya | Ne göreceksiniz? |
|---|---|---|
| CAD kurmadan incelemek | [SARMAL.html](SARMAL.html) dosyasını yerel tarayıcıda açın | 27 yerleşim, tel gerilimi kaydırıcısı ve temas grafikleri. Başlangıçta geometrik çakışma olan altı yerleşimde kaydırıcı kapalıdır. |
| SolidCraft’ta oynatmak | [SARMAL_Tam.sc](02_CAD/SARMAL_Tam.sc) → **SARMAL** hareket çalışması | 43 mafsal ve 13 hareket bağı. 0. adım açık, 24. adım erken temas, 64–80 arası sarılı, 144. adım tekrar açık. |
| Ölçüleri ve katıları incelemek | [SARMAL_B.sc](02_CAD/SARMAL_B.sc) · [STEP montajı](03_STEP/SARMAL_B.step) | 230 katılı B2 geometrisi. Bu dosyada hareket çalışması tambur ve kızağı sürer. |
| Körüğü değiştirmek | [Koruk.sc](02_CAD/Koruk.sc) · [Parametreler](BASLA.md) | İki kolda toplam 24 hücre. Adım değiştiğinde disk ve aktarma geometrisini de güncelleyin. |
| Mankeni değiştirmek | [Manken.sc](02_CAD/Manken.sc) · [Temas modeli](04_Analiz/Temas.md) | En, derinlik ve yana kayma gibi değişkenler. Yeni ölçüler için temas hesabını yeniden çalıştırın. |

Görüntülerdeki mankenin kesiti 330 × 300 mm ve merkezi 40 mm yana kaydırılmış. Kolların şekli 33 denge konumundan elde edildi. Tamburu elle çevirmek tek başına yeni bir temas hesabı başlatmaz. Kablolar görünürlük için kalınlaştırıldı. Ölçü alırken B2 montajını kullanın.

## Kendi bilgisayarımda nasıl çalıştırırım?

**Dört kameradan oynatma** için Windows’ta Python ve `solidcraft-cli` komutları PATH üzerinde olmalı. SolidCraft’ta yerel MCP bağlantısını açın, `02_CAD/SARMAL_Tam.sc` sekmesini etkinleştirin ve [SARMAL_Oynat.cmd](SARMAL_Oynat.cmd) dosyasını çalıştırın. Oynatıcı `127.0.0.1:27878` adresindeki SolidCraft oturumuna bağlanır. [Oynatıcı kodu](08_Kod/oynat_mcp.py) · [Hareket ilişkileri](02_CAD/CANLI.md)

**Yeniden üretim** için bir çalışma kopyası kullanın. Betikler aynı adlı dosyaların üzerine yazar. PowerShell’de bu klasörden başlayın.

```powershell
py -3.12 -m venv .venv
$env:PYTHONUTF8 = '1'
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

[B2 oluşturma sırasını](BASLA.md) izlerken Python betiklerini `.\.venv\Scripts\python.exe` ile çalıştırın. Hareketli modeli yeniden kurmak için B2’den sonra sırasıyla [segments.py](08_Kod/segments.py), [live_drive.py](08_Kod/live_drive.py) ve [canli.py](08_Kod/canli.py) betiklerini çalıştırıp [son iki mil bağını ekleyin](02_CAD/CANLI.md). Mevcut hareketli dosyadan GIF’leri tekrar çıkarmak için aşağıdaki komutlar yeterli.

```powershell
solidcraft-cli run 08_Kod/dongu_3b.json --in 02_CAD/SARMAL_Tam.sc
solidcraft-cli run 08_Kod/dongu_ust.json --in 02_CAD/SARMAL_Tam.sc
```

## Diğer dosyalar

- [Araştırma](01_Arastirma/) ve [tasarım raporları](07_Rapor/) mekanik seçenekleri, kuvvet hesaplarını ve açık soruları içeriyor.
- [STEP](03_STEP/), [teknik çizimler](05_Cizim/) ve [STL ağları](08_Kod/mesh/) bileşenleri ayrı ayrı incelemeye yarıyor.
- [Simülasyon verileri](04_Analiz/) ve [kontrol kayıtları](09_Kontrol/) sayısal sonuçları içeriyor. [Bağımsız inceleme](09_Kontrol/D15.md) modelin sınırlarını açıklıyor.
- [Blender sahneleri ve filmler](06_Studio/) ile [iki açılı yayın klibi](06_Studio/RBS/SARMAL_3B_ve_Ust.webm) sunum için hazır. Bazı stüdyo görüntüleri B1 sürümünden. [Sürüm ayrıntıları](BASLA.md) hangi görsellerin B2’ye ait olduğunu açıklıyor.
- [Kaynak kodu](08_Kod/) CAD komutlarını, temas ve esneklik hesaplarını, çizim ve sunum betiklerini içeriyor. [Paket denetimi](08_Kod/paket.py) kayıtlı STEP özetini ve sonuçları kontrol eder. `node 08_Kod/test_portal.js` yerel görüntüleyicinin erişilebilir tüm konumlarını sınar.
