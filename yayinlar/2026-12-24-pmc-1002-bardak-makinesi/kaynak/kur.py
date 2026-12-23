"""Bütün montajı kurar:  python kur.py <cikti.sc> [--step cikti.step] [--haric mod1,mod2] [--yalniz mod1,...]
1) iskelet + endeks tahriki (globoid kamlar) → 2) kalan modüller → 3) eskizleri gizle, kaydet."""
import sys,os,importlib,hashlib,json,time,shutil,collections
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
from iskelet import *; import sc as SC, oyuk
# kapalı kinematik zinciri çok olan modüller sonda: her mafsal komutu bütün zincirleri yeniden çözer, başta olsalar kurulum birkaç kat uzar
MOD=["isitma","dip_hazirlama","dip_son","ice_kivirma","agiz_istasyon","besleme","tahrik","sase","agiz_taret","transfer_taret","sarma","mandren_taret","is_parcasi"]
PARAM=["n_uretim","ENDEKS_BAS","ENDEKS_ACI","Z_MANDREN","Z_DIP","L_TM","L_MA","C_T","C_M","BARDAK_AGIZ","BARDAK_TABAN","BARDAK_BOY","KIVRIM","KAM_BOSLUK","MIL_STROK","KISKAC_KALKIS"]
def etkin(m): return next((c["params"].get("name") if c["command"]=="component.create" else c["params"]["component"] for c in reversed(m.k) if c["command"] in ("component.create","component.activate")),None)
def bol(durak,aktif,ad,m,x,en=600):
    """modül komutlarını en çok `en` komutluk aşamalara böler; aşama yalnız bileşen etkinleştirme komutunda başlar"""
    b=durak[-1]; e=len(m.k); et=aktif[-1]; son=et; p=1; bas=b
    for i in range(b,e):
        c=m.k[i]
        if c["command"] in ("component.create","component.activate"):
            if i-bas>=en: durak.append(i); aktif.append(son); ad.append(f"{x}{p}"); p+=1; bas=i
            son=c["params"].get("name") or c["params"].get("component")
    durak.append(e); aktif.append(son); ad.append(f"{x}{p}")
def kur(haric=(),yalniz=None):
    m=Model(); iskelet(m,sade=False); importlib.import_module("endeks").kur(m); n0=len(m.k)
    for k in PARAM:
        d,b,s,q,a=T.PAR[k]; m.parametre(k,f"{d} mm" if b=="mm" else (f"{d} deg" if b=="°" else f"{d}"),f"[{s}] {a or ''} {q}".strip()[:240])
    durak=[n0]; aktif=[etkin(m)]; ad=["taban"]; ac=[]; mod=[x for x in (yalniz or MOD) if x not in haric]
    for x in mod:
        q=importlib.import_module(x)
        if x=="sase":
            # kaide açıklıkları: kurulmayan modülünkiler de açılır; listesini kurulurken dolduran modül (kıskaç segmanı) burada boş bir modelde çalıştırılır
            for y in ["endeks",*(y for y in MOD if y not in haric)]:
                w=importlib.import_module(y)
                if y=="mandren_taret" and not w.KAIDE_ACIKLIK: b=Model(); iskelet(b,sade=False); w.kur(b,"S")
                ac+=[(y,*a) for a in getattr(w,"KAIDE_ACIKLIK",[])]
            q.kur(m,[a[1:] for a in ac])
        elif x=="tahrik": ai=importlib.import_module("agiz_istasyon"); q.MILYER["YG"]=tuple(ai.YG_MIL.o[:2]); q.kur(m,ai.KAYIS if "agiz_istasyon" in mod else ())
        else: q.kur(m)
        oyuk.uygula(m,x)
        bol(durak,aktif,ad,m,x,90 if x=="mandren_taret" else 600)      # mandren tareti en çok bellek isteyen modül: küçük aşamalar halinde kurulur
    return m,durak,aktif,ad
