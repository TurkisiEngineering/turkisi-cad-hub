"""Kinematik iskelet: ana mil, taretler ve yavaş faz milleri. Bütün modüller buna bağlanır.
Ev konumu θ=0. Her mafsal değeri ev konumunda 0'dır; geometri yasanın θ=0 değerinde çizilir."""
import numpy as np, math
import tasarim as T
from sc import *
C_MIL=Cerceve((*T.st2xy(0,0),T.Z_MIL),(*T.NV,0),(*T.U,0))      # z=û (ana mil), x=t̂ (taretlere), y=ẑ×... = dikey yukarı
def c_mil(s): return C_MIL.oteki((0,0,s))                       # s konumunda, x=t̂, y=yukarı, z=û
assert abs(C_MIL.y[2]-1)<1e-9
def c_taret(k): return Cerceve((*{"M":T.M0,"A":T.A0,"T":T.T0}[k],0),(1,0,0))
def c_ist(merkez,aci,R,z=0):
    """istasyon çerçevesi: orijin merkezden R uzakta, +x taret eksenine, +z yukarı"""
    return Cerceve((*T.yer(merkez,aci,R),z),(-T.cosd(aci),-T.sind(aci),0))
def c_kol(merkez,aci,z=0):
    """taret kolu çerçevesi: orijin taret ekseninde, +x dışa (mandren/kalıp ekseni yönü), +z yukarı"""
    return Cerceve((*merkez,z),(T.cosd(aci),T.sind(aci),0))
def yasa_dugum(y,adim=3.0,durak=24.0):
    """yasanın örnek açıları: geçişler sık, duraklar seyrek"""
    a=[]
    for (p,u),(q,v) in zip(y.g[:-1],y.g[1:]):
        if u!=v: n=max(24,int((q-p)/adim)); a+=list(p+(q-p)*np.arange(n)/n); continue
        h,x=.8,[0.]                                                   # durak: uçlarda sık, ortada seyrek -> eğri geçiş sonunda taşmaz
        while x[-1]+h<(q-p)/2: x.append(x[-1]+h); h=min(durak,h*1.7)
        a+=[p+z for z in x]+[q-z for z in x[:0:-1]] if len(x)>1 else [p,(p+q)/2]
    return np.array(a)
def iskelet(m,sade=True):
    """sade=True: ana mil ve taret göbekleri için küçük yer tutucular (modül denemesi)."""
    m.grup("Kinematik"); m.uzuv("Sase","root",sabit=True); y=T.KAIDE_Y[0]+9.95; m.kutu("Sase_etiket",(-90,90),(y-1.5,y),(-T.KAIDE_KALINLIK-52,-T.KAIDE_KALINLIK-12)); m.renk("alu","Sase_etiket"); m.ac("Sase")      # sabit çerçevenin gövdesi: ön kirişteki makine etiketi
    m.uzuv("AnaMil"); m.sil("AnaMil_govde",65,(0,0,-870),(0,0,1),2105,C_MIL); m.donme("J_ana","Sase","AnaMil",(0,0,0),(0,0,1),C_MIL)
    for k,ad in (("M","MandrenTareti"),("A","AgizTareti"),("T","TransferTareti")):
        yon=dict(M=-1,A=1,T=1)[k]; adim=dict(M=T.adimM,A=T.adimA,T=T.adimT)[k]; c=c_taret(k)
        m.uzuv("Tasiyici_"+k,"Kinematik"); m.donme("J_tas_"+k,"Sase","Tasiyici_"+k,(0,0,0),(0,0,1),c); m.bagla("J_ana","J_tas_"+k,yon*adim/360)
        m.uzuv(ad); sade and m.sil(ad+"_mil",{"M":80,"A":70,"T":65}[k],(0,0,T.Z_MIL+30),(0,0,1),{"M":330,"A":330,"T":330}[k],c); m.donme("J_"+k,"Tasiyici_"+k,ad,(0,0,0),(0,0,1),c)
    # sapma kamı: ρ = 80 + 51,43·(τ−θ/360)  (mm = derece)
    y=T.Yasa([(T.ENDEKS_BAS,0),(T.ENDEKS_BAS+T.ENDEKS_ACI-1e-6,1)])   # yalnız düğüm üretmek için
    th=np.concatenate([np.arange(0,200,8.),200+160*np.arange(0,80)/80]); r=80+T.adimM*(T.tau(th)-th/360)
    c=c_mil(-940); m.ac("AnaMil"); m.eskiz("yasa_endeks",c); a=np.radians(90-th); m.komut("sketch.spline.fit_point",points=[fl(q) for q in np.stack([r*np.cos(a),r*np.sin(a)],1)],periodic=True); m.komut("sketch.finish")
    m.uzuv("Katir_endeks","Kinematik"); m.kayma("J_katir_endeks","Sase","Katir_endeks",(0,80,0),(0,1,0),c); m.kam_bag("J_ana","J_katir_endeks","yasa_endeks",(0,80,0),0,"Katir_endeks",(0,1,0),c)
    m.bagla("J_katir_endeks","J_M",-1); m.bagla("J_katir_endeks","J_A",T.adimA/T.adimM); m.bagla("J_katir_endeks","J_T",T.adimT/T.adimM)
    for N in (7,5):
        c=Cerceve((0,0,-1100-200*(N==5)),(1,0,0)); m.uzuv(f"Faz{N}","Kinematik"); m.donme(f"J_faz{N}","Sase",f"Faz{N}",(0,0,0),(0,0,1),c); m.bagla("J_ana",f"J_faz{N}",1/N)
    m._fz=0
