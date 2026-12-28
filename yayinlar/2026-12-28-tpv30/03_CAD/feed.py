"""MİHENK 30 feed module. Datum is screw axis, positions in mm."""
from lib import *
def part(n,label,shape,color='silver',mat='1.4301',process='CNC / pasivasyon',mount='F01',buy=False):
    return add('F%02d'%n,label,shape,'Feed',color,mat,process,mount,buy)
def port(z,h):
    return box(6,-11,z,48,22,h,5)
def vertical(x,y,z,r,L):
    return cyl(x,y,z,r,L,'Z')
def bolt(x,y,z,r,h):
    return vertical(x,y,z-h,r,h).fuse(vertical(x,y,z,1.55*r,2*r)).cut(cq.Workplane('XY',origin=(x,y,z+r*.85)).polygon(6,2*r).extrude(r*1.5).val())
stud=[(x,y) for x in (-27,54) for y in (-48,48)]
gate=[(x,y) for x in (-8,68) for y in (-24,24)]
def holes(body,coords,r,z,h):
    return body.cut(*[vertical(x,y,z,r,h) for x,y in coords])
# Positive axial reaction by split integral key. Key length 9.90 in 10 mm groove.
seat=compound([cyl(-41,0,0,35.005,25.05-10),cyl(-25.95,0,0,32.05,9.90),cyl(-16.05,0,0,35.005,96.05)])
top=box(-40,-61,0,119,122,62,6)
low=box(-40,-61,-62,119,122,61.95,6)
for cutter in seat.Solids():
    top=top.cut(cutter)
    low=low.cut(cutter)
top=holes(holes(top.cut(port(0,65)),stud,5.5,-1,65),gate,3,48,15)
top=holes(top,stud,8.5,51,12)
low=holes(low,stud,5,-31,33)
for x in (-6,65):
    top=top.cut(cyl(x,-62,43,3,97,'Y'),cyl(x,-62,43,6.6,12,'Y'))
top=top.cut(cyl(-10,31,43,3,90),cyl(70,31,43,5,10))
part(1,'Soğutulan sabit üst çene',top,'steel','42CrMo4+QT','CNC / kimyasal Ni','Kovan Ø70 / Ø64 kanal')
part(2,'Sabit alt çene',low,'steel','42CrMo4+QT','CNC / kimyasal Ni','F03 / Ø64 kanal')
baseholes=[(x,y) for x in (-19,58) for y in (-80,80)]
base=holes(box(-40,-100,-200,119,200,18,8),baseholes,6.6,-201,20)
part(3,'Boğaz ayak levhası',base,'dark','S355','CNC / kaynak / boya','Tabla 4×Ø13,2')
for k,y in enumerate((-59,43)):
    part(4+k,'Çene taşıyıcı gövde',box(-37,y,-182,113,16,120),'dark','S355','Lazer / kaynak','F02 ve F03')
for k,(x,y) in enumerate(stud):
    part(6+k,'Çene bağlantısı M10×80',bolt(x,y,51,5,80),'black','10.9','ISO 4762','F01 / F02',True)
for k,x in enumerate((-6,65)):
    fit=ring(x,-88,43,6,3,27,'Y').fuse(ring(x,-61,43,6.55,3,10,'Y'),ring(x,-72,43,9,3,11,'Y'))
    part(10+k,['Su girişi','Su dönüşü'][k],fit,'brass','CW617N','G1/4 adaptör zarfı','G1/4 / Ø12',True)
    part(12+k,'Su hattı tanıtım yüzüğü',ring(x,-83,43,7,6,7,'Y'),['blue','orange'][k],'PA','Enjeksiyon','Su adaptörü',True)
part(14,'Temizleme tapası',cyl(71,31,43,4.95,8),'brass','CW617N','M10×1','F01 yan geçiş',True)
# Cassette fits over throat, rails straddle gate. Fixed round safety bars below gate.
def flange(z,h):
    return holes(box(-17,-37,z,94,74,h,6).cut(port(z-1,h+2)),gate,3.3,z-1,h+2)
grate=flange(62,8)
for k in range(1,8):
    x=6+6*k
    grate=grate.fuse(cyl(x,-12,66,1,24,'Y'))
part(15,'Kaynaklı sabit ızgara',grate,mount='F01 / M6')
for k,x in enumerate((-17,60.25)):
    part(16+k,'Sürgü kızağı',holes(box(x,-36,70,16.75,72,3.4,2),gate,3.3,69,6),'steel',mount='F15')
slide=box(0,-115,70.2,60,151,3,3).cut(port(69,6))
part(18,'Granül sürgüsü · açık',slide,mount='F16/17 / kapatmak için −Y 30')
part(19,'Sürgü tutamağı',box(-4,-130,63.2,68,15,17,4),'teal','PA66','Freze / ankraj','F18 uç')
part(20,'Huni taban flanşı',flange(73.4,8),mount='F16 / F17')
for k,(x,y) in enumerate(gate):
    part(21+k,'Kaset M6×30',bolt(x,y,81.4,3,30),'black','A4-80','ISO 4762','F20 / F01',True)
# Formed lower and upper cones. First transition keeps width inside guard slot.
def transition(z,h,a,b,c,d):
    def wall(t):
        return (cq.Workplane('XY',origin=(30,0,z)).rect(a+t,b+t)
          .workplane(offset=h).rect(c+t,d+t).loft(ruled=True).val())
    return wall(3).cut(wall(0))
part(25,'Huni boğazı',transition(81.4,142.6,48,22,90,80),'silver','1.4301','Büküm / TIG / polisaj','F20 kaynak')
for i,(x,y) in enumerate(baseholes):
    screw=vertical(x,y,-217,5.1,17).fuse(vertical(x,y,-200,6,18),vertical(x,y,-182,9,12))
    screw=screw.cut(cq.Workplane('XY',origin=(x,y,-176)).polygon(6,10/cos(pi/6)).extrude(7).val())
    part(35+i,'Ayak M12×35',screw,'black','10.9','ISO 4762','F03 / tabla',True)
if __name__=='__main__':
    for p in items:
        s=p['shape']
        print(p['id'],s.isValid(),len(s.Solids()),round(s.Volume(),2),flush=True)
    print('Feed solids checked')

