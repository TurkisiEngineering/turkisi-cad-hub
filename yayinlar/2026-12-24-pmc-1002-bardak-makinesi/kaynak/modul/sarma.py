"""Sarma istasyonu: katlama kanatları, alt pabuç kızağı, çapraz kam mili ve tutucu açma pimi.
İstasyon çerçevesi C0: +x mandren boyunca dışa (taret ekseni x=0), +y ana mil tarafı, +z yukarı. B kanadı +y'de ana milden,
A kanadı -y'de çapraz milden sürülür. Çapraz mil, ana mil doğrusunun y=0 düşey düzlemine göre ayna görüntüsüdür."""
from iskelet import *
C0=c_kol(T.M0,T.ACI_M[2],0)
def yl(v): return C0.R.T@np.asarray(v,float)
MO=C0.yerel(C_MIL.o); MU=yl(C_MIL.z); MT=yl(C_MIL.x)                      # ana mil: s=0 noktası, û, t̂ (yerel)
AYNA=np.array([1.,-1.,1.])
def yan(q,s1,s2=None):
    """q=+1 ana mil (B), q=-1 çapraz mil (A). Düzlem x=t̂ (sarma eksenine doğru), y=yukarı, orijin mil ekseninde. s1..s2 dilimi: (çerçeve, kalınlık), +z uzatma"""
    s=s1 if q>0 or s2 is None else s2; o=MO+MU*s; x=MT.copy()
    if q<0: o=o*AYNA; x=x*AYNA
    f=C0.oteki(o,x,np.cross(x,(0,0,1.))); return f if s2 is None else (f,s2-s1)
# ---------------------------------------------------------------- ölçüler
XC=292.0                     # V  kızak ekseni x. Çubuk hattı kızak ekseninden 45 mm içeride (Ö INST 98.1: 45)
MENTESE=83.5                 # Ö  menteşe ekseni mandren ekseninin altında
KP=79.5                      # Ö  kanat kolu
BK=41.6                      # Ö  kapalı kol açısı (yataydan)
BA_UST=-40.6                 # Ö  kızak yukarıdayken çubuk en alttaki kol açısı
UP=-45.25                    # V  çubuk piminin menteşe ekseni boyunca yeri (XC'den)
L_CUB=337.0                  # Ö  341 ölçeklenen; menteşe eğimi pimi 4,8 mm indirdiği için rot başından 4 mm kısaltıldı
TP,ZP=21.8,-157.2            # H/Ö külbütör ekseni: kam düzleminde sarma eksenine 258 (Ö 259); kaide üstünden 157,2 aşağıda
RA,FA,FD=202.0,101.0,39.0    # Ö  çubuk kolu, makara kolu, aradaki açı
RMK=25.4                     # Ö  takipçi Ø50,8 (çizimde ≈51, 2 in)
SK=-220.5                    # V  kanat kamı orta düzlemi (aralık -238..-203)
KURS=18.0                    # V  pabuç kursu: dinlenmede pabuç üstü taslaktan ≥3 mm aşağıda
BOS=0.05                     # V  kapalı kanat - karton boşluğu
KAL=6.0                      # Ö  kanat et kalınlığı (çizimde ≈7)
U0,U1=-70.5,47.5             # Ö  kanat genişliği 118, menteşe ekseni boyunca
SP,RSP=-291.0,19.05          # V  pabuç kamı orta düzlemi (aralık -312..-274), 1½ in takipçi
SG=-396.0                    # V  tutucu pimi kamı orta düzlemi (aralık -417..-383)
KR=math.radians(T.KONI); EK=np.array([math.cos(KR),0,math.sin(KR)]); NK=np.array([-math.sin(KR),0,math.cos(KR)]); EY=np.array([0,1.,0])
ZH=T.Z_MANDREN-MENTESE; NM=MENTESE*math.cos(KR); UM=MENTESE*math.sin(KR)       # menteşe yüksekliği; mandren ekseninin menteşe takımındaki yeri
S_TEPE=float(MO[1]/-MU[1]); S_TEPE=-abs(S_TEPE)                                # iki milin kesişme noktası (konik tepe), ana mil s
ALFA=math.degrees(math.asin(abs(MU[1])))                                       # mil ile sarma ekseni arası; konik yarı açısı
# ---------------------------------------------------------------- kinematik
r3=lambda a:np.radians(np.asarray(a,float))
def kanat_pimi(b,h): b,h=np.atleast_1d(b),np.atleast_1d(h); return np.array([XC,0,ZH])+np.outer(h,(0,0,1))+UP*EK+KP*(np.outer(np.cos(r3(b)),EY)+np.outer(np.sin(r3(b)),NK))
P_KUL=MO+MU*SK+MT*TP; P_KUL[2]=ZP
def kul_acisi(w):
    """çubuk boyu koşulundan külbütör açısı: |w-(P+RA(cosφ t̂+sinφ ẑ))|=L (uzaysal, kapalı çözüm)"""
    d=w-P_KUL; a,b=d@MT,d[:,2]; return np.degrees(np.arctan2(b,a)-np.arccos(((d**2).sum(1)+RA**2-L_CUB**2)/(2*RA*np.hypot(a,b))))
def kul_ucu(f): f=np.atleast_1d(f); return P_KUL+RA*(np.outer(np.cos(r3(f)),MT)+np.outer(np.sin(r3(f)),(0,0,1.)))
def _ac():
    from scipy.optimize import brentq
    f0=kul_acisi(kanat_pimi(BA_UST,0.))[0]; return brentq(lambda b:kul_acisi(kanat_pimi(b,-KURS))[0]-f0,-60,20)
BA=_ac()                                                                       # H çevrimdeki açık (dinlenme) kol açısı
h_pabuc=lambda th:-KURS*(1-T.Y["sarma_pabuc"](th))
b_kanat=lambda q,th:BA+(BK-BA)*T.Y["sarma_B" if q>0 else "sarma_A"](th)
f_kanat=lambda q,th:kul_acisi(kanat_pimi(b_kanat(q,np.asarray(th,float)),h_pabuc(np.asarray(th,float))))
def uc2(f,r,ek=0,p=(TP,ZP-T.Z_MIL)): a=r3(np.asarray(f,float)+ek); return np.stack([p[0]+r*np.cos(a),p[1]+r*np.sin(a)],-1)
def rampa(alt,ust,k=1e-5):
    """SolidCraft joint.cam salınan takipçide kusursuz dairesel durağı çözemiyor. Duraklara k °/° eğim verilir (en çok ±0,0015° külbütör, θ=0'da 0).
    alt, ust: alçak ve yüksek durak aralığı"""
    (a,b),(c,d)=alt,ust; s=lambda t:-k*(t-360); u=k*(d-c)/2; N=[(b-360,s(b)),(c,-u),(d,u),(a,s(a)),(b,s(b)),(c+360,-u)]; x,y=np.array(N).T; y0=np.interp(0,x,y); return lambda t:np.interp(np.mod(t,360),x,y)-y0
