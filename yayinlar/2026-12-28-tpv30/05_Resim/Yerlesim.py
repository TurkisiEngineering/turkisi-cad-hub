from pathlib import Path
import json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A3, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
P=Path(__file__).resolve().parent
R={r['id']:r['bbox'] for r in json.loads((P.parent/'03_CAD/manifest.json').read_text(encoding='utf8'))}
assert len(R)==324
for name,f in (('a','arial'),('b','arialbd')):pdfmetrics.registerFont(TTFont(name,'C:/Windows/Fonts/'+f+'.ttf'))
W,H=landscape(A3)
d=Canvas(str(P/'MIHENK_30_GA.pdf'),pagesize=(W,H))
d.setTitle('MİHENK 30   /   Genel yerleşim ve M01 tabla   /   Rev C')
ink='#15303E';g='#007E78'; lt='#DDEDEC'; gray='#657F8B'; white='#FFFFFF'; thin='#A3BBC0'; w='#A34A16'
def text(x,y,s,size=11,c=ink,b=0,a=0):
 d.setFont('b' if b else 'a',size);d.setFillColor(HexColor(c));[d.drawString,d.drawCentredString,d.drawRightString][a](x,y,s)
def line(x,y,X,Y,c=ink,l=.65):
 d.setStrokeColor(HexColor(c));d.setLineWidth(l);d.line(x,y,X,Y)
def box(x,y,dx,dy,fill=white,r=0,color=ink):
 d.setFillColor(HexColor(fill));d.setStrokeColor(HexColor(color));d.setLineWidth(.8);d.roundRect(x,y,dx,dy,r,fill=1)
def dim(x,y,len_,s,v=False,col=g):
 d.saveState();d.translate(x,y)
 if v:d.rotate(90)
 line(0,0,len_,0,col)
 for px in (0,len_):line(px-3,-4,px+3,4,col,1.2)
 text(len_/2,4,s,10,col,1,1);d.restoreState()
def border(i,label):
 text(30,801,'TÜRKİŞİ    /    ENGINEERING',15,g,1);text(310,801,label,16,ink,1)
 text(W-30,801,'MİHENK 30     /     GA–0'+str(i),15,ink,1,2)
 line(30,787,W-30,787,ink,1.2);line(30,62,W-30,62,ink,1.2)
 text(30,35,'REV C   •   ÖN TASARIM    /    İmalat ve saha kurulumu için onay bekliyor.',11,w,1)
 text(W-30,35,'A3      /      mm      /      Ölçüleri çizimden almayın.      /      0'+str(i)+'  —  02',11,gray,1,2)
border(1,'Genel yerleşim ve servis alanı')
k=72/25.4/10;X=lambda x:389+x*k; Z=lambda z:405+z*k
def rect(x,z,dx,dz,fill=white,r=0):box(X(x),Z(z),dx*k,dz*k,fill,r)
def part(n,fill=white,r=0):
 a,b,c,x,y,z=R[n];rect(a,c,x-a,z-c,fill,r)
for x in (-996,-65,866):
 rect(x-10,-979,20,73,lt);rect(x-43,-1000,86,21,ink,1)
part('M02',ink);rect(-1044,-890,1958,651,lt,3)
for n in ['MP10','MP11']:part(n,white,4)
for n in ['MP20','MP21','MP90','MP92']:part(n,lt,2)
part('M01',ink);part('MP70',lt,5);part('MP71',white,3)
for j in range(11):rect(-977+16*j,-102,7,188,gray,.7)
rect(-39,-200,116,262);rect(79,-35,771,70,lt)
for j in range(1,4):
 part('G'+str(j),white,2);text(X(80+250*j-125),Z(55),'Z'+str(j),9,g,1,1)
 rect(80+250*j-137,-200,24,100,lt)
rect(850,-65,148,130,lt);rect(937,-85,123,174);part('H06',lt)
for x in [-4,84]:rect(x,-200,12,100,lt)
part('Y1',gray);part('Y5',ink);part('Y6',lt)
p=d.beginPath();p.moveTo(X(-31),Z(304));p.lineTo(X(-177.5),Z(569));p.lineTo(X(237.5),Z(569));p.lineTo(X(91),Z(304));p.close()
d.setFillColor(HexColor(lt));d.drawPath(p,fill=1)
for n in [8,9,10,11,12,13,14,15,16,18]:part('Y'+str(n),lt if n in [9,10,12,13,16,18] else white)
text(X(30),Z(1000),'60 L',12,g,1,1)
for n in [3,4,5,1,7,8]:part('K0'+str(n),lt if n in [7,8] else white)
text(X(-365),Z(310),'HMI',10,ink,1,1)
line(67,Z(-1000),709,Z(-1000),ink,1.3)
d.setDash([12,3,2,3]);line(60,Z(0),715,Z(0),g);d.setDash()
for a in [-1060,1060]:line(X(a),87,X(a),Z(-220),thin)
dim(X(-1060),91,2120*k,'2120')
for a in [-1000,1187]:line(38,Z(a),X(0) if a>0 else X(-996),Z(a),thin)
dim(43,Z(-1000),2187*k,'2187',True);dim(66,Z(-1000),1000*k,'1000  •  eksen',True)
text(91,752,'ÖN GÖRÜNÜŞ    /    1:10    /    −Y yönünden',11,gray,1)
text(112,493,'D18   /   SKF 51408',10,g,1)
line(185,488,190,452,g);line(190,452,X(-201),Z(0),g);d.setStrokeColor(HexColor(g));d.circle(X(-201),Z(0),4)
text(750,753,'ÜSTTEN SERVİS PLANI    /    1:25',12,g,1)
q=72/25.4/25;u=754;v=600
box(u,v,2120*q,650*q,lt,4);box(u+2120*q,v,1250*q,650*q,'#FFF1E1',0,w)
d.setDash([10,3,2,3]);line(u-4,v+340*q,u+3370*q+2,v+340*q,g);d.setDash()
text(u+q*1060,v+13,'Makine',11,ink,1,1);text(u+q*2745,v+13,'Vida çıkarma  +X',10,w,1,1)
dim(u,v+92,q*2120,'2120');dim(u+2120*q,v+92,q*1250,'1250',False,w)
dim(u-8,v,q*650,'650',True);dim(u,v-20,q*3370,'3370  •  boyuna alan')
text(u,551,'Operatör tarafı  −Y',10,g,1)
for i,s in enumerate(['1250 mm, uç siperinin dış sınırından itibaren boş kalır.','Kafa ve filtre grubu sökülür. 950 mm vida, ekseni üzerinde','destekli arabaya alınır. Basınç ve enerji izolasyonu şarttır.','Pano açılımı, operatör yolları, üst yükleme ve bakım boşlukları','sahada ayrıca belirlenir. Kesikli çizgi vida eksenini gösterir.']):
 text(u,521-16*i,s,11)
