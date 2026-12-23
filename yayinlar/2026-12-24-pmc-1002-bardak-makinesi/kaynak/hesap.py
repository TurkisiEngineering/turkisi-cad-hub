"""Mühendislik hesapları. python hesap.py [atalet.json] cikti_klasoru
Atalet, montaj modelinin gövde hacimlerinden (atalet.py) gelir; yoksa yalnız kinematik ve geometri hesaplanır.
Yöntem: Sandex indeksleyici kataloğu (Ti, Tc), Hertz çizgi teması 190,7·√(Q·Σρ/l) (Sandex/NTN), değiştirilmiş sinüs yasası."""
import sys,os,json,math; import numpy as np; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul"))
import tasarim as T
from globoid import Globoid
HB=lambda Q,rho,l:190.7*math.sqrt(max(Q,0)*rho/l)
def endeks(I,n):
    w=2*math.pi*n/60; R={}
    for k,g,N in (("T",T.GLOB_T,5),("M",T.GLOB_M,7),("A",T.GLOB_A,7)):
        G=Globoid(**g); J=I[k] if I else None; th=np.linspace(0,1,2001); S,V,A=T.ms(th); h=2*math.pi/N; b=math.radians(T.ENDEKS_ACI)
        r=dict(basinc_acisi=round(G.basinc(),1),basinc_acisi_dis_uc=round(G.basinc(r=G.Rf+G.B/2),1),acisal_ivme=round(float(A.max()*h*(w/b)**2),1),acisal_hiz=round(float(V.max()*h*w/b),2))
        if J:
            Ti=J*A*h*(w/b)**2; Tc=Ti*V*h/b                                                       # taret ve kam mili momenti (N·m)
            f=T.yer; g0=math.radians(180)-b/2; al=[]                                              # takipçi başına normal kuvvet, basınç açısıyla
            for q in range(0,2001,20):
                gg=g0+b*th[q]; t,tp=G.tau(gg); en=9
                for j in range(-G.Z,G.Z):
                    fi=(j+.5)*G.p+G.yon*float(t)
                    if abs(G.Rf*math.sin(fi))<G.W-G.Ro*.3 and abs(fi)<math.pi/2: en=min(en,math.atan(abs(float(tp))*G.Rf/(G.C-G.Rf*math.cos(fi))))
                al.append(abs(Ti[q])*1000/(G.Rf*math.cos(en)))
            Q=max(al); r.update(J=round(J,3),Ti=round(float(Ti.max()),1),Tc_atalet=round(float(Tc.max()),1),Tc_boyut=round(float(Tc.max())*500/360,1),makara_kuvveti=round(Q),hertz=round(HB(Q,1/G.Ro+1/(G.C-G.Rf),G.B-2)),hertz_sinir="1568-1646 (Sandex, kam ≥50 HRC)")
        R[k]=r
    return R
def yasalar(n):
    R=[]; w=n*6.0                                                                                  # °/s
    birim={"ds1":1,"ds2_ek":1,"di":1,"di1":1,"ik":1,"ok":1,"sk":1,"dh_cekme":1,"yaglama":1,"dh_web":78.5,"sarma_pabuc":18,"isitici":14,"pim_sarma":T.TUTUCU_KALKIS+T.PIM_ARALIK,"pim_besleme":T.TUTUCU_KALKIS+T.PIM_ARALIK,"segman":15.5,"AT_itici":T.ITICI_STROK,"MT_kiskac":T.KISKAC_KALKIS,"mil_uzama":7.9,"devir_bardak":118.13}
    for k,y in T.Y.items():
        th=np.linspace(0,y.p,int(y.p*4)+1); s,v,a=y.vua(th); c=birim.get(k)
        R.append(dict(yasa=k,strok=round(y.strok,3),dugum=[(round(a_,1),b_) for a_,b_ in y.d],periyot=y.p,v_max=round(float(np.abs(v).max()*w*c/1000),2) if c else None,a_max=round(float(np.abs(a).max()*w*w*c/1000),1) if c else None))
    return R
def bardak():
    import is_parcasi as P
    V=lambda r2,r1,h:math.pi*h/3*(r1*r1+r1*r2+r2*r2)/1000
    return dict(yari_koni=round(T.KONI,3),taslak_ic_r=round(P.L1,2),taslak_dis_r=round(P.L2,2),taslak_aci=round(P.ACIM,3),bindirme_aci=round(P.BIND,3),disk_capi=round(T.D_MANDREN+2*T.DIP_ETEK,1),silme_hacim_ml=round(V(P.ri(T.BARDAK_BOY),P.ri(T.DIP_GIRINTI),T.BARDAK_BOY-T.DIP_GIRINTI),1),kesme_kuvveti_kN=round(29.74*math.pi*(T.D_MANDREN+2*T.DIP_ETEK)/1000,2))
def hesapla(I=None,cikti="."):
    R=dict(devir={},bardak=bardak())
    for n in (T.n_uretim,T.n_tasarim):
        d=dict(cevrim_s=round(60/n,4),durak_s=round(60/n*(360-T.ENDEKS_ACI)/360,4),endeks_s=round(60/n*T.ENDEKS_ACI/360,4),endeks=endeks(I,n),yasalar=yasalar(n)); R["devir"][n]=d
        if I:
            Tc=sum(e["Tc_boyut"] for e in d["endeks"].values()); d["ana_mil_tepe_moment_yalniz_taret_ataleti"]=round(Tc,1); d["ana_mil_burulma_MPa"]=round(16*Tc*1000/(math.pi*65**3),1); d["tepe_guc_kW"]=round(Tc*n/9550,2)
    json.dump(R,open(os.path.join(cikti,"hesap.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1); return R
if __name__=="__main__":
    a=sys.argv[1:]; I=json.load(open(a[0],encoding="utf-8")) if len(a)>1 else None; R=hesapla(I,a[-1]); print(json.dumps(R["bardak"],ensure_ascii=False)); 
    for n,d in R["devir"].items(): print(n,{k:v for k,v in d.items() if k not in("endeks","yasalar")}); [print("  ",k,v) for k,v in d["endeks"].items()]
