"""Tam çevrim çakışma denetimi.  python cakisma.py model.sc klasor cikti.json [--ornek 361] [--surec 3] [--kesinsiz]
1) Model ağı ve bütün parçaların dünya konumu SolidCraft'tan alınır (file.export + motion.export); konumlar gerçek mafsal çözümüdür.
2) Her örnek açıda sınır kutuları, sonra üçgen ağları (FCL) karşılaştırılır. Birbirine göre duran çiftler bir kez, hareketliler her farklı bağıl konumda bakılır.
3) Değen her çiftin ortak hacmi hesaplanır (Manifold). Ortalama derinlik = 2·hacim / yüzey. Ağ, eğri yüzeyi kirişlerle çizdiği için aynı çaplı mil-burç da yüzde birkaç mm iç içe görünür.
4) Derinliği ESIK'i aşan çiftler SolidCraft'ta kesin yüzeylerle, ağa göre en derin en çok 3 ayrı açıda yeniden ölçülür. Son karar kesin ölçümündür.
Bellek: ağlar diske bir kez yazılır, işler küçük parçalar halinde kısa ömürlü süreçlerde koşar; bellek biterse kalan parçalar yeniden denenir.
Sınıflar: temas | izinli (gerekçesi modülün IZIN listesinde) | HATA"""
import sys,os,json,time,argparse,collections,re; import numpy as np
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
from denetim import disa_aktar,pozlar,aglar; import fcl,trimesh,manifold3d as mf
from concurrent.futures import ProcessPoolExecutor,as_completed
from concurrent.futures.process import BrokenProcessPool
ESIK=0.01; TEMAS=0.002          # mm: ağ ölçümünde kesin ölçüme gönderme sınırı; kesin ölçümde temas sayılan ortalama derinlik
def hazirla(h,g):
    ad,M=pozlar(h); Q=M@np.linalg.inv(M[0])[None]; ix={a:i for i,a in enumerate(ad)}; B=aglar(g); oc=np.array([ix[b[1]] for b in B]); return ad,Q,B,oc
def adaylar(Q,B,oc,pay=1e-3):
    """(i,j) -> farklı bağıl konumların örnek numaraları"""
    n=len(B); lo=np.array([b[2].min(0) for b in B]); hi=np.array([b[2].max(0) for b in B]); kos=np.stack([np.stack([(lo,hi)[a][:,0],(lo,hi)[b][:,1],(lo,hi)[c][:,2]],1) for a in (0,1) for b in (0,1) for c in (0,1)],1)
    im={}; gr=np.array([im.setdefault(np.round(Q[:,o],4).tobytes(),len(im)) for o in range(Q.shape[1])])[oc]; iu,ju=np.triu_indices(n,1); dur=gr[iu]==gr[ju]; C=collections.defaultdict(list)
    for t in range(len(Q)):
        X=Q[t][oc]; p=np.einsum("nij,nkj->nki",X[:,:3,:3],kos)+X[:,None,:3,3]; a,b=p.min(1)-pay,p.max(1)+pay; k=np.all((a[iu]<b[ju])&(a[ju]<b[iu]),1)&((t==0)|~dur)
        for i,j in zip(iu[k],ju[k]): C[(int(i),int(j))].append(t)
    return C,len(im)
def yaz(d,Q,B,oc):
    """ağları ve konumları süreçlerin ortak okuyacağı düz dizilere yazar"""
    y=os.path.join(d,"_tarama_"); np.save(y+"v.npy",np.concatenate([b[2] for b in B])); np.save(y+"f.npy",np.concatenate([b[3] for b in B]).astype(np.int32)); np.save(y+"q.npy",Q); np.save(y+"oc.npy",oc)
    json.dump(dict(ad=[[b[0],b[1]] for b in B],v=np.cumsum([0]+[len(b[2]) for b in B]).tolist(),f=np.cumsum([0]+[len(b[3]) for b in B]).tolist()),open(y+"ad.json","w",encoding="utf-8"))
class Aglar:
    def __init__(s,d): y=os.path.join(d,"_tarama_"); s.v=np.load(y+"v.npy",mmap_mode="r"); s.f=np.load(y+"f.npy",mmap_mode="r"); s.i=json.load(open(y+"ad.json",encoding="utf-8"))
    def __getitem__(s,i): I=s.i; return (*I["ad"][i],np.array(s.v[I["v"][i]:I["v"][i+1]]),np.array(s.f[I["f"][i]:I["f"][i+1]]))
