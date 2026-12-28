from lib import *
def frame(k,label,s,c='dark',mat='S355',how='Kesim / kaynak',where='Şasi',buy=False,g='Frame'):
 add('M'+str(k),label,s,g,c,mat,how,where,buy)
deck=box(-1060,-310,-220,1990,620,20,28)
holes=[(x,y,11) for x in [-216,-103] for y in [-50,50]]+[(x,y,5.1) for x in [-19,58] for y in [-80,80]]+[(916,y,2.5) for y in [-96.5,96.5]]+[(x,y,3.4) for x in [-400,-330] for y in [-271,-229]]+[(-365,-250,18)]
for x in [205,455,705]:holes.append((x,110,15))
deck=deck.cut(*[cyl(x,y,-221,r,22,'Z') for x,y,r in holes])
frame('01','Taşıyıcı tabla',deck,'dark','S355','Gerilim giderme / yüzey freze')
frame('02','Alt tava',box(-1040,-285,-906,1950,570,16,28))
# RHS 60×60×4, closed corners
for i,x in enumerate([-996,-65,866]):
 for j,y in enumerate([-244,244]):
  tube=box(x-30,y-30,-890,60,60,670,5).cut(box(x-26,y-26,-891,52,52,672,3))
  frame(f'3{i}{j}','Dikme 60×60×4',tube)
  foot=cyl(x,y,-1000,43,16,'Z').fuse(cq.Solid.makeCone(43,24,13,(x,y,-984),(0,0,1)),cyl(x,y,-971,10,65,'Z'),cyl(x,y,-925,16,19,'Z'))
  frame(f'4{i}{j}','M20 titreşim takozu',foot,'rubber','NBR / çelik','Satın alma','Tava',True)
for i,(u,v) in enumerate([(-966,-95),(-35,836)]):
 for j,y in enumerate([-244,244]):
  for k,z in enumerate([-890,-280]):
   tube=box(u,y-30,z,v-u,60,60,5,'|X').cut(box(u-1,y-26,z+4,v-u+2,52,52,3,'|X'))
   frame(f'5{i}{j}{k}','Boyuna travers',tube)
for i,x in enumerate([-996,-65,866]):
 frame('6'+str(i),'Üst kayıt',box(x-30,-214,-280,60,428,60,4,'|Y').cut(box(x-26,-215,-276,52,430,52)))
for i,x in enumerate([-875,-155]):
 frame('7'+str(i),'Pano askı rayı',box(x,130,-890,36,24,670,3))
def skin(k,n,s,c='white',m='DC01',how='Lazer / büküm / toz boya'):
 frame('P'+k,n,s,c,m,how,'Gövde',False,'Enclosure')
# plinth and joint shadows
skin('01','Alt etek',box(-1044,-290,-904,1958,580,72,26).cut(box(-1041,-287,-905,1952,574,74,23)),'dark')
skin('02','Kapı çerçevesi',box(-1044,-290,-832,1958,580,612,26).cut(box(-1041,-287,-833,1952,574,614,23)),'dark')
# open service and control door cutouts
items[-1]['shape']=items[-1]['shape'].cut(box(-976,-292,-804,875,8,538,12,'|Y'),box(-19,-292,-804,875,8,538,12,'|Y'))
skin('03','Anodize omuz şeridi',box(-1045,-292,-239,1960,584,12,26).cut(box(-1044,-290,-240,1958,580,14,26)),'teal','Al 6063','Eloksal')
for j,x in enumerate([-1024,-61]):
 door=box(x,-296,-821,955,6,562,16,'|Y')
 if j==1:door=door.cut(*[box(x+677,-297,-750+i*17,218,9,7,3,'|Y') for i in range(9)])
 skin(f'1{j}','Pano servis kapağı' if not j else 'Bakım kapağı',door)
 skin(f'2{j}','Sıkıştırma kilidi',box(x+878,-307,-524,26,11,98,7,'|Y'),'dark')
 skin(f'3{j}','Kilit dili',box(x+885,-309,-511,12,2,65,5,'|Y'),'steel')
 for k,z in enumerate([-767,-370]):
  skin(f'4{j}{k}','Gizli menteşe',box(x+8,-301,z,16,5,62,3,'|Y'),'steel')
for j,x in enumerate([-1048,914]):
 skin(f'5{j}','Yan servis paneli',box(x,-251,-819,4,502,558,18,'|X'))
for j,x in enumerate([-1021,-61]):
 skin(f'6{j}','Arka panel',box(x,290,-820,951,4,566,14,'|Y'),'white')
# drive hood, rounded upper corners with vented inlet and coaxial rear opening
cap=box(-1040,-205,-200,995,410,410,42,'|X').cut(box(-1037,-202,-201,989,404,408,39,'|X'))
cap=cap.cut(cyl(-50,0,0,35,7),*[box(-1041,-112,-107+i*14,6,224,7,3,'|X') for i in range(16)])
cap=cap.cut(*[box(-977+i*16,-206,-102,7,6,188,3,'|Y') for i in range(11)])
skin('70','Tahrik muhafazası',cap,'dark')
skin('71','Tahrik alın paneli',box(-775,-209,-139,694,4,290,26,'|Y'),'white')
skin('72','Kimlik şeridi',box(-755,-211,-117,647,2,14,5,'|Y'),'teal')
for i,x in enumerate([-750,-104]):
 for j,z in enumerate([-80,125]):
  skin(f'8{i}{j}','Çeyrek tur kilit',cyl(x,-212,z,5.5,3,'Y'),'steel')
# disconnect and E-stop at the die side
skin('90','Ana ayırıcı kaide',box(-244,-305,-399,87,9,87,6,'|Y'),'yellow')
skin('91','Kilitlenebilir ayırıcı',cyl(-200.5,-325,-355.5,27,20,'Y').fuse(box(-210,-340,-389,19,15,67,5,'|Y')),'red')
skin('92','Kalıp tarafı acil duruş',cyl(781,-304,-362,38,8,'Y'),'yellow')
skin('93','Mantar buton',cyl(781,-326,-362,12,22,'Y').fuse(cyl(781,-340,-362,23,14,'Y')),'red')
skin('94','Kablo kanalı',box(82,197,-200,746,54,68,6,'|X').cut(box(81,200,-197,748,48,62,3,'|X')),'dark')
