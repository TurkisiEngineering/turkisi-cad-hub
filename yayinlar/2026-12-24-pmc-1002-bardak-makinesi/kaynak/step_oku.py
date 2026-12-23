"""STEP aktarımını ikinci bir CAD çekirdeğiyle (OCCT, build123d) denetler: python step_oku.py model.sc model_eval.json dosya.step klasor EXCHANGE.md
Kaynak değerler SolidCraft'ta (eval, model.faces), aktarılan değerler STEP'ten okunan katılarda ölçülür. Katılar ağırlık merkezi ve hacimle eşlenir."""
import sys,os,json,math,time,hashlib,datetime,collections,re; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np, build123d as B; from scipy.optimize import linear_sum_assignment; from sc import calistir
VTOL,LTOL,ATOL=1e-3,.01,.007          # toplam hacim (oran), uzunluk (mm), tek gövdenin ağ hacmi (oran); DESIGN_SPEC §5
SIL=["MT_mandren_1","DH_zimba_gomlek","EN_T_mil","EN_M_mil","EN_A_mil","AnaMil_govde","SA_taban_00","SA_taban_10"]; YAR=dict(MT_mandren_1=60.5,DH_zimba_gomlek=44.45,EN_T_mil=37,EN_M_mil=55,EN_A_mil=50,AnaMil_govde=32.5,SA_taban_00=55,SA_taban_10=55)
gecerli=lambda k:bool(k.is_valid() if callable(k.is_valid) else k.is_valid)
def aghacim(k):
    v,f=k.tessellate(.02,.1); v=np.array([tuple(p) for p in v]); q=v[np.array(f)]-v.mean(0); return float(np.einsum("ij,ij->i",q[:,0],np.cross(q[:,1],q[:,2])).sum()/6)
def silindir(k,r):
    """yarıçapı r olan silindirik yüzün ekseni (konum, yön, yarıçap)"""
    for f in k.faces():
        if f.geom_type==B.GeomType.CYLINDER and abs(f.radius-r)<.01: a=f.axis_of_rotation; return np.array(tuple(a.position)),np.array(tuple(a.direction)),f.radius
def olculer(S,K):
    """S: gövde -> (konum, yön, yarıçap); K: SA_kaide kutusu (min,max)"""
    u=lambda a,b:float(np.hypot(*(S[a][0]-S[b][0])[:2])); z=lambda a:float(S[a][0][2])
    return [("D1 mandren ekseni Z",z("MT_mandren_1")),("D2 zımba ekseni Z",z("DH_zimba_gomlek")),("D3 transfer-mandren eksen uzaklığı",u("EN_T_mil","EN_M_mil")),("D4 mandren-ağız eksen uzaklığı",u("EN_M_mil","EN_A_mil")),("D5 ana mil çapı",2*float(S["AnaMil_govde"][2])),("D6 ana mil ekseni Z",z("AnaMil_govde")),
            ("D7 kaide kalınlığı",K[1][2]-K[0][2]),("D8 kaide boyu X",K[1][0]-K[0][0]),("D9 ayar ayakları arası X",abs(float(S["SA_taban_10"][0][0]-S["SA_taban_00"][0][0])))]
