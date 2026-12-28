from pathlib import Path
import json,math,hashlib
P=Path(__file__).resolve().parents[1];V=P/'08_Dogrulama'
def read(f):return json.loads(f.read_text(encoding='utf8'))
records=read(P/'03_CAD'/'manifest.json')
items={r['id'] for r in records}
assert len(items)==324
assert items=={p.stem for p in (P/'04_STEP'/'Parca').glob('*.step')}
m=read(V/'RevC_hareket.json')
if isinstance(m,dict):m=m['samples']
proof=[]
for s in m:
 a={p['occurrence']:p['pose'] for p in s['positions']}
 for n in ('Rotor:1','Screw:1','Barrel:1'):
  t=0 if n=='Barrel:1' else math.radians(-910.8*s['step']/120)
  assert math.dist(a[n]['y'],[0,math.cos(t),math.sin(t)])<1e-5
 proof.append([s['step'],len(a),a['Screw:1']['y']])
print('MOTION',proof,flush=True)
import cadquery as cq
model=cq.importers.importStep(str(P/'04_STEP'/'MIHENK_30.step'))
s=cq.Compound.makeCompound(model.vals())
b=s.BoundingBox()
actual=[b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]
exp=[(min if i<3 else max)(a['bbox'][i] for a in records) for i in range(6)]
v=sum(a['vol'] for a in records)
ss=s.Solids()
vsol=[x.Volume() for x in ss]
err=[];start=0
ordered=[r for g in dict.fromkeys(a['group'] for a in records) for r in records if r['group']==g]
for a in ordered:
 z=sum(vsol[start:start+a['solids']]);start+=a['solids']
 if abs(z-a['vol'])>.2:err.append((a['id'],a['vol'],round(z,2)))
print('diffs',len(err),sorted(err,key=lambda i:-abs(i[1]-i[2]))[:12],flush=True)
(V/'Hacim_karsilastirma.json').write_text(json.dumps(err))
d={'parts':len(items),'exported_solids':sum(a['solids'] for a in records),'readback_solids':len(ss),'bbox_read':actual,'bbox_ref':exp,'volume_read':sum(vsol),'volume_compound':s.Volume(),'volume_ref':v,'motion':proof}
print(d,flush=True)
(V/'STEP_dogrulama.json').write_text(json.dumps(d,indent=2))
assert d['readback_solids']==d['exported_solids'] and math.dist(actual,exp)<.1 and abs(d['volume_read']/v-1)<.001
print('PASS',flush=True)
