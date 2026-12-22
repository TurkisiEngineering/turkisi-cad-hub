"""opus56-mechanical-automation: analitik mekanizma modeli (hesap, CAD değil). mm, derece, saniye."""
import numpy as np
D2R=np.pi/180
RPM=30.0; OMEGA=RPM*2*np.pi/60; T=60/RPM
# ---- hareket kanunları: S, S', S'', S''' (u=0..1) -------------------------------------------------
def k345(u): return u**3*(10-15*u+6*u*u),30*(u*(1-u))**2,60*u*(1-u)*(1-2*u),60*(1-6*u+6*u*u)
def ksik(u): w=2*np.pi*u; return u-np.sin(w)/(2*np.pi),1-np.cos(w),2*np.pi*np.sin(w),4*np.pi**2*np.cos(w)
def kms(u):
    u=np.asarray(u,float); k=1/(4+np.pi); a=4*np.pi*u; b=(4*np.pi*u+np.pi)/3
    c=[u<.125,(u>=.125)&(u<.875),u>=.875]
    S=np.select(c,[k*(np.pi*u-.25*np.sin(a)),k*(2+np.pi*u-2.25*np.sin(b)),k*(4+np.pi*u-.25*np.sin(a))])
    V=np.select(c,[k*np.pi*(1-np.cos(a)),k*np.pi*(1-3*np.cos(b)),k*np.pi*(1-np.cos(a))])
    A=np.select(c,[4*np.pi**2*k*np.sin(a),4*np.pi**2*k*np.sin(b),4*np.pi**2*k*np.sin(a)])
    J=np.select(c,[16*np.pi**3*k*np.cos(a),16*np.pi**3/3*k*np.cos(b),16*np.pi**3*k*np.cos(a)])
    return S,V,A,J
KAN={"345":k345,"sik":ksik,"ms":kms}
def yasa(olay,th):
    """olay: [(t0,b,genlik,kanun)] ; th derece. -> s, s', s'', s''' (radyana göre)"""
    th=np.asarray(th,float)%360; r=[np.zeros_like(th) for _ in range(4)]
    for t0,b,g,k in olay:
        u=np.clip((th-t0)/b,0,1); q=KAN[k](u); ic=(th>t0)&(th<t0+b); br=b*D2R
        r[0]+=g*q[0]
        for i in (1,2,3): r[i]+=np.where(ic,g*q[i]/br**i,0)
    return r
# ---- kam sentezi ------------------------------------------------------------------------------------
def salinimli(Q,a,r0,rr,sig,olay,dal=1,N=7200):
    """Q: pivot (y,z) mil merkezine göre. a: makara kolu. r0: ana daire. Kam +teta (y->z)."""
    th=np.arange(N)*360/N; g,g1,g2,g3=yasa(olay,th)            # derece
    q=np.hypot(*Q); kap=np.arctan2(Q[1],Q[0]); ic=np.arccos((q*q+a*a-r0*r0)/(2*q*a))
    chi0=kap+np.pi+dal*ic
    chi=chi0+sig*g*D2R; t=th*D2R
    c=np.array([Q[0]+a*np.cos(chi),Q[1]+a*np.sin(chi)])
    dchi=sig*g1*D2R
    v=a*dchi*np.array([-np.sin(chi),np.cos(chi)])
    w=v-np.array([-c[1],c[0]])                                  # kama göre bağıl hız
    n=np.array([-w[1],w[0]])/np.hypot(*w)                       # dışa normal
    p=c-rr*n
    # basınç açısı: makara merkezinin hareket yönü ile temas normali arası
    d=sig*np.array([-np.sin(chi),np.cos(chi)])
    phi=np.degrees(np.arccos(np.clip(np.abs((n*d).sum(0)),0,1)))
    hareket=np.abs(g1)>1e-9
    rot=lambda v:np.array([np.cos(t)*v[0]+np.sin(t)*v[1],-np.sin(t)*v[0]+np.cos(t)*v[1]])
    P=rot(p); C=rot(c)
    return dict(th=th,g=g,g1=g1,g2=g2,g3=g3,P=P,C=C,phi=phi,phimax=phi[hareket].max(),chi0=np.degrees(chi0),chi=np.degrees(chi),c=c,n=n,d=d,
                rho=egrilik(P),rhoC=egrilik(C),R=np.hypot(*c),a=a,rr=rr)
def oteleme(c0,u,rr,olay,N=7200):
    th=np.arange(N)*360/N; g,g1,g2,g3=yasa(olay,th); t=th*D2R; u=np.array(u)[:,None]; c=np.array(c0)[:,None]+u*g
    w=u*g1-np.array([-c[1],c[0]]); n=np.array([-w[1],w[0]])/np.hypot(*w); p=c-rr*n
    phi=np.degrees(np.arccos(np.clip(np.abs((n*u).sum(0)),0,1))); h=np.abs(g1)>1e-9
    rot=lambda v:np.array([np.cos(t)*v[0]+np.sin(t)*v[1],-np.sin(t)*v[0]+np.cos(t)*v[1]])
    P=rot(p);C=rot(c)
    return dict(th=th,g=g,g1=g1,g2=g2,g3=g3,P=P,C=C,phi=phi,phimax=phi[h].max(),c=c,n=n,rho=egrilik(P),rhoC=egrilik(C),R=np.hypot(*c),rr=rr)
def egrilik(P):
    f=lambda x:(np.roll(x,-1)-np.roll(x,1))/2; s=lambda x:np.roll(x,-1)-2*x+np.roll(x,1)
    x1,y1,x2,y2=f(P[0]),f(P[1]),s(P[0]),s(P[1])
    k=(x1*y2-y1*x2)/(x1*x1+y1*y1)**1.5
    k=k*np.sign(np.sum(P[0]*y1-P[1]*x1))
    return np.where(np.abs(k)<1e-6,np.inf,1/np.where(np.abs(k)<1e-6,1,k))
# ---- Cenevre -------------------------------------------------------------------------------------------
def cenevre(th,n=6):
    """Ana mil 0..120: indeks. -> tabla açısı (derece), birinci ve ikinci türev (birim açı hızı için)"""
    th=np.asarray(th,float); tur=np.floor(th/360); x=th-360*tur; lam=np.sin(np.pi/n); b=180-360/n
    al=(np.clip(x,0,b)-b/2)*D2R
    be=np.arctan2(lam*np.sin(al),1-lam*np.cos(al)); q=1+lam*lam-2*lam*np.cos(al)
    w=lam*(np.cos(al)-lam)/q; a=-lam*(1-lam*lam)*np.sin(al)/q**2
    ic=(x>0)&(x<b)
    return 360/n*tur+180/n+np.degrees(be),np.where(ic,w,0),np.where(ic,a,0)
