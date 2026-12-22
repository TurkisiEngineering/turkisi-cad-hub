"""opus56-mechanical-automation: kuvvet, tork, güç ve dayanım hesabı (analitik hesap, CAD ölçümü DEĞİL).
Kinematik yalnız kinematik.py / kamlar.py dosyalarından gelir. Birimler: mm, N, N·m, kg, s.
Çalıştır: python hesap/guc.py  ->  raporlar/KUVVET_GUC.md, raporlar/ana_mil_torku.png"""
import sys, os
BU=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,BU); sys.dont_write_bytecode=True
from kinematik import *
from kamlar import kam,KAM
from scipy.interpolate import CubicSpline
RAP=os.path.join(os.path.dirname(BU),"raporlar"); os.makedirs(RAP,exist_ok=True)
N=7200; TH=np.arange(N)*360/N; W=OMEGA; gr=9.81; ORT=lambda x:float(np.sqrt(np.mean(np.asarray(x)**2)))
tan=lambda d:np.tan(np.radians(d))
# ============================== VARSAYIMLAR (mühendislik tahmini, elle değişir) ==============================
V=dict(
 # çıkışa indirgenmiş kütleler [kg] (kol eylemsizliği payı dahil)
 m_kaldirma=3.7, m_kavrayici=0.6, J_robot=0.012, m_kremayer=0.55, m_platen=2.7, m_kaldirici=0.8, m_itici=0.9, m_magazin=0.9, m_burc=0.6, m_pres=1.5,
 # çıkıştaki kızak sürtünmesi [N]
 s_kaldirma=8, s_kavrayici=4, s_salinim=10, s_platen=8, s_kaldirici=3, s_itici=6, s_magazin=8, s_burc=4, s_pres=10,
 eta_kol=0.88,            # kol yatağı + uç kızağı/yarık verimi
 mu=0.10,                 # pim sürtünme katsayısı (gresli çelik/bronz)
 F_nom=1500., x_gecme=15.,# pres
 F_platen=60., x_platen=5.,# S3 zımba + S5 prob, strokun son 5 mm'si
 F_cene=60., eta_cene=0.60, k_kav=3.0, # kavrayıcı: çene başına 60 N, iki eğik yarığın verimi, yay katsayısı
 T_bos=0.6, mu_makara=0.01,# ana mil yatak+keçe boşta torku [N·m], makara yuvarlanma+iğne yatak eşdeğeri
 eta_duz=0.97, eta_kayis=0.96, eta_red=0.94, eta_capraz=0.80,
 T_tabla_sur=0.30,        # tabla yatağı sürtünmesi [N·m]
 n_motor=1350., i_red=7.5, i_kayis=2.0, i_duz=3.0,
 x_disli=-185., x_kasnak=-254.5, x_red=-225.,  # dişli ve kasnak ortası: kurulum/a12_tahrik.py ; x_red: redüktör çıkış yatağı (tahmin)
 x_kasnak_8m=-260.,       # 30 mm HTD8M kasnak ortası (tahmin: redüktör burnu x=-238 önünde pay bırakır)
 N_min=40., pay=1.3)      # temas için en küçük makara kuvveti ve ayırıcı kuvvet payı
# Robot dönen ataleti: kurulum/a21, a22, a23 betiklerindeki ölçülerle voksel toplamı (mühendislik tahmini, CAD ölçümü değil). t teğetsel, r radyal.
def robot_ataleti():
    R=RR; St,Al=7.85e-6,2.70e-6; ap=p['workpiece_diameter']/2/sn(60); k_=lambda *q:(*q,0); s_=lambda t,r,D,z0,z1:(t-D/2,t+D/2,r-D/2,r+D/2,z0,z1,D)
    G=dict(kolon=(St,[s_(0,0,25,218,440)],[s_(0,0,13,217,441),k_(-3.2,3.2,-14,14,412,441)]),
     kol_ve_kapak=(Al,[s_(0,0,46,410,440),k_(-16,16,12,96,416,433),k_(-46,46,R-21,R+27,416,433),k_(-9,9,21,32,412,438)],[s_(0,0,25,409,441),k_(-6.3,6.3,11,96,420,430),k_(-30,30,R-17,R+15,420,430),k_(-47,47,R-12.1,R+2.1,418,420),k_(-47,47,R-9.1,R-.9,415,419),k_(-1,1,11,33,409,441)]),
     cubuklar=(St,[s_(0,0,12,191,434),k_(-6,6,14,R-14,420.2,429.5),k_(-29,29,R-16.5,R+3,420.2,429.5),k_(-2.9,2.9,-13,12,419,434)],[]),
     pinyon=(St,[s_(0,0,48,337,353),s_(0,0,40,334,357)],[s_(0,0,25,330,360)]),parca=(St,[s_(0,R,40,380,400)],[s_(0,R,20,379,401)]))
    for i,g in enumerate((-1,1)):
        b=lambda t0,t1,*q:k_(*sorted((g*t0,g*t1)),*q); G[f'cene{i+1}']=(St,[b(5,41,R-14,R+14,404,415.8),b(5,41,R-8.95,R-1.05,415,418.5),b(5,41,R-11.95,R+1.95,418.1,419.9),b(ap-8,ap+8,R-14,R+14,391.5,404.5),s_(g*12,R-4,5,415.8,429.3)],[b(ap-8,ap,R-6.93,R+6.93,391,404)])
    son={}
    for ad,(ro,art,eks) in G.items():
        ax=[]; dv=1.
        for i,h in enumerate((1.,1.,.5)): lo,hi=min(q[2*i] for q in art),max(q[2*i+1] for q in art); m=int(np.ceil((hi-lo)/h)); dv*=(hi-lo)/m; ax.append(lo+(np.arange(m)+.5)*(hi-lo)/m)
        t,r,z=np.meshgrid(*ax,indexing='ij',sparse=True); ic=lambda q:(z>=q[4])&(z<=q[5])&(np.hypot(t-(q[0]+q[1])/2,r-(q[2]+q[3])/2)<=q[6]/2 if q[6] else (t>=q[0])&(t<=q[1])&(r>=q[2])&(r<=q[3]))
        o=np.zeros((t.size,r.size,z.size),bool)
        for q in art: o|=ic(q)
        for q in eks: o&=~ic(q)
        son[ad]=(float(o.sum()*dv*ro),float((o*(t*t+r*r)).sum()*dv*ro*1e-6))
    return son
ROB=robot_ataleti(); J_rob=sum(q[1] for q in ROB.values()); m_rob=sum(q[0] for q in ROB.values())    # V['J_robot'] bu değere yaklaşık %25 pay (cıvata, yay, malzeme) eklenmiş halidir
assert J_rob<=V['J_robot']
E=210000.; Re=370.; Rm=630.; YET=[]          # YET: yetersiz bulunanlar
def kontrol(ad,deger,sinir,birim,oneri="",kucuk=True):
    ok=(deger<=sinir) if kucuk else (deger>=sinir)
    if not ok: YET.append(f"{ad}: {deger:.3g} {birim} (sınır {sinir:.3g} {birim}). {oneri}")
    oran=deger/sinir if kucuk else sinir/deger
    return "**YETERSİZ**" if not ok else ("yeterli, sınırda" if oran>.95 else "yeterli")
# ============================== PRES ZİNCİRİ ==============================
_ps=np.linspace(0,G_pr,601); _d=[pres(x) for x in _ps]
_tip=CubicSpline(_ps,[q['tip'] for q in _d]); _al=CubicSpline(_ps,[q['al'] for q in _d])
def F_pres(x):   # x: koçun alt konuma kalan yolu
    return np.clip(V['F_nom']*(V['x_gecme']-x)/V['x_gecme'],0,V['F_nom'])
RHO=np.degrees(2*V['mu']*6/TL)               # toggle kolunun iki pim sürtünme dairesinden gelen açı kayması
eta_t=lambda al:0.92*tan(al)/tan(al+RHO)       # 0,92: çan kolu, manivela ve koç kızağı
# ============================== KAM ÇIKIŞLARI ==============================
l0=-np.degrees(np.arcsin(25/Lk))
CIK=dict( # g (derece) -> çıkış yolu [mm], ARTI = kamın makarayı ittiği yön
 kaldirma=lambda g:Lk*(sn(l0+g)-sn(l0)), kavrayici=lambda g:Lk*(sn(l0+g)-sn(l0)),
 salinim=lambda g:H_sw*(sn(-G_sw/2+g)+sn(G_sw/2)), platen=lambda g:Lk*(sn(-G_pl/2+g)+sn(G_pl/2)),
 kaldirici=lambda g:L_ej*(sn(-G_ej/2+g)+sn(G_ej/2)), itici=lambda g:H_ep*(sn(-G_ep/2+g)+sn(G_ep/2)),
 burc=lambda g:H_bu*(sn(G_bu/2+g)-sn(G_bu/2))+S_bu, magazin=lambda g:H_mg*(sn(G_mg/2+g)-sn(G_mg/2))+S_mg,
 pres=lambda g:Z_tip1+p['press_stroke']-_tip(np.clip(g,0,G_pr)))
KX=dict(kaldirma=228,salinim=183,kavrayici=200,platen=12,pres=-87,kaldirici=38,itici=148,magazin=262,burc=-38)
KCX=dict(kaldirma=240,salinim=170,kavrayici=213.1,platen=0,pres=-100,kaldirici=50,itici=148,magazin=262,burc=-50)
OTE=('itici','magazin'); TR=dict(kaldirma="Kaldırma",salinim="Salınım",kavrayici="Kavrayıcı",platen="Üst platform",pres="Pres",kaldirici="Tahliye kaldırıcı",itici="Tahliye itici",magazin="Parça ayırıcı",burc="Burç itici",cenevre="Cenevre tabla")
def turev(f): return np.gradient(np.r_[f[-3:],f,f[:3]],2*np.pi/N)[3:-3]
def kavr_yay(u): return V['F0_kav']+V['k_kav']*u
V['F0_kav']=np.ceil(2*V['F_cene']*p['gripper_stroke']/GR/V['eta_cene']/5)*5
def kur(ad):
    r=kam(ad); g=r['g']; f=CIK[ad]; a=1.0 if ad in OTE else A
    g_rad=g if ad in OTE else g*D2R
    if ad in OTE:   # öteleme takipçisi: g doğrudan mm; kol açısı ayak yolundan
        G=G_ep if ad=='itici' else G_mg; H=(H_ep if ad=='itici' else H_mg)/H_fl
        x=(g-g.min())*H; dxds=np.full(N,H); s=g-g.min(); s1,s2=r['g1'],r['g2']
    else:
        h=1e-3; x=f(g); lo,hi=g.min(),g.max(); gg=np.clip(g,lo+h,hi-h)
        dxds=(f(gg+h)-f(gg-h))/(2*h*D2R)/A; s=A*(g-lo)*D2R; s1,s2=A*r['g1']*D2R,A*r['g2']*D2R
    x1=dxds*s1; x2=turev(x1)
    acc=x2*W*W/1000                                      # m/s²
    return dict(r=r,x=x,x1=x1,x2=x2,acc=acc,hiz=x1*W/1000,s=s,s1=s1,dxds=dxds,cosf=np.cos(np.radians(r['phi'])),y=np.sign(np.where(np.abs(s1)>1e-9,s1,0)))
K={ad:kur(ad) for ad in KAM}
z_rob=K['kaldirma']['x']; u_kav=np.maximum(K['kavrayici']['x']-z_rob,0); ACIK=u_kav>0.02
# ---- çıkıştaki korunumlu + süreç kuvveti (artı = makarayı kama bastırır) ----
def cikis_kuvveti(ad):
    k=K[ad]; a=k['acc']
    if ad=='kaldirma': return V['m_kaldirma']*(gr+a)-np.where(ACIK,kavr_yay(u_kav),0)
    if ad=='kavrayici':return V['m_kavrayici']*a+np.where(ACIK,kavr_yay(u_kav)+V['m_kavrayici']*gr,0)
    if ad=='salinim':  return (V['J_robot']/(RP/1000)**2+V['m_kremayer'])*a
    if ad=='platen':   return V['m_platen']*(a-gr)+np.where(k['y']>=0,np.clip((k['x']-(S_pl-V['x_platen']))/V['x_platen'],0,1)*V['F_platen'],0)
    if ad=='kaldirici':return V['m_kaldirici']*(gr+a)
    if ad=='pres':     return V['m_pres']*(a-gr)+np.where((k['y']>0)|((k['x']>34.999)),F_pres(35-k['x']),0)
    return V['m_'+ad]*a
def cozum(ad,F0,ks):
    k=K[ad]; Fq=cikis_kuvveti(ad)*k['dxds']; Fy=F0+ks*k['s']; top=Fq+Fy
    if ad=='pres':
        al=_al(np.clip(k['r']['g'],0,G_pr)); surec=np.where(k['y']>0,F_pres(35-k['x']),0)*k['dxds']
        kayip=surec*(1/eta_t(al)-1)+(1/V['eta_kol']-1)*np.abs(top-surec)
    else: kayip=(1/V['eta_kol']-1)*np.abs(top)
    sur=V['s_'+ad]*np.abs(k['dxds'])+kayip
    Fc=top+k['y']*sur                                     # makara yolu boyunca kuvvet
    N_=Fc/k['cosf']                                        # kam normal kuvveti
    N_alt=(np.where(Fq<0,V['pay']*Fq,Fq)+Fy-np.where(k['y']>0,0,sur))/k['cosf']   # temas kontrolü (en kötü sürtünme yönü)
    return dict(F0=F0,ks=ks,Fq=Fq,Fy=Fy,N=N_,N_alt=N_alt,T=Fc*k['s1']/1000,T_ideal=top*k['s1']/1000)
