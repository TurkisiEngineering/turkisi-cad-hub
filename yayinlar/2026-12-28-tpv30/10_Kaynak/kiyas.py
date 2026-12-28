from PIL import Image,ImageDraw,ImageFont
I=Image.new('RGB',(1500,850),'#102531')
d=ImageDraw.Draw(I)
def t(x,y,s,size=32,col='#e6f2f4',bold=False):
 d.text((x,y),s,col,font=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if bold else '')+'.ttf',size))
a='#32dac4'
t(72,52,'TÜRKİŞİ   /   ENGINEERING                                      TPV30      +      ARAŞTIRMA     04 — 06',26,a,True)
t(69,110,'Küçük çaplı ekstrüderlerde tahrik gücü',57,bold=True)
t(72,208,'Katalog kıyası      •      Ø30–31,75 mm      •      kW',32)
for i,(name,kw,region) in enumerate([('Toyo Seiki   ER-1',3.7,'Japonya'),('Pin Ying   PST30',3.73,'Tayvan'),('GÖTTFERT   X-trude 300',5.18,'Almanya'),('B&E   SJ30/25',5.5,'Çin'),('Davis-Standard   HPE-125A',5.59,'ABD')]):
 y=302+i*76
 t(72,y,name,29); t(494,y,region,26,'#92aab8')
 d.rounded_rectangle((680,y+9,680+109*kw,y+35),radius=7,fill=a if i==0 else '#5398ad')
 t(1320,y-5,str(kw).replace('.',','),33,bold=True)
d.line((72,717,1420,717),fill='#497783',width=2)
t(72,749,'Nominal güçler farklı uygulamalara aittir. TPV debisi ancak aynı reçine ve kalıpla karşılaştırılabilir.',27)
I.save('09_Gorsel/01_Katalog.png')
