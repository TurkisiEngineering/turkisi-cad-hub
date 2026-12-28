from lib import *
import sys,importlib,json,csv,time,traceback
from collections import defaultdict
import itertools
A=P/'04_STEP'; C=P/'03_CAD'; M=C/'Mesh'; F=A/'Parca'; G=A/'Modul'; V=P/'08_Dogrulama'
for f in M,F,G: f.mkdir(exist_ok=True)
def col(h):return cq.Color(*(int(h[i:i+2],16)/255 for i in (1,3,5)))
def data(s):
 b=s.BoundingBox()
 return [round(v,4) for v in (b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax)]
def build(m):
 items.clear()
 importlib.import_module(m)
 parts=[]; groups={}
 for a in items:
  n=a['id'];s=a['shape'];g=a['group']
  if g not in groups:groups[g]=cq.Assembly(name=g)
  assert len(s.Solids())>0,n
  row={k:v for k,v in a.items() if k!='shape'}
  row.update(bbox=data(s),vol=round(s.Volume(),2),valid=s.isValid(),solids=len(s.Solids()))
  parts.append(row)
  print(n,g,row['vol'],row['valid'],flush=True)
  s.exportStep(str(F/(n+'.step')))
  s.exportStl(str(M/(n+'.stl')),tolerance=0.07,angularTolerance=.16,relative=False,parallel=True)
  groups[g].add(s,name=n,color=col(a['color']))
 for k,t in groups.items():t.export(str(G/(k+'.step')))
 (C/(m+'.json')).write_text(json.dumps(parts,ensure_ascii=False,indent=1),encoding='utf8')
 print('READY',m,len(items),flush=True)
def combine(modules):
 records=sum([json.loads((C/(m+'.json')).read_text(encoding='utf8')) for m in modules],[])
 assert len(records)==len(set(r['id'] for r in records))
 (C/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=1),encoding='utf8')
 with (P/'07_Kilavuz'/'Parca_listesi.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,list(records[0]),delimiter=';');w.writeheader();w.writerows(records)
 print('COUNT',len(records),'INVALID',[r['id'] for r in records if not r['valid']],flush=True)
 # STEP compound readback independent of generator
 machine=cq.Assembly(name='MIHENK_30')
 for g in dict.fromkeys(r['group'] for r in records):
  group=cq.Assembly(name=g)
  for r in records:
   if r['group']!=g:continue
   shape=cq.importers.importStep(str(F/(r['id']+'.step'))).val()
   group.add(shape,name=r['id'],color=col(r['color']))
  machine.add(group)
  print(g,len(group.children),flush=True)
 machine.export(str(A/'MIHENK_30.step'))
if __name__=='__main__':
 if sys.argv[1]=='all':combine(sys.argv[2:])
 else:
  for mod in sys.argv[1:]:
   try:build(mod)
   except Exception:traceback.print_exc()
