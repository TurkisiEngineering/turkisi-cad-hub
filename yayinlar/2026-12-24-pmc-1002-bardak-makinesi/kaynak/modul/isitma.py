"""Dip ısıtma istasyonları: DI = dip ısıtma (mandren istasyonu k=3), DI1 = ön dip ısıtma / "reformer heat station" (k=1). Önekler DI_ ve DI1_.
Kaynaklar: S1 planı (istasyon adları ve yeri), SB 183.1 + INST 90.3 (iki istasyon da yaylı: istasyon başına iki SP-12136 yay), US4490130A
(meme çevrimin yaklaşık yarısında geride, istasyon mili endeks başına bir tur). Memenin, ısıtıcının ve kızağın ölçüleri yayımlanmamıştır: V.
İki istasyonu aynı kurucu (istasyon) kurar; yalnız kafa farklıdır. Yerel çerçeve: orijin istasyon mili ekseni, +x mandrene, +z yukarı.
Kızak parçaları strok s=0 (geri) konumundaki x değerleriyle yazılır, θ=0 yasa değeri kadar ileride çizilir.
Sınıflar: B belgede yazan, Ö çizimden ölçeklenen, H hesaplanan, V varsayım."""
from iskelet import *
HZ=T.Z_MANDREN
IST=dict(DI=dict(c=c_ist(T.M0,T.ACI_M[3],T.RS_DI),yasa="di",mafsal="J_di",Z0=-190),DI1=dict(c=c_ist(T.M0,T.ACI_M[1],T.RS_DI1),yasa="di1",mafsal="J_di1",Z0=-190))
C=IST["DI"]["c"]
# ---- yerel x'te ürün: disk düzlemi 144, disk eteği ucu 137,65, bardak taban kenarı 136,4, kıvrılmamış gövde kenarı 129,6
X_DISK=T.RS_DI-T.R_UC; X_KENAR=T.RS_DI-T.R_ETEK
# ---- kam: arka takipçi. Yaylar kızağı ileri iter, kam geri çeker; takılmada takipçi kamdan ayrılır (V)
R_MAK=19.05; B_MAK=22.225                  # V: 1,5 in x 7/8 in takipçi
RHO_GERI=122.6                             # H: basınç açısı ≤30° olacak en küçük yuvarlak değer (temas 63,5..103,5 mm)
Z_KAM,H_KAM=49.0,22.0
Y_RAY,Z_RAY,D_RAY=70.0,104.0,25.0          # V: iki yuvarlak kılavuz mil
Z_K0,Z_K1=85.0,123.0                       # V: kızak plakasının alt ve üst yüzü
YAY_N,YAY_TEL,YAY_D=8,5.0,36.0             # H: 330/dk kızak ivmesinden (kuvvet.py); yay adedi istasyon başına iki (B, SB 183.1)
_th=np.arange(0,360,.25); _BA=np.degrees(np.arctan(np.abs(np.degrees(T.Y["di"].vua(_th)[1]))/(RHO_GERI-T.Y["di"](_th)))).max(); _RE=egrilik(kam_oteleme(lambda th:RHO_GERI-T.Y["di"](th),180,1,R_MAK,1440)[0])[0]
KAIDE_ACIKLIK=[("daire",float(q["c"].o[0]),float(q["c"].o[1]),104.0) for q in IST.values()]
def ozdes(m,c,adet):
    """son kesme/ekleme unsurunu c'nin z ekseni etrafında çoğalt"""
    m.komut("solid.pattern.circular",features=[m.k[-1]["params"]["name"]],axis=dict(origin=fl(c.o),dir=fl(c.z)),count=adet,name=m._ad("oz"))
def govde_desen(m,ad,c,adet):
    m.komut("solid.pattern.circular",bodies=[ad],axis=dict(origin=fl(c.o),dir=fl(c.z)),count=adet,name=m._ad("gd"),body_name_template=ad+"_{i}"); return [ad]+[f"{ad}_{i}" for i in range(1,adet)]
def sarim(m,ad,uz,k,x,y,hatve):
    """tek sarımlık yay parçası; ek yeri alta bakar"""
    m.komut("solid.coil",base=fl(k.p((x,y,Z_RAY))),axis=fl(k.v((1,0,0))),diameter=YAY_D,section_size=YAY_TEL,pitch=hatve,revolutions=1,name=ad+"_sarim",body_name=ad,operation="new"); m.govdeler[ad]=uz
