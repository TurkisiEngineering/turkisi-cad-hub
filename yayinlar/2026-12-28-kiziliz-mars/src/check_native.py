"""SolidCraft grup aktarımının bağımsız ölçü denetimi. R2.1"""
import sys,json,hashlib,zipfile
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from checkstep import analytical
R=Path(__file__).resolve().parent.parent
def read(f):return json.loads((R/f).read_text('utf8'))
def digest(f):
    with f.open('rb') as fh:return hashlib.file_digest(fh,'sha256').hexdigest()
def compare(sys,plan,scene):
    current=read('kontrol/sc_'+sys+'.json')
    parts=[p for p in scene['parts'] if p['sys']==sys]
    shape=scene['shapes']
    f=R/'cad/systems'/(sys+'.sc')
    assert f.stat().st_size==current['bytes'] and digest(f)==current['sha256']
    assert current['saved_clean'] and len(parts)==current['closed']==len(current['solids'])==plan['parts']
    assert dict(current['inputs'])==Counter(p['group'] for p in parts)
    pc=Counter(p['id'] for p in parts);assert Counter(p[0] for p in current['solids'])==pc
    with zipfile.ZipFile(f) as z:
        assert z.testzip() is None
        src=Counter(digest(R/p) for p in plan['inputs'])
        blobs=Counter(hashlib.sha256(z.read(p)).hexdigest() for p in z.namelist() if p.endswith('.step'))
        assert src==blobs,(sys,len(src),len(blobs))
    mx=mv=0.
    for pid,count in pc.items():
        a=np.stack([analytical(shape[pid],np.array(p['T'])) for p in parts if p['id']==pid])
        b=np.stack([np.r_[p[2],p[3],p[1]] for p in current['solids'] if p[0]==pid])
        dist=cdist(a[:,:6],b[:,:6],metric='chebyshev')
        i,j=linear_sum_assignment(dist)
        mx=max(mx,float(dist[i,j].max()))
        mv=max(mv,float(np.abs(a[i,-1]-b[j,-1]).max()))
    values=current['exercise']
    for name,value in plan['drivers'].items():assert abs(values[name]-value)<1e-6
    for cmd in plan['commands']:
        p=cmd['params']
        if cmd['command']=='joint.motion_link':
            assert abs(values[p['b'][2:]]-p['ratio']*values[p['a'][2:]])<1e-6
        if cmd['command']=='joint.as_built':
            assert abs(current['neutral'][p['b']])<1e-8
    result=dict(sha256=current['sha256'],closed=len(parts),families=len(pc),groups=len(plan['groups']),joints=len(values),links=len(current['links']),max_bbox_mm=mx,max_volume_mm3=mv,exercise=values)
    print(sys,len(parts),len(values),len(current['links']),mx,mv,flush=True)
    return result
def run():
    scene=read('cad/scene.json');plans=read('src/systems.json');report={}
    for sysname,p in plans.items():
        if 'partial' in sys.argv and not (R/'kontrol'/('sc_'+sysname+'.json')).exists():continue
        report[sysname]=compare(sysname,p,scene)
    if 'partial' in sys.argv:return
    assert len(report)==7 and sum(x['closed'] for x in report.values())==len(scene['parts'])==1342
    assert len({read('kontrol/sc_'+x+'.json')['doc'] for x in report})==7
    assert all(e['max_bbox_mm']<.001 and e['max_volume_mm3']<.01 for e in report.values())
    (R/'kontrol/native.json').write_text(json.dumps(report,indent=2),'utf8')
if __name__=='__main__':run()