def _is(arg):
    d,P=arg; B=Aglar(d); Q=np.load(os.path.join(d,"_tarama_q.npy"),mmap_mode="r"); oc=np.load(os.path.join(d,"_tarama_oc.npy")); O={}; Mm={}; R=[]; say=0
    def o(i):
        if i not in O: v,f=B[i][2:]; m=fcl.BVHModel(); m.beginModel(len(v),len(f)); m.addSubModel(v,f); m.endModel(); O[i]=fcl.CollisionObject(m)
        return O[i]
    def man(i):
        if i not in Mm: m=trimesh.Trimesh(*B[i][2:],process=True); m.merge_vertices(digits_vertex=4); Mm[i]=mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
        return Mm[i]
    for (i,j),K in P:
        K=np.asarray(K); rel=np.linalg.inv(Q[K,oc[i]])@Q[K,oc[j]]; _,u=np.unique(np.round(rel[:,:3].reshape(len(K),-1),4),axis=0,return_index=True); u=np.sort(u); d=[]
        o(i).setTransform(fcl.Transform())
        for q in u:
            o(j).setTransform(fcl.Transform(rel[q,:3,:3],rel[q,:3,3])); say+=1
            if fcl.collide(O[i],O[j],fcl.CollisionRequest(),fcl.CollisionResult()): d.append(q)
        if not d: continue
        e=(0.,0,None,0.); Y=[]
        for q in [d[a] for a in np.unique(np.linspace(0,len(d)-1,48).round().astype(int))]:
            k=man(i)^man(j).transform(rel[q,:3,:4]); v=k.volume()
            y=2*v/max(k.surface_area(),1e-9) if v>1e-6 else 0.; Y.append((y,int(K[q])))
            if y>e[3]: b=np.array(k.bounding_box()).reshape(2,3); X=Q[K[q],oc[i]]; e=(v,K[q],[round(float(z),1) for z in X[:3,:3]@b.mean(0)+X[:3,3]],y)          # en kötü an = en derin an; hacme göre seçmek ince köşe girişimini kaçırıyor
        du=[x for x in (str(man(i).status()),str(man(j).status())) if "noerror" not in x.lower().replace(" ","")]
        A=[]; [A.append(q) for y,q in sorted(Y,reverse=True) if (y>ESIK or not A) and len(A)<3 and all(abs(q-z)>4 for z in A)]; (na,ua),(nb_,ub)=B.i["ad"][i],B.i["ad"][j]
        R.append(dict(a=na,b=nb_,oa=ua,ob=ub,ornekler=A,hacim=float(e[0]),ornek=int(e[1]),yer=e[2],derinlik=float(e[3]),konum=len(u),degen=len(d),ilk=int(K[d[0]]),son=int(K[d[-1]]),hareketli=len(u)>1,ag_sorunu=du))
    return R,say
def esles(x,b,o): return b.startswith(x) or o.split(":")[0]==x or o.startswith(x)
def gerekce(r,izin): return next((z[2] for z in izin if (esles(z[0],r["a"],r["oa"]) and esles(z[1],r["b"],r["ob"])) or (esles(z[1],r["a"],r["oa"]) and esles(z[0],r["b"],r["ob"]))),"")
def adlar(p):
    """ağdaki gövde (ad, yerleşim) -> SolidCraft gövde adı. Ağda bileşen kopyalarının gövdeleri X_1, X_2… olur; SolidCraft'ta X (MT:1/MT_kiskac:2)"""
    N={b["name"] for b in json.load(open(os.path.splitext(p)[0]+"_eval.json",encoding="utf-8"))["bodies"]}; I=collections.defaultdict(list)
    for x in N:
        if (e:=re.fullmatch(r"(.*) \((?:.*/)?([^/()]+:\d+)\)",x)): I[(e[1],e[2])].append(x)
    def ad(a,o):
        for t in (a,re.sub(r"_\d+$","",a)):
            if len(z:=I.get((t,o),[]))==1: return z[0]
        if a in N: return a
        raise KeyError(f"gövde adı eşlenemedi: {a} {o}")
    return ad