FAZ_GENLIK=40.0
def yay_takimi(m,on,grup,E,yay,L,Lk,parca,ilk,son,Jsur,oran):
    """çevrimde sıkışan basma yayı: `parca` eşit parçaya bölünür, i. parça yayın hareketli ucunun i/(parca-1) katı kadar yürür; yay orantılı kısalıp uzar.
    E: çerçeveler (aynı harekette birden çok yay), z ekseni sabit oturmadan hareketli oturmaya. yay: dict(d,D,tur) tel, dış çap, toplam sarım. L: ev boyu, Lk: çevrimdeki en kısa boy.
    ilk/son: sabit ve hareketli oturmayı taşıyan uzuv. Hareketli oturmanın z yönündeki yolu = oran x Jsur. Parçalar arasında tel çapından büyük bir uç aralığı bırakılır; iki parça hiçbir konumda değmez."""
    d,Do,n=yay["d"],yay["D"],yay["tur"]; assert n%parca==0; t=n//parca; Dm=Do-d; p=(Lk-d-.04)/n; assert p>d+.05,(on,"sarımlar kapanıyor",p,d); g=(L-Lk)/(parca-1); ac=math.degrees((d+1.5)/(Dm/2)); ad=[]
    for i in range(parca):
        u=ilk if i==0 else son if i==parca-1 else f"{on}_sarim{i+1}"
        if 0<i<parca-1: m.uzuv(u,grup); m.kayma(f"J_{on}_{i+1}",ilk,u,(0,0,i*(t*p+g)),(0,0,1),E[0]); m.bagla(Jsur,f"J_{on}_{i+1}",oran*i/(parca-1))
        else: m.ac(u)
        for j,e in enumerate(E): b=f"{on}{j+1 if len(E)>1 else ''}_s{i+1}"; m.komut("solid.coil",base=fl(e.p((0,0,d/2+.02+i*(t*p+g)))),axis=fl(e.z),diameter=float(Dm),section_size=float(d),section="circular",revolutions=round(t-ac/360,5),pitch=float(p),**m._op(b,"new",None)); ad.append(b)
    return ad
def faz_yasa(m,ad,N,k_ev,f=None):
    """N çevrimlik yasa T.Y[ad]'i (0..1) i. uzuv için sürer. k_ev[i]: i. uzuvun ev konumunda yasanın başvuru istasyonundan bu yana geçen çevrim.
    Döner: gizli sürgü mafsal adları; değer = FAZ_GENLIK·(yasa(θ+360k)-yasa(360k)) mm. Asıl mafsala m.bagla(ad_i, J, strok/FAZ_GENLIK).
    f: isteğe bağlı doğrusal olmayan dönüşüm (0..1 -> 0..1, dizi kabul eder), ör. makara kalkışından kol açısına."""
    y0=T.Y[ad]; assert y0.p==360*N; f=f or (lambda q:q)
    class _y:
        g=y0.g
        def __call__(s,th): return np.asarray(f(y0(th)),float)
    y=_y(); m._fz+=1; c=Cerceve((0,0,-1100-200*(N==5)-6*m._fz),(1,0,0)); th=yasa_dugum(y); r=70+FAZ_GENLIK*y(th); a=np.radians(-th/N)
    m.ac(f"Faz{N}"); m.eskiz("yasa_"+ad,c); m.komut("sketch.spline.fit_point",points=[fl(q) for q in np.stack([r*np.cos(a),r*np.sin(a)],1)],periodic=True); m.komut("sketch.finish"); J=[]
    for i,k in enumerate(k_ev):
        al=math.radians(-360/N*k); u=(math.cos(al),math.sin(al),0); r0=70+FAZ_GENLIK*float(y(360.*k)); n=f"Katir_{ad}_{i}"
        m.uzuv(n,"Kinematik"); m.kayma("J_"+n,"Sase",n,(r0*u[0],r0*u[1],0),u,c); m.kam_bag(f"J_faz{N}","J_"+n,"yasa_"+ad,(r0*u[0],r0*u[1],0),0,n,u,c); J.append("J_"+n)
    return J
def ist_mil(m,ad,c,z0,z1,cap,grup="root"):
    """istasyonun 1:1 dikey mili (saatin tersi, ψ=+θ): uzuv Mil_<ad>, mafsal J_mil_<ad>"""
    n="Mil_"+ad; m.uzuv(n,grup); m.sil(n+"_govde",cap,(0,0,z0),(0,0,1),z1-z0,c); m.donme("J_mil_"+ad,"Sase",n,(0,0,0),(0,0,1),c); m.bagla("J_ana","J_mil_"+ad,1); return n
def plaka_kam(m,ad,c,rho,yon_aci,r_makara,kalinlik,delik,donus=1,N=240):
    """c düzleminde (z=kam ekseni, kalınlık +z), öteleme takipçili dış kam gövdesi. rho(θ): makara merkezi uzaklığı. Eskiz adı döner"""
    M,Pr=kam_oteleme(rho,yon_aci,donus,r_makara,N); return m.egri_profil(ad,c,Pr,kalinlik,delikler=[(0,0,delik)] if delik else ()),M
