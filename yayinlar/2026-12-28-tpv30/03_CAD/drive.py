"""MİHENK 30 drive. OEM internal components represented by envelopes. R16-20."""
from lib import *
start_D=len(items)
def D(code,name,s,col='steel',rot=False,mat='Çelik',mnt='Eksen X',buy=True):
 return add('D'+str(code),name,s,'Rotor' if rot else 'Drive',col,mat,'Katalog temsili' if buy else 'CNC işleme',mnt,buy)
def holes(s,tools):
 return s.cut(*list(tools))
def bolt(x,y,z,L,axis='Z',r=6):
 at=(x,y,z+L) if axis=='Z' else (x+L,y,z)
 return cyl(x,y,z,r,L,axis).fuse(cyl(*at,r*1.5,r*1.8,axis))
def C(x,r,L):
 return cyl(x,0,0,r,L)
def set4(x1,x2,a):
 return [(x,y) for x in [x1,x2] for y in [-a,a]]
# SEVA-tec motor 100L2 4p, 326 + 60. Rotor inside the commercial reducer is schematic.
b5=positions(4,107.5,45)
mo=cyl(-941,0,15,85,248).fuse(cyl(-693,0,15,125,13),cyl(-680,0,15,90,4),cyl(-676,0,15,14,56))
mo=holes(mo,(cyl(-695,y,z+15,7.5,17) for y,z in b5))
fins=[box(-930,84,13.25,224,15,3.5).rotate((0,0,15),(1,0,15),a) for a in range(0,360,10) if not 50<=a<=130]
mo=mo.fuse(*fins,box(-886,-47,81,110,94,36,7))
D('01','SEVA-tec MX3-100L2-4 3 kW B5 gövde',mo,'blue',False,'Alüminyum döküm','4×Ø15 PCD215, Ø180 pilot')
fan=cyl(-1006,0,15,99.5,65)
fan=holes(fan,[box(-1007,y-2.5,15-(82**2-y**2)**.5,9,5,2*(82**2-y**2)**.5) for y in range(-72,73,12)])
D('02','MX3 fan kafesi',fan,'dark',mnt='D01 dahil')
D('03','MX3 klemens kutusu',box(-894,-54,117,126,108,46,8),'blue',mnt='D01 dahil')
D('04','MX3 kapak',box(-897,-57,163,132,114,8,8),'dark',mnt='D01 dahil')
for i,r in enumerate([12.5,8]):
 D('05'+str(i),'MX3 kablo rakoru M'+str(int(2*r)),ring(-856+48*i,54,139,r,r*.57,24,'Y'),'black',mnt='D01 dahil')
# Gearbox and matching input flange
g=cyl(-680,0,15,125,14).fuse(cyl(-666,0,15,78,45),box(-621,-81,-91,174,162,222,28,'|X'),C(-447,64,17),box(-598,-68,-110,148,136,28,8))
g=g.cut(cyl(-680,0,15,90,5),cyl(-680,0,15,14,62),*[cyl(-681,y,z+15,6.75,17) for y,z in b5])
fix=set4(-599,-449.5,90)
foot=holes(box(-616,-107.5,-130,185,215,20,9),(cyl(x,y,-131,7,22,'Z') for x,y in fix))
D('06','Chiaravalli CHC35 P C 15,3',g.fuse(foot),'dark',False,'Döküm','4×Ø14 149,5 ×180')
for i,(y,z) in enumerate(b5):
 D('07'+str(i),'Flanş bağlantısı M12',bolt(-693,y,15+z,27,'X'),'silver',mnt='B5, somun temsili')
ped=holes(box(-626,-118,-200,202,236,70,8),(cyl(x,y,-165,6,36,'Z') for x,y in fix))
D('08','Redüktör altlık bloğu',ped,'blue',False,'S355','Yüzey kaynağı sonrası işle',False)
for i,(x,y) in enumerate(fix):
 D('09'+str(i),'CHC ayak M12×50',bolt(x,y,-160,50),mnt='D08')
