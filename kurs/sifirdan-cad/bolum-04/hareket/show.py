from motion import *
from actual import *
c=SC()
try:
 assert 'connected to the SolidCraft app' in c.backend
 x=call(c,'inspect_design',measure=False,sketches=False)
 assert Path(x['path']).name=='bagli.sc' and x['marker']==185
 print(study(c,'Kisa cevrim 53',curve(53,60,10)))
 for f in ('motion.export','motion.plot'):
  result=cmd(c,f,study='Kisa cevrim 53',samples=141)
  log(f+'53',result)
  if f=='motion.export':print(actual(cmats(result['samples'][70])))
 print(cmd(c,'motion.list')['studies'][0]['name'])
 v=cmd(c,'view.apply',view='Kapali')['camera'];v.pop('up',None);v.update(distance=417,pitch=.25,yaw=1.24,target=[-31,82,-125])
 print(cmd(c,'view.save',name="Hareket",camera=v));print(cmd(c,'view.set_home',camera=v));print(cmd(c,'view.apply',camera=v))
 for i in list(range(0,141,2)):
  z=cmd(c,'motion.play',study=name,step=i)
  if i in [0,70,140]:print('play',i,z['conflicts'])
  assert not z['conflicts']
  time.sleep(.073)
 log('end-joints',cmd(c,'joint.list'));log('studies',cmd(c,'motion.list'));m=call(c,'measure',summary=True);log('end-vol',m)
 print('count',m['body_count'],m['total'])
 print(cmd(c,'file.save_as',path=str(base/'hareket-r1.sc')))
finally:c.close()
