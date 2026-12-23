"""Transfer tareti (TT_): göbek, üst plaka, beş tutucu modülü ve makarayı açık tutan sabit ray.
Çerçeve c_kol: x taret ekseninden dışa, z yukarı. Ölçü sınıfları satır sonunda (B/Ö/H/V)."""
from iskelet import *
G5=360/5
RM,ZM,HK=T.TUTUCU_R,T.TUTUCU_Z,T.TUTUCU_KALKIS          # makara yarıçapı 146, kapalı alt noktası 176, kalkış 12 (sözleşme)
DR=25.4                                                 # makara çapı, V (sözleşme ≈25,4)
XP,ZP=184.0,196.0                                       # çene mili ekseni, V: burun yolu sarılı kovanın altından geçecek biçimde seçildi
MOD,ZD=1.5,20; RP=MOD*ZD/2                              # pinyon m1,5 z20, V; kremayer-pinyon ilkesi US3364825 (B)
FI=math.degrees(HK/RP)                                  # çene açılma açısı 45,84°, H
X_YAY,Y_YAY=93.0,61.6/2                                 # yay ekseni; aralık 61,6 Ö SB 217.2, yarıçap V
D_YAY,D_TEL,L_YAY=15.875,2.286,69.9                     # B, B, Ö (SB 217.2)
W_CENE=85.5                                             # çene genişliği, Ö SB 217.2
ZL=T.Z_TASLAK-T.T_GOVDE/2; ZU=T.Z_TASLAK+T.T_GOVDE/2    # taslak alt/üst yüzü 221,29 / 221,71
Z1,Z2=202.0,215.0                                       # üst plaka alt/üst yüzü, V (R205 Ö S1)
X_UC=218.0; X_TASLAK=T.L_TM-T.R_ETEK                    # çene ucu V; taslak iç kenarı 206,2 H
XK=70.0; SIFIR_BOSLUK=0.05                              # göbek yüzü (kızak yolu) ve kızak boşluğu, V
K_EV=[(i-3)%5 for i in range(5)]
RAY0,RAY1=T.ACI_T[3]+T.PIM_YAY+.6,T.ACI_T[3]+2*G5-T.PIM_YAY-.6   # 49,7°..166,5° (sözleşme)
KAIDE_ACIKLIK=[]; IZIN=[]
def faz_yasa_iki(m,on,ad,N,k_ev,z0=-1500,e=.55,r1=100.0,yay=300.0):
    """iskelet.faz_yasa ile aynı işi yapar (değer = FAZ_GENLIK·(yasa(θ+360k)-yasa(360k))), iki kademede.
    Neden: çözücü kam çevresini 1° aralıkla örnekleyip kübik ara değer alıyor; Faz5 milinde 1° = 5° θ olduğundan 22°'lik geçişte 0,044 mm hata kalıyordu.
    1. kademe: Faz<N> kamı, geçişin iki yanına e kadar taşan doğrusal rampa (doğru parçada ara değer kesin, köşeler yasanın durağına düşer).
    2. kademe: rampanın döndürdüğü disk, değiştirilmiş sinüs geçişini yay/(1+2e) = 143°'ye yayan kam."""
    y=T.Y[ad]; m._fz+=1; c=Cerceve((0,0,z0-6*m._fz),(1,0,0)); G=FAZ_GENLIK; D=[]                         # D: (θ, q) rampa köşeleri
    for (p,u),(r,v) in zip(y.g[:-1],y.g[1:]):
        if u!=v: assert {u,v}=={0,1}; D+=[(p-e*(r-p),u),(r+e*(r-p),v)]
    assert all(D[i][0]<D[i+1][0] for i in range(len(D)-1)) and D[-1][0]<D[0][0]+y.p; g=D+[(D[0][0]+y.p,D[0][1])]; th=[]; q=[]
    for (p,u),(r,v) in zip(g[:-1],g[1:]):                                    # köşelere doğru sıklaşan düğümler
        o=[0]; d=.3
        while o[-1]+d<(r-p)/2: o.append(o[-1]+d); d=min(d*1.6,2.0 if u!=v else 12.0)
        t=np.array(o+[(r-p)-x for x in o[:0:-1]]); th+=list(p+t); q+=list(u+(v-u)*t/(r-p))
    th,q=np.array(th),np.array(q); r=r1+G*q; a=np.radians(-th/N); m.ac(f"Faz{N}"); es=f"{on}_rampa_{ad}"; m.eskiz(es,c); m.komut("sketch.spline.fit_point",points=[fl(w) for w in np.stack([r*np.cos(a),r*np.sin(a)],1)],periodic=True); m.komut("sketch.finish"); J=[]
    Q=lambda t: float(np.interp((t-g[0][0])%y.p+g[0][0],[w for w,_ in g],[w for _,w in g])); yasa=lambda q: float(T.ms(q*(1+2*e)-e)[0])
    w=np.arange(0,360,3.); rr=np.array([70+G*(yasa(x/yay) if x<=yay else 1-float(T.ms((x-yay)/(360-yay))[0])) for x in w])
    for i,k in enumerate(k_ev):
        al=math.radians(-360/N*k); u=(math.cos(al),math.sin(al),0); q0=Q(360.*k); r0=r1+G*q0; n=f"{on}_rampa_{ad}_{i}"; o=(r0*u[0],r0*u[1],0)
        m.uzuv(n,"Kinematik"); m.kayma("J_"+n,"Sase",n,o,u,c); m.kam_bag(f"J_faz{N}","J_"+n,es,o,0,n,u,c)
        k2=Cerceve((r1+300*(i+1),0,c.o[2]),(1,0,0)); d=f"{on}_disk_{ad}_{i}"; m.uzuv(d,"Kinematik"); m.donme("J_"+d,"Sase",d,(0,0,0),(0,0,1),k2); m.bagla("J_"+n,"J_"+d,yay/G)
        aa=np.radians(-w+yay*q0); m.eskiz(d+"_kam",k2); m.komut("sketch.spline.fit_point",points=[fl(z) for z in np.stack([rr*np.cos(aa),rr*np.sin(aa)],1)],periodic=True); m.komut("sketch.finish")
        x0=70+G*yasa(q0); s=f"{on}_yasa_{ad}_{i}"; m.uzuv(s,"Kinematik"); m.kayma("J_"+s,"Sase",s,(x0,0,0),(1,0,0),k2); m.kam_bag("J_"+d,"J_"+s,d+"_kam",(x0,0,0),0,s,(1,0,0),k2); J.append("J_"+s)
    return J
