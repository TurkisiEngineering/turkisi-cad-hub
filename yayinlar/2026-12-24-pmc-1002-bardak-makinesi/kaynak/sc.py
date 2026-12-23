"""SolidCraft komut betiği kurucusu. Her uzuv (birlikte hareket eden parçalar) bir bileşen, her parça bir gövdedir.
Tüm yardımcılar yerel çerçeve (Cerceve) alır ve dünya koordinatında komut yazar."""
import json,math,subprocess,os,time
import numpy as np
RENK=dict(dokum="#5b6770",celik="#c9ced2",takim="#dfe3e6",kam="#8d99a3",bronz="#b98a45",mavi="#1f5fa8",turuncu="#e8742c",sari="#e9b200",siyah="#22262a",alu="#aeb6bd",kirmizi="#b8322a",yesil="#3f8f5b",kagit="#f1e6d0",cam="#a8d8ff",beyaz="#eef1f3")
PBR=dict(celik=(1,.25),takim=(1,.18),kam=(1,.3),bronz=(1,.35),alu=(.9,.38),dokum=(.3,.55),siyah=(.2,.6),mavi=(.1,.5),turuncu=(.1,.45),sari=(.05,.5),kirmizi=(.1,.45),yesil=(.1,.5),kagit=(0,.9),beyaz=(0,.6))
def birim(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def fl(v): return [round(float(x),6)+0.0 for x in v]
class Cerceve:
    """Yerel eksen takımı: o orijin, x,y,z birim vektörler (dünya). x, z'ye dik olacak biçimde düzeltilir."""
    def __init__(s,o=(0,0,0),x=(1,0,0),z=(0,0,1)):
        s.o=np.asarray(o,float); s.z=birim(z); x=np.asarray(x,float); x=x-s.z*(x@s.z)
        if np.linalg.norm(x)<1e-6: x=np.array([0,0,1.])-s.z*s.z[2] if abs(s.z[2])<.9 else np.array([1.,0,0])-s.z*s.z[0]
        s.x=birim(x); s.y=np.cross(s.z,s.x); s.R=np.stack([s.x,s.y,s.z],1)
    def p(s,v): return s.o+s.R@np.asarray(v,float)          # yerel nokta -> dünya
    def v(s,v): return s.R@np.asarray(v,float)              # yerel yön -> dünya
    def yerel(s,p): return s.R.T@(np.asarray(p,float)-s.o)
    def oteki(s,o=(0,0,0),x=(1,0,0),z=(0,0,1)): return Cerceve(s.p(o),s.v(x),s.v(z))
    def don(s,aci,eksen=(0,0,1),nokta=(0,0,0)):
        """yerel eksen/nokta etrafında döndürülmüş çerçeve"""
        k=birim(eksen); a=math.radians(aci); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); R=np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
        n=np.asarray(nokta,float); return Cerceve(s.p(n-R@n),s.v(R[:,0]),s.v(R[:,2]))
DUNYA=Cerceve()
def don_nokta(p,o,eksen,aci):
    k=birim(eksen); a=math.radians(aci); w=np.asarray(p,float)-np.asarray(o,float); return np.asarray(o,float)+w*math.cos(a)+np.cross(k,w)*math.sin(a)+k*(k@w)*(1-math.cos(a))