def boyut(ad):
    for F0 in np.arange(40,3000,10.):
        c=cozum(ad,F0,F0/40.)                              # ön gerilme uzaması 40 mm varsayımı
        if c['N_alt'].min()>=V['N_min']: return c
C={ad:boyut(ad) for ad in KAM}
# ---- yay telleri: EN 10270-1 SH, tau_izin=0,45 Rm (tipik) ----
def yay(F1,k):
    for d in (1.6,1.8,2.0,2.25,2.5,2.8,3.2,3.6,4.0,4.5,5.0,5.6):
        for D in np.arange(8*d,5*d,-0.5*d):
            Kw=(D/d+.5)/(D/d-.75); tau=8*F1*D*Kw/np.pi/d**3; n=81500*d**4/(8*D**3*k)
            if tau<=0.45*(2220-820*np.log10(d)) and D+d<=36 and 5<=n<=40 and (n+1)*d<=110: return d,D,n,tau
    return None
# ============================== CENEVRE ==============================
al_=2.70e-6; ce=7.85e-6; br=8.8e-6
disk=lambda D,h,ro,d=0:(np.pi/4*(D*D-d*d)*h*ro,np.pi/32*(D**4-d**4)*h*ro*1e-6)   # kg, kg·m²
m_p,J_p=disk(270,15,al_,28); m_del=np.pi/4*50.1**2*15*al_; J_del=6*(m_del*.1**2+m_del*(50.1e-3)**2/8)
gx=np.linspace(-87,87,1741); X_,Y_=np.meshgrid(gx,gx); R_=np.hypot(X_,Y_); mk=(R_<=100*cs(30))&(R_>=27)
for i in range(6):
    f=np.radians(60*i); u=X_*np.cos(f)+Y_*np.sin(f); v=-X_*np.sin(f)+Y_*np.cos(f)
    mk&=~(((u>=49.5)&(np.abs(v)<=8.05))|(np.hypot(u-49.5,v)<=8.05)); f+=np.pi/6
    mk&=~(np.hypot(X_-100*np.cos(f),Y_-100*np.sin(f))<=38.0)
dA=(gx[1]-gx[0])**2; m_c=mk.sum()*dA*12*ce; J_c=(R_[mk]**2).sum()*dA*12*ce*1e-6
JP=dict(tabla_plakasi=(m_p-6*m_del,J_p-J_del),alti_yuva=(1.2,6*(.2*.1**2+.2*(25e-3)**2/2)),
 alti_parca_ve_burc=(6*(18849.56*ce+3204*br),6*(18849.56*ce+3204*br)*(.1**2+(16e-3)**2/2)),cenevre_carki=(m_c,J_c),
 gobek_mil_flans=tuple(np.add.reduce([disk(54,32,ce,45),disk(45,114,ce,24),disk(54,40,ce,45),disk(90,10,ce,24),disk(62,8,ce,45)])))
J_T=sum(v[1] for v in JP.values()); m_T=sum(v[0] for v in JP.values())
_,cw,ca=cenevre(TH-FAZ); C_g=p['geneva_center_distance']; lam=.5; xg=(TH-FAZ)%360; icg=xg<120
l_pim=np.where(icg,C_g*np.sqrt(1+lam**2-2*lam*np.cos(np.radians(np.clip(xg,0,120)-60))),C_g*.866)/1000
T_tab=J_T*ca*W*W+np.where(icg,V['T_tabla_sur'],0); F_pim=np.where(icg,T_tab/l_pim,0)
Tg=T_tab*cw; T_dik=Tg; T_cen=np.where(Tg>0,Tg/V['eta_capraz'],Tg*V['eta_capraz'])+0.10   # 0,10 N·m dik mil boşta
# ============================== ANA MİL TORKU ==============================
T_makara=sum(V['mu_makara']*np.abs(C[a]['N'])*K[a]['r']['R']/1000 for a in KAM)
TK={**{a:C[a]['T'] for a in KAM},'cenevre':T_cen}
T_ana=sum(TK.values())+T_makara+V['T_bos']
i_t=int(np.argmax(T_ana)); Tpk=T_ana[i_t]; Trms=ORT(T_ana); Tort=T_ana.mean(); Tmin=T_ana.min()
eta_top=V['eta_duz']*V['eta_kayis']*V['eta_red']; itop=V['i_red']*V['i_kayis']*V['i_duz']
n_ana=V['n_motor']/itop; P_ort=Tort*W; P_rms=Trms*W; P_pk=Tpk*W
Tm=T_ana/itop/np.where(T_ana>0,eta_top,1/eta_top)
# iç tutarlılık: kam torku = temas kuvvetinin mil etrafındaki momenti ; sanal iş ile aynı olmalı
def temas_momenti(ad):
    r=K[ad]['r']; return C[ad]['N']*(r['c'][0]*r['n'][1]-r['c'][1]*r['n'][0])/1000
tut=max(np.abs(np.abs(temas_momenti(a))-np.abs(C[a]['T'])).max() for a in KAM)
korun=max(abs(np.trapezoid(np.r_[(C[a]['Fy']*K[a]['s1']),0],dx=2*np.pi/N))/1000 for a in KAM)
W_pres=float(np.trapezoid(F_pres(np.linspace(0,15,1001)),np.linspace(0,15,1001)))/1000
# ============================== KİRİŞ ÇÖZÜCÜ (Euler-Bernoulli, çok mesnetli) ==============================
def kiris(mes,yuk_x,yuk,d,L0,L1):
    """yuk: (nyuk, nθ) tek düzlem [N]. -> düğümler, M [N·m], çökme [mm], mesnet tepkileri [N]"""
    X=np.unique(np.round(np.r_[L0,L1,mes,yuk_x],3)); n=len(X); I=np.pi*d**4/64; KK=np.zeros((2*n,2*n)); ke=[]
    for i in range(n-1):
        l=X[i+1]-X[i]; k=E*I/l**3*np.array([[12,6*l,-12,6*l],[6*l,4*l*l,-6*l,2*l*l],[-12,-6*l,12,-6*l],[6*l,2*l*l,-6*l,4*l*l]]); ke.append(k); KK[2*i:2*i+4,2*i:2*i+4]+=k
    F=np.zeros((2*n,yuk.shape[1]))
    for x,q in zip(yuk_x,yuk): F[2*int(np.argmin(abs(X-x)))]+=q
    sab=[2*int(np.argmin(abs(X-x))) for x in mes]; ser=[i for i in range(2*n) if i not in sab]
    U=np.zeros_like(F); U[ser]=np.linalg.solve(KK[np.ix_(ser,ser)],F[ser]); Rk=(KK@U-F)[sab]
    M=np.zeros((n,yuk.shape[1]))
    for i in range(n-1):
        q=ke[i]@U[2*i:2*i+4]; M[i]=-q[1]; M[i+1]=q[3]
    return X,M/1000,U[0::2],Rk
def asme(M,Ta,Tmm,d0=30,nn=2.0,Kf=2.0,Kfs=1.7):
    Se=0.5*Rm*0.8*(1.24*d0**-0.107)*0.897
    return (16*nn/np.pi*np.sqrt(4*(Kf*M*1e3/Se)**2+3*(Kfs*Ta*1e3/Se)**2+3*(Kfs*Tmm*1e3/Re)**2))**(1/3),Se
MES=[-225,-154,120,290]
# ana mile gelen kuvvetler (y,z): kam -N·n ; dişli
Ft_g=T_ana/0.060; Ft_h=T_cen/(45.2548/2000)
yx=[KX[a] for a in KAM]+[V['x_disli'],83.68]
Fy_=np.array([-C[a]['N']*K[a]['r']['n'][0] for a in KAM]+[np.abs(Ft_g)*tan(20),np.abs(Ft_h)*tan(20)/cs(45)])
Fz_=np.array([-C[a]['N']*K[a]['r']['n'][1] for a in KAM]+[-Ft_g,Ft_h])
Xs,My,Uy,Ry=kiris(MES,yx,Fy_,30,-232,302); _,Mz,Uz,Rz=kiris(MES,yx,Fz_,30,-232,302)
Ms=np.hypot(My,Mz); Us=np.hypot(Uy,Uz); Rs=np.hypot(Ry,Rz)
def burulma(x):   # tork x_disli'de girer, sağdaki her kamda ve helis dişlide çıkar
    t=0*TH
    if x<V['x_disli']: return t
    for a in KAM: t=t+(TK[a] if KX[a]>x+1e-6 else 0)
    return t+(T_cen if 83.68>x+1e-6 else 0)
Tx=np.array([burulma(x) for x in Xs])
mil=[]
for i,x in enumerate(Xs):
    a_,m_=(Tx[i].max()-Tx[i].min())/2,abs(Tx[i].max()+Tx[i].min())/2; Kf=1.7 if x in MES else 2.0
    mil.append((x,Ms[i].max(),Tx[i].max(),asme(Ms[i].max(),a_,m_,Kf=Kf)[0],Us[i].max()))
kr=max(mil,key=lambda q:q[3]); Se=asme(1,0,0)[1]
vm_ana=np.sqrt((32*kr[1]*1e3/np.pi/30**3)**2+3*(16*kr[2]*1e3/np.pi/30**3)**2)
# ============================== PRES STATİĞİ ==============================
def statik(psi,F):
    q=pres(psi); kn=q['kn']; top=np.array([0,Z_top]); ram=np.array([0,q['tip']+L_ram])
    al=q['al']; u1_=(kn-top)/TL; u2_=(kn-ram)/TL; e=(q['U']-kn)/np.hypot(*(q['U']-kn))
    ale=al+RHO                                             # pim sürtünmesi dahil etkin açı
    S2=F/cs(al); P_id=np.nan
    s=np.linalg.solve(np.array([u1_,e]).T,-S2*u2_); S1,Pi=s  # S1: üst kol basması, P: diz çekme kolu
    P=Pi*tan(ale)/tan(al)
    rB=q['U']-B; mB=abs(rB[0]*e[1]-rB[1]*e[0]); rh=q['h']-B; er=(q['P1']-q['h'])/Lr; mh=abs(rh[0]*er[1]-rh[1]*er[0])
    R=P*mB/mh; rq=q['P1']-Q; mq=abs(rq[0]*er[1]-rq[1]*er[0]); M=R*mq/1000
    RB=np.hypot(*(-P*e+R*er)); return dict(al=al,S1=S1,S2=S2,P=P,Pi=Pi,R=R,M=M,Nr=M*1000/A/0.92,RB=RB,yan=F*tan(al),x=Z_tip1 and q['tip']-Z_tip1,er=er,e=e)
psi_x=lambda kalan:float(np.interp(-(Z_tip1+kalan),-_tip(_ps),_ps))
MA=[]
for kalan in (35,30,25,20,15,10,5,4,3,2,1,.5,0):
    ps=min(max(psi_x(kalan),1e-3),G_pr-1e-3); q=statik(ps,1000.); dz=-float(_tip(ps,1))/D2R      # mm/rad
    ii=np.argmin(np.abs((35-K['pres']['x'])-kalan)+1e3*(K['pres']['y']<0)) ; g1=K['pres']['r']['g1'][ii]*D2R
    F=float(F_pres(kalan)); MA.append((kalan,q['al'],1000/q['Pi'],1000/q['P'],A/dz,A/dz*eta_t(q['al']),F,F*dz/A/eta_t(q['al']),F*dz*g1/1000/eta_t(q['al'])))
F_asiri=1.25*V['F_nom']
taram=[(float(k),statik(psi_x(k) if 0<k<35 else (G_pr-1e-6 if k==0 else 1e-6),float(F_pres(k)))) for k in np.linspace(0,15,151)]
ust=lambda ad,oran=1:max(abs(q[ad]) for _,q in taram)
en=lambda ad:max(taram,key=lambda q:abs(q[1][ad]))
son=statik(G_pr-1e-6,F_asiri)
# aşırı yükte bütün strokun en kötüsü: tork sınırlayıcı
# ============================== PİVOT MİLLERİ ==============================
def pivot(kume,mes,d,L0,L1,Lb=12.):
    """Mile kuvvet yalnız kol burcundan (KCX) geçer: bileşke + makara kaçıklığının kuvvet çifti. Çiftin kolu 2/3 Lb (burçta üçgen basınç)."""
    xs=[];Fy=[];Fz=[]; ck=2*Lb/3
    for ad in kume:
        k=K[ad]; r=k['r']; n=r['n']; dd=r['d']; f0=C[ad]['N']*n; f1=f0-C[ad]['Fy']*dd; ec=(KX[ad]-KCX[ad])/ck
        Fo=cikis_kuvveti(ad); g=r['g']
        if ad in('kaldirma','kavrayici','kaldirici'): o=np.array([0*Fo,-Fo])
        elif ad=='platen': o=np.array([0*Fo,Fo])
        elif ad in('salinim','burc'): o=np.array([-Fo,0*Fo])
        else:
            Rf=np.abs((C[ad]['N']*k['cosf']-C[ad]['Fy'])*A/E_l); o=np.array([0*Rf,Rf])    # çekme çubuğu manivela ucunu yukarı çeker
        for i in (-1,1): xs.append(KCX[ad]+i*ck/2); Fy.append((f1[0]+o[0])/2+i*f0[0]*ec); Fz.append((f1[1]+o[1])/2+i*f0[1]*ec)
    X,a,Ua,Ra=kiris(mes,xs,np.array(Fy),d,L0,L1); _,b,Ub,Rb=kiris(mes,xs,np.array(Fz),d,L0,L1); M=np.hypot(a,b)
    j=np.unravel_index(np.argmax(M),M.shape); return X[j[0]],M.max(),np.hypot(Ua,Ub).max(),np.hypot(Ra,Rb).max(axis=1),np.hypot(np.array(Fy),np.array(Fz)).max(axis=1)
