"""Taretlerin ve ana milin atalet momenti: montaj ağından hacim integrali. python atalet.py ag.glb cikti.json
Yoğunluk gövde rengine göre atanır (V: malzeme listesi yayımlanmamış): çelik/kam/takım 7,85, döküm ve boyalı gövde 7,2, alüminyum 2,7, bronz 8,8, karton 0,8 g/cm³."""
import sys,json; import numpy as np, trimesh; import denetim as D, tasarim as T; from sc import RENK
CELIK=("MT_kiskac_kolu","AT_itici_yayi")      # beyaz boyalı ama metal olan dönen parçalar (döküm kol, yay)
YOG=dict(celik=7.85,takim=7.85,kam=7.85,siyah=7.85,dokum=7.2,mavi=7.2,turuncu=7.2,sari=7.2,kirmizi=7.2,yesil=7.2,alu=2.7,bronz=8.8,kagit=.8,beyaz=1.2,cam=1.2)
def _lin(h): c=np.array([int(h[i:i+2],16) for i in (1,3,5)])/255; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def yogunluk(c):
    c=np.asarray(c,float)[:3]; c=c/255 if c.max()>1.01 else c; k=min(RENK,key=lambda k:min(np.abs(_lin(RENK[k])-c).sum(),np.abs(np.array([int(RENK[k][i:i+2],16)/255 for i in (1,3,5)])-c).sum())); return YOG[k]
def hesapla(g):
    s=trimesh.load(g,process=False); B=D.aglar(g); ek={"MandrenTareti:1":("M",T.M0),"AgizTareti:1":("A",T.A0),"TransferTareti:1":("T",T.T0)}; J=dict(M=0.,A=0.,T=0.); W=dict(J); top=0; UZ={}
    for n,u,v,f in B:
        me=s.geometry[s.graph.get(n)[1]]; c=getattr(getattr(me.visual,"material",None),"baseColorFactor",None); ro=7.2 if n.startswith(CELIK) else yogunluk(c) if c is not None else 7.85; p=v[f]; o_=v.mean(0); p_=p-o_; vol=np.einsum("ij,ij->i",p_[:,0],np.cross(p_[:,1],p_[:,2]))/6; m=vol.sum()*ro*1e-6; top+=abs(m); UZ[u]=UZ.get(u,0)+float(m)
        a=ek.get(u) or next((ek[k] for k in ek if u.startswith(("MT_",)) and k.startswith("Mandren") or u.startswith("TT_") and k.startswith("Transfer") or u.startswith("AT_") and k.startswith("Agiz")),None)
        if a is None or u.split(":")[0] in SABIT: continue
        q=p_[:,:,:2]; S=q.sum(1); d_=o_[:2]-np.asarray(a[1]); I=vol*((q**2).sum((1,2))+(S**2).sum(1))/20+vol*(d_@d_)+vol*(S@d_)/2; J[a[0]]+=I.sum()*ro*1e-12; W[a[0]]+=m      # ∫(x²+y²)dV: gövde ortasına göre dörtyüzlü toplamı + eksene taşıma
    return {**{k:round(float(v),4) for k,v in J.items()},"kutle_kg":{k:round(float(v),1) for k,v in W.items()},"toplam_kutle_kg":round(float(top)),"uzuv_kg":{k:round(v,2) for k,v in sorted(UZ.items())}}
SABIT={"MT_ust","MT_halka","MT_segman_yatagi","MT_segman","MT_kulbutor","MT_biyel","AT_direk","TT_ray"}      # taretle dönmeyen uzuvlar
if __name__=="__main__":
    if len(sys.argv)>3: SABIT|=set(sys.argv[3].split(","))
    R=hesapla(sys.argv[1]); print({k:v for k,v in R.items() if k!="uzuv_kg"}); json.dump(R,open(sys.argv[2],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