def istasyon(m,kod,c,yasa,mafsal,Z0):
    y=T.Y[yasa]; x0=float(y(0)); k=c.oteki((x0,0,0)); h=k.oteki((0,0,HZ),(0,0,1),(1,0,0)); P=kod+"_"; n=lambda a:P+a
    m.grup(kod)
    # ================================================================ sabit gövde: U kesitli döküm, iki uçta kılavuz mil yatakları
    m.uzuv(n("sabit"),kod,sabit=True); s=n("sasi"); xz=c.oteki((0,110,0),(1,0,0),(0,-1,0))
    m.profil(s,xz,[(-166,0),(124,0),(124,124),(109,124),(109,18),(-150,18),(-150,124),(-166,124)],220)
    m.sil(None,102,(0,0,-52),(0,0,1),54,c,"join",s); m.kutu(None,(-170,130),(-42,42),(30,84),c,"cut",s); m.kutu(None,(-170,130),(-36,36),(97,130),c,"cut",s)
    m.delik(s,60,(0,0,-53),(0,0,1),80,c); m.delik(s,80,(0,0,-1),(0,0,1),20,c); m.delik(s,80,(0,0,-53),(0,0,1),21,c)
    for q in (1,-1): m.delik(s,D_RAY+.04,(-170,q*Y_RAY,Z_RAY),(1,0,0),300,c)
    m.boru(n("rulman_ust"),79.96,40.2,(0,0,-1),(0,0,1),18,c); m.boru(n("rulman_alt"),79.96,40.2,(0,0,-50.5),(0,0,1),18,c)
    for i,(x,yy) in enumerate([(-134,88),(92,92),(92,-92),(-134,-88)]): m.sil(n(f"kaide_civata{i+1}"),18,(x,yy,18),(0,0,1),11,c)
    for ad,q in (("sol",1),("sag",-1)):
        m.sil(n("ray_"+ad),D_RAY,(-166,q*Y_RAY,Z_RAY),(1,0,0),290,c); m.sil(None,38,(-150,q*Y_RAY,Z_RAY),(1,0,0),3,c,"join",n("ray_"+ad))
        m.kutu(n("kapak_"+ad),(-166,124),(q*110,q*113),(4,90),c)
    # yay sıkışık boyu: yatak pulu -147 ile kızak pulu -91 arası (geri konum); sarımlar 0, 1/4, 1/2, 3/4, 1 oranında hareket eder
    XA,XB=-147+YAY_TEL/2,-91-YAY_TEL/2; ad_=(XB-XA-YAY_TEL-.1)/YAY_N; HT=ad_+YAY_TEL+.1
    for q in (1,-1): sarim(m,n(f"yay{'1' if q>0 else '2'}_s1"),n("sabit"),c,XA,q*Y_RAY,HT)
    m.renk("mavi",s); m.renk("takim",n("ray_sol"),n("ray_sag")); m.renk("celik",n("rulman_ust"),n("rulman_alt")); m.renk("cam",n("kapak_sol"),n("kapak_sag"),opak=.28); m.renk("siyah",*[n(f"kaide_civata{i}") for i in range(1,5)])
    # ================================================================ istasyon mili + plaka kam
    ml=ist_mil(m,kod,c,Z0,Z_KAM+H_KAM/2,40,kod)
    m.sil(None,60,(0,0,18),(0,0,1),Z_KAM-H_KAM/2-18,c,"join",ml+"_govde"); m.sil(None,54,(0,0,-55.5),(0,0,1),4.5,c,"join",ml+"_govde")
    e,_=plaka_kam(m,n("kam"),c.oteki((0,0,Z_KAM-H_KAM/2)),lambda th:RHO_GERI-y(th),180,R_MAK,H_KAM,40.0)
    m.sil(n("kam_kapak"),58,(0,0,Z_KAM+H_KAM/2),(0,0,1),5,c); m.sil(None,8,(20,0,Z_KAM+H_KAM/2+4.5),(0,0,1),5,c,"join",n("kam_kapak")); ozdes(m,c,3)
    m.renk("celik",ml+"_govde",n("kam_kapak")); m.renk("kam",n("kam"))
    # ================================================================ kızak: T biçimli plaka, burçlar, arka takipçi
    m.uzuv(n("kizak"),kod); g=n("kizak_govde")
    m.profil(g,k.oteki((0,0,Z_K0)),[(-88,-92),(60,-92),(60,92),(-88,92),(-88,24),(-142,24),(-142,-24),(-88,-24)],Z_K1-Z_K0)
    for ad,q in (("sol",1),("sag",-1)): m.delik(g,33,(-89,q*Y_RAY,Z_RAY),(1,0,0),150,k); m.boru(n("burc_"+ad),33,D_RAY+.2,(-88,q*Y_RAY,Z_RAY),(1,0,0),148,k); m.boru(n("yay_pul_"+ad),42,D_RAY+1,(-91,q*Y_RAY,Z_RAY),(1,0,0),3,k)
    m.boru(n("makara"),2*R_MAK,15.95,(-RHO_GERI,0,Z_KAM-B_MAK/2),(0,0,1),B_MAK,k); m.sil(n("saplama"),15.875,(-RHO_GERI,0,Z_KAM-B_MAK/2-1.5),(0,0,1),Z_K1-Z_KAM+B_MAK/2+13.5,k); m.sil(None,24,(-RHO_GERI,0,Z_KAM-B_MAK/2-3.5),(0,0,1),3,k,"join",n("saplama"))
    m.delik(g,15.875,(-RHO_GERI,0,Z_K0-1),(0,0,1),Z_K1-Z_K0+2,k); m.boru(n("makara_ara"),26,15.9,(-RHO_GERI,0,Z_KAM+B_MAK/2+.6),(0,0,1),Z_K0-Z_KAM-B_MAK/2-.6,k); m.boru(n("makara_somun"),25,15.9,(-RHO_GERI,0,Z_K1),(0,0,1),11,k)
    # ısıtıcı ayağı: taban, nervür, üstte iki eyer
    b=n("ayak"); m.profil(b,k.oteki((0,8,0),(1,0,0),(0,-1,0)),[(-84,134),(50,134),(34,196),(34,218),(12,218),(12,206),(-92,206),(-92,218),(-112,218),(-112,196)],16)
    m.kutu(None,(-86,54),(-58,58),(Z_K1,135),k,"join",b); m.delik(b,40,(-28,10,170),(0,-1,0),20,k)
    for i,(x,yy) in enumerate([(-74,42),(42,42),(42,-42),(-74,-42)]): m.sil(n(f"ayak_civata{i+1}"),14,(x,yy,135),(0,0,1),8,k)
    # elektrikli hava ısıtıcı: arka dağıtıcı, altı borulu demet, ön toplayıcı, meme boynu
    m.donel(n("dagitici"),h,[(0,-114),(48.7,-114),(48.7,-92),(0,-92)]); q=n("isitici_boru"); m.sil(q,23,(32,0,-92),(0,0,1),104,h); B=govde_desen(m,q,h,6)
    m.donel(n("toplayici"),h,[(0,12),(48.7,12),(48.7,34),(14,60),(14,72),(10,72),(10,60),(40,32),(40,17),(0,17)])
    m.boru(n("kelepce"),96,87.2,(-46,0,HZ),(1,0,0),10,k); m.kutu(n("klemens"),(-113,-70),(-24,24),(HZ+48.7,HZ+82),k); m.sil(None,14,(-70,0,HZ+66),(1,0,0),14,k,"join",n("klemens"))
    m.donel(n("hava_giris"),h,[(0,-114),(0,-132),(13,-132),(13,-124),(22,-124),(22,-114)])
    ye=m._ad("es"); m.eskiz(ye,k.oteki((-132.05,0,HZ),(-1,0,0),(0,1,0))); m.komut("sketch.spline.fit_point",points=[fl(q_) for q_ in ((0,0),(5,0),(10,0),(25,-3.5),(46,-20),(56,-48),(57,-84))]); m.komut("sketch.finish")
    m.komut("solid.pipe",path_sketch=ye,path=["s1"],diameter=22.0,wall=3.0,name=n("hortum"),body_name=n("hortum"),operation="new"); m.govdeler[n("hortum")]=n("kizak")
    X=kafa(m,kod,n,k,h)
    for q in (1,-1): sarim(m,n(f"yay{'1' if q>0 else '2'}_s{YAY_N}"),n("kizak"),k,XA+(YAY_N-1)*ad_,q*Y_RAY,HT)
    m.renk("turuncu",g); m.renk("bronz",n("burc_sol"),n("burc_sag")); m.renk("takim",n("makara")); m.renk("dokum",b); m.renk("celik",n("saplama"),n("makara_ara"),n("yay_pul_sol"),n("yay_pul_sag"),n("kelepce"),n("hava_giris"),*B)
    m.renk("alu",n("dagitici"),n("toplayici")); m.renk("siyah",n("makara_somun"),n("klemens"),n("hortum"),*[n(f"ayak_civata{i}") for i in range(1,5)])
    m.kayma(mafsal,n("sabit"),n("kizak"),(x0,0,Z_RAY),(1,0,0),c); m.kam_bag("J_mil_"+kod,mafsal,e,(x0-RHO_GERI,0,Z_KAM),R_MAK,n("kizak"),(1,0,0),c,flip=FLIP[kod])
    for i in range(1,YAY_N-1):       # ara sarımlar: yay boyuyla orantılı yer değiştirir
        u=n(f"yay_sarim{i+1}"); f=i/(YAY_N-1); ks=c.oteki((x0*f,0,0)); m.uzuv(u,kod)
        for q in (1,-1): sarim(m,n(f"yay{'1' if q>0 else '2'}_s{i+1}"),u,ks,XA+i*ad_,q*Y_RAY,HT)
        m.kayma(f"{mafsal}_yay{i+1}",n("sabit"),u,(x0*f,0,Z_RAY),(1,0,0),c); m.bagla(mafsal,f"{mafsal}_yay{i+1}",f)
    m.renk("sari",*[n(f"yay{q}_s{i}") for q in (1,2) for i in range(1,YAY_N+1)])