def inv(a): return math.tan(a)-a
def pinyon(acilar,bosluk=.10):
    """dış dişli dilimi (yerel x-z düzlemi, eksen XP,ZP): evolvent yanaklı dişler + göbek yayı"""
    al=math.radians(20); rb=RP*math.cos(al); rf=RP-1.25*MOD; ra=RP+MOD; yp=(math.pi*MOD/2-bosluk)/2/RP+inv(al); P=[]
    psi=lambda r: yp-(inv(math.acos(rb/r)) if r>rb else 0)
    R=[rf,rb+1e-6,rb+.35,rb+1.0,RP+.35,RP+1.0,ra]
    for a in acilar:
        a=math.radians(a); P+=[(r,a-psi(r)) for r in R]+[(r,a+psi(r)) for r in R[::-1]]
    a1=P[-1][1]; a0=P[0][1]+2*math.pi; P+=[(8.8,a1+(a0-a1)*u) for u in np.linspace(0.02,.98,12)]
    return [(XP+r*math.cos(a),ZP+r*math.sin(a)) for r,a in P]
def kremayer(bosluk=0.0):
    """kremayer diş çizgisi (alttan yukarı); kapalı konumda Z=ZP'de diş boşluğu, dişler tarete doğru"""
    p=math.pi*MOD; x0=XP+RP; t=math.tan(math.radians(20)); L=[]
    for j in range(-4,1):
        zc=ZP+(j+.5)*p; h=p/4-bosluk/2; xi,xt=x0+1.25*MOD,x0-MOD; L+=[(xi,zc-h-1.25*MOD*t),(xt,zc-h+MOD*t),(xt,zc+h-MOD*t),(xi,zc+h+1.25*MOD*t)]
    return L
def yay_profil(R,d,z0,L,n):
    """yay gövdesi: sarımları dişli profille gösterilen ince boru (girişim hesabı hızlı kalsın diye gerçek helis değil). R dış yarıçap, d tel"""
    h=L/n; P=[(R-d,z0+L),(R-d,z0)]
    for i in range(n): P+=[(R-.45*d,z0+i*h),(R,z0+(i+.3)*h),(R,z0+(i+.7)*h)] if i==0 else [(R-.75*d,z0+i*h),(R,z0+(i+.3)*h),(R,z0+(i+.7)*h)]
    return P+[(R-.45*d,z0+L)]
