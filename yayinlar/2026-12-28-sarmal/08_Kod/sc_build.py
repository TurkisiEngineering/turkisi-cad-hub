"""Generate a re-runnable SolidCraft document. Run in SARMAL from PowerShell."""
import json, math, subprocess, os
from pathlib import Path
p=Path(__file__).resolve().parents[1];os.chdir(p)
cmd=json.loads(Path('08_Kod/koruk.json').read_text())
def add(command,**params):cmd.append(dict(command=command,params=params))
for side in ('Sag','Sol'):
    for i,c in enumerate(('#367A78','#64A398','#E1A567')):
        add('appearance.assign',bodies=[side+'K01'+(f' ({v})' if v!=1 else '') for v in range(4*i+1,4*i+5)],color=c)
for g in ['frame','drive','rollers','armL','armR','line','pads','lid','spool','float']:
    add('file.insert_step',path='03_STEP/'+g+'.step',name=g,flatten=True,names='product')
    if g not in ['spool','float']:add('occurrence.ground',occurrence=g+':1',grounded=True)
for b,name,typ,point,z,hi in [('spool','Tambur','revolute',[-15,-168,0],[0,0,-1],34*180/(15*math.pi)),('float','Denge','slider',[0,-82,0],[0,-1,0],34)]:
    add('joint.as_built',a='frame',b=b,type=typ,name=name,at=dict(occurrence='frame',point=point,z=z),limits=[[0,hi]])
add('joint.motion_link',a='Tambur',b='Denge',ratio=math.pi*15/180)
add('motion.study',name='Sar - Tut - Birak',steps=120,keys=[dict(joint='Tambur',points=[[0,0],[10,8],[40,110],[50,120.816],[70,120.816],[80,110],[110,8],[120,0]])])
add('motion.play',study='Sar - Tut - Birak',step=50)
add('joint.list')
add('motion.play',study='Sar - Tut - Birak',step=0)
add('joint.list')
add('inspect.measure')
Path('08_Kod/SARMAL.json').write_text(json.dumps(cmd,indent=1))
subprocess.run(['solidcraft-cli','run','08_Kod/SARMAL.json','--save','02_CAD/SARMAL_B.sc','--json-out','09_Kontrol/solidcraft.json','--results','--validation','off'],check=True)
