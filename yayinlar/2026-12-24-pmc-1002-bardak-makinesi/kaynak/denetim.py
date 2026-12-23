"""Tam çevrim girişim denetimi (iki aşamalı).
1) Kaba: bütün gövdelerin ağları, motion.export'tan gelen gerçek konumlarla her θ'da FCL ile karşılaştırılır (ağ payı: eş eksenli geçmeler de işaretlenir).
2) Kesin: işaretlenen çiftler, işaretlendikleri açılarda SolidCraft inspect.clearance ile B-rep yüzeyler üzerinden ölçülür.
python denetim.py model.sc cikti.json [--adim 361] [--bas 0 --son 360] [--ek inspect sayısı/çift 7]"""
import sys,os,json,argparse,time,math,importlib,collections; import numpy as np, trimesh, fcl
from concurrent.futures import ThreadPoolExecutor
from sc import *; import sc as SC
def disa_aktar(p,d,n,bas,son,ek=""):
    """ağ + konumlar; aynı model ve aralık için önceki dışa aktarım kullanılır"""
    h,g=os.path.join(d,f"hareket{ek}.json").replace("\\","/"),os.path.join(d,f"ag{ek}.glb").replace("\\","/")
    yeni=lambda f:os.path.exists(f) and os.path.getmtime(f)>os.path.getmtime(p)
    if not yeni(g): calistir([dict(command="file.export",params=dict(path=g,hierarchy=True))],girdi=p,etiket="ag"+ek,klasor=d,sonuc=False)
    if yeni(h) and json.load(open(h+".aralik"))==[n,bas,son]: return h,g
    json.dump([n,bas,son],open(h+".aralik","w")); calistir([dict(command="motion.study",params=dict(name="denetim",steps=max(n-1,2),keys=[dict(joint="J_ana",points=[[0,bas],[max(n-1,2),son]])])),dict(command="motion.export",params=dict(study="denetim",samples=n,path=h))],girdi=p,etiket="disa"+ek,klasor=d); return h,g
def pozlar(h):
    H=json.load(open(h,encoding="utf-8"))["samples"]; ad=[q["occurrence"] for q in H[0]["positions"]]; M=np.zeros((len(H),len(ad),4,4)); M[...,3,3]=1
    for i,s in enumerate(H):
        for j,q in enumerate(s["positions"]): z=q["pose"]; M[i,j,:3,0]=z["x"]; M[i,j,:3,1]=z["y"]; M[i,j,:3,2]=z["z"]; M[i,j,:3,3]=z["origin"]
    return ad,M
def aglar(g):
    """gövde adı -> (oluşum, tepe noktaları mm ev konumu dünya, üçgenler)"""
    s=trimesh.load(g,process=False); ust={}; R=[]
    for a,b,_ in s.graph.to_edgelist(): ust[b]=a
    kok=s.graph.get("m")[0] if False else None
    for n in s.graph.nodes_geometry:
        T,gn=s.graph.get(n); me=s.geometry[gn]; v=trimesh.transform_points(me.vertices,T); u=ust[n]
        while u in ust and ":" not in u: u=ust[u]
        R.append((n,u,v,np.asarray(me.faces)))
    e=np.concatenate([r[2] for r in R]); k=1000. if np.ptp(e,0).max()<50 else 1.; 
    # glTF y-yukarı -> z-yukarı
    ters=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1)*k
    return [(n,u,ters(v),f) for n,u,v,f in R]
def onek(u): u=u.split(':')[0]; return {'MandrenTareti':'MT','AgizTareti':'AT','TransferTareti':'TT','AnaMil':'EN'}.get(u,'EN' if u.startswith('Mil_') and False else u.split('_')[1 if u.startswith('Mil_') else 0])
def sinifla(R,izin,temas=.05):
    """her girişimi sınıflar: temas (<0,05 mm³), izinli (gerekçeli şekillendirme), HATA"""
    es=lambda x,b,o:b.startswith(x) or o.split(":")[0]==x or o.startswith(x)
    for r in R["girisim"]:
        z=[i for i in izin if (es(i[0],r["a"],r["oa"]) and es(i[1],r["b"],r["ob"])) or (es(i[1],r["a"],r["oa"]) and es(i[0],r["b"],r["ob"]))]
        r["sinif"]="temas" if r["hacim"]<temas else ("izinli" if z else "HATA"); r["gerekce"]=z[0][2] if z else ""
    R["ozet"]=dict(collections.Counter(r["sinif"] for r in R["girisim"])); return R
