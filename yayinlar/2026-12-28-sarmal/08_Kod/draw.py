"""SARMAL B, mm. Run with project venv. DXF real-scale profiles, independent review drawings."""
from pathlib import Path
from math import pi,cos,sin,hypot
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A3,landscape
out=Path(__file__).resolve().parents[1]/'05_Cizim'
out.mkdir(exist_ok=True)
for font,f in [('r','arial'),('b','arialbd'),('m','consola')]:
    pdfmetrics.registerFont(TTFont(font,'C:/Windows/Fonts/'+f+'.ttf'))
pdf=Canvas(str(out/'Detay.pdf'),pagesize=landscape(A3))
pdf.setTitle('SARMAL | B / Numune resimleri')
nav='#10353B'; blue='#16686A'; gray='#567476'; copper='#A84A24'; wash='#E4EFEC'; thin='#AEC1BE';white='#FFFFFF'
def text(x,y,s,h=3.4,f='r',c=nav,al='L',rot=0):
    pdf.saveState();pdf.setFont(f,h);pdf.setFillColor(HexColor(c));pdf.translate(x,y);pdf.rotate(rot)
    {'C':pdf.drawCentredString,'L':pdf.drawString,'R':pdf.drawRightString}[al](0,0,s);pdf.restoreState()
def pen(c,w=.25,d=None):
    pdf.setLineWidth(w);pdf.setStrokeColor(HexColor(c));pdf.setDash(d or [])
def line(x,y,X,Y,c=thin,w=.23,d=None):
    pen(c,w,d);pdf.line(x,y,X,Y)
def poly(pts,fill=None,c=nav,w=.48):
    p=pdf.beginPath();p.moveTo(*pts[0])
    for q in pts[1:]:p.lineTo(*q)
    p.close();pen(c,w)
    if fill:pdf.setFillColor(HexColor(fill))
    pdf.drawPath(p,fill=int(bool(fill)),stroke=1)
def rect(x,y,a,b,fill=None,c=nav,w=.43):
    poly([(x,y),(x+a,y),(x+a,y+b),(x,y+b)],fill,c,w)
def circle(x,y,r,fc=white,c=nav,w=.5):
    pen(c,w)
    if fc:pdf.setFillColor(HexColor(fc))
    pdf.circle(x,y,r,stroke=1,fill=int(bool(fc)))
def arrow(x,y,dx,dy):
    n=hypot(dx,dy);dx/=n;dy/=n
    poly([(x,y),(x-3*dx+.48*dy,y-3*dy-.48*dx),(x-3*dx-.48*dy,y-3*dy+.48*dx)],blue,blue,.1)
def dim(a,b,h,p,q,s,vertical=False):
    def xy(i,j):return (j,i) if vertical else (i,j)
    for x,u in [(a,p),(b,q)]:
        sg=1 if h>u else -1
        line(*xy(x,u+sg*.75),*xy(x,h+sg*1.7),gray,.2)
    line(*xy(a,h),*xy(b,h),blue)
    arrow(*xy(a,h),*xy(-1,0));arrow(*xy(b,h),*xy(1,0))
    text(*xy((a+b)/2,h+(-1.5 if vertical else 1.5)),s,3.5,'b',blue,'C',90 if vertical else 0)
def axis(x,y,r):
    line(x-r,y,x+r,y,gray,.18,[6,1.4,1,1.4]);line(x,y-r,x,y+r,gray,.18,[6,1.4,1,1.4])
def tag(i,x,y,X,Y):
    line(x,y,X,Y,blue,.27);arrow(x,y,x-X,y-Y);circle(X,Y,4.3,blue,blue,.2);text(X,Y-1.2,str(i),3.5,'b',white,'C')
def frame(i,code,title,sub,material,scale,num):
    pdf.scale(mm,mm);rect(10,10,400,277,None,nav,.48)
    line(10,255,410,255,nav,.45);line(10,39,410,39,nav,.45);line(282,39,282,255,thin,.32)
    text(17,273,'SARMAL',7.8,'b');text(17,263,'TEZGÂH    /    B',3.4,'m',blue)
    line(70,260,70,282);text(77,273,title,6.7,'b');text(77,263,sub,3.65,'r',gray)
    text(403,273,code,6,'m',blue,'R');text(403,263,f'PAFTA   0{i} / 03',3.3,'m',gray,'R')
    for x,cap,t in [(17,'MALZEME ADAYI',material),(130,'ÖLÇEK',scale),(182,'ADET',num),(233,'BİRİM','mm  /  A3'),(290,'YAYIN DURUMU','Numune taslağı  /  Üretim onaysız')]:
        if x!=17:line(x-5,10,x-5,39)
        text(x,28,cap,3.1,'b',gray);text(x,17,t,4.1,'b',copper if x==290 else nav)
