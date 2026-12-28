"""Derleyici. CAD geometri arşivini ve hareket örneklerini çevrimdışı sayfaya gömer."""
import json,base64
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parents[1]
def js(p):return json.loads((R/p).read_text('utf-8-sig'))
d=js('cad/scene.json')
del d['shapes']
with np.load(R/'cad/mesh.npz') as mesh:
    d['mesh']={id:base64.b64encode(np.ascontiguousarray(mesh[id],dtype='<f4')).decode() for id in mesh.files}
d['arm']=js('sim/arm.json')
d['road']=js('sim/terrain.json')
d['descent']=js('sim/descent.json')
d['flight']=js('sim/flight.json')['frames']
for arm in d['arm']['frames']:
    arm['q']=[round(a-b,6) for a,b in zip(arm['q'],[90,18,-162,54,0])]
d['events']=d['descent']['events']
d['descent']=[{k:v for k,v in f.items() if k in ('t','stage','z','payout','deploy','engines','dx','pitch','swing_deg','thrust','vz_rover','phase','fuel')} for f in d['descent']['frames']]
# 25 Hz'de devir hızına trapez integrali uygula. İnterpolasyon için fazı sarmadan sakla.
angle=0
for i,f in enumerate(d['flight']):
    if i:
        g=d['flight'][i-1]
        angle+=3*(f['rpm']+g['rpm'])*(f['t']-g['t'])
    f['spin']=round(angle,6)
assert len(d['flight'])==1101 and d['flight'][-1]['t']==44
assert d['descent'][-1]['t']>d['events']['release']>d['events']['touch']
assert {p['id'] for p in d['parts']}==set(d['mesh'])
file=R/'app'/'model.js'
file.write_text("window.KZ="+json.dumps(d,ensure_ascii=False,separators=(',',':'))+";",encoding='utf-8')
print(len(d['parts']),'parça',len(d['mesh']),'geometri',len(d['joints']),'eklem',file.stat().st_size,'bayt')

