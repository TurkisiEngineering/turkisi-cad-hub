"""Türkçe teslim özeti. Modelden ve geri okunan STEP verisinden üretilir."""
from pathlib import Path
import json, re
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
here=Path(__file__).resolve().parent
root=here.parent
def read(p):
    return p.read_text(encoding="utf-8-sig")
a=json.loads(read(here/'kaynak.json'))
b=json.loads(read(here/'step.json'))
schema=re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']+)",read(root/'seramik-karo-r1.step')).group(1)
ap='AP214' if schema.startswith("AUTOMOTIVE_DESIGN") else 'AP242'
assert a['count']==b['count']==1 and a['valid'] and b['valid'] and b['manifold']
assert abs(b['volume']-a['volume'])<1e-6 and abs(a['volume']-234707)<1e-5
assert b['topo']==[24,65,43] and a['topo']==b['topo']
assert all(abs(u-v)<1e-6 for pair,p in zip(b["bounds"],[[0,150],[0,150],[0,12]]) for u,v in zip(pair,p))
assert read(root/'REVIEW_R1.md').startswith('KARAR: APPROVED')
assert read(root/'DEVIATION_R1.md').startswith('SAPMA: UYGUN')
W,H=A4
c=canvas.Canvas(str(root/'seramik-karo-r1-rapor.pdf'),pagesize=A4,pageCompression=1)
c.setTitle('Kabartmalı seramik karo  /  Rev C  ·  R1')
c.setAuthor('CAD tasarım ve ölçüm')
for name,face in [('r','segoeui'),('b','segoeuib')]:
    pdfmetrics.registerFont(TTFont(name,'C:/Windows/Fonts/'+face+'.ttf'))
ink='#1D3439'
brick='#9E4525'
slate='#465F64'
line='#CFD6D2'
paper='#FCFAF5'
colors={7:'#F1E4CF',9:'#E3AC73',11:'#C76839',12:'#903B22'}
def t(x,y,s,pt=10,weight='r',fill=ink,align='l'):
    c.setFillColor(HexColor(fill))
    c.setFont(weight,pt)
    fn={'r':c.drawRightString,'l':c.drawString,'c':c.drawCentredString}[align]
    fn(x,H-y,str(s))
def rule(y,x1=37,x2=W-37,color=line,w=.65):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(w)
    c.line(x1,H-y,x2,H-y)
def body(x,y,s,wide,pt=10,color=slate,leading=15):
    def width(v): return pdfmetrics.stringWidth(v,'r',pt)
    cur=''
    for word in s.split():
        nxt=(cur+' '+word).strip()
        if width(nxt)>wide:
            t(x,y,cur,pt,'r',color)
            y+=leading
            cur=word
        else: cur=nxt
    t(x,y,cur,pt,'r',color)
    return y
def header(n,tag,title):
    c.setFillColor(HexColor(paper))
    c.rect(0,0,W,H,fill=1,stroke=0)
    t(37,39,'SERAMİK KARO    /    REV C',9,'b',brick)
    t(W-37,39,tag.upper()+'     /     R1',9,'b',brick,'r')
    rule(51,color=brick,w=1.1)
    t(36,91,title,26,'b')
    rule(794)
    t(37,812,'15 ARALIK 2026     /     NOMİNAL YÜZ MODELİ',8,'b',slate)
    t(W-37,812,f'{n:02}     /     03',8,'b',slate,'r')
def table(xs,y,rows,dy=23,pts=9.4):
    for i,row in enumerate(rows):
        yy=y+i*dy
        for j,(x,txt) in enumerate(zip(xs,row)):
            t(x,yy,txt,pts-0.6 if not i else pts,'b' if not i or not j or row[0]=='Toplam' else 'r',
              brick if not i else ink, 'l' if j==0 else 'r')
        rule(yy+6,xs[0],xs[-1],color=brick if i==0 else line)
def num(x,n=0):
    return f'{x:,.{n}f}'.replace(',',' ')
def sizes(model):
    return ' × '.join(num(hi-lo) for lo,hi in model['bounds'])
def depths(model):
    return ' / '.join(num(n) for n in sorted(set(round(hi-lo,6) for lo,hi in model['interval'].values())))
def plan(x,y,size):
    labs={'A':(41.5,114),'B':(49,40),'C':(136,13),'D':(108,104),
          'E':(90,136.5),'F':(55,80),'G':(15.5,75),'H':(101,40)}
    u=size/150
    c.setLineWidth(.75)
    c.setStrokeColor(HexColor(ink))
    c.setLineJoin(1)
    for k,pts in b['outline'].items():
        fill=round(b['interval'][k][1])
        p=c.beginPath()
        for i,(px,py) in enumerate(pts):
            (p.moveTo if i==0 else p.lineTo)(x+u*px,H-y-size+u*py)
        p.close()
        c.setFillColor(HexColor(colors[fill]))
        c.drawPath(p,fill=1,stroke=1)
        xx,yy=labs[k]
        t(x+u*xx,y+size-u*yy+3.6,k,10.5,'b',ink if fill<11 else '#FFFFFF','c')
def placed(path,x,y,w,h):
    image=ImageReader(str(root/'views'/path))
    iw,ih=image.getSize()
    k=min(w/iw,h/ih)
    c.drawImage(image,x+(w-iw*k)/2,H-y-(h+ih*k)/2,iw*k,ih*k,mask='auto')

