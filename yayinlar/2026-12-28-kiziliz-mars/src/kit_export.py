"""R2E değişim paketi. Ana montajı değiştirmeden 19 aktarım grubu."""
from drive_kit import *
m=Model();m.sys='drone';drone.build(m);refit(m)
ss={p['id']:shape(m.shapes[p['id']]) for p in m.parts}
path=CAD/'variant/R2E'
for name in ['groups','parts']:(path/name).mkdir(exist_ok=True,parents=True)
for g in dict.fromkeys(p['group'] for p in m.parts):
    group=[p for p in m.parts if p['group']==g]
    asm(group,ss,path/'groups'/(g+'.step'),g)
for id,s in ss.items():save_step(s,path/'parts'/(id+'.step'))
(path/'scene.json').write_text(json.dumps(serial(dict(parts=m.parts,shapes={i:m.shapes[i] for i in ss},joints=m.joints)),ensure_ascii=False),'utf8')
print(len(ss),len(m.parts),len(m.joints))

