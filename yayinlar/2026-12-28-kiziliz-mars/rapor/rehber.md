# Dosya ve hareket kılavuzu

## Ana teslim

- [SolidCraft KIZILIZ.sc](../cad/KIZILIZ.sc) kendi sekmesinde hazırlanmış 50 hareket grubu ve 1.342 katı içerir. 49 bağlantının biri sabit, diğerleri döner veya prizmatiktir. 19 oran ilişkisi vardır. Grubun her parçası içe aktarılmış temel katıdır. SolidCraft mafsalları ve doğrudan katı düzenleme kullanılabilir. Parametrik şekil geçmişi Python modüllerindedir.
- [Tam STEP](../cad/KIZILIZ.step) katlı direk ve bağlı kademeyle, [yüzey STEP](../cad/KIZILIZ_Yuzey.step) açık direk ve ayrılmış kademeyle kaydedildi. Her ikisi de 100 mm toplama kızağının açık durumunu gösterir. STEP dosyaları sabit duruşludur. Standart dosyaların içinde hareket denetleyicisi yoktur.
- [Alt sistemler](../cad/systems/), [50 hareket grubu](../cad/groups/), [tekil STEP parçaları](../cad/parts/), [parça listesi](../cad/BOM.csv), [aday rotor kafası](../cad/variant/PITCH_R2.step). Aynı şekil birden çok malzemede ve farklı montaj konumlarında tekrarlanabilir. P kodu yerel geometriyi, sıra numarası takılı örneği tanımlar. CAD koordinatları mm, dönüşler sağ el kuralı ile derecedir.
- [A3 teknik paftalar](../cad/drawings/KIZILIZ_Teknik.pdf) ve [DXF dizini](../cad/drawings/). Kesitler üçgenleştirilmiş sınırdan çıkarıldı. Yüzey işleme, kaynak, cıvata ön yükleri ve GD&T imalat resimlerinde kesinleştirilmelidir.

## Hareketler

[İnceleyici](../app/index.html) yerel dosyadan çalışır. Sol sürüş kolunu 7° hareket ettirerek sağ kolun karşı dönüşünü sınayın. Önce yüzey görünümünü seçin, ardından kolun numune ve direğin tarama demolarını oynatın. Sky Crane görünürken başlık ve kol serbest bırakılmaz. SolidCraft içinde otomatik çarpışma önleme veya kesme emniyeti varsaymayın.

| SolidCraft sürücüsü | İşlev | Örnek |
|---|---|---|
| J_L | Sol rocker | +7° → J_R ve J_D_PIN −7° |
| J_B_L, J_B_R | Bogie eklemleri | Yerel mafsal açıları |
| J_LIFT | Toplama kızağı | 0 açık, +100 mm toplanmış |
| J_SKY | Platformun göreli konumu | +620 mm → üç tambur +473,645° |
| J_MAST | Direk | −90° taşıma, 0° görev |
| J_A1–J_A5 | Kol | Katlı açıya eklenen beş değer |
| J_UAV, J_SHIELD | Aşağı yönde kızaklar | 295 mm ve 245 mm |
| J_ROT1 | Alt rotor | +40° → J_ROT2 −40°, R1T ve R2T ilgili göbeği izler |
| J_R1A | Ortak hatve | +2° → dört pala +2°, iki tabla ile altı piston +0,27925 mm |

Bütün halatlar, örgülü kablolar, çark diş profilleri ve hortumlar için fiziksel esneklik çözülmedi. SolidCraft'taki hatlar başlangıç boyunu temsil eder. Görsel askı boyu filmde ve uygulamada değiştirilir. Kademenin bağımsız uzaklaşması film çözücüsünde gerçekleşir. Bir sacın kalınlığı veya yerleşim değiştiğinde Python kaynakları, hareket bağlantıları, paftalar ve çarpışma denetimi birlikte yenilenmelidir.

## Görev filmi ve hareket arşivi

[Görev filmi](../film/KIZILIZ.mp4) 104 s, 24 kare/s ve 1.600 × 900 piksel. 14 bölüm, orijinal 3B sahneler ve temsili mekanik sesler içerir. Atmosfer, egzoz, toz, kabuk ve paraşüt biçimi görsel anlatımdır. Giriş kabuğu ile kanopi, araç ve Sky Crane STEP kapsamından ayrıdır. [Teknik çalışma](../film/Mekanizmalar.mp4) ve [patlatılmış montaj](../film/Patlatilmis.mp4) filmleri sekizer bölümden oluşur. [Ayrı videolar](../film/bolumler/) da bulunur.

Film, D26'nın 87,433 m/s düşey ve 6,690 m/s yatay başlangıç hızlarını ve D25'in 44 saniyelik kısa turunu kullanır. Simülasyon süreleri, 104 saniyelik filmde farklı oranlarda hızlandırıldı. Manyetik uçtaki taneler, gerçek bir tutunma deneyi yapılırsa gözlenebilecek durumu temsil eder. Hareketlerdeki kısa geçişler ve görsel efektler ölçüm için kullanılamaz.

## Denetim

[SolidCraft tutanağı](../kontrol/rev2.json) ve [katı hacimleri](../kontrol/rev2.csv) ana montaja aittir. [Hareket testi](../kontrol/test2.json), [STEP denetimi](../kontrol/checkstep.json), [çakışma denetimi](../kontrol/crosscheck.json), [tarayıcı günlüğü](../kontrol/viewer_r2.json) ve [video kontrolü](../kontrol/video.json) ayrı kayıtlardır.
