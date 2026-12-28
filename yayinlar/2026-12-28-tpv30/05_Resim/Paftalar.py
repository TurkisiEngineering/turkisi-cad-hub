# -*- coding:utf8 -*-
from pathlib import Path
from math import sin,cos,pi,atan,degrees,sqrt
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
P=Path(__file__).resolve().parent
for tag,ff in [('N','arial'),('B','arialbd')]:
 fm.registerFont(TTFont(tag,'C:/Windows/Fonts/'+ff+'.ttf'))
c=Canvas(str(P/'MIHENK_30_Imalat_S01B_B01.pdf'),pagesize=(420*mm,297*mm))
c.setTitle('MİHENK 30 | Proses vidası S01B ve monoblok kovan B01')
c.setAuthor('Türkişi Engineering')
K='#122732';T='#006C6C';G='#657D88';W='#FFFFFF';H='#BDCECF';S='#EEF4F3';R='#9F4619'
def col(a):return HexColor(a)
def line(x,y,u,v,w=.22,k=K,d=None):
 c.setStrokeColor(col(k)); c.setLineWidth(w)
 if d:c.setDash(d)
 c.line(x,y,u,v)
 if d:c.setDash()
def box(x,y,w,h,f=None,k=K,d=.2,r=0):
 if f:c.setFillColor(col(f))
 c.setLineWidth(d);c.setStrokeColor(col(k));c.roundRect(x,y,w,h,r,fill=int(bool(f)))
def tx(x,y,s,h=3.3,k=K,b=False,a='l',rot=0):
 c.saveState();c.translate(x,y);c.rotate(rot);c.setFillColor(col(k));c.setFont('B' if b else 'N',h)
 {'l':c.drawString,'c':c.drawCentredString,'r':c.drawRightString}[a](0,0,s);c.restoreState()
def circle(x,y,r,w=.3,k=K,d=None,f=None):
 c.setLineWidth(w);c.setStrokeColor(col(k))
 if d:c.setDash(d)
 if f:c.setFillColor(col(f))
 c.circle(x,y,r,fill=int(bool(f)))
 if d:c.setDash()
def path(pts,w=.35,k=K,f=None,close=False):
 m=c.beginPath();m.moveTo(*pts[0])
 for p in pts[1:]:m.lineTo(*p)
 if close:m.close()
 c.setLineWidth(w);c.setStrokeColor(col(k))
 if f:c.setFillColor(col(f))
 c.drawPath(m,fill=int(bool(f)))
def arr(x,y,dx=1,dy=0):
 path([(x,y),(x+dx*2.45-dy*.43,y+dy*2.45+dx*.43),(x+dx*2.45+dy*.43,y+dy*2.45-dx*.43)],.1,T,T,True)
def dim(x1,x2,y,b,label,o=0):
 ds=1 if y>b else -1
 for x in (x1,x2):line(x,b,x,y+ds*1.5,.15,G)
 short=(x2-x1<8)
 line(x1-5*short,y,x2+5*short,y,.18,T)
 arr(x1,y,1-2*short);arr(x2,y,2*short-1)
 tx((x1+x2)/2+o,y+1.5,label,3.25,T,True,'c')
def vd(y1,y2,x,b,label,o=0):
 ds=1 if x>b else -1
 for y in (y1,y2):line(b,y,x+ds*1.5,y,.15,G)
 short=(y2-y1<8)
 line(x,y1-5*short,x,y2+5*short,.18,T)
 arr(x,y1,0,1-2*short);arr(x,y2,0,2*short-1)
 tx(x-1.5,(y1+y2)/2+o,label,3.25,T,True,'c',90)
def ax(x,y,u,v):line(x,y,u,v,.16,G,[7,1,1.2,1])
def note(x,y,title,lines):
 tx(x,y,title,3.45,T,True)
 for i,q in enumerate(lines):tx(x,y-6*(i+1),q,3.15)
def sect(x,y,label):
 tx(x,y,label,4.25,K,True)