def d_pivot(M,nn=2.0,Kf=1.3,d0=20):   # dönmeyen mil: 0..maks. değişken eğilme, Goodman
    Se=0.5*Rm*0.8*(1.24*(0.37*d0)**-0.107)*0.897; return (32*nn*M*1e3/np.pi*(Kf*.5/Se+.5/Rm))**(1/3)
UST=('pres','burc','kaldirici','salinim','kavrayici','kaldirma')
MES_U=[-125,-70,-25.5,25.5,120,290]                         # üst pivot ayakları: kurulum/a11_yataklar.py
pu=pivot(UST,MES_U,20,-135,301); pu30=pivot(UST,MES_U,20,-135,301,30.); pu0=pivot(UST,MES_U,20,-135,301,.3); pa=pivot(('platen',),[-25.5,25.5],20,-34,34)
def on_pivot():                                             # yatay kuvvetler: kızak ayağı + üst kol tepkisi (aynı yön kabul, güvenli taraf)
    y=[np.abs(C[a]['N']*K[a]['cosf'])+np.abs(cikis_kuvveti(a)) for a in OTE]; X,M,U_,R_=kiris([110,275],[KX[a] for a in OTE],np.array(y),20,104,281)
    M=np.abs(M); return X[np.argmax(M.max(axis=1))],M.max(),np.abs(U_).max(),np.abs(R_).max(axis=1)
po=on_pivot()
# ============================== HERTZ ==============================
def hertz(ad,b=12.,Fmin=1.0):
    r=K[ad]['r']; rp=r['rho']; rc=np.where(np.isinf(rp),1e9,rp); kk=1/12.+1/rc     # profil dışbükey artı
    N_=np.abs(C[ad]['N'])*Fmin; s=0.418*np.sqrt(N_*E*np.maximum(kk,1e-6)/b); j=int(np.argmax(s)); return s[j],N_[j],rp[j],TH[j]
HZ={a:hertz(a) for a in KAM}
# ============================== TAHRİK ELEMANLARI ==============================
T_lim=np.ceil(1.4*Tpk/5)*5                                # tork sınırlayıcı önerisi (ana milde)
T_ara=T_ana/3/V['eta_duz']; T_rc=T_ara/2/V['eta_kayis']; Tarap,Trcp=T_ara.max(),T_rc.max()
lewis=lambda Ft,b,m,Y,Kv=1.0:Ft/(b*m*Y)*Kv
Y20,Y60=0.322,0.422                                        # Lewis Y (20°, tam boy diş, tipik tablo değeri)
Ftd=Tpk/0.060; Ftd_l=T_lim/0.060; Ka=1.5
sig_p=lewis(Ftd,20,2,Y20,Ka); sig_g=lewis(Ftd,20,2,Y60,Ka); sH_d=189.8*2.495*np.sqrt(Ftd*Ka/(20*40)*(3+1)/3)
Fth=np.abs(T_cen).max()/(45.2548/2000); zv=16/cs(45)**3; Yv=0.39; b_ef=min(20,8*2.); sig_h=Fth*Ka/(b_ef*2*Yv)
Fth_l=T_lim/(45.2548/2000); sig_hl=Fth_l/(b_ef*2*Yv)
d20,d40=20*5/np.pi,40*5/np.pi; Fk=2*Trcp*1000/d20; Fk_rms=2*ORT(T_rc)*1000/d20; Fk_izin=14.*15   # HTD5M ~14 N/mm genişlik, tipik
kav_kayis=180-2*np.degrees(np.arcsin((d40-d20)/2/174.6)); zk=20*kav_kayis/360; Fkm=1.5*Fk
# ara mil: yatak -225, -154 (kurulum/a11, a12); kasnak x_kasnak, pinyon x_disli. kayış yönü: (−150,110) -> (20,150)
yb=np.array([-170,-40])/np.hypot(170,40); Fk_t=2*np.abs(T_ara)*1000/d40*1.5
Xa,a1_,_,ra=kiris([-225,-154],[V['x_kasnak'],V['x_disli']],np.array([Fk_t*yb[0],-np.abs(Ft_g)*tan(20)]),20,-262,-150)
_,a2_,_,rb=kiris([-225,-154],[V['x_kasnak'],V['x_disli']],np.array([Fk_t*yb[1],Ft_g]),20,-262,-150)
Mara=np.hypot(a1_,a2_).max(axis=1); iara=int(np.argmax(Mara)); d_ara=asme(Mara.max(),Tarap/2,Tarap/2,20)[0]; R_ara=np.hypot(ra,rb)
# dik mil: yatak z=106, 213 ; helis z=150 ; pim z=252
F_pmax=np.abs(F_pim).max()
def dikmil(Fpim,Fh): return kiris([106,213],[150,252],np.array([[Fh*1.45],[Fpim]]),20,98,270)
Xd,Md,_,Rd=dikmil(F_pmax,Fth); d_dik=asme(np.abs(Md).max(),np.abs(T_dik).max(),0,20)[0]
F_pl=T_lim/0.050; Xd2,Md2,_,Rd2=dikmil(F_pl,Fth_l); vm_dik=np.sqrt((32*np.abs(Md2).max()*1e3/np.pi/8000)**2+3*(16*T_lim*1e3/np.pi/8000)**2)
s_pim=lambda F:(F*8*32/np.pi/8**3,F/(np.pi*16)*4/3)       # Ø8 pim, 8 mm konsol
# rulman
def omur(P,C_,n,e=3): Pm=np.mean(np.abs(P)**e)**(1/e); return Pm,np.abs(P).max(),(C_/max(Pm,1))**e*1e6/60/n
RL=[(x,*omur(Rs[i],13300,30)) for i,x in enumerate(MES)]
# ============================== O-ÇERÇEVE ==============================
def cerceve(F,hu,ha,hk,t=20.,Wk=250.,z0=337.,z1=645.):
    """kapalı dikdörtgen çerçeve, üst ve alt kiriş ortasında F. simetrik."""
    P=np.array([[-Wk/2,z0],[0,z0],[Wk/2,z0],[Wk/2,z1],[0,z1],[-Wk/2,z1]]); el=[(0,1,ha),(1,2,ha),(2,3,hk),(3,4,hu),(4,5,hu),(5,0,hk)]
    KK=np.zeros((18,18)); kay=[]
    for i,j,h in el:
        d=P[j]-P[i]; l=np.hypot(*d); c,s=d/l; Al=t*h; I=t*h**3/12; a,b=E*Al/l,E*I/l**3
        k=np.array([[a,0,0,-a,0,0],[0,12*b,6*l*b,0,-12*b,6*l*b],[0,6*l*b,4*l*l*b,0,-6*l*b,2*l*l*b],[-a,0,0,a,0,0],[0,-12*b,-6*l*b,0,12*b,-6*l*b],[0,6*l*b,2*l*l*b,0,-6*l*b,4*l*l*b]])
        T_=np.kron(np.eye(2),np.array([[c,s,0],[-s,c,0],[0,0,1]])); q=[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2]; KK[np.ix_(q,q)]+=T_.T@k@T_; kay.append((q,k@T_,Al,t*h*h/6))
    f=np.zeros(18); f[4]=-F; f[13]=F; sab=[3,4,5]; ser=[i for i in range(18) if i not in sab]; U=np.zeros(18); U[ser]=np.linalg.solve(KK[np.ix_(ser,ser)],f[ser])
    sg=[]
    for q,kt,Al,W_ in kay: g=kt@U[q]; sg.append(max(abs(g[0])/Al+abs(g[2])/W_,abs(g[3])/Al+abs(g[5])/W_))
    return U[13]-U[4],dict(alt=max(sg[0],sg[1]),kolon=max(sg[2],sg[5]),ust=max(sg[3],sg[4]))
CER=[(hu,ha,hk,*cerceve(1500.,hu,ha,hk)) for hu,ha,hk in ((30,25,25),(40,35,30),(50,35,35),(50,35,45),(50,40,35))]
d_cer,s_cer=CER[2][3],CER[2][4]
A_kol=20*12.; d_kol=1500*2*TL/E/A_kol; d_ors=1500*30/E/(np.pi/4*40**2)+1500*23/70000/1432+1500*20/E/(np.pi/4*1200)
d_pim=6*0.002; d_top=d_cer+d_kol+d_ors+d_pim
# ============================== DİSK YAY (Almen-Laszlo) ==============================
def disk_yay(De,Di,t,h0,s):
    de=De/Di; K1=((de-1)/de)**2/((de+1)/(de-1)-2/np.log(de))/np.pi; return 4*206000/(1-.09)*t**4/K1/De**2*(s/t)*((h0/t-s/t)*(h0/t-s/2/t)+1)
def paket(De,Di,t,h0,n,F0):
    s=np.linspace(0,.75*h0,2000); f=disk_yay(De,Di,t,h0,s); s0=float(np.interp(F0,f,s)); return s0*n,(.75*h0-s0)*n,f[-1],n*(t+h0)-s0*n
DY=[(De,Di,t,h0,n,*paket(De,Di,t,h0,n,F_asiri)) for De,Di,t,h0,n in ((40,20.4,1.5,1.15,8),(28,14.2,1.5,.65,12))]
# sıkışma senaryosu: tork sınırlayıcı değerinde koç kuvveti
def F_sikisma(kalan):
    ps=psi_x(kalan); dz=-float(_tip(ps,1))/D2R; k=K['pres']; m=(k['y']>0); ii=np.where(m)[0][np.argmin(np.abs(35-k['x'][m]-kalan))]
    dig=T_ana[ii]-C['pres']['T'][ii]; return (T_lim-dig)*1000/(dz*k['r']['g1'][ii]*D2R)*eta_t(float(_al(ps))),TH[ii]
R_cub=np.ceil(1.25*ust('R')/50)*50                       # yaylı çekme çubuğu ön yükü önerisi
K_CUB,X_CUB=30.,20.                                       # yaylı çubuk: yay katsayısı [N/mm] ve esneme yolu [mm] (mühendislik tahmini)
RHOi=lambda kalan:(lambda q:q['R']*q['Pi']/q['P']/1000)(statik(min(max(psi_x(kalan),1e-3),G_pr-1e-6),1000.))   # çubuk/koç kuvvet oranı, sürtünmesiz
RHOs=lambda kalan:statik(min(max(psi_x(kalan),1e-3),G_pr-1e-6),1000.)['R']/1000                                    # aynı, sürtünmeli
def uzama(kalan,psi):                                       # koç "kalan" yolda takılı, manivela psi'de: çubuğun uzaması [mm], manivela kuvvet kolu [mm]
    h=pres(min(max(psi_x(kalan),0),G_pr))['h']; e_=e0-np.atleast_1d(psi); P1=Q[:,None]+E_l*np.array([cs(e_),sn(e_)]); v=P1-h[:,None]; L=np.hypot(*v); rq=P1-Q[:,None]
    return L-Lr,np.abs(rq[0]*v[1]-rq[1]*v[0])/L
hz_pres=lambda N,i:0.418*np.sqrt(N*E*(1/12+1/K['pres']['r']['rho'][i])/12)
def sikisma(kalan):
    """koç "kalan" yolda sert engele takılır. l: yalnız sınırlayıcı (o andaki öteki torklar düşülür), c: yaylı çekme çubuğu, strok sonuna kadar"""
    k,c=K['pres'],C['pres']; m=np.where((k['y']>0)&(35-k['x']<=kalan+1e-3))[0]; dig=(T_ana-c['T'])[m]; s1,cf=k['s1'][m],k['cosf'][m]; i=m[0]
    Tl=T_lim-dig[0]; Nl=Tl*1000/s1[0]/cf[0]; u,kolu=uzama(kalan,k['r']['g'][m]); u=np.maximum(u,0); Rc=R_cub+K_CUB*u
    Nc=(Rc*kolu/A/0.92+c['Fy'][m]/V['eta_kol'])/cf; Nsab=(R_cub*kolu/A/0.92+c['Fy'][m]/V['eta_kol'])/cf; Tc=Nc*cf*s1/1000; j=int(np.argmax(Nc)); H=np.array([hz_pres(n_,q) for n_,q in zip(Nc,m)])
    al=float(_al(psi_x(kalan))); dz=-float(_tip(psi_x(kalan),1))/D2R; di=sum(C[a]['T_ideal'][i] for a in KAM if a!='pres')+Tg[i]   # di: öteki torklar, sürtünmesiz
    return dict(th=TH[i],dig=dig[0],Nl=Nl,Tl=Tl,Hl=hz_pres(Nl,i),Fl=(T_lim-di)*1000/(dz*k['r']['g1'][i]*D2R),Fls=Tl*1000/(dz*k['r']['g1'][i]*D2R)*eta_t(al),
        Nc=Nc[j],N0=Nsab[0],thc=TH[m[j]],Hc=H.max(),Tc=Tc.max(),Ttop=(Tc+dig).max(),u=u.max(),Rc=Rc.max(),Fc=Rc.max()/RHOi(kalan))
