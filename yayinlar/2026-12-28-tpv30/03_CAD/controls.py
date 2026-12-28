"""MİHENK 30 | MTP700 pendant and service bay. Dimensions in mm."""
from lib import *
def k(id,n,s,c='dark',mount='K01',buy=False,mat='Al 5754',method='Lazer / büküm / boya'):
 return add('K'+str(id),n,s,'Control',c,mat,method,mount,buy)
def sub(id,n,s,c,mount):
 return k(id,n,s,c,mount,False,'Set bileşeni','Takım içinde')
def panel(x,y,z,w,t,h,r=0): return box(x-w/2,y,z-h/2,w,t,h,r,'|Y')
def circle(x,y,z,r,l): return cyl(x,y,z,r,l,'Y')
X=-365
back=panel(X,-282,290,244,66,260,18).cut(panel(X,-283,290,238,64,254,15))
back=back.cut(cyl(X,-250,158,18,6,'Z'))
k('01','Operatör kutusu · arka kabuk',back,'white','K04',False,'AlSi10Mg','Döküm / CNC / boya')
front=panel(X,-285,290,244,3,260,18).cut(panel(X,-286,326,197,5,141),*[circle(x,-286,203,11.25,5) for x in (-445,-388,-289)])
k('02','Operatör kutusu · kesimli yüz',front,'dark')
foot=box(-411,-282,-200,92,64,10,9).cut(cyl(X,-250,-201,18,12,'Z'),*[cyl(x,y,-201,4.5,12,'Z') for x in (-400,-330) for y in (-271,-229)])
k('03','Kumanda ayağı',foot,'dark','Tabla 4×M8',False,'AISI 304','CNC')
k('04','Kablo taşıyan kolon',ring(X,-250,-190,24,21,350,'Z'),'silver','K03',False,'AISI 304','Boru / kaynak')
k('05','Kolon bileziği',ring(X,-250,145,30,24,15,'Z'),'teal','K04',False,'Al 6082','Torna / eloksal')
for i,x in enumerate((-507,-223)):
 y=-297
 hand=cyl(x,y,205,9,162,'Z')
 for z in (212,360):
  hand=hand.fuse(box(x-6,y,z-6,12,52,12))
  hand=hand.fuse(box(x-6 if i==0 else -243,-257,z-6,26,12,12)).clean()
 k('06'+str(i),'Kavrama kolu',hand,'dark','K01',False,'Al 6061','Torna / kaynak / boya')
# One procured HMI. Face layer and graphics are separated for rendering.
hmi=panel(X,-293.4,326,214,8.4,158,6).fuse(panel(X,-285,326,196,36,140,2))
k('07','Siemens MTP700 Unified Basic',hmi,'black','K02 · 197×141',True,'6AV2123-3GB32-0AW0','Katalog zarfı')
sub('07A','HMI ön camı',panel(X,-293.75,326,164,0.35,99,2),'#193846','K07')
sub('07B','HMI · üç zon göstergesi',compound([panel(-417+i*52,-294,307,46,.25,9,1) for i in range(3)]+[panel(-419,-294,363,40,.25,4,1)]),'teal','K07')
sub('07C','HMI · reçete durumu',compound([panel(-417+i*52,-294,325,32,.25,4,1) for i in range(3)]+[panel(-316,-294,363,52,.25,4,1)]),'white','K07')
for id,x,n,c in [('08',-445,'Reset','blue'),('09',-388,'Duruş','black'),('10',-289,'Acil durdurma','red')]:
 est=id=='10'
 body=circle(x,-291,203,14,4).fuse(circle(x,-287,203,11,7),box(x-13,-280,188,26,35,30))
 k(id,n+' · Ø22',body,'steel','K02',True,'Kumanda elemanı','Katalog zarfı')
 sub(id+'A',n+' · halka',ring(x,-287,203,30 if est else 16,11,2,'Y'),'yellow' if est else 'silver','K'+id)
 head=circle(x,-299,203,11,8)
 if est: head=head.fuse(cq.Solid.makeCone(19,14,5,(x,-303,203),(0,1,0)),circle(x,-310,203,19,7))
 sub(id+'B',n+' · başlık',head,c,'K'+id)
k('11','Pano montaj plakası',box(-900,126,-795,790,4,495,6,'|Y'),'steel','Şasi',False, 'DX51D+Z','Lazer')
def cabinet(id,n,x,z,w,h,d,c='white',mount='K11',material='Elektrik bileşeni'):
 return k(id,n,box(x,126-d-(0 if mount=='K11' else 8),z,w,d,h,1.3,'|Y'),c,mount,True,material,'Satın alma zarfı')
cabinet('12','SINAMICS G120C PN',-854,-647,73,196,216,'dark','K11','6SL3210-1KE18-8AF1')
sub('12A','Sürücü kumanda arabirimi',panel(-817.5,-93,-520,54,3,74,3),'black','K12')
sub('12B','Sürücü durum göstergesi',panel(-817.5,-94,-501,42,1,5,1),'teal','K12')
for j,z in enumerate((-390,-548,-701)):
 rail=box(-713,118,z-17.5,550,8,35).cut(box(-714,117,z-13,552,7,26))
 k('2'+str(j),'TS35 DIN ray',rail,'silver','K11',True,'Galvaniz çelik','Kesim')
for i,(x,z,w,h) in enumerate([(-758,-774,30,450),(-157,-774,30,450),*[(-726,z,565,29) for z in (-478,-636,-778)]]):
 cabinet('3'+str(i),'Kablo kanalı',x,z,w,h,61,'silver','K11','Halojensiz polimer')
cabinet('40','S7-1200 CPU 1214C',-705,-440,110,100,75,'dark','K20','6ES7214-1AG40-0XB0')
for i in range(4): cabinet('41'+str(i),'Sinyal modülü',-592+47*i,-440,45,100,75,'dark','K20')
cabinet('42','24 VDC güç kaynağı',-391,-445,76,110,109,'white','K20')
cabinet('43','Güvenlik denetleyicisi',-300,-440,92,100,115,'yellow','K20')
for i in range(7): cabinet('5'+str(i),'SSR ve soğutucu',-705+51*i,-601,48,106,116,'black','K21')
for i in range(3): cabinet('6'+str(i),'Kontaktör',-333+52*i,-593,47,90,92,'white','K21')
for i in range(3): cabinet('7'+str(i),'Otomatik kesici grubu',-705+58*i,-746,54,90,76,'white','K22')
for i in range(4): cabinet('8'+str(i),'Klemens bloğu',-514+82*i,-732,80,62,57,'teal' if i==3 else 'steel','K22')
if __name__=='__main__':
 for i,t in enumerate(items):
  s=t['shape']
  assert s.isValid() and s.Volume()>0,t['id']
  a=s.BoundingBox()
  for prev in items[:i]:
   b=prev['shape'].BoundingBox()
   if all(min(getattr(a,u+'max'),getattr(b,u+'max'))-max(getattr(a,u+'min'),getattr(b,u+'min'))>1e-4 for u in 'xyz'):
    v=s.intersect(prev['shape']).Volume()
    if v>.001:print('interference',t['id'],prev['id'],v)
 print(len(items),'parts checked')
