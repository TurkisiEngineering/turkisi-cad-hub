from pathlib import Path
import math,json,os
from math import pi,cos,sin,radians,hypot
r=Path(__file__).resolve().parents[1]
os.chdir(r)
frames=next(c['frames'] for c in json.load(open('04_Analiz/poses.json'))['cases'] if c['w']==330 and c['d']==300 and c['dx']==40)
keys=next(c['params']['keys'] for c in json.load(open('08_Kod/canli.json')) if c['command']=='motion.study')
keys={k['joint']:dict(k['points']) for k in keys}
df=[]
for i,f in enumerate(frames):
    for side,d in [('L',-1),('R',1)]:
        x,y,q=d*275,10,0
        for j in range(1,13):
            q+=radians(keys['Buk_'+side+str(j).zfill(2)][2*i])*d
            x-=36*sin(q);y+=36*cos(q)
            X,Y=f[side][j]
            df.append((i,side,j,hypot(X-x,Y-y)))
print('max Δ mm',max(df,key=lambda z:z[3]))
out={'max_node_error_mm':max(d[3] for d in df),'node_count':len(df)}
log=Path('09_Kontrol/canli.json')
if log.exists():
    replies=json.loads(log.read_text())
    if isinstance(replies,list):
        poses=replies[-4]['positions']
        for side in 'RL':
            p=next(w['pose'] for w in poses if w['occurrence']==side+'13:1')
            x0=275 if side=='R' else -275
            x,y=[p['origin'][u]+x0*p['x'][u]+442*p['y'][u] for u in [0,1]]
            X,Y=frames[-1][side][-1]
            out[side]=dict(cad_mm=[x,y],model_mm=[X,Y],error_mm=hypot(x-X,y-Y))
        out['joint_count']=len(replies[-3]['joints']);out['links']=len(replies[-3]['links'])
        out['conflicts']=[len(j['conflicts']) for j in replies[-7::2]]
        print(out)
        Path('09_Kontrol/canli_kontrol.json').write_text(json.dumps(out,indent=2))
