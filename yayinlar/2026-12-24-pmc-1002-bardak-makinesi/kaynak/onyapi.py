"""Şartnamenin beklenen hacim ve sınır kutusu: python onyapi.py deneme_ag.glb cikti.json [gövde=adet ...]
Son bağımsız değişkenler, deneme yapısında eksik çıkan gövdelerdir: hacimleri aynı adlı gövdeden alınıp adetle çarpılarak eklenir.
Deneme yapısının üçgen ağından diverjans integrali; büyük basit gövdeler ayrıca formülle hesaplanır ve ağ sonucuyla karşılaştırılır."""
import sys,os,json,math; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import numpy as np, tasarim as T, kur as KUR; from denetim import aglar
def hacim(v,f): a,b,c=(v[f[:,i]]-v.mean(0) for i in range(3)); return float(np.einsum("ij,ij->i",a,np.cross(b,c)).sum()/6)
def elle(m):
    """gövde -> (formül, hacim mm³)"""
    d=lambda D,h:math.pi/4*D*D*h; X,Y,h=T.KAIDE_X,T.KAIDE_Y,T.KAIDE_KALINLIK; E={}
    E["AnaMil_govde"]=("π/4·65²·2105",d(65,2105)); E["TH_motor_fan"]=("π/4·262²·64.9",d(262,64.9)); E["TH_motor_govde"]=("π/4·258²·380 − π/4·42.2²·60",d(258,380)-d(42.2,60)); E["SA_ayak_00"]=("80·80·758.15",80*80*(790-h-.05)); E["SA_taban_00"]=("π/4·110²·24.95",d(110,24.95))
    return E
if __name__=="__main__":
    m=KUR.kur()[0]; B=aglar(sys.argv[1]); H={b[0]:hacim(b[2],b[3]) for b in B}; lo=np.min([b[2].min(0) for b in B],0); hi=np.max([b[2].max(0) for b in B],0); L=["| gövde | formül | formül mm³ | ağ mm³ | fark % |","|---|---|---:|---:|---:|"]
    for ad,(f,v) in elle(m).items(): L.append(f"| {ad} | {f} | {v:.1f} | {H[ad]:.1f} | {100*(H[ad]-v)/v:.3f} |")
    ek=[(a,int(n)) for a,n in (x.split("=") for x in sys.argv[3:])]; not_="".join(f" Deneme yapısında {n} adet `{a}` eksikti; her biri için aynı adlı gövdenin {H[a]:.1f} mm³ hacmi eklendi." for a,n in ek)
    o=dict(govde=KUR.beklenen_govde(m),hacim=sum(H.values())+sum(H[a]*n for a,n in ek),ek=not_,kutu=[lo.tolist(),hi.tolist()],elle="\n".join(L)); json.dump(o,open(sys.argv[2],"w",encoding="utf-8"),ensure_ascii=False,indent=1); print(len(B),o["govde"],o["hacim"],o["kutu"]); print(o["elle"]); print("negatif/sıfır",[k for k,v in H.items() if v<=0])