def kol(i): return c_kol(T.T0,T.ACI_T[i])
def xz(c,y): return Cerceve(c.p((0,y,0)),c.v((1,0,0)),c.v((0,-1,0)))        # eskiz x=yerel x, eskiz y=yerel z, uzatma -y yönünde
def levha(m,ad,c,nok,y0,y1,op="new",h=None,delikler=()): return m.profil(ad,xz(c,max(y0,y1)),nok,abs(y1-y0),op=op,h=h,delikler=delikler)
def tarete_bagli(m):
    m.ac("TransferTareti"); c0=c_taret("T").don(T.ACI_T[0]); besgen=lambda a: [(a/T.cosd(36)*T.cosd(36+72*k),a/T.cosd(36)*T.sind(36+72*k)) for k in range(5)]
    g="TT_gobek"; m.profil(g,c0.oteki((0,0,108)),besgen(XK),Z1-108); m.delik(g,74,(0,0,107),(0,0,1),83,c0)
    p="TT_ust_plaka"; m.sil(p,2*T.R_TRANSFER,(0,0,Z1),(0,0,1),Z2-Z1,c0)
    for i in range(5):
        c=kol(i)
        for s in (-1,1):                                                      # kızak yolu lamaları (T kanal)
            levha(m,None,c,[(XK-1,108),(83.5,108),(83.5,184),(XK-1,184)],s*10.05,s*25,"join",g); m.kutu(None,(XK+.0,77.05),(s*9,s*17.05),(107,185),c,"cut",g)
            m.sil(None,24,(X_YAY,s*Y_YAY,Z2-1),(0,0,1),220.8-Z2+1,c,"join",p)
        for s in (-1,1): m.delik(p,17,(X_YAY,s*Y_YAY,Z1-1),(0,0,1),218.3-Z1+1,c)
        m.profil(None,c.oteki((0,0,Z1-1)),[(102.5,-13.5),(156,-13.5),(156,-44),(212,-44),(212,44),(156,44),(156,13.5),(102.5,13.5)],Z2-Z1+2,op="cut",h=p)
    c=kol(0); t36=T.cosd(36); h=lambda x: min(92.4,x*T.sind(36)/t36-.4); A="TT_adaptor"                 # 184,8 x 10,3 Ö SB 217.2
    m.profil(A,c.oteki((0,0,Z1-10.3)),[(72,-h(72)),(127.8,-h(127.8)),(134,-92.4),(134,-12),(102.5,-12),(102.5,12),(134,12),(134,92.4),(127.8,h(127.8)),(72,h(72))],10.3,delikler=[(X_YAY,Y_YAY,19.5),(X_YAY,-Y_YAY,19.5)])
    B=[A]
    for s,n in ((-1,"a"),(1,"b")):
        m.delik(A,24.2,(X_YAY,s*Y_YAY,Z1-2.3),(0,0,1),3,c); m.delik(A,14,(126,s*80,Z1-10.4),(0,0,1),6,c)
        k="TT_yay_kovani_"+n; m.donel(k,c.oteki((X_YAY,s*Y_YAY,0)),[(8.3,Z1-37.6),(9.7,Z1-37.6),(9.7,Z1-2.25),(12,Z1-2.25),(12,Z1),(8.3,Z1)]); m.sil("TT_adaptor_civata_"+n,13,(126,s*80,Z1-10),(0,0,1),5.5,c); B+=[k,"TT_adaptor_civata_"+n]
    m.sil("TT_adaptor_civata_c",13,(85,0,Z1-10.3-5.5),(0,0,1),5.5,c); B+=["TT_adaptor_civata_c"]
    # tutucu gövdesi: iki yanak (çene mili yatağı) + alttaki sabit çene (taslağı alttan taşıyan eşik)
    M="TT_tutucu_govdesi"; Y=[(142,Z2),(142,220.8),(203,220.8),(204.5,ZL),(X_UC+.3,ZL),(X_UC+.3,214.8),(206,211.5),(197,203),(195,185),(173,185),(166,200),(157.5,Z2)]
    levha(m,M,c,Y,14.5,31.5,delikler=[(XP,ZP,16)]); m.kutu(None,(205.8,X_UC),(-20,20),(215,ZL-.05),c,"join",M); levha(m,None,c,Y,-31.5,-14.5,"join",M,delikler=[(XP,ZP,16)]); B+=[M]
    for s,n in ((-1,"a"),(1,"b")):
        m.boru("TT_burc_"+n,16,12.05,(XP,min(s*14.5,s*31.5),ZP),(0,1,0),17,c); m.sil("TT_govde_civata_"+n,14,(150,s*23,220.8),(0,0,1),6,c); B+=["TT_burc_"+n,"TT_govde_civata_"+n]
    m.renk("mavi",g,A); m.renk("alu",p); m.renk("dokum",M); m.renk("bronz","TT_burc_a","TT_burc_b"); m.renk("celik","TT_yay_kovani_a","TT_yay_kovani_b"); m.renk("siyah",*[b for b in B if "civata" in b])
    m.daire_desen(B,c_taret("T"),5)
    m.profil("TT_baski_plakasi",c0.oteki((0,0,Z2)),besgen(60),6); m.sil("TT_kapak",96,(0,0,Z2+6),(0,0,1),4,c0); m.profil("TT_merkez_somun",c0.oteki((0,0,Z2+10)),[(20*T.cosd(60*k),20*T.sind(60*k)) for k in range(6)],14)
    m.sil("TT_baski_civata",11,(54,0,Z2+6),(0,0,1),6,c0.don(36)); m.renk("celik","TT_baski_plakasi","TT_kapak"); m.renk("siyah","TT_merkez_somun","TT_baski_civata"); m.daire_desen(["TT_baski_civata"],c_taret("T"),5)