def kesin(p,d,L,th,surec=2,parca=12):
    """L: çiftler; her biri en kötü açısında SolidCraft'ın kesin yüzeyleriyle, ayrı komutla ölçülür. Ara sonuç klasöre yazılır; yarıda kalırsa kaldığı yerden sürer."""
    from sc import calistir; from concurrent.futures import ThreadPoolExecutor
    ad=adlar(p); dam=f"{os.path.basename(p)}|{os.path.getsize(p)}|{os.path.getmtime(p):.0f}"; dos=os.path.join(d,"_kesin_ara.json"); ara=json.load(open(dos,encoding="utf-8")) if os.path.exists(dos) else {}; ara=ara if ara.get("model")==dam else dict(model=dam)
    an=lambda r,k:f"{r['a']}|{r['b']}|{k}|{len(th)}"; aci=lambda r:r["ornekler"] if r["hareketli"] else [0]
    A=collections.defaultdict(list); [A[k].append(r) for r in L for k in aci(r) if an(r,k) not in ara]; I=[(k,v[a:a+parca]) for k,v in sorted(A.items()) for a in range(0,len(v),parca)]
    Y=[]; [Y.append([x]) if not Y or sum(len(q[1]) for q in Y[-1])+len(x[1])>2*parca else Y[-1].append(x) for x in I]          # bir süreç en çok 2·parca çift
    def kos(w):
        s,J=w; K=[]; Z=[]; son=0.; U=[]          # J_ana en çok 10°'lik adımlarla sürülür: büyük atlamada çözücü hata vermeden yolda durabiliyor
        for k,v in J:
            for t in np.linspace(son,float(th[k]),int(np.ceil(abs(th[k]-son)/10-1e-9))+1)[1:]: K.append(dict(command="joint.drive",params=dict(joint="J_ana",value=float(t),quiet=True)))
            son=float(th[k]); U.append((len(K)-1,son))
            for r in v: Z.append((len(K),r,k)); K.append(dict(command="inspect.clearance",params=dict(pairs=[[ad(r["a"],r["oa"]),ad(r["b"],r["ob"])]],clearance=0,min_volume=1e-4,tolerance=1e-4)))
        S=calistir(K,girdi=p,etiket=f"kesin{s}",klasor=d)
        for i,t in U:
            if i>=0 and K[i]["command"]=="joint.drive" and abs(S["results"][i]["values"][0]["value"]-t)>1e-3: raise RuntimeError(f"ana mil {t}° yerine {S['results'][i]['values'][0]['value']}° konumunda kaldı")
        for i,r,k in Z:
            q=S["results"][i]; x=(q.get("overlaps") or [None])[0]; bos=bool(q.get("unchecked")); ara[an(r,k)]=[None if bos else float(x["volume_mm3"] or 0) if x else 0.,None if bos else 2*float(x["volume_mm3"] or 0)/max(x.get("area_mm2") or 0,1e-9) if x else 0.,round(S["timings"][i]["ms"])]
        json.dump(ara,open(dos,"w",encoding="utf-8"),ensure_ascii=False)
    with ThreadPoolExecutor(surec) as e: list(e.map(kos,enumerate(Y)))
    for r in L:
        X=[(*ara[an(r,k)],k) for k in aci(r)]; r["kesin_acilar"]=[[round(float(th[x[3]]),2),x[1]] for x in X]; e=next((x for x in X if x[1] is None),None) or max(X,key=lambda x:x[1]); r["kesin_hacim"],r["kesin_derinlik"],r["kesin_ms"]=e[:3]; r["ornek"]=e[3] if r["hareketli"] else r["ornek"]
def ince(p,d,L,kiris=.001):
    """SolidCraft'ın kesişim hesabı çakışık yüzeylerde sonuç vermezse: iki gövde 0,001 mm kirişle yeniden ağa çevrilip aynı konumda kesiştirilir"""
    from sc import calistir; ad=adlar(p); Q=np.load(os.path.join(d,"_tarama_q.npy"),mmap_mode="r"); oc=np.load(os.path.join(d,"_tarama_oc.npy")); I=json.load(open(os.path.join(d,"_tarama_ad.json"),encoding="utf-8"))["ad"]; yer={tuple(x):i for i,x in enumerate(I)}
    G=sorted({(r[a],r[o]) for r in L for a,o in (("a","oa"),("b","ob"))}); y=lambda i:os.path.join(d,f"_ince{i}.glb").replace("\\","/"); calistir([dict(command="file.export",params=dict(path=y(i),bodies=[ad(*g)],chord=kiris,hierarchy=False)) for i,g in enumerate(G)],girdi=p,etiket="ince",klasor=d,sonuc=False); M={}
    for i,g in enumerate(G):
        s=trimesh.load(y(i),process=False); V=[]; F=[]; n=0
        for x in s.graph.nodes_geometry: T,gn=s.graph.get(x); m=s.geometry[gn]; v=trimesh.transform_points(m.vertices,T); V.append(np.stack([v[:,0],-v[:,2],v[:,1]],1)*1000); F.append(np.asarray(m.faces)+n); n+=len(v)
        v=np.concatenate(V).astype(np.float32); f=np.concatenate(F); _,ix,inv=np.unique(v,axis=0,return_index=True,return_inverse=True); f=inv.ravel()[f]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; M[g]=mf.Manifold(mf.Mesh(v[ix],f.astype(np.uint32)))
    for r in L:
        a,b=(r["a"],r["oa"]),(r["b"],r["ob"]); q=r["ornek"] if r["hareketli"] else 0; rel=np.linalg.inv(Q[q,oc[yer[a]]])@Q[q,oc[yer[b]]]; k=M[a]^M[b].transform(rel[:3,:4]); v=k.volume(); r["kesin_hacim"]=v; r["kesin_derinlik"]=2*v/max(k.surface_area(),1e-9) if v>1e-6 else 0.; r["kesin_yol"]=f"{kiris} mm kirişli ağ ({M[a].status()}, {M[b].status()})"
