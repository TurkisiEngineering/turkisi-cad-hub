"""Çevrimdışı 3B görüntüleyici: python goruntuleyici.py model.sc cikti.html
Montaj ağı ve hareket SolidCraft'tan (motion.export) alınır; iş parçalarının istasyon içi biçim değişimi burada yasalardan üretilir."""
import sys,os,json,base64,gzip,math,importlib; import numpy as np, trimesh
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import tasarim as T, denetim as D; from sc import *; from iskelet import c_kol
import is_parcasi as IS
NS=181
GRUP=[("SA","Şase ve kaide",("SA_","Sase"),"sase"),("EN","Ana mil ve endeks tahriki",("EN_","AnaMil"),"endeks"),("TH","Motor, redüktör, zincir ve kayışlar",("TH_","Mil_"),"tahrik"),("MT","Mandren tareti",("MT_","MandrenTareti"),"mandren_taret"),("TT","Transfer tareti",("TT_","TransferTareti"),"transfer_taret"),("AT","Ağız tareti",("AT_","AgizTareti"),"agiz_taret"),
 ("BS","Taslak besleme ve ısıtma",("BS_",),"besleme"),("DH","Dip hazırlama",("DH_",),"dip_hazirlama"),("SR","Sarma istasyonu",("SR_",),"sarma"),("DI","Dip ısıtma",("DI_","DI1_"),"isitma"),("IK","İçe kıvırma",("IK_",),"ice_kivirma"),("DS","Dip son işlem",("DS_",),"dip_son"),("AI","Ağız istasyonları",("AI_",),"agiz_istasyon"),("IS","Karton (iş parçası)",("IS_",),"is_parcasi")]
MILG=dict(DH="DH",DI="DI",DI1="DI",IK="IK",DS="DS",OK="AI",SK="AI",YG="AI")
def grup_no(a):
    a=a.split(":")[0]
    if a.startswith("Mil_"): return [g[0] for g in GRUP].index(MILG.get(a[4:],"TH"))
    for i,g in enumerate(GRUP):
        if any(a.startswith(p) for p in g[2]): return i
    return 0
def donel_ag(rz,c,n=72):
    """(r,u) kapalı çokgenini c.z ekseni etrafında döndürür; sert kenarlı ağ"""
    q=np.array(rz); t=np.linspace(0,2*np.pi,n,endpoint=False); V=[];F=[];b=0
    for (r0,u0),(r1,u1) in zip(q,np.roll(q,-1,0)):
        if abs(r0)+abs(r1)<1e-9: continue
        for r,u in ((r0,u0),(r1,u1)): V.append(np.stack([r*np.cos(t),r*np.sin(t),np.full(n,u)],1))
        i=np.arange(n); j=(i+1)%n; F+=[np.stack([b+i,b+j,b+n+j],1),np.stack([b+i,b+n+j,b+n+i],1)]; b+=2*n
    V=np.concatenate(V); return c.o+V@c.R.T,np.concatenate(F)
def normaller(v,f,aci=35):
    """sert kenarları koruyan köşe normalleri: köşeler (konum, normal grubu) ile yeniden numaralanır"""
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); al=np.linalg.norm(fn,axis=1); k=al>1e-9; f,fn,al=f[k],fn[k],al[k]; u=fn/al[:,None]
    _,ix=np.unique(np.round(v,3),axis=0,return_inverse=True); ix=ix.ravel(); g=ix[f]; kose=g.ravel(); yuz=np.repeat(np.arange(len(f)),3); s=np.argsort(kose,kind="stable"); N=np.zeros((len(kose),3)); c=math.cos(math.radians(aci)); sinir=np.flatnonzero(np.diff(kose[s]))+1
    for blok in np.split(s,sinir):
        U=u[yuz[blok]]; m=(U@U.T)>c; N[blok]=m@(fn[yuz[blok]])
    L=np.linalg.norm(N,axis=1); L[L==0]=1; N/=L[:,None]; anahtar=np.concatenate([np.round(v[f].reshape(-1,3),3),np.round(N*60)],1); _,ilk,ters=np.unique(anahtar,axis=0,return_index=True,return_inverse=True)
    # özellik kenarları
    e=np.sort(np.stack([g,np.roll(g,-1,1)],2).reshape(-1,2),1); ey=np.repeat(np.arange(len(f)),3); ek=np.stack([ters.ravel().reshape(-1,3),np.roll(ters.ravel().reshape(-1,3),-1,1)],2).reshape(-1,2); o=np.lexsort((e[:,1],e[:,0])); e,ey,ek=e[o],ey[o],ek[o]; ayni=np.all(e[1:]==e[:-1],1); kn=[]
    i=0; son=len(e); d=np.concatenate([ayni,[False]])
    tek=~d&~np.concatenate([[False],ayni]); cift=d&~np.concatenate([[False],ayni]); ci=np.flatnonzero(cift); sert=np.einsum("ij,ij->i",u[ey[ci]],u[ey[ci+1]])<math.cos(math.radians(28)); kn=np.concatenate([ek[ci[sert]],ek[np.flatnonzero(tek)]])
    return v[f].reshape(-1,3)[ilk],N[ilk],ters.ravel().reshape(-1,3),kn
