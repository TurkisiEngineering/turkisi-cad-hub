"""Ağız taretinin çevresindeki istasyonlar: tampon-yağlama (k=1, YG), ön kıvırma (k=2, OK), son kıvırma (k=3, SK), kapak kanalı yeri (k=4, yalnız ped), tahliye (k=5)."""
from iskelet import *
BILGI=("Ağız taretinin dört istasyonu. Ön ve son kıvırma, PMC'nin radyal istasyon düzenindedir: kaideye oturan döküm yatakta 1:1 dikey mil, üst üste iki eşlenik plaka kam, 50,8 mm iki makara ve V raylı kızak "
 "(dip son işlem istasyonunun SB 235.1 ve US5569143A çizimlerinden). Üst kam kızağı ilerletir, alt kam geri çeker; ikisi hep temastadır. Kalıp başı aşırı yük yayıyla öne basılır: ön kıvırma kesik kenarı dışa döndürür, "
 "son kıvırma alt kalıp kanalına karşı 3,5 mm kıvrımı kapatır. Tampon-yağlama birimi, dip hazırlama gövdesi ile ön kıvırma arasındaki dar boşluğa sığsın diye ayrı küçük bir kam mili (YG), külbütör kol ve biyelle çalışır: "
 "kam geri çeker, yay ileri basar; 45 mm kurs bardak dibine yetişmediği için takım ağız kenarına basan yaylı halka ve ağız içini yağlayan keçedir. Tahliyede iticinin gevşettiği bardak hava memeleriyle saydam kanala üflenir. "
 "Kapak kanalı istasyonu PMC-1002 föyünde seçenektir; burada yalnız kaide pedi vardır.")
# ---------------------------------------------------------------- ölçüler
ZE=T.Z_MANDREN                                                       # takım ekseni
RI0,RG0=76.0,108.0                                                   # V: ileri kam makarası (ev, geri konum) ve geri kam makarası; PMC'de 84,1 / 106,4 (Ö)
RM=25.4; KK=28.6; ZG,ZI=23.8,58.8                                    # B: 2 in makara · Ö SB 235.1: kam kalınlığı, alt ve üst kam altı
YR=87.0; VA=76.0; ZR=104.3                                           # yatak iç yarı genişliği (V), V ray tepe konumu (V; Ö 83,5 mm ±100 bölgeye sığmadı), ray ekseni (Ö 104)
BOSV=0.07                                                            # ray V yüzünde y boşluğu; yüze dik 0,05
CI=lambda R:41.3+(R-T.A_AGIZ)*T.tanK                                 # H: bardak iç yarıçapı, ağız tareti yarıçapı R'de
RORT=(T.BARDAK_AGIZ-T.KIVRIM)/2                                      # H: kıvrım orta yarıçapı 43,05
YUZ=dict(OK=T.R_KALIP+5.0,SK=T.R_KALIP+0.15)                         # V: tam ilerideyken kalıp yüzünün taret yarıçapı
KANAL=dict(OK=2.4,SK=T.KIVRIM/2)                                     # kanal yarıçapı: ön V, son H
TERS=dict(OK=True,SK=None)                                             # joint.cam makaranın tarafını kızağın ağırlık merkezinden seçiyor; OK kızağında merkez milin arkasında kaldığı için çevrilir (ölçümle doğrulandı)
PILOT=dict(OK=11.0,SK=10.5)                                          # V: kılavuz koninin yüzden taşması
# tampon-yağlama (c_kol çerçevesi: R dışa, w ön kıvırmaya doğru)
PK=np.array([388.0,150.0]); KM=np.array([316.0,113.0]); BKOL,LBIY,RKOL,RMT=115.0,49.0,58.0,15.875   # V; makara CF 1 1/4 (31,75)
RP0,WP=328.0,42.0; QY=np.array([334.0,192.0]); KOL3=40.0             # biyel pimi (ev), yay kartuşu sabit pimi, kolun üçüncü ucu
def kol_acisi(th):
    """tampon yasasından külbütör açısı (rad): biyel ile kapalı çevrimin ters çözümü"""
    x=RP0-np.asarray(T.Y["yaglama"](th),float); d=np.stack([x-PK[0],np.full_like(x,WP-PK[1])],-1); D=np.linalg.norm(d,axis=-1); a=(D**2+BKOL**2-LBIY**2)/(2*D); h=np.sqrt(BKOL**2-a*a); u=d/D[...,None]; n=np.stack([-u[...,1],u[...,0]],-1)
    q=a[...,None]*u+h[...,None]*n; q2=a[...,None]*u-h[...,None]*n; q=np.where((q[...,:1]>q2[...,:1]),q,q2); return np.arctan2(q[...,1],q[...,0])
