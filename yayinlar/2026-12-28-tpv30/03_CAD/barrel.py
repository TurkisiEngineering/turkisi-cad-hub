from lib import *
def barrel(od=70, bore=30, stations=(80,330,580), f=850):
 s=cyl(-40,0,0,od/2,f+40).fuse(cyl(f,0,0,65,20)).cut(cyl(-41,0,0,bore/2,f+62))
 s=s.cut(box(6,-11,0,48,22,60,5),ring(-26,0,0,od/2+1,32,10))
 for y,z in positions(4,50,45):
  s=s.cut(cyl(f+1,y,z,5.1,20))
 for a in stations:
  for ax in 'ZY':
   def drill(r,L):
    v=od/2-L
    return cyl(a+82,0 if ax=='Z' else v,v if ax=='Z' else 0,r,L+1,ax)
   s=s.cut(drill(2.5,14),drill(4.4,10))
 return s
add('B01','Monoblok kovan',barrel(),'Barrel','steel','1.8550','Derin delme · honlama · nitrürleme','Boğaz sabit / ön kızak serbest')
def sh(code,t,shape,clr='white',mat='AISI 304',me='Lazer / büküm',mount='Siper şasesi',purchase=False):
 return add(code,t,shape,'Shroud',clr,mat,me,mount,purchase)
for j,a in enumerate((80,330,580),1):
 def zn(k,n,s,c='steel',mat='AISI 304',me='Satın alma',mount='Kovan',buy=True):
  add(f'Z{j}_{k}',f'Z{j} · '+n,s,f'Zone{j}',c,mat,me,mount,buy)
 for i,h in enumerate([40,125,210],1):
  x=a+h-15
  heat=ring(x,0,0,38.8,35,30).cut(box(x-1,-2,34,32,4,10))
  heat=heat.fuse(box(x+3,2,37,24,8,9),box(x+3,-10,37,24,8,9))
  zn('R'+str(i),'4040.81 · 300 W',heat,'brass','Mika / pirinç')
  zn('E'+str(i),'PE ve güç çıkışı',box(x+6,38,-6,18,15,12,2,'|Y').cut(cyl(x,0,0,38.8,30)),'black','Seramik','Klemens zarfı','Rezistans',False)
 for ax in 'ZY':
  def part(r,s,L):return cyl(a+82,0 if ax=='Z' else s,s if ax=='Z' else 0,r,L,ax)
  zn('TC'+ax,('Kontrol' if ax=='Z' else 'Sınır')+' K',part(2.35,21,44).fuse(part(4.3,25,10),part(7.5,35,15),part(5.75,50,10)),'silver','Inox / K')
 # cooling ring packs, relieved around probes
 for k,(x,l) in enumerate([(a+58,14),(a+92,15),(a+143,49)]):
  pack=ring(x,0,0,38,35,l)
  pack=pack.fuse(*[ring(i,0,0,53,37,1.5) for i in range(x+1,x+l-1,5)])
  zn(f'C{k}','Kanatlı ısı yayıcı',pack,'silver','Al 6082','Torna / yarma','Kovan',False)
 # one remote blower, three throttled takeoffs
 x=a+125
 zn('Hub','Kelebek klape',cyl(x,0,-122,37,2,'Z').rotate((x,0,-121),(x+1,0,-121),23).fuse(cyl(x-38,0,-121,2.5,76)),'steel','AISI 304','Debi ayarı','Klape seti',False)
 zn('Fan','24 V modülasyon servosu',box(x+42,-20,-139,29,40,33,3),'teal','24 V DC','Aktüatör zarfı','Klape')
 zn('Air','Üfleme kanalı',ring(x,0,-140,42,39,40,'Z'),'dark','AISI 304','Kıvırma','Dağıtıcı',False)
 # slotted rounded formed shroud
 wrap=box(a+2,-126,-100,246,252,215,24,'|X').cut(box(a+1,-124,-98,248,248,211,22,'|X'))
 wrap=wrap.cut(cyl(x,0,-101,39,4,'Z'),*[box(a+29+i*14,-80,112,6,160,5,2.9) for i in range(15)])
 sh('G'+str(j),'Sıcak bölge siperi '+str(j),wrap,'white')
 sh('G'+str(j)+'B','Zon gösterge çizgisi',box(a+17,-128,38,216,2,6,1.5,'|Y'),'teal','Al','Eloksal')
 for i in range(j):
  sh('G'+str(j)+'I'+str(i),'Zon indeksi',box(a+28+i*13,-128,-30,7,2,30,1.5,'|Y'),'dark','Al','Eloksal')
 for i,dx in enumerate((16,234)):
  for k,z in enumerate((-56,66)):
   sh(f'G{j}P{i}{k}','Siper bağlantısı',cyl(a+dx,-130,z,4.5,4,'Y'),'steel','A2','M5','Siper',True)
 for i,y in enumerate((-89,77)):
  sh(f'G{j}S{i}','Plenum ayağı',box(a+112,y,-200,26,12,100,2),'dark')
 for i,x0 in enumerate([a+2,a+246]):
  sh(f'G{j}L{i}','Hava ayırıcı',box(x0,-124,-98,2,248,211,22,'|X').cut(cyl(x0-1,0,0,37,4)),'dark')
sh('B02','Kayar yatak',ring(831,0,0,49,35.18,18).fuse(box(831,-23,-188,18,46,147),box(822,-64,-200,36,128,12)).cut(cyl(881,0,-201,36,130,'Z')),'dark','C45','CNC / PTFE-bronz','Tabla')