def denetle(p,d,n=361,surec=3,kesinli=True,izin=()):
    t0=time.time(); h,g=disa_aktar(p,d,n,0.,360.); ad,Q,B,oc=hazirla(h,g); th=np.linspace(0,360,len(Q)); C,ng=adaylar(Q,B,oc); print(f"gövde {len(B)}, yerleşim {len(ad)}, bağımsız hareket {ng}, açı {len(Q)}, yakın çift {len(C)}  {time.time()-t0:.0f}s",flush=True)
    P=sorted(C.items()); w=[(len(K)*(len(B[i][3])+len(B[j][3]))**.5) for (i,j),K in P]; m=8*surec; s=np.cumsum(w)/sum(w); D=[[P[a] for a in np.flatnonzero((s>q/m-1e-12)&(s<=(q+1)/m+1e-12))] for q in range(m)]; D=[x for x in D if x]; nb,nc=len(B),len(C); yaz(d,Q,B,oc); del B,Q,C,P,w,s
    kalan=dict(enumerate(D)); T={}; tur=0
    while kalan:
        try:
            with ProcessPoolExecutor(surec if tur<2 else 1,max_tasks_per_child=1) as e:
                for x in as_completed(F:={e.submit(_is,(d,v)):k for k,v in kalan.items()}): T[F[x]]=x.result(); print(f"  parça {len(T)}/{len(D)}  {time.time()-t0:.0f}s",flush=True)
        except (BrokenProcessPool,MemoryError) as x:
            tur+=1; print("  süreç düştü, kalan parçalar yeniden",type(x).__name__,flush=True); time.sleep(20)
            if tur>8: raise
        kalan={k:v for k,v in kalan.items() if k not in T}
    R=[r for k in sorted(T) for r in T[k][0]]; say=sum(T[k][1] for k in T)
    print(f"bağıl konum denetimi {say}, değen çift {len(R)}  {time.time()-t0:.0f}s",flush=True)
    for r in R: r["gerekce"]=gerekce(r,izin)
    L=[r for r in R if (r["derinlik"]>ESIK or r["ag_sorunu"]) and not r["gerekce"]]
    if kesinli and L:
        kesin(p,d,L,th); z=[r for r in L if r["kesin_derinlik"] is None]
        if z: print(f"kesin yüzeyle ölçülemeyen {len(z)} çift ince ağla ölçülüyor",flush=True); ince(p,d,z)
    for r in R:
        k=r.get("kesin_derinlik","yok"); r["teta"]=float(th[r["ornek"]]); r["sinif"]="izinli" if r["gerekce"] and r["derinlik"]>TEMAS else "temas" if (k=="yok" and r["derinlik"]<=ESIK) or (k not in("yok",None) and k<=TEMAS) else "ölçülemedi" if k is None else "HATA"
    R.sort(key=lambda r:-r["hacim"]); O=dict(model=os.path.basename(p),aci=len(th),govde=nb,yakin_cift=nc,konum_denetimi=say,degen=len(R),kesin_olculen=len(L),esik_mm=ESIK,temas_mm=TEMAS,ozet=dict(collections.Counter(r["sinif"] for r in R)),sure_s=round(time.time()-t0),ciftler=R); print(O["ozet"],f"{time.time()-t0:.0f}s"); return O
def goster(O,tum=False):
    for r in O["ciftler"]:
        if r["sinif"] in("HATA","ölçülemedi") or tum: print(" ",r["sinif"],r["a"],"|",r["b"],f"hacim {r['hacim']:.2f} derinlik {r['derinlik']:.3f}",f"kesin {r['kesin_derinlik']:.4f}" if r.get("kesin_derinlik") is not None else "","θ%.0f"%r["teta"],f"{r['degen']}/{r['konum']} konum",r["yer"])
if __name__=="__main__":
    A=argparse.ArgumentParser(); A.add_argument("m"); A.add_argument("d"); A.add_argument("c"); A.add_argument("--ornek",type=int,default=361); A.add_argument("--surec",type=int,default=3); A.add_argument("--kesinsiz",action="store_true"); o=A.parse_args(); import kur
    O=denetle(o.m,o.d,o.ornek,o.surec,not o.kesinsiz,kur.izin()); json.dump(O,open(o.c,"w",encoding="utf-8"),ensure_ascii=False,indent=0); goster(O)
