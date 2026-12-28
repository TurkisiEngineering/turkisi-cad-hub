from pathlib import Path
import math,json,os,subprocess
root=Path(__file__).resolve().parents[1]
os.chdir(root)
p=Path('08_Kod')
f=next(c['frames'] for c in json.load(open('04_Analiz/poses.json'))['cases'] if c['w']==330 and c['d']==300 and c['dx']==40)
assert len(f)==33
cmd=[]
def c(command,**params):cmd.append(dict(command=command,params=params))
def insert(key,ground=False):
    c('file.insert_step',name=key,path='03_STEP/Hareket/'+key+'.step',flatten=True,names='product')
    if ground:c('occurrence.ground',occurrence=key+':1',grounded=True)
def joint(name,a,b,x,y,z=(0,0,1),limit=(0,180),kind='revolute'):
    c('joint.as_built',name=name,a=a,b=b,at=dict(point=[x,y,0],z=list(z),occurrence=a),type=kind,limits=[list(limit)],quiet=True)
def link(a,b,ratio):c('joint.motion_link',a=a,b=b,ratio=ratio)
def slide(name,b,x,y,d,hi):joint(name,'base',b,x,y,d,(0,hi),'slider')
keys=[]
def key(name,func):
    pts=[[i*2,round(func(q),7)] for i,q in enumerate(f)]
    pts+= [[144-t,v] for t,v in pts[::-1]]
    keys.append(dict(joint=name,points=pts))
insert('base',True)
for n in ['fixedline','top','R00','L00']:insert(n,True)
for n in ['drum','carriage','stopR','stopL']+['pul'+str(j) for j in range(5)]:insert(n)
for side in 'RL':
    for j in range(1,14):insert(side+str(j).zfill(2))
# Ellipse and sleeve-omitted contact reference
rig=json.loads((p/'tezgah.json').read_text())
cmd.extend(rig[:10])
c('appearance.assign',bodies=['Manken'],color='#D99D70',opacity=.43)
# Sliding graphical line spans conceal variable free lengths without scaling the fork.
for j,(x,ya,yb) in enumerate([(18,-54,-82),(-18,-54,-82),(0,-168,-106)]):
    for i in range(3):
        name='Hat'+str(j)+str(i)
        y=ya+((-3*i-22) if j<2 else 20*i)
        c('solid.cylinder',name='Tel_'+name,radius=1.05+.12*i,height=22,base=[x,y,0],axis='Y',operation='new',body_name=name)
        c('appearance.assign',bodies=[name],color='#F28B12')
        if i:
            c('component.create',name='Tel'+name,parent='root',activate=False)
            c('component.move_bodies',bodies=[name],component='Tel'+name)
joint('Tambur','base','drum',-15,-168,(0,0,-1),(0,130))
slide('Kizak','carriage',0,-82,(0,-1,0),34)
link('Tambur','Kizak',math.pi*15/180)
key('Tambur',lambda v:math.degrees(v['s']/15))
for j in range(3):
    for i in (1,2):
        name='Hat'+str(j)+str(i)
        slide(name,'Tel'+name,0,0,(0,-1,0),34)
        link('Kizak',name,i*.5)
for j,(x,y,d) in enumerate([(235,-18,-1),(-235,-18,1),(36,-54,1),(-36,-54,-1),(0,-82,1)]):
    joint('Kasnak'+str(j),'base' if j!=4 else 'carriage','pul'+str(j),x,y,(0,0,d),(0,115) if j!=4 else (-90,90))
key('Kasnak4',lambda v: math.degrees((v['pullL']-v['pullR'])/36))
for h,side in enumerate('RL'):
    d=1-2*h
    slide('Bilezik'+side,'stop'+side,d*134,-36,(-d,0,0),34)
    key('Bilezik'+side,lambda v:v['pull'+side])
    for n in (h,h+2):link('Bilezik'+side,'Kasnak'+str(n),180/(math.pi*18))
    for i in range(1,14):
        name=side+str(i).zfill(2)
        joint('Buk_'+name,side+str(i-1).zfill(2),name,275*d,10+(i-1)*36,(0,0,d),(0,17))
        def bend(v):
            q=[0]+v['q'+side]+[0]
            return .5*(q[i-1]+q[i])
        key('Buk_'+name,bend)
c('browser.visibility',folder='joints',visible=False)
c('browser.visibility',features=['top'],visible=False)
c('motion.study',name='SARMAL',steps=144,keys=keys)
for step in [0,24,64,144]:
    c('motion.play',study='SARMAL',step=step)
    c('joint.list')
(p/'canli.json').write_text(json.dumps(cmd,indent=1))
log=Path('09_Kontrol/canli.json')
target=Path('02_CAD/SARMAL_Canli.sc')
proc=subprocess.run(['solidcraft-cli','run',str(p/'canli.json'),'--validation','off','--results','--save',str(target),'--json-out',str(log)])
t=json.loads(log.read_text())
if proc.returncode:print(str(t.get('error','?'))[:900]);raise SystemExit(2)
for i in [-8,-6,-4,-2]:
    play,details=t[i:i+2] if i!=-2 else t[-2:]
    print('step',play.get('step'),'conflicts',play.get('conflicts'),'unmoved',play.get('unmoved'),'joints',len(details['joints']),'floating',details.get('floating'),'errors',details['errors'])
    print({k['name']:k['values'][0]['value'] for k in details['joints'] if k['name'] in ['Tambur','Kizak','Buk_R01','Buk_L01','Kasnak4','Hat02']})
(p/'canli_kapali.json').write_text(json.dumps([dict(command='motion.play',params=dict(step=64,study='SARMAL'))]))
subprocess.run(['solidcraft-cli','snapshot',str(p/'canli_kapali.json'),'--in',str(target),'--view','top','--width','950','--height','760','--no-grid','--no-axes','--out','06_Studio/Canli.png'])
