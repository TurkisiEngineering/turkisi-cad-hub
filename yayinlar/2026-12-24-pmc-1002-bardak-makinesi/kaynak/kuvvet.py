"""Yaylı kam izleyicileri: makarayı kamda tutmak için gereken kuvvet ve yayların buna yetip yetmediği.
Eşdeğer kütle, hareket ve ağırlık modelin kendi ağından ve motion.export konumlarından alınır; yay ölçüleri yay tablosundan (YAYLAR).
Bir serbestlik dereceli her izleyici takımında x yayın sıkışmasıdır. Kamın x yönündeki kuvveti = M(x)·x¨ + ½·M'(x)·x'² + V'(x) + F_yay(x); sıfırın altına inerse makara kamdan ayrılır.
Kullanım: python kuvvet.py ag.glb hareket.json cikti.json   (cikti.json hesaplar.py ve kinematik kanıtı için)
Sarma kanatlarında iki giriş vardır (kol açısı ve kızak yüksekliği); orada her uzvun ivmesi modelin kendi konumlarından, kuvvet dağılımı sarma.py'deki uzaysal bağlantının türevlerinden bulunur (sanal iş)."""
import sys,json,math,re; import numpy as np, trimesh; import denetim as D, atalet as A, tasarim as T
from scipy.signal import savgol_filter
G=9.81; GMOD=81500.0; TAU=870.0                              # MPa: Cr-Si yay teli, sonsuz ömür için ≈0,45·Rm (V)
class Hareket:
    def __init__(s,ag,har):
        ad,M=D.pozlar(har); s.ix={a.split("/")[-1]:i for i,a in enumerate(ad)}; s.Q=M@np.linalg.inv(M[0])[None]; s.U={}; sc=trimesh.load(ag,process=False)
        for n,u,v,f in D.aglar(ag):
            c=getattr(getattr(sc.geometry[sc.graph.get(n)[1]].visual,"material",None),"baseColorFactor",None); ro=7.2 if n.startswith(A.CELIK) else 7.85 if re.search(r"yay",n) else A.yogunluk(c) if c is not None else 7.85
            m=trimesh.Trimesh(v,f,process=False); m.density=ro*1e-6; p=m.mass_properties; s.U.setdefault(u.split("/")[-1],[]).append((float(p["mass"]),np.array(p["center_mass"]),np.array(p["inertia"])))
    def kutle(s,u):
        L=s.U[u]; m=sum(x[0] for x in L); c=sum(x[0]*x[1] for x in L)/m; return m,c,sum(I+a*(((k-c)@(k-c))*np.eye(3)-np.outer(k-c,k-c)) for a,k,I in L)
    def poz(s,u,ref=None):
        q=s.Q[:361,s.ix[u]]; return q if ref is None else np.linalg.inv(s.Q[:361,s.ix[ref]])@q
def turev(x,k,per):
    """k. türev (rad), 1° örnekli; per: 360° dönemli"""
    f=x[-1]-x[0]; y=np.concatenate([x[:-1]+j*f for j in range(3)]) if per else x; d=savgol_filter(y,7,4,deriv=k,delta=math.radians(1),axis=0); return d[360:721] if per else d