def leader(x,y,u,v,txt,side=1):
 ang=atan(abs((v-y)/(u-x)));dx=cos(ang)*(1 if u>x else -1);dy=sin(ang)*(1 if v>y else -1)
 arr(x,y,dx,dy);line(x,y,u,v,.19,T);line(u,v,u+side*7,v,.19,T)
 tx(u+side*8,v-1,txt,3.2,T,True,'l' if side>0 else 'r')
def hatch(x,y,w,h):
 box(x,y,w,h,S,K,.3)
 i=2.5
 while i<w+h:
  line(x+max(0,i-h),y+min(h,i),x+min(i,w),y+max(0,i-w),.13,H)
  i+=2.5
def page(num,code,name,scale):
 c.scale(mm,mm)
 box(8,8,404,281,d=.38)
 for x in [75,142,209,276,343]:
  line(x,289,x,286);line(x,8,x,10)
 for i in range(6):tx(41.5+67*i,290.5,str(i+1),2.65,G,False,'c')
 for i in range(4):
  for a in [4,416]:tx(a,44+70*i,'DCBA'[i],2.7,G,True,'c')
 tx(15,277,'TÜRKİŞİ   /   ENGINEERING',4.3,T,True)
 tx(118,277,'MİHENK 30    /    PROSES GRUBU',3.5,K,True)
 tx(405,277,'ÖN TASARIM   •   İMALAT ONAYI BEKLİYOR',3.55,R,True,'r')
 line(8,271,412,271,.4,K)
 line(8,35,412,35,.4)
 for x in [174,297,346,382]:line(x,8,x,35,.26)
 tx(15,27,'İŞLEME VE KABUL',3.2,T,True)
 tx(15,20,'Tüm ölçüler mm, 20 °C ve son finisaj içindir. Yüzey değerleri Ra, µm.',3.25)
 tx(15,14,'Ölçüyü yazıdan alınız. Belirtilmeyen toleranslar için ön öneri ISO 2768-m.',3.25)
 tx(180,27,'1.8550   /   34CrAlNi7-10',3.25,G,True)
 tx(180,15,name,5.3,K,True)
 tx(302,27,'PARÇA',3.1,T,True);tx(302,15,code,5.8,K,True)
 tx(351,27,'ÖLÇEK',3.1,T,True);tx(351,15,scale,4.3,K,True)
 tx(387,27,'A3   /   B',3.1,T,True);tx(387,15,f'{num} / 3',4.3,K,True)
def root(x):return 10.46+2.8*max(0,min(1,(x-180)/240))
def flute(x,shift):
 u=(x-shift+15)%30-15
 if abs(u)<=1.5:return 14.96
 d=abs(u)-1.5
 r=1.25
 return root(x)+(r-sqrt(max(0,r*r-(r-d)**2)) if d<r else 0)
page(1,'S01B','Proses vidası', '1:2,5')
sect(16,260,'01    Eksenel profil   /   X doğrultusu')
tx(404,260,'Tek ağız   •   Sağ helis   •   Nominal Ø30   •   L/D 28',3.65,G,True,'r')
x0=57;s=.4;z=209
X=lambda x:x0+x*s
for a,b,tag in [(0,180,'BESLEME   /   6 tur'),(180,420,'GEÇİŞ   /   8 tur'),(420,840,'ÖLÇÜM   /   14 tur')]:
 tx((X(a)+X(b))/2,243,tag,3.35,K,True,'c')
 dim(X(a),X(b),232,216,str(b-a))
dim(X(0),X(840),251,234,'840 ±0,10   ETKİN BOY')
for sy,sh in [(1,7.5),(-1,22.5)]:
 pts=[(X(u/10),z+sy*flute(u/10,sh)*s) for u in range(8401)]
 path(pts,.28)
 path([(X(840),z+sy*13.26*s),(X(850),z+sy*4*s)],.35)
 line(X(840),z+sy*13.26*s,X(840),pts[-1][1],.3)
 line(X(-45),z+sy*14.95*s,X(0),z+sy*14.95*s,.35)
 line(X(0),z+sy*14.95*s,X(0),pts[0][1],.35)