def surgu(m):
    """makaralı sürgü: iki yay aşağı iter (çene kapanır), makara yukarı kalkınca kremayer çeneyi açar. Kapalı konumda çizilir."""
    c=kol(0); m.uzuv("TT_surgu","TT"); S="TT_surgu_govde"; b=SIFIR_BOSLUK
    levha(m,S,c,[(77,112),(112,112),(112,178.5),(133,178.5),(133,212),(104,212),(104,170),(77,170)],-10,10)
    m.kutu(None,(XK+b,77),(-17,17),(112,170),c,"join",S); m.kutu(None,(84.5,101.5),(-W_CENE/2,W_CENE/2),(112,128),c,"join",S)
    K=kremayer(); levha(m,None,c,[(120,205)]+[(K[-1][0],205)]+K[::-1]+[(K[0][0],K[0][1]-.4),(205,K[0][1]-.4),(205,212),(120,212)],-7.5,7.5,"join",S)
    Yb=[]
    for s,n in ((-1,"a"),(1,"b")):                                                 # V yuva + bilya uçlu dikme (SB 217.2 düzeni)
        q=c.oteki((X_YAY,s*Y_YAY,0)); m.donel(None,q,[(0,114.5),(8,122.5),(8,129),(0,129)],"cut",S)
        R=5.5; zc=114.5+R*math.sqrt(2)+.01; d="TT_yay_dikmesi_"+n
        m.donel(d,q,[(0,zc-R)]+[(R*T.sind(a),zc-R*T.cosd(a)) for a in range(15,150,15)]+[(3.6,zc+4.6),(3.6,133.5),(10,133.5),(10,136),(5.2,136),(5.2,146),(3.5,149),(0,149)])
        y="TT_yay_"+n; m.donel(y,q,yay_profil(D_YAY/2,D_TEL,136.02,L_YAY,11)); Yb+=[y]
    m.sil("TT_makara",DR,(RM-7.5,0,ZM+DR/2),(1,0,0),15,c); m.delik("TT_makara",11.112,(RM-8,0,ZM+DR/2),(1,0,0),16,c)
    k="TT_makara_saplama"; m.sil(k,11.112,(133,0,ZM+DR/2),(1,0,0),21,c); m.sil(None,17,(133,0,ZM+DR/2),(1,0,0),5,c,"join",k); m.sil(None,17,(RM+7.55,0,ZM+DR/2),(1,0,0),2.2,c,"join",k)
    m.renk("turuncu",S); m.renk("takim","TT_makara"); m.renk("celik",k,"TT_yay_dikmesi_a","TT_yay_dikmesi_b"); m.renk("beyaz",*Yb)
