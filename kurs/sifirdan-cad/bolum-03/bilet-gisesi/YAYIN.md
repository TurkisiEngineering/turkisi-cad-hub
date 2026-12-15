[Bilet gişesi](README.md) / Arşiv ve doğrulama

# Hangi pakette ne var?

| Paket | Ne zaman kullanılır? | Açılacak ilk dosya |
|---|---|---|
| [Başlangıç ZIP’i](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1-baslangic.zip) | Yalnız görev, oturum kararı ve dokuz girdiyle kendi çözümünüzü yapmak için | `bilet-gisesi/REQUEST.md` dosyasını sonuna kadar okuyun. |
| [Tam ders ZIP’i](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1-ders.zip) | Sunu, girdiler, çalışma rehberleri, model, ham ölçümler, deneyler, kontrol raporları ve özgün teslimi birlikte saklamak için | `bilet-gisesi/ders.html` ile başlayın. `README.md` dosya dizinidir. |
| [Teslim ZIP’i](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/kurs/sifirdan-cad/bolum-03/bilet-gisesi/bilet-gisesi-r1-teslim.zip) | Yalnız ön tasarım çıktılarıyla çalışmak için | `bilet-gisesi-r1-incele.html` veya `bilet-gisesi-r1-drawing.pdf` |

Paketleri **ayrı klasörlere** çıkarın. Başlangıç ve tam ders aynı proje adıyla açılır. Tam dersin içinde girdi ve teslim ZIP’leri de bulunur. Ders için bu iç arşivleri ayrıca açmanız gerekmez. Ders sayfası ve model yerel dosyalardan çalışır. GitHub bağlantıları, video ve tartışmalar için internet gerekir.

## Kaynak kaydı

- [İlk görev](REQUEST-ilk.md) proje klasöründeki metindir. [Oturum kaydı eklenmiş görev](REQUEST.md) uygulamada seçilen SolidCraft’ı ve teslim sınırını gösterir. Tasarım kaynağı [SolidCraft](bilet-gisesi-r1.sc), diğer uygulamada açılan kopya [STEP AP242](bilet-gisesi-r1.step) biçimindedir.
- [Konseptin yayın kopyasından](girdi/02-sartname/01-konsept.pdf) üç markalı görsel nesnesi ve bağlı maskeler çıkarıldı. Belgenin ölçüleri, metinleri ve markasız çizimleri korundu. Kaynak ve yayın kopyası aynı çözünürlükte karşılaştırıldı. Değişiklik markalı örneklerin bulunduğu iki alanla sınırlı.
- [Çıktı incelemesindeki](OUTPUT_REVIEW_R1.md) özel oturum kimliği gizlendi. [İş akışı özeti](IS_AKISI.json) yerel `WORKFLOW.json` dosyasının oturum kimlikleri çıkarılmış arşiv kaydıdır. Sekiz kayıt aşamasını ve **özgün dosyaların** özetlerini saklar. Yukarıdaki iki yayın kopyasının sağlama değerleri bu yüzden yerel kayıttan farklıdır.
- Yerel çalışma klasöründe `workflow.py check` sonucu **READY** oldu. Arşivden kendi tasarımınızı başlatırken [CAD Agent](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/ed5c911a295d1468f5161e0c9903ba4400498de2) içinde ayrı bir iş oluşturun. Yeni iş kendi ölçümlerini ve gerçek oturum kayıtlarını üretmelidir.
- [Ders betiği](bilet-gisesi-r1.py) ve [hedef değerleri](nominals.json), küçük teslim paketindeki [yeniden-uretim](yeniden-uretim/) klasöründe de aynen bulunur. Geçici çalışma klasörleri, önbellekler ve ara deneme dosyaları arşive alınmadı. [Raf alıştırması](deneyler/raf.md) için üç ölçüm kaydı ayrıca eklendi.

## Sağlama değerlerini kontrol edin

Özgün teslim ZIP’inin SHA-256 değeri aşağıdadır. PowerShell’de `Get-FileHash .\bilet-gisesi-r1-teslim.zip -Algorithm SHA256` komutuyla karşılaştırabilirsiniz.

```text
438b37c775a48c4d9305ab133c275788ea0e7f7e1a222eddb3b900bccdf1c8ae
```

Her paketteki `SHA256.txt` kendi dosyalarını listeler. Tam dersin [sağlama listesi](SHA256.txt) listenin kendisini, Git ayarlarını ve kendisini içeren dış ders ZIP’ini kapsamaz. Kontrol için çıkardığınız klasörde `SHA256.txt` dosyasının yanında PowerShell açın.

```powershell
$kayitlar = Get-Content -LiteralPath .\SHA256.txt -Encoding UTF8
foreach ($satir in $kayitlar) {
    $beklenen, $dosya = $satir -split '  ', 2
    $gercek = (Get-FileHash -LiteralPath $dosya -Algorithm SHA256 -ErrorAction Stop).Hash
    if ($gercek -ne $beklenen) { throw "Özet uyuşmuyor — $dosya" }
}
"$($kayitlar.Count) dosya doğrulandı."
```

**Ölçü kontrolü için** [iki incelemenin sonuçlarını](kontrol/OLCUMLER.md) okuyun. Sağlama değeri indirilen dosyanın bütünlüğünü gösterir. Tasarım doğrulaması için katılar, ölçüler ve açık geçişler ayrıca incelenmiştir.

## Aktarımda bilinmesi gerekenler

STEP alıcısı build123d 0.14.0, dosyada adlar bulunmasına rağmen katıların isim alanlarını boş döndürdü. [STEP eşleştirmesi](kontrol/STEP_ESLESTIRME.md) her parçayı altı sınır koordinatından bulur. Denetimde 53 katı, 318 koordinat ucu ve 159 eksen boyu karşılaştırıldı. Parametre ve özellik geçmişini değiştirmek için SolidCraft kaynağını kullanın.

Ölçüm eşikleri bu dersin kabul ölçütleridir. Malzeme seçimi, bağlantı donanımı, taşıyıcılık, saha koşulları ve imalat toleransları üretim öncesinde ayrıca değerlendirilmelidir.