def matq(R):
    q=np.empty(4); t=np.trace(R)
    if t>0: s=math.sqrt(t+1)*2; q[:]=((R[2,1]-R[1,2])/s,(R[0,2]-R[2,0])/s,(R[1,0]-R[0,1])/s,s/4)
    else:
        i=int(np.argmax(np.diag(R))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(1e-12,1+R[i,i]-R[j,j]-R[k,k]))*2; q[i]=s/4; q[3]=(R[k,j]-R[j,k])/s; q[j]=(R[j,i]+R[i,j])/s; q[k]=(R[k,i]+R[i,k])/s
    return q
def seyrelt(v,f,h):
    """çok sık ağları köşe kümeleme ile seyreltir (yalnız görüntüleyici için; h mm)"""
    k=np.round(v/h).astype(np.int64); _,ters=np.unique(k,axis=0,return_inverse=True); ters=ters.ravel(); m=ters.max()+1; w=np.zeros((m,3)); np.add.at(w,ters,v); w/=np.bincount(ters)[:,None]; g=ters[f]; g=g[(g[:,0]!=g[:,1])&(g[:,1]!=g[:,2])&(g[:,0]!=g[:,2])]; return w,g
class Paket:
    def __init__(s): s.b=bytearray()
    def ekle(s,a): 
        while len(s.b)%4: s.b.append(0)
        o=len(s.b); s.b+=a.tobytes(); return o
def sarilan_taslak():
    """düz taslağın kanatlarla sarılması: (θ aralığı, tepe noktaları) kareleri; T3 durağından mandren k=2 üstüne"""
    c=c_kol(T.T0,T.ACI_T[3],0); xm=lambda R:T.L_TM-R; n,mz=33,9; a=math.radians(IS.ACIM/2+IS.BIND/2); fi=np.linspace(-a,a,n); L=np.linspace(IS.L1,IS.L2,mz); K=[]
    zt=T.Z_TASLAK; sK=T.sind(T.KONI); x0=T.L_TM-T.R_ETEK-IS.L1; xap=T.L_TM-(T.R_UC-(-T.D_MANDREN/2/T.tanK))     # koni tepe noktası
    for th in np.arange(0,113,3.0):
        pA,pB=float(T.Y["sarma_A"](th)),float(T.Y["sarma_B"](th)); pp=float(T.Y["sarma_pabuc"](th)); P=np.zeros((mz,n,3))
        for j,f in enumerate(fi):
            p=max(0,min(1,(pA if f<0 else pB))); psi=f/sK                                          # tam sarılı açı (alttan ölçülür)
            for i,l in enumerate(L):
                r=l*sK+(.42*max(0,f/a)*p if f>0 else 0); A=np.array([x0+l*math.cos(f),l*math.sin(f),zt+pp*0])
                w=psi*p; Rk=r/max(p,1e-3); ax=np.array([T.L_TM-(T.R_UC+T.D_MANDREN/2/T.tanK-l*T.cosd(T.KONI)),0,0]); alt=T.Z_MANDREN-r
                y=Rk*math.sin(w) if p>1e-3 else r*psi; z=alt+Rk*(1-math.cos(w)) if p>1e-3 else alt
                B=np.array([ax[0],y,z]); k=min(1,p*6); P[i,j]=A*(1-k)+B*k if p<1/6 else B
        K.append((float(th),float(th)+3.0,P))
    i,j=np.meshgrid(np.arange(mz-1),np.arange(n-1),indexing="ij"); q=(i*n+j).ravel(); F=np.concatenate([np.stack([q,q+1,q+n+1],1),np.stack([q,q+n+1,q+n],1)]); return [(a_,b_,np.array([c.p(v) for v in P_.reshape(-1,3)]),F) for a_,b_,P_ in K]