def kol_nokta(th,r): a=kol_acisi(th); return PK+r*np.stack([np.cos(a),np.sin(a)],-1)
kartus_boyu=lambda th:np.hypot(*(kol_nokta(th,-KOL3)-QY).T)             # sabit pim - kolun üçüncü ucu
YAY_YG=dict(d=5.0,D=27.0,tur=10,na=8,Lk=57.5)                          # H: kartuş yayı (kuvvet.py)
makara_yg=lambda th:kol_nokta(th,RKOL)-KM
def kam_sayilari():
    """basınç açısı ve merkez eğrisinin en küçük eğrilik yarıçapı"""
    th=np.arange(0,360,.25); d=math.radians(.25); S={}
    for k in ("ok","sk"):
        for n,f,a in (("ileri",lambda t:RI0+T.Y[k](t),0),("geri",lambda t:RG0-T.Y[k](t),180)): r=f(th); S[k+"_"+n]=(math.degrees(np.arctan(np.abs(np.gradient(r,d))/r).max()),egrilik(kam_oteleme(f,a,1,RM,720)[0])[0])
    q=makara_yg(th); v=np.gradient(q,d,axis=0); t=v-np.stack([-q[:,1],q[:,0]],1); n=np.stack([-t[:,1],t[:,0]],1)/np.linalg.norm(t,axis=1)[:,None]; a=kol_acisi(th); y=np.stack([-np.sin(a),np.cos(a)],1)
    S["yg"]=(math.degrees(np.arccos(np.clip(np.abs((n*y).sum(1)),0,1)).max()),egrilik(kam_salinim(makara_yg,1,RMT,720)[0])[0]); return S
_K=kam_sayilari()
C_OK,C_SK,C_K4=(c_ist(T.A0,T.ACI_A[k],R) for k,R in ((2,T.RS_OK),(3,T.RS_SK),(4,440.0)))
C_YG=c_kol(T.A0,T.ACI_A[1]); C_TH=c_kol(T.A0,T.ACI_A[5]); YG_MIL=C_YG.oteki((KM[0],KM[1],0))
TAHLIYE_YOL=dict(R_giris=296.0,R_donus=360.0,RB=160.0,Z_ust=692.0)                                    # bardağın kanal içindeki orta çizgisi: R boyunca düz, RB yayla yukarı, dikey (C_TH çerçevesi)
KAIDE_ACIKLIK=[("daire",*[round(float(q),3) for q in C_OK.o[:2]],126.0),("daire",*[round(float(q),3) for q in C_SK.o[:2]],126.0),("daire",*[round(float(q),3) for q in YG_MIL.o[:2]],60.0)]
KAYIS=[("OK","YG",-76.0)]                                                # tampon-yağlama milini kaide altından ön kıvırma mili sürer (tahrik.kayis)
IZIN=[("AI_OK_kalip","IS_A2_govde","ön kıvırma kanalı kesik kenarı dışa kıvırır; iş parçası geldiği (kıvrılmamış) haliyle çizilidir"),
      ("AI_SK_kalip","IS_A3_govde","son kıvırma kanalı ön kıvrılmış kenarı 3,5 mm kıvrıma kapatır; iş parçası geldiği haliyle çizilidir"),
      ("AI_OK_kalip","REF_agiz2","ön kıvırma kanalı kesik kenarı kıvırır; REF_agiz kıvrılmamış kenardır (iş parçası şekil değiştirir)"),
      ("AI_SK_kalip","REF_agiz3","son kıvırma kanalı kenarı 3,5 mm kıvrıma kapatır; REF_agiz kıvrılmamış kenardır (iş parçası şekil değiştirir)")]
