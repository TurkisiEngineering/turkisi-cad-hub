"""Besleme: gövde taslağı haznesi, döner vakumlu besleme kafası, besleme istasyonunun tutucu açma pimi ve iki kenar ısıtıcısı.
Çerçeveler: FB transfer ekseni, +x besleme kolu boyunca dışa (ρ), +y=η kafa mili ekseni, +z yukarı. KF kafa kesit düzlemi:
x tarete doğru (RC-ρ), y yukarı, z=η. SF ana mil planı: (s, t, Z). HF hazne: x taslağın kısa kenarına, y=η, z yığın ekseni.
Sınıflar: B belgede yazan, Ö çizimden ölçeklenen, H hesaplanan, V varsayım."""
from iskelet import *
BILGI=("Eğik haznedeki gövde taslakları dört vakum milli döner kafayla tek tek alınır ve durakta transfer taretinin tutucusuna bırakılır. "
 "Kafa ana milin sol ucundan 1:1 konik kutu, dikey mil, 2:1 konik kutu ve 2:1 dişli kayışla çevrim başına 90° döner. Vakum milleri sabit orta kasnağa 3:1 kayışla bağlıdır; "
 "bu yüzden mutlak -2 kat döner ve vantuzlar 30° alma ile alttaki bırakma konumunda tam dışa bakar (INST 96.1, Şekil 4). Tutucu açma pimi ve iki sıcak hava memesi ana mildeki plaka kamlarla, "
 "makaralı kol ve itme çubuğu üzerinden dikey kızaklarda çalışır. Isıtıcı 1 taslağın A kanadına gelen kenarını alttan, ısıtıcı 2 öteki kenarını üstten ısıtır. Kafa yarıçapı, faz ve kam ölçüleri yayımlanmadığı için varsayımdır.")
# ---------------------------------------------------------------- ölçüler
RK_I,RK_O,APEX,YARI=276.0,404.4,69.8,37.86/2               # H: 12 oz taslak açınımı; yay merkezi transfer ekseninin 69,8 mm gerisinde
YARI_B=YARI+math.degrees(T.DIKIS/((RK_I+RK_O)/2))/2        # H: bindirme payı iki kenara eşit bölünmüş yarı açı (is_parcasi ile aynı)
RC=240.0            # V: vantuz sırasının transfer ekseninden uzaklığı (alt çene ucu 218-219, vantuz Ø22)
RV=150.0            # V: vakum milleri dairesi. INST 96.1 resimlerinde ölçek yok; taslağın kafa milinin yanından geçmesi için ≥ 145 gerekir
LV=78.0             # Ö: vantuz dudağı-mil uzaklığı / RV = 0,52 (INST 96.1 Şekil 4'te 0,53 ölçüldü)
R_ORTA,R_VAK=78.78,26.26   # Ö/H: HTD 5M 99/33 diş = 3:1; RV/R_ORTA = 1,904 (Şekil 4: 1,91)
TH_BIRAK=40.0       # V: bırakma açısı (durak içinde, tutucu 60-85°'de kapanır)
ZK=T.Z_TASLAK+T.T_GOVDE/2+RV+LV                            # H: kafa ekseni yüksekliği
FB=c_kol(T.T0,T.ACI_T[0]); KF=FB.oteki((RC,0,ZK),(-1,0,0),(0,1,0)); SF=Cerceve((*T.st2xy(0,0),0),(*T.U,0),(0,0,1))
FI0=270-T.BES_ORAN*TH_BIRAK                                # 0. vakum milinin ev açısı (KF); bırakma 270°, alma 150° (yataydan 30°)
KH=KF.don(FI0-225)                                         # kafa gövdesi çerçevesi: INST 96.1 Şekil 4 duruşu, miller 45° köşelerde
def e2(a,r=1.0): return np.array([r*T.cosd(a),r*T.sind(a)])
def vf(fi):
    """vakum mili çerçevesi (KF açısı fi): z vantuz yönü (90-2fi), x taslağın kısa kenarına, y=η"""
    al=90-2*fi; return KF.oteki((*e2(fi,RV),0),(*e2(al+90),0),(*e2(al),0))
S_KUTU=-930.0       # V: 1:1 konik kutunun dikey ekseni. Mil ucu s=-870; -860 seçilirse kutu, sarma çapraz milinin s -837..-789'daki R≈118 konik dişlisine girer
_v=FB.yerel((*T.st2xy(S_KUTU,0),0)); RO_V,ET_V=float(_v[0]),float(_v[1])
KY=125.0; R_KB,R_KK=61.12,30.56                            # V: 8M 48/24 diş = 2:1, eksen aralığı 125
ZJ=ZK-math.sqrt(KY**2-(RO_V-RC)**2)                        # ara mil yüksekliği
HF=KF.oteki((*e2(150,RV+LV),0),(*e2(240),0),(*e2(150),0)); H_BOS=.4   # hazne: ön taslak yüzü dudak ucundan 0,4 mm geride (körük esnemesi kapatır, V)
PIM_ALT,PIM_UST=T.TUTUCU_Z-T.PIM_ARALIK,T.TUTUCU_Z+T.TUTUCU_KALKIS
IS_STROK,IS_ARA=14.0,2.5                                   # V: ısıtıcı stroku, çalışma aralığı
MEME_R=(284.0,402.0)                                       # V: memenin kenar boyunca kapsadığı aralık (yay merkezinden yarıçap)
R_MAK=12.7          # V: 1 in kam makarası (gövde 15,9 mm)
RHO=70.0            # V: makara merkezinin ana mil ekseninden orta uzaklığı
DALGA=.0005         # °: çözücü salınan takipçide kusursuz dairesel durağı okuyamıyor; kol açısına ±0,0005° pay (kızakta < 0,004 mm). Payın eğimi durakta hiç sıfırlanmaz
# ---------------------------------------------------------------- yardımcılar
BOYA={}
def boya(ad,*b): BOYA.setdefault(ad,[]).extend(b)
def taslak_nok(ua,pay=0.0,n=14):
    """düz taslak çevresi (x: kısa kenara, y=η); ua: yay merkezinin x'i, pay: dışa ofset"""
    N=[]
    for r,sg in ((RK_I-pay,1),(RK_O+pay,-1)):
        a=YARI_B+math.degrees(math.asin(pay/r))
        for q in np.linspace(-a,a,n)*sg: N.append((ua-r*T.cosd(q),r*T.sind(q)))
    return N