PAY={1:rampa((222,372),(115,150)),-1:rampa((222,372),(107,150))}
mak_kanat=lambda q,th:uc2(f_kanat(q,th)+PAY[q](th),FA,-FD)
class Kol:
    """yatay yarıklı ayağı süren külbütör: uç yüksekliği z_uc(θ), takipçi başlangıç konumu m0 (kam merkezine göre, en alçak uçta)"""
    def __init__(k,s,z_ust,kurs,y,m0,pay,tp=TP):
        k.s=s; o=MO+MU*s; tw=-o[1]/MT[1]; k.tw=tw; k.x=float((o+MT*tw)[0]); k.p=(tp,ZP-T.Z_MIL); k.z=lambda th:z_ust-kurs*(1-y(th))
        zo=z_ust-kurs/2-ZP; k.L=math.hypot(tw-tp,zo); d=np.array(m0)-k.p; k.fa=float(np.hypot(*d)); k.f=lambda th:np.degrees(np.arcsin((k.z(th)-ZP)/k.L)); fa=math.degrees(math.asin((z_ust-kurs-ZP)/k.L)); k.ek=math.degrees(math.atan2(d[1],d[0]))-fa
        k.mak=lambda th:uc2(k.f(th)+pay(th),k.fa,k.ek,k.p); k.uc=lambda th:uc2(k.f(th),k.L,0,k.p)
KPAB=Kol(SP,-232.0,KURS,T.Y["sarma_pabuc"],(95,80),rampa((215,340),(20,160))); PIM_A=T.TUTUCU_Z-T.PIM_ARALIK; PIM_K=T.TUTUCU_KALKIS+T.PIM_ARALIK
KPIM=Kol(SG,ZP+PIM_K/2,PIM_K,T.Y["pim_sarma"],(75,78),rampa((308,374),(36,250)))
def kam_sayi(kon,r,N=720):
    """en büyük basınç açısı (°), dışbükey ve içbükey en küçük eğrilik yarıçapı (makara merkez eğrisi), takipçi strok yolu"""
    th=(np.arange(N)+.5)*360/N; Q=kon(th); p=np.array([TP,ZP-T.Z_MIL]); d=np.gradient(Q,np.radians(th),axis=0); v=d-np.stack([-Q[:,1],Q[:,0]],1); n=np.stack([-v[:,1],v[:,0]],1); n/=np.linalg.norm(n,axis=1)[:,None]
    a=Q-p; a=np.stack([-a[:,1],a[:,0]],1); a/=np.linalg.norm(a,axis=1)[:,None]; pa=np.degrees(np.arccos(np.clip(np.abs((n*a).sum(1)),0,1)))[2:-2]
    e=egrilik(kam_salinim(kon,1,r,N)[0]); R=np.hypot(*Q.T); return dict(basinc=float(pa.max()),disbukey=float(e[0]),icbukey=float(e[1]),rmin=float(R.min()-r),rmax=float(R.max()-r))
KAM={"B":kam_sayi(lambda t:mak_kanat(1,t),RMK),"A":kam_sayi(lambda t:mak_kanat(-1,t),RMK),"pabuc":kam_sayi(KPAB.mak,RSP),"pim":kam_sayi(KPIM.mak,RSP)}
NT=(T.Z_MANDREN-T.r_mandren(XC)-ZH)*math.cos(KR)-T.T_GOVDE                      # pabuç üst düzlemi: mandrenin alt doğrusuna paralel, bir kat karton boşluklu
ZD,S1D,S2D=28,-837.0,-789.0                                                    # V  konik diş sayısı (fotoğrafta ≈28 dişli bir çark sayıldı), diş yüzü aralığı
PCX,PCY=XC-45.0,64.5                                                           # Ö  disk yuvası: kızaktan 45, iki yuva arası 129
XPIM=T.L_TM-T.TUTUCU_R; YATAK_C=(-760.0,-445.0,-185.0)                         # açma pimi x'i; çapraz mil yatakları (V, ana mil yataklarının aynası)
KAIDE_ACIKLIK=[("kutu",C0.oteki((XC,0,0)),(-85,85),(-30,30)),*[("daire",*C0.p((PCX,t*PCY,0))[:2],66.0) for t in (1,-1)],("daire",*C0.p((XPIM,0,0))[:2],41.0)]
# ---------------------------------------------------------------- çizim yardımcıları
RENKLER={}
def boya(ad,*b): RENKLER.setdefault(ad,[]).extend(b)
def daire(x,y,r,a0=0,a1=360,n=24): a=np.radians(np.linspace(a0,a1,n+1)); return [(x+r*math.cos(t),y+r*math.sin(t)) for t in (a[:-1] if a1-a0==360 else a)]
def zarf(*d):
    """daire (x,y,r) ve noktaların (x,y) dışbükey zarfı"""
    N=[]
    for q in d: N+=daire(*q,n=28) if len(q)==3 else [q]
    N=sorted(set((round(a,5),round(b,5)) for a,b in N)); K=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); H=[]
    for L in (N,N[::-1]):
        h=[]
        for q in L:
            while len(h)>1 and K(h[-2],h[-1],q)<=1e-6: h.pop()
            h.append(q)
        H+=h[:-1]
    return H
def birlik(o,A,B):
    """o noktasını içeren iki dışbükey çokgenin birleşim çizgisi (o'dan yıldız biçimli)"""
    o=np.array(o); A,B=np.array(A)-o,np.array(B)-o
    def ray(P,t):
        a,b=P,np.roll(P,-1,0); d=np.array([math.cos(t),math.sin(t)]); e=b-a; D=d[0]*-e[:,1]+d[1]*e[:,0]; u=(d[0]*a[:,1]-d[1]*a[:,0])/np.where(abs(D)<1e-12,1e-12,D); r=((a+u[:,None]*e)@d); return r[(u>=-1e-9)&(u<=1+1e-9)&(r>0)].max()
    t=np.unique(np.round(np.concatenate([np.arctan2(P[:,1],P[:,0]) for P in (A,B)]),7)); f=lambda x:ray(A,x)-ray(B,x); T_=[]
    for a,b in zip(t,np.append(t[1:],t[0]+2*math.pi)):
        T_.append(a)
        if f(a+1e-6)*f(b-1e-6)<0:
            u,v=a+1e-6,b-1e-6
            for _ in range(50): w=(u+v)/2; u,v=(w,v) if f(u)*f(w)>0 else (u,w)
            T_.append(u)
    N=[]
    for a in T_:
        q=o+max(ray(A,a),ray(B,a))*np.array([math.cos(a),math.sin(a)])
        if not N or np.linalg.norm(q-N[-1])>.05: N.append(q)
    return [tuple(q) for q in N]
def kure(m,ad,d,c,ub,op="new",h=None):
    """|u| ≤ ub küre kuşağı, c.z ekseni etrafında döndürülür; kesmede ortadaki düz delik de açılır, birleştirmede ortası pimin içinde kalır.
    solid.sphere kullanılmaz: kürenin ekseni deliğe eğik kalınca STEP okuyucuları (OCCT) gövdeyi geçersiz okuyor. Kuşak eksene değmez, eğik çerçevede de çizilir."""
    e=m._ad("es"); r=d/2; w=math.sqrt(r*r-ub*ub); assert w>5.5
    if op=="cut": m.sil(None,12,(0,0,-ub),(0,0,1),2*ub,c,"cut",h)
    m.eskiz(e,Cerceve(c.o,c.x,-c.y)); m.komut("sketch.line",points=[fl(q) for q in ((w,-ub),(5.,-ub),(5.,ub),(w,ub))]); m.komut("sketch.arc.three_point",start=fl((w,-ub)),through=[r,0.],end=fl((w,ub))); m.komut("sketch.finish")
    m.komut("solid.revolve",sketch=e,axis=dict(origin=fl(c.o),dir=fl(c.z)),angle="360 deg",**m._op(ad,op,h))
