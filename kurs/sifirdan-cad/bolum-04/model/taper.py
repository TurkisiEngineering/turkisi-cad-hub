from cylinder import *
from pathlib import Path
import subprocess as sp,json,sys
def tool(a=90,phase=0):
 t='N'+str(a);n='Neg'+str(a);q='Z'
 r=.1695
 cyl(n,'sleeve',(0,0,.7204),q,.28,.2639)
 cyl(n,'pilot',(0,0,.7),q,r,.32,'cut')
 add('solid.thread',name=n+' thread',faces=[dict(body=n,point=pt([r,0,.94]))],form='npt',designation='1/8-27 NPT',modeled=True,**{'from':pt([0,0,.9843])})
 cyl(t,'material',(0,0,.7204),q,.23,.2639)
 add('solid.combine',target=t,tools=[n],name=t+' male',operation='cut')
 add('solid.scale',name=t+' profile',bodies=[t],factors=[1.04625,1.04625,1],origin=[0,0,0])
 rev(t,'crest',(0,0,0),(0,0,1),(1,0,0),[(.4363,0),(.5118,.1308),(.7204,.1308),(.7204,.177984),(.94869,.18509),(1.03,.2664),(1.03,0)],'join')
 if phase:add('solid.move',bodies=[t],axis=[0,0,1],angle=phase,origin=[0,0,0],name=t+' phase')
 return t
def run(arg):
 Path(arg+'.json').write_text(json.dumps({'commands':steps}))
 res=sp.run(['solidcraft-cli','run',arg+'.json','--out',arg+'.stl','--chord','.004'],capture_output=True,text=True)
 print(res.returncode,res.stderr[-650:],res.stdout[:890])
if __name__=='__main__':
 tool(90,-35.4);run('taper-next')