def bant_yolu(D,kal,bos=.1,adim=5.0):
    """kasnaklara sarılı kapalı bandın dış ve iç çokgeni. D=[(x,y,r,yön)]; +1 iç yüzü, -1 sırtı kasnağa değer; dolaşım saatin tersi"""
    n=len(D); C=np.array([d[:2] for d in D],float); S=[d[3] for d in D]; R=[d[2]+bos+kal/2 for d in D]; B=[]; tp=2*math.pi
    for i in range(n):
        j=(i+1)%n; v=C[j]-C[i]; B.append(math.atan2(v[1],v[0])+math.acos((S[j]*R[j]-S[i]*R[i])/np.hypot(*v)))
    out=[]
    for e in (kal/2,-kal/2):
        N=[]
        for i in range(n):
            a,b=B[i-1],B[i]; w=(b-a)%tp if S[i]>0 else -((a-b)%tp); k=max(2,int(abs(math.degrees(w))/adim)+1)
            for q in np.linspace(a,a+w,k): N.append(C[i]-S[i]*(R[i]+S[i]*e)*np.array([math.cos(q),math.sin(q)]))
        out.append(N)
    return out
def cok_cevre(m,ad,c,NN,boy,op="new",h=None):
    """tek eskizde birkaç kapalı çokgen; iç içe olanlar delik olur"""
    e=m._ad("es"); m.eskiz(e,c)
    for N in NN: m.komut("sketch.line",points=[fl(q) for q in N],closed=True)
    m.komut("sketch.finish"); m.komut("solid.extrude",sketch=e,distance=float(boy),**m._op(ad,op,h)); return ad
def bant(m,ad,c,D,kal,gen): cok_cevre(m,ad,c,bant_yolu(D,kal),gen); boya("siyah",ad)
def civata(m,h,c,yer,z,d=18,b=10):
    """silindir başlı cıvatalar (z'den +z yönünde), h gövdesine eklenir"""
    for x,y in yer: m.sil(None,d,(x,y,z-1),(0,0,1),b+1,c,"join",h)
class Kol:
    """Ana mil kamı -> makaralı kol -> itme çubuğu -> dikey kızak. (t,Z) düzleminde çözülür; s_ref kol plakasının yüzü, d kama doğru ±1."""
    def __init__(k,ad,s_ref,d,t_o,t_s,a_r,z_pim,faz,yn):
        """t_o kol mili, t_s çubuk, a_r çubuk düzleminin s_ref'ten uzaklığı, z_pim(θ) kızak üstündeki çubuk pimi yüksekliği, faz/yn durak payının sıfır açısı ve yönü"""
        k.faz,k.yn=faz,yn; k.ad,k.s,k.d,k.to,k.ts,k.ar,k.z=ad,s_ref,d,t_o,t_s,a_r,z_pim; k.yon=1 if t_s>t_o else -1; k.Le=abs(t_s-t_o); k.lk=abs(t_o); k.zo=T.Z_MIL+RHO
        th=np.arange(0,360,.25); z=z_pim(th); k.zm=float((z.max()+z.min())/2); k.L=k.zm-k.zo; k.oran=k.Le/k.lk
        k.M,k.Pr=kam_salinim(k.makara,1,R_MAK,360); k.psi0=float(k.psi(0.0))
        # denetim: basınç açısı ve merkez eğrisi eğriliği
        Q=k.makara(th); dq=np.gradient(Q,np.radians(th),axis=0); v=dq-np.stack([-Q[:,1],Q[:,0]],1); N=np.stack([-v[:,1],v[:,0]],1)/np.linalg.norm(v,axis=1)[:,None]
        p=np.radians(k.psi(th)); A=np.stack([-k.yon*np.sin(p),np.cos(p)],1); k.basinc=float(np.degrees(np.arccos(np.clip(np.abs((N*A).sum(1)),0,1))).max())
        k.egri=float(egrilik(kam_salinim(k.makara,1,R_MAK,1440)[0])[0]); k.kalkis=float(np.ptp(np.hypot(*Q.T)))
    def psi(k,th):
        """kol açısı (°, yataydan); çubuk boyu kapanış denkleminden Newton ile"""
        z=np.asarray(k.z(th),float); p=np.arcsin((z-k.zm)/k.Le)
        for _ in range(6):
            f=(k.Le*(1-np.cos(p)))**2+(z-k.zo-k.Le*np.sin(p))**2-k.L**2; g=2*k.Le**2*(1-np.cos(p))*np.sin(p)-2*(z-k.zo-k.Le*np.sin(p))*k.Le*np.cos(p); p=p-f/g
        return np.degrees(p)
    def makara(k,th): p=np.radians(k.psi(th)+k.yn*DALGA*np.sin(np.radians(np.asarray(th)-k.faz))); return np.stack([k.to+k.yon*k.lk*np.cos(p),RHO+k.lk*np.sin(p)],1)
    def kur(k,m,kizak):
        """kam, kol, çubuk, askı ve mafsallar; kızak uzvu önceden kurulmuş olmalı"""
        ad,s,d,c=k.ad,k.s,k.d,C_MIL; y=lambda Z:Z-T.Z_MIL; up=(0,1,0); ax=(0,0,1); p=math.radians(k.psi0)
        m.ac("AnaMil"); e=m.egri_profil(ad+"_kam",c_mil(min(s+12*d,s+26*d)),k.Pr,14,delikler=[(0,0,65)]); boya("kam",ad+"_kam")
        E=(k.to+k.yon*k.Le*math.cos(p),y(k.zo)+k.Le*math.sin(p)); K=k.makara(np.array([0.0]))[0]; S=(k.ts,y(float(k.z(0.0))))
        L=c.oteki((k.to,y(k.zo),s),(k.yon*math.cos(p),math.sin(p),0),(0,0,d)); g=ad+"_kol"; m.uzuv(g,"BS"); h=g+"_plaka"
        m.profil(h,L,[(-20,-13),(-9,-20),(k.lk+18,-20),(k.Le+13,-11),(k.Le+13,11),(k.lk+18,20),(-9,20),(-20,13)],10); m.sil(None,38,(0,0,4),ax,14,L,"join",h); m.delik(h,20.05,(0,0,-1),ax,30,L)
        m.sil(None,11.1,(k.lk,0,4),ax,24.5,L,"join",h); m.sil(None,12,(k.Le,0,4),ax,k.ar+5,L,"join",h); m.boru(g+"_makara",2*R_MAK,11.1,(k.lk,0,11),ax,15.9,L); boya("turuncu",h); boya("takim",g+"_makara")
        g2=ad+"_cubuk"; m.uzuv(g2,"BS"); sr=s+d*k.ar; v=np.array([S[0]-E[0],S[1]-E[1]]); n=np.hypot(*v); w=v/n; h=g2+"_govde"
        m.sil(h,14,(E[0]+w[0]*8,E[1]+w[1]*8,sr),(w[0],w[1],0),n-16,c)
        for q in (E,S): m.sil(None,24,(q[0],q[1],sr-7.2),ax,14.4,c,"join",h)
        for q in (E,S): m.delik(h,12.05,(q[0],q[1],sr-8),ax,16,c)
        boya("celik",h)
        a=ad+"_aski"; m.uzuv(a,"BS",sabit=True); l,r=sorted((s-9*d,s+26.5*d)); zt=y(-T.KAIDE_KALINLIK-.02); zb=y(k.zo)-20             # kaide altına asılı U yatak
        m.profil(a+"_govde",c.oteki((k.to+28,0,0),(0,0,1),(-1,0,0)),[(l-12,zt),(l-12,zt-12),(l,zt-12),(l,zb),(l+8,zb),(l+8,zt-12),(r-8,zt-12),(r-8,zb),(r,zb),(r,zt-12),(r+12,zt-12),(r+12,zt)],56)
        m.sil(a+"_mil",20,(k.to,y(k.zo),l-3),ax,r-l+6,c); boya("dokum",a+"_govde"); boya("celik",a+"_mil")
        J="J_"+ad; m.donme(J+"_kol",a,g,(k.to,y(k.zo),s),ax,c); m.donme(J+"_cubuk",g,g2,(*E,sr),ax,c); m.donme(J+"_ust",g2,kizak,(*S,sr),ax,c)
        m.kam_bag("J_ana",J+"_kol",e,(K[0],K[1],s+19*d),R_MAK,g,ax,c)