def koni(m,ad,r0,r1,boy,c,op="new",h=None): m.komut("solid.cone",radius=float(r0),top_radius=float(r1),height=float(boy),base=fl(c.o),axis=fl(c.z),**m._op(ad,op,h))
def yarik(m,h,f,x,y,D,l,kal):
    """f düzleminde yatay yarık (orta nokta, çap, yarım boy)"""
    e=m._ad("es"); m.eskiz(e,f); m.komut("sketch.slot.center_to_center",p0=[x-l,y],p1=[x+l,y],width=float(D)); m.komut("sketch.finish"); m.komut("solid.extrude",sketch=e,distance=float(kal),**m._op(None,"cut",h))
def dilimler(m,ad,f,nok,araliklar,delikler=(),op="new",h=None):
    """aynı çizgiden, f düzlemine göre verilen z aralıklarında birden çok levha (ilk işlem op, sonrakiler join)"""
    e=m._ad("es"); m.eskiz(e,f); m.komut("sketch.line",points=[fl(q) for q in nok],closed=True)
    for x,y,d in delikler: m.komut("sketch.circle.center",center=fl((x,y)),radius=float(d)/2)
    m.komut("sketch.finish")
    for a,b in araliklar: m.komut("solid.extrude",sketch=e,distance=float(b-a),start_offset=float(a),**m._op(ad if op=="new" else None,op,h)); op,h="join",h or ad
def konik_dis(z=ZD,bosluk=.02,nk=4):
    """tepeden 1 mm uzaktaki dik kesitte düz konik diş çokgeni (Tredgold); bosluk: diş incelmesi, modül cinsinden"""
    rp=math.tan(math.radians(ALFA)); md=2*rp/z; al=math.radians(20); inv=lambda a:math.tan(a)-a; rb=rp*math.cos(al); rt,rd=rp+md,rp-1.25*md; s0=math.pi/2/z-bosluk*md/2/rp
    ya=lambda r:s0+inv(al)-inv(math.acos(min(1,rb/r))); R=np.linspace(max(rb*1.0005,rd+.1*md),rt,nk); N=[]
    for i in range(z): c=2*math.pi*i/z; N+=[(rd,c-ya(R[0])-.02*s0)]+[(r,c-ya(r)) for r in R]+[(r,c+ya(r)) for r in R[::-1]]+[(rd,c+ya(R[0])+.02*s0)]
    return np.array([(r*math.cos(a),r*math.sin(a)) for r,a in N])
def disli(m,ad,q):
    P=konik_dis(); a=0 if q>0 else math.pi/ZD; R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); E=[]
    for s in (S1D,S2D): e=m._ad("es"); E.append(e); m.eskiz(e,yan(q,s)); m.komut("sketch.line",points=[fl(v) for v in P@R.T*(s-S_TEPE)],closed=True); m.komut("sketch.finish")
    m.komut("solid.loft",sections=[dict(sketch=e) for e in E],**m._op(ad,"new",None)); f,k=yan(q,S1D-1,S2D+1); m.delik(ad,65,(0,0,0),(0,0,1),k,f); boya("kam",ad)
def kam(m,ad,q,s0,kal,kon,r,gob=95,gk=32,N=240):
    f,k=yan(q,s0-kal/2,s0+kal/2); e=m.egri_profil(ad,f,kam_salinim(kon,1,r,N)[1],k); f,k=yan(q,s0-gk/2,s0+gk/2); m.sil(None,gob,(0,0,0),(0,0,1),k,f,"join",ad); m.delik(ad,65,(0,0,-1),(0,0,1),k+2,f); boya("kam",ad); return e
def kulbutor(m,q,ad,s0,g,pl,uc,mk,r_uc,rm):
    """çatallı külbütör: göbek + iki yan sac, aralarında takipçi makarası. g: iç aralığın yarısı, pl: sac kalınlığı"""
    p=(TP,ZP-T.Z_MIL); m.uzuv(ad,"SR"); w=g+pl; c=yan(q,s0); b=ad+"_govde"; m.sil(b,46,(*p,-w-.5),(0,0,1),2*w+1,c)
    dilimler(m,None,c,birlik(p,zarf((*p,24),(*uc,r_uc)),zarf((*p,24),(*mk,17))),((-w,-g),(g,w)),((*uc,14),(*mk,20)),"join",b); m.delik(b,34,(*p,-w-2),(0,0,1),2*w+4,c); boya("mavi",b)
    m.boru(ad+"_burc",34,30.06,(*p,-w-.5),(0,0,1),2*w+1,c); boya("bronz",ad+"_burc"); gm=2*g-2; m.boru(ad+"_makara",2*rm,20,(*mk,-gm/2),(0,0,1),gm,c); boya("takim",ad+"_makara")
    s=ad+"_saplama"; m.sil(s,20,(*mk,-w-5),(0,0,1),2*w+10,c)
    for z in (-w-5,w+.01): m.sil(None,30,(*mk,z),(0,0,1),4.99,c,"join",s)
    m.sil(ad+"_uc_pimi",14,(*uc,-w-1),(0,0,1),2*w+2,c); boya("celik",s,ad+"_uc_pimi"); m.donme("J_SR_"+ad[3:],"SR_sabit",ad,(*p,0),(0,0,1),c); return c