def beklenen_govde(m):
    """katı sayısı, komutlardan: yeni gövdeler + desen kopyaları - birleştirmede tüketilenler, bileşenin yerleşim sayısıyla çarpılır"""
    k=collections.Counter(c["params"]["component"] for c in m.k if c["command"]=="occurrence.copy"); et=None; S=collections.Counter()
    for c in m.k:
        a,p=c["command"],c["params"]
        if a=="component.create" and p.get("activate",True): et=p["name"]
        elif a=="component.activate": et=p["component"]
        elif a=="solid.combine": S[et]-=0 if p.get("keep_tools") else len(p["tools"])
        elif a.startswith("solid.pattern") and "bodies" in p and not p.get("join"): S[et]+=len(p["bodies"])*(int(p.get("count",p.get("count1",1)))*int(p.get("count2",1))-1)
        elif a=="solid.mirror" and "bodies" in p and not p.get("join"): S[et]+=len(p["bodies"])
        elif p.get("operation")=="new": S[et]+=1
    return sum(n*(1+k[b]) for b,n in S.items())
def izin(mod=MOD):
    """izin verilen temaslar. REF_* yalnız tek modül denemelerindeki vekil gövdelerdir; onlara dayanan geniş kurallar tam montajda gerçek çarpışmayı gizleyebilir, bu yüzden alınmaz."""
    return [(*r,x) for x in ["endeks",*mod] for r in getattr(importlib.import_module(x),"IZIN",[]) if "REF_" not in " ".join(r)]
def asamali(m,durak,aktif,ad,ck,step=None):
    """komutları aşama aşama yürütür: her aşama öncekinin kaydedilmiş dosyasına eklenir (bellek birikmez), değişmeyen önek yeniden kurulmaz"""
    os.makedirs(SC.INSA,exist_ok=True); h=hashlib.sha1(); onceki=None; b=0; S=[]
    for i,(n,x) in enumerate(zip(durak,ad)):
        K=m.k[b:n]; [h.update(json.dumps(c).encode()) for c in K]; f=os.path.join(SC.INSA,f"_asama_{h.hexdigest()[:14]}.sc")
        if i and aktif[i-1]: K=[dict(command="component.activate",params=dict(component=aktif[i-1],quiet=True)),*K]
        S.append((x,f,K,onceki)); onceki=f; b=n
    bas=max([i+1 for i,s in enumerate(S) if os.path.exists(s[1])],default=0)
    for x,f,K,on in S[bas:]: calistir(K,kaydet=f,girdi=on,etiket="asama_"+x,klasor=SC.INSA,sonuc=False)
    es=[c["params"]["name"] for c in m.k if c["command"]=="sketch.create"]
    calistir([dict(command="browser.visibility",params=dict(visible=False,items=es[i:i+200],quiet=True)) for i in range(0,len(es),200)],girdi=onceki,kaydet=ck,step=step,etiket="son",klasor=SC.INSA)
if __name__=="__main__":
    a=sys.argv[1:]
    if not a or a[0].startswith("-"): sys.exit(__doc__)
    ck=os.path.abspath(a[0]); g=lambda k:a[a.index(k)+1] if k in a else None; t0=time.time(); har=(g("--haric") or "").split(","); yal=g("--yalniz").split(",") if g("--yalniz") else None
    m,durak,aktif,ad=kur(har,yal); asamali(m,durak,aktif,ad,ck,g("--step"))
    r=cli("eval",ck,"--json-out",ck[:-3]+"_eval.json","--quiet","--allow-errors"); e=json.load(open(ck[:-3]+"_eval.json",encoding="utf-8")); B=e["bodies"]; print("gövde",len(B),"beklenen",beklenen_govde(m),"kapalı olmayan",[b["name"] for b in B if not b.get("closed") or b["volume_mm3"]<=0],"| eval",r.returncode,(r.stderr or "")[:400],f"| {time.time()-t0:.0f}s, {len(m.k)} komut")