FLIP=dict(DI=None,DI1=None)
def kafa(m,kod,n,k,h):
    a=n("meme")
    if kod=="DI":      # girintiye giren halka meme (yarıçap 25,5) + gövde ucunu dıştan saran başlık (iç yarıçap 34,2)
        m.donel(a,h,[(10,72),(16,72),(16,78),(25.5,83),(25.5,100),(0,100),(0,97),(22.5,97),(22.5,85),(10,79)])
        for x in (89,94): m.sil(None,2.2,(0,0,x),(1,0,0),30,h,"cut",a); ozdes(m,h,24)
        q=n("baslik"); m.donel(q,h,[(16,72.5),(37.5,72.5),(37.5,100),(34.2,100),(34.2,75.5),(16,75.5)]); m.sil(None,7,(26,0,71),(0,0,1),6,h,"cut",q); ozdes(m,h,10); m.renk("bronz",a); m.renk("celik",q)
    else:              # biçim halkası: arkadaki bilezik (yarıçap 29,33) etek ucunu ölçüye açar, burundaki jetler etek köküne üfler
        m.donel(a,h,[(10,72),(16,72),(16,80),(26,88),(29.33,93),(29.33,99),(27.6,100),(27.6,102.4),(26.8,103),(0,103),(0,102.1),(24,102.1),(24,89.5),(10,80)])
        m.sil(None,1.6,(0,0,101.0),(1,0,0),30,h,"cut",a); ozdes(m,h,24); m.sil(None,5,(30.3,0,88),(0,0,1),12,h,"cut",a); ozdes(m,h,8)
        q=n("yansitici"); m.donel(q,h,[(16,73),(36,73),(36,75),(16,75)]); m.renk("bronz",a); m.renk("celik",q)