KARDAN=dict(d=4.0,r0=8.6,r1=16.9,kure=7.0)                                      # V  alt gözün kardan pimleri; kure: küre kuşağının yarı genişliği
def cub(m,q,n,c,uc):
    """itme çubuğu: altta kardan göz + yaylı kova, üstte küresel rot başı (17). İki ucu da küresel olsaydı çubuk kendi ekseninde serbest kalır, her çevrimde biraz dönerdi.
    c, uc: külbütör düzlemi ve uç pimi; alt gözün küresi pimin üstünde döner, göz küreye iki pimle bağlıdır"""
    ad="SR_Cubuk"+n; A=np.array([1,q,1.]); R=kul_ucu(f_kanat(q,0.))[0]*A; W=kanat_pimi(b_kanat(q,0.),h_pabuc(0.))[0]*A; d=(W-R)/L_CUB; m.uzuv(ad,"SR"); L=L_CUB
    a=C0.oteki(R,MU*A,d); u=C0.oteki(R,EK,d); K=KARDAN; h="SR_Kure"+n; kg=h+"_govde"; m.uzuv(h,"SR"); kure(m,kg,21,c.oteki((*uc,0)),K["kure"]); m.delik(kg,14.04,(*uc,-9),(0,0,1),18,c)
    for i in (-1,1): m.delik(kg,K["d"]+.1,(0,(K["r0"]-.2)*i,0),(0,i,0),4,a)
    boya("bronz",kg); m.donme("J_SR_alt"+n,"SR_Kul"+n,h,(*uc,0),(0,0,1),c); m.ac(ad)
    g=ad+"_alt_goz"; m.sil(g,34,(-7,0,0),(1,0,0),14,a); m.sil(None,18,(0,0,13),(0,0,1),32,a,"join",g); m.sil(None,46,(0,0,44),(0,0,1),8,a,"join",g); kure(m,None,21.2,a.oteki((0,0,0),(0,1,0),(1,0,0)),7.5,"cut",g)
    for i in (-1,1): m.delik(g,K["d"],(0,9*i,0),(0,i,0),9,a); m.sil(f"{ad}_kardan_pimi{(i+3)//2}",K["d"],(0,K["r0"]*i,0),(0,i,0),K["r1"]-K["r0"],a); boya("celik",f"{ad}_kardan_pimi{(i+3)//2}")
    m.donme("J_SR_goz"+n,h,ad,(0,0,0),(0,1,0),a)
    m.sil(ad+"_govde",16,(0,0,58),(0,0,1),L-52-58,a); t=ad+"_yay_tablasi"; m.boru(t,46,16,(0,0,80),(0,0,1),8,a); y=ad+"_yay"; m.komut("solid.coil",base=fl(a.p((0,0,54.05))),axis=fl(a.z),diameter=25.0,section_size=4.0,height=27.9,height_measure="overall",turns=4,**m._op(y,"new",None))
    for i in (-1,1): m.sil(f"{ad}_civata{(i+3)//2}",7,(0,19*i,39),(0,0,1),53,a)
    r=ad+"_rot_basi"; m.sil(r,36,(-7,0,L),(1,0,0),14,u); m.sil(None,18,(0,0,L-52),(0,0,1),38,u,"join",r); kure(m,None,21.2,u.oteki((0,0,L),(0,1,0),(1,0,0)),7.5,"cut",r); s=ad+"_somun"; m.boru(s,28,16,(0,0,L-62),(0,0,1),10,a)
    boya("celik",ad+"_govde",ad+"_civata1",ad+"_civata2"); boya("siyah",g,t,r,s); boya("yesil",y); return R,W,d,a
def disk(m,q,n,R,W,d):
    """yüzen disk (puck): beyaz disk yuvasında yatay kayar, küresel bronz burç çubuğun eğimini alır"""
    P=R+(W-R)*(19-R[2])/(W-R)[2]; ad="SR_Disk"+n; m.uzuv(ad,"SR"); c=C0.oteki((P[0],P[1],0)); g=ad+"_govde"; m.sil(g,70,(0,0,8.03),(0,0,1),11.94,c); m.sil(None,40,(0,0,12),(0,0,1),18,c,"join",g); m.delik(g,30.2,(0,0,7),(0,0,1),24,c); boya("beyaz",g)
    m.mafsal("planar","J_SR_disk"+n,"SR_sabit",ad,(0,0,19),(0,0,1),c,x=(1,0,0)); b="SR_Burc"+n; m.uzuv(b,"SR"); f=C0.oteki(P,(1,0,0),d); g=b+"_govde"
    m.donel(g,f,[(8.05,-9),(12,-9),(13.7,-6),(14.7,-3),(15,0),(14.7,3),(13.7,6),(12,9),(11.5,20),(8.05,20)]); boya("bronz",g)
    m.kuresel("J_SR_burc"+n,ad,b,(0,0,0),(0,0,1),f); m.silindirik("J_SR_cub"+n,b,"SR_Cubuk"+n,(0,0,0),(0,0,1),f)
LUG={1:((-55.0,-42.0),(36.0,46.0)),-1:((-40.0,-27.0),(25.5,34.5))}              # V  iki kanadın kulakları aynı pimde yan yana
def kanat(m,q,n):
    """kanat, kapalı konumun kesitinde (x dışa, y=menteşeden mandrene, z=q·u) tanımlı; ev konumunda açık açıda çizilir"""
    ad="SR_Kanat"+n; al=math.radians(float(b_kanat(q,0.))-BK); A=np.array([1,q,1.]); h0=float(h_pabuc(0.)); F=C0.oteki((XC,0,ZH+h0),math.cos(al)*EY*A+math.sin(al)*NK,q*EK); m.uzuv(ad,"SR"); b=ad+"_govde"
    D=lambda a,c:(F.oteki((0,0,a if q>0 else -c)),c-a)                          # u dilimi
    Z=lambda a,c:(a,c) if q>0 else (-c,-a)
    rin=lambda x:T.r_mandren(XC+x)+T.T_GOVDE+BOS; mx=lambda x:F.oteki((0,NM-x*math.sin(KR),q*(UM+x*math.cos(KR))),(1,0,0),(0,-math.sin(KR),q*math.cos(KR)))   # mandren ekseni, x=XC+x
    koni(m,b,rin(-98)+KAL,rin(66)+KAL,164,mx(-98)); f,k=D(U0,U1); m.profil(None,f,[(15.5,20),(75,20),(75,150),(12,150),(12,96),(15.5,86)],k,op="intersect",h=b)
    def ic(u,a,pay=3.2): r=T.r_mandren(XC+(u-UM)/math.cos(KR))+T.T_GOVDE+BOS+pay; return (r*math.cos(math.radians(a)),NM-math.tan(KR)*(u-UM)+r*math.sin(math.radians(a)))
    dilimler(m,None,F,daire(0,0,15,106,326,14)+[(30,20),(37,50),ic(-41,-32),(26,64),ic(0,-62),(15.8,46),(15.8,30)],[Z(*l) for l in LUG[q]],(),"join",b)
    pim=(KP*math.cos(math.radians(BK)),KP*math.sin(math.radians(BK))); dilimler(m,None,F,zarf((*pim,11),ic(UP,-12),ic(UP,-42)),[Z(UP-18,UP-11),Z(UP+11,UP+18)],(),"join",b)
    koni(m,None,rin(-99),rin(67),166,mx(-99),"cut",b); f,k=D(-58,49); m.delik(b,21,(0,0,0),(0,0,1),k,f); f,k=D(UP-19,UP+19); m.delik(b,14,(*pim,0),(0,0,1),k,f)
    p=ad+"_pim"; f,k=D(UP-22,UP+24); m.sil(p,14,(*pim,0),(0,0,1),k,f); f,k=D(UP+18.01,UP+24); m.sil(None,22,(*pim,0),(0,0,1),k,f,"join",p); kure(m,None,21,F.oteki((*pim,q*UP)),7.9,"join",p)
    for i,l in enumerate(LUG[q]): f,k=D(*l); m.boru(f"{ad}_burc{i+1}",21,16.06,(0,0,0),(0,0,1),k,f)
    boya("turuncu",b); boya("celik",p); boya("bronz",ad+"_burc1",ad+"_burc2"); m.donme("J_SR_kanat"+n,"SR_KagitKizagi",ad,(0,0,0),(0,0,q),C0.oteki((XC,0,ZH+h0),EY,EK)); return F
