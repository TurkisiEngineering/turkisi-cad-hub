"""MODEL_LOG.md üretir: python gunluk.py <model>_eval.json cikti.md
Özellik ve gövde sayıları üretim komutlarından, hacim ve sınır kutuları SolidCraft `eval` çıktısından gelir."""
import sys,os,json,re,collections,datetime; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import numpy as np, kur as KUR, tasarim as T; from revizyon import GECMIS,REV,AD as DOSYA
AD=dict(taban="ana mil, taret milleri, globoid kamlar",isitma="1. ve 2. dip ısıtıcı",dip_hazirlama="dip kesme ve çekme",dip_son="dip son işlem (tırtıl)",ice_kivirma="içe kıvırma",agiz_istasyon="ön ve son kıvırma, yağlama, çıkarma",besleme="taslak besleme",tahrik="motor, redüktör, zincir ve kayışlar",sase="kaide ve ayaklar",agiz_taret="ağız tareti",transfer_taret="transfer tareti",sarma="sarma istasyonu",mandren_taret="mandren tareti",is_parcasi="taslaklar, dipler, bardaklar")
TUR=dict([("solid.cylinder","silindir"),("solid.box","kutu"),("solid.extrude","uzatma"),("solid.revolve","döndürme"),("solid.loft","loft"),("solid.coil","yay"),("solid.pipe","boru"),("solid.pattern.circular","desen"),("solid.pattern.rectangular","desen"),("solid.combine","birleştirme"),("joint.create","mafsal"),("joint.motion_link","hareket bağı"),("joint.cam","kam bağı"),("occurrence.copy","yerleşim kopyası")])
def yaz(ev,cikti):
    m,durak,aktif,ad=KUR.kur(); kok=lambda n:re.sub(r"\s*\(\d+\)$","",n); ev=json.load(open(ev,encoding="utf-8")); G=collections.OrderedDict(); sahip={}; b=0
    for n,a in zip(durak,ad):
        mod=re.sub(r"\d+$","",a); q=G.setdefault(mod,collections.Counter())
        for c in m.k[b:n]:
            p=c["params"]; q[TUR.get(c["command"],"")]+=1; q["komut"]+=1
            for x in (p.get("body_name"),p.get("name"),p.get("new_name")): 
                if x and c["command"].startswith(("solid.","body.")): sahip.setdefault(x,mod)
        b=n
    bul=lambda n:next((sahip[x] for x in (kok(n),re.sub(r"_?\d+$","",kok(n))) if x in sahip),None) or next((sahip[x] for x in sorted(sahip,key=len,reverse=True) if kok(n).startswith(x)),"?")
    B=collections.defaultdict(list); [B[bul(x["name"])].append(x) for x in ev["bodies"]]; L=[]; e=L.append; f=lambda v:f"{v:.2f}"
    e(f"# Model günlüğü · pmc-1002 · r{REV}\n"); e(f"- SolidCraft CLI 0.59.0, penceresiz · birim mm\n- Model: [{DOSYA}.sc]({DOSYA}.sc)\n- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r{REV}\n- Tarih: {datetime.date.today()}\n- Hazırlayan: cad-modeler (ana oturum)\n")
    e(f"## r{REV} · Tam montaj\n"); e("Model `kaynak/kur.py` ile komutlardan kurulur; elle düzenleme yapılmadı. Her modül öncekinin kaydedilmiş dosyasına eklenir.\n"); e(f"```\npython kaynak/kur.py {DOSYA}.sc\n```\n"); e("### Revizyonlar ve kapatılan bulgular\n"); [e(f"**r{r}** ({t}). {a}\n"+"".join(f"\n- {x}" for x in l)+("\n" if l else "")) for r,t,a,l in GECMIS]
    e("### Özellik listesi\n"); K=["silindir","kutu","uzatma","döndürme","loft","yay","boru","desen","birleştirme","yerleşim kopyası","mafsal","hareket bağı","kam bağı","komut"]; e("| modül | içerik | "+" | ".join(K)+" |"); e("|---|---|"+"---:|"*len(K)); [e(f"| `{x}` | {AD.get(x,'')} | "+" | ".join(str(q[k]) for k in K)+" |") for x,q in G.items()]
    t=sum(G.values(),collections.Counter()); e("| toplam | | "+" | ".join(str(t[k]) for k in K)+" |\n"); e("Adlar iki harfli istasyon önekiyle başlar: EN endeks, MT mandren, AT ağız, TT transfer, SR sarma, DH dip hazırlama, DI ısıtma, IK içe kıvırma, DS dip son, AI ağız istasyonları, BS besleme, TH tahrik, SA şase, IS iş parçası.\n")
    e("### Parametreler\n"); e("Ana ölçüler SolidCraft parametresi olarak da kayıtlıdır (bilgi amaçlı; geometri `tasarim.py` değerlerinden üretilir, parametreyi değiştirmek modeli değiştirmez).\n"); e("| ad | değer | birim | sınıf | açıklama |"); e("|---|---:|---|---|---|")
    for k in KUR.PARAM: d,bi,s,q,a=T.PAR[k]; e(f"| {k} | {d} | {bi} | {s} | {str(a or '').replace('|','/')} |")
    e("\n### Modül modül ölçüm (θ = 0)\n"); e("| modül | katı | hacim mm³ | X mm | Y mm | Z mm |"); e("|---|---:|---:|---|---|---|"); T_=[]
    for x in G:
        q=B.get(x,[]); 
        if not q: continue
        lo=np.min([b_["bbox"]["min"] for b_ in q],0); hi=np.max([b_["bbox"]["max"] for b_ in q],0); v=sum(b_["volume_mm3"] for b_ in q); T_.append((len(q),v,lo,hi)); e(f"| `{x}` | {len(q)} | {v:.1f} | "+" | ".join(f"{f(a)}..{f(c)}" for a,c in zip(lo,hi))+" |")
    lo=np.min([x[2] for x in T_],0); hi=np.max([x[3] for x in T_],0); e(f"| toplam | {sum(x[0] for x in T_)} | {sum(x[1] for x in T_):.1f} | "+" | ".join(f"{f(a)}..{f(c)}" for a,c in zip(lo,hi))+" |\n")
    bek=KUR.beklenen_govde(m); e(f"Komutlardan beklenen katı sayısı {bek}, modelde ölçülen {len(ev['bodies'])}. Kapalı olmayan katı: {sum(not b_['closed'] or b_['volume_mm3']<=0 for b_ in ev['bodies'])}. Sahibi bulunamayan gövde: {len(B.get('?',[]))}.\n"); open(cikti,"w",encoding="utf-8").write("\n".join(L)+"\n"); return L
if __name__=="__main__": L=yaz(*sys.argv[1:3]); print(len(L),"satır")
