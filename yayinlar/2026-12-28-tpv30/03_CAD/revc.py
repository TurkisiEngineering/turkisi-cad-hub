from lib import *
# C revision interface envelopes. Cone outlet at z=250. x=30. Height 937, width 544.
def dry(n,label,s,c='silver',m='1.4301',buy=False):
 add('Y'+str(n),label,s,'Dryer',c,m,'Tedarikçi zarfı' if buy else 'Kaynak / işleme','Kurutma ve besleme',buy)
for i,y in enumerate((-211,171)):
 dry(1+i,'Hazne yük kolonu',box(10,y,-200,40,40,424,4).cut(box(13,y+3,-201,34,34,426,2)),'dark','S355')
 dry(3+i,'Kolon ayağı',box(0,y-7,-200,60,54,9,4).cut(box(10,y,-201,40,40,12,4)),'dark','S355')
dry(5,'Boğaz adaptör köprüsü',box(-38,-216,224,136,432,26,9).cut(cyl(30,0,223,32,28,'Z')),'steel','1.4301')
def cone(r,R,h,z):return cq.Solid.makeCone(r,R,h,(30,0,z))
dry(6,'LUXOR CA S 60 • bağlantı',ring(30,0,250,61,32,54,'Z'),'dark','motan LCA S 60',True)
dry(7,'Yalıtımlı koni',cone(61,207.5,265,304).cut(cone(32,176,265,304)),'steel')
dry(8,'60 L kurutma silosu',ring(30,0,569,207.5,176,552,'Z'),'white')
dry(9,'Alt gergi',ring(30,0,569,208,207.5,26,'Z'),'teal')
dry(10,'Üst gergi',ring(30,0,1095,208,207.5,26,'Z'),'dark')
dry(11,'Yalıtımlı kapak',cyl(30,0,1121,207.5,22,'Z').cut(cyl(30,0,1120,46,25,'Z')),'dark')
dry(12,'Vakumlu dolum adaptörü',ring(30,0,1143,54,46,44,'Z'),'steel')
dry(13,'Proses havası şartlandırma',box(-306.5,-71,542,128,142,420,12,'|Y'),'dark','LCA S')
dry(14,'Kurutma kontrolü',box(-296,-81,805,108,10,91,7,'|Y'),'teal')
dry(15,'Kurutma ekranı',box(-286,-83,827,88,2,52,4,'|Y'),'black')
dry(16,'Kuru hava girişi',ring(-285,0,492,14,8,50,'Z'),'brass')
dry(17,'Kurutucu mesnedi',box(-260,-50,648,100,100,78,5).cut(cyl(30,0,641,207.5,100,'Z')).cut(box(-310,-80,600,131.5,160,175)),'steel')
dry(18,'Gözetleme şeridi',box(9,-212,694,42,11,240,9,'|Y').cut(cyl(30,0,600,207.5,500,'Z')),'glass')
def fan(n,label,s,c='dark',mat='DC01',buy=False):
 add('V'+str(n),label,s,'Air',c,mat,'Tedarikçi zarfı' if buy else 'Sac / lazer','Ortak fan',buy)
p=box(126,-64,-200,660,128,60,3,'|X').cut(box(128,-62,-198,656,124,56,1,'|X'))
for x in [205,455,705]:p=p.cut(cyl(x,0,-144,39,6,'Z'))
fan(1,'Ortak plenum',p.cut(box(535,60,-192,104,10,44)),'steel')
# elbow outside the shrouds with turning leg, air supplied through a vertical riser
elbow=box(533,64,-194,108,125,48).fuse(box(533,130,-146,108,59,41))
elbow=elbow.cut(box(535,63,-192,104,124,44).fuse(box(535,132,-151,104,55,47)))
fan(2,'EC çıkış dirseği',elbow,'steel')
# fan envelope y=130..280, offset outlet; cable trunk below z=-132
case=box(533,130,-105,240,150,246,2,'|Y')
case=case.cut(cyl(653,146,18,108,121,'Y'),cyl(653,264,18,78,19,'Y'),box(535,132,-106,104,55,41),box(535,132,-101,104,111,36))
fan(3,'EC santrifüj • tek gövde',case,'dark','R3G190-RG07-01 özel gövde',True)
fan(4,'Çark ve göbek',cyl(653,148,18,95,7,'Y').fuse(cyl(653,155,18,38,95,'Y'),*[box(690,155,15,54,88,6).rotate((653,0,18),(653,1,18),i*360/7) for i in range(7)]),'steel','PA')
fan(5,'Emiş ızgarası',ring(653,280,18,88,77,5,'Y').fuse(*[box(572,280,z,162,4,3).intersect(cyl(653,280,18,84,5,'Y')) for z in range(-54,94,9)]),'silver')
for i,x in enumerate([662,747]):
 fan(6+i,'Fan ayağı',box(x,253,-200,16,27,95,3),'steel')
