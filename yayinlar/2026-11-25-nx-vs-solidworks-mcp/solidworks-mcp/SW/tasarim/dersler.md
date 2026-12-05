# Dersler (lider oturuma iş sonunda gönderilecek)

1. **KiCad STEP montajını `LoadFile4` ile içe aktarma** [SW'de kanıtlı, 2026-11-25, 4 deneme]:
   - 3D Interconnect açık (tercih toggle 691 = true, varsayılan): belge türü 2 (montaj), tek üst bileşen; bileşenin modeli `%TEMP%\swx…\IC~~\mouse_pcb.step.SLDASM` (geçici klasörde iç içe montaj). Kutu doğru (X 14.478…64.262, Y −76.454…−14.732, Z −1.905…12.595), 24.6 sn. Teslim/başvuru dosyası yapılamaz (geçici yola bağlı).
   - 691 = false + `swImportNeutralAssemblyStructureMapping` (int 579) = 2 (çok gövdeli parça): yine montaj geldi ('MontajNN'), `GetComponents` null (boş montaj).
   - O boş montajdan `swSaveAssemblyAsPartOptions` (int 201) = 1 (tüm bileşenler) ile `SaveAs3 .SLDPRT`: KAYIT TAMAM döndü ama parça boş (27 KB, gövde yok, kesin kutu null). **KAYIT TAMAM ≠ içerik var**: dosya boyutu ve gövde sayısını denetle.
   - Sonuç: bu yolda kanıtlı yöntem yok; yedek = STEP'ten Python ile ayrıştırılan ölçülerle sade referans parça.
   - Sabit numaraları `SolidWorks.Interop.swconst.dll` yansımasıyla okundu (SW'ye dokunmadan): 691 swMultiCAD_Enable3DInterconnect, 579 swImportNeutralAssemblyStructureMapping (0 varsayılan, 1 çok parça, 2 çok gövdeli parça), 201 swSaveAssemblyAsPartOptions (1 tüm bileşenler, 2 dış bileşenler, 3 dış yüzler, 4 kullanıcı seçimi), 183 swImportStepConfigData, 220 swImportMultBodyAsPartData.

2. **Genel API / betik tuzakları** [SW'de kanıtlı, 2026-11-26]:
   - Kontrol.cs, adı "×" ile biten unsuru varsayılan ad sayıyor; adlarda "x" kullan.
   - Sabit adı `sgCOLINEAR` (tek L).
   - PowerShell değişkenleri büyük/küçük harf duyarsız: `$yOL` → `$script:yol`, `$k0` → `$K0`, `$b` → `$B` ezildi (üç ayrı ajanda yaşandı).
   - "SP" gibi takma adlar aynı adlı fonksiyonun önüne geçiyor.
   - Tek öğeli dizi dönüşte açılıyor: çağıranda `@(...)`; `return , $l` dönen işlev `Fonk | Where-Object` ile tek öğe gönderiyor, `(Fonk) | …` yaz.
   - `python -I` PYTHONIOENCODING'i yok sayar: `sys.stdout.reconfigure(encoding='utf-8')`.
   - Bash heredoc / `python -c` içinde Windows yolundaki `\a`, `\r`, `\03`, `\xC4` gibi diziler kaçışa dönüşüyor (bu dosyaya yazarken de yaşandı); yolu betik dosyasında, ham dizgiyle ya da `chr(92).join` ile kur.
   - Git Bash `sed -i` CRLF dosyayı LF'ye çeviriyor; Python `newline=''` kullan.
3. **Delik Sihirbazı (var olan delik)**:
   - Derinlik: GetDefinition → AccessSelections → HoleDepth → ModifyDefinition → ForceRebuild3; ayna ve "Hole Depth@… Profili" ölçüsü izliyor, kalıcı.
   - Tablo dışı boyut adı ("Ø2"): `def.ChangeStandard(8, 143, 'Ø2.0')` → ModifyDefinition; çap/derinlik/uç açısı korunur, FastenerSize salt okunur.
   - `[Delik]::Name2` adlandırılmış delikte yalnız konum taslağını yeniden adlandırıyor; "… Profili" taslağı elle.
   - Kör delik uç konisi etini ölçmek için ışını eksenden 0.02 kaydır (eksen koni tepesinden geçer, köşe vuruşu 0 verir). GetLoopCount delinmemiş konide de 2.
4. **Denklemler**: ileri atıf çalışıyor (EvaluateAll + ForceRebuild3 iki kez); sqr(), ^, Türkçe atıflı ifadeler kabul. "Denklem yaz, yoksa ekle" yardımcısıyla test değeri vermek sürücü ölçüye kalıcı denklem ekliyor: sürücü ölçüyü `SetSystemValue3` ile test et.
5. **Rollback içinde unsur ekleme**: EditRollback(3, ad) → unsurlar → EditRollback(1, ''). Tümünden kesim düzlem normalinin tersine gider; çevrilmiş ofset düzlemin normali temel düzleminkiyle aynı kalır.
6. **Geçici gövde**: Modeler.CreateBodyFromBox3 geç ve tipli bağlamada DISP_E_ARRAYISLOCKED; ICreateBodyFromBox2 null döndü. Çalışan yollar: (a) Face2.GetProjectedPointOn(+Y ışını) ile yüz yüksekliği (sınırı gözet), (b) ince dilim = gövde ∩ kendi ötelenmiş kopyası (Body2.Copy + ApplyTransform + Operations2 15901), (c) en çok batma için parça ∩ plunger kesişim kutusu.
7. **Montaj uç konumu**: Transform2 yazıp Rebuild yapılmazsa bileşen o konumda kalıyor; GetInterferences ve Measure bu konumu ölçüyor (mate'e aykırı eğik aks için kullanıldı). Ölçümden sonra konumu geri yaz.
8. **Dönen tuşta dur hesabı**: doğrusal yaklaşım (θ ≈ iniş/kol) dur açısını %1.3 fazla veriyor; dar payda rijit dönme bağıntısı kullan: DurAltY = PimY + u·T − (PimY − gövdeÜstü)·√(1+T²).
9. **STEP dışa aktarma (SW 2024, Türkçe)**: çıktı üç kodlamayı karıştırıyor (FILE_NAME/MSB adları cp1254, 'BİLİNMEY' UTF-8, 'HERHANG\xC4' kesik UTF-8) ve kendi \X2\ kaçışını küçük harf onaltılıkla yazıyor (standart büyük harf ister). Her dizgiyi ayrı çözüp \X2\hhhh\X0\ yap, küçük harfleri büyüt (`30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\Montaj\step_ascii.py`). Montaj STEP'inde yerleşim M = T(item_1)·T(item_2)⁻¹ (rep_2 alt ürün).
10. **STEP içe aktarma (LoadFile4)**: "Yeni SOLIDWORKS Belgesi" şablon penceresi COM çağrısını kilitliyor (446 sn). Start-Job ile SW pencerelerini tarayıp bu pencereye WM_CLOSE gönderen izleyici 1 sn'de kapattı, hata 0. Önerilen kalıcı yol (denenmedi): içe aktarmadan önce "her zaman varsayılan şablonu kullan" tercihini geçici aç.
11. **STL**: SaveStl ".STL" büyük uzantı yazıyor; Get-Item farkı göstermez, os.listdir + iki adımlı os.rename. Kapalılık denetiminde simetri düzlemindeki ±0 / 1e-14 köşeler sahte açık kenar gösterir; 1e-9 mm kaynakla da bak.
