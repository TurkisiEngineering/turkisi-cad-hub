"""One-start right-handed screw. Helical cutting tool is lofted through axial sections.
The varying floor is evaluated at each axial position. All dimensions in mm."""
from lib import *
def screw(p=30,b=3,d=29.92,hf=4.50,hm=1.70,rf=1.25,turns=(6,8,14),sub=24):
 a=p*turns[0]; c=a+p*turns[1]; L=sum(turns)*p
 def rho(x):
  return d/2-hf+(hf-hm)*min(1,max(0,(x-a)/(c-a)))
 def station(t):
  w=p-b
  lo=t*p+b/2; hi=lo+w
  l=rho(lo); h=rho(hi); r=rf; k=1-2**-.5
  # local axial section of channel cutter
  s=(cq.Workplane('XY').moveTo(lo,d/2+1.5).lineTo(lo,l+r)
   .threePointArc((lo+r*k,l+r*k),(lo+r,l)).lineTo(hi-r,h)
   .threePointArc((hi-r*k,h+r*k),(hi,h+r)).lineTo(hi,d/2+1.5).close().val())
  return s.rotate((0,0,0),(1,0,0),360*t)
 # one continuous machining tool with joint boundaries every 2 turns
 body=cyl(0,0,0,d/2,L)
 for i in range(-1,sum(turns),2):
  wire=[station(i+j/sub) for j in range(2*sub+1)]
  tool=cq.Solid.makeLoft(wire,ruled=False)
  body=body.cut(tool)
  if len(body.Solids())!=1: raise ValueError((i,len(body.Solids())))
  if __name__=='__main__': print('turn',i+1,round(body.Volume()),flush=True)
 tail=cq.Workplane('YZ',origin=(-100,0,0)).polygon(6,24/cos(pi/6)).extrude(55).val()
 nose=cq.Solid.makeCone(rho(L),4,10,(L,0,0),(1,0,0))
 s=body.fuse(cyl(-45,0,0,14.95,45),tail,nose).cut(cyl(L-10,0,0,2.1,21))
 return s
if __name__=='__main__':
 s=screw()
 print('valid',s.isValid(),len(s.Solids()),'V',s.Volume(),flush=True)
 s.exportBrep(str(P/'03_CAD'/'S01B.brep'))
 s.exportStep(str(P/'04_STEP'/'S01B.step'))
else:
 path=P/'03_CAD'/'S01B.brep'
 s=cq.Shape.importBrep(str(path)) if path.exists() else screw()
 add('S01','MİHENK 30 • Proses vidası',s,'Screw','silver','1.8550','CNC helis / ıslah / nitrürleme / taşlama','24 AF × 55 baskı mili')