def cene(m):
    """üst çene: mil + pinyon dilimi + iki yan kol + burun. Kapalı konumda çizilir."""
    c=kol(0); m.uzuv("TT_cene","TT"); C="TT_cene_govde"; w=W_CENE/2
    yan=[(174,193),(177.5,187.5),(184,186),(190.5,187.5),(195,195),(200,207),(201,ZU),(X_UC,ZU),(X_UC,225.6),(213,230.3),(212,231),(193,231),(185,222),(175.5,201)]
    levha(m,C,c,yan,-w,w,delikler=[(XP,ZP,12)]); levha(m,None,c,[(165,180),(202,180),(202,222.5),(196.5,227),(196.5,236),(165,236)],-33,33,"cut",C)   # orta bölümde yalnız burun kalır
    m.sil("TT_cene_mili",12,(XP,-w,ZP),(0,1,0),2*w,c); D="TT_pinyon"; levha(m,D,c,pinyon([-72,-54,-36,-18,0,18]),-7,7,delikler=[(XP,ZP,12)])
    for s in (-1,1): m.boru(f"TT_ara_burc_{'ab'[s>0]}",17,12,(XP,min(s*7,s*14.4),ZP),(0,1,0),7.4,c)
    m.renk("sari",C); m.renk("celik","TT_cene_mili","TT_ara_burc_a","TT_ara_burc_b"); m.renk("kam",D)
def ray(m):
    """sarma pimi ile besleme pimi arasında makarayı 188'de tutan sabit yay ray (donel kısmi açıyı saat yönünde süpürür: RAY1'den RAY0'a)"""
    c=c_taret("T").don(RAY1); m.uzuv("TT_ray","TT",sabit=True); R="TT_ray_govde"; zt=ZM+HK; m.donel(R,c,[(RM-7,zt-14),(RM+7,zt-14),(RM+7,zt),(RM-7,zt)],aci=RAY1-RAY0)
    for a,s in ((RAY0,1),(RAY1,-1)):                       # giriş pahları 3 x 0,5
        q=c_taret("T").don(a).oteki((RM,0,zt)); m.profil(None,Cerceve(q.p((-9*s,0,0)),q.v((0,s,0)),q.v((s,0,0))),[(-1,-.667),(3,0),(3,1),(-1,1)],18,op="cut",h=R)
    D=[]
    for j,a in enumerate((70,108,146)):
        k=c_taret("T").don(T.ACI_T[3]-36.118+a).oteki((RM,0,0)); d=f"TT_ray_ayagi{j+1}"; m.donel(d,k,[(0,0),(26,0),(26,10),(14,12),(14,150),(9,160),(9,zt-14),(0,zt-14)]); D.append(d)
        for s in (-1,1): b=f"TT_ray_civata{j+1}{'ab'[s>0]}"; m.sil(b,8,(0,s*20,10.0),(0,0,1),5,k); D.append(b)
    m.renk("kam",R); m.renk("dokum",*D[::3]); m.renk("siyah",*[b for b in D if "civata" in b])
def kur(m):
    m.grup("TT"); tarete_bagli(m); surgu(m); cene(m); o=c_taret("T").o
    for ad in ("TT_surgu","TT_cene"): m.kopya(ad,5,o,(0,0,1),G5)
    y=T.Y["tutucu"]; acik=[float(y(360.*k)) for k in K_EV]
    for i,a in enumerate(acik):                            # ev konumunda açık duran tutucular (besleme ve boş istasyon)
        if a>0:
            c=kol(i); m.komut("occurrence.move",occurrence=f"TT_surgu:{i+1}",translate=[0,0,HK*a]); m.komut("occurrence.move",occurrence=f"TT_cene:{i+1}",axis=fl(c.v((0,-1,0))),origin=fl(c.p((XP,0,ZP))),angle=math.radians(FI*a))
    ray(m); J=faz_yasa_iki(m,"TT","tutucu",5,K_EV)
    for i in range(5):
        c=kol(i); s=f"J_TT_surgu_{i}"; m.kayma(s,"TransferTareti",f"TT_surgu:{i+1}",(XK,0,150),(0,0,1),c,x=(1,0,0)); m.bagla(J[i],s,HK/FAZ_GENLIK)
        k=f"J_TT_cene_{i}"; m.donme(k,"TransferTareti",f"TT_cene:{i+1}",(XP,0,ZP),(0,-1,0),c,x=(1,0,0)); m.bagla(s,k,FI/HK)