def ince_engel(surt):
    """disk yay kapandıktan sonra çerçeve esnekliği (k_el) ile: kam ilerledikçe kuvvet yükselir, sınırlayıcı kayarsa durur. Engel kalınlığı taranır, en büyük koç kuvveti."""
    k,c=K['pres'],C['pres']; m=np.where(k['y']>0)[0]; ps=np.clip(k['r']['g'][m],1e-3,G_pr-1e-3); dz=-_tip(ps,1)/D2R; r_=35-k['x'][m]; et=eta_t(_al(ps)) if surt else 1.; g1=k['r']['g1'][m]*D2R
    dig=(T_ana-c['T'])[m] if surt else sum(C[a]['T_ideal'] for a in KAM if a!='pres')[m]+Tg[m]; dig=dig+c['Fy'][m]*k['s1'][m]/1000
    De,Di,t_,h_,n_=DY[0][:5]; s_=np.linspace(0,.75*h_,2000); f_=disk_yay(De,Di,t_,h_,s_); s0=np.interp(F_asiri,f_,s_); ic=s_>s0; k_el=1500/d_top
    Fg=np.r_[0,F_asiri,f_[ic],f_[-1]+1e5]; dg=Fg/k_el+np.r_[0,0,(s_[ic]-s0)*n_,(s_[-1]-s0)*n_]; en=(0,)
    for rc in np.arange(2.,6.,.01):
        F=np.interp(np.maximum(rc-r_,0),dg,Fg); Tp=F*dz*g1/1000/et; kay=np.where(Tp+dig>T_lim)[0]; son_=kay[0]+1 if len(kay) else len(F); j=int(np.argmax(F[:son_]))
        if F[j]>en[0]: en=(F[j],rc,r_[j],((F*dz/A/et+c['Fy'][m])/k['cosf'][m])[:son_].max(),(Tp+c['Fy'][m]*k['s1'][m]/1000)[:son_].max())
    return en
AG=sikisma(15.); AG5=sikisma(5.); IE,IEs=ince_engel(False),ince_engel(True)
_rr=np.linspace(0,6,121); F_kc,F_kcs=(max((R_cub+K_CUB*max(uzama(x,G_pr)[0][0],0))/f(x) for x in _rr) for f in (RHOi,RHOs))   # yaylı çubukla koç kuvveti üst sınırı: sürtünmesiz, sürtünmeli
kama=lambda T,L,d=30.,h=3.:2*T*1000/d/L/h
def ariza(F,N_,H=None): return dict(alt=CER[2][4]['alt']*F/1500,pim=F/2/(np.pi*36),goz=F/96,hertz=H or HZ['pres'][0]*np.sqrt(N_/HZ['pres'][1]),kol=N_*A/W_gob,mpim=N_*8*32/np.pi/1000)
s_a30=lambda F:F*295/4/((36+20)*32**2/6)                 # kurulum/a30_pres.py alt kirişi: 36 dolu + 2x10 sac, 32 yüksek, kolon ekseni aralığı 295; basit mesnet üst sınırı
def cubuk_yayi(ODmax=46.):                                  # EN 10270-1 SH; en kısa ön yüklü boy
    F2=R_cub+K_CUB*X_CUB; en=None
    for d in (5.6,6.,6.3,7.,8.,9.):
        for OD in np.arange(30,ODmax+.1,1.):
            D=OD-d; c=D/d
            if c<4 or 8*F2*D*(c+.5)/(c-.75)/np.pi/d**3>.45*(2220-820*np.log10(d)): continue
            n=81500*d**4/(8*D**3*K_CUB); boy=(n+1.5)*d*1.05+X_CUB
            if en is None or boy<en[0]: en=(boy,d,D,n)
    return en
CY=cubuk_yayi()
def tek_kam(a):                                             # öteki kamlar: mekanizma en elverişli açıda (en büyük s1) sıkışsa bile sınırlayıcının o kama yüklediği kuvvet
    k=K[a]; i=int(np.argmax(np.where(k['s1']>0,k['s1'],0))); n_=(T_lim-(T_ana[i]-C[a]['T'][i]))*1000/k['s1'][i]/k['cosf'][i]; return n_,0.418*np.sqrt(n_*E*(1/12+1/k['r']['rho'][i])/12),n_*8*32/np.pi/1000
TEK={a:tek_kam(a) for a in ('kaldirma','salinim','kavrayici','platen','kaldirici','burc')}; ZAYIF=[a for a in TEK if TEK[a][1]>1200 or TEK[a][2]>300]
# çekme çubuğu işareti: koçu dönüşte yay kaldırır, çubuk basmaya geçer (ağırlık + atalet + kızak sürtünmesi, sürtünmesiz zincir)
_y=K['pres']['y']; _i=np.arange(0,N,10); _Fk=(V['m_pres']*(K['pres']['acc']-gr)+V['s_pres']*_y+np.where(_y>0,F_pres(35-K['pres']['x']),0))[_i]
R_isr=_Fk*np.array([RHOi(35-x) for x in K['pres']['x'][_i]]); R_don=np.where(_y[_i]<0,R_isr,0); R_in=np.where(_y[_i]>0,R_isr,0); i_don=_i[int(np.argmin(R_don))]
# ============================== GEÇME KUVVETİ (Lamé) ==============================
def gecme(delta,mu,Lb=20.,D=40.,d=20.,di=14.,Eb=110000.):
    q=((D*D+d*d)/(D*D-d*d)+.3)/E+((d*d+di*di)/(d*d-di*di)-.34)/Eb; pr=delta/1000/d/q; return mu*np.pi*d*Lb*pr,pr
# ============================== KAVRAMA ==============================
a_t=(K['salinim']['acc']/RP*1000*RR/1000); a_n=(K['salinim']['hiz']/RP*1000)**2*RR/1000; m_is=18849.56*ce
F_is=m_is*np.sqrt(np.maximum(np.abs(a_t),0)**2+a_n**2+(gr+np.abs(K['kaldirma']['acc']).max())**2).max()
F_tut=4*(V['F_cene']/2/cs(30))*0.15
# ============================== ÖLÜ NOKTA ==============================
_f=lambda x:pres(x)['kn'][0]                               # diz yatay konumu (0 = ölü nokta)
psi_on=brentq(lambda x:_f(x)+1e-3,G_pr,G_pr+1.4)
ds_on=A*(psi_on-G_pr)*D2R                                  # ölü noktaya kadar gereken fazladan makara yolu
da_ds=abs(float(_al(G_pr,1)))/(A*D2R)                      # derece / mm makara
h_on=2*TL*(1-cs(a1))                                       # 3° ile 0° arası koç yolu
# ============================== SENARYOLAR ==============================
def senaryo(kol_yayi=False,**d):
    eski=dict(V); V.update(d); V['F0_kav']=np.ceil(2*V['F_cene']*p['gripper_stroke']/GR/V['eta_cene']/5)*5
    c={a:boyut(a) for a in KAM}; tk={a:c[a]['T'] for a in KAM}; o=dict(F0_kaldirma=c['kaldirma']['F0'],F0_kav=c['kavrayici']['F0'],ks=c['kavrayici']['ks'],nmin=0)
    if kol_yayi:   # kavrayıcı yayı kolon yerine kol ile gövde arasında: açıkken kavrayıcı kamı, kapalıyken kaldırma kamı taşır
        k,kk=K['kavrayici'],K['kaldirma']; f0=np.ceil(V['F0_kav']*k['dxds'].max()/10)*10; fy=f0+f0/40*k['s']; e=V['eta_kol']
        def t(q,F,ad): sf=(1/e-1)*np.abs(F)+V['s_'+ad]*q['dxds']; return (F+q['y']*sf)*q['s1']/1000,(F-sf)/q['cosf']
        mk_=V['m_kavrayici']; tk['kavrayici'],nk=t(k,np.where(ACIK,fy+mk_*(gr+k['acc'])*k['dxds'],mk_*k['acc']*k['dxds']),'kavrayici')
        tk['kaldirma'],nl=t(kk,V['m_kaldirma']*(gr+kk['acc'])*kk['dxds']+np.where(ACIK,0,fy)+40+kk['s'],'kaldirma')
        o=dict(F0_kaldirma=40.,F0_kav=f0,ks=f0/40,nmin=min(nl.min(),nk[ACIK].min()),F1=fy.max())
    t=sum(tk.values())+T_cen+T_makara+V['T_bos']; V.clear(); V.update(eski)
    return dict(tepe=t.max(),rms=ORT(t),min=t.min(),**o)
SEN=[("Temel (bu rapor)",senaryo()),("Sürtünme yüksek: kol verimi 0,80, pim µ 0,15",senaryo(eta_kol=.80,mu=.15)),
 ("Kavrama hedefi 60 N yerine 35 N",senaryo(F_cene=35.)),("Kavrayıcı yayı kol ile gövde arasında (60 N)",senaryo(True)),("İkisi birden (35 N ve kol yayı)",senaryo(True,F_cene=35.))]
# ============================== EK KONTROLLER ==============================
N_pk=C['pres']['N'].max()
konsol=lambda F,d,b=8:32*F*b/np.pi/d**3
# kol kesiti: kurulum/kur.py kol(): kalınlık 10, göbek Ø38, burç deliği Ø26, kol dibi 26 mm, burç boyu 12
M_man=(C['pres']['N']*K['pres']['cosf']).max()*A/1000; W_gob=10*(38**3-26**3)/(6*38); W_dip=10*23.5**2/6
s_gob=M_man*1e3/W_gob; s_dip=M_man*1e3*(A-19)/A/W_dip; M_can=ust('P')*Bv/1000
def h_gerek(M,sg,t,d): return brentq(lambda h:t*(h**3-d**3)/(6*h)-M*1e3/sg,d+.1,300)
h_can=h_gerek(M_can,120,12,20)
def gobek_basinc(ad,Lb):                                    # makara kol düzleminden kaçık: devrilme momenti burcu kenarından bastırır
    e_=abs(KX[ad]-KCX[ad]); n_=C[ad]['N'].max(); Rp=n_+np.abs(cikis_kuvveti(ad)).max()*(1 if ad!='pres' else 0)+(ust('R') if ad=='pres' else 0)
    return n_*e_/1000,Rp/(20*Lb)+n_*e_/(20*Lb**2/6)
GB={a:(gobek_basinc(a,12.),gobek_basinc(a,30.)) for a in UST+('platen',)}
L_gob={a:next(L for L in range(12,60,2) if gobek_basinc(a,float(L))[1]<=20) for a in GB}
RMK={a:omur(C[a]['N'],4000.,30*K[a]['r']['R'].mean()/12,10/3) for a in KAM}
def red_mili(F,d=14.,xk=None): m=1.5*F*abs((xk or V['x_kasnak'])-V['x_red'])/1000; return m,asme(m,Trcp/2,Trcp/2,d)[0]
def aramil(dk,xk=None):
    q=2*np.abs(T_ara)*1000/dk*1.5; xk=[xk or V['x_kasnak'],V['x_disli']]
    _,m1,_,_=kiris([-225,-154],xk,np.array([q*yb[0],-np.abs(Ft_g)*tan(20)]),20,-262,-150); _,m2,_,_=kiris([-225,-154],xk,np.array([q*yb[1],Ft_g]),20,-262,-150)
    m=np.hypot(m1,m2).max(); return m,asme(m,Tarap/2,Tarap/2,20)[0]
T_rl=T_lim/6/V['eta_duz']/V['eta_kayis']                    # sınırlayıcı kayarken küçük kasnak torku
def kayis(ad,h,z1,b,iz,L=None):
    d1=z1*h/np.pi; F1,F2=2*Trcp*1000/d1,2*T_rl*1000/d1; c=brentq(lambda c:2*c+1.5*np.pi*d1+d1*d1/4/c-L,1.6*d1,400) if L else None
    return dict(ad=ad,F=F1,Fl=F2,b=b,iz=iz,q=F1/b,ql=F2/b,d1=d1,d2=2*d1,C=c,L=L)
ONK=[kayis("HTD5M 20:40, 15 mm (mevcut)",5,20,15,14),kayis("HTD5M 30:60, 25 mm",5,30,25,14),kayis("HTD8M 24:48, 30 mm (önceki öneri)",8,24,30,16,640),kayis("HTD8M 24:48, 50 mm",8,24,50,16,640),kayis("**HTD8M 36:72, 30 mm (yeni öneri)**",8,36,30,16,800)]
Mn=lambda P:9550*P/V['n_motor']; MOT=.25
F_sinir=lambda mu:1500/gecme(1,mu)[0]
# ============================== GRAFİK ==============================
def grafik(yol):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    MAVI,INK,GRI,IZ="#257de0","#191919","#666666","#e4e4e4"; plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"text.color":INK,"axes.labelcolor":GRI,"xtick.color":GRI,"ytick.color":GRI})
    sira=sorted(TK,key=lambda a:-np.abs(TK[a]).max()); n=len(sira)
    fig=plt.figure(figsize=(12,13.2),dpi=130); gs=fig.add_gridspec(n+1,1,height_ratios=[6.2]+[1]*n,hspace=.16,left=.17,right=.87,top=.925,bottom=.05)
    def tekiz(ax):
        for k in ("top","right","left","bottom"): ax.spines[k].set_visible(False)
        ax.set_xlim(0,360); ax.set_xticks(range(0,361,30)); ax.tick_params(length=0); ax.axvspan(FAZ,120+FAZ,color="#f3f3f3",lw=0,zorder=0)
        for x in range(0,361,30): ax.axvline(x,color=IZ,lw=.6,zorder=1)
        ax.axhline(0,color="#9c9c9c",lw=.9,zorder=2)
    ax=fig.add_subplot(gs[0]); tekiz(ax); ax.grid(axis="y",color=IZ,lw=.8); ax.set_axisbelow(True)
    ax.fill_between(TH,0,T_ana,color=MAVI,alpha=.10,lw=0,zorder=2); ax.plot(TH,T_ana,color=MAVI,lw=2.2,zorder=4)
    for y,ad in ((Trms,f"RMS {tr(Trms,1)}"),(Tort,f"Ortalama {tr(Tort,1)}")):
        ax.axhline(y,color=GRI,lw=1.2,ls=(0,(5,3)),zorder=3); ax.text(363,y,ad+" N·m",va="center",fontsize=10.5,color=INK)
    j=int(np.argmin(T_ana)); ax.plot([TH[i_t],TH[j]],[Tpk,Tmin],"o",ms=8,color=MAVI,mec="white",mew=2,zorder=5)
    ax.text(TH[i_t]+6,Tpk,f"Tepe {tr(Tpk,1)} N·m, θ = {tr(TH[i_t],0)}°",va="center",fontsize=11.5,weight="bold"); ax.text(TH[j]+6,Tmin,f"En düşük {tr(Tmin,1)} N·m, θ = {tr(TH[j],0)}°",va="center",fontsize=10.5)
    ax.set_ylim(-38,86); ax.set_ylabel("Ana mil torku [N·m]"); ax.set_xticklabels([]); ax.text(60,80,"tabla dönüyor (0° ile 120°)",ha="center",color=GRI,fontsize=10)
    for i,a in enumerate(sira):
        b=fig.add_subplot(gs[i+1]); tekiz(b); b.fill_between(TH,0,TK[a],color=MAVI,alpha=.75,lw=0,zorder=3); b.set_ylim(-24,34); b.set_yticks([])
        b.text(-6,2,TR[a],ha="right",va="center",fontsize=11); m=TK[a][int(np.argmax(np.abs(TK[a])))]; b.text(366,2,f"{tr(m,1)}",va="center",fontsize=11)
        if i==0: b.text(366,30,"en büyük [N·m]",fontsize=9.5,color=GRI,va="bottom")
        b.set_xticklabels([] if i<n-1 else [f"{x}°" for x in range(0,361,30)])
    b.set_xlabel("Ana mil açısı θ  (30 dev/dk, 1 tur = 2 s)")
    fig.text(.17,.968,"Ana mil torku, tek θ'ya bağlı ters dinamik",fontsize=16,weight="bold"); fig.text(.17,.946,"Üstte toplam, altta mekanizma katkıları (hepsi aynı ölçekte). Analitik hesap, CAD ölçümü değildir.",fontsize=11,color=GRI)
    fig.savefig(yol,facecolor="white"); plt.close(fig)
