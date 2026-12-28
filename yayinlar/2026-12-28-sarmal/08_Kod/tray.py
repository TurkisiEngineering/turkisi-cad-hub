"""F01 B2 metal tray; run with the project Python environment."""
import math, shutil, subprocess
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A3,landscape
out=Path(__file__).resolve().parents[1]/'05_Cizim'
for name,f in [('r','arial'),('b','arialbd'),('m','consola')]:
    pdfmetrics.registerFont(TTFont(name,'C:/Windows/Fonts/'+f+'.ttf'))
pdf=Canvas(str(out/'Taban.pdf'),pagesize=landscape(A3))
pdf.setTitle('SARMAL | F01 • B2, montaj tablası')
pdf.scale(mm,mm)
ink='#10353B'; teal='#16686A'; gray='#567476'; orange='#A84A24'; thin='#ADC2C0'
def txt(x,y,s,h=3.4,f='r',c=ink,a='L',v=0):
    if s in ('E','52') and a=='C':
        pdf.setFillColor(HexColor('#FFFFFF'));pdf.rect(x-3,y-.6,6,4.3,fill=1,stroke=0)
    pdf.saveState();pdf.translate(x,y);pdf.rotate(v);pdf.setFont(f,h);pdf.setFillColor(HexColor(c))
    {'L':pdf.drawString,'R':pdf.drawRightString,'C':pdf.drawCentredString}[a](0,0,s);pdf.restoreState()
def pen(c=ink,w=.42,d=None):
    pdf.setStrokeColor(HexColor(c));pdf.setLineWidth(w);pdf.setDash(d or [])
def line(x,y,u,v,c=thin,w=.22,d=None):
    pen(c,w,d);pdf.line(x,y,u,v)
def arrow(x,y,u,v):
    n=math.hypot(u,v);u/=n;v/=n
    for side in (-1,1):line(x,y,x-u*3+side*.58*v,y-v*3-side*.58*u,teal,.38)
pen();pdf.rect(10,10,400,277)
for y in (39,112,255):line(10,y,410,y,ink,.43)
txt(17,273,'SARMAL',7.8,'b');txt(17,263,'TEZGÂH    /    B2',3.4,'m',teal);line(70,260,70,282)
txt(77,273,'Montaj tablası',6.7,'b');txt(77,263,'Üst görünüş    /    Revize kızak dikmeleri    /    Delik merkezleri montaj koordinatlarında',3.65,'r',gray)
txt(403,273,'F01',6,'m',teal,'R');txt(403,263,'EK PAFTA   01 / 01',3.3,'m',gray,'R')
for x,k,v in [(17,'MALZEME ADAYI','EN AW-5754 levha'),(130,'ÖLÇEK','1:2'),(182,'ADET','1'),(233,'BİRİM','mm  /  A3'),(290,'YAYIN DURUMU','Tezgâh prototipi  /  Üretim onaysız')]:
    if x!=17:line(x-5,10,x-5,39)
    txt(x,28,k,3.1,'b',gray);txt(x,17,v,4.1,'b',orange if x==290 else ink)
pen(ink,.53);pdf.roundRect(44,126,332,107,16)
for x in (44,376):line(x,218,x,247,gray)
line(44,244,376,244,teal);arrow(44,244,-1,0);arrow(376,244,1,0);txt(210,246,'664',3.7,'b',teal,'C')
for y in (126,233):line(58,y,29,y,gray)
line(31,126,31,233,teal);arrow(31,126,0,-1);arrow(31,233,0,1);txt(29,179,'214',3.7,'b',teal,'C',90)
line(371.31,228.31,348,205,teal);arrow(371.31,228.31,1,1);txt(346,203,'4 × R32',3.7,'b',teal,'R')
line(210,118,210,239,gray,.16,[6,1,1,1]);line(44,232,376,232,gray,.16,[6,1,1,1])
txt(213,235,'O (0, 0)',3.1,'m',teal);txt(380,231,'+X',3.3,'m',teal)
holes=[('A',-235,-18,6.4,-6,-8),('A',235,-18,6.4,6,-8),('B',-36,-54,6.4,-7,6),('B',36,-54,6.4,7,6),('C',-26,-122,4.4,-7,6),('C',26,-122,4.4,7,6),('D',-43,-190,4.5,-9,-5),('D',-43,-146,4.5,-9,5),('D',13,-190,4.5,9,-5),('D',13,-146,4.5,9,5),('E',-15,-168,54,0,4)]
for k,x,y,diam,tx,ty in holes:
    u=210+x/2;v=232+y/2;r=diam/4
    pen(ink,.35);pdf.circle(u,v,r);line(u-r-2,v,u+r+2,v,gray,.15);line(u,v-r-2,u,v+r+2,gray,.15)
    txt(u+tx,v+ty-1.15,k,3.7,'b',orange if k=='C' else teal,'C')
