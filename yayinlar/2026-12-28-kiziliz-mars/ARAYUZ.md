# KIZILİZ / 01 · Alt sistem sözleşmesi
Bu dizin proje köküdür. CAD modülleri src/*.py içine yazılır. Her modül def build(m): ile başlar. from math import ... serbest. Tüm parçalar mm birimiyle dünya konumunda, +X burun +Y sol +Z yukarı. m nesnesini ana tasarımcı hazırlıyor. Aşağıdaki imzalar sabit. Düz string grup adı (ASCII), Türkçe parça adı, materyal kodu. Her çağrı yeni bir katı veya çok katılı modül. Aynı isim serbest. Tüm uzunluklar pozitif, vektörler liste veya tuple.
```
m.box(group,name,mat,center,(dx,dy,dz),rot=(0,0,0)) # merkez, Euler derece önce X sonra Y sonra Z
m.cyl(group,name,mat,a,b,r,ri=0) # uçtan uca, ri delik yarıçapı
m.cone(group,name,mat,a,b,r1,r2) # dolu kesik koni
m.beam(group,name,mat,a,b,w,h) # kiriş a-b ekseninde, w yatay en (Z çapraz eksen), h kalan
m.poly(group,name,mat,points,vec,holes=[]) # düzlemsel 3B nokta dizisi, ilk noktayı tekrarlama, vec 3B ekstrüzyon vektörü. holes aynı düzlemde poligon listesi.
m.joint(group,parent,pivot,axis,lo,hi,kind='revolute') # derece, sağ el. slider için mm. Sürekli dönüşte -3600,3600.
```
Malzeme kodları yalnızca white (kırık beyaz seramik kaplı Al), alu, steel, ti, gold (kehribar MLI), black (grafit), carbon, copper (turuncu anodize), cyan (turkuaz lens), glass (koyu optik), red (işaret), blue (PV), niti, wire. Her grup bir SolidCraft bileşenidir. Grubun her katısı ayrı düzenlenebilir. Sürekli küçük parçalar için toplamı sınırlayın. Toplam 900–1300 parça hedefi. Kablo m.cyl 2–4 kesit. Görünen detayları tasarla. İç içe hacimler ve dekoratif boşta kalan parçalar olmasın. Basit oturtma yüzeyleri, ince gerçek duvarlar kullan. Netlik ve estetik için beyaz, grafit, turuncu, altın ve titanyum ana renkler. Her modülü ayrı dosyaya yaz. Sadece kendi dosyanı düzenle, bağımlılıksız yaz. Derleme ve genel modelleme bende.
## Birleşim
- BODY ana, şasi x±1000 y±700 z650..1100. Isı üretici arka x<-1000. Güverte z1100. Üç askı kulağı (760,±620,1180),(-850,0,1180). Değişmeyen şasi kütlesi ve tüm araç toplam 820 kg hedef. Sol/sağ teker x 1100,0,-1100 y ±1110 z300 dış R300 en230. Açık duruş. Rocker ana mafsal (0,±835,850) Y ekseninde, bogie (-550,±867,610). Z ekseninde 4 köşe yönlendirme. Diferansiyel içte iki ters hareketli eş konik dişli. Ana mile ayrılan boşluk x±100 z750..950. 
- Grubun adı BODY, sabit alt birimler BODY içinde. Kol omuz (1160,-400,930) katlı, y doğrultusuna. Direk (650,330,1140) dik. Y ekseninde -90° geriye katlanır. Direk boyu 950, başlık 500 mm en. Katlanınca başlık çatıyla çarpışmamalı, gerekirse pivotu yükseltin ve bildirin. Arka sağ anten x=-670 y=-370. 
- Drone orta altta. Tüm koruma ve bağlantılar x±740 y±425 z245..650 içinde. Eş eksenli 1280 mm çap karşılıklı iki çift pala X yönünde hizalı taşınır. Drone nominal ayakları z=295, üstü <=625. 1.95 kg. Bırakılan kalkan zeminde kalır, rover başka düz alana gider. 295 mm askı düzeni ile yumuşak bırakma. Çıkışta teker ve iç süspansiyona çarpmadan altından geçilir.
- SKY platform gövdesi merkezi z=2150, alt sınırı 1600, motorlar dışarı doğru 15° eğik köşelerde ikişer, ±1450 mm sınır içinde. Katlı direk ve kol ile iniş. 510 kg kuru, 340 kg kullanılabilir akışkan varsayımı. Ana montajın sergi konumunda direk AÇIK olduğu için merkezi geçiş bırakın veya SKY grubunu ayrıca yükseltip askıları görselleştireceğim. 
- Öntasarım kütleleri bütçe değerleri. Temsilî katı malzeme hacimlerinden doğrudan uçuş kütlesi türetilmez. 