# Hub keys according to shaft section and keyway radial depth
key1=box(-423,-5,12.5,56,10,8,4.99)
key2=box(-329,-6,15,50,12,8,5.99)
D('10','CHC35 çıkış mili',C(-430,17.5,70).cut(key1,C(-388,5.1,28)),'silver',True,mnt='D06 dahil')
D('11','Kama 10×8×56',key1,'steel',True,mnt='D10')
D('12','Kama 12×8×50',key2,'steel',True,mnt='D16')
# KTR SH48. Representative circular jaws with interposed spider.
spider=ring(-356.5,0,0,52.5,25.5,21)
for i,(x,r,xx,k,bore) in enumerate([(-416,17.5,-360,10,20.8),(-332,20,-356,12,23.3)]):
 hub=ring(x,0,0,52,r,56).cut(box(x,-k/2,0,56,k,bore))
 jaws=[cyl(xx,y,z,10,24) for y,z in positions(4,39,45*i)]
 hub=hub.fuse(*jaws)
 spider=spider.cut(*[cyl(-357,y,z,10.2,22) for y,z in positions(4,39,45*i)])
 D('1'+str(i+3),'KTR ROTEX SH48 göbek Ø'+str(2*r),hub,'dark',True,'GJL','Kama JS9')
D('15','ROTEX 48 98 ShA yıldız',spider,'orange',True,'PUR','Göbek arası 28')
# Axial spindle, deep blind polygon pocket. Resolve the thrust on the -X face of shoulder.
hexseat=cq.Workplane('YZ',origin=(-100,0,0)).polygon(6,24.05/cos(pi/6)).extrude(56).val()
shaft=C(-332,20,287).fuse(C(-238,23,16),C(-183,36,16),C(-167,23,80)).cut(key2,hexseat)
D('16','Baskı mili AF24,05',shaft,'silver',True,'42CrMo4+QT','Ø40, yuvada düz taban',False)
# Standard purchased bearings are clearance envelopes
for i,x in enumerate([-253,-87]):
 D('17'+str(i),'NTN-SNR 6008',ring(x,0,0,34,20,15),'steel',False,'100Cr6','Ø68 H7 ×15')
D('18','SKF 51408',ring(-219,0,0,45,20,36),'brass',False,'100Cr6','Ø90 ×36, sabit omuz Ø56')
for i,x in enumerate([-263,-70]):
 D('19'+str(i),'SKF 40×62×8 CRW1 R',ring(x,0,0,31,20,8),'rubber',False,'NBR','Ø62 H8')
# Split housing retained through four axial clamps
ax=[(y,z) for y in (-51,51) for z in (-49,49)]
fix2=set4(-216,-103,50)
for i,(x,L) in enumerate([(-253,104),(-149,77)]):
 h=box(x,-65,-72,L,130,142,8,'|X')
 h=h.cut(C(x-1,28,L+2)).cut(C(-87 if i else -254,34,16))
 if not i: h=h.cut(C(-219,45,70))
 h=h.cut(*[cyl(x,y,z,5.5,L) for y,z in ax],*[cyl(a,b,-72,6,16,'Z') for a,b in fix2 if x<a<x+L])
 D('2'+str(i),'Kartuş '+('ön' if i else 'arka'),h,'blue',False,'C45+N','Ortak bağlamada işle',False)
 x=-72 if i else -265
 cover=ring(x,0,0,61,21,12).fuse(box(x,-65,-67,12,130,134,8,'|X').cut(C(x,21,12)))
 cover=cover.cut(C(-70 if i else -263,31,8),C(-72 if i else -255,31,2),*[cyl(x,y,z,5.5,12) for y,z in ax])
 D('22'+str(i),'Kartuş keçe kapağı '+('ön' if i else 'arka'),cover,'steel',False,'C45','Ø62 H8',False)
for j,(y,z) in enumerate(ax):
 D('23'+str(j),'Kartuş bağı M10×215',bolt(-275,y,z,215,'X',5),'silver',mnt='Ø11 geçiş')
 D('24'+str(j),'M10 somun',ring(-273,y,z,8.5,5,8),'steel',mnt='D23')
# Welded saddle with through access bores for the cartridge screws from underside
pad=box(-257,-99,-200,190,198,20,9).fuse(box(-248,-53,-180,174,106,88,8),box(-253,-65,-92,181,130,20,6))
pad=pad.cut(*[cyl(a,b,-200,6.5,128,'Z') for a,b in fix2],*[cyl(a,b,-200,11,17,'Z') for a,b in fix2])
D('25','İtme kartuşu sehpası',pad,'dark',False,'S355','Alt plaka kaynaklı, işlenmiş',False)
for i,(a,b) in enumerate(fix2):
 v=cyl(a,b,-183,6,125,'Z').fuse(cyl(a,b,-195,9,12,'Z'))
 D('26'+str(i),'Kartuş alt bağ M12×125',v,'silver',mnt='D25 alt yükleme')
if __name__=='__main__':
 print('n=',len(items)-start_D)
 for p in items[start_D:]:
  s=p['shape']
  assert s.isValid() and s.Volume()>0 and s.BoundingBox().xmax < -44.99,p['id']
 print('ok')
