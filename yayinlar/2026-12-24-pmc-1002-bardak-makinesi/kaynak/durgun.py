"""Ev konumunda katıların birbirine giriş hacmi, kesin B-rep ile (örgü yaklaşığı kullanılmaz): python durgun.py model.sc ciftler.json cikti.json
ciftler.json: [[a,b],...]; örgü denetiminin değdiğini söylediği çiftler. Bütün çiftleri kesin ölçmek çok yavaştır. Örgü ön elemesi, örgü yaklaşıklığından (yüzde birkaç mm) sığ girişimleri kaçırabilir."""
import sys,os,json,time; from sc import *
def olc(p,ciftler,c,parca=60):
    t=time.time(); d=os.path.dirname(os.path.abspath(c)); O=[]; U=[]
    K=[dict(command="inspect.clearance",params=dict(pairs=ciftler[i:i+parca],clearance=0,min_volume=.05,tolerance=1e-4)) for i in range(0,len(ciftler),parca)]
    for R in calistir(K,girdi=p,etiket="durgun_"+os.path.basename(c),klasor=d)["results"]: O+=R.get("overlaps",[]); U+=R.get("unchecked",[])
    json.dump(dict(cift=len(ciftler),giris=O,olculmeyen=U),open(c,"w",encoding="utf-8"),ensure_ascii=False,indent=0); print(os.path.basename(p),"denetlenen çift",len(ciftler),"girişen",len(O),"ölçülmeyen",len(U),f"{time.time()-t:.0f}s"); return O
if __name__=="__main__":
    O=olc(sys.argv[1],json.load(open(sys.argv[2],encoding="utf-8")),sys.argv[3]); hac=lambda o:o.get("volume_mm3",0) or 0
    if O: print(str(O[0])[:400])
    for o in sorted(O,key=lambda o:-hac(o)): print("  ",o.get("a"),"|",o.get("b"),round(hac(o),3),"mm³ ortalama derinlik",round(2*hac(o)/max(o.get("area_mm2",0) or 0,1e-9),5),"mm")
