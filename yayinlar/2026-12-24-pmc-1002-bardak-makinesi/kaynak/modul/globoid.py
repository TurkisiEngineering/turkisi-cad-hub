"""Globoid (makaralı) endeks kamı. Kam yüzeyi, taret takipçilerinin kam çerçevesindeki zarfıdır.
Yerel çerçeve: x=û (kam ekseni), y=t̂ (kamdan tarete), z yukarı. Taret ekseni y=C'de. Kam û etrafında +θ döner.
Temas koşulu: tanψ = φ'·ρ/(C−ρ·cosφ); ikinci yanak ψ+180°."""
import numpy as np, math
from scipy.optimize import brentq
import tasarim as T
from sc import *
class Globoid:
    def __init__(s,C,Rf,Ro,B,Z,H,W,yon,bos=T.KAM_BOSLUK):
        s.C,s.Rf,s.Ro,s.B,s.Z,s.H,s.W,s.yon,s.bos=C,Rf,Ro,B,Z,H,W,yon,bos; s.p=2*math.pi/Z; s.thi=math.radians(T.ENDEKS_ACI)
        s.faz=T.ENDEKS_BAS+T.ENDEKS_ACI/2-180     # makine θ = θ_g + faz (θ_g=180° endeks ortası)
        s.r_ic=Rf-B/2; s.r_dis=Rf+B/2
    def tau(s,g):
        g=np.asarray(g,float); n=np.floor(g/(2*np.pi)); r=g-2*np.pi*n; X=(r-(np.pi-s.thi/2))/s.thi; S,V,A=T.ms(X); ic=(X>0)&(X<1); return s.H*s.p*(n+S),np.where(ic,V*s.H*s.p/s.thi,0)
    def yuz(s,phi0,rho,g,taraf):
        t,tp=s.tau(g); f=phi0+s.yon*t; fp=s.yon*tp; R=s.Ro+s.bos
        psi=np.arctan(fp*rho/(s.C-rho*np.cos(f)))+(0 if taraf>0 else np.pi)
        x=rho*np.sin(f)+R*np.cos(psi)*np.cos(f); d=s.C-rho*np.cos(f)+R*np.cos(psi)*np.sin(f); z=R*np.sin(psi)
        return x,np.hypot(d,z),np.arctan2(z,d)-g
    def cozum(s,phi0,rho,al,taraf,g0): return brentq(lambda g:s.yuz(phi0,rho,g,taraf)[2]-al,g0-1.3,g0+1.3,xtol=1e-12)
    def basinc(s,N=721,r=None):
        """aktarım açısı: takipçi yolu ile kam teğeti arasındaki basınç açısı (°), makara orta yarıçapında, kam boyu içindeki makaralar"""
        en=0; r=s.Rf if r is None else r
        for g in np.linspace(0,2*np.pi,N):
            t,tp=s.tau(g)
            for j in range(-s.Z,s.Z):
                f=(j+.5)*s.p+s.yon*float(t)
                if abs(f)<math.pi/2 and abs(r*math.sin(f))<s.W*.75: en=max(en,abs(math.degrees(math.atan(float(tp)*r/(s.C-r*math.cos(f))))))
        return en
    def yaz(s,m,ad,c,delik,R_dis,adim=None,kok=3.0,gir=2.0,nr=6):
        """SolidCraft komutları: kaburga loft'ları + göbek + birleştirme + kırpma. c: kam merkezi çerçevesi (x=û,y=t̂,z=yukarı), θ=0 konumu"""
        adim=adim or (7.5 if s.Z>7 else 10.0); rk=s.r_dis+kok+gir; rho=np.linspace(s.r_ic,rk,nr); lim=math.asin(min(.999,s.W/rk))+s.p/2+math.radians(3); parca=[]; ev=math.radians(-s.faz)
        for j in range(s.H):
            fi=lambda g:j*s.p+s.yon*float(s.tau(g)[0]); G=[k*adim for k in range(int(-1080/adim),int(1080/adim)+1) if abs(fi(math.radians(k*adim)))<=lim]; bol=[];cur=[]
            for d in G:
                cur.append(d)
                if len(cur)>1 and (abs(d%360)<1e-6 or len(cur)==46): bol.append(cur); cur=[d]
            if len(cur)>1: bol.append(cur)
            for bi,ks in enumerate(bol):
                S=[]
                for d in ks:
                    g0=math.radians(d); al=-g0; n=f"{ad}_k{j}_{bi}_{d:g}"; L=[];R=[]
                    for r in rho:
                        for p0,t,Q in ((j*s.p-s.p/2,1,L),(j*s.p+s.p/2,-1,R)): g=s.cozum(p0,r,al,t,g0); x,q,_=s.yuz(p0,r,g,t); Q.append([float(x),float(q)])
                    f=fi(g0); u=al+ev; m.eskiz(n,Cerceve(c.o,c.x,c.v((0,-math.sin(u),math.cos(u)))))
                    m.komut("sketch.spline.fit_point",points=L); m.komut("sketch.line",points=[L[-1],R[-1]]); m.komut("sketch.spline.fit_point",points=R[::-1])
                    m.komut("sketch.arc.three_point",start=R[0],end=L[0],through=[s.r_ic*math.sin(f),s.C-s.r_ic*math.cos(f)]); m.komut("sketch.finish"); S.append(dict(sketch=n))
                n=f"{ad}_kab{j}_{bi}"; m.komut("solid.loft",sections=S,operation="new",body_name=n,name=n); parca.append(n)
        rg=s.r_dis+kok; W=s.W; e=m._ad("es"); m.eskiz(e,Cerceve(c.o,c.x,c.v((0,0,1)))) ; y=s.C-math.sqrt(rg*rg-W*W) if W<rg else s.C
        m.komut("sketch.line",points=[[-W,y],[-W,delik/2],[W,delik/2],[W,y]]); m.komut("sketch.arc.three_point",start=[W,y],end=[-W,y],through=[0,s.C-rg]); m.komut("sketch.finish")
        m.komut("solid.revolve",sketch=e,axis=dict(origin=fl(c.o),dir=fl(c.x)),angle="360 deg",operation="new",body_name=ad,name=ad+"_gobek"); m.govdeler[ad]=m.et
        m.birlestir(ad,parca); m.sil(None,2*R_dis,(-W,0,0),(1,0,0),2*W,c,"intersect",ad); return ad