# ---------------------------------------------------------------- geri getirme yayları (INST 98.1 çizim 503-716: yay çubuğu 9, uzun yay 31, pul 38, somun 58; ölçüler H/V, hesap kuvvet.py)
RC=166.0; XR=TP+RC*.983                                                         # V  çekme çubuğu piminin kol üstündeki yeri; çubuk ekseni t̂
Z_OT=-246.0                                                                    # V  kanat yayının üst oturması (konsol tablasının altı)
YAY_KANAT=dict(d=7.5,D=57.0,tur=16,na=14,Lk=132.0)                              # H  Fmax ve gerilme kuvvet.py
YAY_KIZAK=dict(d=4.5,D=23.5,tur=15,na=13,Lk=75.0); X_YK=(-33.0,0.0,33.0); Z_YK=-47.0   # H  kızak içinde üç yay; sabit blokların alt yüzü
YAY_PIM=dict(d=6.0,D=39.0,tur=8,na=6,Lk=59.5); Z_YP=-45.0                       # H  açma piminin yayı; kılavuzun alt yüzü
ZRC=lambda f:ZP+RC*np.sin(r3(f))                                               # çekme çubuğu piminin yüksekliği
def yay_konsolu(m,h,q):
    """kanat yayının sabit oturması: askıya kaynaklı üçgen perde + tabla + bronz burçlu kılavuz"""
    w=lambda z:z-T.Z_MIL; f,k=yan(q,-268,-248); m.profil(None,f,[(TP+20,w(-92)),(TP+26,w(-92)),(XR+29,w(-230)),(XR+29,w(Z_OT)),(XR-40,w(Z_OT)),(TP+20,w(-185))],k,op="join",h=h)
    f,k=yan(q,-268,-191); m.profil(None,f,[(XR-29,w(Z_OT)),(XR+29,w(Z_OT)),(XR+29,w(Z_OT+12)),(XR-29,w(Z_OT+12))],k,op="join",h=h)
    c=yan(q,SK); m.sil(None,34,(XR,w(Z_OT-30),0),(0,1,0),31,c,"join",h); m.delik(h,22,(XR,w(Z_OT-31),0),(0,1,0),50,c); b=h+"_burc"; m.boru(b,22,16.05,(XR,w(Z_OT-30),0),(0,1,0),46,c); boya("bronz",b)
def cekme(m,q,n,c,f0):
    """çekme çubuğu: kolun ortasındaki pime yarıklı başla asılır, konsoldan geçer; altındaki uzun yay kolu aşağı, makarayı kama basar"""
    ad="SR_Cekme"+n; w=lambda z:z-T.Z_MIL; F=f_kanat(q,np.arange(0,360,.5)); zu=float(ZRC(F).max()); z0=float(ZRC(f0)); x0=TP+RC*math.cos(math.radians(f0)); k="SR_Kul"+n; L=YAY_KANAT["Lk"]+zu-z0; zw=Z_OT-L
    m.ac(k); m.delik(k+"_govde",12,(x0,w(z0),-22),(0,0,1),44,c); m.sil(k+"_yay_pimi",12,(x0,w(z0),-21),(0,0,1),42,c); boya("celik",k+"_yay_pimi")
    m.uzuv(ad,"SR"); g=ad+"_cubuk"; m.sil(g,16,(XR,w(zw-34),0),(0,1,0),z0-13-zw+34,c); m.kutu(None,(XR-13,XR+13),(w(z0-14),w(z0+14)),(-9,9),c,"join",g); yarik(m,g,c.oteki((0,0,-10)),XR,w(z0),12.05,float(np.ptp(RC*np.cos(r3(F))))/2+.4,20)
    p=ad+"_pul"; m.boru(p,58,16,(XR,w(zw-8),0),(0,1,0),8,c); s=ad+"_somun"; m.boru(s,28,16,(XR,w(zw-30),0),(0,1,0),22,c); boya("celik",g); boya("siyah",p,s)
    m.kayma("J_SR_cekme"+n,"SR_sabit",ad,(XR,w(z0),0),(0,1,0),c); m.mafsal("pin_slot","J_SR_yarik_cekme"+n,ad,k,(x0,w(z0),0),(0,0,1),c,x=(1,0,0))
    boya("yesil",*yay_takimi(m,"SR_YayKanat"+n,"SR",[c.oteki((XR,w(Z_OT),0),(1,0,0),(0,-1,0))],YAY_KANAT,L,YAY_KANAT["Lk"],8,"SR_sabit",ad,"J_SR_cekme"+n,-1))
def aski(m,ad,q,s1,s2,gen=50):
    """kaide altından sarkan külbütör askısı; iki cıvata"""
    f,k=yan(q,s1,s2); y=-T.KAIDE_KALINLIK-T.Z_MIL; p=(TP,ZP-T.Z_MIL); a=daire(*p,25,180,360,14); m.profil(ad,f,[(TP+gen,y),(TP-gen,y),(TP-gen,y-14),(TP-gen+14,y-14),(TP-26,y-50)]+a+[(TP+26,y-50),(TP+gen-14,y-14),(TP+gen,y-14)],k,delikler=[(*p,30)]); boya("mavi",ad)
    for i,t in enumerate((-1,1)): b=f"{ad}_civata{i+1}"; m.sil(b,14,(TP+t*(gen-7.5),y-14,k/2),(0,-1,0),8,f); boya("siyah",b)