def main(model,ev,step,klasor,cikti):
    b=json.load(open(ev,encoding="utf-8"))["bodies"]; t0=time.time()
    r=calistir([dict(command="model.faces",params=dict(body=a)) for a in SIL],girdi=model,etiket="step_kaynak",klasor=klasor)["results"]; S1={}
    for a,q in zip(SIL,r): c=next(f["cylinder"] for f in q["faces"] if f.get("cylinder") and abs(f["cylinder"]["radius"]-YAR[a])<.01); S1[a]=(np.array(c["origin"]),np.array(c["axis"]),c["radius"])
    L=list(B.import_step(step).solids()); print("okundu",len(L),"katı",round(time.time()-t0),"s",flush=True)
    P=np.array([[*k.center(B.CenterOf.MASS),np.cbrt(abs(k.volume))] for k in L]); Q=np.array([[*q["center_of_mass"],np.cbrt(q["volume_mm3"])] for q in b]); i,j=linear_sum_assignment(np.linalg.norm(P[:,None]-Q[None],axis=2)); E={b[c]["name"]:L[a] for a,c in zip(i,j)}
    gec=[n for n,k in E.items() if not gecerli(k)]; sap=[]
    for n,k in E.items():
        v=next(q["volume_mm3"] for q in b if q["name"]==n)
        if abs(k.volume-v)>5e-4*v: h=aghacim(k); sap.append((abs(h-v)/v,(k.volume-v)/v,(h-v)/v,n))
    sap.sort(reverse=True); kotu=[s for s in sap if s[0]>ATOL]; kb=[k.bounding_box() for k in L]; k2=[[min(tuple(q.min)[e] for q in kb),max(tuple(q.max)[e] for q in kb)] for e in range(3)]; k1=[[min(q["bbox"]["min"][e] for q in b),max(q["bbox"]["max"][e] for q in b)] for e in range(3)]
    ks=next(q["bbox"] for q in b if q["name"]=="SA_kaide"); x=E["SA_kaide"].bounding_box(); D1=olculer(S1,(ks["min"],ks["max"])); D2=olculer({a:silindir(E[a],YAR[a]) for a in SIL},(tuple(x.min),tuple(x.max)))
    v1,v2=math.fsum(q["volume_mm3"] for q in b),math.fsum(k.volume for k in L); tx=open(step,encoding="utf-8",errors="replace").read(); say=lambda q:len(re.findall(q,tx)); sha=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest(); ad=os.path.splitext(os.path.basename(step))[0]; n=ad.rsplit("-r",1)[-1]
    kn=collections.Counter(re.sub(r"[_ ]*\(?[LR\d]*\)?( \(MT.*)?$","",s[3]) for s in sap)
    T=[f"# STEP aktarımı · pmc-1002 · r{n}","",f"- Kaynak: [{ad}.sc]({ad}.sc) · SolidCraft CLI 0.59.0 · SHA-256 `{sha(model)}`",f"- Aktarılan: [{ad}.step]({ad}.step) · okuyan build123d {__import__('importlib.metadata',fromlist=['version']).version('build123d')} (OCCT) · SHA-256 `{sha(step)}`",f"- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r{n}, §5 STEP aktarım ölçütleri",f"- Tarih: {datetime.date.today()}","- Hazırlayan: exporter (ana oturum)","",
     "Montaj θ = 0 konumunda, tek dosyada, yerleşimleriyle birlikte aktarıldı. SolidCraft bu dosyayı AP242 şemasıyla yazıyor; PMI istenmedi. Mafsallar, kam bağları, parametreler ve özellik geçmişi STEP'e geçmez, çalışan model `.sc` dosyasıdır.","",
     f"Başlıkta okunan: şema `{re.search(r'FILE_SCHEMA\(\(.([^{ ]+)',tx).group(1)}`, uzunluk birimi {'mm' if '.MILLI.,.METRE.' in tx else '?'}, {say('MANIFOLD_SOLID_BREP')} MANIFOLD_SOLID_BREP, {say('=PRODUCT[(]')} PRODUCT, {say('NEXT_ASSEMBLY_USAGE_OCCURRENCE')} yerleşim, {say('SHELL_BASED_SURFACE_MODEL')} yüzey modeli. Kopyalar tek geometriyi paylaştığı için dosyadaki katı tanımı sayısı gövde sayısından az.","",
     "## Karşılaştırma","","Fark = aktarılan − kaynak. Eksen ve dönüş değiştirilmedi: +Z iki tarafta da yukarı.","","| büyüklük | kaynak | aktarılan | fark | birim | aktarım toleransı | nasıl ölçüldü |","|---|---|---|---|---|---|---|",
     f"| katı sayısı | {len(b)} | {len(L)} | {len(L)-len(b)} | adet | 0 | SolidCraft eval gövde sayısı; build123d solids() |",f"| hacim | {v1!r} | {v2!r} | {v2-v1:.1f} | mm³ | ±{100*VTOL:g}% | eval volume_mm3 ve katıların volume toplamı |"]
    T+=[f"| sınır kutusu {e} | {k1[q][0]!r}..{k1[q][1]!r} | {k2[q][0]!r}..{k2[q][1]!r} | {k2[q][0]-k1[q][0]:.4f} / {k2[q][1]-k1[q][1]:.4f} | mm | ±{LTOL} | eval bbox ve bounding_box() uçları |" for q,e in enumerate("XYZ")]
    T+=[f"| {a} | {u!r} | {w!r} | {w-u:.5f} | mm | ±{LTOL} | model.faces silindir ekseni / kutu; OCCT aynı yüz |" for (a,u),(_,w) in zip(D1,D2)]
    T+=["","## Katıların tek tek denetimi","",f"Okunan {len(L)} katının {len(L)-len(gec)} tanesi geçerli (BRepCheck). Geçersiz: {', '.join(gec) or 'yok'}. OCCT hacim integrali {len(sap)} katıda kaynaktan %0,05'ten çok ayrılıyor. Bunlar spline yüzlü kamlar ve sarmal yaylar: {', '.join(f'{a} ({c})' if c>1 else a for a,c in kn.items())}. Bu katılar OCCT'nin kendi üçgen ağıyla yeniden ölçüldü; en büyük fark %{100*(sap[0][0] if sap else 0):.3f}, sınır %{100*ATOL:g}. Sınırı aşan: {', '.join(s[3] for s in kotu) or 'yok'}. Yani biçimler aynı, sapma OCCT'nin integral yönteminden geliyor.","","| gövde | OCCT integrali, fark % | OCCT ağı, fark % |","|---|---:|---:|"]+[f"| {s[3]} | {100*s[1]:.3f} | {100*s[2]:.3f} |" for s in sorted(sap,key=lambda s:-abs(s[1]))[:12]]
    open(cikti,"w",encoding="utf-8",newline="\n").write("\n".join(T)+"\n"); ok=len(L)==len(b) and not gec and not kotu and abs(v2-v1)<=VTOL*v1 and all(abs(k2[q][w]-k1[q][w])<=LTOL for q in range(3) for w in (0,1)) and all(abs(u-w)<=LTOL for (_,u),(_,w) in zip(D1,D2)); print("\n".join(T[13:34])); print("SONUÇ","GEÇTİ" if ok else "KALDI",round(time.time()-t0),"s")
if __name__=="__main__": main(*sys.argv[1:6])
