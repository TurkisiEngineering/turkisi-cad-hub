"""Tahrik: ana motor, redüktör, üç zincir + açılı dişli kutusu (DH, IK, DS milleri), kaide altı dişli kayışlar (DI1, OK, SK, DI, YG)."""
from iskelet import *
BILGI=("Ana motor V-kayışla dikey girişli redüktöre, redüktör ana mile bağlı. Ana mildeki üç zincir dişlisi, dip hazırlama, içe kıvırma ve dip son işlem istasyonlarının "
 "altındaki 1:1 açılı dişli kutularını sürer. Öteki istasyon milleri kaide altındaki 1:1 dişli kayışlarla bu üç milden hareket alır. Yerleşim S1 planından, oranlar varsayım.")
KAIDE_ACIKLIK=[]; IZIN=[]
P2=19.05; ZD=21; RZ=P2/(2*math.sin(math.pi/ZD))                      # 3/4 in zincir, 21 diş
ZINCIR=dict(IK=210.0,DS=296.0,DH=408.0)                              # ana mildeki dişli s konumu
RKY=38*8/(2*math.pi); KAYISLAR=[("DH","DI1",-76.0),("DH","OK",-165.0),("OK","SK",-125.0),("IK","DI",-125.0)]; GEN=22.0
RED_ORAN=6.0; R_MOT,R_RED=86.0,65.0; P_RED=np.array([1269.0,176.0]); P_MOT=np.array([1768.0,413.0]); Z_VK=-150.0
MILYER=dict(T.MILLER)
DV=[dict(id="TH_zincir_oran",ne="ana mil / istasyon mili oranı",nominal=1,tol=0,birim="-",sinif="V",kaynak="her istasyon çevrimde bir tur",olcum="J_mil_* = J_ana"),
    dict(id="TH_motor_red",ne="motor-redüktör mil aralığı",nominal=round(float(np.hypot(*(P_MOT-P_RED))),1),tol=2,birim="mm",sinif="H",kaynak="SB 230.1 kayış serbest açıklığı 21,74 in (B); yön S1 planından",olcum="iki dikey mil ekseni arası"),
    dict(id="TH_red_oran",ne="redüktör oranı",nominal=RED_ORAN,tol=0,birim="-",sinif="V",kaynak="330 dev/dk ana mil ile ≈1500 dev/dk motor",olcum="J_TH_red_giris / J_ana"),
    dict(id="TH_red_birim",ne="redüktör: satın alınan kapalı birim; giriş vidası ve çıkış göbeği bölüm silindiriyle çizildi",nominal="Ø48,4 / Ø90",tol=None,birim="mm",sinif="V",kaynak="S1 planı redüktörün yerini gösterir, tipini yazmaz; iç dişliler temsilidir",olcum="TH_red_cikis_gobegi AnaMil ile birlikte döner")]
def halka(m,ad,c,q1,q2,r1,r2,kal,gen):
    """iki tekerleği saran kapalı bant: iç yüz r1,r2 yarıçapında, kalınlık kal, z yönünde gen"""
    q1,q2=np.asarray(q1,float),np.asarray(q2,float); d=q2-q1; L=np.hypot(*d); a=math.atan2(d[1],d[0]); e=m._ad("es"); m.eskiz(e,c)
    for k in (kal,0):
        R1,R2=r1+k,r2+k; b=math.acos((R1-R2)/L); f=lambda q,R,t:fl(q+R*np.array([math.cos(t),math.sin(t)]))
        A,B,C,D=f(q1,R1,a+b),f(q2,R2,a+b),f(q2,R2,a-b),f(q1,R1,a-b)
        m.komut("sketch.line",points=[A,B]); m.komut("sketch.arc.three_point",start=B,end=C,through=f(q2,R2,a)); m.komut("sketch.line",points=[C,D]); m.komut("sketch.arc.three_point",start=D,end=A,through=f(q1,R1,a+math.pi))
    m.komut("sketch.finish"); m.komut("solid.extrude",sketch=e,distance=float(gen),**m._op(ad,"new",None)); return ad
