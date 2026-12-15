# SolidCraft uygulama atölyesi · Bilet gişesi

Girişi sağa taşıyın, sonra rafın üzerindeki boşluğu 30 mm artırın. **İki deneye de aynı sol girişli R1 modelinden başlayın.** Her seferinde tek ayarı değiştirirseniz ölçüdeki farkı hangi kararın yarattığını görebilirsiniz.

## 1 · Kendi çalışma klasörünüzü oluşturun

Ders veya teslim ZIP’ini çıkarın. İçindeki `yeniden-uretim` klasörünü açın. [Python betiği](yeniden-uretim/bilet-gisesi-r1.py) ve [tasarım hedefleri](yeniden-uretim/nominals.json) yan yana olmalı. Dosya Gezgini’nin adres çubuğuna `powershell` yazıp Enter’a basın. Aşağıdaki blokları sırayla aynı pencerede çalıştırın.

```powershell
py -3.12 --version
solidcraft-cli --version
```

Derste **Python 3.12** ve **SolidCraft CLI 0.59.0** kullanıldı. Sürümleri kontrol ettikten sonra yalnızca iki girdiyi yeni bir klasöre kopyalayın. Betik, paketteki `.sc` dosyasını açmadan tek gişeyi baştan kurar.

```powershell
$hedef = Join-Path $HOME ("gise-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $hedef -ErrorAction Stop
Copy-Item -LiteralPath .\bilet-gisesi-r1.py, .\nominals.json -Destination $hedef -ErrorAction Stop
Set-Location -LiteralPath $hedef
py -3.12 -X utf8 .\bilet-gisesi-r1.py | Tee-Object -Variable gunluk
if ($LASTEXITCODE -ne 0) { throw "Kurulum durdu. Son hata satırını kontrol edin." }
Set-Location -LiteralPath (Split-Path -Parent $gunluk[-1]) -ErrorAction Stop
(Get-Location).Path
```

Son satır, bu çalıştırmaya özel `tmp\model\r1-…` klasörünü gösterir. SolidCraft’ta buradaki `p20.sc` ile `bilet-gisesi-r1.sc` dosyalarını açıp karşılaştırın. İki izometrik ve bir üst görünüş de almak isterseniz betiği çalıştırırken `.py` sonrasına, `|` işaretinden önce `--snapshots` ekleyin.

## 2 · Modelin kuruluşunu izleyin

[Model günlüğündeki](MODEL_LOG.md) 13 aşama birbirinin üzerine kurulur. Örneğin `p20.json` o adımın komutlarını, `p20.sc` o ana kadar kurulan modeli, `p20.measure.json` ise yeniden açılan dosyanın ölçülerini içerir.

| Son parça | Eklenen parçalar | Modelde neye bakmalı? |
|---|---|---|
| P02, P06, P10 | Taban, ön bitişler ve yanlar, ön ve arka kaplamalar | Kısa yan panel hangi tarafta? |
| P16, P20 | Raf ve banko, pencere dikmeleri ve dönüşleri | Banko önden ne kadar taşıyor? |
| P25, P29, P33, P37 | Arka dikmeler, alt, orta ve üst kayıtlar | Dört göz nasıl oluşuyor? |
| P43, P47, P51, P53 | Tavan ve alınlık, alt ve üst kuşaklar, enine kayıtlar | Dış derinlik hangi aşamada son değerini alıyor? |

```powershell
Get-Content -Raw .\bilet-gisesi-r1.measure.json | ConvertFrom-Json |
    Select-Object count, faces, volume_mm3, contacts, connected
```

[R1 ölçüm raporuyla](VERIFY_R1.md) karşılaştırın. Beklenen değerler sırasıyla **53 katı, 318 yüz, yaklaşık 463 484 472,12 mm³, 171 yüz teması ve birbirine bağlı 53 parça**. Betik her aşamada parça adlarını, geometrisini ve hacmini kontrol eder. Son aşamada çakışmaları, yüz temaslarını ve açıklıkları da sınar.

## 3 · Giriş yönünü değiştirip geri alın

Betik bu deneyi sizin için yaptı. `entry_right` birimsizdir. Önden bakınca **0 sol**, **1 sağ** anlamına gelir. Betik R1’den `giris-sag.sc` dosyasını, sağ kopyadan da `giris-sol.sc` dosyasını üretti. [İki yönü karşılaştırın](views/bilet-gisesi-r1-yonler.png).

Şimdi üç dosyayı yeniden ölçün. Aşağıdaki işlev, SolidCraft’ın her parça için verdiği alt ve üst sınırları okur. Dizide `[0]` sağa giden X, `[1]` arkaya giden Y, `[2]` yukarı giden Z eksenidir. Uzunluklar mm cinsindendir.