# yasalar (mutlak yükseklikler)
def z_pabuc(th): return PIM_ALT+(PIM_UST-PIM_ALT)*T.Y["pim_besleme"](th)            # pim pabucunun üst yüzü
def d_is1(th): return -IS_STROK*(1-T.Y["isitici"](th))                              # ısıtıcı 1 kızağının çalışma konumundan farkı
def d_is2(th): return IS_STROK*(1-T.Y["isitici"](th))
_pb=SF.yerel(FB.p((T.TUTUCU_R,0,0))); S_PB,T_PB=float(_pb[0]),float(_pb[1])
KP=Kol("BS_pim",-691.0,1,-150.0,T_PB,S_PB+691.0,lambda th:z_pabuc(th)-34,165.0,-1)
K1=Kol("BS_is1",-731.0,1,130.0,-75.0,19.0,lambda th:72+d_is1(th),97.5,1)
K2=Kol("BS_is2",-349.5,-1,160.0,-175.0,18.5,lambda th:238+d_is2(th),97.5,-1)
KAIDE_ACIKLIK=[("daire",*[round(float(q),3) for q in SF.p((s,t,0))[:2]],d) for s,t,d in ((S_PB,T_PB,34.0),(-712.0,-75.0,34.0),(-368.0,-175.0,34.0),(S_KUTU,0,60.0))]
IZIN=[]
# ---------------------------------------------------------------- 1. ana mil sol ucundan kafaya tahrik
def kasnak(m,ad,c,R,delik):
    """flanşlı dişli kayış kasnağı, η 234..258"""
    m.donel(ad,c,[(delik/2,234),(R+4,234),(R+4,236),(R,236),(R,256),(R+4,256),(R+4,258),(delik/2,258)]); boya("alu",ad)
