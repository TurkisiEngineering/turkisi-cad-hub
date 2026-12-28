"""Alt montaj temellerini ana sahnenin aynı parça ve mafsal tanımlarından çıkarır."""
from kernel import *
import shutil
d=json.loads((CAD/'scene.json').read_text('utf8')); root=CAD/'systems'
own=d['parts']; source=json.loads((ROOT/'src/build_rev2.json').read_text('utf8'))
assert len(own)==1342
plan={}
for part in ('body','arm','mast','sky','drone','mobility','wheels'):
    parts=[p for p in own if p['sys']==part]
    groups=list(dict.fromkeys(p['group'] for p in parts))
    basis={'sky':'LINES','wheels':0}.get(part,'BODY')
    if basis: groups.remove(basis);groups.insert(0,basis)
    dest=root/'groups'/part
    dest.mkdir(parents=True,exist_ok=True)
    paths=[]
    for g in groups:
        rows=[p for p in parts if p['group']==g]
        f=dest/(g+'.step')
        if len(rows)==sum(p['group']==g for p in own):
            # Ana grupta yalnız bu sistemin geometrisi var.
            shutil.copyfile(CAD/'groups'/(g+'.step'),f)
        else:
            ss={k:shape(d['shapes'][k]) for k in set(p['id'] for p in rows)}
            asm(rows,ss,f,g)
        paths.append(f.relative_to(ROOT).as_posix())
    cmds=[]
    if basis:cmds.append({'command':'occurrence.ground','params':{'occurrence':basis,'grounded':True}})
    else:cmds.append({'command':'occurrence.ground','params':{'occurrence':groups[0],'grounded':False}})
    for item in source:
        p=item['params'].copy()
        if item['command']=='joint.as_built' and p['b'] in groups and p['b']!=basis:
            if p['a'] not in groups:p['a']=basis;p['at']=dict(p['at'],occurrence=basis)
            cmds.append(dict(command=item['command'],params=p))
        elif item['command']=='joint.motion_link' and p['a'][2:] in groups and p['b'][2:] in groups:
            cmds.append(item)
    drivers=dict(body={'HGA_AZ':10,'HGA_EL':9},arm={'A1':-8,'A2':10,'A3':8,'A4':-5,'A5':30},
       mast={'MAST':-45,'PAN':8,'TILT':10},sky={'SKY':620},drone={'ROT1':32,'R1A':2,'SHIELD':90,'UAV':10},
       mobility={'L':7,'LIFT':10,'B_L':-3,'STL0':2},wheels={g:i+10 for i,g in enumerate(groups)})[part]
    plan[part]=dict(parts=len(parts),groups=groups,inputs=paths,commands=cmds,drivers=drivers)
    print(part,len(parts),len(groups),len(cmds),flush=True)
(ROOT/'src/systems.json').write_text(json.dumps(plan,indent=1))

