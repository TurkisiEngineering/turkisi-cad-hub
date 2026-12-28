from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
from math import cos,sin,pi
P=Path(__file__).parent
for f,n in [('R','arial'),('B','arialbd')]:pdfmetrics.registerFont(TTFont(f,'C:/Windows/Fonts/'+n+'.ttf'))
c=Canvas(str(P/'MIHENK_30_D_Tahrik.pdf'),pagesize=(420*mm,297*mm))
c.setTitle('MİHENK 30 | D16 ve D18 | Tahrik ve baskı kartuşu')
ink='#102D3B';teal='#007773';gray='#536C76';pale='#E6F1F3';white='#FFFFFF';orange='#AA4A19'
def ln(x,y,X,Y,w=.25,t=ink):
 c.setStrokeColor(C(t));c.setLineWidth(w);c.line(x,y,X,Y)
def tx(x,y,s,h=3.3,k=ink,b=0,align=0,rot=0):
 c.saveState();c.translate(x,y);c.rotate(rot);c.setFont('B' if b else 'R',h);c.setFillColor(C(k));[c.drawString,c.drawCentredString,c.drawRightString][align](0,0,s);c.restoreState()
def rect(x,y,w,h,f=white,l=.35):
 c.setStrokeColor(C(ink));c.setLineWidth(l);c.setFillColor(C(f));c.rect(x,y,w,h,fill=1,stroke=int(l>0))
def circ(x,y,r,f=white):
 c.setStrokeColor(C(ink));c.setLineWidth(.38);c.setFillColor(C(f));c.circle(x,y,r,fill=1)
def ax(x,y,X,Y):
 c.setDash([8,1.5,1.5,1.5]);ln(x,y,X,Y,.19,teal);c.setDash([])
def hat(x,y,w,h,f=pale,rev=0):
 rect(x,y,w,h,f)
 c.saveState();p=c.beginPath();p.rect(x,y,w,h);c.clipPath(p,stroke=0)
 for i in range(-int(h)-3,int(w)+3,4):
  ln(x+i,y+h*rev,x+i+h,y+h*(1-rev),.14,gray)
 c.restoreState()
def hdim(x,X,y,Y,label):
 for i in (x,X):ln(i,y,i,Y+(1.6 if y<Y else -1.6),.16,gray)
 ln(x,Y,X,Y,.18);tx((x+X)/2,Y+1.8,str(label),3.35,ink,1,1)
 for a,s in [(x,1),(X,-1)]:
  for dy in [-.6,.6]:ln(a,Y,a+2.3*s,Y+dy,.22)
def vd(x,a,b,s):
 ln(x,a,x,b,.21)
 for y,d in [(a,1),(b,-1)]:
  ln(x-2,y,x+2,y,.18)
  for ds in [-.5,.5]:ln(x,y,x+ds,y+2*d,.22)
 c.saveState();c.translate(x,(a+b)/2);c.rotate(90)
 w=pdfmetrics.stringWidth(s,'B',3.2)+1
 rect(-w/2,-2.2,w,4.5,white,0);tx(0,-1.1,s,3.2,ink,1,1);c.restoreState()
def page(i,title,info):
 c.scale(mm,mm);rect(8,8,404,281,white,.42)
 tx(15,277,'TÜRKİŞİ ENGINEERING     /     MİHENK 30',4.4,teal,1);tx(405,277,'D   /   0'+str(i)+'    •    '+title,5.3,ink,1,2)
 ln(8,272,412,272,.4,teal)
 tx(15,263,info,3.55,gray)
 rect(8,8,404,19,ink,0);tx(15,15,'TPV30    /    D0'+str(i)+'    •    REV C    /    A3    •    mm    /    20 °C',3.8,white,1)
 tx(224,15,'PROTOTİP ONAY BEKLİYOR',3.8,'#FFC47E',1,1)
 tx(404,15,'İmalat izni verilmedi     /     '+str(i)+'   /   2',3.8,white,1,2)
