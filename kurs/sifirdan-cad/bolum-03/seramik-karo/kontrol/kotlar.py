"""Canlı anlatım için yazılı girdiler ve analitik beklentiler."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
img=Image.new("RGB",(1600,900),"#FCFAF5")
d=ImageDraw.Draw(img)
ink="#1D3439"
accent="#9E4525"
def t(x,y,label,s=30,color=ink,bold=False):
    f=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if bold else '')+'.ttf',s)
    d.text((x,y),label,fill=color,font=f,anchor="lt")
def hr(x,y,end,color="#B7B7AC",w=2):
    d.line([(x,y),(end,y)],fill=color,width=w)
t(75,56,"SERAMİK KARO     /     REV C                                  KAYNAK OKUMASI     •     R1",24,accent,True)
t(72,116,"Kabartma kotlarını nasıl okuyacağız?",62,ink,True)
cols=[("İlanda kesin","150 × 150 mm dış sınır","7–12 mm kalınlık","3B STEP teslimi"),
      ("Paftada tahminî","Alt sıra    31 + 69 + 50","Sağ sıra   47 + 37 + 39 + 27","İç ölçüler tam mm’ye yuvarlı"),
      ("Ders kabulü","Arka düzlem   Z = 0","Keskin kenar, düşey duvar","En ince 7, en kalın 12 mm")]
for i,col in enumerate(cols):
    x=76+i*490
    hr(x,226,x+450,accent,4)
    for j,txt in enumerate(col): t(x,260+56*j,txt,35 if not j else 29,accent if not j else ink,not j)
hr(76,490,1524)
t(75,524,"0 kotu en alçak görünen ön yüzü gösterir. Bu bölgeler doludur.",33,ink,True)
t(75,622,"Pafta kotu",29)
t(75,703,"Arkadan hedef",29)
for i,(h,z) in enumerate(zip(["0","+2","+4","+5"],[7,9,11,12])):
    x=411+285*i
    t(x,615,h+" mm",34,ink,True)
    t(x,690,str(z)+" mm",50,accent,True)
    hr(x,763,x+240,["#E4C097","#D89255","#C56732","#9E4525"][i],10)
t(75,825,"CAD ÖNCESİ HESAP      /      8 bölge     •     22 500 mm² izdüşüm     •     234 707 mm³ beklenen hacim",25,ink,True)
img.save(Path(__file__).with_suffix('.png'))