def tahrik(m):
    c=C_MIL.oteki((0,0,S_KUTU)); w=T.Z_MIL                                              # orijin konik tepe noktası
    m.ac("AnaMil"); m.donel("BS_ana_konik",c,[(0,26.2),(26,26.2),(43.9,44.1),(32,50),(32,59.95),(0,59.95)]); boya("kam","BS_ana_konik")   # mil ucuna flanşlı 1:1 konik (diş yerine bölüm konisi)
    m.uzuv("BS_kutu1","BS",sabit=True); H=62; zt=-196-w; g="BS_kutu1_govde"; m.kutu(g,(-H,H),(-H,zt),(-H,H),c); m.kutu(None,(-H+10,H-10),(-H+10,zt-12),(-H+10,H-10),c,"cut",g); m.delik(g,67,(0,0,0),(0,0,1),H+20,c); m.delik(g,32,(0,0,0),(0,1,0),zt+20,c)
    for a in (-1,1):
        for b in (-1,1): m.sil(None,18,(a*(H-12),zt-2,b*(H-12)),(0,1,0),-T.KAIDE_KALINLIK-.05-w-zt+2,c,"join",g)
    boya("mavi",g)
    q=FB.oteki((RO_V,ET_V,0)); m.uzuv("BS_dikey","BS"); m.donel("BS_dikey_mil",q,[(0,w+26.2),(26,w+26.2),(43.9,w+44.1),(32,w+54),(20,w+58),(15,w+58),(15,ZJ-62),(20,ZJ-60),(26.7,ZJ-54),(18.7,ZJ-38),(0,ZJ-38)]); boya("kam","BS_dikey_mil")
    m.donme("J_BS_dikey","BS_kutu1","BS_dikey",(0,0,0),(0,0,1),q); m.bagla("J_ana","J_BS_dikey",-1)
    # kolon ve üstte 2:1 konik kutu
    m.uzuv("BS_kolon","BS",sabit=True); z0,z1=ZJ-86,ZJ+66; g="BS_kolon_boru"; m.donel(g,q,[(15.05,0),(75,0),(75,16),(45,16),(45,z0),(37,z0),(37,14),(15.05,14)]); civata(m,g,q,[(57,25),(-57,25),(57,-25),(-57,-25)],16)
    y0,y1=-54.0,44.0; g="BS_kutu2_govde"; m.kutu(g,(-66,66),(y0,y1),(z0,z1),q); m.kutu(None,(-57,57),(y0+9,y1+1),(z0+12,z1-10),q,"cut",g); m.delik(g,30.1,(0,0,z0-1),(0,0,1),20,q); m.delik(g,25.1,(0,y0-1,ZJ),(0,1,0),20,q)
    m.kutu("BS_kutu2_kapak",(-66,66),(y1,y1+8),(z0,z1),q); civata(m,"BS_kutu2_kapak",q.oteki((0,y1+8,0),(1,0,0),(0,1,0)),[(a*52,-z) for a in (-1,1) for z in (z0+14,z1-14)],0,12,6); boya("mavi","BS_kolon_boru",g); boya("dokum","BS_kutu2_kapak")
    j=FB.oteki((RO_V,ET_V,ZJ),(1,0,0),(0,-1,0)); L=ET_V-234                              # z = -η (kafaya doğru)
    m.uzuv("BS_ara","BS"); m.donel("BS_ara_disli",j,[(0,18.9),(37.6,18.9),(53.8,27),(42,38),(20,44),(12.5,44),(12.5,L),(0,L)]); kasnak(m,"BS_ara_kasnak",FB.oteki((RO_V,0,ZJ),(1,0,0),(0,1,0)),R_KK,25.0); boya("kam","BS_ara_disli")
    m.donme("J_BS_ara","BS_kolon","BS_ara",(RO_V,300,ZJ),(0,1,0),FB); m.bagla("J_BS_dikey","J_BS_ara",-.5)
    m.uzuv("BS_kayis2","BS",sabit=True); bant(m,"BS_kayis2_bant",KF.oteki((0,0,237)),[(0,0,R_KB,1),(RC-RO_V,ZJ-ZK,R_KK,1)],4.0,18)
# ---------------------------------------------------------------- 2. yan şase
SASE_NOK=[(310,0),(505,0),(505,440),(532,500),(416,704),(362,692),(300,604),(168,540),(168,366),(310,244)]
def sase(m):
    m.uzuv("BS_sase","BS",sabit=True); P=FB.oteki((0,0,0),(1,0,0),(0,-1,0))              # x=ρ, y=Z, z=-η
    for ad,e0,e1,de,a,b,o in (("BS_yan_A",-196,-180,66.0,-181,-150,4),("BS_yan_B",215,231,62.0,185,216,-4)):
        m.profil(ad,P.oteki((0,0,-e1)),SASE_NOK,e1-e0,delikler=[(RC,ZK,de),(410,130,110),(410,300,90)]); m.kutu(None,(310,505),(a,b),(0,16),FB,"join",ad); civata(m,ad,FB,[(x,(a+b)/2+o) for x in (335,480)],16)
    for i,(r,z) in enumerate(((345,50),(485,215))): m.sil(f"BS_bag{i+1}",28,(r,-180,z),(0,1,0),395,FB)
    m.donel("BS_yatak_A",KF,[(20.05,-214),(34,-214),(34,-208),(52,-208),(52,-196),(33,-196),(33,-181),(20.05,-181)])
    m.donel("BS_sabit_kovan",KF,[(20.05,167),(31,167),(31,209),(54,209),(54,215),(31,215),(31,231),(20.05,231)]); m.donel("BS_orta_kasnak",KF,[(31,167),(R_ORTA,167),(R_ORTA,193),(31,193)])   # INST 96.1: sıkma bileziğiyle kilitli sabit kasnak
    # döner vakum plakası: delik 58,67 B (SB 207.2), dış çap ≈124 Ö. Yarıklar KF açılarında (V): alma öncesinden bırakmaya vakum, sonra üfleme ve havalandırma
    m.boru("BS_vakum_plaka",124,58.67,(0,0,-180),(0,0,1),16.9,KF); Y=[]
    for a0,a1 in ((143,262),(268,280),(300,330)): A=np.linspace(a0,a1,max(4,int((a1-a0)/6))); Y.append([e2(a,42) for a in A]+[e2(a,52) for a in A[::-1]])
    cok_cevre(m,None,KF.oteki((0,0,-171)),Y,10,"cut","BS_vakum_plaka")
    boya("dokum","BS_yan_A","BS_yan_B"); boya("celik","BS_bag1","BS_bag2"); boya("bronz","BS_yatak_A","BS_sabit_kovan","BS_vakum_plaka"); boya("alu","BS_orta_kasnak")