text(u,421,'TESİS BAĞLANTILARI    /    KABUL ÖNCESİ',12,g,1)
for i,(a,b,c) in enumerate([
 ('X0    Şebeke','400/230 V, 50 Hz, L1 L2 L3 N PE','Koruma ve kısa devre hesabı sahaya bağlı.'),
 ('F10–11    Su','G1/4, besleme ve dönüş, 1,5 L/dk deneme','X −6 / +65, Y −61, Z +43. Çiy noktasını izleyin.'),
 ('Y16    Kuru hava','5–7 bar, 10–25 m³/sa, yağsız ve susuz','X −285, Y 0, Z +492. Rekoru tedarikçi doğrular.'),
 ('Y12    Dolum','X +30, Y 0, Z +1187. Adaptör Ø108 / 92.','Üst besleyici ve platform makine zarfına dahil değil.'),
 ('V3    Fan','Arka giriş +Y ve üst mazgallar açık kalır.','200 m³/sa, 450 Pa çalışma şartı test bekliyor.')]):
 y=396-64*i;line(u,y+10,W-31,y+10,thin);text(u,y-4,a,10,g,1);text(u,y-21,b);text(u,y-37,c,10,gray)
d.showPage()
border(2,'M01   /   Tabla delik koordinatları')
k=72/25.4/6;X=lambda x:625+x*k;Y=lambda y:573+y*k
box(X(-1060),Y(-310),1990*k,620*k,white,28*k)
text(101,751,'ÜST GÖRÜNÜŞ    /    1:6       •       Ürün akışı +X       •       Arka yüz +Y',10,g,1)
dim(X(-1060),731,1990*k,'1990');dim(99,Y(-310),620*k,'620',True)
for yy in [-310,310]:line(93,Y(yy),X(-1060),Y(yy),thin)
d.setDash([10,3,2,3]);line(X(-1090),Y(0),X(961),Y(0),gray);line(X(0),Y(-320),X(0),Y(321),gray);d.setDash()
text(X(0)+6,Y(0)+5,'O',10,g,1)
holes=[('A',[-216,-103],[-50,50],22,'Kartuş vida erişimi'),('B',[-19,58],[-80,80],10.2,'F03 ayak   /   M12'),('C',[916],[-96.5,96.5],5,'Kafa siperi   /   M6'),('D',[-400,-330],[-271,-229],6.8,'HMI ayağı   /   M8'),('E',[-365],[-250],36,'HMI kablo geçişi'),('F',[205,455,705],[110],30,'Zon kablo geçişleri')]
for code,xs,ys,diam,_ in holes:
 for x in xs:
  for y in ys:
   d.setFillColor(HexColor(lt));d.setStrokeColor(HexColor(ink));d.circle(X(x),Y(y),diam*k/2,fill=1)
   l=diam*k/2+2;line(X(x)-l,Y(y),X(x)+l,Y(y),g,.35);line(X(x),Y(y)-l,X(x),Y(y)+l,g,.35)
   text(X(x)-12 if code=='C' else X(x),Y(y)+(13 if code=='E' else (9 if code not in ['D','F'] else (-14 if y<-230 else 10))),code,9,g,1,1)
text(102,393,'O   /   CAD orijini   •   X 0 helis başlangıcı, Y 0 vida merkez düzlemi   •   Üst yüz Z −200, alt yüz Z −220',11,g,1)
def fmt(vals):return '   /   '.join(('%g'%v).replace('.',',') for v in vals)
for i,row in enumerate([('Kod','X  [mm]','Y  [mm]','Ø  [mm]','Adet','İşlev')]+[(a,fmt(b),fmt(c),fmt([n]),str(len(b)*len(c)),f) for a,b,c,n,f in holes]):
 yy=353-i*30;line(100,yy-10,1067,yy-10,thin)
 for x,s in zip([102,180,395,572,688,789],row):text(x,yy,s,11,g if i==0 else ink,i==0 or x==102)
text(102,132,'18 geçiş. Her satırdaki tüm X–Y kombinasyonları uygulanır. Tabla sınırları X −1060…+930 ve Y −310…+310. Dört köşe R28.',11)
text(102,111,'S355, 20 mm. Gerilim giderme sonrası referans yüzeyi işleyin. B, C ve D için CAD çapları kılavuz ön delikleridir.',11)
text(102,90,'Diş boyu, tolerans, düzlemsellik, kaynak payları ve diğer bağlantılar imalat öncesi onaylanmalıdır.',10,w,1)
d.showPage();d.save()
