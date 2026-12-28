page(2,'S01B','Helis ve kanal formu','5:1')
sect(16,259,'01    Boyuna kesit   /   Kanat aralığı ve kanal kökleri')
tx(404,259,'Kanat genişliği vida eksenine paralel ölçülür',3.45,G,True,'r')
def profile(u,v,dep,title):
 tx(u,v+30,title,3.5,T,True)
 # Each corner arcs from a vertical wall to a flat floor.
 r=6.25;y=v-5*dep
 a=u+15;b=u+150
 pts=[(u,v),(a,v),(a,y+r)]
 for i in range(26):
  t=pi+pi*i/50
  pts.append((a+r+r*cos(t),y+r+r*sin(t)))
 for i in range(26):
  t=-pi/2+pi*i/50
  pts.append((b-r+r*cos(t),y+r+r*sin(t)))
 pts.extend([(b,v),(u+165,v),(u+165,v-34),(u,v-34)])
 path(pts,.34,K,S,True)
 dim(u,u+15,v+10,v,'3 ±0,03')
 dim(u+15,u+150,v+10,v,'27')
 dim(u+7.5,u+157.5,v+20,v+14,'30 ±0,03')
 vd(y,v,u+176,u+150,f'{dep:.2f}'.replace('.',','),-9 if dep<2 else 0)
 leader(a+1.83,y+1.83,a+14,y+13 if dep>2 else y+6,'R1,25 ±0,10')
 tx(u+83,v-30,'2 × R1,25   /   Kökün iki yanında teğet geçiş',3.1,K,False,'c')
profile(20,217,4.5,'BESLEME   •   Ø20,92 ±0,03')
profile(222,217,1.7,'ÖLÇÜM   •   Ø26,52 ±0,02')
line(8,174,412,174,.23);line(157,174,157,35,.23)
sect(16,163,'02    Açınım   /   Nominal Ø30   /   1:1')
u=33;v=82;l=pi*30
for i in range(2):
 a=v+i*30
 path([(u,a),(u+l,a+30),(u+l,a+33),(u,a+3)],.35,K,S,True)
 line(u,a,u+l,a,.16,G,[4,1])
line(u,v-5,u,v+68,.22,G);line(u+l,v-5,u+l,v+68,.22,G)
dim(u,u+l,v-9,v,'πD = 94,248')
vd(v+30,v+60,140,u+l,'P = 30')
for i in range(1,20):
 t=atan(30/l);a=t*(i-1)/19;b=t*i/19
 line(u+30*cos(a),v+30*sin(a),u+30*cos(b),v+30*sin(b),.2,T)
tx(u+37,v+4,'17,657°',3.3,T,True)
tx(16,56,'Hatve açısı  atan[P / (πD)]   •   Tepe Ø29,920 için 17,70°',3.35)
tx(16,47,'Helis bağıntısı   X = 30 θ / 360°   •   +Y başlangıç, +Z yönü',3.35)
sect(165,163,'03    İşleme tablosu   /   Boyuna X referansı')
def table(x,y,cols,rows,h=9):
 for i,row in enumerate(rows):
  t=x
  for j,(s,w) in enumerate(zip(row,cols)):
   box(t,y-h*(i+1),w,h,T if not i else S if i%2 else W,H,.12)
   tx(t+2.5,y-h*i-h/2-1.2,s,3.2,W if not i else K,not i or j==0)
   t+=w
table(165,155,[42,35,35,59,67],[['Bölge','X [mm]','Tur','Kök çapı [mm]','Kanal derinliği [mm]'],['Besleme','0 - 180','6','20,92','4,50'],['Geçiş','180 - 420','8','20,92 → 26,52','4,50 → 1,70'],['Ölçüm','420 - 840','14','26,52','1,70']])
note(165,109,'Geometrik tanım',[
 'Geçişte teorik kök çapı  d(X) = 20,92 + 5,60 × (X − 180) / 240. Derinlik oranı 4,50 / 1,70 = 2,647.',
 'Tepe Ø29,920 ±0,005. Tepe genişliği eksende 3 ±0,03. Toplam hatve sapması 840 boyunca en çok ±0,10.',
 'Bir tam turdaki hatve ±0,03. Geçiş başı ve sonunda takım yolu sürekliliğini kontrol et.',
 'Teorik kanal boyutu tepeye göredir. Kovan radyal boşluğu ayrıca eklenir.',
 'Alt kesime izin verme. Kök radyüsü ve geçiş profilini optik kesit veya koordinat ölçümüyle kontrol et.'])
note(165,67,'Birlikte doğrulanacak sınırlar',[
 'Kovan Ø30,000 - 30,010 ile soğuk radyal boşluk 0,0375 - 0,0475. Merkez ve form hataları bu değere dahil değildir.',
 'Döner yük, yanal sehim, ısı farkı ve kovan eksenini sıcak denemede birlikte denetle.',
 'Sıcak mukavemet, yorulma, kararlı film desteği ve basınçlı sızdırmazlık kanıtlanmadan üretime geçme.'])
c.showPage()
page(3,'B01','Monoblok kovan','1:2,5')
sect(16,260,'01    Boyuna kesit   /   +Z üst yüzey')
tx(404,260,'X = 0 referansı arka alından 40 mm ileride',3.5,G,True,'r')
x=lambda t:31+(t+40)*.4
z=217
for sy in (1,-1):
 hatch(x(-40),z+(6 if sy==1 else -14),356,8)
 hatch(x(850),z+(6 if sy==1 else -26),8,20)
 y=z+sy*12.8
 box(x(-26),min(y,z+sy*14)-.04,4,1.3,W,W,.12)
 path([(x(-26),z+sy*14),(x(-26),y),(x(-16),y),(x(-16),z+sy*14)],.3)