def head(y,s):text(290,y,s,4.0,'b',blue);line(290,y-3,402,y-3)
def note(y,*rows,c=nav):
    for i,s in enumerate(rows):
        assert pdfmetrics.stringWidth(s,'r',3.6) < 112, s
        text(290,y-6.4*i,s,3.6,'r',c)
def label(x,y,s):text(x,y,s,3.35,'b',gray)
def section(pts):
    poly(pts,wash)
    pdf.saveState();p=pdf.beginPath();p.moveTo(*pts[0])
    for q in pts[1:]:p.lineTo(*q)
    p.close();pdf.clipPath(p,stroke=0);xmin=min(t[0] for t in pts);xmax=max(t[0] for t in pts)
    ymin=min(t[1] for t in pts);ymax=max(t[1] for t in pts)
    for i in range(int(xmin-ymax),int(xmax-ymin)+2,3):line(ymin+i,ymin,ymax+i,ymax,gray,.15)
    pdf.restoreState()
outer=[(0,33),(2,33),(8,43),(10,43),(16,33),(20,33),(26,43),(28,43),(34,33),(36,33)]
wall=outer+[(x,r-1.3) for x,r in reversed(outer)]
blank=[(4,-8),(8,-8),(8,-3),(19,-3),(19,-1.5),(16,-1.5),(14.5,-.65),(14.5,.65),(16,1.5),(19,1.5),(19,3),(4,3)]
holes=[(10.75*cos(i*pi/4),10.75*sin(i*pi/4),1.65 if i==6 else 2.15) for i in range(8)]
windows=[(x,z) for x in [-11,11] for z in [-15,15]]
frame(1,'K01','Çift kıvrımlı körük hücresi','Boyuna kesit    /    Sağ ve sol kol için aynı profil','Dragon Skin 10 Slow  /  silikon','5:1  /  1:1','2 × 12 hücre')
label(19,244,'A    /    DUVAR KESİTİ     5:1')
section([(39+x*5,138+(r-33)*5) for x,r in wall])
dim(39,219,227,138,138,'36')
for a,b in zip(outer,outer[1:]):
    dim(39+a[0]*5,39+b[0]*5,207,138+(a[1]-33)*5,138+(b[1]-33)*5,str(b[0]-a[0]))
dim(138,188,232,219,179,'10',True)
tag(1,85,184,72,146);tag(2,126,134,137,117)
text(38,111,'Y = 0',3.2,'m',blue);text(219,111,'Y = 36',3.2,'m',blue,'R')
line(17,105,275,105);label(19,95,'B    /    TEKRAR DİZİSİ     1:1')
for j in range(6):poly([(38+x+36*j,66+r-33) for x,r in wall],wash,nav,.28)
dim(38,254,54,65,65,'6 × 36 = 216  (yarım kol)')
head(242,'01   /   Profil koordinatları')
note(232,'Y, kök yüzeyinden uca doğru artar. R, kol eksenine','olan uzaklıktır. Dış kontur noktaları aşağıdadır.')
for i,(a,b) in enumerate(zip(outer[:5],outer[5:])):
    for x,(y,r) in [(290,a),(348,b)]:text(x,202-7*i,f'{y:>2}    {r:>2}',3.5,'m')
