from poses import *
name="Ac - Kapat 95"
def study(c,name,qs):
 return cmd(c,'motion.study',name=name,steps=len(qs)-1,keys=[dict(joint=drive,points=[[i,float(x)] for i,x in enumerate(qs)])])
def view(c):
 v=cmd(c,'view.apply',view='Kapali')['camera'];v.pop('up',None);v.update(distance=401,pitch=.27,yaw=1.24,target=[-28,85,-110])
 print(cmd(c,'view.apply',camera=v))
def record(c):
 x=call(c,'inspect_design',measure=False,sketches=False)
 assert Path(x['path']).name=='mengene-r2.sc' and not x['dirty'] and x['marker']==172
 assert not cmd(c,'joint.list')['joints']
 print(cmd(c,'edit.checkpoint'))
 print(cmd(c,'file.save_as',path=str(base/'yapim.sc')))
 setup(c,'live')
 view(c)
 print(cmd(c,'browser.visibility',folder='joints',visible=False))
 qs=curve(95,60,10)
 info=study(c,name,qs);log('study',info);print(str(info)[:200])
 print(cmd(c,'file.save_as',path=str(base/'bagli.sc')))
 for i in (0,25,46,60,70,95,120,140):
  m=cmd(c,'motion.play',study=name,step=i)
  print(i,str(m)[:185]);log('play'+str(i),m)
  j=cmd(c,'joint.list');print([u['values'][0]['value'] for u in j['joints'] if u['values']])
  time.sleep(.6)
def export(c):
 for f in ('motion.export','motion.plot'):
  result=cmd(c,f,study=name,samples=141)
  log(f,result);print(str(result)[:460])
if __name__=='__main__':
 c=SC();assert 'connected to the SolidCraft app' in c.backend
 try:
  if len(sys.argv)==1:record(c)
  export(c)
 finally:c.close()