# ---------------------------------------------------------------- 3. döner kafa
def kafa(m):
    m.uzuv("BS_kafa","BS"); m.sil("BS_kafa_mil",40,(0,0,-210),(0,0,1),470,KH); W,V=1.07*RV,.62*RV; O=[(W,-V),(W,V),(V,W),(-V,W),(-W,V),(-W,-V),(-V,-W),(V,-W)]; M=[(*e2(45+90*i,RV),30.1) for i in range(4)]      # plaka biçimi Ö: Şekil 4
    for ad,h0,h1,d in (("BS_kafa_plaka1",-163,-151,40),("BS_kafa_plaka2",151,163,40),("BS_kafa_plaka3",197,207,66)): m.profil(ad,KH.oteki((0,0,h0)),O,h1-h0,delikler=[(0,0,d),*M]); boya("alu",ad)
    m.boru("BS_kafa_gobek1",92,40,(0,0,-151),(0,0,1),10,KH); m.boru("BS_kafa_gobek2",92,40,(0,0,141),(0,0,1),10,KH)
    for i in range(4): m.sil(None,8,(*e2(45+90*i,42),-146),(*e2(45+90*i),0),RV-42-16.5,KH,"join","BS_kafa_gobek1")                       # vakum dağıtım göbeği ve boruları
    for i,(x,y) in enumerate(((146,0),(0,146),(-146,0),(0,-146))): m.sil(f"BS_ara_cubuk{i+1}",14,(x,y,163),(0,0,1),34,KH)
    G=((-.70*RV,-.09*RV,10.0),(.70*RV,-.09*RV,10.0),(0,.74*RV,10.0))                                                                     # Ö: iki avara ve gergi (Şekil 4)
    for i,(x,y,r) in enumerate(G): m.sil(f"BS_avara{i+1}",2*r,(x,y,163),(0,0,1),34,KH)
    a=RV/math.sqrt(2); bant(m,"BS_kayis1",KH.oteki((0,0,169)),[(-a,a,R_VAK,1),(-a,-a,R_VAK,1),(*G[0],-1),(0,0,R_ORTA,1),(*G[1],-1),(a,-a,R_VAK,1),(a,a,R_VAK,1),(*G[2],-1)],3.0,22)
    w,v=W+8,V+3.5; m.profil("BS_kayis_kapagi",KH.oteki((0,0,150)),[(w-2,0),(w,0),(w,v),(v,w),(-v,w),(-w,v),(-w,0),(-w+2,0),(-w+2,v-1),(-v+1,w-2),(v-1,w-2),(w-2,v-1)],58); [m.kutu(None,sorted((s_*(W+.05),s_*(W+6.5))),(12,30),h_,KH,'join','BS_kayis_kapagi') for s_ in (1,-1) for h_ in ((152,162),(198,206))]; [m.kutu(None,(-9,9),(W+.05,W+6.5),h_,KH,'join','BS_kayis_kapagi') for h_ in ((152,162),(198,206))]      # sarı kapağın üst yarısı (Şekil 1); alt yarı kayış görünsün diye çizilmedi
    kasnak(m,"BS_kafa_kasnak",KF,R_KB,40.0); boya("celik","BS_kafa_mil","BS_kafa_gobek2",*[f"BS_ara_cubuk{i+1}" for i in range(4)],*[f"BS_avara{i+1}" for i in range(3)]); boya("sari","BS_kayis_kapagi"); boya("bronz","BS_kafa_gobek1")
    m.donme("J_BS_kafa","BS_sase","BS_kafa",(0,0,0),(0,0,1),KF); m.bagla("J_BS_ara","J_BS_kafa",.5)
    # vakum mili: tek tanım, dört yerleşim. fi -> fi+90k iken mil yönü -180k döner (sabit orta kasnak, 3:1)
    v=vf(FI0); m.uzuv("BS_vak","BS"); m.sil("BS_vak_mil",30,(0,-176,0),(0,1,0),384,v); m.sil("BS_vak_kasnak",2*R_VAK,(0,167,0),(0,1,0),26,v); m.delik("BS_vak_kasnak",30,(0,166,0),(0,1,0),28,v); h="BS_vak_cubuk"
    m.profil(h,v.oteki((-18,0,0),(0,1,0),(1,0,0)),[(-92,22),(-75,22),(-75,-21),(-49,-21),(-49,22),(49,22),(49,-21),(75,-21),(75,22),(92,22),(92,38),(-92,38)],36); m.delik(h,30,(0,-100,0),(0,1,0),200,v)
    n="BS_vak_vantuz"; V_=[m.donel(b_,v.oteki((0,y_,0)),[(0,38),(5,38),(5,50),(9,52),(9,55),(6,58),(9.5,61),(9.5,64),(6,67),(10,71),(11,LV-1.2),(8,LV),(6.5,LV),(4,72),(0,72)]) for b_,y_ in zip((n,f"{n}2",f"{n}3",f"{n}4"),(-78,-26,26,78))]       # V: körüklü vantuz Ø22, dudak halkası Ø16. Tek tek çizilir: desen gövdeleri bileşenin kopyalarına geçmiyor
    boya("celik","BS_vak_mil"); boya("alu","BS_vak_kasnak",h); boya("kirmizi",n,*[f"{n}{i}" for i in (2,3,4)])
    for k in range(1,4):
        o=f"BS_vak:{k+1}"; m.komut("occurrence.copy",component="BS_vak"); m.komut("occurrence.move",occurrence=o,axis=fl(KF.z),origin=fl(KF.o),angle=math.radians(90*k)); m.komut("occurrence.move",occurrence=o,axis=fl(KF.z),origin=fl(KF.p((*e2(FI0+90*k,RV),0))),angle=math.radians(-270*k))
    for k in range(4): m.donme(f"J_BS_vak{k+1}","BS_kafa",f"BS_vak:{k+1}",(*e2(FI0+90*k,RV),0),(0,0,1),KF); m.bagla("J_BS_kafa",f"J_BS_vak{k+1}",-3)