for x in [290,348]:text(x,211,' Y     R',3.5,'m',blue)
head(162,'02   /   Geometri')
note(152,'1    İç yüzeyde her R değerinden 1,30 çıkar. Bu değer','      radyal farktır. Eğik duvarda normal et 0,67 olur.','2    Hücreleri kesintisiz tekrarla ve profili Y ekseni','      çevresinde 360° döndür. Boy 432, dış çap 86.','      Dip çapı 66, en küçük iç çap 63,4.')
head(111,'03   /   Kalıp öncesi kontrol')
note(101,'Öneri    Hatve ±0,2 ve radyal fark ±0,10. Dökümden','sonra ölç. Çekmeyi numune üzerinden belirle.','Kök ve tepe köşeleri CAD’de keskindir. Kalıp açmadan','önce yuvarlatma ve en ince et için kesit deneyi yap.','Keskin profili doğrudan üretime gönderme.')
note(54,'Kalıp ayrımını ve hava tahliyesini numunede doğrula.',c=copper)
pdf.showPage()
frame(2,'K02','Omurga kılavuzu ve tel burcu','Sağ kol, XZ görünüşü    /    Sol kol için X koordinatlarını ters çevir','POM gövde  /  PTFE burç','2,5:1','13 sağ + 13 sol')
label(19,244,'A    /    SAĞ KILAVUZ');label(225,244,'B    /    YAN')
x=113;y=149;s=2.5
circle(x,y,31*s,wash);axis(x,y,84)
for a,b in windows:circle(x+s*a,y+s*b,5*s);axis(x+s*a,y+s*b,15)
circle(x-55,y,7.5,'#F6DDC6');circle(x-55,y,3.75);axis(x-55,y,11)
rect(x-.5,y-30.25,1,60.5,white,nav,.26)
dim(71.5,226.5,22,113,113,'Ø62',True)
dim(58,113,59,140,118,'22')
dim(85.5,140.5,235,200,200,'22')
dim(111.5,186.5,205,155,155,'30',True)
tag(1,52,152,35,182);tag(2,113,174,123,203);tag(3,150,104,173,88)
rect(240,71.5,10,155,wash);line(228,y,263,y,gray,.19,[5,1,1,1])
for a in [-20,-10,-3,3,10,20,-12.1,12.1]:line(240,y+2.5*a,250,y+2.5*a,gray,.24,[1.5,1])
dim(240,250,59,71.5,71.5,'4')
head(242,'01   /   Delik düzeni')
note(232,'Sıfır noktası, parçanın merkezidir. +X sağa, +Z yukarı.','A düzlemi, köke bakan geniş yüzeydir.','1    Tel merkezi (−22, 0). Ø6 geçiş deliğine Ø6 / Ø3','      PTFE burç tak. Boy 4, iki yüzle aynı hizada.','2    Omurga yuvası 0,40 × 24,2. X ve Z merkezli.','3    Dört adet Ø10 geçiş. Merkezler (±11, ±15).')
head(179,'02   /   İşleme önerisi')
note(169,'POM plakayı düz bağla. Önce delikleri, sonra yuvayı','ve dış çapı işle. Tel girişlerinde çapak bırakma.','0,40 yuva için ince freze veya iki parçalı kılavuz','numunesi dene. Elastik kapanmayı ölç.','Burcun eksenel tutuculuğunu ayrıca çöz. Nominal','çapların eşitliği geçmeyi garanti etmez.')
head(116,'03   /   İlk numune hedefi')
note(106,'Disk kalınlığı 4 ±0,10. Yuva genişliği 0,40 +0,05 / 0.','Tel merkezi için X ve Z sapması ayrı ayrı ±0,10.','Diğer doğrusal ölçüler için öneri ±0,20.','Burç ve gövde deliği toleranslarını, çekme ve nem','deneylerinden sonra kesinleştir.')
note(58,'Düzeneğe bağlamadan önce iki yönde sürtünmeyi ölç.',c=copper)
pdf.showPage()
frame(3,'D33','Tek kat sarım tamburu','Mil ekseni Z    /    Flanş orta düzlemi Z = 0','EN AW-6082 T6  /  aday','4:1','1')
label(19,244,'A    /    ÜST GÖRÜNÜŞ');label(193,244,'B    /    TORNA PROFİLİ')
x=107;y=150;s=4
circle(x,y,19*s,wash);circle(x,y,4*s)
for r in [8,10.75,14.5]:
    pen(gray,.2,[4,1.5,1,1.5] if r==10.75 else [2,1.2]);pdf.circle(x,y,s*r)
axis(x,y,83)
for a,b,r in holes:
    circle(x+a*s,y+b*s,r*s,white if r>2 else '#F6DDC6');axis(x+a*s,y+b*s,s*r+2)