for u in (162,412,662):
 p=x(u)
 box(p-1.76,z+10,3.52,4.2,W,W,.12)
 path([(p-1.76,z+14),(p-1.76,z+10),(p-1,z+10),(p-1,z+8.4),(p+1,z+8.4),(p+1,z+10),(p+1.76,z+10),(p+1.76,z+14)],.25)
 ax(p,z+6,p,z+19)
box(x(6),z+5.8,19.2,8.5,W,W,.18)
for u in (6,54):line(x(u),z+6,x(u),z+14,.3)
ax(23,z,402,z)
line(x(-40),z-6,x(-40),z+6,.15,G,[1,1]);line(x(870),z-6,x(870),z+6,.15,G,[1,1])
vd(z-14,z+14,23,x(-40),'Ø70 h7')
vd(z-6,z+6,183,211,'',0)
leader(182,z+6,170,239,'Ø30,000  +0,010 / 0',-1)
vd(z-26,z+26,405,x(870),'Ø130')
for a,b,t in [(-40,0,'40'),(0,162,'162'),(162,412,'250'),(412,662,'250'),(662,850,'188'),(850,870,'20')]:
 dim(x(a),x(b),249,z+15 if b<850 else z+26,t)
dim(x(-40),x(850),193,z-14,'890 ±0,10')
dim(x(-40),x(870),184,191,'910 ±0,10')
for p,t in [(162,'C'),(412,'C'),(662,'C')]:tx(x(p)+3,238,t,3.25,T,True,'c')
line(8,175,412,175,.25)
for xx in [144,274]:line(xx,175,xx,69,.24)
sect(16,165,'02    Boğaz üst görünüşü   /   1:1')
u=23;v=119
for a,b,r in [(0,14,35),(14,24,32),(24,100,35)]:
 box(u+a,v-r,b-a,2*r,d=.32)
box(u+46,v-11,48,22,S,K,.33,5)
ax(u-6,v,u+108,v)
dim(u+46,u+94,144,v+10,'48 ±0,10')
dim(u,u+46,158,v+35,'46')
dim(u,u+14,78,v-35,'14')
dim(u+14,u+24,78,v-32,'10')
vd(v-11,v+11,132,u+94,'22 ±0,10')
leader(u+47.47,v-9.54,u+60,94,'4 × R5')
tx(55,75,'Kanal Ø64 h8   /   X = -26…-16',3.25,T,True)
sect(151,165,'03    C-C   /   3 istasyon   /   1:1')
u=202;v=121
circle(u,v,35,.35,K,f=S);circle(u,v,15,.35,K,f=W)
for alpha in [0,-90]:
 c.saveState();c.translate(u,v);c.rotate(alpha)
 box(-4.4,25,8.8,11,W,W,.18)
 path([(-4.4,34.72),(-4.4,25),(-2.5,25),(-2.5,21),(2.5,21),(2.5,25),(4.4,25),(4.4,34.72)],.32,K,W)
 c.restoreState()
ax(u-42,v,u+43,v);ax(u,v-40,u,v+40)
leader(u+4.4,v+31,u+30,v+34,'Ø8,8 × 10')
leader(u+2.5,v+21,u+30,v+21,'Ø5 × 14')
tx(151,76,'6 yuva   •   +Y ve +Z yönlerinde   •   Et kalınlığı 6',3.2)
tx(242,124,'+Y probu',2.9,T)
tx(242,114,'90° aralıklı',2.9,T)
sect(281,165,'04    Flanş ön yüzü   /   1:2')
u=329;v=121
circle(u,v,32.5);circle(u,v,7.5);circle(u,v,25,.16,G,[4,1,1,1]);circle(u,v,17.5,.16,G,[2,1])
ax(u-39,v,u+38,v);ax(u,v-38,u,v+38)
for a in [45,135,225,315]:
 x1=u+25*cos(a*pi/180);y1=v+25*sin(a*pi/180)
 circle(x1,y1,2.55);circle(x1,y1,3,.14)
 ax(x1-4,y1,x1+4,y1);ax(x1,y1-4,x1,y1+4)
leader(u+19.5,v+19.5,360,151,'4 × M12-6H')
leader(u+25,v,361,132,'PCD Ø100')
tx(367,112,'İlk açı 45°',3.15,T,True);tx(367,106,'Adım 90°',3.15,T,True)
tx(281,76,'Ø10,2 pilot derinlik 19   •   Etkin kavrama 16',3.2)
line(8,69,412,69,.23)
note(16,61,'İşleme',[
 'Islah, derin delme, gerilim giderme ve kaba honlama.',
 'Portları aç. Nitrürle ve honla. İç yüzey hedefi Ra 0,4.',
 'Sensör adaptörü için dişi üretici mastarıyla kesinleştir.'])
note(151,61,'Geometri',[
 'Eksen referansı deliktir. Doğrusallık hedefi Ø0,015 / 910.',
 'Flanş yüzünün eksene diklik hedefi 0,02. Yüzey Ra 0,8.',
 'Vida ile eşleştir. Ölçüm haritasını seri numarasıyla sakla.'])
note(281,61,'Kör delik doğrulaması',[
 'M12 arka et yalnız 1 mm. Düz dipli delik ve diş frezesi öngör.',
 'Diş kaçışı, ısıl gerilme, ön yük ve sıyırmayı denetle.',
 'Doğrulama öncesi sıcak basınçlı işletime izin verme.'])
c.showPage();c.save()