def note(x,y,title,*rows):
 tx(x,y,title,3.7,teal,1)
 for j,r in enumerate(rows):tx(x,y-6.2*(j+1),r,3.14)
def symmetric(X,Y,x,L,r,R,col,rev=0):
 for a in (Y-R,Y+r):hat(X+x,a,L,R-r,col,rev)
def shaft(X,Y):
 for x,L,r in [(-332,94,20),(-238,16,23),(-222,39,20),(-183,16,36),(-167,80,23),(-87,42,20)]:
  rect(X+x,Y-r,L,2*r,'#F6F9FA')
 rect(X-100,Y-12.025,55,24.05,white)
 rect(X-329,Y+15,50,5,white)
 ax(X-339,Y,X-39,Y)
page(1,'Baskı kartuşu ve yatak düzeni','A-A  /  Eksen boyunca kesit   •   1:1   /   D20 sol gövde  +  D21 sağ gövde  +  D16 mil   /   Yataklar ve keçeler dış zarflarıyla gösterildi.')
X=348;Y=155
for x,L,r,rev in [(-253,15,34,0),(-238,19,28,0),(-219,70,45,0),(-149,62,28,1),(-87,15,34,1)]:
 for a,h in [(Y-72,72-r),(Y+r,70-r)]:hat(X+x,a,L,h,pale,rev)
for x,L,r in [(-265,2,21),(-263,10,31),(-72,10,31),(-62,2,21)]:
 symmetric(X,Y,x,L,r,67,'#D2E1E5',1)
for x,L,r,col in [(-219,36,45,'#FFD6A3'),(-253,15,34,'#A3DDD5'),(-87,15,34,'#A3DDD5'),(-263,8,31,'#B3C1CC'),(-70,8,31,'#B3C1CC')]:
 symmetric(X,Y,x,L,20,r,col)
shaft(X,Y)
for x,s in [(-245.5,'D170'),(-201,'D18'),(-79.5,'D171')]:tx(X+x,Y+25,s,3.4,ink,1,1)
tx(147,120,'51408',4,orange,1,1)
for x,z in [(95,199),(199,185),(276,185)]:pass
for a,b,s in [(83,95,12),(95,199,104),(199,276,77),(276,288,12)]:hdim(a,b,225,235,s)
hdim(83,288,225,247,205)
hdim(129,165,110,72,'36');hdim(129,199,84,61,'70')
vd(178,110,200,'Ø90');vd(244,127,183,'Ø56')
for i,y in enumerate([169,156,143]):
 ln(179-i*14,y,144-i*14,y,.64,orange);ln(144-i*14,y,149-i*14,y+2,.64,orange);ln(144-i*14,y,149-i*14,y-2,.64,orange)
tx(26,205,'D16',4,teal,1);ln(34,202,49,176)
tx(25,96,'D220',3.6,teal,1);ln(38,97,84,117)
tx(24,70,'İtme yönü    −X',4,orange,1)
tx(355,241,'B-B   /   Alın   •   1:2',3.8,teal,1,1)
c.roundRect(322.5,141,65,71,4.5)
for r,col in [(22.5,'#FFD6A3'),(14,white),(10,pale)]:circ(355,177,r,col)
for dx in [-25.5,25.5]:
 for dy in [-24.5,24.5]:circ(355+dx,177+dy,2.75)
ax(316,177,393,177);ax(355,137,355,215)
hdim(322.5,387.5,212,224,'130');hdim(329.5,380.5,152.5,128,'102')
vd(399,152.5,201.5,'98')
tx(319,117,'4 × Ø11    /    Y ±51    Z ±49',3.4)
note(311,103,'Kartuş    /    C45+N','Z alt −72, üst +70, köşe R8.','Bağlı delik ortak eksen hedefi Ø0,015.','D220/221 kapaklar 130 × 134 × 12.','İçten Ø62 H8 × 10, dış geçiş Ø42.','Keçeler 40 × 62 × 8.')
note(16,51,'D18    /    SKF 51408','Ø40 × Ø90 × 36. Sabit pul sol dayamaya, döner pul Ø72 omuza basar.','Sabit pulun yuva toleransı ve ön yükü için üretici onayı gerekir.')
note(190,51,'D170 ve D171    /    6008','İki uçtan Ø68 H7 × 15. Radyal yatak merkezleri arası 166.','Dış bilezik sıkışması, ters itme tutucusu ve sıcak eksenel boşluk doğrulanacak.')
c.showPage()