line(197,175,197,185);line(223,175,223,185);line(197,184,223,184,teal);arrow(197,184,-1,0);arrow(223,184,1,0);txt(210,186,'52',3.6,'b',teal,'C')
txt(58,140,'+Y',3.2,'m',teal);line(55,135,55,149,teal);arrow(55,149,0,1);txt(58,135,'Ön kenar',3.1,'r',gray)
txt(331,135,'Z = −122 üst yüzey',3.2,'m',gray)
line(219,39,219,112)
txt(17,103,'DELİK TABLOSU     /     TAM GEÇİŞ',3.7,'b',teal)
for j,row in enumerate([('KOD','ADET','Ø','X','Y','ARAYÜZ'),('A','2','6,4','±235','−18','Dış makara pimleri'),('B','2','6,4','±36','−54','İç makara pimleri'),('C','2','4,4','±26','−122','Kızak M4 dikmeleri'),('D','4','4,5','−43 ve +13','−190 ve −146','Motor M4 · 2 × 2'),('E','1','54','−15','−168','Motor geçişi')]):
    y=94-9*j
    line(17,y-2.6,211,y-2.6)
    for i,(x,s) in enumerate(zip([17,35,53,73,111,155],row)):
        txt(x,y,s,3.3,'b' if i==0 or j==0 else 'r',orange if j==3 else (gray if j==0 else ink))
txt(226,103,'REFERANS VE MONTAJ KONTROLÜ',3.7,'b',teal)
for j,s in enumerate(['O, sol kenardan 332 ve ön kenardan 2 mm içeridedir. +Z yukarıdır.','Kalınlık 4 mm. Alt yüzey Z = −126 mm. Kesim dosyası 1:1 ölçektedir.','Ø6 pim ve M4 dikmelerde nominal radyal pay 0,20 mm, motor M4 için 0,25 mm.','Motor geçişi ile en yakın D deliği arasında 6,36 mm malzeme kalır.','Gövde ile yanal boşluk her yanda 3 mm. Ön ve arka kenarda nominal pay sıfır.','Kenarları çapaktan arındır. Geçme payını ve bağlantı toleranslarını doğrula.','B2 revizyonu ile C merkez aralığı 52 mm oldu. Önceki tabla uyumsuz.']):
    txt(226,94-j*7.6,s,3.3,'b' if j==6 else 'r',orange if j in (4,6) else ink)
pdf.showPage();pdf.save()
if shutil.which('pdftoppm'):
    subprocess.run(['pdftoppm','-png','-r','92','-singlefile',str(out/'Taban.pdf'),str(out/'Taban')],check=True)
else:
    import pymupdf
    src=pymupdf.open(str(out/'Taban.pdf'))
    src[0].get_pixmap(dpi=92).save(str(out/'Taban.png'))
print('PDF OK',flush=True)
import ezdxf
doc=ezdxf.new('R2010');doc.units=4
for k in ('DIS','DELIK'):doc.layers.new(k)
m=doc.modelspace();q=math.tan(math.pi/8)
m.add_lwpolyline([(-300,-212,0),(300,-212,q),(332,-180,0),(332,-30,q),(300,2,0),(-300,2,q),(-332,-30,0),(-332,-180,q)],format='xyb',close=True,dxfattribs={'layer':'DIS'})
for _,x,y,d,*_ in holes:m.add_circle((x,y),d/2,dxfattribs={'layer':'DELIK'})
doc.saveas(out/'Taban.dxf')
doc=ezdxf.readfile(out/'Taban.dxf');assert not doc.audit().errors
assert len(doc.modelspace().query('CIRCLE'))==11
print('DXF OK',flush=True)