def kur(m):
    for kod,q in IST.items(): istasyon(m,kod,**q)
IZIN=[(k+"_hava_giris",k+"_hortum","hortum hava girişine takılıdır; uç kenarı 0,005 mm gömülür") for k in ("DI","DI1")]+[("DI1_kizak","MandrenTareti","REF_bardak1 k=1 istasyonunda gerçekte yoktur: gövde kartonu k=2 (sarma) istasyonunda sarılır. DI1 biçim halkası yalnız mandren ucundaki dip diskinin eteği içine girer; mandrene ve diske değmez.")]
ETEK_IC=T.D_MANDREN/2-T.DIP_ETEK*T.tanK-T.T_DIP       # disk eteği ucunun iç yarıçapı (29,38)
def _d(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=nominal,tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
_V="yayımlanmamış, tasarım varsayımı"
DV=[]
for _k,_j in (("DI","J_di"),("DI1","J_di1")):
    DV+=[_d(_k+"-1","kızak stroku",40.0,.01,"mm","V",_V,f"{_j} θ=100 ile θ=300 farkı"),
         _d(_k+"-2","yay adedi",2,0,"adet","B","SB 183.1 (2 x SP-12136), INST 90.3 (yaylı istasyon uyarısı)",f"{_k}_yay1_s*, {_k}_yay2_s* gövdeleri"),
         _d(_k+"-3","kam temas yarıçapı, kızak geride",RHO_GERI-R_MAK,.01,"mm","H","basınç açısı sınırından",f"{_k}_kam: mil ekseninden takipçi yönünde kam yüzü, θ=300"),
         _d(_k+"-4","kam temas yarıçapı, kızak ileride",RHO_GERI-R_MAK-40,.01,"mm","H","strok 40 mm",f"{_k}_kam: aynı ölçü, θ=100"),
         _d(_k+"-5","takipçi çapı",2*R_MAK,.01,"mm","V","1,5 in standart takipçi seçildi",f"{_k}_makara dış çapı"),
         _d(_k+"-6","en büyük basınç açısı",round(float(_BA),1),.2,"°","H","sınır 30°","T.Y yasası ve RHO_GERI ile hesap"),
         _d(_k+"-7","merkez eğrisinin en küçük dışbükey eğrilik yarıçapı",round(float(_RE),1),.2,"mm","H","takipçi yarıçapı 19,05'ten büyük olmalı","egrilik(M)"),
         _d(_k+"-8","istasyon mili çapı",40.0,.01,"mm","V",_V,f"Mil_{_k}_govde çapı"),
         _d(_k+"-9","kafa ekseninin kaide üstünden yüksekliği",T.Z_MANDREN,.01,"mm","H","mandren merkezi (INST 106.1, B) ile eş eksenli",f"{_k}_meme ekseni Z")]
DV+=[_d("DI-10","meme ucu ile disk düzlemi arası, ileri konum",4.0,.02,"mm","V",_V,"DI_meme - REF_mandren3 uzaklığı, θ=100"),
     _d("DI-11","meme ile gövde kartonu arası radyal boşluk",round(float(T.r_mandren(T.R_ETEK))-25.5,2),.05,"mm","H","kıvrılmamış kenarın iç yarıçapı 28,82","DI_meme - REF_bardak3 uzaklığı, θ=100"),
     _d("DI-12","dış başlık ile gövde kartonu arası boşluk",3.0,"en az","mm","H","sözleşme koşulu ≥3 mm","DI_baslik - REF_bardak3 uzaklığı, θ=100"),
     _d("DI1-10","biçim halkası yarıçapı",29.33,.01,"mm","H",f"disk eteği ucunun iç yarıçapı {ETEK_IC:.2f} mm eksi 0,05","DI1_meme bilezik çapı / 2"),
     _d("DI1-11","halka ucu ile disk düzlemi arası, ileri konum",1.0,.02,"mm","V",_V,"DI1_meme - REF_mandren1 uzaklığı, θ=100")]
BILGI=("Dip ısıtma istasyonları. k=1'deki ön ısıtma (S1'deki adı REFORMER HEAT STATION) dip diskinin eteğini sıcak havayla ısıtır ve bir halkayla ölçüsüne açar; "
 "k=3'teki dip ısıtma, disk eteğini ve gövde kartonunun taşan ucunu içeriden üfleyen halka memeyle ısıtır, dış başlık havayı uçta tutar. "
 "İki istasyon da ana mille 1:1 dönen dikey milden sürülür: iki yay kızağı mandrene iter, plaka kam arka takipçiyi çekerek geri alır; sıkışmada takipçi kamdan ayrılır. "
 "Yayların varlığı ve adedi SB 183.1 ile INST 90.3'te yazar. Kam, kızak, ısıtıcı ve meme ölçüleri ile yayın ileri itme yönü yayımlanmamıştır, tasarım varsayımıdır.")