class Model:
    def __init__(s): s.k=[]; s.n=0; s.et=None; s.bilesenler={}; s.govdeler={}; s.mafsallar={}
    def komut(s,c,**p): s.k.append({"command":c,"params":p}); return s
    def _ad(s,on): s.n+=1; return f"{on}_{s.n}"
    # ---- bileşen
    def grup(s,ad,ust="root"):
        """yalnız ağaç düzeni için, sabit"""
        s.komut("component.create",name=ad,parent=ust,activate=True,grounded=True); s.bilesenler[ad]=dict(sabit=True,grup=True); return ad
    def uzuv(s,ad,grup="root",sabit=False):
        """yeni uzuv bileşeni; sonraki gövdeler buraya"""
        assert ad not in s.bilesenler,ad
        s.komut("component.create",name=ad,parent=grup,activate=True,grounded=sabit); s.bilesenler[ad]=dict(sabit=sabit,grup=False,ust=grup); s.et=ad; return ad
    def ac(s,ad): s.komut("component.activate",component=ad); s.et=ad; return ad
    def _op(s,ad,op,hedef):
        """op: new | join | cut | intersect"""
        if op=="new":
            assert ad not in s.govdeler,ad; s.govdeler[ad]=s.et; return dict(name=ad,operation="new",body_name=ad)
        h=hedef if isinstance(hedef,list) else [hedef]; return dict(name=s._ad(f"{h[0]}_{op}"),operation=op,targets=h)
    # ---- katılar
    def sil(s,ad,d,p,eksen,boy,c=DUNYA,op="new",h=None):
        """silindir: p taban merkezi, eksen yönünde boy (yerel)"""
        s.komut("solid.cylinder",diameter=float(d),height=float(boy),base=fl(c.p(p)),axis=fl(birim(c.v(eksen))),**s._op(ad,op,h)); return ad
    def boru(s,ad,D,d,p,eksen,boy,c=DUNYA):
        s.sil(ad,D,p,eksen,boy,c); e=birim(eksen); s.sil(None,d,np.asarray(p)-e*1,eksen,boy+2,c,"cut",ad); return ad
    def delik(s,h,d,p,eksen,boy,c=DUNYA): return s.sil(None,d,p,eksen,boy,c,"cut",h)
    def eskiz(s,ad,c): s.komut("sketch.create",plane=dict(origin=fl(c.o),x_dir=fl(c.x),y_dir=fl(c.y)),name=ad)
    def kutu(s,ad,x,y,z,c=DUNYA,op="new",h=None):
        """yerel aralıklarla dikdörtgen prizma"""
        x,y,z=sorted(x),sorted(y),sorted(z); R=np.abs(c.R)
        if np.allclose(np.sort(R,1)[:,2],1,rtol=0,atol=1e-9):          # rtol=0: 0,1° dönük çerçeve eksene paralel sayılmasın
            A=np.array([c.p((a,b,d)) for a in x for b in y for d in z]); lo,hi=A.min(0),A.max(0); b=hi-lo
            s.komut("solid.box",corner=fl(lo),length=float(b[0]),width=float(b[1]),height=float(b[2]),**s._op(ad,op,h)); return ad
        return s.profil(ad,c.oteki((0,0,z[0])),[(x[0],y[0]),(x[1],y[0]),(x[1],y[1]),(x[0],y[1])],z[1]-z[0],op=op,h=h)
    def profil(s,ad,c,nok,boy,delikler=(),op="new",h=None,cember=None,simetrik=False):
        """c çerçevesinin x-y düzleminde kapalı çokgen (nok) veya cember=(x,y,d); +z yönünde boy kadar uzatma. delikler=[(x,y,d)]"""
        e=s._ad("es"); s.eskiz(e,c)
        if nok is not None: s.komut("sketch.line",points=[fl(q) for q in nok],closed=True)
        if cember: s.komut("sketch.circle.center",center=fl(cember[:2]),radius=float(cember[2])/2)
        for (x,y,d) in delikler: s.komut("sketch.circle.center",center=fl((x,y)),radius=float(d)/2)
        s.komut("sketch.finish"); p=dict(sketch=e,distance=float(boy),**s._op(ad,op,h))
        if simetrik: p["direction"]="symmetric"
        s.komut("solid.extrude",**p); return ad
    def egri_profil(s,ad,c,nok,boy,op="new",h=None,delikler=(),eskiz_ad=None):
        """kapalı düzgün eğri (spline) profil; kam gövdeleri için. eskiz adı döner"""
        e=eskiz_ad or s._ad("es"); s.eskiz(e,c); s.komut("sketch.spline.fit_point",points=[fl(q) for q in nok],periodic=True)
        for (x,y,d) in delikler: s.komut("sketch.circle.center",center=fl((x,y)),radius=float(d)/2)
        s.komut("sketch.finish"); s.komut("solid.extrude",sketch=e,distance=float(boy),**s._op(ad,op,h)); return e
    def donel(s,ad,c,rz,op="new",h=None,aci=360):
        """c'nin z ekseni etrafında döndürülen kapalı (r,z) çokgeni"""
        e=s._ad("es"); k=Cerceve(c.o,c.x,-c.y)      # eskiz x=r, eskiz y=c.z
        s.eskiz(e,k); s.komut("sketch.line",points=[fl(q) for q in rz],closed=True); s.komut("sketch.finish")
        s.komut("solid.revolve",sketch=e,axis=dict(origin=fl(c.o),dir=fl(c.z)),angle=f"{aci} deg",**s._op(ad,op,h)); return ad
    def birlestir(s,hedef,araclar,op="join",sakla=False): s.komut("solid.combine",target=hedef,tools=araclar if isinstance(araclar,list) else [araclar],operation=op,keep_tools=sakla,name=s._ad(f"{hedef}_{op}"))
    def yuvarla(s,govde,noktalar,r,c=DUNYA): s.komut("solid.fillet",body=govde,edges=[fl(c.p(q)) for q in noktalar],radius=float(r),name=s._ad(f"{govde}_rad"))
    def daire_desen(s,govdeler,c,adet,birlesik=False,aci=360): s.komut("solid.pattern.circular",bodies=govdeler,axis=dict(origin=fl(c.o),dir=fl(c.z)),count=adet,angle=f"{aci} deg",name=s._ad("desen"),**({"join":True} if birlesik else {}))
    # ---- kopya yerleşim
    def kopya(s,ad,adet,o,eksen,aci):
        """aynı bileşeni eksen etrafında aci*k döndürerek yerleştir. adlar ad:2, ad:3 ..."""
        for k in range(1,adet):
            s.komut("occurrence.copy",component=ad); s.komut("occurrence.move",occurrence=f"{ad}:{k+1}",axis=fl(birim(eksen)),origin=fl(o),angle=math.radians(aci*k))
    # ---- mafsallar (dünya koordinatı; a taşıyan, b taşınan)
    def _oc(s,a): return a if ":" in a else a+":1"
    def mafsal(s,tip,ad,a,b,p,z,c=DUNYA,sinir=None,x=None):
        w=fl(c.p(p)); q=fl(birim(c.v(z))); k=dict(point=w,z=q)
        X=np.asarray(c.v(x) if x is not None else (1.0,0,0),float)                  # x verilmezse SolidCraft döndürülmüş kopyayı başlangıç yönüne çevirir: her zaman ver
        if x is None and abs(q[0])>.9: X=np.array([0,1.0,0])
        k["x"]=fl(birim(X-np.dot(X,q)*np.asarray(q)))
        d=dict(type=tip,name=ad,flip=True,quiet=True,a=dict(occurrence=s._oc(a),**k),b=dict(occurrence=s._oc(b),**k))
        if sinir: d["limits"]=[list(q) if q else None for q in sinir]
        assert ad not in s.mafsallar,ad; s.mafsallar[ad]=dict(tip=tip,a=a,b=b); s.komut("joint.create",**d); return ad
    def donme(s,ad,a,b,p,z,c=DUNYA,**k): return s.mafsal("revolute",ad,a,b,p,z,c,**k)
    def kayma(s,ad,a,b,p,z,c=DUNYA,**k): return s.mafsal("slider",ad,a,b,p,z,c,**k)
    def silindirik(s,ad,a,b,p,z,c=DUNYA,**k): return s.mafsal("cylindrical",ad,a,b,p,z,c,**k)
    def kuresel(s,ad,a,b,p,z=(0,0,1),c=DUNYA,**k): return s.mafsal("ball",ad,a,b,p,z,c,**k)
    def kaynak(s,ad,a,b,p,z=(0,0,1),c=DUNYA): return s.mafsal("rigid",ad,a,b,p,z,c)
    def bagla(s,a,b,oran,ofset=0): s.komut("joint.motion_link",a=a,b=b,ratio=float(oran),offset=float(ofset),quiet=True)
    def kam_bag(s,kam_mafsal,takipci_mafsal,eskiz,uc,yaricap,takipci,z,c=DUNYA,flip=None):
        """fiziksel kam bağlantısı: uc makara merkezi (yerel), z makara/hareket ekseni"""
        p=dict(a=kam_mafsal,b=takipci_mafsal,profile=dict(sketch=eskiz),follower="roller" if yaricap else "knife",tip=dict(occurrence=s._oc(takipci),point=fl(c.p(uc)),z=fl(birim(c.v(z)))),quiet=True)
        if yaricap: p["radius"]=float(yaricap)
        if flip is not None: p["flip"]=flip
        s.komut("joint.cam",**p)
    # ---- görünüm
    def renk(s,ad,*govde,opak=1.0):
        h=RENK[ad]; p=dict(bodies=list(govde),color=h,opacity=opak)
        if opak==1: m=PBR.get(ad,(.1,.5)); p["pbr"]=dict(metallic=m[0],roughness=m[1],dielectric_ior=1.5)
        s.komut("appearance.assign",**p)
    def parametre(s,ad,ifade,aciklama=""): s.komut("parameters.add",name=ad,expression=str(ifade),comment=aciklama)
