"""Havada duran parça denetimi: python temas_agi.py ag.glb [aralik_mm=0.4] [hareket.json]
1. Ev konumunda birbirine değen gövdeler bağlanır; şaseye zincirleme ulaşamayan gövdeler listelenir.
2. Tek gövde içinde kopuk parça aranır (başı gövdesinden ayrık cıvata gibi).
3. hareket.json verilirse: hiç kımıldamayan gövdeler yalnız kımıldamayanlar üzerinden şaseye, hareketli bileşenin gövdeleri yalnız kendi bileşeni üzerinden birbirine bağlı mı bakılır.
   Böylece yalnız geçen bir makaraya değdiği için bağlı görünen parça da yakalanır.
Aralık, yatak boşluklarını ve ağın eğri yüzeylerdeki kiriş payını kapsar."""
import sys,os,json,collections,re; import numpy as np; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from denetim import aglar; import fcl; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
YAY_AD=re.compile(r"(?i)yay.*_s\d+$")          # orantılı yay parçaları (iskelet.yay_takimi): ara parçalar iki uçtaki parçalar arasında, değmeden durur
BILINEN={"DS_yay_orta_":"sıkışan yayın orta halkası; yay üç rijit parçayla gösterilir, orta parça yarı hızla gider"}
# bileşen denetiminde beklenen adalar: adada bu ada sahip gövde varsa gerekçesi yazılır
BEKLENEN=[("AT_orta_direk","sabit direkler dönen taretlerin yataklarında durur, dönmelerini tork kolu önler (INST 106.1)"),("TH_motor_taban","motor kendi ayağıyla zeminde durur"),("kayis","kayışı kasnaklar taşır"),("zincir","zinciri dişliler taşır"),
 ("yay","yayı iki ucundaki parçalar taşır"),("kafes","iki rulman kafesi tek bileşende"),("DS_kartus","kartuş iğle birlikte 1. kızağın burcunda kayar")]
def parca_say(v,f):
    """üçgen ağının bağlantısız parça sayısı (köşeler 1 µm'ye yuvarlanıp birleştirilir)"""
    _,ix=np.unique(np.round(v,3),axis=0,return_inverse=True); F=ix.ravel()[f]; n=F.max()+1; return connected_components(coo_matrix((np.ones(2*len(F)),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(n,n)),directed=False)[1][F[:,0]]
def adalar(g,pay=.4,kok="SA_",bilesen=False):
    B=aglar(g); lo=np.array([b[2].min(0) for b in B])-pay/2; hi=np.array([b[2].max(0) for b in B])+pay/2; O=[]
    for b in B: m=fcl.BVHModel(); m.beginModel(len(b[2]),len(b[3])); m.addSubModel(b[2],b[3]); m.endModel(); O.append(fcl.CollisionObject(m))
    P=list(range(len(B)))
    def bul(i):
        while P[i]!=i: P[i]=P[P[i]]; i=P[i]
        return i
    ust=collections.defaultdict(list); [ust[bilesen(b[1]) if bilesen else b[1]].append(i) for i,b in enumerate(B)]
    for i in range(len(B)):
        for j in np.flatnonzero(np.all((lo<hi[i])&(hi>lo[i]),1)):
            if j<=i or bul(i)==bul(j) or (bilesen and bilesen(B[i][1])!=bilesen(B[int(j)][1])): continue
            if fcl.distance(O[i],O[int(j)],fcl.DistanceRequest(),fcl.DistanceResult())<pay: P[bul(int(j))]=bul(i)
    G=collections.defaultdict(list); [G[bul(i)].append(i) for i in range(len(B))]; K=sorted(G.values(),key=len,reverse=True); ana={bul(i) for i,b in enumerate(B) if b[0].startswith(kok)}
    if bilesen: return B,{u:[k for k in K if bilesen(B[k[0]][1])==u] for u in ust if len({bul(i) for i in ust[u]})>1}
    return B,[k for k in K if bul(k[0]) not in ana or len(k)<len(K[0])]
if __name__=="__main__":
    B,A=adalar(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else .4); print("gövde",len(B),"bağlantısız ada",len(A))
    for k in A: v=np.concatenate([B[i][2] for i in k]); print("BİLİNEN (sıkışan yayın ara sarımı)" if all(YAY_AD.search(B[i][0]) for i in k) else next((f"BİLİNEN ({q})" for p,q in BILINEN.items() if all(B[i][0].startswith(p) for i in k)),"HAVADA"),len(k),[B[i][0] for i in k][:8],"kutu",v.min(0).round().tolist(),v.max(0).round().tolist())
    kop=[(b[0],len(np.unique(parca_say(b[2],b[3])))) for b in B]; kop=[k for k in kop if k[1]>1]; print("içinde kopuk parça olan gövde",len(kop)); [print("  KOPUK",*k) for k in kop]
    if len(sys.argv)>3:
        P=collections.defaultdict(list); [P[p["occurrence"].split("/")[-1]].append(np.r_[p["pose"]["origin"],p["pose"]["x"],p["pose"]["z"]]) for q in json.load(open(sys.argv[3],encoding="utf-8"))["samples"] for p in q["positions"]]
        sabit={u for u,v in P.items() if np.ptp(np.array(v),0).max()<1e-6}; print("kımıldamayan bileşen",len(sabit),"hareketli",len(P)-len(sabit)); _,U=adalar(sys.argv[1],float(sys.argv[2]),bilesen=lambda u:"SABİT" if u in sabit else u); n=collections.Counter(); print("kendi içinde bağlı olmayan",len(U))
        for u,K in U.items():
            for k in K[1:]:
                a=[B[i][0] for i in k]; q=next((g for p,g in BEKLENEN if any(p in x for x in a)),None)
                if q is None: print("  DESTEKSİZ",u,len(k),a[:5])
                else: n[q]+=1
        for q,c in n.items(): print("   beklenen",c,"ada:",q)
