"""Alt uç detayı. Yatay yüzlerin kesilmiş izdüşümleri, mm."""
import runpy
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import Polygon, box
d=Path(__file__).resolve().parent
ns=runpy.run_path(str(d/'aktarim.py'))
part=runpy.run_path(str(ns['source']))['part']
data=ns['measure'](part)
polys=data['outline']
x0=max(x for x,y in polys['G'])
x1=min(x for x,y in polys['H'])
y1=max(y for x,y in polys['H'] if abs(x-x1)<1e-7)
ink='#1D3439'
brick='#9E4525'
sub='#496061'
img=Image.new('RGB',(1600,900),'#FCFAF5')
g=ImageDraw.Draw(img)
def label(x,y,s,size=26,b=False,col=ink,anchor="lm"):
    f=ImageFont.truetype("C:/Windows/Fonts/segoeui"+('b' if b else '')+'.ttf',size)
    g.text((x,y),s,anchor=anchor,font=f,fill=col)
label(65,58,"SERAMİK KARO    /    R1        •        CAD İNCELEMESİ",24,True,brick)
label(60,129,"Eğik bandın alt ucu",59,True)
g.line((63,196,1536,196),brick,3)
colors={'G':'#923922','H':'#923922','B':'#F5D8AE'}
def draw(x,y,size,width,xmin,ymin,keys):
    def project(a,b):
        return (x+(a-xmin)*size/width,y+size-(b-ymin)*size/width)
    clip=box(xmin,ymin,xmin+width,ymin+width)
    for k in keys:
        poly=Polygon(polys[k]).intersection(clip)
        if not poly.is_empty:
            pts=[project(a,b) for a,b in poly.exterior.coords]
            g.polygon(pts,colors.get(k,'#ECA064' if k=='D' else '#CA6336' if k in 'EF' else '#F5D8AE'))
            g.line(pts,ink,2,joint='curve')
    return project
p=draw(65,276,405,150,0,0,'ABCDEFGH')
x,y=p(x0,0)
g.ellipse((x-18,y-18,x+18,y+18),outline='#FFFFFF',width=11)
g.ellipse((x-18,y-18,x+18,y+18),outline=ink,width=5)
label(65,242,'Ön yüz planı',26,True)
label(65,752,'Sol şerit ve bant aynı yükseklikte.',24)
label(65,795,'Aradaki taban dolu.',24)
z=draw(535,276,450,.0024,x0-.00065,0,'GBH')
label(535,242,'Büyütülmüş detay',26,True)
for k,px,py in [('G',x0-.0003,.0014),('H',x1+.00036,.00052),('B',x0+.00052,.0018)]:
    label(*z(px,py),k,31,True,ink if k=='B' else '#FFFFFF','mm')
for x in [x0,x1]:
    x,y=z(x,0)
    g.line((x,729,x,792),ink,2)
left,right=z(x0,0)[0],z(x1,0)[0]
g.line((left,776,right,776),ink,2)
for x,s in [(left,1),(right,-1)]:
    g.polygon([(x,776),(x+16*s,769),(x+16*s,783)],ink)
label((left+right)/2,816,f'{x1-x0:.3f} mm'.replace('.',','),27,True,brick,'mm')
label(1053,298,'İlk birleşim',30,True)
label(1053,348,'Tek dik kenarı dört yüz',26)
label(1053,384,'paylaşıyordu.',26)
g.line((1053,433,1535,433),'#C9CDC3',2)
label(1053,484,'Yerel düzeltme',30,True)
label(1053,536,f'G   Sol şerit   X = {x0:g} mm',25)
label(1053,582,('H   Bant ucu   X = %.3f mm'%x1).replace('.',','),25)
label(1053,628,'B   Dolu taban   Z = 7 mm',25)
label(1053,712,'Her kenara iki yüz bağlı.',27,True,brick)
label(1053,762,'Düzeltme yalnız CAD modeli içindir.',23,False,sub)
img.save(d/'kose.png')