```powershell
function Measure-Gise ($dosya) {
    $ham = solidcraft-cli eval $dosya --validation each_feature
    if ($LASTEXITCODE -ne 0) { throw "Ölçüm alınamadı ($dosya)" }
    $rapor = ($ham -join "`n") | ConvertFrom-Json -ErrorAction Stop
    $k = @{}
    foreach ($p in $rapor.bodies) { $k[$p.name.Substring(0,3)] = $p.bbox }
    $arka = if ($k.p05.min[0] -lt $k.p06.min[0]) { $k.p09 } else { $k.p10 }
    [pscustomobject]@{
        Dosya = $dosya
        Kati = $rapor.body_count
        P05_X = $k.p05.min[0]
        P06_X = $k.p06.min[0]
        Giris = $arka.min[1] - $k.p05.max[1]
        RafUstu = $k.p12.max[2]
        Bosluk = $k.p14.min[2] - $k.p12.max[2]
    }
}
"bilet-gisesi-r1.sc", "giris-sag.sc", "giris-sol.sc" |
    ForEach-Object { Measure-Gise $_ } | Format-Table -AutoSize
```

`P05_X` kısa yan panelin, `P06_X` kapalı yan panelin sol kenarının X konumunu verir. Bu değerler **0 ve 2420,4 mm** arasında yer değiştirip geri dönmeli. Giriş genişliği üç satırda da **838,2 mm** kalmalı. İşlev, P05’in arka kenarıyla aynı taraftaki arka panelin ön yüzü arasını ölçer. Solda P09’u, sağda P10’u kullanır.

## 4 · Raf boşluğunu 180 → 210 → 180 mm yapın

Önce tahmin edin. Banko sabit kalırsa boşluğu büyütmek için raf hangi yöne gitmeli? Aşağıdaki komutlar her sonucu ayrı dosyaya kaydeder. Geri dönüş, 210 mm’lik kopyadan başlar.

```powershell
function New-RafKopyasi ($kaynak, $hedefDosya, $mm) {
    if (Test-Path -LiteralPath $hedefDosya) { throw "Dosya zaten var ($hedefDosya)" }
    solidcraft-cli run --in $kaynak --param "shelf_gap=$mm mm" --validation each_feature --param-check strict --save $hedefDosya --quiet
    if ($LASTEXITCODE -ne 0) { throw "Kopya oluşturulamadı ($hedefDosya)" }
}
New-RafKopyasi "bilet-gisesi-r1.sc" "raf-210.sc" 210
New-RafKopyasi "raf-210.sc" "raf-180.sc" 180
"bilet-gisesi-r1.sc", "raf-210.sc", "raf-180.sc" |
    ForEach-Object { Measure-Gise $_ } | Format-Table -AutoSize
```

<details>
<summary>Çözüm · Raf ve iki desteği nasıl değişti?</summary>

Bankonun alt yüzü P14’te 998 mm’de kalır. P12’nin üst yüzünün kotu sırasıyla 818, 788 ve 818 mm olur. İki yüz arasındaki fark 180 → 210 → 180 mm olmalı. P11 alt destek 30 mm kısalırken P13 ara destek 30 mm uzar. [Raf deneyi ölçüleriyle](deneyler/raf.md) karşılaştırın.

</details>

<details>
<summary>Alıştırma · 53 katı ve aynı toplam hacim, rafın geri döndüğünü kanıtlar mı?</summary>

Hayır. Rafın konumu değişirken hacmi sabit kalır. İki desteğin hacim farkları da birbirini dengeler. <code>RafUstu</code> ve <code>Bosluk</code> sütunlarını ilk satırla karşılaştırın. Bunlar [D24 ve D25](VERIFY_R1.md) ölçüleridir.

</details>

<details>
<summary>Alıştırma · Banko ön çıkmasını ve toplam derinliği hangi dosyalarda görürsünüz?</summary>

<code>p16.measure.json</code> içinde <code>limits</code> dizisinin ikinci çifti Y aralığıdır. Ön uç −76,2 mm’ye gelir. <code>p47.measure.json</code> içinde arka uç 1295,4 mm’ye ulaşır. Fark 1371,6 mm’dir. [Ölçü kararlarında](OLCU_KARARLARI.md) gövde ve alınlık derinliklerini karşılaştırın.

</details>

## Bir şey ters giderse

- **Komut bulunamadı.** `Get-Command py, solidcraft-cli` ile yolları kontrol edin. `python --version` 3.12 gösteriyorsa `py -3.12` yerine `python` kullanabilirsiniz. CLI kurulduktan veya PATH değiştikten sonra PowerShell’i yeniden açın.
- **Hedef veya ölçüm uyuşmuyor.** İlk hata veren aşamada durun. `nominals.json` hem formülleri hem R1’e ait sabit karşılaştırma değerlerini içerir. Özgün iki girdiden başlayın ve deneyleri `.sc` kopyalarında yapın.
- **Dosya zaten var.** İlk bölümü yeni bir çalışma klasöründe tekrarlayın. `--source` gerekmez. Bu seçenek betiğin yanına da bir model yazmayı dener.

Bu çalışma bir ön tasarım alıştırmasıdır. [Bağımsız çıktı incelemesi](OUTPUT_REVIEW_R1.md) R1’i kapsar. Denemeler paketteki STEP, pafta ve görselleri güncellemez. [İmalat ve kullanım sınırlarını](OKU.md) inceleyin.
