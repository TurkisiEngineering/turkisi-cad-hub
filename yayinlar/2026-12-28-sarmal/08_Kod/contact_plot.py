"""SARMAL planar contact figure. Requires Python 3.12, Pillow, Segoe UI fonts."""
import json, math
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

D=Path(__file__).resolve().parents[1]/'04_Analiz'
cases=json.loads((D/'poses.json').read_text(encoding='utf-8'))['cases']
nominal=next(c for c in cases if (c['w'],c['d'],c['dx'])==(330,300,40))
fr=nominal['frames']
counts=Counter(c['state'] for c in cases)
print(counts)
bg='#F6F3ED'; ink='#0B373D'; mute='#486669'; teal='#0C7773'; coral='#BE512F'; rule='#C8D3CE'; brick='#AC4934'
sheet=Image.new('RGB',(3600,2290),bg); canvas=ImageDraw.Draw(sheet)
def txt(x,y,t,size=22,col=ink,b=False,anchor='la'):
    font=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',size*2)
    canvas.text((2*x,2*y),str(t),font=font,fill=col,anchor=anchor)
def line(points,col=ink,w=2):
    canvas.line([(2*x,2*y) for x,y in points],fill=col,width=round(w*2),joint='curve')
def disc(x,y,r,col):
    canvas.ellipse((2*(x-r),2*(y-r),2*(x+r),2*(y+r)),fill=col)
def box(x0,y0,x1,y1,col):
    canvas.rectangle((x0*2,y0*2,x1*2,y1*2),fill=col)
def fmt(v,n=2):
    return f'{v:.{n}f}'.replace('.',',')
def pose(x,y,f):
    m=.79
    xy=lambda a,b:(x+a*m,y+b*m)
    canvas.ellipse([tuple(2*v for v in xy(a,b)) for a,b in [(-125,35),(205,335)]],fill='#E6DFD0',outline='#BAAD94',width=3)
    for side,color in [('L',teal),('R',coral)]:
        points=[xy(*p) for p in f[side]]
        line(points,color,96*m)
        for X,Y in points: disc(X,Y,48*m,color)
        line(points,'#FCF9F1',1.5)
        for X,Y in points:disc(X,Y,2.8,'#FCF9F1')
    box(x-250,y-46,x+250,y-3,ink)
    txt(x,y-25,'S  A  R  M  A  L',15,bg,True,'mm')
    txt(x+32,y+130,"330 × 300",25,ink,True,'mm')
    txt(x+32,y+167,"+40 mm",20,mute,False,'mm')
    txt(x-225,y+50,'L',17,'white',True,'mm');txt(x+225,y+50,'R',17,'white',True,'mm')
txt(70,33,'S A R M A L     /     04     HAREKET VE TEMAS',19,teal,True)
txt(1730,33,'MANKEN   •   SAYISAL MODEL',19,coral,True,'ra')
txt(66,65,'Bir kol önce değdiğinde',49,ink,True)
txt(1730,90,'Sabit gerilim adımları   /   Üstten görünüş',22,mute,False,'ra')
line([(70,147),(1730,147)],rule)
for x,label,v in [(330,'01    Açık',fr[0]),(900,'02    Sağ kol temasta',fr[12]),(1470,'03    İki kol temasta',fr[-1])]:
    txt(x-250,165,label,25,ink,True)
    txt(x+250,168,'T = '+fmt(v['T'],1)+' N',21,mute,False,'ra')
    pose(x,261,v)
    txt(x,674,'Tel çekişi    L   '+fmt(v['pullL'])+'     /     R   '+fmt(v['pullR'])+' mm',21,ink,True,'mm')
line([(70,708),(1730,708)],rule)
txt(70,725,'Koldaki toplam normal yük',25,ink,True)
txt(765,730,'L    Sol',19,teal,True,'ra'); txt(860,730,'R    Sağ',19,coral,True,'ra')
for v in [0,.2,.4,.6]:
    h=995-v*300
    line([(163,h),(855,h)],rule,1)
    txt(145,h,fmt(v,1)+' N',18,mute,False,'rm')
for v in [0,2,4,6,8]:
    txt(163+v*86.5,1009,str(v),18,mute,False,'ma')
for side,color in [('L',teal),('R',coral)]:
    pts=[(163+86.5*f['T'],995-300*f['F'+side]) for f in fr]
    line(pts,color,4)
    disc(*pts[-1],6,color)
    txt(870,pts[-1][1],fmt(fr[-1]['F'+side],3),18,color,True,'lm')
txt(505,1045,'Ortak tel gerilimi  /  N',18,mute,False,'mm')
txt(995,725,'27 gövde yerleşimi',25,ink,True)
for j,w in enumerate([260,330,420]):
    txt(1204+210*j,780,f'{w} mm',19,mute,True,'mm')
    for i,d in enumerate([190,240,300]):
        y=830+49*i
        txt(1085,y,f'{d} mm',18,mute,False,'rm')
        for n,dx in enumerate([-40,0,40]):
            x=1204+210*j+62*(n-1)
            state=next(c['state'] for c in cases if (c['w'],c['d'],c['dx'])==(w,d,dx))
            color={'iki_yan':teal,'tek_yan':'#D9A441','temassiz':'#DDD9D0','giris_engelli':brick}[state]
            box(x-28,y-21,x+28,y+20,color)
            txt(x,y,['−40','0','+40'][n],16,'white' if state in ['iki_yan','giris_engelli'] else ink,True,'mm')
for j,(kind,label,col) in enumerate([('iki_yan','İki yan',teal),('tek_yan','Tek yan','#D9A441'),('temassiz','Temassız','#DDD9D0'),('giris_engelli','Giriş engelli',brick)]):
    x=994+171*j
    disc(x+9,983,8,col);txt(x+26,983,f'{label}  {counts[kind]}',18,ink,False,'lm')
txt(995,1020,'Sütunlar en, satırlar derinlik, hücreler yanal kaçıklık (mm).',19,mute)
line([(70,1070),(1730,1070)],rule)
txt(70,1086,'Kılıf yarıçapı 48 mm    /    Sürtünmesiz, düzlemsel, yarı statik çözüm    /    Basınç ve insan güvenliği doğrulanmadı.',20,mute)
sheet.resize((1800,1145),Image.Resampling.LANCZOS).save(D/'Temas.png')
