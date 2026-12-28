"""R03 ve R06 üzerindeki ön hesaplar. Görüşme için tasarım aralığı."""
from PIL import Image,ImageDraw,ImageFont
import math
im=Image.new('RGB',(1600,900),'#101a22')
d=ImageDraw.Draw(im)
teal='#7ae0d2'; rust='#ff8756'; pale='#e5eceb'; muted='#a3b8c5'
def txt(x,y,s,size,c=pale,b=False):
    d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',size),fill=c)
txt(66,42,'TÜRKİŞİ ENGINEERING     /     KIZILİZ                                       ARAŞTIRMA     03   +   06',26,rust,True)
txt(64,110,'İniş ile uçuşun iki farklı sınırı',62,pale,True)
for col in [0,1]:
    x0=136+col*762
    txt(x0-70,240,['İniş motoru başına itki   /   N','Bağıl ideal askı gücü   /   %'][col],34,pale,True)
    x=lambda i:x0+575*i
    y=lambda j:655-275*j
    for j in range(5):
        h=y(j/4)
        d.line((x(0),h,x(1),h),'#344651',2)
        txt(x(0)-61,h-18,str((84+j*7) if col else 400*j),21,muted)
    for i in range(5):txt(x(i/4)-19,666,(('%.0f'%(12+2*i)) if col else str(i*400)),21,muted)
    if not col:
        for n,c in [(4,rust),(8,teal)]:
            f=lambda i:1600*i*3.71/(n*math.cos(math.radians(15)))/1600
            d.line((x(0),y(0),x(1),y(f(1))),c,6)
            txt(x(1)+10,y(f(1))-24,str(n)+'×',24,c,True)
            i=400*n*math.cos(math.radians(15))/3.71/1600
            d.ellipse((x(i)-8,y(.25)-8,x(i)+8,y(.25)+8),fill=pale)
        txt(x(0),310,'400 N alt sınırı    •    15° varsayımı',24,muted)
    else:
        d.line([(x(i/200),y(((14.5/(12+8*i/200))**.5*100-84)/28)) for i in range(201)],teal,6)
        txt(x(0),310,'14,5 g/m³ referansı    •    sabit itki',24,muted)
    txt(x(0),710,['Taşınan toplam kütle  /  kg','Atmosfer yoğunluğu  /  g/m³'][col],24,pale)
d.line((70,788,1530,788),'#3c5360',2)
txt(70,813,'Ön hesap    /    Düşey hız sabit. Rotor profili, kayıplar ve itki geçişleri ayrıca incelenecek.',26,muted)
im.save('gorsel/01_arastirma.png')

