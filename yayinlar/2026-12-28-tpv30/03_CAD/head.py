"""MİHENK 30 · Split head and front-change test die. All dimensions mm."""
from lib import *
def put(code,label,s,col='steel',mat='1.2344',method='Torna, freze, ıslah, parlatma',mount='Ürün ekseni X',buy=False,d=False):
 return add('H'+code,label,s,'Die' if d else 'Head',col,mat,method,mount,buy)
def cone(x,r,R,L):
 return cq.Solid.makeCone(r,R,L,(x,0,0),(1,0,0))
def twist(s,deg):
 return s.rotate((0,0,0),(1,0,0),deg)
def hexagon(x,y,z,across,h):
 return cq.Workplane('YZ',origin=(x,y,z)).polygon(6,across/cos(pi/6)).extrude(h).val()
def bolt(code,x,y,z,m,L,key,d):
 start=x-L
 s=cyl(start,y,z,m/2,L).fuse(cyl(x,y,z,m*0.75,m))
 s=s.cut(hexagon(x+m*0.40,y,z,key,m))
 put(code,'ISO 4762 M%d×%d'%(m,L),s,'dark','10.9','Tedarik','Ana flanş' if not d else 'Kalıp flanşı',True,d)
def port(x,angle):
 # port B=3.0, seat 45 deg, thread shown at nominal OD.
 s=cyl(x,0,8,3.975,10,'Z').fuse(cq.Solid.makeCone(3.975,5.765,1.79,(x,0,18),(0,0,1)),cyl(x,0,19.79,5.765,3.21,'Z'),cyl(x,0,23,6.35,15,'Z'),cyl(x,0,38,7.5,30,'Z'))
 return twist(s,angle)
def probe(x,angle,kind):
 h=cq.Workplane('XY',origin=(x,0,65)).polygon(6,19.05/cos(pi/6)).extrude(14).val()
 s=cyl(x,0,15,3.94,3,'Z').fuse(cq.Solid.makeCone(3.94,5.73,1.79,(x,0,18),(0,0,1)),cyl(x,0,19.79,5.73,3.21,'Z'),cyl(x,0,23,6.30,15,'Z'),cyl(x,0,38,6.2,27,'Z'),h)
 if kind=='disk':
  s=s.fuse(cyl(x,0,79,8,15,'Z')).cut(cyl(x,0,16,3.2,82,'Z'))
 elif kind=='J':
  s=s.fuse(cyl(x,0,11.8,1.6,3.2,'Z'),cyl(x,0,79,4.5,12.2,'Z'),cyl(x,0,91.2,2.3,13,'Z'))
 else:
  s=s.fuse(cyl(x,0,79,5,76,'Z'),cyl(x,0,155,8,13,'Z'),cyl(x,0,168,3,18,'Z'))
 return twist(s,angle)
a=ring(870,0,0,65,15,22)
b=ring(892,0,0,65,15,42).cut(cyl(891,0,0,18.025,15))
for i,(y,z) in enumerate(positions(4,50,45),1):
 tool=cyl(869,y,z,6.6,66)
 a=a.cut(tool)
 b=b.cut(tool)
 bolt('B'+str(i),934,y,z,12,80,10,False)
for i,(x,angle,kind,label) in enumerate([(881,0,'PT','Gefran IE B35D 350 bar'),(881,-90,'PS','Gefran IE B02C 200 bar A'),(881,180,'disk','RD3H sıcak tahliye diski'),(918,0,'J','Dynisco TB422J eriyik')],1):
 if x==881: a=a.cut(port(x,angle))
 else: b=b.cut(port(x,angle))
 put('P'+str(i),label,probe(x,angle,kind),'brass' if kind=='disk' else 'silver','Inox','Tedarik / arayüz modeli','1/2-20 UNF, konik yuva',True)
for i,deg in enumerate((20,-20,160,200),1):
 y,z=52*cos(radians(deg)),52*sin(radians(deg))
 tool=cyl(875,y,z,5.05,60)
 a=a.cut(tool)
 b=b.cut(tool)
 s=cyl(876,y,z,5,58).fuse(cyl(934,y,z,3,12))
 put('R'+str(i),'Kafa kartuşu 150 W',s,'brass','Inox / MgO','Tedarik özel','Ø10 × 58',True)