def zdisli(m,ad,c,delik,gobek=(0,0)):
    """zincir dişlisi (ISO 606 yaklaşık diş), kalınlık 11.6, z=±5.8"""
    N=[]; rr=6.1
    for i in range(ZD):
        for u,r in ((-.5,RZ+5.6),(-.42,RZ+5.4),(-.30,RZ-1.5),(-.2,RZ-5.0),(0,RZ-rr),(.2,RZ-5.0),(.30,RZ-1.5),(.42,RZ+5.4)): t=2*math.pi*(i+u)/ZD; N.append((r*math.cos(t),r*math.sin(t)))
    m.profil(ad,c.oteki((0,0,-5.8)),N,11.6,delikler=[(0,0,delik)])
    if gobek[1]: m.boru(ad+"_gobek",gobek[0],delik,(0,0,5.8),(0,0,1),gobek[1],c); m.birlestir(ad,ad+"_gobek"); m.govdeler.pop(ad+"_gobek",None)
def kasnak(m,ad,c,R,delik,z,gen,flans=True):
    r=[(delik/2,z-gen/2-3),(R+4,z-gen/2-3),(R+4,z-gen/2-.8),(R-.05,z-gen/2-.8),(R-.05,z+gen/2+.8),(R+4,z+gen/2+.8),(R+4,z+gen/2+3),(delik/2,z+gen/2+3)]
    m.donel(ad,c,r); m.renk("alu",ad)
def aci_kutu(m,k,s):
    """1:1 konik dişli kutusu: yatay giriş mili û yönünde Z_MIL'de, dikey çıkış istasyon mili"""
    x,y=MILYER[k]; s0,t0=T.xy2st((x,y)); c=C_MIL.oteki((t0,0,s0)); u=1 if s>s0 else -1              # c: x=t̂, y=yukarı, z=û; orijin dikey milin altı, Z_MIL'de
    n=f"TH_Yatay_{k}"; m.uzuv(n,"TH"); L=abs(s-s0)+9; m.sil(n+"_mil",32,(0,0,26.2*u),(0,0,u),L-26.2,c)
    zdisli(m,n+"_zdisli",c.oteki((0,0,s-s0)),32); m.renk("celik",n+"_mil"); m.renk("siyah",n+"_zdisli")
    q=c if u>0 else c.oteki((0,0,0),(1,0,0),(0,0,-1)); m.donel(n+"_konik",q,[(16,26.2),(26,26.2),(43.9,44.1),(30,52),(16,52)]); m.renk("kam",n+"_konik")
    m.donme(f"J_{n}","Sase",n,(0,0,0),(0,0,1),c); m.bagla("J_ana",f"J_{n}",1)
    v=c.oteki((0,0,0),(1,0,0),(0,1,0)); w=T.Z_MIL                                                  # dikey: z yukarı; mil ucu Z=-255
    m.ac("Mil_"+k); m.donel(f"TH_{k}_dikey_konik",v,[(0,26.2),(26,26.2),(43.9,44.1),(32,52),(20,55),(20,-255-w),(0,-255-w)]); m.renk("kam",f"TH_{k}_dikey_konik")
    g=f"TH_kutu_{k}"; m.uzuv(g,"TH",sabit=True); H=64; zt=-196-w; m.kutu(g+"_govde",(-H,H),(-H,zt),(-H,H),c); m.kutu(None,(-H+10,H-10),(-H+10,zt-12),(-H+10,H-10),c,"cut",g+"_govde"); m.delik(g+"_govde",34,(0,0,0),(0,0,u),H+20,c); m.delik(g+"_govde",42,(0,0,0),(0,1,0),zt+20,c)
    m.kutu(g+"_kulak",(-H-24,H+24),(zt-12,zt),(-H,H),c); m.birlestir(g+"_govde",g+"_kulak"); m.govdeler.pop(g+"_kulak"); m.delik(g+"_govde",42,(0,0,0),(0,1,0),zt+20,c)
    kon=[(-1,-1),(1,-1),(1,1),(-1,1)] if k!="IK" else [(1,-1),(1,1),(-1,1)]                              # IK: DI kayışının geçtiği köşede askı yok
    for i,(a,b) in enumerate(kon): m.sil(f"{g}_aski{i+1}",18,(a*(H+12),zt,b*(H-12)),(0,1,0),-T.KAIDE_KALINLIK-.05-w-zt,c)
    m.renk("mavi",g+"_govde"); m.renk("celik",*[f"{g}_aski{i+1}" for i in range(len(kon))])