# ---------------------------------------------------------------- kam profilleri
def _ofset(P,r,ic):
    """kapalı merkez eğrisinin (N,2) r kadar içe (ic=True) ya da dışa ofseti; saat tersi sıralı varsayılmaz"""
    n=len(P); d=(np.roll(P,-1,0)-np.roll(P,1,0)); t=d/np.linalg.norm(d,axis=1)[:,None]; N=np.stack([t[:,1],-t[:,0]],1)
    alan=0.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]); N=N if alan>0 else -N   # dış normal
    return P+(-r if ic else r)*N
def kam_oteleme(rho,yon_aci,donus,r_makara,N=240,ic=True):
    """Düzlemsel kam, doğrultusu merkezden geçen öteleme takipçisi. rho(ψ°)= makara merkezinin kam ekseninden uzaklığı,
    yon_aci: takipçi doğrultusu (kam düzleminde °), donus: ana mil θ'sına göre kam dönüş yönü ±1. θ=0 konumundaki profil noktaları döner (merkez eğrisi, profil)."""
    th=(np.arange(N)+.5)*360/N; r=np.asarray(rho(th),float); a=np.radians(yon_aci-donus*th); M=np.stack([r*np.cos(a),r*np.sin(a)],1); return M,_ofset(M,r_makara,ic)
