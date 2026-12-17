from bridge import *
from arms import *
def live():
 c=SC()
 assert 'connected to the SolidCraft app' in c.backend,c.backend
 return c
def render(c):
 cam=c.cmd('view.apply',view='iso')['camera'];cam.update(yaw=-1.13,pitch=.38)
 cam.pop('up',None)
 c.cmd('view.apply',camera=cam);c.cmd('view.fit')
def make(c,f,start=0,stop=None,delay=1.15):
 steps.clear(); f()
 m=c.do('measure',summary=True) if start else None
 name=f.__name__
 idx=start
 for i,s in enumerate(steps):
  if i<start:continue
  if stop is not None and i>=stop:break
  if not s['command'].startswith(('solid.','body.')) and i+1<len(steps):continue
  if name=='P02' and i+1<len(steps) and not any(x in s['params'].get('name','') for x in ('Yanak','1.619','Disk','Bas 2.182 -1')):continue
  if name=='P05' and not any(x in s['params'].get('name','') for x in ('Uclar','Bas 3.432 -1','Bas 0.932 -1','Birlesim')):continue
  if name=='P07' and i not in [0,26,44,57,85,127,166,178,189,198,209,218]:continue
  batch=steps[idx:i+1]
  print(name,idx,i,s['params'].get('name',''),flush=True)
  v=c.do('batch',commands=batch,verbose=False)
  if not isinstance(v,dict) or not v.get('ok') or v.get('failing'):
   print(str(v)[:950]);raise SystemExit(1)
  idx=i+1
  m=c.do('measure',summary=True)
  print([(b['name'],round(b['volume_mm3'],2),b['closed']) for b in m['bodies'] if b['name'].startswith(name[:2])][-3:],flush=True)
  with open('stages.jsonl','a',encoding='utf8') as log:print(json.dumps(dict(stage=name,stop=idx,commands=batch,measure=m)),file=log)
  if idx==i+1 and (batch[0]==steps[start] or s['params'].get('operation')=='new'):render(c)
  time.sleep(delay)
 if stop is None:
  render(c)
  print(c.cmd('file.save_as',path=str(base/(name+'-stage.sc')),overwrite=True))
if __name__=='__main__':
 import arms,cylinder,hardware
 c=live()
 try:
  n=sys.argv[1];fn=next(getattr(mod,n) for mod in [arms,cylinder,hardware] if hasattr(mod,n))
  if n=='P01' and len(sys.argv)==2:
   x=c.do('inspect_design',measure=False,sketches=False);assert not x['timeline']
   print(c.cmd('view.frame',set='top',camera=dict(target=[0,0,0],yaw=pi,pitch=0,distance=150)))
  make(c,fn,*[int(i) for i in sys.argv[2:]])
 finally:c.close()