def takim(m,uzuvlar,yay_uzuv,yon=(0,0,1),ref=None,per=True,ek=(),x=None):
    """uzuvlar: çevrimle hareket eden parçalar; yon: yayın sıkışma yönü (dünya) ya da x: yayın sıkışması (θ=0..360). ek: yayla birlikte yürüyen ek kütle (yayın 1/3'ü), kg"""
    q=m.poz(yay_uzuv,ref); c0=m.kutle(yay_uzuv)[1]; u=np.asarray(yon,float); u/=np.linalg.norm(u); p=q[:,:3,:3]@c0+q[:,:3,3]; x=(p-c0)@u if x is None else np.asarray(x,float)[:361]; x=x-x.min(); x1,x2=turev(x,1,per),turev(x,2,per); T2=np.zeros(len(x)); Vg=np.zeros(len(x))
    for o in uzuvlar:
        ma,c,I=m.kutle(o); qq=m.poz(o,ref); r=qq[:,:3,:3]@c+qq[:,:3,3]; v=turev(r,1,per); R1=turev(qq[:,:3,:3].reshape(len(x),9),1,per).reshape(-1,3,3); W=R1@qq[:,:3,:3].transpose(0,2,1); w=np.stack([W[:,2,1],W[:,0,2],W[:,1,0]],1); Iw=qq[:,:3,:3]@I@qq[:,:3,:3].transpose(0,2,1)
        T2+=ma*(v**2).sum(1)+np.einsum("ni,nij,nj->n",w,Iw,w); Vg+=ma*G*(r[:,2]-r[0,2])*1e-3
    for ma in ek: T2+=ma*x1**2
    i=np.abs(x1)>.35*np.abs(x1).max(); P=np.polyfit(x[i],(T2/np.where(x1==0,1,x1)**2)[i],2); Pv=np.polyfit(x[i],Vg[i],2)*1e3; M_=np.polyval(P,x); dM=np.polyval(np.polyder(P),x); g=np.polyval(np.polyder(Pv),x)       # kg, kg/mm, N
    return dict(x=x,M=float(M_.max()),strok=float(np.ptp(x)),q=lambda n:((M_*x2+.5*dM*x1**2)*(n*2*math.pi/60)**2*1e-3+g))
def ivme(m,o,p,n):
    """uzva bağlı noktanın (ev konumu, dünya) konumu ve ivmesi, m/s²"""
    q=m.poz(o); r=q[:,:3,:3]@p+q[:,:3,3]; return r,turev(r,2,True)*(n*2*math.pi/60)**2*1e-3