for i,x in enumerate((880,920),1):
 tool=cyl(x,-67,0,2.5,42,'Y')
 if i==1: a=a.cut(tool)
 else: b=b.cut(tool)
 put('T'+str(i),'Kafa K '+('PID' if i==1 else 'limit'),cyl(x,-81,0,2.35,56,'Y').fuse(cyl(x,-75,0,5,10,'Y')),'steel','Inox','Tedarik','Ø5 kör cep',True)
put('01','Arka basınç bileziği',a)
for i,(x,h,mesh) in enumerate(((892,.4,60),(892.4,.6,40),(893,1,20)),1):
 put('F'+str(i),'Elek %d mesh (zarf)'%mesh,cyl(x,0,0,17.90,h),'dark','AISI 316L','Tel örgü, kesim','Ø35,8, paket 2 mm',True)
br=ring(894,0,0,18,1.5,12)
for n,r in ((6,4),(12,8),(18,12)):
 for y,z in positions(n,r):
  br=br.cut(cyl(893,y,z,1.5,14))
put('03','Kırıcı plaka 37×Ø3',br,'silver')
def dieblank(hole=3):
 s=cyl(934,0,0,37.5,12).fuse(cyl(946,0,0,20,52))
 s=s.cut(cone(934,15,hole/2,28)).cut(cyl(962,0,0,hole/2,37))
 for y,z in positions(4,30,45):
  s=s.cut(cyl(933,y,z,4.5,14))
 for side in (-1,1):
  s=s.cut(cyl(952,-23 if side<0 else 12,0,1.6,11,'Y'))
 return s
for i,(y,z) in enumerate(positions(4,30,45),1):
 b=b.cut(cyl(929-10,y,z,4,16))
 bolt('C'+str(i),946,y,z,8,25,6,True)
put('02','Ön plaka taşıyıcısı',b,'steel')
put('04','Ø3 değişim kalıbı',dieblank(),'silver',d=True)
for i,side in enumerate((-1,1),3):
 put('T'+str(i),'Kalıp K '+('PID' if i==3 else 'limit'),cyl(952,-38 if side<0 else 12,0,1.5,26,'Y'),'silver','Inox','Tedarik','Ø3,2 kör cep',True,True)
put('05','Kalıp mika 300 W',ring(957,0,0,25,20,38).cut(box(956,-1,19,40,2,8)),'brass','Mika / pirinç','Tedarik özel','Ø40 × 38',True,True)
for i,x in enumerate((960,988),1):
 put('K'+str(i),'Sıkma bandı',ring(x,0,0,26,25,5),'steel','AISI 304','Bant, şekillendirme','Ø50',True,True)
# Atmospheric open catch cup mounted on deck. Back and front guards over outlet.
cup=cyl(881,0,-200,32,117,'Z').cut(cyl(881,0,-197,30,116,'Z'))
put('06','Açık tahliye kabı',cup,'dark','AISI 304','Çekme / kaynak','Z−200 taban')
hood=box(937,-88,-85,123,176,174,9,'|X').cut(box(935,-86,-89,127,172,176,7,'|X'))
for y in (-88,86):
 hood=hood.fuse(box(903,y,-200,36,2,120))
for y in (-105,88):
 foot=box(902,y,-200,28,17,3)
 foot=foot.cut(cyl(916,y+8.5,-201,3.3,5,'Z'))
 hood=hood.fuse(foot)
put('07','Kalıp sıçrama kaputu',hood,'white','AISI 304','2 mm büküm / kaynak','Tabla 2× M6, x916 y±96,5',False,True)
if __name__=='__main__':
 hs=[i for i in items if i['id'].startswith('H')]
 print(len(hs),'parts',flush=True)
 for i,p in enumerate(hs):
  s=p['shape']
  if not s.isValid() or len(s.Solids())!=1: print('invalid or multisolid',p['id'],len(s.Solids()),flush=True)
  for j in hs[:i]:
   t=j['shape']
   u,v=s.BoundingBox(),t.BoundingBox()
   if all(getattr(u,a+'min')+1e-5<getattr(v,a+'max') and getattr(v,a+'min')+1e-5<getattr(u,a+'max') for a in 'xyz'):
    overlap=s.intersect(t).Volume()
    if overlap>1e-4: print('overlap',p['id'],j['id'],overlap,flush=True)
 print('done')