def kam_salinim(konum,donus,r_makara,N=240,ic=True):
    """Salınımlı (veya genel düzlemsel) takipçi: konum(θ°)-> (N,2) makara merkezi (kam merkezine göre, sabit düzlemde)."""
    th=(np.arange(N)+.5)*360/N; Q=np.asarray(konum(th),float); a=np.radians(-donus*th); c,s=np.cos(a),np.sin(a); M=np.stack([c*Q[:,0]-s*Q[:,1],s*Q[:,0]+c*Q[:,1]],1); return M,_ofset(M,r_makara,ic)
def egrilik(M):
    """kapalı eğrinin işaretli en küçük eğrilik yarıçapı (dışbükey +)"""
    d1=(np.roll(M,-1,0)-np.roll(M,1,0))/2; d2=np.roll(M,-1,0)-2*M+np.roll(M,1,0); k=(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/np.maximum((d1**2).sum(1)**1.5,1e-12)
    alan=0.5*np.sum(M[:,0]*np.roll(M[:,1],-1)-np.roll(M[:,0],-1)*M[:,1]); k=k*np.sign(alan); return 1/k.max(), (1/k.min() if k.min()<0 else math.inf)
# ---------------------------------------------------------------- çalıştırma
CLI="solidcraft-cli"
INSA=os.environ.get("PMC_INSA") or os.path.join(os.environ.get("TEMP","."),"pmc1002")
class Sira:
    """aynı anda en çok n SolidCraft süreci (bellek koruması)"""
    def __init__(s,n=3): s.n=n
    def __enter__(s):
        import msvcrt; os.makedirs(INSA,exist_ok=True)
        while True:
            for i in range(s.n):
                f=open(os.path.join(INSA,f"_kilit{i}"),"a+")
                try: msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1); s.f=f; return s
                except OSError: f.close()
            time.sleep(.4)
    def __exit__(s,*a):
        import msvcrt; s.f.seek(0); 
        try: msvcrt.locking(s.f.fileno(),msvcrt.LK_UNLCK,1)
        except OSError: pass
        s.f.close()
