"""Dip son işlem istasyonu (k=5), rampa tipi. Önek DS_.
Çerçeve: c = istasyon (orijin istasyon mili ekseni, kaide üstü; +x mandrene). k = c'nin X10 kadar ileri kaydırılmışı:
kızak ve iğ parçaları k içinde GERİ KONUM koordinatlarıyla (x') çizilir; ev konumunda (θ=0) kızaklar X10 kadar ileridedir.
Kaynaklar: SB = SB 235.1 vektör kesiti (ölçek 0,3006 mm/px), PT = US5569143A, IN = INST 105.1, SK = SB 185.4."""
from iskelet import *
ZS=T.Z_DIP                                     # iğ ekseni (B, INST 106.1)
Y1=T.Y["ds1"]
# --- 2. kızağın göreli yasası. T.Y["ds2_ek"] (geçiş 20°) bu kamda kurulamaz: basınç açısı 39,7°, merkez eğrisi dışbükey yarıçapı
# 11,2 mm < makara 25,4 mm (alttan kesme). Aynı strok ve aynı tam ileri durak (45..139°) korunup geçişler 15° dışa uzatıldı.
EK_UZATMA=15.0                                 # V
EK=T.Y["ds2_ek"]                                # 35° geçiş: 20° geçişte üst kam alttan kesiliyordu
S_EK=EK.strok                                  # 12,9 (Ö)
X10=float(Y1(0))                               # ev konumunda 1. kızak yolu
# --- kam (SB: alt 59->80,3, üst 81->46,8; makara 50,8 B IN)
R_MAK=25.4; RHO1=59.0+R_MAK; RHO2=81.0+R_MAK
rho1=lambda th:RHO1+Y1(th)
rho2=lambda th:RHO2-Y1(th)-EK(th)
# --- rampa (SB: 11,9 eksenel -> 4,1 radyal, 19°)
TAN_R=4.1/11.9; A_R=math.degrees(math.atan(TAN_R)); KACIK=S_EK*TAN_R           # tam ilerlemede merdane kaçıklığı 4,444
XR=109.0                                       # 5206K merkezi (SB)
# --- takım: bardaktan hesap. X = x' + strok, R = RS_DS - X
R_x=lambda x:T.RS_DS-(x+Y1.strok)
r_ic=lambda x:float(T.r_mandren(R_x(x))-T.T_GOVDE-T.T_DIP)      # katlanmış payın iç yüzü (en içteki kat)
r_mer=lambda x:r_ic(x)-KACIK                                    # merdane yarıçapı: tam kaçıklıkta anma teması
r_dis=lambda x:float(T.r_mandren(R_x(x))+2*T.T_GOVDE)           # bardak dış yüzü, dikişte çift kat
BOS_HALKA=0.25                                 # V: iğ ekseni mandrenden 0,127 yukarıda; en az 0,12 kalsın
XM0,XM1,XMP=163.0,169.0,168.1                  # merdane çemberi arka, ön, pah başı (V)
XH0,XH1=155.2,168.0                            # halka gömleği arka, ön (ön yüz Ö SB 168)
MER_ORAN=-T.DS_DEVIR*KACIK/r_mer((XM0+XMP)/2)  # serbest yuvarlanma: ω = -Ω·e/r (kaymasız, dönmeyen kızağa göre)
MOTOR_Z,TAMBUR_R,KAYIS=112.0,25.0,8.0; MOTOR_ORAN=T.DS_DEVIR*(57+KAYIS/2)/(TAMBUR_R+KAYIS/2)