def denetle(P,g,adim=2.0,ofs=(0,0,0)):
    """kam gövdesi yüzey noktaları P (yerel x=û,y=t̂,z; θ=0 konumu) ile kuramsal makaralar arası en küçük boşluk. satır: θ, makara açısı°, +u yanı, -u yanı boşluk"""
    R=[]
    for d in np.arange(0,360,adim):
        gg=math.radians(d-g.faz); ta=g.yon*float(g.tau(gg)[0]); a=math.radians(d); c,s=math.cos(a),math.sin(a); Q=np.stack([P[:,0],c*P[:,1]-s*P[:,2],s*P[:,1]+c*P[:,2]],1); Q=Q[(Q[:,1]>0)&(np.abs(Q[:,2])<g.Ro+2)]
        for j in range(-g.Z,g.Z):
            f=(j+.5)*g.p+ta
            if abs(f)>math.radians(80): continue
            ax=np.array([math.sin(f),-math.cos(f),0]); w=Q-np.array([0,g.C,0]); t=w@ax; ic=np.abs(t-g.Rf)<g.B/2-.05
            if not ic.any(): continue
            u=w[ic]-t[ic,None]*ax; r=np.linalg.norm(u,axis=1)-g.Ro; y=u@np.array([math.cos(f),math.sin(f),0])
            if r.min()<1.5: R.append((d,math.degrees(f),r[y>0].min() if (y>0).any() else 9,r[y<0].min() if (y<0).any() else 9))
    return np.array(R)