def paketle(p,cikti,ek=None,kalite=None):
    d=os.path.join(os.path.dirname(os.path.abspath(cikti)),"_gor") if not ek else ek; os.makedirs(d,exist_ok=True); kaba=os.path.join(d,"ag_g.glb").replace("\\","/")
    if not os.path.exists(kaba) or os.path.getmtime(kaba)<os.path.getmtime(p): calistir([dict(command="file.export",params=dict(path=kaba,hierarchy=True,chord=.2))],girdi=p,etiket="ag_g",klasor=d,sonuc=False)          # 0,2 mm kiriş: tarayıcı için yeterli, dosya ~1/5
    h,g=D.disa_aktar(p,d,NS,0,360,"_g"); ad,M=D.pozlar(h); ix={a:i for i,a in enumerate(ad)}; s=trimesh.load(g,process=False); B=D.aglar(g); A0=np.linalg.inv(M[0]); Q=M@A0[None]
    renk={}
    for n in s.graph.nodes_geometry:
        me=s.geometry[s.graph.get(n)[1]]; mt=getattr(me.visual,"material",None); c=np.array(getattr(mt,"baseColorFactor",None) if getattr(mt,"baseColorFactor",None) is not None else [150,155,160,255],float); c=c/255 if c.max()>1.01 else c; renk[n]=c
    pk=Paket(); oc=[];har=[];ag=[]; no={}
    def olusum(a):
        if a in no: return no[a]
        q=Q[:,ix[a]]; sab=np.allclose(q,np.eye(4)[None],atol=1e-6); hi=-1
        if not sab: X=np.array([np.r_[matq(m[:3,:3]),m[:3,3]] for m in q],np.float32); hi=len(har); har.append(dict(o=pk.ekle(X)))
        no[a]=len(oc); oc.append(dict(ad=a.split(":")[0] if a.endswith(":1") else a,h=hi,g=grup_no(a))); return no[a]
    def ekle(o,v,f,r,op,adi,**k):
        P,N,F,E=normaller(np.asarray(v,float),np.asarray(f)); lo,hi=P.min(0),P.max(0); ol=np.maximum(hi-lo,1e-6); p16=np.zeros((len(P),4),np.uint16); p16[:,:3]=np.round((P-lo)/ol*65535); n8=np.zeros((len(P),4),np.int8); n8[:,:3]=np.round(N*127)
        po=pk.ekle(p16); no_=pk.ekle(n8); io=pk.ekle(np.concatenate([F.ravel(),E.ravel()]).astype(np.uint32)); ag.append(dict(oc=o,po=po,no=no_,io=io,nv=len(P),ni=int(F.size),ne=int(E.size),lo=np.round(lo,4).tolist(),ol=np.round(ol,4).tolist(),r=[round(float(x),4) for x in r],o=round(float(op),3),ad=adi,**k))
    for n,u,v,f in B:
        if u.startswith("IS_"): continue
        if len(f)>20000: v,f=seyrelt(v,f,1.6)
        c=renk[n]; lin=np.where(c[:3]<=.0031308,c[:3]*12.92,1.055*np.maximum(c[:3],1e-9)**(1/2.4)-.055) if LINEER else c[:3]; ekle(olusum(u),v,f,lin,c[3],n)
    is_parcalari(ekle,olusum,oc)
    V=dict(ns=NS,ag=ag,oc=oc,har=har,grup=[],sinir=[np.min([a["lo"] for a in ag if oc[a["oc"]]["ad"]!="AnaMil"],0).tolist(),np.max([np.add(a["lo"],a["ol"]) for a in ag],0).tolist()])
    for k,adi,_,mod in GRUP:
        try: bilgi=getattr(importlib.import_module(mod),"BILGI","")
        except Exception: bilgi=""
        V["grup"].append(dict(k=k,ad=adi,bilgi=bilgi))
    th=np.linspace(0,360,181); ya=dict(endeks=("Taret endeksi",T.tau(th)),kanat=("Sarma kanatları",T.Y["sarma_A"](th)),pabuc=("Alt pabuç",T.Y["sarma_pabuc"](th)),cekme=("Dip çekme",T.Y["dh_cekme"](th)/44.5),kesme=("Dip kesme zımbası",(1+np.cos(np.radians(th-T.DH_FAZ)))/2),ik=("İçe kıvırma",T.Y["ik"](th)/32),ds=("Dip son işlem",(T.Y["ds1"](th)+T.Y["ds2_ek"](th))/34.2),ok=("Ağız kıvırma",T.Y["ok"](th)/32),di=("Dip ısıtma",T.Y["di"](th)/40),pim=("Besleme tutucusu",T.Y["pim_besleme"](th)),isit=("Taslak ısıtıcıları",T.Y["isitici"](th)))
    V["yasa"]={k:dict(ad=a,v=np.round(np.asarray(v,float),4).tolist()) for k,(a,v) in ya.items()}; V["serit0"]=["endeks","kanat","ok"]
    w=T.yer(T.M0,T.ACI_M[2],290); dh=T.yer(T.M0,T.ACI_M[0],460); ds=T.yer(T.M0,T.ACI_M[5],420); ag_=T.yer(T.A0,T.ACI_A[2],330); mm=lambda q,z:[float(q[0]),float(q[1]),z]
    V["bakis"]=[dict(ad="Genel",h=[250,-60,20],y=-1.15,e=.62,d=4000,gizle=[],serit=V["serit0"]),dict(ad="Üstten",h=[270,-80,100],y=-1.5708,e=1.5,d=3600,gizle=[],serit=V["serit0"]),dict(ad="Sarma",h=mm(w,240),y=math.radians(T.ACI_M[2]-16.4),e=.95,d=1000,gizle=[],serit=["endeks","pabuc","kanat"]),dict(ad="Dip hazırlama",h=mm(dh,250),y=math.radians(T.ACI_M[0]-60),e=.45,d=1000,gizle=[],serit=["endeks","kesme","cekme"]),
      dict(ad="Dip kıvırma",h=mm(ds,220),y=math.radians(T.ACI_M[5]+20),e=.5,d=1300,gizle=[],serit=["di","ik","ds"]),dict(ad="Ağız kıvırma",h=mm(ag_,240),y=math.radians(T.ACI_A[2]+10),e=.45,d=1200,gizle=[],serit=["endeks","ok","cekme"]),dict(ad="Besleme",h=[float(T.T0[0])-120,float(T.T0[1])-60,200],y=-2.1,e=.6,d=1500,gizle=[],serit=["endeks","pim","isit"]),dict(ad="Alttan tahrik",h=[150,-150,-250],y=-1.2,e=-.35,d=2700,gizle=["SA"],serit=V["serit0"])]
    V["ozet"]=f"SolidCraft montajı: {len(B)} gövde, {len(ad)} oluşum. Bir ana mil turu bir bardaktır. Döndürmek için sürükleyin, kaydırmak için sağ tuş, parça adı için tıklayın."
    son=json.dumps(V,ensure_ascii=False,separators=(",",":")).replace("</","<\\/"); iki=base64.b64encode(gzip.compress(bytes(pk.b),9)).decode(); t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"goruntuleyici_sablon.html"),encoding="utf-8").read()
    open(cikti,"w",encoding="utf-8").write(t.replace("/*VERI*/",son).replace("/*IKILI*/",iki)); print("html",round(os.path.getsize(cikti)/1e6,1),"MB, ağ",len(ag),"üçgen",sum(a["ni"] for a in ag)//3)
LINEER=True
KAG=(.93,.88,.78)
def is_parcalari(ekle,olusum,oc):
    MT,AT,TT="MandrenTareti:1","AgizTareti:1","TransferTareti:1"; th=np.linspace(0,360,181)
    ta=lambda a:olusum_g(olusum,oc,a)
    def e(o,rz,c,ad,**k): v,f=donel_ag(rz,c); ekle(ta(o),v,f,KAG,1,ad,**k)
    d0=IS.disk(False); d1=IS.disk(); g=lambda a:IS.govde(a); cek=[round(float(44.5-T.Y["dh_cekme"](t)) if t<=105 else 0.,3) for t in th]; dogr=[T.cosd(T.ACI_M[0]),T.sind(T.ACI_M[0]),0]
    e(MT,d0,IS.c_man(0),"Dip diski, çekiliyor",t0=30,t1=360,kay=cek,eks=dogr)
    e(MT,d0,IS.c_man(1),"Dip diski"); e(MT,d0,IS.c_man(2),"Dip diski",t0=0,t1=112); e(MT,d1,IS.c_man(2),"Dip diski",t0=112,t1=360)
    for a,b,v,f in sarilan_taslak(): ekle(ta(MT) if a>=14 else ta(TT),v,f,KAG,1,"Gövde taslağı, sarılıyor",t0=a,t1=b)
    son=max(b for _,b,_,_ in sarilan_taslak()); e(MT,g("duz"),IS.c_man(2),"Sarılmış gövde",t0=son,t1=360)
    for k,(once,sonra,t) in {3:("duz","duz",360),4:("duz","icekivrik",80),5:("icekivrik","icekivrik",360)}.items():
        e(MT,d1,IS.c_man(k),"Dip diski"); e(MT,g(once),IS.c_man(k),"Gövde",t0=0,t1=t)
        if t<360: e(MT,g(sonra),IS.c_man(k),"Gövde, alt kenar içe kıvrık",t0=t,t1=360)
    # devir: bardak mandrenden kalıba kayar, sonra ağız taretiyle döner
    s=T.Y["devir_bardak"]; gec=[round(float(-T.DEVIR_YOL*(1-T.ms((t-18)/94)[0])),3) for t in th]; ed=[T.cosd(T.ACI_A[0]),T.sind(T.ACI_A[0]),0]; gec=[-x for x in gec]
    for q,a in ((d1,"Dip diski"),(g("icekivrik"),"Bardak, kalıba geçiyor")): e(AT,q,IS.c_agz(0),a,kay=gec,eks=ed)
    for k,(once,sonra,t) in {1:("icekivrik","icekivrik",360),2:("icekivrik","onkivrik",88),3:("onkivrik","bitmis",88),4:("bitmis","bitmis",360)}.items():
        e(AT,d1,IS.c_agz(k),"Dip diski"); e(AT,g(once),IS.c_agz(k),"Bardak",t0=0,t1=t)
        if t<360: e(AT,g(sonra),IS.c_agz(k),"Bardak, ağzı kıvrılmış",t0=t,t1=360)
    cik=[round(float(420*T.ms((t-15)/105)[0]),2) for t in th]; e5=[T.cosd(T.ACI_A[5]),T.sind(T.ACI_A[5]),0]
    for q,a in ((d1,"Dip diski"),(g("bitmis"),"Bitmiş bardak, üflenerek çıkıyor")): e(AT,q,IS.c_agz(5),a,t0=0,t1=120,kay=cik,eks=e5)
    # düz taslaklar
    n=41; a=math.radians(IS.ACIM/2+IS.BIND/2); fi=np.linspace(-a,a,n); r0=T.L_TM-T.R_ETEK; x0=r0-IS.L1
    for k in (0,1,2):
        c=c_kol(T.T0,T.ACI_T[k],T.Z_TASLAK); L=[]
        for z in (-.21,.21):
            for l in (IS.L1,IS.L2): L.append(np.array([c.p((x0+l*math.cos(f),l*math.sin(f),z)) for f in fi]))
        v=np.concatenate(L); i=np.arange(n-1); S=lambda p,q:np.concatenate([np.stack([p*n+i,p*n+i+1,q*n+i+1],1),np.stack([p*n+i,q*n+i+1,q*n+i],1)]); F=np.concatenate([S(0,1),S(2,3),S(0,2),S(1,3)]); ekle(ta(TT),v,F,KAG,1,"Gövde taslağı",**(dict(t0=40,t1=360) if k==0 else {}))
def olusum_g(olusum,oc,a):
    """aynı harekete sahip ama 'Karton' grubunda görünen oluşum kaydı"""
    k="IS "+a
    for i,o in enumerate(oc):
        if o.get("_k")==k: return i
    j=olusum(a); oc.append(dict(ad="Karton",h=oc[j]["h"],g=len(GRUP)-1,_k=k)); return len(oc)-1
if __name__=="__main__": paketle(sys.argv[1],sys.argv[2])