# ============================== RAPOR ==============================
def tr(x,n=1): q=f"{float(x):.{n}f}"; q=q[1:] if q.startswith("-") and float(q)==0 else q; return q.replace(".",",")
def bin_(x): return f"{x:,.0f}".replace(","," ")
def tablo(bas,sat): return "| "+" | ".join(bas)+" |\n|"+"---|"*len(bas)+"\n"+"\n".join("| "+" | ".join(str(q) for q in r)+" |" for r in sat)+"\n"
AH,MT="analitik hesap","mühendislik tahmini"
def rapor(yol):
    SB=SEN[3][1]; O=ONK[4]; O24=ONK[2]; x8=V['x_kasnak_8m']; T2l=T_rl; dgr=lambda q:tr(q,1); r100=lambda q:bin_(round(q,-1))
    kt=[] ; ek=lambda ad,v,s,b,n,onr="",kucuk=True:kt.append((ad,f"{tr(v,n) if v<1e4 else bin_(v)} {b}",f"{'en çok' if kucuk else 'en az'} {tr(s,n) if s<1e4 else bin_(s)} {b}",kontrol(ad,v,s,b,onr,kucuk),AH))
    ek("Ana mil çapı Ø30 (gereken)",kr[3],30,"mm",1); ek("Ara mil çapı Ø20 (gereken)",d_ara,20,"mm",1); ek("Dik Cenevre mili Ø20 (gereken)",d_dik,20,"mm",1)
    ek("Üst pivot mili Ø20 (gereken)",d_pivot(pu[1]),20,"mm",1); ek("Alt pivot mili Ø20 (gereken)",d_pivot(pa[1]),20,"mm",1); ek("Ön pivot mili Ø20 (gereken)",d_pivot(po[1]),20,"mm",1)
    ek("Redüktör çıkış mili Ø14 (gereken)",red_mili(Fk)[1],14,"mm",1,"K2: Ø20"); ek("Kayış HTD5M 15 mm çekme kuvveti",Fk,Fk_izin,"N",0,"K1: HTD8M 36:72, 30 mm"); ek("Önerilen HTD8M 36:72, 30 mm, sınırlayıcı kayarken",O['ql'],O['iz'],"N/mm",1)
    ek("Pres kolu burcu kenar basıncı (boy 12)",GB['pres'][0][1],25,"MPa",1,"K3: göbek 30 mm"); ek("Kaldırma kolu burcu kenar basıncı (boy 12)",GB['kaldirma'][0][1],25,"MPa",1,"K3: göbek 20 mm"); ek("Kavrama kolu burcu kenar basıncı (boy 12)",GB['kavrayici'][0][1],25,"MPa",1)
    ek("Pres kolu göbek eğilmesi (Ø38/Ø26, t=10)",s_gob,120,"MPa",0); ek("Pres kolu kök eğilmesi (23,5 x 10)",s_dip,120,"MPa",0); ek("Makara pimi Ø10 konsol eğilmesi",konsol(N_pk,10),300,"MPa",0)
    ek("Toggle pimi Ø12 çift kesme",ust('S1')/2/(np.pi*36),120,"MPa",1); ek("Toggle pimi yüzey basıncı (göz 12 mm)",ust('S1')/144,25,"MPa",1); ek("Toggle kolu basma (20x12, delik düşülmüş)",ust('S1')/((20-12)*12),Re/3,"MPa",1)
    ek("Kam-makara Hertz basıncı (pres)",HZ['pres'][0],1200,"MPa",0); ek("Pres kamı Hertz, burç ağızda takılı, yalnız sınırlayıcı",AG['Hl'],1200,"MPa",0,"K7: yaylı çekme çubuğu zorunlu"); ek("Aynı durumda makara pimi eğilmesi",konsol(AG['Nl'],10),300,"MPa",0,"K7: yaylı çekme çubuğu zorunlu")
    ek("Pres kamı Hertz, burç ağızda takılı, yaylı çekme çubuğuyla (öneri)",AG['Hc'],1200,"MPa",0); ek("Aynı durumda makara pimi eğilmesi (öneri)",konsol(AG['Nc'],10),300,"MPa",0)
    ek("İnce sert engel, yaylı çubuk, alt kiriş 2x10 sac, 35 mm yüksek",ariza(F_kc,AG5['Nc'])['alt'],235/3,"MPa",0,"K7: alt kiriş 40 mm ya da a30 betiğindeki 56 x 32 kesit"); ek("Aynı, alt kiriş kurulum/a30 kesiti 56 x 32",s_a30(F_kc),235/3,"MPa",0)
    ek("Düz dişli diş kökü, z20 (Lewis, KA 1,5)",sig_p,250,"MPa",0); ek("Düz dişli yan yüz basıncı (sert 16MnCr5)",sH_d,1200,"MPa",0); ek("Helis dişli diş kökü (Lewis)",sig_h,150,"MPa",0)
    ek("z60 kaması 8x7 yüzey basıncı, göbek 20 mm",kama(Tpk,20),100,"MPa",0); ek("Aynı, sınırlayıcı kayarken",kama(T_lim,20),100,"MPa",0,"K8: göbek en az 25 mm"); ek("Aynı, sınırlayıcı kayarken, göbek 25 mm (öneri)",kama(T_lim,25),100,"MPa",0); ek("Cenevre pimi Ø8 konsol eğilmesi",s_pim(F_pmax)[0],300,"MPa",1)
    ek("6006 yatağı L10h (en yüklü, x=-154)",min(q[3] for q in RL),20000,"saat",0,kucuk=False); ek("Pres makarası L10h (C = 4 kN iğne burç)",RMK['pres'][2],10000,"saat",0,kucuk=False)
    ek("Motor 0,25 kW: tepe tork / anma",Tm.max()/Mn(MOT),1.6,"",2); ek("Motor 0,25 kW: RMS tork / anma",ORT(Tm)/Mn(MOT),1,"",2)
    ek("Burç geçme kuvveti, H7/p6 orta sıkılık 18 µm, µ 0,12",gecme(18,.12)[0],1500,"N",0,"K4: geçmeyi hafiflet")
    L=[]; A_=L.append
    A_(f"""# KUVVET, TORK VE GÜÇ HESABI

Durum: analitik hesap. CAD ölçümü yoktur. Bağımsız denetimin sekiz bulgusu işlendi (bölüm 12); düzeltilmiş hali yeniden denetlenmedi. Kinematik kaynağı `hesap/kinematik.py`; bu dosyayı `hesap/guc.py` üretir, elle düzenlenmez.

Etiketler: **analitik hesap** (formül ve kinematik.py sonucu), **mühendislik tahmini** (seçilen kütle, sürtünme, kesit, izin verilen değer), **CAD ölçümü** (bu raporda yok).
"Katalogdan doğrulanmadı" yazan sayılar tipik değerdir, sipariş öncesi katalogla kontrol edilir. Bütün "analitik hesap" sonuçları 3. bölümdeki tahminlere bağlıdır.

## 1 · Özet

""")
    A_(tablo(["büyüklük","değer","sınıf"],[
     ("Tepe ana mil torku",f"{dgr(Tpk)} N·m (θ = {tr(TH[i_t],0)}°)",AH),("RMS / ortalama / en düşük tork",f"{dgr(Trms)} / {dgr(Tort)} / {dgr(Tmin)} N·m",AH),
     ("Ana milde güç: ortalama / tepe",f"{tr(P_ort,0)} / {tr(P_pk,0)} W",AH),("Motor torku: tepe / RMS (toplam verim "+tr(eta_top,3)+")",f"{tr(Tm.max(),2)} / {tr(ORT(Tm),2)} N·m",AH),
     ("Motor önerisi",f"0,25 kW, 4 kutup, 1350 dev/dk, frenli (anma {tr(Mn(MOT),2)} N·m)",MT+", katalogdan doğrulanmadı"),("Redüktör çıkış torku: tepe / sınırlayıcı kayarken",f"{dgr(Trcp)} / {dgr(T2l)} N·m",AH),
     ("Tork sınırlayıcı ayarı (ana mil karşılığı)",f"{tr(T_lim,0)} N·m",MT),("Pres makarası en büyük kuvveti, normal çalışma",f"{bin_(N_pk)} N",AH),("Pres makarası, burç ağızda takılı: yalnız sınırlayıcı / yaylı çubukla",f"{r100(AG['Nl'])} / {r100(AG['Nc'])} N",AH),("Koç / diz mekanik avantajı, alt konumda",f"{tr(MA[-1][2],1)} ideal, {tr(MA[-1][3],1)} sürtünmeli",AH),
     ("Aşırı yük paketi ön yükü",f"{bin_(F_asiri)} N (1,25 x 1500)",MT),("Tabla atalet momenti",f"{tr(J_T,4)} kg·m² ({tr(m_T,1)} kg)",AH),("Cenevre pim kuvveti, normal çalışma",f"{dgr(F_pmax)} N",AH),("Ana milde gereken en küçük çap",f"Ø{dgr(kr[3])} mm (seçilen Ø30, emniyet {tr(2*(30/kr[3])**3,1)})",AH)]))
    A_("\n![Ana mil torku](ana_mil_torku.png)\n\n## 2 · YETERSİZ ve çakışan bulgular\n\nBu bölümde kuvvet, moment ve çaplar analitik hesap; sınır değerler, konsol boyları ve önerilen ölçüler mühendislik tahminidir.\n\n")
    A_(tablo(["no","bulgu","hesap","gereken düzeltme"],[
     ("K1","**YETERSİZ: HTD5M 20:40, 15 mm kayış**",f"Tepe çekme {tr(Fk,0)} N = {tr(Fk/15,0)} N/mm; tipik sınır {tr(Fk_izin,0)} N (14 N/mm, katalogdan doğrulanmadı). RMS bile {tr(Fk_rms,0)} N.",f"HTD8M 36:72, 30 mm kayış (Ø{tr(O['d1'],1)} / Ø{tr(O['d2'],1)}, {O['L']} mm boy, eksen aralığı {tr(O['C'],1)} mm, motor yarığıyla ayarlanır): tepede {tr(O['q'],1)}, sınırlayıcı kayarken {tr(O['ql'],1)} N/mm; tipik sınır 16 N/mm. Önceki öneri 24:48, 30 mm **yetmez**: kayma torkunu kayış da taşır, {tr(O24['Fl'],0)} N = {tr(O24['ql'],1)} N/mm olur ve sınırlayıcı kaymadan kayış diş atlayabilir (bölüm 5)."),
     ("K2","**YETERSİZ: redüktör çıkış mili Ø14**",f"Kasnak {tr(abs(V['x_kasnak']-V['x_red']),1)} mm konsol (redüktör yatağı x = -225 tahmini), M = {dgr(red_mili(Fk)[0])} N·m, gereken Ø{dgr(red_mili(Fk)[1])}.",f"Ø20 mil. K1 düzeltmesiyle (kasnak ortası x = {tr(x8,0)}, tahmin) M = {dgr(red_mili(O['F'],20,x8)[0])} N·m, gereken Ø{dgr(red_mili(O['F'],20,x8)[1])}."),
     ("K3","**YETERSİZ: pres ve kaldırma kollarının 12 mm burcu**",f"Makara kol düzleminden 12 ile 13 mm kaçık. Preste devrilme momenti {dgr(GB['pres'][0][0])} N·m, burç kenar basıncı {dgr(GB['pres'][0][1])} MPa; kaldırma kolunda {dgr(GB['kaldirma'][0][1])} MPa. Tipik sınır 25 MPa. Kavrama kolu {dgr(GB['kavrayici'][0][1])} MPa ile yeterli.",f"Göbek ve burç boyu: pres 30 mm ({dgr(GB['pres'][1][1])} MPa), kaldırma 20 mm ({dgr(gobek_basinc('kaldirma',20.)[1])} MPa). Ağızda sıkışmada, yaylı çubukla, 30 mm pres burcu {tr((AG['Nc']+AG['Rc'])/600+AG['Nc']*13/3000,0)} MPa görür. Kavramada 20 mm zorunlu değil, öneri ({dgr(gobek_basinc('kavrayici',20.)[1])} MPa). kurulum/a11 betiğine göre x = -117 ile -78 arası boş, CAD'de ölçülmedi."),
     ("K4","**ÇAKIŞMA: H7/p6 geçme ile 1500 N**",f"H7/p6 sıkılığı 1 ile 35 µm. Orta değer 18 µm için {bin_(gecme(18,.08)[0])} N (µ 0,08) ile {bin_(gecme(18,.12)[0])} N (µ 0,12) gerekir. 1500 N yalnız {dgr(F_sinir(.12))} ile {dgr(F_sinir(.08))} µm sıkılığa yeter.","Şartnamedeki geçmeyi değiştir: H7/m6 (en çok 21 µm, orta 4 µm) yağlı montaj ve parçaları 2 ile 6 µm sıkılığa eşleştirme. p6 kalacaksa en büyük sıkılık için 5400 ile 8000 N gerekir, pres yeniden boyutlanır. Tolerans değerleri ISO 286'dan hatırlandı, tablodan doğrulanmadı."),
     ("K5","Sınırda: ara mil Ø20",f"Gereken Ø{dgr(d_ara)} (kasnak konsolu 29,5 mm).",f"K1 yapılırsa (36:72, kasnak ortası x = {tr(x8,0)}) gereken Ø{dgr(aramil(O['d2'],x8)[1])}, yeterli."),
     ("K6","Eksik koruma: tork sınırlayıcı ve fren",f"Sınırlayıcı yoksa motor devrilme torku (2,2 x anma, tipik) ana milde {tr(2.2*Mn(MOT)*itop*eta_top,0)} N·m verir. Güç kesilince yaylar mili kendiliğinden döndürebilir (en çok {tr(abs(Tmin),0)} N·m).",f"Ara mil kasnağına sürtünmeli ya da bilyalı sınırlayıcı ({tr(T_lim/3,0)} N·m ara milde = {tr(T_lim,0)} N·m ana milde) ve frenli motor. Sınırlayıcı tahriki korur, tek bir kamı korumaz: bir mekanizma sıkışırsa öteki torklardan kalan bütün pay o kama biner (K7)."),
     ("K7","**YETERSİZ (arıza hali): pres aşırı yük koruması**",f"Burç ağızda takılırsa (kalan 15 mm) sınırlayıcı presi **korumaz**: makara {r100(AG['Nl'])} N, Hertz {tr(AG['Hl'],0)} MPa (sınır 1200), makara pimi {tr(konsol(AG['Nl'],10),0)} MPa (sınır 300). İnce sert engelde disk yay {tr(DY[0][6],1)} mm sonra kapanır, elastik hesap {tr(IE[0]/1000,0)} kN verir; manivela ve alt kiriş daha önce akar (bölüm 6).",f"**ZORUNLU:** çekme çubuğuna {bin_(R_cub)} N ön yüklü, {tr(K_CUB,0)} N/mm, en az {tr(np.ceil(AG['u']),0)} mm (öneri {tr(X_CUB,0)} mm) esneyen, **iki yönlü dayamalı** yay kovanı. Makara {r100(AG['Nc'])} N'a, koç üst sınırı {tr(F_kc/1000,1)} kN'a iner. Alt kiriş 2x10 sac ise yüksekliği 40 mm olmalı."),
     ("K8","**YETERSİZ (arıza hali): z60 kaması, göbek 20 mm**",f"Tepede {tr(kama(Tpk,20),0)} MPa yeterli, sınırlayıcı kayarken {tr(kama(T_lim,20),0)} MPa. Sınır 100 MPa.",f"Göbek ve kama boyu en az 25 mm ({tr(kama(T_lim,25),0)} MPa, sınırda); yer varsa 30 mm ({tr(kama(T_lim,30),0)} MPa). Yandaki aralık burçları kısalır."),
     ("K9","**Eksik koruma (arıza hali): öteki kamlar**","Aynı mekanizma öteki kamlarda da geçerli. Tek başına sıkışırsa, en elverişli açıda bile, yalnız sınırlayıcıyla: "+"; ".join(f"{TR[a].lower()} {r100(TEK[a][0])} N, Hertz {tr(TEK[a][1],0)}, makara pimi {tr(TEK[a][2],0)} MPa" for a in ZAYIF)+". Sınır 1200 ve 300 MPa. Burç iticide bu yalnız kamın sürdüğü geri stroktur. Strok uçlarında kuvvet daha büyüktür.","Açık madde. Bu kollara da yaylı kaçma ya da kesme pimi (mühendislik tahmini). Boyutlandırılmadı.")]))
    A_("""
Düzeltmelerin hiçbiri kinematik.py dosyasını değiştirmez. Önerilen yeni boyutların modele sığdığı CAD'de ölçülmedi.

## 3 · Varsayımlar (hepsi mühendislik tahmini)

""")
    A_(f"""- Çıkışa indirgenmiş kütleler [kg]: kaldırma {tr(V['m_kaldirma'],1)}, kavrama çubuğu {tr(V['m_kavrayici'],1)}, kremayer {tr(V['m_kremayer'],2)}, platform {tr(V['m_platen'],1)}, kaldırıcı {tr(V['m_kaldirici'],1)}, itici {tr(V['m_itici'],1)}, ayırıcı {tr(V['m_magazin'],1)}, burç itici {tr(V['m_burc'],1)}, koç {tr(V['m_pres'],1)}. Kol payları dahildir.
- Robot dönen ataleti {tr(V['J_robot'],3)} kg·m². Kaynak: kurulum/a21, a22 ve a23 betiklerindeki ölçülerle hacim toplamı {tr(J_rob,4)} kg·m² ({tr(m_rob,1)} kg, parça dahil, çeneler çelik kabul), üstüne yaklaşık %25 pay. MIMARI.md'deki 0,03 değeri yerine kullanıldı.
- Sürtünme: kol yatağı ve uç yarığı verimi {tr(V['eta_kol'],2)}; pres zincirinde pim µ {tr(V['mu'],2)} ve ayrıca 0,92; kızaklarda 3 ile 10 N; boşta ana mil {tr(V['T_bos'],1)} N·m; tabla yatağı {tr(V['T_tabla_sur'],1)} N·m.
- Verim: düz dişli 0,97, kayış 0,96, redüktör 0,94, çapraz helis 0,80. Motorun rotor ataleti tepeyi yumuşatır, hesaba katılmadı (güvenli taraf).
- Pres: koç kuvveti son 15 mm'de 0'dan 1500 N'a doğrusal. Platformda son 5 mm'de 60 N.
- Kavrama: çene başına 60 N, iki eğik yarığın verimi 0,60. Çubukta {tr(V['F0_kav'],0)} N (kapalı) ile {tr(V['F0_kav']+8*V['k_kav'],0)} N (açık) gerekir.
- Yatak ve ayak yerleri `kurulum/a11_yataklar.py` ve `a12_tahrik.py` dosyalarından okundu, ölçülmedi. Yataklar basit mesnet alındı.
- Malzeme: C45 Re 370, Rm 630 MPa (Rm tipik), düzeltilmiş sürekli dayanım {tr(Se,0)} MPa, kama kanalı çentik katsayısı 2,0 eğilme ve 1,7 burulma.
- Emniyet katsayıları: miller 2,0 (yorulma), sac ve kollar 3,0 (akma), pim kesmesi MIMARI.md sınırı 120 MPa, yay kapama kuvvetinde ayırıcı kuvvetlere 1,3 ve en az 40 N artık temas.

## 4 · Kam yükleri ve kapama yayları

Yay kuvveti makara ekseninde (kol yarıçapı 60 mm) tanımlıdır. Yay başka bir r yarıçapına bağlanırsa kuvvet 60/r, yay katsayısı (60/r)² ile çarpılır. Öteleme takipçilerinde doğrudan kızaktadır.
Ön yük, makara alt dairedeyken geçerlidir. Yay katsayısı ön yük / 40 mm seçildi. Kuvvetler analitik hesap, tel ölçüleri mühendislik tahminidir (EN 10270-1 SH tel, izin verilen kayma 0,45 Rm).

""")
    sat=[]
    for a in KAM:
        c=C[a]; k=K[a]; y=yay(c['Fy'].max(),c['ks']); sat.append((TR[a],f"**{tr(c['F0'],0)}**",tr(c['ks'],2),tr(c['Fy'].max(),0),tr(k['s'].max(),1),tr(c['N_alt'].min(),0),tr(c['N'].max(),0),f"{tr(c['T'].min(),1)} … {tr(c['T'].max(),1)}",f"{tr(np.abs(k['hiz']).max(),2)} / {tr(np.abs(k['acc']).max(),1)}",tr(HZ[a][0],0),f"Ø{tr(y[0],1 if y[0]!=2.25 else 2)} x {tr(y[1],1)} x {tr(y[2],0)}" if y else "özel"))
    A_(tablo(["kam","yay ön yükü [N]","k [N/mm]","en çok yay [N]","makara yolu [mm]","en küçük temas [N]","en büyük temas [N]","kam torku [N·m]","çıkış hız / ivme [m/s, m/s²]","Hertz [MPa]","tel x ort. çap x sarım"],sat))
    b=yay(SB['F1'],SB['ks'])
    A_(f"""
En küçük temas, ayırıcı kuvvetler 1,3 katına çıkarılmış ve sürtünme ters yönde alınmış haldir; dokuz kamda da sıfırdan büyüktür (analitik hesap).

- Yayın çekme yönü: üst pivot kolları makarayı aşağı, platform kolu makarayı yukarı, iki ön kızak makarayı +Y yönünde kama bastırır.
- Kaldırma yayı büyüktür, çünkü kavrayıcı yayı kolona bağlıyken açık konumda kolonu yukarı iter ({tr(V['F0_kav']+24,0)} N yukarı, ağırlık yalnız {tr(3.7*gr,0)} N aşağı).
- **Öneri (tek yay iki iş):** kavrayıcı yayını kolona değil, kavrama kolu ile gövde arasına bağla. Makara ekseninde {tr(SB['F0_kav'],0)} N ön yük, {tr(SB['ks'],1)} N/mm, en çok {tr(SB['F1'],0)} N (Ø{tr(b[0],1)} x {tr(b[1],1)} x {tr(b[2],0)}). Kaldırma yayı {tr(C['kaldirma']['F0'],0)} N'dan {tr(SB['F0_kaldirma'],0)} N'a iner, tepe tork {dgr(SB['tepe'])} N·m olur. Temas alt sınırı {tr(SB['nmin'],0)} N kalır.
- Her iki yerleşimde de çene parçayı sıkınca kuvveti parça taşır. Bu yerleşimde kavrama makarası kapalı konumda kamdan 0,2 ile 0,3 mm ayrılmalıdır; bu istenen bir boşluktur, temas kaybı hatası değildir.
- Burç itici ve parça ayırıcı iş strokunu yayla yapar: sıkışmada itme kuvveti en çok {tr(C['burc']['Fy'].max()/K['burc']['dxds'].min(),0)} N ve {tr(C['magazin']['Fy'].max()/K['magazin']['dxds'].min(),0)} N ile sınırlı kalır (analitik hesap).
- Kavrama kayma emniyeti: V çenede tutma {dgr(F_tut)} N, en büyük ihtiyaç {tr(F_is,1)} N, emniyet {tr(F_tut/F_is,1)} (µ 0,15). Hedef 35 N'a inerse {tr(F_tut*35/60/F_is,1)} kalır.

## 5 · Ana mil torku, motor ve tahrik

Yöntem: her kolda T = Σ F·dx/dθ, atalet kuvveti m·x''·ω². Tepe anında pres {dgr(TK['pres'][i_t])}, kavrayıcı {dgr(TK['kavrayici'][i_t])}, kaldırma {dgr(TK['kaldirma'][i_t])}, ayırıcı {dgr(TK['magazin'][i_t])}, tahliye itici {dgr(TK['itici'][i_t])}, makara ve yatak kaybı {dgr(T_makara[i_t]+V['T_bos'])} N·m verir. Pres basarken robotun açık çeneyle kalkması (176° ile 228°) aynı ana denk gelir. Tepeyi atalet değil, yaylar ve pres belirler.

""")
    A_(tablo(["senaryo","tepe [N·m]","RMS [N·m]","en düşük [N·m]","kaldırma yayı [N]","sınıf"],[(q[0],dgr(q[1]['tepe']),dgr(q[1]['rms']),dgr(q[1]['min']),tr(q[1]['F0_kaldirma'],0),AH) for q in SEN]))
    A_(f"""
- Motor: 0,25 kW ile tepe / anma {tr(Tm.max()/Mn(.25),2)}, RMS / anma {tr(ORT(Tm)/Mn(.25),2)}. 0,18 kW ısıl olarak yeter ama tepe / anma {tr(Tm.max()/Mn(.18),2)} olur, sınırlayıcıyı kaydıracak pay az kalır. Öneri 0,25 kW, devrilme torku en az 2 x anma (tipik, katalogdan doğrulanmadı).
- Toplam oran 7,5 x 2 x 3 = 45, 1350 dev/dk ile ana mil {tr(n_ana,1)} dev/dk, çevrim {tr(60/n_ana,2)} s (analitik hesap).
- Redüktör: tepe çıkış {dgr(Trcp)} N·m, seçimde en az 20 N·m anma ve {tr(1.5*O['F'],0)} N radyal yük (HTD8M 36:72 ile) aranmalı; sınırlayıcı kayarken {dgr(T_rl)} N·m ve {tr(1.5*O['Fl'],0)} N olur.
- Kayış: küçük kasnakta sarım {tr(kav_kayis,0)}°, kavrayan diş {tr(zk,1)}. Mil yükü 1,5 x çekme kuvveti alındı (tahmin).
- Kayış, sınırlayıcı kayarken de tutmalı: sınırlayıcı kasnak ile ara mil arasındadır, kayma torkunu kayış taşır. Seçenek tablosu bu bölümün sonunda.
- Düz dişli: teğetsel {tr(Ftd,0)} N, radyal {tr(Ftd*tan(20),0)} N. Sınırlayıcı kayarken diş kökü {tr(lewis(Ftd_l,20,2,Y20),0)} MPa.
- Helis dişli: teğetsel ve eksenel {tr(Fth,0)} N. Çapraz eksenli dişli noktasal temaslıdır, yalnız bu küçük yük için uygundur.
- Tork işaret değiştirir ({dgr(Tmin)} N·m). Dişli boşluğu taraf değiştirir, hafif vuruntu olur. Bütün kamlar aynı milde olduğundan birbirine göre faz bozulmaz.
- Doğruluk kontrolü: kam torku sanal işle ve temas kuvvetinin momentiyle iki yoldan hesaplandı, en büyük fark {tut:.0e} N·m; yay işinin çevrim toplamı {korun:.0e} J (analitik hesap).

**Kayış seçenekleri** (kuvvetler analitik hesap; N/mm sınırları tipik değer, katalogdan doğrulanmadı)

"""+tablo(["kayış","kasnaklar [mm]","tepe tork [N/mm]","sınırlayıcı kayarken [N, N/mm]","sınır [N/mm]","sonuç"],[(q['ad'],f"Ø{tr(q['d1'],1)} / Ø{tr(q['d2'],1)}",tr(q['q'],1),f"{tr(q['Fl'],0)}, {tr(q['ql'],1)}",q['iz'],"yeterli" if q['ql']<=q['iz'] else "**YETERSİZ**") for q in ONK])+f"""
- 36:72 seçildi: dar kalır, mil yükünü de azaltır. 24:48, 50 mm de dayanır ama kasnağı konsolda daha dışarı taşır. Sınırlayıcı ayarı bu yüzden düşürülmedi; 24:48, 30 mm için {tr(O24['iz']*O24['b']/O24['Fl']*T_lim,0)} N·m'ye inmek gerekirdi, tepe tork {dgr(Tpk)} N·m iken pay kalmaz.
- Ø{tr(O['d2'],0)} kasnak y = 20, z = 150 merkezinde z = {tr(150-O['d2']/2,0)} ile {tr(150+O['d2']/2,0)} arasını kaplar (analitik hesap). Yerleşim ve muhafaza boşluğu CAD'de ölçülmedi. 800 mm boyun ve 36/72 dişin stokta olduğu katalogdan doğrulanmadı.

## 6 · Pres

""")
    A_(tablo(["kalan yol [mm]","α [°]","koç/diz MA ideal","koç/diz MA sürtünmeli","koç/makara MA ideal","koç/makara MA sürtünmeli","koç kuvveti [N]","makara yolu kuvveti [N]","ana mil torku [N·m]"],[(tr(q[0],1),tr(q[1],1),tr(q[2],2),tr(q[3],2),tr(q[4],2),tr(q[5],2),bin_(q[6]),bin_(q[7]),dgr(q[8])) for q in MA]))
    A_(f"""
Tablo analitik hesaptır; makara kuvveti ve tork yalnız pres süreç yükünü içerir (yay ve atalet hariç). Son satırda tork 0, çünkü kam bekleme dairesine girer. Son 5 mm'de koç/diz avantajı {tr(MA[6][2],1)} değerinden {tr(MA[-1][2],1)} değerine çıkar.

**Ölü nokta.** Alt konumda α = 3,00°, diz ölü noktanın {tr(-_f(G_pr),2)} mm gerisinde.
- Ölü noktaya varmak için makaranın {tr(ds_on,2)} mm fazla itilmesi gerekir. Zincirdeki toplam boşluk ve imalat hatası makarada 0,1 ile 0,3 mm beklenir (mühendislik tahmini) ve boşluk stroku azaltır yönde çalışır. Kinematik θ'nın hiçbir yerinde α 3°'nin altına inmez; mekanizma ölü noktayı geçmez.
- Pim sürtünmesinin açı karşılığı {tr(RHO,2)}°. α bundan büyük olduğu için toggle kendini kilitlemez, dönüşte yayla açılır. Alt beklemede kuvveti kam taşır: 1500 N için makarada {tr(MA[-1][7],0)} N.
- Hassasiyet: makarada 0,1 mm hata α'yı {tr(.1*da_ds,2)}° değiştirir, koçu ise yalnız {tr(.1*da_ds*D2R*2*TL*sn(3),3)} mm. D16 için ±0,10° tolerans, D14 koç konumundan çok daha zordur.
- α = 3° ile 0° arasında koç yolu yalnız {tr(h_on,3)} mm. Strok sonu ayarı diz tarafından değil, koç ucundaki vidadan yapılmalı.
- α sıfıra yaklaşırsa kuvvet sınırsız büyür; koruma koç içindeki yay paketidir.

**Kuvvetler ve gerilmeler** (strok boyunca en büyük, sürtünmeli, analitik hesap; kesiti "öneri" olanlar tahmin)

""")
    e_=lambda k:f"{tr(ust(k),0)} N, kalan {tr(en(k)[0],1)} mm"
    A_(tablo(["eleman","kuvvet","gerilme / ölçü"],[
     ("Toggle kolu, basma",e_('S1'),f"öneri 20 x 12: {tr(ust('S1')/240,1)} MPa, delik kesitinde {tr(ust('S1')/96,1)} MPa"),
     ("Toggle kolu, burkulma","narinlik "+tr(TL/np.sqrt(12**2/12),0),f"Euler {bin_(np.pi**2*E*20*12**3/12/TL**2/1000)} kN, emniyet 1000'den büyük; akma belirler"),
     ("Pim Ø12, çift kesme",tr(ust('S1'),0)+" N",f"kesme {tr(ust('S1')/2/(np.pi*36),1)} MPa, yüzey basıncı {tr(ust('S1')/144,1)} MPa (göz 12 mm)"),
     ("Koç kızağı yan kuvveti",e_('yan'),"kılavuz boyu en az 2 x koç çapı"),("Diz çekme kolu (diz ile çan kolu)",e_('P'),f"Ø12 pimde kesme {tr(ust('P')/2/(np.pi*36),1)} MPa"),
     ("Çan kolu mafsalı B",e_('RB'),f"M = {dgr(M_can)} N·m; 12 mm kalınlıkta Ø20 delikli göbek yüksekliği en az {tr(np.ceil(h_can)+4,0)} mm"),
     ("Çekme çubuğu (293 mm), baskıda çekme",e_('R'),f"M8 diş dibinde (36,6 mm²) {tr(ust('R')/36.6,0)} MPa"),
     ("Çekme çubuğu, dönüşte basma",f"{tr(R_don.min(),0)} N, θ = {tr(TH[i_don],0)}°; inişin yüksüz kısmında {tr(R_in.min(),0)} N",f"koçu yay kaldırır, çubuk basmaya geçer. Euler (Ø6,8 dip) {bin_(round(np.pi**2*E*np.pi*6.83**4/64/Lr**2,-2))} N, burkulma sorunu yok"),
     ("Manivela (pres kolu)",f"M = {dgr(M_man)} N·m",f"göbek {tr(s_gob,0)} MPa, kol dibi {tr(s_dip,0)} MPa (Ø38/Ø26, t = 10)"),
     ("Pres makarası ve pimi Ø10, konsol 8 mm",f"{bin_(N_pk)} N",f"konsol eğilme {tr(konsol(N_pk,10),0)} MPa; sıkışma halleri aşağıdaki tabloda. Sert pim (100Cr6) şart")]))
    A_(f"""
**Aşırı yük paketi.** Koç içinde, koç ucu ile alt mafsal arasında, {bin_(F_asiri)} N ön yüklü disk yay. Ön yükün altında rijittir. Ölçüler Almen-Laszlo formülüyle hesaplandı (analitik hesap), stok ölçüsü katalogdan doğrulanmadı.

""")
    A_(tablo(["disk (De x Di x t, h0)","adet, seri","ön yük ezilmesi [mm]","kalan esneme [mm]","esneme sonu kuvvet [N]","ön yüklü boy [mm]"],[(f"{q[0]} x {tr(q[1],1)} x {tr(q[2],1)}, {tr(q[3],2)}",q[4],tr(q[5],2),tr(q[6],2),bin_(q[7]),tr(q[8],1)) for q in DY]))
    s_=[(k,F_sikisma(k)[0]) for k in (15,10,5,2.5,1.5)]
    A_(f"""
Sınırlayıcı {tr(T_lim,0)} N·m'de kayarken koçun üretebileceği kuvvet (analitik hesap): """+", ".join(f"kalan {tr(k,1)} mm'de {bin_(round(f,-2))} N" for k,f in s_)+f""".
Bu kuvvetler sürtünmelidir; üst sınır için alttaki tabloya bakın.

**YETERSİZ (arıza halleri, K7).** Tork sınırlayıcı presi tek başına korumaz.
- **Burç ağızda takılırsa** (kalan 15 mm, θ = {tr(AG['th'],1)}°) öteki mekanizmalar yalnız {dgr(AG['dig'])} N·m alır, {tr(T_lim,0)} N·m'nin kalan {dgr(AG['Tl'])} N·m'si pres kamına biner.
- **İnce sert engelde** (yaklaşık 2,5 ile 4,5 mm) disk yay kapanır, toggle ise kapanmaya devam eder. Kam alt bekleme dairesine yaklaşınca tork sıfıra gittiği için sınırlayıcı kaymaz, kuvveti yalnız çerçeve esnekliği belirler.

Koç kuvveti sürtünmesiz üst sınırdır (sürtünmeli değer parantezde). Alt kiriş, Ø12 pim ve göz bu üst sınırla; makara, Hertz, makara pimi, göbek ve kama sürtünmeli zincirle hesaplandı. Hepsi analitik hesap, statik ve doğrusal elastik; akma sonrası gerilmeler gerçek değer değil, aşımın göstergesidir.

"""+tablo(["durum","koç kuvveti [kN]","makara [N]","pres kamı Hertz [MPa]","makara pimi [MPa]","manivela göbeği [MPa]","pres kamı kaması [MPa]","alt kiriş 35 mm [MPa]","Ø12 pim kesme [MPa]","toggle gözü [MPa]"],
     [(ad,f"{tr(F/1000,1)} ({tr(Fs/1000,1)})",r100(n_),tr(q['hertz'],0),tr(q['mpim'],0),tr(q['kol'],0),tr(kama(t_,12),0),tr(q['alt'],0),tr(q['pim'],0),tr(q['goz'],0)) for ad,F,Fs,n_,t_,q in (
      ("ağızda sıkışma, yalnız sınırlayıcı",AG['Fl'],AG['Fls'],AG['Nl'],AG['Tl'],ariza(AG['Fl'],AG['Nl'],AG['Hl'])),("ağızda sıkışma, **yaylı çubuk**",AG['Fc'],AG['Rc']/RHOs(15.),AG['Nc'],AG['Tc'],ariza(AG['Fc'],AG['Nc'],AG['Hc'])),
      ("ince engel, disk yay + sınırlayıcı",IE[0],IEs[0],IEs[3],IEs[4],ariza(IE[0],IEs[3])),("ince engel, bunlara ek **yaylı çubuk**",F_kc,F_kcs,AG5['Nc'],AG5['Tc'],ariza(F_kc,AG5['Nc'],AG5['Hc'])))])+f"""
Sınırlar: Hertz 1200, makara pimi 300, manivela 370 (akma), kama 100, alt kiriş 78 (akma/3), pim kesmesi 120, toggle gözü 123 MPa.

- Yaylı çubuk **zorunludur**: {bin_(R_cub)} N ön yük, {tr(K_CUB,0)} N/mm. Normal çalışmada en çok {bin_(ust('R'))} N taşır, esnemez. Yalnız ön yük alınırsa makara {r100(AG['N0'])} N'da kalır; yay katsayısıyla strok sonunda çubuk {bin_(AG['Rc'])} N'a, makara {r100(AG['Nc'])} N'a çıkar.
- Ağızda sıkışmada kovanın {dgr(AG['u'])} mm uzaması gerekir. Raporun önceki "en az 10 mm" değeri yetmezdi; öneri {tr(X_CUB,0)} mm. Örnek yay Ø{tr(CY[1],1)} tel, Ø{tr(CY[2],1)} ortalama çap, {tr(CY[3],1)} sarım, ön yüklü boy yaklaşık {tr(CY[0],0)} mm (mühendislik tahmini, katalogdan doğrulanmadı).
- Kovan **iki yönlü dayamalı** olmalı: dönüşte çubuk {tr(-R_don.min(),0)} N basma taşır, tek yönlü çekme elemanı koçu kaldıramaz.
- Yaylı çubukla ana mil torku sıkışmada en çok {dgr(AG['Ttop'])} N·m olur, sınırlayıcı ({tr(T_lim,0)} N·m) kaymaz ve makine durmaz. Kovan uzayınca motoru kesen bir durdurma anahtarı önerilir (mühendislik tahmini, hareket senkronuna karışmaz).
- Alt kiriş: {tr(F_kc/1000,1)} kN üst sınırında 2x10 sac ve 35 mm yükseklik {tr(CER[2][4]['alt']*F_kc/1500,0)} MPa verir, 78 sınırını aşar ama akmaya uzaktır. 40 mm yükseklikle {tr(CER[4][4]['alt']*F_kc/1500,1)} MPa, tam sınırda. kurulum/a30_pres.py betiğindeki kesit (36 mm dolu + 2x10 sac, 32 mm yüksek) basit mesnet üst sınırıyla {tr(s_a30(F_kc),0)} MPa, yeterli.

**Geçme kuvveti (Lamé, çelik parça Ø40/Ø20, bronz burç Ø20/Ø14, boy 20, analitik hesap)**

""")
    A_(tablo(["sıkılık [µm]","µ 0,08 [N]","µ 0,12 [N]"],[(d,bin_(gecme(d,.08)[0]),bin_(gecme(d,.12)[0])) for d in (2,5,8,18,35)]))
    A_(f"""
## 7 · O-çerçeve ve örs yolu (1500 N)

Çerçeve ölçüleri MIMARI.md'de yalnız "2x10 mm sac" olarak var. Aşağıdaki kesitler ve 250 mm kolon ekseni, 308 mm kiriş ekseni aralığı mühendislik tahminidir; gerilme ve yaylanma düzlem çerçeve hesabıdır (analitik hesap). Sınır 235/3 = 78 MPa.

""")
    A_(tablo(["üst kiriş / alt kiriş / kolon yüksekliği [mm]","alt kiriş [MPa]","kolon [MPa]","üst kiriş [MPa]","yaylanma [mm]","sonuç"],[(f"{q[0]} / {q[1]} / {q[2]}",tr(q[4]['alt'],1),tr(q[4]['kolon'],1),tr(q[4]['ust'],1),tr(q[3],3),"yeterli" if max(q[4].values())<235/3 else "**YETERSİZ**") for q in CER]))
    A_(f"""
- 50 / 35 / 35 kesitinde toplam yaylanma yaklaşık {tr(d_top,3)} mm: çerçeve {tr(d_cer,3)}, toggle kolları {tr(d_kol,3)}, örs, yuva ve parça {tr(d_ors,3)}, pim ezilmesi 0,012 (son değer mühendislik tahmini). Koç konumu ±0,10 mm içinde kalır; ayar yük altında yapılmalı.
- 1500 N üst mafsal, toggle, koç, parça, yuva, örs, alt kiriş ve kolonlar içinde kapanır, tabla yatağına gitmez. Bunun için yuva altı ile örs arasındaki boşluk dalga yayın esnemesinden küçük olmalı (öneri 0,2 ile 0,3 mm).
- Örs devre dışı kalırsa 100 mm kolda 150 N·m devirme oluşur, iki 6009'a {bin_(1500*100/26)} N düşer. Yatak statik olarak dayanır (C0 14,6 kN tipik), ama tabla eğilir; çalışma durumu olarak kabul edilmez.
- Sac deliklerinde Ø12 pim yüzey basıncı {tr(1500/240,1)} MPa.

## 8 · Miller ve yataklar

""")
    A_(tablo(["mil","yatak x [mm]","en büyük eğilme [N·m]","burulma [N·m]","gereken Ø [mm]","seçilen","sınıf"],[
     ("Ana kam mili","-225, -154, 120, 290",f"{dgr(kr[1])} (x = {tr(kr[0],0)})",dgr(kr[2]),dgr(kr[3]),"Ø30",AH),("Ara mil","-225, -154",f"{dgr(Mara.max())} (x = -225)",dgr(Tarap),dgr(d_ara),"Ø20",AH),
     ("Dik Cenevre mili","z 106, 213",tr(np.abs(Md).max(),1),tr(np.abs(T_dik).max(),1),dgr(d_dik),"Ø20",AH),("Üst pivot mili","-125, -70, -25,5, 25,5, 120, 290",f"{dgr(pu[1])} (x = {tr(pu[0],0)})","0",dgr(d_pivot(pu[1])),"Ø20",AH),
     ("Alt pivot mili","-25,5, 25,5",tr(pa[1],1),"0",dgr(d_pivot(pa[1])),"Ø20",AH),("Ön pivot mili","110, 275",tr(po[1],1),"0",dgr(d_pivot(po[1])),"Ø20",AH)]))
    A_(f"""
Ana mil eşdeğer gerilmesi {tr(vm_ana,0)} MPa, en büyük sehim {tr(Us[:, :].max(),3)} mm. Üst pivot mili sehimi {tr(pu[2],3)} mm.
Pivot millerinde kuvvet mile yalnız kol burcundan geçer; makara kaçıklığının kuvvet çifti 12 mm burçta 8 mm kolla alındı (üçgen basınç). Çift tek noktada toplansaydı {dgr(pu0[1])} N·m ve Ø{dgr(d_pivot(pu0[1]))}, K3'teki 30 mm burçla {dgr(pu30[1])} N·m olur. Ağızda sıkışmada, yalnız sınırlayıcıyla, kuvvet oranından yaklaşık {tr(pu[1]*AG['Nl']/N_pk,0)} N·m ve {tr(pu[1]*AG['Nl']/N_pk*32e3/np.pi/8000,0)} MPa; akmanın altında (analitik hesap).

""")
    A_(tablo(["6006 yatağı x","eşdeğer yük [N]","en büyük yük [N]","L10h [saat]","statik emniyet","sınıf"],[(tr(q[0],0),tr(q[1],0),bin_(q[2]),"100 000 üstü",tr(8300/q[2],1),AH) for q in RL]))
    A_(f"""
6006 için C 13,3 kN, C0 8,3 kN alındı (tipik, katalogdan doğrulanmadı). Pres makarası: eşdeğer {tr(RMK['pres'][0],0)} N, en büyük {bin_(RMK['pres'][1])} N, C = 4 kN iğne burçla {bin_(round(RMK['pres'][2],-2))} saat, kaldırma makarası {bin_(round(RMK['kaldirma'][2],-2))} saat (C tipik). Ø24/Ø10 makara düz burçlu yapılırsa yüzey basıncı {tr(N_pk/120,0)} MPa olur; iğne burç önerilir.

## 9 · Cenevre

- Tabla ataleti {tr(J_T,4)} kg·m² (analitik hesap): plaka {tr(JP['tabla_plakasi'][1],4)}, yuvalar {tr(JP['alti_yuva'][1],4)}, altı parça ve burç {tr(JP['alti_parca_ve_burc'][1],4)}, çark {tr(JP['cenevre_carki'][1],4)}, göbek ve mil {tr(JP['gobek_mil_flans'][1],4)}. Yuva kütlesi 0,2 kg MIMARI.md değeridir.
- Tabla torku {tr(T_tab.min(),2)} … {tr(T_tab.max(),2)} N·m, ana mildeki payı en çok {tr(T_cen.max(),2)} N·m, pim kuvveti {dgr(F_pmax)} N, pim eğilmesi {tr(s_pim(F_pmax)[0],1)} MPa (analitik hesap).
- Tabla dönerken sıkışırsa ve {tr(T_lim,0)} N·m'nin hepsi dik mile giderse: pim {bin_(F_pl)} N, Ø8 pimde {tr(s_pim(F_pl)[0],0)} MPa, dik milde {tr(vm_dik,0)} MPa, helis diş kökünde {tr(sig_hl,0)} MPa. Pim ve mil dayanır, helis dişli sınırdadır. Normal tork 1 N·m'nin altında olduğundan helis dişliye 10 N·m'lik ayrı bir emniyet (kesme pimi) önerilir (mühendislik tahmini).

## 10 · Kontrol tablosu

""")
    A_(tablo(["kontrol","değer","sınır","sonuç","sınıf"],kt))
    A_("""
Sınır değerler mühendislik tahminidir (tipik izin verilen değerler, katalogdan ya da standarttan doğrulanmadı); Hertz 1200 ve pim kesmesi 120 MPa MIMARI.md'den alındı.

## 11 · Doğrulanmayanlar

- Kütleler, atalet ve kesitler CAD'den ölçülmedi. Model bitince V sözlüğündeki kütleler ölçülen değerlerle değiştirilip betik yeniden çalıştırılmalı.
- Titreşim, darbe, kol burulma esnekliği, kayış esnemesi ve makara kenar yükü hesaplanmadı. Sonlu elemanlar analizi yapılmadı.
- Diş hesabı basit Lewis ve Hertz düzeyindedir, ISO 6336 değildir.
- Yay, disk yay, kayış, rulman ve motor değerleri üretici kataloğuyla karşılaştırılmadı.
- Yaylı çubuk kovanının, 36:72 kasnakların, 25 mm z60 göbeğinin ve 30 mm pres burcunun yerleşimi CAD'de denenmedi. `kurulum/` betiklerinden okunan ölçüler CAD ölçümü değildir.
- Sıkışma hesapları statiktir. Motor rotoru ve dönen kütlelerin darbe payı eklenmedi; gerçek tepe daha yüksek olabilir.

## 12 · Bağımsız denetim

Sekiz bulgunun hepsi bağımsız yeniden hesaplandı. Sayılar analitik hesaptır.

""")
    A_(tablo(["no","bulgu","karar","sonuç"],[
     ("1","Burç ağızda takılırsa sınırlayıcı presi korumaz","Doğru, düzeltildi",f"Eski 4 469 N, 1175 MPa, 364 MPa; yeni {bin_(AG['Nl'])} N, Hertz {tr(AG['Hl'],0)} MPa, makara pimi {tr(konsol(AG['Nl'],10),0)} MPa: YETERSİZ. Yaylı çubuk zorunlu yazıldı (K7). Denetçinin 2200 N değeri yalnız ön yük içindir ({r100(AG['N0'])} N); yay katsayısıyla {r100(AG['Nc'])} N, Hertz {tr(AG['Hc'],0)} MPa. Ek düzeltme: kovan yolu 10 değil en az {tr(np.ceil(AG['u']),0)} mm."),
     ("2","HTD8M 24:48, 30 mm sınırlayıcı kayarken aşılır","Doğru, düzeltildi",f"{tr(O24['Fl'],0)} N = {tr(O24['ql'],1)} N/mm, sınır 16. Yeni öneri HTD8M 36:72, 30 mm: {tr(O['Fl'],0)} N = {tr(O['ql'],1)} N/mm. Ayar 110 N·m kaldı."),
     ("3","Üst pivot mili momenti düşük","Doğru, düzeltildi",f"21,1 yerine {dgr(pu[1])} N·m, gereken Ø{dgr(d_pivot(pu[1]))} (denetçi 33,9 ve Ø13,6; küçük fark burçtaki çift kolu varsayımından). Ø20 yeterli. Alt pivot 1,5 yerine {dgr(pa[1])} N·m, Ø{dgr(d_pivot(pa[1]))}."),
     ("4","5,0 kN üst sınır değil","Doğru, daha da büyük",f"Denetçinin 6,2 ve 21,1 kN değerleri de üst sınır değil: kuvvet alt konumda (α = 3°) en büyüktür. Sürtünmesiz üst sınır yaylı çubukla {tr(F_kc/1000,1)} kN, çubuksuz {tr(IE[0]/1000,0)} kN. Bu yüzden 35 mm yüksek 2x10 sac alt kiriş {tr(CER[2][4]['alt']*F_kc/1500,0)} MPa ile 78 sınırını aşar; 40 mm ya da a30 kesiti gerekir."),
     ("5","Çekme çubuğu 'hep çekmede' değil","Doğru, düzeltildi",f"Dönüşte {tr(R_don.min(),0)} N (θ = {tr(TH[i_don],0)}°), inişte {tr(R_in.min(),0)} N. Kovan iki yönlü dayamalı yazıldı."),
     ("6","z60 kaması sınırlayıcı kayarken aşılır","Doğru, düzeltildi",f"{tr(kama(T_lim,20),0)} MPa, sınır 100: YETERSİZ (K8). Göbek 25 mm ile {tr(kama(T_lim,25),0)} MPa."),
     ("7","Robot dönen ataleti hesaplanmamış","Doğru, düzeltildi",f"Betik ölçülerinden {tr(J_rob,4)} kg·m² (denetçi yaklaşık 0,011), payla {tr(V['J_robot'],3)} kullanıldı. Salınım yayı 230 N'dan {tr(C['salinim']['F0'],0)} N'a indi, tepe tork 76,0 yerine {dgr(Tpk)} N·m."),
     ("8","K3 başlığı kavrama kolunu da yetersiz sayıyor","Doğru, düzeltildi",f"Yetersiz olan pres {dgr(GB['pres'][0][1])} ve kaldırma {dgr(GB['kaldirma'][0][1])} MPa. Kavrama {dgr(GB['kavrayici'][0][1])} MPa ile yeterli, 20 mm burç yalnız öneri.")]))
    A_(f"""
Denetim sırasında çıkan ek maddeler: yaylı çubukla sıkışmada sınırlayıcı kaymaz, makine durmaz (en çok {dgr(AG['Ttop'])} N·m, bölüm 6); öteki kamlarda tek başına sıkışma koruması eksik (K9).
""")
    open(yol,"w",encoding="utf-8",newline="\n").write("".join(L))
if __name__=="__main__":
    sys.stdout.reconfigure(encoding='utf-8')
    rapor(os.path.join(RAP,"KUVVET_GUC.md")); grafik(os.path.join(RAP,"ana_mil_torku.png"))
    print(f"tepe {Tpk:.1f} N·m @ {TH[i_t]:.0f}°, rms {Trms:.1f}, ort {Tort:.1f}, min {Tmin:.1f}; motor tepe {Tm.max():.2f} rms {ORT(Tm):.2f} N·m"); print("YETERSİZ:",*YET,sep="\n  ")