header(1,"YÜZ GEOMETRİSİ","Kabartmalı seramik karo")
t(37,115,'150 × 150 mm     /     7–12 mm kalınlık     /     Tek katı     /     STEP '+ap,11.5,'b',slate)
placed("seramik-karo-r1-izo.png",37,126,521,301)
rule(436)
t(37,467,'Sekiz yüz bölgesi, dört kot',16,'b')
body(37,487,'Paftadaki 0 kotu, görünen en alçak ön yüzü gösterir. Arka yüz Z = 0 düzlemindedir. A, B ve C bölgelerinin her birinde 7 mm kalınlığında dolu taban bulunur.',521,10.5)
plan(37,523,230)
r=[['Bölge','Kot (mm)','Kalınlık (mm)','Alan (mm²)']]
for k in 'ABCDEFGH':
    v=b['interval'][k]
    z=round(v[1]-b['interval']['A'][1],6)
    r.append([k,('+' if z>0.1 else '')+num(z),num(v[1]-v[0]),num(b["area"][k],1)])
r.append(['Toplam','', '', num(sum(b['area'].values()),1)])
table([291,374,471,556],536,r,23.3,9.5)
t(37,777,'Plan ve alanlar geri okunan STEP yüzlerinden elde edildi. Renkler kotları ayırır.',9,'r',slate)
c.showPage()
header(2,"KESİT VE DETAY","Kabartmaların kesitteki karşılığı")
body(37,115,'X = 110 mm boyunca, planın altından üstüne doğru sırasıyla C, H, B, D ve E bölgeleri kesilir. Gövde bu hattın tamamında kesintisizdir. Kalınlıklar düz arka yüzden ölçülür.',519,10.5)
placed('seramik-karo-r1-kesit-x110.png',31,143,533,350)
rule(496)
placed('../kontrol/kose.png',43,500,509,286)
c.showPage()
header(3,"SAYISAL KONTROL","Model ve STEP karşılaştırması")
body(37,114,'Kaynak ve STEP ayrı build123d oturumlarında ölçüldü. Sekiz bölgede düşey doğruların katıya giriş ve çıkış noktaları, arka yüzle dört teras arasındaki uzaklıkları verdi.',521,10.5)
table([37,273,415,556],157,[
    ['Özellik','Hedef','Kaynak','STEP'],
    ['Geçerli katı (adet)','1',str(a["count"]),str(b["count"])],
    ['Sınır kutusu (mm)','150 × 150 × 12',sizes(a),sizes(b)],
    ['Hacim (mm³)','234 707.0',num(a["volume"],4),num(b["volume"],4)],
    ['Kalınlıklar (mm)','7 / 9 / 11 / 12',depths(a),depths(b)],
    ['Uzun eğik kenar (mm)','123.8',num(a['diagonal'][0][0],4),num(b['diagonal'][0][0],4)],
    ['Kısa eğik kenar (mm)','68.6',num(a['diagonal'][1][0],4),num(b['diagonal'][1][0],4)]],22.7,9.6)
t(37,327,'Bağımsız kaynak kontrolü',15,'b')
g=a["diagonal"]
body(37,348,f'Model yatay ve düşey ölçülerle kuruldu. Paftaya göre iki eğik kenarın boy farkları +{g[0][0]-123.8:.4f} mm ve +{g[1][0]-68.6:.4f} mm. Her iki fark da ±0.10 mm sınırının içinde. STEP aktarımında izin verilen fark boyutlar için ±0.01 mm, hacim için ±%0.1 olarak alındı.',520,10.2)
t(37,413,'Alan ve hacim dengesi',15,'b')
rows=[['Kot (mm)','Bölgeler','İzdüşüm (mm²)','Katkı (mm³)']]
for label,group in [('0','ABC'),('+2','D'),('+4','EF'),('+5','GH')]:
    rows.append([label,' + '.join(group),num(sum(b['area'][k] for k in group),1),num(sum(b['area'][k]*b['interval'][k][1] for k in group),1)])
rows.append(['Toplam','A–H','22 500.0',num(b['volume'],1)])
table([37,227,397,556],437,rows,19.2,9.6)
t(37,566,'Alt köşede 0.001 mm düzeltme',14,'b')
body(37,587,'Sol şeritle eğik bant (31, 0) noktasında buluştuğunda tek dik kenarı dört yüz paylaştı. Bant ucunu X = 31.001 mm düzleminde kırparak bu teması giderdik. Taban dolu kaldı. Hacim yaklaşık 0.00000231 mm³ azaldı. Geri okunan katıda 65 kenarın her birini iki yüz paylaşıyor.',521,10.2)
rule(633)
t(37,659,'Üretimden önce ilan sahibinin teyit etmesi gerekenler',14,'b',brick)
body(37,680,'İç yerleşim fotoğraftan tahmin edilmiş ve tam milimetreye yuvarlanmıştır. İç ölçüler, köşe birleşimi, 7–12 mm aralığının referansı, arka yüz ve gövde kalınlığı teyit bekliyor. Ayrıca kenar profili, radyüsler, kalıptan çıkma açısı, sır kalınlığı, pişme payları ve üretim toleransları belirlenmelidir.',521,10.2)
t(37,746,'R1 yalnızca Rev C nominal geometrisini doğrular. Kalıp ve seri üretim onayı içermez.',10,'b')
t(37,775,'Parametrik kaynak     seramik-karo-r1.py                      Teslim dosyası     seramik-karo-r1.step',9,'r',slate)
c.showPage()
c.save()