# ---------------------------------------------------------------- 4. hazne
def hazne(m):
    m.uzuv("BS_hazne","BS",sabit=True); ua=RC+APEX; k=HF
    m.profil("BS_yigin",k.oteki((0,0,H_BOS)),taslak_nok(ua),40); boya("kagit","BS_yigin")
    for ad,z,e0,e1 in (("BS_hazne_cerceve1",14,-179.95,214.95),("BS_hazne_cerceve2",150,-172,172)): cok_cevre(m,ad,k.oteki((0,0,z)),[[(-124,e0),(76,e0),(76,e1),(-124,e1)],taslak_nok(ua,3.0)],12); boya("mavi",ad)
    R=[]
    for r,a in ((RK_I-5.2,15),(RK_O+5.2,10)): R+=[(ua-r*T.cosd(s*a),r*T.sind(s*a)) for s in (-1,1)]
    for r in (300,388): R+=[(ua-(r*T.cosd(YARI_B)-5.2*T.sind(YARI_B)),s*(r*T.sind(YARI_B)+5.2*T.cosd(YARI_B))) for s in (-1,1)]
    for i,(x,y) in enumerate(R): h=f"BS_kilavuz{i+1}"; m.sil(h,10,(x,y,H_BOS-3.1),(0,0,1),213,k); m.sil(None,16,(x,y,H_BOS-3.1),(0,0,1),3,k,"join",h); boya("celik",h)      # uçtaki Ø16 pul ön taslağı 2,8 mm tutar
    h="BS_baski_plaka"; m.profil(h,k.oteki((0,0,H_BOS+40.05)),taslak_nok(ua,-6.0,6),6); m.sil(None,60,(-28,0,H_BOS+45),(0,0,1),46,k,"join",h); boya("alu",h)
# ---------------------------------------------------------------- 5. tutucu açma pimi
Y_DIR=32.0; Z_YB=70.0; YAY_PIM=dict(d=3.5,D=22.5,tur=8,na=6,Lk=33.0)               # V/H  kılavuz direkleri; yayların üst oturması ve ölçüsü (hesap kuvvet.py)
def pim(m):
    zt=float(z_pabuc(0)); r=T.TUTUCU_R; b=FB.oteki((r,0,0)); s=C_MIL.oteki((T_PB,0,S_PB)); y=lambda Z:Z-T.Z_MIL
    m.uzuv("BS_pim_kilavuz","BS",sabit=True); g="BS_pim_blok"; m.profil(g,b.oteki((0,50,0),(1,0,0),(0,-1,0)),[(-25,0),(64,0),(64,14),(25,14),(25,96),(-25,96)],100); m.delik(g,34,(0,0,-1),(0,0,1),100,b)
    for q in (-Y_DIR,Y_DIR): m.delik(g,14.05,(0,q,-1),(0,0,1),100,b); m.delik(g,24,(0,q,-1),(0,0,1),Z_YB+1,b); m.boru(f"BS_pim_burc{1+(q>0)}",22,14.05,(0,q,96),(0,0,1),8,b)
    civata(m,g,b,[(46,-28),(46,28)],14); boya("dokum",g); boya("bronz","BS_pim_burc1","BS_pim_burc2")
    m.uzuv("BS_pim_kizak","BS"); A=np.linspace(-T.PIM_YAY,T.PIM_YAY,14); g="BS_pim_pabuc"; m.profil(g,FB.oteki((0,0,zt-10)),[e2(a,r-9) for a in A]+[e2(a,r+9) for a in A[::-1]],9.99)
    h="BS_pim_kopru"; m.kutu(h,(-9,9),(-40,40),(zt-22,zt-15.5),b); m.kutu(None,(-9,9),(-31.5,31.5),(zt-15.5,zt-10),b,"join",h); zc=y(zt)
    m.profil(None,s.oteki((13,0,0),(0,0,1),(-1,0,0)),[(-13,zc-21),(-13,zc-46),(-7.5,zc-46),(-7.5,zc-21.9),(7.5,zc-21.9),(7.5,zc-46),(13,zc-46),(13,zc-21)],26,op="join",h=h)
    zw=Z_YB-YAY_PIM["Lk"]-(PIM_UST-zt)
    for i,q in enumerate((-Y_DIR,Y_DIR)): m.sil(None,14,(0,q,zt-21),(0,0,-1),zt-21-zw+10,b,"join",h); d=f"BS_pim_yay_somunu{i+1}"; m.boru(d,22,14,(0,q,zw-10),(0,0,1),10,b); boya("celik",d)
    m.sil("BS_pim_ust_pim",12,(0,y(zt-34),-13),(0,0,1),26,s); boya("takim",g); boya("turuncu",h); boya("celik","BS_pim_ust_pim")
    m.kayma("J_BS_pim","BS_pim_kilavuz","BS_pim_kizak",(0,0,100),(0,0,1),b)
    boya("yesil",*yay_takimi(m,"BS_YayPim","BS",[b.oteki((0,q,Z_YB),(1,0,0),(0,0,-1)) for q in (-Y_DIR,Y_DIR)],YAY_PIM,Z_YB-zw,YAY_PIM["Lk"],4,"BS_pim_kilavuz","BS_pim_kizak","J_BS_pim",-1)); KP.kur(m,"BS_pim_kizak")
# ---------------------------------------------------------------- 6. kenar ısıtıcıları
def meme(m,ad,e,zm,u):
    """e: kenar çerçevesi (x kenar boyunca, yay merkezinden), zm: meme ağzı yüksekliği, u=+1 ağız yukarı bakar. Isıtıcı borusunun ekseni döner"""
    x0,x1=MEME_R; zb=zm-u*53
    m.profil(ad+"_meme",e.oteki((x0,0,zm),(0,1,0),(1,0,0)),[(p,q*u) for p,q in ((-8,-24),(8,-24),(8,-9),(3.5,0),(1.5,0),(1.5,-14),(-1.5,-14),(-1.5,0),(-3.5,0),(-8,-9))],x1-x0)     # 3 mm yarıklı uzun meme
    m.sil(None,14,(384,0,zm-u*23),(0,0,-u),12,e,"join",ad+"_meme"); m.sil(ad+"_boru",38,(300,0,zb),(1,0,0),118,e); m.sil(ad+"_fis",30,(418,0,zb),(1,0,0),26,e); m.boru(ad+"_kelepce",50,38.05,(331,0,zb),(1,0,0),24,e)
    boya("takim",ad+"_meme"); boya("celik",ad+"_boru"); boya("siyah",ad+"_fis"); boya("bronz",ad+"_kelepce"); return zb