def _d(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=round(float(nominal),3),tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
_SZ="sözleşme (KILAVUZ/tasarim.py), kaynakta yok"
DV=[_d("TT_KALKIS","tutucu sürgüsü (makara) kalkışı",HK,.01,"mm","V",_SZ,"J_TT_surgu_3: θ=60 değeri - θ=0 değeri"),
 _d("TT_CENE_ACI","üst çenenin açılma açısı",FI,.01,"°","H","12 mm / pinyon bölüm yarıçapı 15 mm","J_TT_cene_3: θ=60 değeri - θ=0 değeri"),
 _d("TT_MAKARA_ALT","kapalı tutucuda makara alt noktası Z",ZM,.01,"mm","V",_SZ,"θ=0, TT_makara (TT_surgu:4) en küçük Z"),
 _d("TT_MAKARA_CAP","tutucu makarası çapı",DR,.02,"mm","V","1 in seçildi","TT_makara silindir çapı"),
 _d("TT_YAY_CAP","tutucu yayı dış çapı",D_YAY,.02,"mm","B","SB 217.2 / 227.1: SP-10018, 5/8 in","TT_yay_a dış çapı"),
 _d("TT_YAY_BOY","yayın kapalı konumda takılı boyu",L_YAY,.1,"mm","Ö","SB 217.2 çizimi, 5/8 in yaya göre ölçek","θ=0, TT_yay_a (TT_surgu:4) Z boyu; gövde rijittir, açılırken kapağın içindeki 12 mm boşluğa girer"),
 _d("TT_YAY_ARALIK","iki yay arası",2*Y_YAY,.05,"mm","Ö","SB 217.2 çizimi","TT_yay_a ile TT_yay_b eksen uzaklığı"),
 _d("TT_CENE_EN","üst çene genişliği",W_CENE,.05,"mm","Ö","SB 217.2 çizimi","TT_cene_govde teğetsel genişliği"),
 _d("TT_ADAPTOR_EN","adaptör plakası uzunluğu",184.8,.05,"mm","Ö","SB 217.2 çizimi","TT_adaptor teğetsel genişliği"),
 _d("TT_ADAPTOR_KAL","adaptör plakası kalınlığı",10.3,.02,"mm","Ö","SB 217.2 çizimi","TT_adaptor Z boyu"),
 _d("TT_KOVAN_BOY","yay kovanı boyu",37.6,.05,"mm","Ö","SB 217.2 çizimi","TT_yay_kovani_a Z boyu"),
 _d("TT_PLAKA_R","üst plaka yarıçapı",T.R_TRANSFER,.02,"mm","Ö","S1 plan","TT_ust_plaka dış yarıçapı"),
 _d("TT_ESIK","alt sabit çenenin üst yüzü Z",ZL,.01,"mm","H","taslak orta düzlemi 221,5 - karton/2","TT_tutucu_govdesi en büyük Z"),
 _d("TT_CENE_ARALIK","kapalı çenede eşik ile burun arası",T.T_GOVDE,.01,"mm","H","tek kat gövde kartonuna eşit","θ=0, TT_cene_govde (TT_cene:4) burun alt yüzü - TT_tutucu_govdesi (4) üst yüzü"),
 _d("TT_BURUN_UST","kapalı burnun üst noktası Z (sınır 232)",231.0,.01,"mm","V","sınır mandren alt kenarından (236,3)","θ=0, TT_cene_govde (TT_cene:4) en büyük Z"),
 _d("TT_ACIK_X","açık çenenin taret eksenine göre en dış noktası (sınır 203)",XP+(X_UC-XP)*T.cosd(FI)-(ZU-ZP)*T.sind(FI),.02,"mm","H","çene geometrisi","θ=60, TT_cene_govde (TT_cene:4) en büyük yerel x"),
 _d("TT_RAY_Z","sabit tutucu rayının üst yüzü Z",ZM+HK,.01,"mm","V",_SZ,"TT_ray_govde en büyük Z"),
 _d("TT_RAY_ACI","rayın sardığı açı",RAY1-RAY0,.02,"°","V",_SZ,"TT_ray_govde uç yüzleri arası açı"),
 _d("TT_MODUL","kremayer ve pinyon modülü",MOD,.001,"mm","V","ilke US3364825 (kremayerle dönen parmak mili); ölçü yok","TT_pinyon: diş üstü yarıçapı 16,5 = RP+m")]
BILGI=("Transfer tareti kartonu beş tutucuyla taşır; her endekste 72° döner. Tutucuda alt çene sabittir. Üst çene teğet bir mil üstünde döner: iki yay sürgüyü aşağı iter ve çeneyi kapatır, "
 "makara alttan 12 mm kaldırılınca sürgünün kremayeri pinyonu 45,8° döndürür ve çene kovanın altından geriye çekilir. Yay, kovan, dikme ve adaptör plakası SB 217.2'den; kremayer-pinyon ilkesi US3364825'ten alındı, "
 "PMC-1002'de bu dişli çifti belgeli değildir. Sarma ve besleme istasyonlarında makarayı o modüllerin pimleri kaldırır; aradaki 117°'lik sabit ray tutucuyu açık tutar.")
