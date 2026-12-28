"""TPV30 / 1B kararlı hal. Python + NumPy. Bütün ölçümlerden bağımsız ön tasarım."""
from pathlib import Path
import csv
import numpy as np
P=Path(__file__).resolve().parent
pi=np.pi
def write(name,fields,rows):
    with (P/name).open("w",encoding="utf-8-sig",newline="") as f:
        c=csv.writer(f,delimiter=";")
        c.writerow(fields)
        for r in rows: c.writerow([round(float(v),5) if isinstance(v,(float,np.floating)) else v for v in r])
def solve(name,torque=120,tfeed=60,h=13,UA=10,dx=5,hfan=25,weights=(.66,.22,.12),capacity=None):
    # Boyutlar x [mm], d [m]. Kararlı halde sonlu hacimler ve ideal PI eşitlikleri.
    x=np.arange(-40+dx/2,870,dx)
    n=len(x)
    d=dx*1e-3
    OD=np.where(x<850,.070,.130)
    A=pi/4*(OD**2-.030**2)
    E=pi*OD*d
    G=2*33.7/(d/A[:-1]+d/A[1:])
    W=UA/(1+UA/(2*104.5))*(x<80)/(x<80).sum()
    ambient=25
    wa=25
    a=h*E
    L=np.diag(a+W+np.r_[G,0]+np.r_[0,G])-np.diag(G,1)-np.diag(G,-1)
    B=np.zeros((n,3))
    U=B.copy()
    C=B.copy()
    for i,b in enumerate([80,330,580]):
        z=x-b
        B[:,i]=sum(w*(np.abs(z-j)<15).astype(float) for j,w in zip([40,125,210],weights if i==0 else [1]*3))
        U[:,i]=((z>=0)&(z<250))
        C[:,i]=np.maximum(1-abs(z-82)/dx,0)
    U/=U.sum(axis=0)
    B/=B.sum(axis=0)
    target=np.array([175.,180.,190.])
    # Kafa 195 C tek düğüm. Kalıp aynı ayarda, ayrı kayıp.
    g=2.
    L[-1,-1]+=g
    shaft=torque*2*pi*75.9/60
    melt=7/3.6*(2.1*(195-tfeed)+30)
    load=np.array([.10,.40,.50])*shaft-np.array([.32,.48,.20])*melt
    rhs=ambient*a+wa*W+U@load
    rhs[-1]+=g*195
    # Negatif güç veren zonlar için tüm dış yüzeye yayılı hava soğutma.
    M=B.copy()
    for _ in range(6):
        TQ=np.linalg.solve(np.block([[L,-M],[C.T,np.zeros((3,3))]]),np.r_[rhs,target])
        t=TQ[:n]
        q=TQ[n:]
        m=np.where(q>=0,B,U)
        if np.allclose(M,m): break
        M=m
    else: raise ValueError("Kontrol işareti değişiyor")
    # 40 m³/h fan, 30 K artış tarama sınırı. Gövde geçişi ayrıca sınırlayıcı.
    cool=np.minimum(402,hfan*pi*.07*.25*(U.T@t-ambient))
    water=W@(t-wa)
    head=13*.045*(195-ambient)+g*(195-t[-1])
    die=13*.020*(195-ambient)
    loss=a@(t-ambient)
    error=shaft+sum(q)+head+die-melt-water-loss-13*.065*(195-ambient)
    assert abs(error)<1e-6
    assert np.max(abs(C.T@t-target))<1e-6
    shift=np.cumsum(12.7e-6*(t-20)*dx)
    electrical=shaft/(.94*.877*.96)+np.maximum(q,0).sum()+head+die+8*(q<0).sum()+100
    if capacity: cool=np.array(capacity)
    feasible=all(q<=[300/max(weights),900,900])&all(-q<=cool)&(0<=head<=600)&(0<=die<=300)
    row=[name,torque,shaft,melt,water,wa+water/104.5,np.interp(30,x,t),*q,*cool,head,die,loss,shift[-1],max(t),electrical/1000,electrical/7000,feasible,error]
    detail=list(zip([name]*n,x,t,shift,(M@q),(U@load),W*(t-wa),a*(t-ambient)))
    return row,detail
if __name__=="__main__":
    series=[solve("orta"),solve("daha_dusuk",80),solve("sicak_besleme",tfeed=82),solve("soguk_besleme",tfeed=25),solve("zayif_temasta",UA=4),solve("guclu_temasta",UA=20),solve("dusuk_kayip",h=8),solve("yuksek_kayip",h=20),solve("boyutlandirma",220),solve("guclu_fan",220,hfan=50),solve("ince_ag",dx=2.5)]
    series += [solve("esit_referans",weights=(1/3,)*3),solve("sartname",220,capacity=(200,500,750))]
    write("Isil_senaryo.csv","senaryo Nm mil_W urun_W su_W su_cikis_C metal_x30_C Z1_W Z2_W Z3_W fan1_kapasite_W fan2_kapasite_W fan3_kapasite_W kafa_W kalip_W kovan_ortam_W uzama_mm zirve_C teorik_kW kWh_kg guc_yeterli denge_hatasi_W".split(),[r for r,_ in series])
    write("Isil_profil.csv","senaryo x_mm metal_C hucre_saginda_serbest_uzama_mm kontrol_W net_proses_W su_W ortam_W".split(),[r for _,d in series for r in d])