def kizak(m,ad,s_blok,t_blok,zb0,zb1,direkler,taban,ust):
    """iki sabit direkte kayan blok; yay kovanı blokla gider, direk başlığı hep kovanın içinde kalır (yay en kısa boyunda çizildi). ust: evden yukarı kalan strok"""
    m.uzuv(ad+"_direk","BS",sabit=True); g=ad+"_taban"; m.kutu(g,taban[:2],taban[2:],(0,14),SF); zc=zb1+ust+22; sm=(taban[0]+taban[1])/2; civata(m,g,SF,[(sm,taban[2]+11),(sm,taban[3]-11)],14); boya("dokum",g)
    for i,(s,t) in enumerate(direkler): h=f"{ad}_direk{i+1}"; m.sil(h,20,(s,t,14),(0,0,1),zc+8-14,SF); m.sil(None,29,(s,t,zc),(0,0,1),8,SF,"join",h); boya("celik",h)
    m.uzuv(ad+"_kizak","BS"); g=ad+"_blok"; m.kutu(g,s_blok,t_blok,(zb0,zb1),SF)
    for i,(s,t) in enumerate(direkler): m.sil(None,36,(s,t,zb1-1),(0,0,1),40,SF,"join",g); m.delik(g,29.6,(s,t,zb1),(0,0,1),50,SF); m.delik(g,20.06,(s,t,zb0-1),(0,0,1),60,SF); m.boru(f"{ad}_yay{i+1}",28,21,(s,t,zb1+.05),(0,0,1),21,SF); boya("yesil",f"{ad}_yay{i+1}")
    boya("turuncu",g); return g
def sz(t): return SF.oteki((0,t,0),(1,0,0),(0,-1,0))                               # (s,Z) düzlemi, uzatma -t yönünde
def isitici1(m):
    d0=float(d_is1(0)); e=c_kol(T.T0,T.ACI_T[1]).oteki((-APEX,0,0)).don(YARI); zm=T.Z_TASLAK-T.T_GOVDE/2-IS_ARA+d0; z=float(K1.z(0)); q=SF.yerel(e.p((343,0,0)))
    g=kizak(m,"BS_is1",(-700,-640),(-126,-24),z-10,z+26,[(-668,-107),(-668,-43)],(-692,-644,-134,-16),-d0)
    m.profil(None,sz(-60),[(-725,z-12),(-719.5,z-12),(-719.5,z+14),(-704.5,z+14),(-704.5,z-12),(-699,z-12),(-699,z-6),(q[0]+14,z-6),(q[0]+14,z+22),(-690,z+22),(-690,z+25),(-725,z+25)],33.5,op="join",h=g)      # çatal + meme kolu
    m.sil("BS_is1_pim",12,(-725,-75,z),(1,0,0),26,SF); zb=meme(m,"BS_is1",e,zm,1); m.kutu(None,(332,354),(-12,12),(z+21,zb-22),e,"join",g); boya("celik","BS_is1_pim")
    m.kayma("J_BS_is1","BS_is1_direk","BS_is1_kizak",(-668,-75,z),(0,0,1),SF); K1.kur(m,"BS_is1_kizak")
def isitici2(m):
    d0=float(d_is2(0)); e=c_kol(T.T0,T.ACI_T[2]).oteki((-APEX,0,0)).don(-YARI); zm=T.Z_TASLAK+T.T_GOVDE/2+IS_ARA+d0; z=float(K2.z(0)); q=SF.yerel(e.p((343,0,0)))
    g=kizak(m,"BS_is2",(-440,-388),(-268,-166),z+16,z+56,[(-414,-185),(-414,-249)],(-438,-390,-276,-158),IS_STROK-d0)
    m.profil(None,sz(-166),[(-381,z-12),(-375.5,z-12),(-375.5,z+16),(-360.5,z+16),(-360.5,z-12),(-355,z-12),(-355,z+30),(-389,z+30),(-389,z+17),(-381,z+17)],24,op="join",h=g)
    m.sil("BS_is2_pim",12,(-381,-175,z),(1,0,0),26,SF); zb=meme(m,"BS_is2",e,zm,-1); a=np.array([-424,-172.]); v=q[:2]-a; n=float(np.hypot(*v))
    k=SF.oteki((*a,0),(*(v/n),0),(0,0,1)); m.kutu(None,(-4,n+8),(-13,13),(zb+22.5,zb+42),k,"join",g); m.kutu(None,(-4,13),(-13,13),(z+30,zb+24),k,"join",g); m.delik(g,29.6,(-414,-185,z+56),(0,0,1),50,SF); boya("celik","BS_is2_pim")      # kol + bloğa inen kök
    m.kayma("J_BS_is2","BS_is2_direk","BS_is2_kizak",(-414,-217,z),(0,0,1),SF); K2.kur(m,"BS_is2_kizak")
def kur(m):
    BOYA.clear(); m.grup("BS"); tahrik(m); sase(m); kafa(m); hazne(m); pim(m); isitici1(m); isitici2(m)
    for r,b in BOYA.items(): m.renk(r,*b)