def denetle(p,d,n=361,bas=0.,son=360.,ek_say=7,yakin=0.0,surec=3,capraz=False,haric=lambda a,b:False):
    t0=time.time(); h,g=disa_aktar(p,d,n,bas,son); ad,M=pozlar(h); ix={a:i for i,a in enumerate(ad)}; B=aglar(g); th=np.linspace(bas,son,len(M)); print("gövde",len(B),"oluşum",len(ad),"örnek",len(M),f"{time.time()-t0:.0f}s",flush=True)
    A0inv=np.linalg.inv(M[0] if bas==0 else M[0]); oc=np.array([ix[u] for _,u,_,_ in B]); Q=M@A0inv[None]                    # ev konumundan bağıl dönüşüm (dünya)
    # aynı harekete sahip oluşumlar tek grup (birbirine göre durağan)
    imza=collections.OrderedDict(); gr=np.zeros(len(ad),int)
    for j in range(len(ad)): k=np.round(Q[::max(1,len(Q)//24),j],5).tobytes(); gr[j]=imza.setdefault(k,len(imza))
    O=[]; kos=np.zeros((len(B),8,3))
    for i,(a,u,v,f) in enumerate(B):
        m=fcl.BVHModel(); m.beginModel(len(v),len(f)); m.addSubModel(v,f); m.endModel(); O.append(fcl.CollisionObject(m)); lo,hi=v.min(0),v.max(0); kos[i]=[(x,y,z) for x in (lo[0],hi[0]) for y in (lo[1],hi[1]) for z in (lo[2],hi[2])]
    n_=len(B); iu,ju=np.triu_indices(n_,1); s=oc[iu]!=oc[ju]; on=np.array([onek(u) for _,u,_,_ in B]); s=s&(on[iu]!=on[ju]) if capraz else s; iu,ju=iu[s],ju[s]; dur=gr[oc[iu]]==gr[oc[ju]]; req=fcl.CollisionRequest(num_max_contacts=1); bulgu=collections.defaultdict(list); say=0
    for k in range(len(M)):
        X=Q[k][oc]; P=np.einsum("nij,nkj->nki",X[:,:3,:3],kos)+X[:,None,:3,3]; lo,hi=P.min(1)-yakin,P.max(1)+yakin
        for i in range(n_): O[i].setTransform(fcl.Transform(X[i,:3,:3],X[i,:3,3]))
        a=np.all((lo[iu]<=hi[ju])&(lo[ju]<=hi[iu]),1); a&=(~dur)|(k==0)
        for i,j in zip(iu[a],ju[a]):
            say+=1
            if yakin>0:
                r=fcl.DistanceResult(); q=fcl.distance(O[i],O[j],fcl.DistanceRequest(),r); c=q<yakin
            else: c=fcl.collide(O[i],O[j],req,fcl.CollisionResult())
            if c: bulgu[(i,j)].append(k)
    print("kaba: karşılaştırma",say,"işaretli çift",len(bulgu),f"{time.time()-t0:.0f}s",flush=True)
    # kesin aşama: her çift için en çok ek_say açı (ilk, son ve eşit aralıklı)
    is_=collections.defaultdict(list)
    for (i,j),K in bulgu.items():
        if len(K)>.85*len(M) and dur is not None: K=[K[0],K[len(K)//3],K[2*len(K)//3]]                                # sürekli geçme/kayış teması: 3 açı yeter
        s=K if len(K)<=ek_say else [K[q] for q in np.unique(np.linspace(0,len(K)-1,ek_say).round().astype(int))]
        for k in s: is_[k].append((i,j))
    ks=sorted(is_); par=[ks[a::surec] for a in range(surec)]; S=collections.defaultdict(list)
    def kos_(w):
        a,L=w
        if not L: return []
        K=[]
        for k in L: K+=[dict(command="joint.drive",params=dict(joint="J_ana",value=float(th[k]),quiet=True)),dict(command="inspect.clearance",params=dict(pairs=[[B[i][0],B[j][0]] for i,j in is_[k]],clearance=max(yakin,.0)))]
        R=calistir(K,girdi=p,etiket=f"kesin{a}",klasor=d)["results"]; return [(k,R[2*q+1]) for q,k in enumerate(L)]
    with ThreadPoolExecutor(surec) as ex:
        for L in ex.map(kos_,enumerate(par)):
            for k,r in L:
                for o in r.get("overlaps",[]): S[tuple(sorted((o.get("body_a") or o.get("a"),o.get("body_b") or o.get("b"))))].append((float(th[k]),o.get("volume_mm3",o.get("volume"))))
    ob={b[0]:b[1] for b in B}; son_=[dict(a=a,b=b,oa=ob[a],ob=ob[b],hacim=max(v or 0 for _,v in L),teta=[t for t,_ in L],en=max(L,key=lambda q:q[1] or 0)[0]) for (a,b),L in S.items()]; son_.sort(key=lambda r:-r["hacim"])
    R=dict(model=os.path.basename(p),ornek=len(M),bas=bas,son=son,govde=len(B),karsilastirma=say,isaretli=len(bulgu),kesin_olcum=sum(map(len,is_.values())),sure=time.time()-t0,girisim=son_,isaretli_ciftler=[[B[i][0],B[j][0],float(th[K[0]]),float(th[K[-1]]),len(K)] for (i,j),K in bulgu.items()]); print("kesin: gerçek girişim",len(son_),f"{time.time()-t0:.0f}s",flush=True); return R
if __name__=="__main__":
    A=argparse.ArgumentParser(); A.add_argument("m"); A.add_argument("c"); A.add_argument("--adim",type=int,default=361); A.add_argument("--bas",type=float,default=0); A.add_argument("--son",type=float,default=360); A.add_argument("--ek",type=int,default=7); A.add_argument("--capraz",action="store_true"); o=A.parse_args(); d=os.path.join(os.path.dirname(os.path.abspath(o.c)),"_denetim"); os.makedirs(d,exist_ok=True)
    R=denetle(o.m,d,o.adim,o.bas,o.son,o.ek,capraz=o.capraz); import kur; R=sinifla(R,kur.izin()); print(R["ozet"]); json.dump(R,open(o.c,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for r in R["girisim"][:60]: print(f"  {r['sinif']:6s} {r['a']} | {r['b']}  {r['hacim']:.3f} mm³  θ={r['en']:.0f}  ({len(r['teta'])} açı)")