def zincir(m,k,s):
    c=c_mil(s); m.ac("AnaMil"); zdisli(m,f"TH_anadisli_{k}",c,65,(96,14)); m.renk("siyah",f"TH_anadisli_{k}"); t0=T.xy2st(MILYER[k])[1]
    n="TH_zincir_"+k; m.uzuv(n,"TH",sabit=True)
    for i,z in enumerate((-9.2,6.2)): halka(m,f"{n}_lama{i+1}",c.oteki((0,0,z)),(0,0),(t0,0),RZ-7.5,RZ-7.5,15,3)
    m.renk("celik",f"{n}_lama1",f"{n}_lama2")
def kayis(m,a,b,z,R=RKY,yer=MILYER):
    for q,n in ((a,b),(b,a)): m.ac("Mil_"+q); kasnak(m,f"TH_kasnak_{q}_{n}",Cerceve((*yer[q],0)),R,40,z,GEN)
    n=f"TH_kayis_{a}_{b}"; m.uzuv(n,"TH",sabit=True); halka(m,n+"_bant",Cerceve((0,0,z-GEN/2)),yer[a],yer[b],R,R,3.0,GEN); m.renk("siyah",n+"_bant")
def reduktor(m):
    c=c_mil(0); s0,t0=T.xy2st(P_RED); n="TH_reduktor"; m.uzuv(n,"TH",sabit=True); a,b=1162.0,1340.0; y=lambda z:z-T.Z_MIL
    m.kutu(n+"_govde",(-112,140),(y(-452),y(-216)),(a,b),c); m.kutu(None,(-98,126),(y(-438),y(-230)),(a+14,b-14),c,"cut",n+"_govde"); m.delik(n+"_govde",67,(0,0,a-5),(0,0,1),24,c)
    q=Cerceve((*P_RED,0)); m.delik(n+"_govde",42.2,(0,0,-240),(0,0,1),40,q); m.boru(n+"_giris_kapak",120,42.2,(0,0,-215.95),(0,0,1),16,q); m.boru(n+"_cikis_kapak",130,67,(0,0,a-14.05),(0,0,1),14,c)
    for i in range(5): m.kutu(f"{n}_kanat{i+1}",(140.05,150),(y(-420),y(-250)),(a+20+i*31,a+28+i*31),c)
    for i,(p,w) in enumerate(((-90,a+18),(-90,b-18),(118,a+18),(118,b-18))): m.sil(f"{n}_aski{i+1}",24,(p,y(-216)+.05,w),(0,1,0),-T.KAIDE_KALINLIK+216-.1,c)
    m.renk("mavi",n+"_govde",*[f"{n}_kanat{i+1}" for i in range(5)]); m.renk("dokum",n+"_giris_kapak",n+"_cikis_kapak"); m.renk("celik",*[f"{n}_aski{i+1}" for i in range(4)])
    # satın alınan kapalı birim: iç dişli, bölüm silindirleriyle gösterilen tek kademe sonsuz vida (V). Göbek ana mile kamalıdır; giriş mili alttan da yataklanır
    m.sil(None,62,(0,0,-440),(0,0,1),42,q,"join",n+"_govde"); m.delik(n+"_govde",42.2,(0,0,-436),(0,0,1),40,q)
    m.ac("AnaMil"); m.sil("TH_red_cikis_gobegi",90,(0,0,a+14.5),(0,0,1),90,c); m.delik("TH_red_cikis_gobegi",65,(0,0,a+14),(0,0,1),1235.05-a-14,c); m.renk("bronz","TH_red_cikis_gobegi")
    g="TH_RedGiris"; m.uzuv(g,"TH"); m.sil(g+"_mil",42,(0,0,-435),(0,0,1),435+Z_VK+28,q); m.sil(None,48.4,(0,0,-385),(0,0,1),102,q,"join",g+"_mil"); kasnak_v(m,g+"_kasnak",q,R_RED,42); m.renk("celik",g+"_mil"); m.donme("J_TH_red_giris","Sase",g,(0,0,0),(0,0,1),q); m.bagla("J_ana","J_TH_red_giris",RED_ORAN)
    p=Cerceve((*P_MOT,0)); g="TH_MotorMil"; m.uzuv(g,"TH"); m.sil(g+"_mil",42,(0,0,-300),(0,0,1),300+Z_VK+28,p); kasnak_v(m,g+"_kasnak",p,R_MOT,42); m.renk("celik",g+"_mil"); m.donme("J_TH_motor","Sase",g,(0,0,0),(0,0,1),p); m.bagla("J_ana","J_TH_motor",RED_ORAN*R_RED/R_MOT)
    n="TH_motor"; m.uzuv(n,"TH",sabit=True); m.sil(n+"_govde",258,(0,0,-640),(0,0,1),380,p); m.delik(n+"_govde",42.2,(0,0,-320),(0,0,1),80,p); m.boru(n+"_flans",300,42.2,(0,0,-259.95),(0,0,1),18,p); m.sil(n+"_fan",262,(0,0,-705),(0,0,1),64.9,p); m.kutu(n+"_klemens",(129,190),(-60,60),(-520,-400),p)
    m.renk("mavi",n+"_govde",n+"_flans",n+"_klemens"); m.renk("siyah",n+"_fan")
    m.kutu(n+"_ayak",(-150,150),(-170,170),(-840,-828),p); m.kutu(n+"_kolon",(-205,-151),(-120,120),(-827.95,-225),p); m.kutu(n+"_konsol",(-150.95,150),(-150,150),(-241.9,-226),p); m.delik(n+"_konsol",120,(0,0,-250),(0,0,1),40,p); m.kutu(n+"_taban",(-206,-150),(-125,125),(-840,-828),p) ; m.renk("dokum",n+"_ayak",n+"_kolon",n+"_konsol",n+"_taban")
    n="TH_vkayis"; m.uzuv(n,"TH",sabit=True)
    for i in range(3): halka(m,f"{n}{i+1}",Cerceve((0,0,Z_VK-19+i*19-5)),P_RED,P_MOT,R_RED-8,R_MOT-8,8,10)
    m.renk("siyah",*[f"{n}{i+1}" for i in range(3)])
def kasnak_v(m,ad,c,R,delik):
    r=[(delik/2,Z_VK-30),(R+2,Z_VK-30)]
    for i in range(3): z=Z_VK-19+i*19; r+=[(R+2,z-6.2),(R-8.05,z-5.2),(R-8.05,z+5.2),(R+2,z+6.2)]
    r+=[(R+2,Z_VK+30),(delik/2,Z_VK+30)]; m.donel(ad,c,r); m.renk("alu",ad)
def kur(m,ek_kayis=()):
    m.grup("TH")
    for k,s in ZINCIR.items(): aci_kutu(m,k,s); zincir(m,k,s)
    for a,b,z in [*KAYISLAR,*ek_kayis]: kayis(m,a,b,z)
    reduktor(m)
def deneme(m):
    """tek başına deneme: istasyon milleri yerine düz çubuklar"""
    for k,(x,y) in MILYER.items(): ist_mil(m,k,Cerceve((x,y,0)),-255 if k in ZINCIR else -190,30,40)
    kur(m)