def sabitler(m):
    m.uzuv("SR_sabit","SR",sabit=True); k=C0.oteki((XC,0,0)); dx=PCX-XC
    dis=[(-106,-118),(17,-118),(89,-40),(89,40),(17,118),(-106,118),(-106,38),(-97,26),(-92,0),(-97,-26),(-106,-38)]
    m.profil("SR_alt_plaka",k,dis,8,delikler=[(dx,PCY,34),(dx,-PCY,34)]); m.profil("SR_ust_yuva",k.oteki((0,0,8)),dis,20,delikler=[(dx,PCY,52),(dx,-PCY,52)]); m.kutu(None,(-81,81),(-28.7,28.7),(20,61),k,"join","SR_ust_yuva")
    for t in (1,-1): m.delik("SR_ust_yuva",82,(dx,t*PCY,7),(0,0,1),13,k)
    m.kutu("SR_alt_yuva",(-84,84),(-28.7,28.7),(-164,0),k); m.kutu(None,(-52.55,52.55),(-19.5,19.5),(-170,70),k,"cut",["SR_alt_plaka","SR_ust_yuva","SR_alt_yuva"]); m.kutu("SR_kapak",(-81,81),(-28.7,28.7),(61,73),k); m.kutu(None,(-52.8,52.8),(-14.8,14.8),(60,74),k,"cut","SR_kapak")
    for i,t in enumerate((1,-1)): m.kutu(f"SR_kizak_layna{i+1}",(-52.5,52.5),(t*14.54,t*19.5),(-164,60.9),k)
    boya("siyah","SR_alt_plaka","SR_kapak"); boya("beyaz","SR_ust_yuva"); boya("turuncu","SR_alt_yuva"); boya("bronz","SR_kizak_layna1","SR_kizak_layna2")
    for i,(x,y) in enumerate(((-94,-106),(12,-104),(12,104),(-94,106))): b=f"SR_plaka_civata{i+1}"; m.sil(b,22,(x,y,28),(0,0,1),10,k); boya("celik",b)
    for i,(x,y) in enumerate(((-72,20),(72,-20))): b=f"SR_kapak_civata{i+1}"; m.sil(b,12,(x,y,73),(0,0,1),6,k); boya("celik",b)
    aski(m,"SR_B_aski1",1,-272,-244); aski(m,"SR_B_aski2",1,-333,-311); aski(m,"SR_A_aski1",-1,-272,-244); aski(m,"SR_A_aski2",-1,-305,-283); aski(m,"SR_G_aski",1,-430,-410); yay_konsolu(m,"SR_B_aski1",1); yay_konsolu(m,"SR_A_aski1",-1); p=(TP,ZP-T.Z_MIL,0)
    for ad,q,a,b in (("SR_B_kulbutor_mili",1,-336,-199.5),("SR_A_kulbutor_mili",-1,-308,-199.5),("SR_G_kulbutor_mili",1,-432,-382)): f,L=yan(q,a,b); m.sil(ad,30,p,(0,0,1),L,f); boya("celik",ad)
    y=-T.KAIDE_KALINLIK-T.Z_MIL
    for i,s in enumerate(YATAK_C): f,L=yan(-1,s-13,s+13); b=f"SR_capraz_yatak{i+1}"; q=-44 if i==2 else -50; m.profil(b,f,[(q,y-16),(q,y),(50,y),(50,y-16),(34,y-34),(46,40),(56,0),(40,-42),(0,-58),(-40,-42),(-56,0),(-46,40),(-34,y-34)],L,delikler=[(0,0,90)]); m.boru(b+"_bilezik",90,65.06,(0,0,0),(0,0,1),L,f); boya("mavi",b); boya("bronz",b+"_bilezik")
    # kızak yaylarının sabit blokları: gövdeden ve kızak pencerelerinden geçer, iki kilit plakası tutar
    for i,x in enumerate(X_YK): m.kutu(None,(x-11.5,x+11.5),(-30,30),(Z_YK,Z_YK+14),k,"cut",["SR_alt_yuva","SR_kizak_layna1","SR_kizak_layna2"]); b=f"SR_yay_blogu{i+1}"; m.kutu(b,(x-11.48,x+11.48),(-28.7,28.7),(Z_YK+.02,Z_YK+13.98),k); boya("celik",b)
    for i,t in enumerate((1,-1)):
        b=f"SR_yay_kilidi{i+1}"; m.kutu(b,(-60,60),(t*28.72,t*34.7),(-58,-34),k); boya("siyah",b)
        for j,x in enumerate((-52,52)): d=f"{b}_civata{j+1}"; m.delik(b,9.02,(x,t*31.48,-46),(0,t,0),4,k); m.sil(d,9,(x,t*31.5,-46),(0,t,0),3.2,k); boya("celik",d)          # başlar gömülü: itme çubuğunun yay kovası önünden geçer
    # tutucu açma pimi kılavuzu
    g=C0.oteki((XPIM,0,0)); h="SR_pim_kilavuz"; m.sil(h,54,(0,0,0),(0,0,1),14,g); m.sil(None,40,(0,0,Z_YP),(0,0,1),95-Z_YP,g,"join",h); m.kutu(None,(-9,9),(-44,-16),(4,60),g,"join",h); m.delik(h,30,(0,0,-61),(0,0,1),160,g); m.delik(h,10.06,(0,-34,-1),(0,0,1),70,g)
    m.boru("SR_pim_burc",30,24.06,(0,0,Z_YP),(0,0,1),95-Z_YP,g); boya("dokum",h); boya("bronz","SR_pim_burc")
def kizak(m):
    h0=float(h_pabuc(0.)); m.uzuv("SR_KagitKizagi","SR"); k=C0.oteki((XC,0,h0)); g="SR_kizak_govde"; m.kutu(g,(-52.5,52.5),(-14.5,14.5),(-187,93),k); [m.kutu(None,(x-12.5,x+12.5),(-15,15),(Z_YK-YAY_KIZAK["Lk"],Z_YK+35),k,"cut",g) for x in X_YK]; h="SR_kizak_ayagi"; m.kutu(h,(-52.5,52.5),(-22,22),(-199,-187),k)
    f,L=yan(1,SP-7,SP+7); u=KPAB.uc(np.linspace(0,359,360)); tm=(u[:,0].min()+u[:,0].max())/2; l=(u[:,0].max()-u[:,0].min())/2; v=float(KPAB.uc(0.)[1]); m.kutu(None,(tm-27,tm+27),(v-26,-198+h0-T.Z_MIL),(0,L),f,"join",h); yarik(m,h,f.oteki((0,0,-1)),tm,v,28.1,l+.6,L+2)
    m.kutu("SR_takim_tablasi",(-76.5,76.5),(-21.5,21.5),(93,117),k); [m.sil(None,16,(x,y,92),(0,0,1),8,k,"cut","SR_takim_tablasi") for x,y in ((-72,20),(72,-20))]; P=lambda u,n:tuple((np.array([0,0,ZH])+u*EK+n*NK)[[0,2]]); b="SR_takim_blogu"
    d=C0.oteki((XC,21.5,h0),(1,0,0),(0,-1,0)); m.profil(b,d,[(-70,117),(70,117),(70,137),(46,137),(38,150),P(24,-22),P(24,21),P(-25,21),P(-25,-22),(-42,150),(-48,137),(-70,137)],43)
    e=C0.oteki((XC,0,ZH+h0),EY,EK); m.delik(b,16,(0,0,-40),(0,0,1),80,e); p="SR_mentese_pimi"; m.sil(p,16,(0,0,-59),(0,0,1),109,e)
    for z in (-59,47): m.sil(None,26,(0,0,z),(0,0,1),3,e,"join",p)
    w=C0.oteki(C0.yerel(e.p((14.5,0,0))),EK,-EY); m.profil("SR_pabuc",w,[(-25,21),(24,21),(24,36),(44,36),(44,NT),(-58,NT),(-58,36),(-25,36)],29)
    for i,x in enumerate((-59,59)): c=f"SR_blok_civata{i+1}"; m.sil(c,20,(x,0,137),(0,0,1),10,k); boya("siyah",c)
    boya("celik",g,h,p); boya("siyah","SR_takim_tablasi"); boya("dokum",b); boya("takim","SR_pabuc"); m.kayma("J_SR_pabuc","SR_sabit","SR_KagitKizagi",(0,0,0),(0,0,1),k)
    boya("yesil",*yay_takimi(m,"SR_YayKizak","SR",[C0.oteki((XC+x,0,Z_YK),(1,0,0),(0,0,-1)) for x in X_YK],YAY_KIZAK,YAY_KIZAK["Lk"]-h0,YAY_KIZAK["Lk"],5,"SR_sabit","SR_KagitKizagi","J_SR_pabuc",-1))