def kanat_kolu(m,n,ad,x):
    """sarma kanadı: kamın çekme çubuğu yönündeki kuvveti (x: yayın sıkışması) ve kanat takımının kızağa verdiği düşey kuvvet, sanal işle. Kol açısı f ve kızak h bağımsız iki giriştir"""
    import sarma as S; k=1 if ad=="B" else -1; A_=np.array([1,k,1.]); th=np.arange(361.); f=S.f_kanat(k,th); h=S.h_pabuc(th); b=S.b_kanat(k,th); e=1e-3; rd=math.radians(1); w=n*2*math.pi/60
    dfb=(S.kul_acisi(S.kanat_pimi(b+e,h))-S.kul_acisi(S.kanat_pimi(b-e,h)))/(2*e); dfh=(S.kul_acisi(S.kanat_pimi(b,h+e))-S.kul_acisi(S.kanat_pimi(b,h-e)))/(2*e); bf,bh=1/dfb,-dfh/dfb*rd          # ∂b/∂f (rad/rad), ∂b/∂h (rad/mm)
    dun=lambda v:np.einsum("ij,...j->...i",S.C0.R,v*A_); ez=np.array([0,0,1.]); qf=np.zeros(361); qh=np.zeros(361)
    kd=lambda o:(m.poz(o),m.kutle(o)); Iw=lambda q,I:q[:,:3,:3]@I@q[:,:3,:3].transpose(0,2,1)
    def acisal(o,eks):
        """eksen çevresindeki ivme torku, N·mm: d(Iω)/dt"""
        q,(ma,c,I)=kd(o); R1=turev(q[:,:3,:3].reshape(361,9),1,True).reshape(-1,3,3); W=R1@q[:,:3,:3].transpose(0,2,1); om=np.stack([W[:,2,1],W[:,0,2],W[:,1,0]],1); L=np.einsum("nij,nj->ni",Iw(q,I),om); return (turev(L,1,True)@eks)*w*w*1e-3
    def ekle(ma,o,p,vf,vh):
        nonlocal qf,qh; r,a=ivme(m,o,p,n); a=a+ez*G; qf=qf+ma*(a*vf(r)).sum(1); qh=qh+ma*(a*vh(r)).sum(1)       # N·mm/rad ; N
    ek_=dun(S.EK)*k; nu=dun(np.cross(S.MT,(0,0,1.)))*-k; pv=S.C0.p(S.P_KUL*A_)
    # yön denetimi: açı artınca nokta yukarı/dışa gitmeli
    kol="SR_Kul"+ad+":1"; ma,c,_=m.kutle(kol); u_=np.cross(nu,dun(S.MT)); nu=nu if u_[2]>0 else -nu; yk=lambda r:np.cross(nu,r-pv); sf=lambda r:np.zeros_like(r); ekle(ma,kol,c,yk,sf); qf=qf+acisal(kol,nu); kr="SR_Kure"+ad+":1"; ma,c,_=m.kutle(kr); ekle(ma,kr,c,yk,sf)
    kn="SR_Kanat"+ad+":1"; ma,c,_=m.kutle(kn); u_=np.cross(ek_,dun(S.EY)); ek_=ek_ if u_[2]>0 else -ek_; H=np.array([S.C0.p(np.array([S.XC,0,S.ZH+z])) for z in h]); yn=lambda r:np.cross(ek_,r-H)
    ekle(ma,kn,c,lambda r:yn(r)*bf[:,None],lambda r:yn(r)*bh[:,None]+ez); t=acisal(kn,ek_); qf=qf+t*bf; qh=qh+t*bh
    cb="SR_Cubuk"+ad+":1"; ma,c,_=m.kutle(cb); R0=S.C0.p(S.kul_ucu(f[0])[0]*A_); W0=S.C0.p(S.kanat_pimi(b[0],h[0])[0]*A_)                        # çubuk: uçlarda 1/6, ortada 4/6
    for t_,o_ in ((0,1/6),(.5,4/6),(1,1/6)):
        Rr=ivme(m,cb,R0,n)[0]; Ww=ivme(m,cb,W0,n)[0]; ekle(ma*o_,cb,(1-t_)*R0+t_*W0,lambda r:(1-t_)*np.cross(nu,Rr-pv)+t_*yn(Ww)*bf[:,None],lambda r:t_*(yn(Ww)*bh[:,None]+ez))
    x1=S.RC*np.cos(np.radians(f)); ck="SR_Cekme"+ad+":1"                                                                          # dx/df = RC·cos f
    ma,c,_=m.kutle(ck); r,a=ivme(m,ck,c,n); return qf/x1+ma*(a[:,2]+G),qh
def yay_olc(yay,F): d,Dm=yay["d"],yay["D"]-yay["d"]; c=Dm/d; return 8*F*Dm/(math.pi*d**3)*((4*c-1)/(4*c-4)+.615/c)
def yay_hiz(yay): return GMOD*yay["d"]**4/(8*(yay["D"]-yay["d"])**3*yay["na"])
def yay_kutle(yay): return math.pi*(yay["D"]-yay["d"])*(yay["na"]+2)*math.pi*yay["d"]**2/4*7.85e-6
def yeter(ger,x,yay,pay=1.10,on=None):
    """ger: her θ'da bütün yayların birlikte vermesi gereken kuvvet, N. Önyük: %10 payla teması koruyan en küçük değer, yay başına en az 50 N"""
    a=yay["adet"]; k=yay_hiz(yay)*a; F0=max(50.*a,float((ger*np.where(ger>0,pay,1)-k*x).max())); Fm=F0+k*float(np.ptp(x)); tau=yay_olc(yay,Fm/a); i=int(ger.argmax())
    return dict(gereken_N=round(float(ger.max())),teta=i,yay_hizi=round(k/a,1),onyuk_N=round(F0/a),en_buyuk_N=round(Fm/a),kayma=round(tau),en_az_temas_N=round(float((F0+k*x-ger).min())),uygun=bool(tau<=TAU))