page(2,'D16 baskı mili ve ROTEX SH 48','Mil, eksenel kısmi kesit   •   1:1   /   42CrMo4+QT   /   Referans A, iki Ø40 radyal oturma yüzeyinin ortak ekseni.')
X=386;Y=189;shaft(X,Y)
for x,X2,L in [(54,148,94),(148,164,16),(164,203,39),(203,219,16),(219,299,80),(299,341,42)]:hdim(x,X2,211,235,L)
hdim(54,341,211,248,287)
for x,r in [(132,20),(156,23),(187,20),(211,36),(248,23),(312,20)]:vd(x,Y-r,Y+r,'Ø'+str(r*2))
hdim(286,341,177,142,'55 ±0,02');hdim(57,107,204,220,'50')
tx(57,157,'Kama yuvası 12 × 5    /    Uçtan 3',3.25)
tx(376,228,'Sağ uç   /   1:1',3.5,teal,1,1)
circ(376,189,20,pale)
r=12.025/cos(pi/6)
p=c.beginPath()
for i in range(6):(p.lineTo if i else p.moveTo)(376+r*cos(i*pi/3),189+r*sin(i*pi/3))
p.close();c.setFillColor(C(white));c.drawPath(p,stroke=1,fill=1)
vd(376,176.975,201.025,'24,05');tx(376,159,'AF 24,05 +0,02 / 0',3.25,ink,1,1)
ln(15,129,405,129,.28,teal)
tx(17,119,'KTR ROTEX SH 48   /   Montaj kesiti   •   1:2',3.7,teal,1)
for x,r in [(28,8.75),(70,10)]:
 symmetric(0,72,x,28,r,26,pale)
rect(21,63.25,35,17.5);rect(70,62,36,20)
symmetric(0,72,57.75,10.5,12.75,26.25,'#FFD6A3')
ax(15,72,110,72)
for x,z,d in [(28,56,56),(56,70,28),(70,98,56)]:hdim(x,z,98,104,d)
hdim(28,98,46,34,140)
vd(37,63.25,80.75,'Ø35');vd(87,62,82,'Ø40')
note(122,116,'D10 / D11     Redüktör çıkışı','Ø35 h6 × 70. Kama 10 × 8 × 56.','Mil yuvası 5, göbek 3,3.','Göbek kavraması en fazla 49.','Etkin temas boyunu ölç.')
note(122,78,'D12 / D13 / D14 / D15','D16 tarafı kama 12 × 8 × 50.','Göbek Ø104, ara yıldız Ø105 × 21.','98 Shore A. Çeneler kesitte gösterilmedi.','Açısal ve radyal hizayı KTR ile doğrula.')
note(257,116,'A    /    İşleme ve mastarlama','Ø40 keçe izi h11. Helisel işleme izi bırakma.','Rulman geçmesi j6 veya k5 için yükü doğrula.','Omuz R0,6. Alın dikliği hedefi A eksenine göre 0,01.','AF yuva dalma erozyonla işlenir. Taban düz olmalı.')
note(257,78,'B    /    Eksenel temas kontrolü','Erkek mastar AF 24,00 0 / −0,02. Dip temasını boyayla denetle.','Vida omzu ve dip aynı anda dayanabilir. Üretim öncesi dip referansı','için ikinci omuz toleransını ve boşluğunu yeniden boyutlandır.','Ölçü föyü D16–D221, kaynak geometri drive.py.')
c.showPage();c.save()