def acma_pimi(m):
    zt=float(KPIM.z(0.)); z0=PIM_A+zt-(ZP-PIM_K/2); m.uzuv("SR_AcmaPimi","SR"); t=C0.oteki((T.L_TM,0,0)); a=T.PIM_YAY; N=daire(0,0,T.TUTUCU_R+7,180-a,180+a,14)+daire(0,0,T.TUTUCU_R-7,180-a,180+a,14)[::-1]; m.profil("SR_pim_pabucu",t.oteki((0,0,z0-12)),N,11.99)      # üst yüz 0,01 mm aşağıda: kamın durak eğimi (rampa) pimi durakta 0,0075 mm yürütüyor
    g=C0.oteki((XPIM,0,0)); h="SR_pim_govde"; m.sil(h,24,(0,0,zt+20),(0,0,1),z0-12-zt-20,g); m.sil(None,38,(0,0,z0-20),(0,0,1),8,g,"join",h); m.kutu(None,(-7,7),(-41,0),(z0-26,z0-18),g,"join",h)
    f,L=yan(1,SG-6,SG+6); tu=float(KPIM.uc(0.)[0]); v=zt-T.Z_MIL; m.kutu(None,(tu-20,tu+20),(v-22,v+22),(0,L),f,"join",h); yarik(m,h,f.oteki((0,0,-1)),tu,v,24.1,.8,L+2)
    m.sil("SR_pim_donme_mili",10,(0,-34,z0-26-125),(0,0,1),125,g); boya("takim","SR_pim_pabucu"); boya("celik",h,"SR_pim_donme_mili"); m.kayma("J_SR_pim","SR_sabit","SR_AcmaPimi",(0,0,0),(0,0,1),g)
    L=YAY_PIM["Lk"]+float(KPIM.z(np.arange(360.)).max())-zt; m.boru("SR_pim_yay_bilezigi",44,24,(0,0,Z_YP-L-7),(0,0,1),7,g); boya("celik","SR_pim_yay_bilezigi")
    boya("yesil",*yay_takimi(m,"SR_YayPim","SR",[g.oteki((0,0,Z_YP),(1,0,0),(0,0,-1))],YAY_PIM,L,YAY_PIM["Lk"],4,"SR_sabit","SR_AcmaPimi","J_SR_pim",-1))
def kur(m):
    RENKLER.clear(); m.grup("SR"); sabitler(m); u2=lambda a:tuple(float(v) for v in np.ravel(a))
    # ana mil üstündeki parçalar
    m.ac("AnaMil"); disli(m,"SR_konik_ana",1); eB=kam(m,"SR_kam_B",1,SK,20,lambda t:mak_kanat(1,t),RMK); eP=kam(m,"SR_kam_pabuc",1,SP,14,KPAB.mak,RSP,N=360); eG=kam(m,"SR_kam_pim",1,SG,12,KPIM.mak,RSP,gk=22)
    # çapraz mil: ana milin aynası, konik dişliyle 1:1 ters döner
    m.uzuv("SR_CaprazMil","SR"); f,L=yan(-1,-868,-170); m.sil("SR_capraz_govde",65,(0,0,0),(0,0,1),L,f); boya("celik","SR_capraz_govde"); disli(m,"SR_konik_capraz",-1); eA=kam(m,"SR_kam_A",-1,SK,20,lambda t:mak_kanat(-1,t),RMK)
    m.donme("J_SR_capraz","SR_sabit","SR_CaprazMil",(0,0,0),(0,0,-1),yan(-1,-500)); m.bagla("J_ana","J_SR_capraz",-1)
    # külbütörler
    UC={}
    for q,n,e,J in ((1,"B",eB,"J_ana"),(-1,"A",eA,"J_SR_capraz")):
        f0=float(f_kanat(q,0.)[0]); uc=u2(uc2(f0,RA)); mk=u2(uc2(f0,FA,-FD)); ad="SR_Kul"+n; c=kulbutor(m,q,ad,SK,11,9,uc,mk,17,RMK); UC[n]=(c,uc); m.kam_bag(J,"J_"+ad,e,(*mk,0),RMK,ad,(0,0,1),c); cekme(m,q,n,c,f0)
    for ad,K,g,pl,Du,ru,e in (("SR_KulPabuc",KPAB,8,8,28,17,eP),("SR_KulPim",KPIM,7,6,24,15,eG)):
        uc,mk=u2(K.uc(0.)),u2(K.mak(0.)); c=kulbutor(m,1,ad,K.s,g,pl,uc,mk,ru,RSP); r=ad+"_uc_makarasi"; m.boru(r,Du,14,(*uc,1-g),(0,0,1),2*g-2,c); boya("takim",r); m.kam_bag("J_ana","J_"+ad,e,(*mk,0),RSP,ad,(0,0,1),c)
    # kızak, açma pimi ve yarıklı ayak bağlantıları
    kizak(m); acma_pimi(m)
    for J,ad,b,K in (("J_SR_yarik_pabuc","SR_KagitKizagi","SR_KulPabuc",KPAB),("J_SR_yarik_pim","SR_AcmaPimi","SR_KulPim",KPIM)): m.mafsal("pin_slot",J,ad,b,(*u2(K.uc(0.)),0),(0,0,1),yan(1,K.s),x=(1,0,0))
    # kanatlar, çubuklar, yüzen diskler
    for q,n in ((1,"B"),(-1,"A")):
        F=kanat(m,q,n); R,W,d,a=cub(m,q,n,*UC[n]); m.kuresel("J_SR_ust"+n,"SR_Cubuk"+n,"SR_Kanat"+n,(0,0,L_CUB),(0,0,1),a); disk(m,q,n,R,W,d)
    for ad,b in RENKLER.items(): m.renk(ad,*b)
