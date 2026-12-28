import math,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P/'03_CAD'))
from lib import *
f=Path(__file__).with_name('_d21_tmp.step')
def check(h,name):
 h.exportStep(str(f))
 b=cq.importers.importStep(str(f)).val()
 print(name,len(h.Solids()),h.isValid(),h.Volume(),b.isValid(),b.Volume(),flush=True)
 if not b.isValid():
  for i,w in enumerate(b.Faces()):
   if not w.isValid():print(' bad',i,w.geomType(),w.Center().toTuple(),flush=True)
orig=cq.importers.importStep(str(P/'04_STEP'/'Parca'/'D21.step')).val()
print('Current file',orig.Volume(),orig.isValid())
for r in [9,8]:
 for (a,b) in [(0,0),(1,0),(0,1),(1,1)]:
  x=-149;L=77
  h=box(x,-65,-72,L,130,142,r,'|X')
  h=h.cut(cyl(x-1,0,0,28,L+2)).cut(cyl(-87,0,0,34,16))
  h=h.cut(*[cyl(x-a,y,z,5.5,L+2*a) for y in (-51,51) for z in (-49,49)],*[cyl(-103,y,-72-b,6,16+b,'Z') for y in (-50,50)])
  check(h,('rad',r,a,b))
for t in (0,1,2,3,4,5,6,7,8):
 x=-149;L=77
 h=box(x,-65,-72,L,130,142,9,'|X')
 c=cyl(x-1,0,0,28,L+2)
 b=cyl(-87,0,0,34,16)
 holes=[cyl(x-1,y,z,5.5,L+2) for y in (-51,51) for z in (-49,49)]
 holes2=[cyl(-103,y,-73,6,17,'Z') for y in (-50,50)]
 if t==0:
  h=h.cut(c).cut(b)
  check(h,'inner')
  h=h.cut(*holes)
  check(h,'axial')
  h=h.cut(*holes2)
 if t==1:h=h.cut(b).cut(c).cut(*holes).cut(*holes2)
 if t==2:h=h.cut(c).cut(b.rotate((0,0,0),(1,0,0),90)).cut(*holes).cut(*holes2)
 if t==3:h=h.cut(*holes2).cut(*holes).cut(c).cut(b)
 if t==4:h=h.cut(c.fuse(b).clean()).cut(*holes,*holes2).clean()
 if t==5:h=h.cut(*holes,*holes2).cut(c.fuse(b).clean())
 if t==6:h=h.cut(*holes,*holes2).cut(c).cut(cyl(-72,0,0,34,15).rotate((-72,0,0),(-72,1,0),180))
 if t==7:h=h.cut(cyl(-150,0,0,28,63)).cut(b).cut(*holes,*holes2)
 if t==8:
  h=h.cut(c).cut(b).cut(*holes,*holes2)
  for a in [0,10,20,30]:
   h.exportStep(str(f),write_pcurves=False)
   z=cq.importers.importStep(str(f)).val()
   print('nop',z.isValid(),z.Volume(),flush=True);break
 check(h,t)
f.unlink(missing_ok=True)
