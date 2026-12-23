"""Şase: kaide plakası (modüllerin istediği açıklıklarla), dört köşe ayağı (98 in aralık), çevre kirişleri, ayar ayakları."""
from iskelet import *
KAIDE_ACIKLIK=[]; IZIN=[]
BILGI="31,75 mm kaide plakası çevre kirişlerine oturur. Dört ayar ayağı S1 planındaki gibi plakanın köşelerinin dışındadır: X aralığı yazılı 98 in (2489,2 mm), Y aralığı plandan. Profil kesitleri varsayım. Koruma kabini mekanizma görünsün diye modellenmedi."
E=80.0; XO,YO=sum(T.KAIDE_X)/2,sum(T.KAIDE_Y)/2; AX=[XO-T.AYAK_X/2,XO+T.AYAK_X/2]; AY=[YO-T.AYAK_Y/2,YO+T.AYAK_Y/2]      # ayak eksenleri
DV=[dict(id="SA_kalinlik",ne="kaide kalınlığı",nominal=T.KAIDE_KALINLIK,tol=.01,birim="mm",sinif="Ö",kaynak="INST 98.1",olcum="SA_kaide Z aralığı"),dict(id="SA_boy",ne="kaide X uzunluğu",nominal=T.KAIDE_X[1]-T.KAIDE_X[0],tol=.01,birim="mm",sinif="Ö",kaynak="S1 plan",olcum="SA_kaide X aralığı"),dict(id="SA_en",ne="kaide Y genişliği",nominal=T.KAIDE_Y[1]-T.KAIDE_Y[0],tol=.01,birim="mm",sinif="Ö",kaynak="S1 plan",olcum="SA_kaide Y aralığı"),
    dict(id="SA_ayak_x",ne="ayak eksenleri arası, X",nominal=T.AYAK_X,tol=.05,birim="mm",sinif="B",kaynak="S1 s.2 (98 in)",olcum="SA_taban_00 ile SA_taban_10 silindir eksenleri"),dict(id="SA_ayak_y",ne="ayak eksenleri arası, Y",nominal=T.AYAK_Y,tol=.05,birim="mm",sinif="Ö",kaynak="S1 plan",olcum="SA_taban_00 ile SA_taban_01 silindir eksenleri")]
def kur(m,acikliklar=()):
    m.grup("SA"); m.uzuv("SA_sase","SA",sabit=True); X,Y=T.KAIDE_X,T.KAIDE_Y; h=T.KAIDE_KALINLIK; m.kutu("SA_kaide",X,Y,(-h,0))
    for a in acikliklar:
        if a[0]=="daire": m.delik("SA_kaide",a[3],(a[1],a[2],-h-1),(0,0,1),h+2)
        else: m.kutu(None,a[2],a[3],(-h-1,1),a[1],"cut","SA_kaide")
    m.renk("dokum","SA_kaide"); e=E/2; zt=-h-.05; g=[]
    for i,x in enumerate(AX):
        for j,y in enumerate(AY):
            n=f"SA_ayak_{i}{j}"; m.kutu(n,(x-e,x+e),(y-e,y+e),(-790,zt)); g.append(n); a=f"SA_ayar_{i}{j}"; m.sil(a,36,(x,y,-815),(0,0,1),24.95); t=f"SA_taban_{i}{j}"; m.sil(t,110,(x,y,-840),(0,0,1),24.95); m.renk("celik",a); m.renk("siyah",t)
        n=f"SA_ust_y{i}"; m.kutu(n,(x-e,x+e),(AY[0]+e+.05,AY[1]-e-.05),(zt-60,zt)); g.append(n)
        n=f"SA_alt_y{i}"; m.kutu(n,(x-e+10,x+e-10),(AY[0]+e+.05,AY[1]-e-.05),(-760,-700)); g.append(n)
    for j,y in enumerate((Y[0]+10,Y[1]-10-E)):                    # plakayı uzun kenarları boyunca taşıyan kirişler, uç kirişleri arasında
        n=f"SA_ust_x{j}"; m.kutu(n,(AX[0]+e+.05,AX[1]-e-.05),(y,y+E),(zt-60,zt)); g.append(n)
        n=f"SA_alt_x{j}"; m.kutu(n,(AX[0]+e-9.95,AX[1]-e+9.95),(y+10,y+E-10),(-760,-700)); g.append(n)
    m.renk("mavi",*g)
