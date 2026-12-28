"""Mihenk 30 H01-H05. A3 landscape, PDF vector work drawings."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
import math
for n,f in [('R','arial'),('B','arialbd')]:
    pm.registerFont(TTFont(n,'C:/Windows/Fonts/'+f+'.ttf'))
p=Path(__file__).parent/'MIHENK_30_H01_H04.pdf'
c=Canvas(str(p),pagesize=(420*mm,297*mm))
c.setTitle('MİHENK 30 | Kafa, kırıcı plaka ve kalıp')
ink='#112c3b';dim='#08746a';line='#87a3ad';muted='#445865';warn='#9B4029';white='#ffffff'
def col(a):return HexColor(a)
def t(x,y,s,h=3.1,a='l',cl=ink,b=False):
    c.setFillColor(col(cl));c.setFont('B' if b else 'R',h)
    {'l':c.drawString,'m':c.drawCentredString,'r':c.drawRightString}[a](x,y,s)
def l(x,y,X,Y,w=.32,cl=ink,d=False):
    c.setStrokeColor(col(cl));c.setLineWidth(w);c.setDash([5,1,1,1] if d else [])
    c.line(x,y,X,Y);c.setDash([])
def rec(x,y,w,h,cl=ink,f=None,sw=.35):
    c.setStrokeColor(col(cl));c.setLineWidth(sw);c.setFillColor(col(f or white));c.rect(x,y,w,h,stroke=1,fill=int(f is not None))
def cir(x,y,r,cl=ink,w=.38,d=False,f=None):
    c.setLineWidth(w);c.setDash([4,1,1,1] if d else []);c.setStrokeColor(col(cl));c.setFillColor(col(f or white))
    c.circle(x,y,r,fill=int(f is not None));c.setDash([])
def poly(pts,sign=1,f='#e5eff0'):
    path=c.beginPath();path.moveTo(*pts[0])
    for xy in pts[1:]:path.lineTo(*xy)
    path.close(); c.setFillColor(col(f));c.setStrokeColor(col(ink));c.setLineWidth(.5);c.drawPath(path,stroke=1,fill=1)
    if sign:
        c.saveState();c.clipPath(path,stroke=0,fill=0)
        for x in range(-300,720,4):l(x,0,x+300*sign,300,.13,line)
        c.restoreState()
def axis(x,y,r):l(x-r,y,x+r,y,.19,dim,1);l(x,y-r,x,y+r,.19,dim,1)
def arr(x,y,u):
    l(x,y,x+u*2.4,y+.65,.28,dim);l(x,y,x+u*2.4,y-.65,.28,dim)
def dh(x,X,y,y1,y2,s):
    for z,k in [(x,y1),(X,y2)]: l(z,k,z,y+(1.7 if y>k else -1.7),.17,dim)
    l(x,y,X,y,.21,dim);arr(x,y,1);arr(X,y,-1);t((x+X)/2,y+1.6,s,3.25,'m',dim,1)
def dv(y,Y,x,x1,x2,s):
    c.saveState();c.rotate(90);dh(y,Y,-x,-x1,-x2,s);c.restoreState()
def lead(x,y,u,v,z,text):
    l(x,y,u,v,.21,dim);l(u,v,z,v,.21,dim);cir(x,y,.56,dim,.1,False,dim)
    t(z,v+1.5,text,3.05,'l' if z<u else 'r',dim,1)
def note(x,y,w,txts):
    for j,txt in enumerate(txts):
        title=txt.startswith('*');txt=txt.lstrip('*');font=3.4 if title else 3.05
        if pm.stringWidth(txt,'B' if title else 'R',font)>w: print('width',txt)
        t(x,y-j*5.6,txt,font,'l',dim if title else ink,title)
def page(i,title,sub,scale):
    c.scale(mm,mm);rec(9,9,402,279)
    t(16,276,'TÜRKİŞİ   /   ENGINEERING',4.4,'l',dim,1);t(16,267.4,title,6.1,'l',ink,1)
    t(404,276,'MİHENK 30     |     TPV30    /    PAFTA '+str(i).zfill(2),4.3,'r',ink,1)
    t(404,268.5,sub,3.2,'r',muted)
    for h in (263,74,29):l(9,h,411,h,.35)
    l(241,9,241,29);l(354,9,354,29)
    t(15,20.9,'PROTOTİP DOĞRULAMA BEKLİYOR     /     İMALAT ONAYI YOK',3.6,'l',warn,1)
    t(15,13.6,'Kritik ölçü ve toleranslar ön tasarım hedefidir. Resimden ölçü almayın. Basınçlı bağlantılar ayrıca doğrulanacak.',3.1)
    t(246,21,'MALZEME    1.2344     /     H01 - H04',3.4,'l',ink,1)
    t(246,13.6,'mm    ·    20 °C    ·    '+scale+'    ·    A3',3.2)
    t(360,21,'REV C   /   '+str(i)+'  –  3',3.5,'l',dim,1);t(360,13.6,'TPV30-H-'+str(i).zfill(2),3.25)
def ring(x,y,r,n,a,h,cl=ink,mark=True):
    cir(x,y,r,dim,.18,1)
    for ang in ([a+j*360/n for j in range(n)] if isinstance(a,int) else a):
        u=x+r*math.cos(math.radians(ang));v=y+r*math.sin(math.radians(ang))
        cir(u,v,h,cl,.42,False,white)
        if mark:axis(u,v,h+1)
def title(x,y,s):t(x,y,s,3.55,'l',dim,1)
page(1,'İki parçalı kafa ve bağlantı delikleri','H01  /  H02     •     Referans A = X870     •     +X akış yönü','1:1')
title(18,253,'A-A    /    EKSENEL KESİT     ·     Y = 0')
title(197,253,'+X UCU    /    H02 ALNI     ·     +Y SAĞA')
y=166;x=57
for s in [1,-1]:
    poly([(x,y+s*15),(x+22,y+s*15),(x+22,y+s*65),(x,y+s*65)])
    poly([(79,y+s*18.025),(93,y+s*18.025),(93,y+s*15),(121,y+s*15),(121,y+s*65),(79,y+s*65)],-1,'#e5e9f2')
    def port(u):
        pts=[(3.975,15),(3.975,18),(5.765,19.79),(5.765,23),(6.35,23),(6.35,38),(7.5,38),(7.5,65)]
        poly([(u-w,y+s*h) for w,h in pts]+[(u+w,y+s*h) for w,h in reversed(pts)],0,white)
        l(u,y+s*12,u,y+s*69,.16,dim,True)
    port(68)
    if s==1:port(105)
    rec(79,min(y,y+s*17.9),2,17.9,ink,'#44616d')
    for j,k in [(1.5,2.5),(5.5,6.5),(9.5,10.5),(13.5,18)]:
        rec(81,min(y+s*j,y+s*k),12,k-j,ink,'#bedbd7',.28)
l(31,y,155,y,.22,dim,1)
dh(57,79,239,231,231,'22');dh(79,121,239,231,231,'42')
dh(57,121,89,101,101,'64');dv(101,231,30,57,57,'Ø130');dv(151,181,136,121,121,'Ø30')
lead(86,180,98,193,156,'H03   /   Ø36 × 12')
lead(80,154,100,140,168,'HF   /   ELEK 2')
lead(67,215,51,222,38,'PT')
lead(105,219,127,228,151,'TT-M')
lead(68,109,48,112,39,'RD')
t(35,169,'+X',3.5,'l',dim,1);t(57,80,'H01   /   X870 - 892     •     H02   /   X892 - 934',3)
x=247
for r in [65,15]:cir(x,y,r)
cir(x,y,18.025,muted,.2,1);axis(x,y,69)
ring(x,y,50,4,45,6.6);ring(x,y,52,4,[20,160,200,340],5.05,'#a85322')
ring(x,y,30,4,45,4)
for k in (1,-1):t(x+2,y+70*k-1,'A',3.6,'l',dim,1)
lead(282.355,201.355,312,222,323,'')
lead(295.864,183.785,314,189,323,'')
lead(268.213,144.787,307,133,323,'')
note(326,225,78,['*HB1 - HB4   /   Ø100','4 × Ø13,2 geçiş, 45° + k × 90°.','ISO 4762 M12 × 80, sınıf 10.9.','Kovan flanşına 16 kavrama.'])
note(326,192,78,['*HR1 - HR4   /   Ø104','4 × Ø10,10 kör, derinlik 59.','20° / 160° / 200° / 340°.','X934 alın tarafından işleyin.','Kartuş Ø10 × 58, her biri 150 W.'])
note(326,136,78,['*HC1 - HC4   /   Ø60','4 × M8-6H, 45° + k × 90°.','X934 tarafından tam diş 15.','Kılavuz çıkış payını doğrulayın.'])
note(17,65,122,['*01   /   KONUM','B, Ø30 akış ekseni. A, kovan çıkış alnı.','Açılar +Y ekseninden +Z yönünde artar.','Kovan ve kalıp eksenini mastarla eşleyin.','Kanal merkez sapması B’ye göre en çok 0,02.'])
note(148,65,122,['*02   /   RADYAL BAĞLANTILAR','X881 üzerinde PT 90°, PS 0°, disk RD 270°.','TT-M eriyik probu X918 üzerinde 90°.','K tipi iki kör cep X880 ve X920 üzerinde 180°.','Ø5, dip eksenden 25. Port detayı ikinci paftada.'])
note(279,65,124,['*03   /   İŞLEME','Kaba işlemeden sonra gerilim giderme ve ıslah.','İki parçayı tek bağlamada delip alınları taşlayın.','Birleşme yüzeyi Ra ≤ 0,8 µm, düzlemsellik 0,01.','Akış kanalını +X yönünde Ra ≤ 0,4 µm parlatın.'])
c.showPage()
page(2,'Kırıcı plaka ve ölçüm portu','H03    /    Ø36 × 12     •     HF1 - HF3    /    60 + 40 + 20 mesh','4:1 ve 2:1')
title(18,253,'H03    /    PLAKA ALNI    ·    4:1')
title(191,253,'B-B    /    Z = 0    ·    4:1')
title(284,253,'P    /    PORT ZARFI    ·    2:1')
x=98;y=167
cir(x,y,72);axis(x,y,77)
for j in [1,2,3]:ring(x,y,16*j,6*j,0,6)
cir(x,y,6);axis(x,y,7)
for k in (-1,1):t(x+78*k,170,'B',3.4,'m',dim,1)
dh(26,170,84,167,167,'Ø36')
for j in [-1,1]:
    for r,R in [(6,10),(22,26),(38,42),(54,72)]:
        poly([(204,y+j*r),(252,y+j*r),(252,y+j*R),(204,y+j*R)])
l(198,y,258,y,.2,dim,1);dh(204,252,84,95,95,'12')
dv(161,173,263,252,252,'Ø3')
lead(140,167,159,225,180,'37 × Ø3   +0,03 / 0')
u=310;lo=117
for s in (-1,1):
    q=[(3.975,0),(3.975,3),(5.765,4.79),(5.765,8),(6.35,8),(6.35,23),(7.5,23),(7.5,50),(13,50),(13,0)]
    poly([(u+s*2*a,lo+2*h) for a,h in q])
l(u,lo-5,u,lo+108,.19,dim,1)
dh(295,325,228,217,217,'Ø15')
dh(302.05,317.95,103,117,117,'')
t(322,104.5,'Ø7,95 ±0,02',3.25,'l',dim,1)
lead(322.7,146,343,160,386,'1/2-20 UNF-2B')
lead(319.5,124.55,343,124,385,'45°  /  Ø11,53 ±0,10')
note(342,208,60,['*Rayon konumları','R15 - 18 pilot','R18 - 19,79 konik oturma','R19,79 - 23 ara delik','R23 - 38 diş zarfı','R38 - 65 dış boşaltma'])
t(284,84,'P    /    Üretici mastarı olmadan port açmayın.',3.3,'l',warn,1)
note(17,65,128,['*01   /   DELİK DAĞILIMI','Merkezde bir geçiş. Çemberler +Y yönünde başlar.','R4 üzerinde 6 × 60°, R8 üzerinde 12 × 30°.','R12 üzerinde 18 × 20°. Çapakları iki yüzden alın.','Kenar kırma en çok 0,1. Açık alan 261,54 mm².'])
note(148,65,126,['*02   /   KIRICI VE ELEK YUVASI','H02 arka alından Ø36,05 × 14 derinlik.','HF1 / HF2 / HF3 dış Ø35,8. +X yönünde 60 / 40 / 20.','Örnek sıkışmış kalınlıklar 0,4 / 0,6 / 1,0.','20 mesh H03’e dayanır. Paket kaçak testine tabidir.'])
note(279,65,124,['*03   /   KONTROL','H03 konumu X894 - 906. Gerçek paket kalınlığını ölçün.','Sıcak yükte plaka eğilmesi ve bağ dayanımı doğrulanır.','Basınç portu R21, disk R25, J prob R22 ile eşleştirilir.','Sipariş resmiyle dip, boyun ve yüzey oturmasını denetleyin.'])
c.showPage()
page(3,'Değiştirilebilir test kalıbı','H04    /    Ø3 kanal    •    H05    /    300 W mika bant','2:1')
title(18,253,'C-C    /    Z = 0    ·    2:1')
title(236,253,'+X UCU    /    HC DELİKLERİ    ·    2:1')
x=51;y=167
for s in (-1,1):
    q=[(0,15),(28,1.5),(64,1.5),(64,20),(19.6,20),(19.6,12),(16.4,12),(16.4,20),(12,20),(12,37.5),(0,37.5)]
    poly([(x+2*u,y+s*2*v) for u,v in q])
    rec(97,min(y+s*40,y+s*50),76,10,dim,'#dceee9',.32)
    l(87,y+s*19,87,y+s*46,.18,dim,1)
l(25,y,194,y,.18,dim,1)
dh(51,75,81,92,92,'12');dh(75,179,81,127,127,'52')
dh(107,179,232,170,207,'36 ±0,05');dh(97,173,219,217,217,'38')
dv(92,242,22,51,51,'Ø75');dv(137,197,37,51,51,'Ø30');dv(127,207,198,179,179,'Ø40')
lead(124,170,154,190,175,'Ø3,000 ±0,010')
lead(86,152.875,110,140,163,'25,74° YARI AÇI')
lead(87,135,95,109,150,'2 × Ø3,2  /  DERİNLİK 8')
x=310
cir(x,y,75);cir(x,y,40);cir(x,y,3);ring(x,y,60,4,45,9);axis(x,y,79)
for i in [-1,1]:t(x+i*81,y+2,'C',3.8,'m',dim,1)
lead(x+42.426,y+42.426,369,230,398,'4 × Ø9')
dh(250,370,82,167,167,'PCD Ø60    /    45° + k × 90°')
note(17,65,123,['*01   /   AKIŞ KANALI','Giriş alın yüzeyi X934. Koni Ø30’dan Ø3’e, boy 28.','X962 - 998 paralel kanal Ra ≤ 0,2 µm.','Kanalın B ekseninden sapması en çok 0,02.','Islah sonrası taşlayın ve akış yönünde parlatın.'])
note(148,65,123,['*02   /   ISITMA VE BAĞLANTI','İki K cebi X952, ±Y. H05 mika X957 - 995.','HC1 - HC4 ISO 4762 M8 × 25, 10.9, kavrama 13.','Bağlantı H02 üzerindeki 4 × M8-6H ile eşleşir.','Sıcak ön yük ve conta gereksinimi doğrulanacak.'])
note(279,65,126,['*03   /   DEĞİŞİM VE KABUL','Profil çapı şişme ve soğuma sonrası ayrıca ölçülür.','Söküm öncesi enerjileri ayırın ve basınçsızlığı doğrulayın.','Çıkış siperi ve disk tahliyesi ayrıca sınanmalıdır.','Bağlantı ve servis ayrıntıları Head.md içinde verilmiştir.'])
c.showPage();c.save()