for a in [-3,3]:line(x+a,92,x+a,101,blue,.3,[1,1])
tag(1,143.5,185,178,207);tag(2,111,103,155,74);tag(3,121,143,151,127)
dim(74,226,19,107,107,'Ø38',True)
for sign in [-1,1]:section([(244+z*4,y+sign*r*4) for r,z in blank])
line(202,y,266,y,gray,.22,[6,1,1,1]);dim(212,256,56,118,74,'11')
dim(232,256,234,226,226,'6')
tag(4,246,92,267,104);tag(5,221,177,203,193)
head(242,'01   /   Delikler ve mil')
note(232,'XY merkezi mil eksenidir. Açı +X yönünden başlar','ve +Z yönünden bakınca saat yönünün tersine artar.','1    Ø21,5 bölüm dairesinde 45° aralıklı yedi Ø4,3','      geçiş aç. 270° konumunu boş bırak.','2    270° konumunda Ø3,3 geçiş ve −Y tarafından','      Z = 0 düzleminde bu deliğe çıkan Ø1,5 tel yolu.','3    Ø8 mil geçişi. Numunede H7 delik önerilir.')
head(176,'02   /   Tornalama ve kilit')
note(166,'4    Flanş Ø38 × 6. Kanal ağzı Ø32 ve genişlik 3.','      Dip Ø29 ve genişlik 1,30. Yanaklar doğrusal.','      Ø1 tel ile etkin sarım yarıçapı 15.','5    Göbek Ø16 × 5. −Z yönünde taşar. +X yönünden','      Z = −5,5 konumuna M3 × 0,5 vida öngörüldü.','      CAD’de Ø3 kesim mile teğettir. Üretim öncesi','      diş dibi matkabı ile mile kadar açıp diş tanımla.')
head(110,'03   /   İlk numune hedefi')
note(100,'Kanal dibinin mil eksenine göre radyal salgısı en','çok 0,05. Diğer doğrusal ölçüler için öneri ±0,1.','Tel geçişini yuvarlat. Yüksük ve telin kanala çıkışını','tek kat sarımda kontrol et. Kama kullanılmıyor.','Ayar vidası ucunun milde kayma torkunu ölç.')
note(54,'B görünüşünde delikler çıkarılmadan önceki kesit var.',c=copper)
pdf.showPage();pdf.save()
import sys
if '--pdf' in sys.argv:sys.exit(0)
import ezdxf
for k in ['K01','K02_Sag','K02_Sol','D33']:
    doc=ezdxf.new('R2010',setup=True);doc.units=4;m=doc.modelspace()
    for l,col in [('KONTUR',7),('EKSEN',4),('BURC',3),('TORNA',5),('NOT',1)]:
        doc.layers.add(l,color=col,linetype='CENTER' if l=='EKSEN' else 'Continuous')
    def lp(points,layer='KONTUR'):m.add_lwpolyline(points,close=True,dxfattribs={'layer':layer})
    def circ(x,y,r,layer='KONTUR'):m.add_circle((x,y),r,dxfattribs={'layer':layer})
    def ln(p,q):m.add_line(p,q,dxfattribs={'layer':'EKSEN'})
    def txt(x,y,t):m.add_text(t,height=1.6,dxfattribs={'layer':'NOT'}).set_placement((x,y))
    if k=='K01':
        lp(wall);ln((-2,0),(38,0));txt(0,-5,'K01    Y / R    360 DEG    12x36   mm')
    elif k.startswith('K02'):
        side=-1 if k.endswith('Sag') else 1
        circ(0,0,31);circ(22*side,0,3);circ(22*side,0,1.5,'BURC')
        lp([(-.2,-12.1),(.2,-12.1),(.2,12.1),(-.2,12.1)])
        for a,b in windows:circ(a,b,5)
        ln((-33,0),(33,0));ln((0,-33),(0,33));txt(-31,-37,k+'    X / Z    t=4    mm')
    else:
        circ(0,0,19);circ(0,0,4);circ(0,0,10.75,'EKSEN')
        for a,b,r in holes:circ(a,b,r)
        ln((-21,0),(21,0));ln((0,-21),(0,21));txt(-19,-25,'D33    X / Y    mm')
        lp([(45+r,z) for r,z in blank],'TORNA');ln((45,-10),(45,5));txt(45,-15,'R / Z    (45,0)')
        txt(45,-20,'M3 + D1.5 SEE PDF')
    from ezdxf import zoom
    zoom.extents(m)
    f=out/('Detay_'+k+'.dxf');doc.saveas(f)
    rdoc=ezdxf.readfile(f);assert rdoc.units==4 and not rdoc.audit().errors
    print(k,len(rdoc.modelspace()),'entities, audit ok')