IZIN=[]                       # modül içinde izinli girişim yok; temaslar (kam-makara, pabuç-karton) sıfır derinlikte
_I="INST 98.1 çizim 503-716, 1,912 mm/px"
_r=lambda v,n=2:round(float(v),n)
def _dv(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id="SR_"+id,ne=ne,nominal=nominal,tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
DV=[_dv("mentese","kanat menteşesinin mandren ekseninden aşağı uzaklığı (x=292, pabuç yukarıda)",MENTESE,.02,"mm","Ö",_I,"SR_mentese_pimi ekseni, θ=50"),
 _dv("mentese_egim","menteşe ekseninin yatayla açısı",T.KONI,.01,"°","H","mandrenin alt doğrusuna paralel; çizimde 4,6-4,9° (başka bardak boyu)","SR_mentese_pimi ekseni"),
 _dv("kol","kanat kolu: menteşe-çubuk pimi",KP,.02,"mm","Ö",_I,"SR_KanatB: SR_mentese_pimi ile SR_KanatB_pim eksenleri arası"),
 _dv("kapali","kapalı kol açısı (yataydan)",BK,.02,"°","Ö",_I,"θ=130, J_SR_kanatB + açık açı"),
 _dv("acik","dinlenmede açık kol açısı (kızak aşağıda)",_r(BA),.02,"°","H",f"çizimdeki {BA_UST}° kızak yukarıdayken geçerli; aynı çubuk konumunda kızak {KURS:g} mm inince","θ=0, SR_KanatB_pim konumu"),
 _dv("donus","kanat dönüşü (yasa 0..1)",_r(BK-BA),.02,"°","H","kapalı - açık","J_SR_kanatA, J_SR_kanatB: θ=130 ile θ=0 farkı"),
 _dv("cubuk","itme çubuğu, mafsal merkezleri arası",L_CUB,.02,"mm","Ö",_I+": 341 ±%3; pim menteşe eğimi yüzünden 4,8 mm alçakta kaldığından rot başından kısaltıldı","SR_CubukB alt ve üst göz merkezleri"),
 _dv("kardan","itme çubuğunun alt gözündeki kardan pimlerinin çapı",KARDAN["d"],.02,"mm","V","belgede alt ucun iç yapısı görünmüyor; iki ucu küresel çubuk kendi ekseninde serbest kalır","SR_CubukB_kardan_pimi1"),
 _dv("cubuk_strok","çubuk alt ucunun düşey stroku",_r(np.ptp(kul_ucu(f_kanat(1,np.linspace(0,359,360)))[:,2]),1),.2,"mm","H","çizimden ölçeklenen ≈102","SR_KulB_uc_pimi, θ=130 ile θ=230"),
 _dv("kul_eksen_z","kanat külbütörü ekseni, kaide üstünden",-ZP,.02,"mm","Ö",_I,"SR_B_kulbutor_mili"),
 _dv("kul_eksen_t","kanat külbütörü ekseninden sarma eksenine, kam düzleminde",_r(abs(P_KUL[1]/MT[1])),.05,"mm","H","çizimde 259 ±4","SR_B_kulbutor_mili ile y=0 düzlemi, t̂ boyunca"),
 _dv("cubuk_kolu","külbütör çubuk kolu",RA,.02,"mm","Ö",_I,"SR_KulB"),_dv("makara_kolu","külbütör makara kolu",FA,.02,"mm","Ö",_I,"SR_KulB"),_dv("kol_acisi","iki kol arasındaki açı",FD,.02,"°","Ö",_I,"SR_KulB"),_dv("makara","kanat takipçisi çapı",2*RMK,.02,"mm","Ö",_I+": ≈51","SR_KulB_makara"),
 _dv("cubuk_cap","itme çubuğu çapı",16.0,.02,"mm","Ö",_I,"SR_CubukB_govde"),_dv("yuva_aralik","iki disk yuvasının ara uzaklığı",2*PCY,.02,"mm","Ö",_I,"SR_ust_yuva Ø82 delikler"),_dv("yuva","disk yuvası çapı",82.0,.05,"mm","Ö",_I,"SR_ust_yuva"),_dv("disk","yüzen disk çapı",70.0,.05,"mm","V","yuvada ±6 mm yüzme payı; gereken ±5,3","SR_DiskB_govde"),
 _dv("kanat_en","kanat genişliği (menteşe boyunca)",U1-U0,.02,"mm","Ö","INST 98.1, oku:mandren-sarma ≈118","SR_KanatB_govde uç yüzleri"),_dv("kanat_bosluk","kapalı kanat iç yüzü - mandren yüzü",_r(T.T_GOVDE+BOS),.03,"mm","V","tek kat karton 0,42 + 0,05","θ=130, SR_KanatA_govde / mandren mesafesi"),_dv("uc_yarigi","kapalı kanat uçları arasındaki yarık",24.0,.05,"mm","V","kıskaç çubuğu ±11; çizimde 9-10 (dar çubuk)","θ=130, SR_KanatA_govde - SR_KanatB_govde üst uç"),
 _dv("kurs","kağıt pabucu kursu",KURS,.02,"mm","V","dinlenmede taslaktan ≥3 mm aşağı koşulu","J_SR_pabuc: θ=50 ile θ=280"),_dv("pabuc_alt","dinlenmede pabuç üst ucunun taslağın altında kalması",_r(T.Z_TASLAK-T.T_GOVDE/2-(ZH-KURS+44*math.sin(KR)+NT*math.cos(KR))),.05,"mm","H","≥3","θ=280, SR_pabuc en üst nokta"),_dv("pabuc_en","pabuç eni",29.0,.02,"mm","Ö",_I+": ≈28-29","SR_pabuc"),
 _dv("pim_alt","açma pimi pabucu üst yüzü, aşağıda",_r(PIM_A,3),.02,"mm","H","makara altı 176 (V) - aralık 0,508 (B, SB 195.1)","θ=0, SR_pim_pabucu"),_dv("pim_ust","açma pimi pabucu üst yüzü, yukarıda",T.TUTUCU_Z+T.TUTUCU_KALKIS,.02,"mm","V","tasarim.TUTUCU_KALKIS","θ=100, SR_pim_pabucu"),
 _dv("capraz_aci","ana mil - çapraz mil arası açı",_r(2*ALFA,3),.01,"°","H","sarma ekseni iki mili ortalar; servis fotoğrafından ≈33°","SR_capraz_govde ile AnaMil_govde eksenleri"),_dv("capraz_oran","çapraz mil / ana mil oranı",-1.0,0,"-","H","çevrimde bir tur; US3745891A kanat kamları 1:1","J_SR_capraz = -J_ana"),_dv("konik_dis","konik dişli diş sayısı",ZD,0,"-","V","fotoğrafta ≈28 dişli bir çark sayıldı; hangi çark olduğu belirsiz","SR_konik_ana, SR_konik_capraz"),
 *[_dv("basinc_"+k,f"{k} kamı en büyük basınç açısı",_r(v["basinc"],1),.5,"°","H","sınır ≤45 (salınan takipçi)","kam_sayi()") for k,v in KAM.items()],*[_dv("egrilik_"+k,f"{k} kamı merkez eğrisi dışbükey en küçük eğrilik yarıçapı",_r(v["disbukey"],1),.5,"mm","H",f"makara yarıçapından büyük olmalı ({RMK if k in 'AB' else RSP})","kam_sayi()") for k,v in KAM.items()]]
BILGI=("Düz taslak mandrenin altına gelince dar kağıt pabucu yükselip kartonu mandrenin alt doğrusuna bastırır, sonra önce A, ardından B kanadı kapanıp kartonu mandrene sarar. "
 "İki kanat, pabucu taşıyan düşey kızaktaki tek eğik pime menteşelidir; her birini yüzen diskten geçen itme çubuğu, kaide altındaki külbütör ve kam kaldırır. "
 "B kamı ana milde, A kamı ana milin sarma eksenine göre aynası olan çapraz mildedir; iki mil konik dişliyle 1:1 ve ters döner. Kanat açısı kızak ve çubuk yüksekliğine birlikte bağlı olduğundan kamlar uzaysal bağlantının çözümünden üretildi. "
 "Kızağı ve tutucu açma pimini ana mildeki ayrı kamlar, ucu yarıklı ayakta gezen külbütörlerle sürer. Mekanizma INST 98.1 çizimi 503-716'dan ölçeklendi (US5324249 ve US3745891 ile aynı ilke); çapraz mil servis fotoğrafında görülür, kanat bağlantısı çıkarımdır. Fazlar, kurslar ve kam ölçüleri tasarım varsayımıdır.")
if __name__=="__main__":
    print("tepe s",S_TEPE,"alfa",ALFA,"BA",BA); print(KAM); th=np.linspace(0,359.5,720)
    for q in (1,-1): f=f_kanat(q,th); print("φ",f.min(),f.max(),"makara yayı",np.radians(np.ptp(f))*FA,"çubuk stroku",np.ptp(kul_ucu(f)[:,2]))
    w=kanat_pimi(b_kanat(1,th),h_pabuc(th)); r=kul_ucu(f_kanat(1,th)); k=(19-r[:,2])/(w[:,2]-r[:,2]); p=r+(w-r)*k[:,None]; print("disk x",p[:,0].min(),p[:,0].max(),"y",p[:,1].min(),p[:,1].max(),"eğim",np.degrees(np.arccos((w-r)[:,2]/L_CUB)).max())
    for k in (KPAB,KPIM): print("kol L",k.L,"fa",k.fa,"ek",k.ek,"x",k.x,"tw",k.tw,"φ",k.f(th).min(),k.f(th).max(),"mak",k.mak(th).min(0),k.mak(th).max(0),"uç t",k.uc(th)[:,0].min(),k.uc(th)[:,0].max())