def cli(*a,**k):
    with Sira(): return subprocess.run([CLI,*a],capture_output=True,text=True,encoding="utf-8",errors="replace",**k)
def bellek_bekle(mb=2500,sure=240):
    """kullanılabilir işleme belleği mb altındaysa bekle"""
    import ctypes; B=(ctypes.c_ulonglong*8)(); t=time.time()
    while time.time()-t<sure:
        ctypes.cast(B,ctypes.POINTER(ctypes.c_ulong))[0]=64; ctypes.windll.kernel32.GlobalMemoryStatusEx(B)
        if B[4]>>20>mb: return
        time.sleep(2)
def calistir(komutlar,kaydet=None,girdi=None,step=None,sonuc=True,etiket="",klasor="."):
    """komutları SolidCraft'ta (penceresiz) yürüt; hata olursa adımı yazar ve durur"""
    os.makedirs(klasor,exist_ok=True); b=os.path.join(klasor,f"_{etiket or 'betik'}"); json.dump({"commands":komutlar},open(b+".json","w",encoding="utf-8"),ensure_ascii=False)
    a=[CLI,"run",b+".json",*(["--results"] if sonuc else []),"--timings","--json-out",b+"_sonuc.json"]
    if girdi: a+=["--in",girdi]
    if kaydet: a+=["--save",kaydet]
    if step: a+=["--out",step]
    if os.path.exists(b+"_sonuc.json"): os.remove(b+"_sonuc.json")
    t=time.time()
    for q in range(12):                                                                            # ortak bellek anlık dolarsa (başka programlar) bekleyip yinele
        bellek_bekle(); r=cli(*a[1:])
        if r.returncode!=3221226505 and not any(x in (r.stderr or "") for x in ("memory allocation","not enough available memory")): break
        print(f"[{etiket}] bellek yetmedi, yineleniyor ({q+1})",flush=True); time.sleep(4+4*q)
    try: j=json.load(open(b+"_sonuc.json",encoding="utf-8"))
    except Exception: j={}
    if r.returncode:
        import re; m=re.search(r'"index":\s*(\d+)',r.stderr+r.stdout) or re.search(r'(?:command|step)\s+#?(\d+)',r.stderr+r.stdout); i=int(m[1]) if m else None
        print(f"[{etiket}] HATA kod {r.returncode}:",(r.stderr or r.stdout)[-1500:]); 
        if i is not None and i<len(komutlar): print("ADIM",i,json.dumps(komutlar[i],ensure_ascii=False)[:900])
        raise SystemExit(1)
    print(f"[{etiket}] {len(komutlar)} komut, {time.time()-t:.1f} s",flush=True); return j