def kur(m):
    c=c_ist(T.M0,T.ACI_M[5],T.RS_DS); k=c.oteki((X10,0,0)); h=k.oteki((0,0,ZS),(0,0,1),(1,0,0))      # h: dönel parçalar (r,x')
    yz=lambda x,q=k:q.oteki((x,0,0),(0,1,0),(1,0,0))                                                    # (y,z) kesiti, +x yönünde uzar
    ayna=lambda P:[(-y,z) for y,z in P][::-1]
    RK={}
    def R(ad,*g): RK.setdefault(ad,[]).extend(g)                                                          # renkler sonda topluca verilir
    halka=lambda n,r0,x0,r1,x1: m.boru(n,2*r1,2*r0,(x0,0,ZS),(1,0,0),x1-x0,k)                          # dikdörtgen kesitli halka
    # yaylar SP-12962 (B): Ø38,1x175,5, y ±31, Z 171,5 (Ö). Üç parça: arka 1. kızakta, ön 2. kızakta, orta göreli yolun yarısını gider
    HV=16.838; XY=-193.4                                                                  # tel Ø7 (V, hesap kuvvet.py); zarf Ø38,1 x 175,5 aynı
    def yay(on,x,tur,ac=0):                                                                              # ac: uç aralığı (°), komşu parçaya değmesin
        for s,a in ((1,"L"),(-1,"R")): m.komut("solid.coil",base=fl(k.p((x+HV*ac/360,s*31,171.5))),axis=fl(k.v((1,0,0))),diameter=31.1,section_size=7.0,section="circular",revolutions=tur-2*ac/360,start_angle=f"{ac} deg",pitch=HV,**m._op(on+a,"new",None)); R("celik",on+a)
    m.grup("DS")
    # ================================================================ sabit: kaide, yataklar, dış raylar
    m.uzuv("DS_sabit","DS",sabit=True); b=yz(-181,c)
    sol=[(124,0),(124,22),(104,22),(104,66),(118,88),(118,127),(109,127),(109,91.8),(92,91.8),(92,18)]
    m.profil("DS_kaide",b,sol+ayna(sol),358)
    for x0,x1 in ((-181,-165),(165,177)): m.kutu(None,(x0,x1),(-95,95),(17,88),c,"join","DS_kaide")
    for s in (1,-1):
        for x in (-95,95): m.kutu(None,(x-5,x+5),(s*103,s*117.5),(21,90),c,"join","DS_kaide")          # kaburga
    m.sil(None,128,(0,0,-57),(0,0,1),75.1,c,"join","DS_kaide")
    for d,z0,z1 in ((72,-60,20),(107.95,-7.6,19),(107.95,-58,-31.6)): m.delik("DS_kaide",d,(0,0,z0),(0,0,1),z1-z0,c)
    R("dokum","DS_kaide")
    # 29520 dış bilezikler (B katalog Ø107,95), 29590/29585 iç bilezikler mil üstünde
    m.donel("DS_29520_ust",c,[(53.97,-7.5),(53.97,12),(46.4,12),(41.1,-7.5)]); m.donel("DS_29520_alt",c,[(53.97,-57),(46.4,-57),(41.1,-37.5),(53.97,-37.5)])
    m.boru("DS_alt_kapak",128,41.2,(0,0,-62),(0,0,1),4.95,c); R("celik","DS_29520_ust","DS_29520_alt"); R("dokum","DS_alt_kapak")
    # dış erkek V raylar (BR-17203): tepe y=±83,5 (Ö PT Şekil 7)
    ray=[(85,-1.5),(94,-10.5),(94,-12.2),(108.9,-12.2),(108.9,12.2),(94,12.2),(94,10.5),(85,1.5)]; kay=lambda P,s:[(s*y,z+104) for y,z in P]
    for s,a in ((1,"L"),(-1,"R")):
        m.profil("DS_ray_dis_"+a,yz(-150,c),kay(ray,s),300); R("celik","DS_ray_dis_"+a)
        for i,x in enumerate((-110,110)):
            n=f"DS_ayar_vida_{a}{i}"; m.sil(n,15,(x,s*118.05,104),(0,s,0),6,c); q=f"DS_kaide_civata_{a}{i}"; m.sil(q,17,(1.25*x,s*114,22.05),(0,0,1),10,c); R("siyah",n,q)
    # motor ve konsolu (konum V; PT: ayrı motor 132, kayış 134)
    m.kutu("DS_motor_konsol",(-279.1,-181.05),(-60,60),(0,12),c); m.kutu(None,(-289,-279),(-60,60),(0,166),c,"join","DS_motor_konsol")
    for s in (1,-1): m.kutu(None,(-280,-181.05),(s*48,s*58),(11,95),c,"join","DS_motor_konsol")
    m.delik("DS_motor_konsol",40,(-290,0,MOTOR_Z),(1,0,0),12,c); R("dokum","DS_motor_konsol")
    m.kutu("DS_motor_govde",(-362,-289.05),(-46,46),(MOTOR_Z-46,MOTOR_Z+46),c); m.sil(None,84,(-380,0,MOTOR_Z),(1,0,0),19,c,"join","DS_motor_govde"); m.kutu(None,(-350,-312),(-22,22),(MOTOR_Z+45,MOTOR_Z+62),c,"join","DS_motor_govde"); R("siyah","DS_motor_govde")
    m.uzuv("DS_motor_mil","DS"); m.sil("DS_tambur",2*TAMBUR_R,(-277,0,MOTOR_Z),(1,0,0),71,c); m.sil(None,19,(-288.9,0,MOTOR_Z),(1,0,0),13,c,"join","DS_tambur"); R("celik","DS_tambur")
    m.donme("J_DS_motor","DS_sabit","DS_motor_mil",(-250,0,MOTOR_Z),(1,0,0),c); m.bagla("J_ana","J_DS_motor",MOTOR_ORAN)
    # ================================================================ istasyon mili ve çift kam
    ist_mil(m,"DS",c,-255,-50,40,"DS")
    m.donel(None,c,[(0,-57),(31.75,-57),(31.75,-20),(33.34,-20),(33.34,18.2),(40,18.2),(40,23.75),(23,23.75),(23,87.6),(0,87.6)],"join","Mil_DS_govde")
    e1,_=plaka_kam(m,"DS_kam_alt",c.oteki((0,0,23.8)),rho1,0,R_MAK,28.6,0); m.delik("DS_kam_alt",46,(0,0,23),(0,0,1),31,c); m.boru("DS_kam_ara",80,46,(0,0,52.4),(0,0,1),6.4,c)
    e2,_=plaka_kam(m,"DS_kam_ust",c.oteki((0,0,58.8)),rho2,180,R_MAK,28.6,0); m.delik("DS_kam_ust",46,(0,0,58),(0,0,1),31,c)      # delik ayrı kesilir: kam eskizinde yalnız profil kalsın
    m.sil("DS_kam_pul",54,(0,0,87.6),(0,0,1),5,c)
    for a in (90,210,330): m.sil(None,12,(16*T.cosd(a),16*T.sind(a),92.5),(0,0,1),4,c,"join","DS_kam_pul")
    m.donel("DS_29590",c,[(33.34,-7.4),(40.7,-7.4),(46.0,12),(46.0,17.8),(33.34,17.8)]); m.donel("DS_29585",c,[(31.75,-56.9),(46.0,-56.9),(40.7,-37.5),(40.7,-31.7),(31.75,-31.7)])
    R("celik","Mil_DS_govde","DS_kam_pul","DS_29590","DS_29585"); R("kam","DS_kam_alt","DS_kam_ust","DS_kam_ara")
    # ================================================================ 1. kızak: V-oluklu raylar, gövde, ön kafa, halka
    m.uzuv("DS_kizak1","DS")
    n1=[(53,-12.2),(88,-12.2),(88,-7.33),(81.67,-1),(81.67,1),(88,7.33),(88,12.2),(53,12.2),(53,7.33),(59.33,1),(59.33,-1),(53,-7.33)]     # 203-688 N-kesit
    for s,a in ((1,"L"),(-1,"R")): m.profil("DS_k1_ray_"+a,yz(-165),kay(n1,s),297); R("celik","DS_k1_ray_"+a)
    duvar=[(54,116.25),(88,116.25),(88,134),(72,152),(72,340),(54,340)]; G="DS_k1_govde"
    m.kutu(G,(-176,-150),(-72,72),(136,340),k); m.profil(None,yz(-176),duvar,196,op="join",h=G); m.profil(None,yz(-176),ayna(duvar),196,op="join",h=G)
    m.sil(None,138,(-4,0,ZS),(1,0,0),108,k,"join",G)                                                      # ön kovan yuvası
    kopru=[(56,119),(56,116.25),(88,116.25),(88,150),(66,174),(66,215)]; m.profil(None,yz(62),kopru+ayna(kopru),42,op="join",h=G)
    m.kutu(None,(104,132),(-64,64),(119,184),k,"join",G); m.sil(None,38,(RHO1,0,57.2),(0,0,1),70,k,"join",G)       # 1. kızak makara göbeği
    m.delik(G,100,(-5,0,ZS),(1,0,0),110,k); m.delik(G,80,(-177,0,ZS),(1,0,0),28,k); m.delik(G,22.3,(RHO1,0,56),(0,0,1),40,k)
    for s in (1,-1): m.delik(G,41,(-177,s*31,171.5),(1,0,0),28,k)
    m.profil(None,k.oteki((0,-80,0),(1,0,0),(0,1,0)),[(-138,-208),(-126,-196),(-34,-196),(-22,-208),(-22,-310),(-34,-322),(-126,-322),(-138,-310)],160,op="cut",h=G)       # yan pencereler (SB)
    m.kutu("DS_k1_kapak",(-176,20),(-72,72),(340.05,350),k)
    for i,(x,y) in enumerate(((-168,62),(-168,-62),(12,62),(12,-62))): m.sil(f"DS_kapak_civata{i}",14,(x,y,350.05),(0,0,1),8,k)
    for i,(x,z0) in enumerate(((-76,350.05),(69,334))): m.sil(f"DS_gres{i}",10,(x,0,z0),(0,0,1),16,k); m.sil(None,12,(x,-9,z0+14),(0,1,0),18,k,"join",f"DS_gres{i}")
    for s,a in ((1,"L"),(-1,"R")):
        P=[(88.05,128.5),(120,128.5),(120,116.5),(122,116.5),(122,130.5),(88.05,130.5)]; m.profil("DS_k1_sac_"+a,yz(-165),P if s>0 else ayna(P),269); R("alu","DS_k1_sac_"+a)       # ray siperi (PT Şekil 7)
    m.donel("DS_k1_arka_flans",h,[(29.2,-195),(60,-195),(60,-176.05),(40,-176.05),(40,-150),(29.2,-150)]); halka("DS_k1_burc",28.55,-190,29.15,-145)
    for i,a in enumerate((45,135,225,315)): m.sil(f"DS_arka_civata{i}",13,(-203,50*T.cosd(a),ZS+50*T.sind(a)),(1,0,0),8,k)
    m.kutu("DS_yay_takozu",(-211,-176.05),(-53,53),(148,195),k)                                            # 233-659 (B)
    for s in (1,-1): m.delik("DS_yay_takozu",40.4,(-197,s*31,171.5),(1,0,0),30,k); m.sil(None,18,(-198,s*31,171.5),(1,0,0),66,k,"join","DS_yay_takozu")
    m.boru("DS_k1_kovan",100,85.04,(-15,0,ZS),(1,0,0),128,k); halka("DS_22209_dis",36,57.5,42.5,80.5)
    m.donel("DS_k1_alin",h,[(50.05,104.05),(80,104.05),(80,133.95),(61.5,133.95),(61.5,121.9),(43,121.9),(43,113.05),(50.05,113.05)])
    halka("DS_k1_on_plaka",28,134,76.2,139.4); m.donel("DS_k1_sogutma",h,[(34,139.45),(76.2,139.45),(76.2,166),(60,166),(60,151),(34,151)])
    for i,a in enumerate((45,135)): u=(0,T.cosd(a),T.sind(a)); m.sil(f"DS_su_rakoru{i}",12,(152,76*u[1],ZS+76*u[2]),u,13,k)
    for i,a in enumerate((0,180)): m.donel(f"DS_bolunmus_flans{i}",h.don(a),[(22,151.05),(59.95,151.05),(59.95,155.15),(22,155.15)],aci=180)       # SK bölünmüş flanş
    H="DS_k1_halka"; g=BOS_HALKA; m.donel(H,h,[(r_dis(XH0)+g,XH0),(59.95,XH0),(59.95,166),(42,166),(42,XH1),(r_dis(XH1)+g,XH1)])
    # bardak -y yanından gelir: ağızda yalnız o yana doğru eğik koni pah (x' 165..168, 1,7 mm)
    for i,x in enumerate((164.2,168.6)): y=-1.7*(x-165)/3-.3; m.eskiz(f"DS_pah{i}",yz(x)); m.komut("sketch.circle.center",center=fl((y,ZS)),radius=r_dis(x)+g-.3); m.komut("sketch.finish")
    m.komut("solid.loft",sections=[dict(sketch="DS_pah0"),dict(sketch="DS_pah1")],**m._op(None,"cut",H))
    for n in (H,"DS_k1_sogutma"): m.kutu(None,(159.6,170),(-13.5,13.5),(ZS+42.6,ZS+90),k,"cut",n)               # dikiş kıskacı yuvası (REF_kiskac)
    for i in range(6): a=60*i; m.sil(f"DS_halka_civata{i}",12,(166.05,50*T.cosd(a),ZS+50*T.sind(a)),(1,0,0),5,k)
    mak=lambda n,x,z0,ust,boy: (m.sil(n,2*R_MAK,(x,0,z0),(0,0,1),ust-z0,k),m.sil(None,22.225,(x,0,ust-1),(0,0,1),boy-ust+1,k,"join",n))
    mak("DS_k1_makara",RHO1,23.9,55.2,94); yay("DS_yay_arka_",XY,4)
    R("turuncu",G,"DS_k1_kapak","DS_k1_alin","DS_k1_arka_flans"); R("celik","DS_k1_kovan","DS_22209_dis","DS_k1_on_plaka","DS_k1_makara","DS_bolunmus_flans0","DS_bolunmus_flans1"); R("alu","DS_k1_sogutma"); R("takim",H); R("yesil","DS_yay_takozu")
    R("bronz","DS_k1_burc","DS_su_rakoru0","DS_su_rakoru1","DS_gres0","DS_gres1"); R("siyah",*[f"DS_kapak_civata{i}" for i in range(4)],*[f"DS_arka_civata{i}" for i in range(4)],*[f"DS_halka_civata{i}" for i in range(6)])
    # ================================================================ 2. kızak: rampa takipçi plakası, çatal, kartuş, kayış
    m.uzuv("DS_kizak2","DS"); P="DS_k2_plaka"
    m.profil(P,yz(-176),[(-36,91.6),(36,91.6),(36,116.3),(50,116.3),(50,133.4),(-50,133.4),(-50,116.3),(-36,116.3)],180); m.kutu(None,(3,130),(-36,36),(91.6,116.2),k,"join",P)
    m.kutu(None,(-66,31),(-31,31),(90,101.5),k,"cut",P); m.kutu(None,(49.5,106.5),(-22,22),(90,118),k,"cut",P); m.delik(P,22.3,(-RHO2,0,90),(0,0,1),35,k)
    for s,a in ((1,"L"),(-1,"R")): m.profil("DS_k2_ray_"+a,yz(-176),kay([(141-y if y<100 else 36.05,z) for y,z in ray],s),306); R("celik","DS_k2_ray_"+a)      # tepe ±57,5
    B="DS_k2_catal"; m.kutu(B,(-124,-21.4),(-10.8,10.8),(133.45,193),k); m.kutu(None,(-21.5,-4),(-50,50),(133.45,192),k,"join",B)
    m.profil(None,yz(-98),[(10.8,190),(45,214),(47,ZS),(-47,ZS),(-45,214),(-10.8,190)],44,op="join",h=B); m.sil(None,94,(-98,0,ZS),(1,0,0),44,k,"join",B); m.delik(B,72,(-99,0,ZS),(1,0,0),46,k)
    for s in (1,-1): m.sil(None,18,(-75,s*31,171.5),(1,0,0),54,k,"join",B)
    for i,(a0,a1,b0,b1) in enumerate(((-85,-79.2,-98,-85.05),(-72.8,-67,-66.95,-54))): halka(f"DS_itki{i}",22,a0,35.95,a1); halka(f"DS_itki_kapak{i}",22.6,b0,35.95,b1)
    m.donel("DS_kartus",h,[(23.55,-241),(28.5,-241),(28.5,-151),(23.55,-151),(23.55,-167),(20.5,-167),(20.5,-225.5),(23.55,-225.5)])
    for i,x in enumerate((-240,-166.9)): halka(f"DS_204_dis{i}",19,x,23.5,x+14)
    mak("DS_k2_makara",-RHO2,58.9,89.5,120); yay("DS_yay_on_",XY+6*HV,4)
    # kayış: iki çembere dış teğet kapalı bant (V-düz tahrik; tambur üstünde eksenel kayar)
    def bant(r1,r2,N=24):
        C=ZS-MOTOR_Z; f=math.asin((r1-r2)/C); a=np.linspace(-f,math.pi+f,N); b_=np.linspace(math.pi+f,2*math.pi-f,N//2); return [(r1*math.cos(t),ZS+r1*math.sin(t)) for t in a]+[(r2*math.cos(t),MOTOR_Z+r2*math.sin(t)) for t in b_]
    m.profil("DS_kayis",yz(-261.5),bant(57.3+KAYIS,TAMBUR_R+.3+KAYIS),9); m.profil(None,yz(-262.5),bant(57.3,TAMBUR_R+.3),11,op="cut",h="DS_kayis")
    R("sari",P,B); R("celik","DS_itki0","DS_itki1","DS_204_dis0","DS_204_dis1","DS_k2_makara"); R("alu","DS_kartus","DS_itki_kapak0","DS_itki_kapak1"); R("siyah","DS_kayis")
    # düz kafesler BR-15995: V arayüzlerinde, yolun yarısıyla giderler
    kf=[(81.9,-.946),(81.9,.946),(87.454,6.5),(89.717,6.5),(83.217,0),(89.717,-6.5),(87.454,-6.5)]
    m.uzuv("DS_kafes_dis","DS")
    for s,a in ((1,"L"),(-1,"R")): m.profil("DS_kafes_dis_"+a,yz(-135+X10/2,c),kay(kf,s),250); R("bronz","DS_kafes_dis_"+a)
    m.uzuv("DS_yarim","DS")
    for s,a in ((1,"L"),(-1,"R")): m.profil("DS_kafes_ic_"+a,yz(-150),kay([(141-y,z) for y,z in kf],s),260); R("bronz","DS_kafes_ic_"+a)
    yay("DS_yay_orta_",XY+4*HV,2,3)
    # ================================================================ iğ: mil, eğik kama, kasnak, itme kovanı, yay
    m.uzuv("DS_ig","DS"); I="DS_ig_mil"
    m.donel(I,h,[(0,-305),(10,-305),(10,-151),(12.7,-151),(12.7,34.7),(17.45,34.7),(17.45,79),(0,79)])
    q=lambda y0:k.oteki((0,y0,ZS),(1,0,0),(0,1,0)); u,w=np.array([T.cosd(A_R),T.sind(A_R)]),np.array([-T.sind(A_R),T.cosd(A_R)])
    def egik(xa,xb,yari): A,Bb=np.array([xa-XR,(xa-XR)*TAN_R]),np.array([xb-XR,(xb-XR)*TAN_R]); return [(XR+p[0],-p[1]) for p in (A-yari*w,Bb-yari*w,Bb+yari*w,A+yari*w)]
    m.profil("DS_ig_rampa",q(-6),egik(74,111.7,7.0),12); m.sil(None,34.8,(60,0,ZS),(1,0,0),70,k,"intersect","DS_ig_rampa"); m.birlestir(I,"DS_ig_rampa"); m.govdeler.pop("DS_ig_rampa",None)
    m.kutu("DS_ig_kama",(42,78),(-4,4),(ZS-19.6,ZS-13),k); m.kutu(None,(42,78),(-4,4),(ZS-19.7,ZS-13),k,"cut",I)
    m.donel("DS_kasnak",h,[(10,-283),(24,-283),(24,-268),(66.5,-268),(66.5,-265.3),(56,-261.7),(56,-252.3),(66.5,-248.7),(66.5,-246),(10,-246)])
    alti=lambda aa:[(aa/2/T.cosd(30)*T.cosd(a),ZS+aa/2/T.cosd(30)*T.sind(a)) for a in range(0,360,60)]
    m.profil("DS_ig_arka_somun",yz(-300),alti(32),16.95,[(0,ZS,20)]); halka("DS_ig_somun",12.7,-130,20,-118.1)
    m.donel("DS_ig_kovan",h,[(12.7,-118),(20,-118),(20,-79.15),(33,-79.15),(33,-72.85),(20,-72.85),(20,-31),(28.5,-31),(28.5,-12),(25.7,-12),(25.7,-25),(12.7,-25)])
    m.donel("DS_ig_canak",h,[(12.7,34.6),(37.6,34.6),(37.6,-4),(34.5,-4),(34.5,28),(12.7,28)])
    m.komut("solid.coil",base=fl(h.p((0,0,-21.8))),axis=fl(h.z),diameter=44.6,section_size=6.0,section="circular",revolutions=4.0,pitch=11.6,**m._op("DS_ig_yay","new",None))
    for i,x in enumerate((-240,-166.9)): m.donel(f"DS_204_ic{i}",h,[(10,x),(14.4,x),(14.4,x+3),(18.8,x+3),(18.8,x+11),(14.4,x+11),(14.4,x+14),(10,x+14)])
    R("celik",I,"DS_ig_arka_somun","DS_ig_somun","DS_ig_yay","DS_204_ic0","DS_204_ic1"); R("dokum","DS_kasnak"); R("alu","DS_ig_kovan","DS_ig_canak"); R("siyah","DS_ig_kama")
    # 22209 iç bileziği ve kamalı kovan: iğle döner, 1. kızakta eksenel sabit
    m.uzuv("DS_ig_yatak","DS"); halka("DS_22209_kovan",17.5,56,22.5,85); m.kutu(None,(55,86),(-4.05,4.05),(ZS-19.7,ZS-10),k,"cut","DS_22209_kovan")
    m.donel("DS_22209_ic",h,[(22.5,57.5),(29,57.5),(29,61),(34.2,61),(35.8,69),(34.2,77),(29,77),(29,80.5),(22.5,80.5)]); R("celik","DS_22209_kovan"); R("bronz","DS_22209_ic")
    # ================================================================ rampa kovanı (eğik kanal), radyal kızak, merdane
    m.uzuv("DS_rampa","DS"); m.donel("DS_rampa_kovan",h,[(0,94),(18.5,94),(18.5,97.05),(15,97.05),(15,122),(0,122)]); m.profil(None,q(-6.05),egik(85,130,7.05),12.1,op="cut",h="DS_rampa_kovan")
    m.donel("DS_5206K_ic",h,[(15,97.1),(20.5,97.1),(20.5,101),(26.3,101),(26.3,117),(20.5,117),(20.5,120.9),(15,120.9)]); R("takim","DS_rampa_kovan"); R("bronz","DS_5206K_ic")
    m.uzuv("DS_radyal","DS"); m.donel("DS_radyal_govde",h,[(31,95.5),(35.5,95.5),(35.5,122),(56,122),(56,133.9),(0,133.9),(0,128.5),(27,128.5),(27,121),(31,121)])
    halka("DS_5206K_dis",26.5,97.1,31,120.9); m.donel("DS_merdane_mili",h,[(0,133.95),(20,133.95),(20,139.2),(9.525,139.2),(9.525,166),(8.5,167),(0,167)]); halka("DS_merdane_itki",9.6,139.25,22,141.4)
    R("mavi","DS_radyal_govde"); R("celik","DS_5206K_dis","DS_merdane_mili"); R("bronz","DS_merdane_itki")
    m.uzuv("DS_merdane","DS"); M="DS_merdane_govde"; m.donel(M,h,[(12,141.5),(28,141.5),(28,150.6),(17,150.6),(17,155.9),(20.05,155.9),(20.05,XM1),(12,XM1)])
    n=54; tr=[(rr*math.cos(2*math.pi*(i+o)/n),rr*math.sin(2*math.pi*(i+o)/n)) for i in range(n) for rr,o in ((26.2,-.12),(26.2,.12),(23.6,.38),(23.6,.62))]
    m.profil("DS_merdane_tirtil",h.oteki((0,0,XM0)),tr,XM1-XM0,[(0,0,40.1)]); m.donel(None,h,[(0,XM0-1),(r_mer(XM0-1),XM0-1),(r_mer(XMP),XMP),(23.75,XM1),(0,XM1)],"intersect","DS_merdane_tirtil")
    halka("DS_merdane_igne",9.6,143,11.95,165.5); R("takim",M,"DS_merdane_tirtil"); R("bronz","DS_merdane_igne")
    # ================================================================ mafsallar
    X=(1,0,0); Zz=(0,0,1); E=lambda x:(x,0,ZS)
    m.kayma("J_DS_k1","DS_sabit","DS_kizak1",(0,0,104),X,c); m.kam_bag("J_mil_DS","J_DS_k1",e1,(RHO1,0,39.7),R_MAK,"DS_kizak1",X,k,flip=True)      # flip verilmezse program makarayı kamın karşı yanında sayıyor (denendi)
    m.kayma("J_DS_k2","DS_sabit","DS_kizak2",(0,0,104),X,c); m.kam_bag("J_mil_DS","J_DS_k2",e2,(-RHO2,0,74.6),R_MAK,"DS_kizak2",X,k)          # sabit gövdeye göre: üst kam tam değer verir
    m.kayma("J_DS_kafes_dis","DS_sabit","DS_kafes_dis",(0,0,104),X,c); m.bagla("J_DS_k1","J_DS_kafes_dis",.5)
    m.donme("J_DS_ig","DS_kizak2","DS_ig",E(-76),X,k,x=Zz); m.bagla("J_ana","J_DS_ig",T.DS_DEVIR)                                                    # iğ çatalda taşınır, 2. kızakla ilerler
    m.donme("J_DS_ig_yatak","DS_kizak1","DS_ig_yatak",E(69),X,k,x=Zz); m.bagla("J_ana","J_DS_ig_yatak",T.DS_DEVIR)
    # kapalı çevrim: kızak1 -düzlemsel- radyal kızak -5206K- rampa kovanı -19° kayma- iğ -itki yatağı- kızak2. Radyal kaçıklığı çözücü rampadan bulur
    m.kayma("J_DS_rampa","DS_ig","DS_rampa",E(XR),(-T.cosd(A_R),0,-T.sind(A_R)),k,x=(0,1,0))
    m.donme("J_DS_radyal","DS_rampa","DS_radyal",E(XR),X,k,x=Zz); m.bagla("J_ana","J_DS_radyal",-T.DS_DEVIR)                                          # radyal kızak dönmez, daire çizerek kayar
    m.mafsal("planar","J_DS_duzlem","DS_kizak1","DS_radyal",E(128),X,k,x=Zz)
    m.donme("J_DS_merdane","DS_radyal","DS_merdane",E(155),X,k,x=Zz); m.bagla("J_ana","J_DS_merdane",MER_ORAN)
    m.kayma("J_DS_yarim","DS_kizak1","DS_yarim",(0,0,104),X,k); m.bagla("J_DS_rampa","J_DS_yarim",.5*T.cosd(A_R))
    for ad,g in RK.items(): m.renk(ad,*g)
KAIDE_ACIKLIK=[("daire",*T.MILLER["DS"].round(4).tolist(),130.0)]      # yatak göbeği Ø128
IZIN=[]                                                                  # bilinçli iç içe geçme yok; kam-makara teması 0
_SB,_PT,_IN="SB 235.1 kesiti","US5569143A","INST 105.1"
def _d(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=nominal,tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
DV=[
 _d("DS-01","iğ ekseninin kaide üstünden yüksekliği",T.Z_DIP,.01,"mm","B","INST 106.1 (10,500+0,005 in)","DS_ig_mil silindir ekseni Z"),
 _d("DS-02","kam makarası çapı (iki adet)",2*R_MAK,.01,"mm","B",_IN+" kalem 4 ve 25 (2 in)","DS_k1_makara, DS_k2_makara çapı"),
 _d("DS-03","alt kam en küçük / en büyük yarıçap","59,0 / 80,3",.05,"mm","Ö",_SB,"DS_kam_alt profilinin mil eksenine uzaklığı"),
 _d("DS-04","üst kam en büyük / en küçük yarıçap","81,0 / 46,8",.05,"mm","Ö",_SB,"DS_kam_ust profilinin mil eksenine uzaklığı"),
 _d("DS-05","1. kızak stroku",Y1.strok,.01,"mm","Ö",_SB+" (59→80,3)","J_DS_k1: θ=90 değeri − θ=270 değeri"),
 _d("DS-06","2. kızağın toplam stroku",Y1.strok+S_EK,.01,"mm","Ö",_SB+" (81→46,8)","J_DS_k2: θ=90 değeri − θ=270 değeri"),
 _d("DS-07","2. kızağın 1. kızağa göre stroku",S_EK,.01,"mm","Ö",_SB+" (34,2−21,3)","J_DS_k2 − J_DS_k1, θ=90"),
 _d("DS-08","göreli geçiş süresi (sözleşmede 20°)",35.0,.1,"°","V","20° ile basınç açısı 39,7° ve alttan kesme; strok ve 45-139° durağı aynı","EK düğümleri 10-45° ve 139-174°"),
 _d("DS-09","1. makara geri konumda mil ekseninden",RHO1,.05,"mm","H","59+25,4; çizimden ölçülen 84,1","DS_k1_makara ekseni, θ=270"),
 _d("DS-10","2. makara geri konumda mil ekseninden",RHO2,.05,"mm","Ö",_SB,"DS_k2_makara ekseni, θ=270"),
 _d("DS-11","alt kam basınç açısı (≤30)",16.9,.2,"°","H","yasadan","rho1 türevi, θ=198,8"),
 _d("DS-12","üst kam basınç açısı (≤30)",25.4,.2,"°","H","yasadan","rho2 türevi, θ=28,3"),
 _d("DS-13","alt kam merkez eğrisi en küçük dışbükey yarıçapı (>25,4)",63.7,.5,"mm","H","yasadan","egrilik(M)"),
 _d("DS-14","üst kam merkez eğrisi en küçük dışbükey yarıçapı (>25,4)",36.1,.5,"mm","H","yasadan; kam yüzeyinde 10,7","egrilik(M)"),
 _d("DS-15","rampa açısı",A_R,.05,"°","Ö",_SB+" (19,0°)","DS_rampa_kovan kanal yüzü ile iğ ekseni arası"),
 _d("DS-16","merdane tam kaçıklığı",KACIK,.01,"mm","H","12,9·4,1/11,9 (çizimde 11,9 yol için 4,1 Ö)","J_DS_duzlem x,y bileşkesi, θ=60..139"),
 _d("DS-17","merdane iği devri",T.DS_DEVIR,.001,"dev/çevrim","V",_PT+": en az 1, tipik 1¼ tur","J_DS_ig(360)/360"),
 _d("DS-18","tam kaçıkken bardak çevresindeki tur",(139-45)*T.DS_DEVIR/360,.01,"tur","H",_PT+" ≈1¼","45-139° arasında J_DS_ig farkı/360"),
 _d("DS-19","merdane çapı, çemberin ortasında",2*r_mer((XM0+XMP)/2),.05,"mm","H","iç kat yarıçapı − kaçıklık; bardak iç çapının 0,83'ü (çizimde 0,88 Ö)","DS_merdane_tirtil, geri konumda x=165,6"),
 _d("DS-20","merdane-iç kat aralığı, merdane ortadayken",KACIK,.05,"mm","H","en az 0,5 istendi","r_ic − merdane yarıçapı, θ=10"),
 _d("DS-21","merdane-iç kat aralığı, tam kaçıkta",0.0,.15,"mm","H","anma teması; eksen farkı 0,127 iki yana ± verir","r_ic − (yarıçap+kaçıklık), θ=90"),
 _d("DS-22","merdane önünün diske uzaklığı",T.RS_DS-T.R_UC-(XM1+Y1.strok),.02,"mm","V","en az 0,3 istendi; giriş payı için 1,3","DS_merdane_tirtil ile REF_mandren5, θ=90"),
 _d("DS-23","halka gömleği-bardak dış yüzü aralığı (çift kat zarf)",BOS_HALKA,.13,"mm","V","tek kat karton tarafında 0,42 daha fazla","DS_k1_halka ile REF_bardak5, θ=90"),
 _d("DS-24","halka gömleği ön yüzü, geri konumda",XH1,.05,"mm","Ö",_SB,"DS_k1_halka ön yüz x, θ=270"),
 _d("DS-25","ön halka dış çapı",152.4,.05,"mm","Ö",_SB+" (6,0 in)","DS_k1_sogutma"),
 _d("DS-26","dış / iç V-ray tepeleri y","±83,5 / ±57,5",.2,"mm","Ö",_PT+" Şekil 7","DS_ray_dis_*, DS_k2_ray_* yanaklarının kesişimi"),
 _d("DS-27","ray ekseni yüksekliği",104.0,.2,"mm","Ö",_PT+" Şekil 8","DS_k1_ray_* orta düzlemi"),
 _d("DS-28","yay zarfı, geri konumda","Ø38,1 × 175,5",.5,"mm","Ö",_SB+"; parça SP-12962, 2 adet B","DS_yay_* dış çapı ve boyu"),
 _d("DS-29","konik yatak dış bilezikleri 29520",107.95,.02,"mm","H",_SB+" numara (B); ölçü yatak kataloğundan","DS_29520_ust, DS_29520_alt"),
 _d("DS-30","konik yatak aralığı",49.5,.5,"mm","V","çizimde ≈73; Z<−62 altı Ø40 kalsın diye kısaldı","iki yatağın orta düzlemleri"),
 _d("DS-31","iğ mili / ön kafa çapı","25,4 / 34,9",.05,"mm","Ö",_SB,"DS_ig_mil"),
 _d("DS-32","kasnak dış çapı",133.0,.1,"mm","Ö",_SB,"DS_kasnak"),
 _d("DS-33","motor mili oranı",MOTOR_ORAN,.001,"dev/çevrim","V","tambur Ø50; motor ve yeri kaynakta yok","J_DS_motor(360)/360"),
 _d("DS-34","merdanenin kendi dönüşü",MER_ORAN,.001,"dev/çevrim","H","kaymasız yuvarlanma −Ω·e/r","J_DS_merdane(360)/360"),
]
BILGI=("Dip son işlem istasyonu, rampa tipi. Üst üste iki kam dikey mille döner: alt kam 1. kızağı 21,3 mm bardağa sürer, üst kam düştükçe yaylar 2. kızağı "
 "12,9 mm daha ileri iter. 2. kızağın çatalı dönen iği taşır; iğin 19° eğik kaması rampa kovanının kanalında kayar ve dönmeyen radyal kızağı 4,44 mm kaçırır. "
 "Tırtıllı merdane böylece dip girintisinde açılır, iç katı halka gömleğine karşı ezerek 1,3 tur atar. İği ayrı motor kayışla döndürür (devir V). "
 "Yerleşim SB 235.1 kesitinden ve US5569143A çizimlerinden ölçeklendi; fazlar, motor ve takım çapları varsayım ya da hesaptır.")