def _d(id,ne,nom,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=round(float(nom),3),tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
DV=[_d("AI_eksen_z","ön/son kıvırma takım ekseni yüksekliği",ZE,.01,"mm","H","mandren merkezi 10,500 in (INST 106.1, B) + eş eksenli aktarım","AI_OK_koc ve AI_SK_koc silindir ekseni, Z"),
    _d("AI_OK_strok","ön kıvırma kursu",T.Y["ok"].strok,.01,"mm","V","kurs yayımlanmamış","J_AI_OK: θ=105 ile θ=285 farkı"),
    _d("AI_SK_strok","son kıvırma kursu",T.Y["sk"].strok,.01,"mm","V","kurs yayımlanmamış","J_AI_SK: θ=105 ile θ=285 farkı"),
    _d("AI_YG_strok","tampon kursu",T.Y["yaglama"].strok,.02,"mm","V","kurs yayımlanmamış","J_AI_YG_kizak: θ=92 ile θ=270 farkı"),
    _d("AI_makara","kızak makarası çapı",50.8,.01,"mm","V","dip son işlem kızağının 2 in takipçisinden (INST 105.1, SB 209.2) benzetildi; bu istasyon için yayımlanmış değer yok","AI_OK_makara_ileri silindir çapı"),
    _d("AI_kam_kal","kam kalınlığı",KK,.05,"mm","Ö","SB 235.1 kesiti 1 1/8 in","AI_OK_kam_ileri yüksekliği"),
    _d("AI_ray_z","V ray ekseni yüksekliği",ZR,.5,"mm","Ö","US5569143A Şekil 7-8: 104 mm","AI_OK_ray1 tepe kenarı Z"),
    _d("AI_ray_bosluk","ray V yüzü boşluğu (dik)",.05,.01,"mm","V","gerçek istasyonda makaralı kafes var; sadeleştirildi","AI_OK_ray1 ile AI_OK_kizak_plaka arası"),
    _d("AI_OK_basinc","ön kıvırma kamı en büyük basınç açısı",_K["ok_ileri"][0],.2,"°","H","yasa ve makara merkezi 76-108 mm; sınır 30°","kam_sayilari()"),
    _d("AI_SK_basinc","son kıvırma kamı en büyük basınç açısı",_K["sk_ileri"][0],.2,"°","H","aynı","kam_sayilari()"),
    _d("AI_YG_basinc","tampon kamı en büyük basınç açısı",_K["yg"][0],.3,"°","H","salınımlı takipçi; sınır 45°","kam_sayilari()"),
    _d("AI_OK_egrilik","ön/son kıvırma kamı merkez eğrisi en küçük dışbükey yarıçap",min(_K["ok_ileri"][1],_K["ok_geri"][1]),.5,"mm","H","makara yarıçapı 25,4 mm'den büyük olmalı","kam_sayilari()"),
    _d("AI_YG_egrilik","tampon kamı merkez eğrisi en küçük dışbükey yarıçap",_K["yg"][1],.5,"mm","H","makara yarıçapı 15,875 mm'den büyük olmalı","kam_sayilari()"),
    _d("AI_SK_yuz","son kıvırma kalıp yüzü ile taret kalıbı arası, tam ileride",YUZ["SK"]-T.R_KALIP,.03,"mm","V","kalıplar değmeden kapanır","AI_SK_kalip ile taret kalıbı arası, θ=105"),
    _d("AI_OK_yuz","ön kıvırma kalıp yüzü ile taret kalıbı arası, tam ileride",YUZ["OK"]-T.R_KALIP,.05,"mm","V","ön/son kıvırma payı belgede yok","AI_OK_kalip ön yüzü ile taret kalıbı arası, θ=105"),
    _d("AI_SK_kanal","son kıvırma kanalı yarıçapı",KANAL["SK"],.02,"mm","H","kıvrım kalınlığı 3,5 mm (B, Huhtamaki) / 2","AI_SK_kalip kanal yüzü"),
    _d("AI_SK_kanal_r","son kıvırma kanalı orta yarıçapı",RORT,.02,"mm","H","(89,6−3,5)/2","AI_SK_kalip kanal yüzü ekseninden"),
    _d("AI_OK_kanal","ön kıvırma kanalı yarıçapı",KANAL["OK"],.02,"mm","V","kaynak yok","AI_OK_kalip kanal yüzü"),
    _d("AI_kilavuz_aci","kılavuz koni yarı açısı",T.KONI,.05,"°","H","bardak konikliğinden; US3065677A ≈6° destekler","AI_SK_kalip kılavuz konisi"),
    _d("AI_YG_tutucu","keçe tutucu kalınlığı",7.62,.02,"mm","B","SB 224.1 (0,300 in, PMC-1002 tipi)","AI_YG_tutucu eksenel boyu"),
    _d("AI_YG_giris","tampon takımının ağza giriş derinliği",T.A_AGIZ+9.6-266,.05,"mm","V","görev: 12-15 mm","θ=92'de AI_YG_tutucu ön yüzü R=266, kesik kenar R=279,35"),
    _d("AI_TH_ic","tahliye kanalı iç çapı",110,.1,"mm","V","kıvrık ağız 89,6 mm + pay","AI_TH_kanal iç silindiri"),
    _d("AI_TH_giris","tahliye hunisi girişinin taret yarıçapı",296,.1,"mm","V","itilmiş bardak kenarı en çok R 292,5 süpürür","AI_TH_huni ön yüzü")]
# ---------------------------------------------------------------- ortak yardımcılar
def _saplama(m,ad,d,D,h,p,boy,c):
    """makara saplaması + somunu tek gövde: p'den +z boy kadar, üstünde D çaplı h yüksek somun"""
    m.sil(ad,d,p,(0,0,1),boy,c); m.sil(None,D,(p[0],p[1],p[2]+boy),(0,0,1),h,c,"join",ad)
def _yay(m,ad,D,tel,p,eksen,boy,tur,c):
    """basma yayı; boy uçtan uca"""
    e=birim(eksen); m.komut("solid.coil",diameter=float(D),section_size=float(tel),revolutions=float(tur),height=float(boy-tel),base=fl(c.p(np.asarray(p,float)+e*tel/2)),axis=fl(c.v(e)),section="circular",**m._op(ad,"new",None)); return ad
def _ayna(m,ad,yeni,c):
    """gövdenin yerel y=0 düzlemine göre aynası"""
    m.komut("solid.mirror",bodies=[ad],plane=dict(origin=fl(c.o),normal=fl(c.y)),name=m._ad(ad+"_ayna")); m.komut("body.rename",body=f"{ad} (2)",name=yeni); m.govdeler[yeni]=m.et
# ---------------------------------------------------------------- ön ve son kıvırma
def radyal(m,kod,c,yasa,pencere):
    n="AI_"+kod; y=T.Y[yasa]; x0=float(y(0)); k=c.oteki((x0,0,0)); s=n+"_sabit"; F=T.RS_OK-YUZ[kod]-y.strok      # F: geri konumda kalıp yüzü x
    # ---- döküm yatak: kaideye oturur, içinde kam çukuru, altında mil yatağı kovanı
    m.uzuv(s,"AI",sabit=True); g=n+"_yatak_govde"; m.kutu(g,(-195,153),(-100,100),(0,122),c); m.kutu(None,(-181,140),(-YR,YR),(18.3,130),c,"cut",g)
    m.sil(None,124,(0,0,-60),(0,0,1),60.5,c,"join",g); m.delik(g,108.05,(0,0,-50),(0,0,1),75,c); m.delik(g,80,(0,0,-61),(0,0,1),20,c); m.kutu(None,(-100,100),(pencere*84,pencere*104),(26,88),c,"cut",g)
    m.kutu(None,(-225,-194),(-72,72),(0,20),c,"join",g); m.yuvarla(g,[(x,w,60) for x in (-195,153) for w in (-100,100)],14,c); m.renk("dokum",g)
    q=c.oteki((-180.95,0,0),(0,1,0),(1,0,0)); r1=n+"_ray1"; h=8.5; m.profil(r1,q,[(YR-.02,92),(YR-.02,116.6),(VA+h,116.6),(VA+h,ZR+h),(VA,ZR),(VA+h,ZR-h),(VA+h,92)],320.9); _ayna(m,r1,n+"_ray2",c)
    m.boru(n+"_rulman_ust",107.95,63.55,(0,0,-7.7),(0,0,1),24,c); m.boru(n+"_rulman_alt",107.95,63.55,(0,0,-50),(0,0,1),24,c); cv=[]
    for i,(a,b,z,d) in enumerate(((-210,52,20,24),(-210,-52,20,24),(125,70,18.3,24),(125,-70,18.3,24))): cv.append(m.sil(f"{n}_civata{i+1}",d,(a,b,z),(0,0,1),13,c))
    m.renk("celik",r1,n+"_ray2",*cv); m.renk("alu",n+"_rulman_ust",n+"_rulman_alt")
    # ---- 1:1 dikey mil ve eşlenik kamlar
    M=ist_mil(m,kod,c,-190,ZI+KK,40,"AI"); mg=M+"_govde"; m.sil(None,63.5,(0,0,-58),(0,0,1),79,c,"join",mg); m.sil(None,46,(0,0,20.5),(0,0,1),ZI+KK-20.5,c,"join",mg); m.sil(None,62,(0,0,ZI+KK),(0,0,1),3,c,"join",mg)
    eg,_=plaka_kam(m,n+"_kam_geri",c.oteki((0,0,ZG)),lambda t:RG0-y(t),180,RM,KK,46.02,N=301); m.boru(n+"_kam_ara",66,46.02,(0,0,ZG+KK),(0,0,1),ZI-ZG-KK,c)
    ei,_=plaka_kam(m,n+"_kam_ileri",c.oteki((0,0,ZI)),lambda t:RI0+y(t),0,RM,KK,46.02,N=301); m.renk("kam",n+"_kam_geri",n+"_kam_ileri"); m.renk("celik",mg,n+"_kam_ara")
    # ---- kızak: V kanallı plaka, makaralar, döküm kafa gövdesi
    z=n+"_kizak"; m.uzuv(z,"AI"); a=VA-BOSV; e=84.3; h=e-a; p=n+"_kizak_plaka"; m.profil(p,k.oteki((-134,0,0),(0,1,0),(1,0,0)),[(e,91.3),(e,ZR-h),(a,ZR),(e,ZR+h),(e,116.5),(-e,116.5),(-e,ZR+h),(-a,ZR),(-e,ZR-h),(-e,91.3)],234)
    m.sil(None,36,(-RG0,0,56.4),(0,0,1),35.4,k,"join",p)
    for x,b in ((RI0,85),(-RG0,50)): m.delik(p,22.25,(x,0,b),(0,0,1),116.5-b+5,k)
    m.sil(n+"_makara_ileri",2*RM,(RI0,0,ZI),(0,0,1),31.7,k); m.sil(n+"_makara_geri",2*RM,(-RG0,0,ZG),(0,0,1),31.7,k); _saplama(m,n+"_saplama_ileri",22.225,33,14,(RI0,0,ZI+31.7),26,k); _saplama(m,n+"_saplama_geri",22.225,33,14,(-RG0,0,ZG+31.7),61,k)
    b=n+"_kafa_govde"; m.profil(b,k.oteki((-72,0,0),(0,1,0),(1,0,0)),[(62,116.5),(62,128),(43,128),(37,142),(37,235),(-37,235),(-37,142),(-43,128),(-62,128),(-62,116.5)],128)
    m.sil(None,128,(-78,0,ZE),(1,0,0),140,k,"join",b); m.delik(b,82,(-80,0,ZE),(1,0,0),144,k); m.kutu(None,(-48,32),(-70,70),(146,188),k,"cut",b); cv=[]
    for i,(x,w) in enumerate(((-56,52.5),(-56,-52.5),(40,52.5),(40,-52.5))): cv.append(m.sil(f"{n}_kafa_civata{i+1}",16,(x,w,128),(0,0,1),10,k))
    # ---- takım başı: koç, aşırı yük yayı, flanş, kıvırma kalıbı
    m.boru(n+"_burc",81.98,70.06,(-78,0,ZE),(1,0,0),140,k); m.sil(n+"_koc",70,(-112,0,ZE),(1,0,0),210,k); m.boru(n+"_ayar_somun",98,70,(-94,0,ZE),(1,0,0),16,k); _yay(m,n+"_yay",88,7.5,(62,0,ZE),(1,0,0),36,2.5,k); m.sil(n+"_flans",112,(98,0,ZE),(1,0,0),12,k)
    t=k.oteki((F,0,ZE),(0,0,1),(1,0,0)); Rf=YUZ[kod]; rg=KANAL[kod]; lp=PILOT[kod]; r0=CI(Rf)-.1
    if kod=="SK": rc,zc=RORT,Rf-T.R_KALIP                                                                       # kanal merkezi taret kalıbı yüzünde: iki yarım kanal 3,5 mm daireyi tamamlar
    else: rc,zc=r0+rg,0.0                                                                                       # kanal kılavuz koniye teğet başlar
    u0=math.asin(zc/rg); yay_=[(rc+rg*math.cos(w),zc-rg*math.sin(w)) for w in np.linspace(u0,math.pi-u0,15)]
    if kod=="OK": yay_=yay_[:-1]
    rd=rc+rg+1.2; ga=-(F-110.0)                                                                                 # dış yüz 20° geriye eğik (US3065677A üst kalıp açısı)
    poz=[(0,ga),(57.5,ga),(57.5,-(57.5-rd)*math.tan(math.radians(20))),(rd,0)]+yay_+[(r0,0),(CI(Rf-lp+2)-.1,lp-2),(CI(Rf-lp)-2.1,lp),(26,lp),(26,-9),(0,-9)]
    kl=n+"_kalip"; m.donel(kl,t,poz); m.sil(n+"_kalip_civata",30,(0,0,-9),(0,0,1),14,t)
    m.renk("turuncu",p,b); m.renk("celik",n+"_makara_ileri",n+"_makara_geri",n+"_saplama_ileri",n+"_saplama_geri",n+"_koc",n+"_flans",*cv); m.renk("bronz",n+"_burc"); m.renk("siyah",n+"_yay",n+"_ayar_somun",n+"_kalip_civata"); m.renk("takim",kl)
    m.kayma("J_"+n,s,z,(0,0,ZR),(1,0,0),c); m.kam_bag("J_mil_"+kod,"J_"+n,ei,(RI0+x0,0,ZI+KK/2),RM,z,(1,0,0),c,flip=TERS[kod])
# ---------------------------------------------------------------- tampon ve yağlama
def tampon(m):
    c=C_YG; ZT=176.0; s="AI_YG_sabit"; m.uzuv(s,"AI",sabit=True); g="AI_YG_govde"; K=(*KM,0)
    # döküm: ayak plakası, kam mili kolonu, ray ayağı, bağlantı perdesi, tabla. Dış kenarlar dip hazırlama gövdesinin (yarı genişlik 110) önünde kalır
    m.profil(g,c,[(290,-32),(368,-32),(402,100),(408,160),(300,160),(290,140)],18); m.sil(None,112,(*KM,0),(0,0,1),18,c,"join",g); m.sil(None,92,(*KM,17),(0,0,1),ZT-18,c,"join",g); m.kutu(None,(302,348),(-24,24),(17,ZT-17),c,"join",g); m.kutu(None,(317,333),(20,80),(17,ZT-17),c,"join",g)
    m.profil(None,c.oteki((0,0,ZT-18)),[(285,-34),(367,-34),(410,150),(418,206),(322,206),(285,150)],18,op="join",h=g); m.delik(g,68.05,(*KM,-1),(0,0,1),ZT+2,c); cv=[]
    for i,(x,w) in enumerate(((360,-20),(303,46),(392,142),(383,62))): cv.append(m.sil(f"AI_YG_civata{i+1}",18,(x,w,18),(0,0,1),11,c))
    m.boru("AI_YG_rulman_alt",68,40,(*KM,3),(0,0,1),15,c); m.boru("AI_YG_rulman_ust",68,40,(*KM,158),(0,0,1),15,c)
    r="AI_YG_ray"; m.profil(r,c.oteki((283,0,ZT),(0,1,0),(1,0,0)),[(-10,0),(10,0),(10,4),(7.5,7),(7.5,10),(10,12),(10,16),(-10,16),(-10,12),(-7.5,10),(-7.5,7),(-10,4)],83)
    p="AI_YG_kol_mili"; m.sil(p,34,(*PK,ZT),(0,0,1),26.8,c); m.sil(None,20,(*PK,ZT+26.8),(0,0,1),24.4,c,"join",p); m.sil(None,30,(*PK,ZT+51.2),(0,0,1),7,c,"join",p)
    q="AI_YG_kartus_pim"; m.sil(q,24,(*QY,ZT),(0,0,1),10.15,c); m.sil(None,12,(*QY,ZT+10.15),(0,0,1),17.4,c,"join",q)
    m.renk("dokum",g); m.renk("celik",r,p,q,*cv); m.renk("alu","AI_YG_rulman_alt","AI_YG_rulman_ust")
    # kam mili
    M=ist_mil(m,"YG",YG_MIL,-190,182,40,"AI"); m.sil(None,30,(0,0,181),(0,0,1),31,YG_MIL,"join",M+"_govde"); e="AI_YG_kam"; _,Pr=kam_salinim(makara_yg,1,RMT,301); es=m.egri_profil(e,YG_MIL.oteki((0,0,182)),Pr,19,delikler=[(0,0,30.02)]); m.boru("AI_YG_kam_somun",43,30,(0,0,201),(0,0,1),9,YG_MIL); m.renk("celik",M+"_govde"); m.renk("kam",e); m.renk("siyah","AI_YG_kam_somun")
    # külbütör kol (tek düz lama): bir ucu biyel, ortada makara, öteki uç yay kartuşu
    a=float(kol_acisi(0.)); L=c.oteki((*PK,0)).don(math.degrees(a)); k="AI_YG_kol"; m.uzuv(k,"AI"); lm="AI_YG_kol_lama"
    m.profil(lm,L.oteki((0,0,203)),[(-KOL3-6,-9),(-KOL3+4,-10),(-8,-19),(12,-19),(RKOL,-15),(BKOL+4,-10.5),(BKOL+10,-5),(BKOL+10,5),(BKOL+4,10.5),(RKOL,15),(12,19),(-8,19),(-KOL3+4,10),(-KOL3-6,9)],12,delikler=[(RKOL,0,12.72),(BKOL,0,12.02),(-KOL3,0,10.02)])
    m.sil(None,38,(0,0,214),(0,0,1),13,L,"join",lm); m.delik(lm,26,(0,0,200),(0,0,1),30,L); m.boru("AI_YG_kol_burc",25.98,20.05,(0,0,203),(0,0,1),24,L)
    m.sil("AI_YG_makara",2*RMT,(RKOL,0,182),(0,0,1),19.05,L); _saplama(m,"AI_YG_saplama",12.7,20,8,(RKOL,0,201.05),13.95,L); _saplama(m,"AI_YG_biyel_pim1",12,18,4,(BKOL,0,203),20.8,L); _saplama(m,"AI_YG_yay_pim",10,16,3,(-KOL3,0,203),22.4,L)
    m.renk("turuncu",lm); m.renk("bronz","AI_YG_kol_burc"); m.renk("celik","AI_YG_makara","AI_YG_saplama","AI_YG_biyel_pim1","AI_YG_yay_pim")
    # biyel
    U=kol_nokta(0.,BKOL); V=np.array([RP0,WP]); w=U-V; B=c.oteki((*V,215.4),(*w,0)); m.uzuv("AI_YG_biyel","AI"); m.profil("AI_YG_biyel_govde",B,[(-9,-4),(-5,-8.5),(LBIY+5,-8.5),(LBIY+9,-4),(LBIY+9,4),(LBIY+5,8.5),(-5,8.5),(-9,4)],8,delikler=[(0,0,12.05),(LBIY,0,12.05)]); m.renk("celik","AI_YG_biyel_govde")
    # tampon kızağı: rayda araba, L kol, geri plaka + göbek, itme halkası, keçe, keçe tutucu (ev konumu = geri)
    z="AI_YG_kizak"; m.uzuv(z,"AI"); h=45.0; o=lambda R:c.oteki((R+h,0,ZE),(0,0,1),(1,0,0)); m.kutu("AI_YG_araba",(323,365),(-22,22),(ZT+3,203),c); m.profil(None,c.oteki((322,0,ZT),(0,1,0),(1,0,0)),[(-10.05,-1),(10.05,-1),(10.05,4.03),(7.55,7.03),(7.55,9.97),(10.05,11.97),(10.05,16.05),(-10.05,16.05),(-10.05,11.97),(-7.55,9.97),(-7.55,7.03),(-10.05,4.03)],44,op="cut",h="AI_YG_araba")
    l="AI_YG_l_kol"; m.kutu(l,(318,362),(-24,24),(203,215),c); m.kutu(None,(350,362),(-24,24),(214,300),c,"join",l); m.kutu(None,(318,338),(23,52),(203,215),c,"join",l); m.delik(l,12.02,(RP0,WP,200),(0,0,1),20,c)
    gp="AI_YG_geri_plaka"; m.sil(gp,88,(0,0,297),(0,0,1),8,o(0)); m.sil(None,60,(0,0,273.62),(0,0,1),24,o(0),"join",gp); _yay(m,"AI_YG_yay",76,3.2,(0,0,287.4),(0,0,1),9.6,1.5,o(0))
    m.donel("AI_YG_itme_halka",o(0),[(30.05,279.4),(47,279.4),(47,284),(44,287.4),(30.05,287.4)]); m.donel("AI_YG_kece",o(0),[(30.03,273.63),(41.5,273.63),(42.0,279),(30.03,279)])
    ri=CI(266)-.35; ro=CI(273.62)-.25; m.donel("AI_YG_tutucu",o(0),[(0,269.6),(30,269.6),(34,266),(ri-1,266),(ri,267),(ro,273.62),(0,273.62)]); m.sil("AI_YG_orta_civata",26,(0,0,266.4),(0,0,1),3.2,o(0)); m.sil("AI_YG_yag_nipel",10,(356,0,300),(0,0,1),14,c)
    _saplama(m,"AI_YG_biyel_pim2",12,18,4,(RP0,WP,203),20.8,c); m.renk("turuncu",l); m.renk("celik","AI_YG_araba",gp,"AI_YG_biyel_pim2"); m.renk("bronz","AI_YG_itme_halka","AI_YG_yag_nipel"); m.renk("beyaz","AI_YG_kece"); m.renk("takim","AI_YG_tutucu"); m.renk("siyah","AI_YG_yay","AI_YG_orta_civata")
    # çekme yay kartuşu: arkaya uzayan tüpte ön duvara dayanan basma yayı, çubuğun pistonunu geri iter; kol çekilir, makara kama basar (hesap kuvvet.py)
    E=PK-KOL3*np.array([math.cos(a),math.sin(a)]); w=E-QY; S=float(np.linalg.norm(w)); q=c.oteki((*QY,220.2),(*w,0)); m.uzuv("AI_YG_kartus","AI"); t="AI_YG_kartus_boru"; m.sil(t,34,(-76,0,0),(1,0,0),97,q); m.sil(None,26,(0,0,-34),(0,0,1),28,q,"join",t); m.delik(t,28.4,(-77,0,0),(1,0,0),90,q); m.delik(t,10.1,(12,0,0),(1,0,0),12,q); m.delik(t,12.05,(0,0,-35),(0,0,1),18.5,q)
    m.sil("AI_YG_kartus_kapak",28.4,(-76,0,0),(1,0,0),5,q); m.renk("siyah","AI_YG_kartus_kapak"); Lh=YAY_YG["Lk"]+float(kartus_boyu(np.arange(0,360,.5)).max())-S; xp=13-Lh
    m.uzuv("AI_YG_kartus_cubuk","AI"); u="AI_YG_cubuk"; m.sil(u,18,(S,0,-4.6),(0,0,1),9.2,q); m.sil(None,10,(xp-6,0,0),(1,0,0),S-xp,q,"join",u); m.sil(None,28,(xp-6,0,0),(1,0,0),6,q,"join",u); m.delik(u,10.05,(S,0,-6),(0,0,1),12,q); m.renk("mavi",t); m.renk("celik",u)
    # mafsallar
    X=(1,0,0); Z=(0,0,1); m.donme("J_AI_YG_kol",s,k,(*PK,209),Z,c); m.kam_bag("J_mil_YG","J_AI_YG_kol",es,(*kol_nokta(0.,RKOL),191.5),RMT,k,Z,c); m.kayma("J_AI_YG_kizak",s,z,(344,0,190),(-1,0,0),c)
    m.donme("J_AI_YG_biyel1",k,"AI_YG_biyel",(*U,219),Z,c); m.donme("J_AI_YG_biyel2","AI_YG_biyel",z,(*V,219),Z,c)
    m.donme("J_AI_YG_kartus",s,"AI_YG_kartus",(*QY,220.2),Z,c); m.kayma("J_AI_YG_cubuk","AI_YG_kartus","AI_YG_kartus_cubuk",(S,0,0),X,q); m.donme("J_AI_YG_cubuk2","AI_YG_kartus_cubuk",k,(S,0,0),Z,q)
    m.renk("sari",*yay_takimi(m,"AI_YG_Yay","AI",[q.oteki((13,0,0),(0,1,0),(-1,0,0))],YAY_YG,Lh,YAY_YG["Lk"],5,"AI_YG_kartus","AI_YG_kartus_cubuk","J_AI_YG_cubuk",-1))
# ---------------------------------------------------------------- kapak kanalı yeri ve tahliye
def kapak_yeri(m):
    c=C_K4; m.uzuv("AI_K4_sabit","AI",sabit=True); g="AI_K4_ped"; m.kutu(g,(-195,150),(-95,95),(0,12),c); m.delik(g,126,(0,0,-1),(0,0,1),14,c)
    for x in (-180,135):
        for y in (-80,80): m.delik(g,13.5,(x,y,-1),(0,0,1),14,c)
    m.sil("AI_K4_kor_kapak",150,(0,0,12),(0,0,1),5,c); m.renk("dokum",g); m.renk("alu","AI_K4_kor_kapak")
def tahliye(m):
    c=C_TH; m.uzuv("AI_TH_sabit","AI",sabit=True); X=(1,0,0); Z=(0,0,1); RB=160.0; R1=360.0; R2=R1+RB; ZU=692.0; o=c.oteki((0,0,ZE),Z,X)
    h="AI_TH_huni"; m.donel(h,o,[(66,296),(69,296),(58.5,324),(58.5,346),(55,346),(55,324)])
    e=m._ad("yol"); m.eskiz(e,Cerceve(c.o,c.x,-c.y)); m.komut("sketch.line",points=[fl((346.05,ZE)),fl((R1,ZE))]); m.komut("sketch.arc.center_point",center=fl((R1,ZE+RB)),start=fl((R1,ZE)),end=fl((R2,ZE+RB))); m.komut("sketch.line",points=[fl((R2,ZE+RB)),fl((R2,ZU))]); m.komut("sketch.finish")
    k="AI_TH_kanal"; m.komut("solid.pipe",path_sketch=e,path=["l1","a1","l2"],diameter=116.0,wall=3.0,**m._op(k,"new",None))
    m.boru("AI_TH_ust_flans",150,116.1,(R2,0,ZU-12),Z,12,c)
    # giriş kelepçesi ve ayağı
    a="AI_TH_ayak1"; m.kutu(a,(300,390),(-55,55),(0,14),c); m.kutu(None,(324.2,345),(-28,28),(13,215),c,"join",a); m.sil(None,140,(324.2,0,ZE),X,20.8,c,"join",a); m.kutu(None,(324.2,345),(-24,24),(ZE+60,ZE+74),c,"join",a); m.delik(a,117.1,(310,0,ZE),X,45,c)   # kelepçe: iki parçalı halka, üstünde hava bloğu yastığı
    # üst kelepçe ve yan kolon
    d="AI_TH_ayak2"; m.kutu(d,(R2-45,R2+45),(58,138),(0,14),c); m.kutu(None,(R2-18,R2+18),(80,116),(13,590),c,"join",d); m.kutu(None,(R2-12,R2+12),(64,84),(548,576),c,"join",d); b="AI_TH_kelepce2"; m.boru(b,140,116.1,(R2,0,550),Z,24,c); m.birlestir(d,b); m.govdeler.pop(b,None)
    cv=[m.sil(f"AI_TH_civata{i+1}",16,(x,y,14),Z,10,c) for i,(x,y) in enumerate(((310,43),(378,-43),(R2-34,127),(R2+34,127)))]
    # hava dağıtıcı ve iki meme: kıvrık ağzın altındaki 10 mm aralığa dışa doğru üfler
    f="AI_TH_hava_blok"; m.kutu(f,(322,346),(-24,24),(ZE+74,ZE+94),c); N=[]
    for i,y in enumerate((-15,15)):
        n=f"AI_TH_meme{i+1}"; m.sil(n,9,(273,y,351),X,49,c); v=birim((.42,0,-1)); m.sil(None,9,(271,y,353),v,20,c,"join",n); N.append(n)
    m.sil("AI_TH_hava_giris",12,(346,0,351),X,22,c)
    m.renk("cam",h,k,opak=.35); m.renk("alu","AI_TH_ust_flans",f); m.renk("dokum",a,d); m.renk("celik",*cv); m.renk("bronz","AI_TH_hava_giris",*N)
def kur(m):
    m.grup("AI"); radyal(m,"OK",C_OK,"ok",-1); radyal(m,"SK",C_SK,"sk",1); tampon(m); kapak_yeri(m); tahliye(m)