box(X(-100),z-4.8,22,9.6,d=.32)
line(X(-45),z-14.95*s,X(-45),z+14.95*s,.3)
line(X(850),z-4*s,X(850),z+4*s,.3)
ax(12,z,405,z)
for a,b in [(-100,-45),(-45,0)]:dim(X(a),X(b),193,202,str(b-a))
dim(X(0),X(840),192,201,'28 × P30 = 840')
dim(X(840),X(850),192,203,'10',6)
dim(X(-100),X(850),181,190,'950 ±0,20')
line(8,174,412,174,.23);line(109,174,109,95,.23);line(275,174,275,95,.23)
sect(16,163,'02    Kuyruk   /   2:1')
u=51;v=131;r=24/cos(pi/6)
path([(u+r*cos(pi*i/3),v+r*sin(pi*i/3)) for i in range(6)],.4,K,S,True)
ax(u-r-4,v,u+r+5,v);ax(u,v-29,u,v+29)
vd(v-24,v+24,90,66,'24   0 / -0,02')
tx(16,99,'Altıgen boyu 55 ±0,05  •  Yuva AF24,05',3.2)
sect(116,163,'03    Boyun ve ilk kanat   /   2:1')
u=214;v=128
for sy in [1,-1]:
 path([(124,v+sy*29.9),(214,v+sy*29.9),(214,v+sy*flute(0,sy*7.5)*2)]+[(214+2*i/10,v+sy*2*flute(i/10,sy*7.5)) for i in range(1,221)],.33)
line(124,v-29.9,124,v+29.9,.36)
ax(119,v,156,v);ax(164,v,191,v);ax(199,v,267,v);vd(v-29.9,v+29.9,162,182,'Ø29,90  0 / -0,02')
line(214,97,214,159,.16,G,[2,1])
tx(195,126,'X = 0',3.4,T,True,'c',90)
sect(282,163,'04    Uç detayı   /   2:1')
u=333;v=128
for sy in [1,-1]:
 path([(298,v+sy*26.52),(u,v+sy*26.52),(u+20,v+sy*8),(u+20,v+sy*4.2),(u-20,v+sy*4.2)],.35)
line(u-20,v-4.2,u-20,v+4.2,.32)
ax(286,v,371,v);vd(v-8,v+8,365,354,'Ø8');vd(v-26.52,v+26.52,292,298,'Ø26,52')
dim(u-20,u+20,108,123,'20',-8)
leader(338,132.2,358,151,'M5 × 0,8-6H')
tx(303,98,'Ø4,2 pilot    /    Kullanılır diş 14',3.25)
line(8,95,412,95,.24)
note(16,85,'A    Üretim sırası',[
 'Sertifikalı ham malzeme ve ıslah kayıtlarını doğrula.',
 'İki punta arasında kabala, gerilim gider, doğrult.',
 'Kökü ve kanatları CNC ile işle. Çapak ve keskin uç bırakma.',
 'Nitrürleme sonrası tepeyi taşla. Akış yüzeylerini parlat.',
 'Hedef kanat tepesi Ra 0,4 ve kanal Ra 0,8.'])
note(152,85,'B    Kontrol noktaları',[
 'Referans eksenini punta deliklerinden son işlemde aktar.',
 'Tepe çapı ve radyal salgıyı her turda dört yönde kaydet.',
 'Tüm boyda destekli ölçümle toplam salgı hedefi 0,015.',
 'Kökler, başlangıç, bitiş ve altıgen köşelerinde çatlak ara.',
 'Isıl işlemden sonra vida ve kovanı çift olarak eşleştir.'])
note(286,85,'C    Sökme ve emniyet',[
 'Uç deliğini operasyonda alınla sıfır metal tapa ile kapat.',
 'Tapa ve kilitleme ayrıntısı ayrıca doğrulanacak.',
 'Ön sökme hattı +X yönünde en az 1 250 mm olmalı.',
 'İtme ve çekme yükünü doğrulanmış sehpa karşılamalı.',
 'M5 bağlantısını kaldırma noktası olarak kullanma.'])
tx(16,42,'S01 montaj kodu, B revizyonu. Karşılıklı kesitlerde tek kanalın faz farkı 180°. Nitrürleme hedefi ≥ 950 HV. Etkin derinliği ve çekirdek dayanımını numunede doğrula.',3.2,G)
c.showPage()
exec((P/'Detay.py').read_text(encoding='utf8'))