# ---------------------------------------------------------------- 7. denetlenen değerler
def _d(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=round(float(nominal),3),tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
_YOK="kaynakta yok, bu modelde seçildi"; _S4="INST 96.1 Şekil 4'ten ölçeklendi (belge makine modeli yazmıyor)"
DV=[_d("BS-01","besleme kafasının çevrim başına dönüşü",360*T.BES_ORAN,.01,"°","H","4 vakum mili, bardak başına bir taslak (INST 96.1)","J_BS_kafa: θ=360 değeri; ara değerler 0,25·θ"),
 _d("BS-02","vakum milinin kafaya göre dönüş oranı (sabit orta kasnak / mil kasnağı)",3.0,.001,"oran","Ö",_S4+": 3,06; çizilen vantuz yönleri tam 3 verir","-J_BS_vak1 / J_BS_kafa"),
 _d("BS-03","alma konumu, yataydan",30.0,.05,"°","B","INST 96.1 ayar yönergesi: 30° alma konumu; makine modeli ve başlangıç doğrusu yazmaz, yataydan ölçme yorumdur (V)","BS_yigin yığın ekseninin yatayla açısı; θ=280'de BS_vak:3 vantuz ekseni aynı doğrultuda"),
 _d("BS-04","döner vakum plakası deliği",58.67,.02,"mm","B","SB 207.2 (2,31 in; belgede 3,3 mm derinlik, modelde boydan boya)","BS_vakum_plaka iç silindir çapı"),
 _d("BS-05","vakum plakası dış çapı",124,.05,"mm","Ö","SB 207.2 fotoğrafı, 2,31 in deliğe göre ölçek","BS_vakum_plaka dış silindir çapı"),
 _d("BS-06","mil dairesi / orta kasnak yarıçap oranı",RV/R_ORTA,.005,"oran","Ö",_S4+": 1,91","J_BS_vak1 ekseninin J_BS_kafa eksenine uzaklığı / BS_orta_kasnak yarıçapı"),
 _d("BS-07","vantuz dudağı uzaklığı / mil dairesi yarıçapı",LV/RV,.005,"oran","Ö",_S4+": 0,53","BS_vak_vantuz ucunun J_BS_vak1 eksenine uzaklığı / mil dairesi yarıçapı"),
 _d("BS-08","vakum milleri dairesi yarıçapı",RV,.01,"mm","V",_YOK+"; 145'in altında taslak kafa miline çarpar","J_BS_vak1 ekseni - J_BS_kafa ekseni uzaklığı"),
 _d("BS-09","vantuz sırasının transfer ekseninden uzaklığı",RC,.01,"mm","V",_YOK,"J_BS_kafa ekseni - transfer ekseni yatay uzaklığı"),
 _d("BS-10","bırakmada (θ=40) vantuz dudağı yüksekliği",T.Z_TASLAK+T.T_GOVDE/2,.02,"mm","H","taslak üst yüzü: Z_TASLAK + karton/2","θ=40: BS_vak_vantuz en küçük Z"),
 _d("BS-11","almada (θ=280) dudak ile ön taslak aralığı",H_BOS,.02,"mm","V",_YOK+"; körük esnemesi kapatır","θ=280: BS_vak_vantuz (BS_vak:3) - BS_yigin uzaklığı"),
 _d("BS-12","açma pimi üst konumu",PIM_UST,.01,"mm","V","tasarim.py: TUTUCU_Z + kalkış","θ=40: BS_pim_pabuc en büyük Z"),
 _d("BS-13","pim aşağıdayken kapalı tutucunun makarası ile pabuç arası",T.TUTUCU_Z-PIM_ALT,.01,"mm","B","SB 195.1 (0,020 in); belge makine modeli yazmıyor","θ=150: TT_makara - BS_pim_pabuc düşey aralığı; pabuç üst yüzü Z=175,492"),
 _d("BS-14","ısıtıcı stroku",IS_STROK,.01,"mm","V",_YOK,"J_BS_is1: θ=100 değeri - θ=280 değeri; J_BS_is2 aynı, ters işaretli"),
 _d("BS-15","çalışırken meme ağzı ile karton aralığı",IS_ARA,.01,"mm","V",_YOK,"θ=100: BS_is1_meme - IS_taslak1 ve BS_is2_meme - IS_taslak2 uzaklığı"),
 _d("BS-16","ana mil / dikey mil çevrim oranı",1,.001,"oran","V",_YOK,"-J_BS_dikey / J_ana"),
 _d("BS-17","dikey mil / ara mil çevrim oranı (konik)",2,.001,"oran","V",_YOK,"-J_BS_dikey / J_BS_ara"),
 _d("BS-18","ara mil / kafa çevrim oranı (dişli kayış)",R_KB/R_KK,.001,"oran","V",_YOK,"J_BS_ara / J_BS_kafa; kasnak yarıçapları BS_kafa_kasnak, BS_ara_kasnak")]
for _i,(_k,_n) in enumerate(((KP,"açma pimi"),(K1,"ısıtıcı 1"),(K2,"ısıtıcı 2"))):
    DV+=[_d(f"BS-{19+3*_i}",f"{_n} kamı en büyük basınç açısı (sınır 45)",_k.basinc,.1,"°","H","kam yasasından hesap",f"{_k.ad}_kam profil normali ile J_{_k.ad}_kol makara hızı arasındaki açı"),
     _d(f"BS-{20+3*_i}",f"{_n} kamı merkez eğrisinin en küçük dışbükey yarıçapı (makara {R_MAK})",_k.egri,.2,"mm","H","kam yasasından hesap",f"{_k.ad}_kam profilinin 12,7 mm dış ofseti"),
     _d(f"BS-{21+3*_i}",f"{_n} kamının makara kalkışı",_k.kalkis,.02,"mm","H","kızak stroku / kol oranı",f"{_k.ad}_kam en büyük - en küçük profil yarıçapı")]
if __name__=="__main__":
    print("RO_V,ET_V",RO_V,ET_V,"ZK",ZK,"ZJ",ZJ,"S_PB,T_PB",S_PB,T_PB)
    for k in (KP,K1,K2): print(k.ad,"psi0",round(k.psi0,3),"basınç",round(k.basinc,2),"eğrilik",round(k.egri,2),"kalkış",round(k.kalkis,3),"L",round(k.L,2),"oran",round(k.oran,3),"profil R",np.hypot(*np.array(k.Pr).T).min().round(2),np.hypot(*np.array(k.Pr).T).max().round(2))