def yaylar():
    """bütün çevrimde sıkışan yaylar: tel, dış çap, etkin sarım, adet. Sarım ölçüleri modüllerden"""
    import isitma as I,sarma as S,besleme as B,agiz_istasyon as A
    y=lambda d,D_,na,adet=1:dict(d=d,D=D_,na=na,adet=adet); z=lambda q,adet=1:dict(d=q["d"],D=q["D"],na=q["na"],adet=adet)
    return {"DI":y(I.YAY_TEL,I.YAY_D+I.YAY_TEL,I.YAY_N-1,2),"DS":y(7.0,38.1,9,2),"KA":z(S.YAY_KANAT),"KB":z(S.YAY_KANAT),"KI":z(S.YAY_KIZAK,3),"SP":z(S.YAY_PIM),"BP":z(B.YAY_PIM,2),"IS":y(3.5,28.0,4,2),"SE":y(3.6,34.1,4),"KS":y(5.0,29.5,9),"MM":y(4.0,44.0,3.5),"IT":y(3.5,38.0,4),"YG":z(A.YAY_YG),"TU":y(2.286,15.875,10,2)}
def hesap(m,hizlar=(300,330)):
    import agiz_istasyon as A; Y=yaylar(); L=[]; Z=(0,0,1); u3=lambda y:(y["adet"]*yay_kutle(y)/3,); th=np.arange(361.)
    def ek(ad,kod,ger,x,M): L.append((ad,Y[kod],ger,np.asarray(x,float),M))
    def tk(ad,kod,*a,**k): t=takim(m,*a,ek=u3(Y[kod]),**k); ek(ad,kod,lambda n:-t["q"](n),t["x"],t["M"])
    for k,ya in (("DI","di"),("DI1","di1")):
        d=m.poz(k+"_kizak:1")[:,:3,3]; j=int(np.linalg.norm(d-d[0],axis=1).argmax()); fw=d[j]-d[0]; fw/=np.linalg.norm(fw); sg=np.sign(np.corrcoef(d@fw,T.Y[ya](th))[0,1]); tk({"DI":"dip ısıtma kızağı","DI1":"ön dip ısıtma kızağı"}[k],"DI",[k+"_kizak:1"],k+"_kizak:1",-sg*fw)
    # dip son işlem: yay iki kızağın arasında; 1. kızağı geri, 2. kızağı ileri iter
    d1,d2=[m.poz(k)[:,:3,3] for k in DS_KIZAK]; j=int(np.linalg.norm(d1-d1[0],axis=1).argmax()); fw=d1[j]-d1[0]; fw/=np.linalg.norm(fw); sg=np.sign(np.corrcoef(d1@fw,T.Y["ds1"](th))[0,1]); fw*=sg; x1,x2=d1@fw,d2@fw
    def yol(k): c0=m.kutle(k)[1]; q=m.poz(k); s=(q[:,:3,:3]@c0+q[:,:3,3]-c0)@fw; return s-s[0]
    pay={k:[float(np.ptp(yol(k)-(x-x[0]))) for x in (x1,x2)] for k in m.U if k.startswith("DS_")}; m1=sum(m.kutle(k)[0] for k,(a_,b_) in pay.items() if a_<.6); m2=sum(m.kutle(k)[0] for k,(a_,b_) in pay.items() if b_<.6 and a_>=.6); print("DS kütleleri",round(m1,2),round(m2,2)); xr=(x2-x1).max()-(x2-x1); a=lambda x,n:turev(x,2,True)*(n*2*math.pi/60)**2*1e-3
    ek("dip son işlem, iki kızak arası","DS",lambda n:np.maximum(-m1*a(x1,n),m2*a(x2,n)),xr,m1+m2)
    QH={n:0 for n in hizlar}
    for ad,kod in (("A","KA"),("B","KB")):
        z=m.poz("SR_Cekme"+ad+":1")[:,2,3]; x=z-z.min(); c={}; sm=u3(Y[kod])[0]; az=lambda n,z=z:turev(z,2,True)*(n*2*math.pi/60)**2*1e-3
        f=lambda n,ad=ad,x=x,az=az,sm=sm:-(kanat_kolu(m,n,ad,x)[0]+sm*az(n)); ek(f"sarma kanadı {ad}",kod,f,x,None)
    t=takim(m,["SR_KagitKizagi:1","SR_KulPabuc:1"],"SR_KagitKizagi:1",ek=u3(Y["KI"])); ek("kağıt pabucu kızağı (kanatlarla)","KI",lambda n:-(t["q"](n)+sum(kanat_kolu(m,n,a_,None)[1] for a_ in "AB")),t["x"],t["M"])
    tk("sarma açma pimi","SP",["SR_AcmaPimi:1","SR_KulPim:1"],"SR_AcmaPimi:1"); tk("besleme açma pimi","BP",["BS_pim_kizak:1","BS_pim_cubuk:1","BS_pim_kol:1"],"BS_pim_kizak:1")
    for i in (1,2): k=f"BS_is{i}"; tk(f"taslak ısıtıcısı {i}","IS",[k+"_kizak:1",k+"_cubuk:1",k+"_kol:1"],k+"_kizak:1")
    tk("kıskaç segmanı","SE",["MT_segman:1","MT_biyel:1","MT_kulbutor:1"],"MT_segman:1")
    def tarette(ad,kod,on,taret,mer,ek_=(),dik=False):
        """taretle dönen izleyici: 7 kopya, aynı yasanın 7 çevrimini birlikte gösterir; en çok kuvvet isteyen kopya alınır"""
        B=[]
        for i in range(1,8):
            u=f"{on}:{i}"
            if u not in m.U: continue
            q=m.poz(u,taret); st=np.abs(q[:,:3,3]-q[0,:3,3]).max()
            if st<1: continue
            c0=m.kutle(u)[1]; y=Z if dik else np.array([*(c0[:2]-np.asarray(mer)[:2]),0]); t=takim(m,[u]+[f"{e}:{i}" for e in ek_],u,y,ref=taret,per=False,ek=u3(Y[kod])); B.append((float((-t["q"](300)).max()),t))
        t=max(B,key=lambda q:q[0])[1]; ek(ad,kod,lambda n:-t["q"](n),t["x"],t["M"])
    tarette("dikiş kıskacı","KS","MT_kiskac","MandrenTareti:1",T.M0,dik=True); tarette("mandren mili (geri yayı)","MM","MT_mil","MandrenTareti:1",T.M0,("MT_eksantrik",)); tarette("ağız kalıbı iticisi","IT","AT_itici","AgizTareti:1",T.A0)
    tk("tampon-yağlama kolu","YG",["AI_YG_kizak:1","AI_YG_biyel:1","AI_YG_kol:1","AI_YG_kartus:1","AI_YG_kartus_cubuk:1"],"AI_YG_kol:1",x=A.kartus_boyu(th))
    tarette("transfer tutucusu sürgüsü","TU","TT_surgu","TransferTareti:1",T.T0,dik=True); R=[]
    for ad,y,ger,x,M in L:
        s={n:yeter(ger(n),x,y) for n in hizlar}; b=next((n for n in range(700,40,-5) if yeter(ger(n),x,y)["uygun"]),None)
        R.append(dict(izleyici=ad,adet=y["adet"],tel=y["d"],dis_cap=y["D"],etkin_sarim=y["na"],strok=round(float(np.ptp(x)),2),kutle=None if M is None else round(M,2),hiz={str(n):v for n,v in s.items()},sinir_hiz=b)); print(R[-1])
    return R
DS_KIZAK=("DS_kizak1:1","DS_kizak2:1")
if __name__=="__main__":
    sys.path[:0]=[".","modul"]; m=Hareket(*sys.argv[1:3])
    R=hesap(m); json.dump(R,open(sys.argv[3],"w",encoding="utf-8"),ensure_ascii=False,indent=1); print("yetersiz (300):",[r["izleyici"] for r in R if not r["hiz"]["300"]["uygun"]],"en düşük sınır",min(r["sinir_hiz"] or 0 for r in R))
