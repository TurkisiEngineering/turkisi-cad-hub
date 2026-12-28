"""SARMAL. 2D playback of contact.py results, not a transient solver. No audio.
Run: python 08_Kod/hug.py [--poster]  (Pillow, numpy, imageio-ffmpeg).
"""
import json, math, sys, subprocess
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

root=Path(__file__).resolve().parents[1]
out=root/'06_Studio'
out.mkdir(exist_ok=True)
case=next(c for c in json.loads((root/'04_Analiz/poses.json').read_text(encoding='utf-8'))['cases']
          if (c['w'],c['d'],c['dx'])==(330,300,40))
frames=case['frames']
data={k:np.array([fr[k] for fr in frames]) for k in ['s','T','FL','FR','pullL','pullR','L','R','qL','qR']}
n=len(frames)-1
assert np.allclose(data['s']*2,data['pullL']+data['pullR'],atol=1e-4)
assert frames[0]['T']==0 and np.allclose(data['T'],np.linspace(0,8,n+1))
W,H,FPS,SEC=1920,1080,24,12
paper='#F5F1E8'; petrol='#103D41'; green='#286761'; amber='#CE663B'; orange='#FFB276'; white='#FAF7ED'
cloud='#BCD1CA'; muted='#95B7B0'; gold='#F4C380'; sea='#74D7C3'; ink='#143B3F'; faint='#CFD7C9'
fontdir=Path('C:/Windows/Fonts')
@lru_cache(None)
def font(sz,f):
    name={'b':'segoeuib','r':'segoeui','m':'consola','l':'segoeuil','s':'seguisb'}[f]
    return ImageFont.truetype(str(fontdir/(name+'.ttf')),sz)
def label(x,y,t,sz=23,col=ink,f='r',a='lm'):
    d.text((x,y),t,fill=col,font=font(sz,f),anchor=a)
def fmt(x,n=2):return ('%.*f'%(n,x)).replace('.',',')
def line(coords,color,width=1):
    d.line(coords,fill=color,width=width,joint='curve')
def disc(x,y,r,fill,stroke=None,w=1):
    d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=stroke,width=w)
def stroke(x,y,u,v,c,w=1):
    line([(x,y),(u,v)],c,w)
def P(x,y):return (round(574+1.2*x),round(390+1.2*y))
def mp(A):return list(map(tuple,np.rint(A*1.2+[574,390]).astype(int).tolist()))
def arc(x,y,r,a,b,num=24):
    t=np.deg2rad(np.linspace(a,b,num))
    return np.stack((x+r*np.cos(t),y+r*np.sin(t)),axis=-1)
def wheel(x,y,r=18,angle=None):
    a,b=P(x,y)
    disc(a+2,b+4,r*1.2+3,'#082E32')
    disc(a,b,r*1.2+2,'#8FAEAA',white,2)
    disc(a,b,r*1.2-3,'#3C7674',petrol,1)
    if angle is not None:
        for h in (0,120,240):
            t=math.radians(h+angle)
            disc(a+11*math.cos(t),b+11*math.sin(t),3,orange if h==0 else cloud)
    disc(a,b,7,white,ink,2);disc(a,b,2,green)
def profile(fr,side):
    # Reconstruct each cell around numerically integrated nodes with a cubic Hermite interpolant.
    A=fr[side]
    ang=np.r_[0,np.cumsum(np.deg2rad(fr['q'+side]))]*(1 if side=='R' else -1)
    V=36*np.c_[-np.sin(ang),np.cos(ang)]
    u=np.linspace(0,12,12*12+1)
    j=np.minimum(11,u.astype(int));t=(u-j)[:,None]
    C=A[j]+(3*t**2-2*t**3)*(A[j+1]-A[j])+t*(1-t)*((1-t)*V[j]-t*V[j+1])
    a=ang[j]+(ang[j+1]-ang[j])*t[:,0]
    N=np.c_[np.cos(a),np.sin(a)]
    return C,N
def arm(fr,side):
    C,N=profile(fr,side)
    sg=1 if side=='L' else -1
    color='#327C74' if side=='L' else '#BA532C'
    def strip(lo,hi,c,off=(0,0)):
        d.polygon(mp(np.vstack((C+N*lo,(C+N*hi)[::-1]))+off),c)
    end=C[-1]
    for off,r,c in [((2,5),48,'#D3D6CB'),((0,0),48,'#A7B5A9'),((0,0),46.5,'#E9DFCB'),((0,0),43,'#FAF5EA')]:
        strip(-r,r,c,off); disc(*P(*(end+off)),1.2*r,c)
    # Each cell has two bellows folds at 18 mm pitch, diameter 66-86.
    strip(-33,33,'#CABDA4')
    for j in range(0,len(C)-1,6):
        for k,r,c in [(0,43,'#9A9484'),(.7,42,'#EDDCC1'),(2,38,'#FFF9EB')]:
            # Local frustum shoulders and rounded highlights.
            q=C[j:j+7];v=N[j:j+7]
            rads=np.array([32,35,r,r,r,35,32])[:,None]
            if k:
                q=q+(np.c_[-v[:,1],v[:,0]])*k
            d.polygon(mp(np.vstack((q+v*rads,(q-v*rads)[::-1]))),c)
    strip(-5,5,'#C9CBBE')
    line(mp(C),'#758783',2)
    for j in range(0,145,12):
        u=C[j]
        line(mp(np.array([u-33*N[j],u+33*N[j]])),color if j in (48,96) else '#9F9888',4 if j in (48,96) else 2)
        disc(*P(*u),3,white,green,1)
    # Soft cap and the projected tendon path.
    disc(*P(*end),39,'#FFF6E6','#DDD2BE',2)
    disc(*P(*end),29,color)
    label(*P(*end),'L' if side=='L' else 'R',25,white,'b','mm')
    wire=C+sg*22*N
    line(mp(wire),'#5A4231',6);line(mp(wire),'#EB8346',3)
    for p in wire[::12]:disc(*P(*p),4,'#FFDBA5','#885032',2)
def timecurve(t):
    q=np.clip(min((t-.65)/4.55,(11.35-t)/4.55),0.,1.)
    return .5-.5*math.cos(q*math.pi)
def sample(t):
    u=n*timecurve(t); j=min(int(u),n-1);h=u-j
    return {k:v[j]*(1-h)+v[j+1]*h for k,v in data.items()}
def stage(t,fr):
    if t<.65:return 'Açık konum','İki kol serbest.'
    if t>11.35:return 'Açık konum','Komut başlangıca döndü.'
    if t>6.8:return 'Geri açılma','Aynı denge pozları ters sırada gösteriliyor.'
    if t>=5.2:return 'Bekleme','Ortak tel gerilimi sabit tutuluyor.'
    if fr['FL']>0:return 'İki taraflı temas','Sol ve sağ kol farklı miktarda bükülüyor.'
    if fr['FR']>0:return 'Önce sağ kol','Sağ taraf temas etti. Sol kol hâlâ ilerliyor.'
    return 'Yaklaşma','Her iki kolun teli aynı makaradan geçiyor.'
def plotx(t):return 1196+(1830-1196)*t/SEC
def makebase():
    global d
    im=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(im)
    d.rectangle((1118,0,1919,1079),fill=petrol)
    for x in range(46,1090,24):
        for y in range(112,1005,24):disc(x,y,1,'#D7DACE')
    for k in range(3):
        d.arc((49+9*k,31+9*k,113-9*k,95-9*k),14,307,fill=amber,width=4)
    label(135,58,'S A R M A L',35,ink,'b')
    label(1060,60,'ÜSTTEN KESİT   /   01',22,green,'m','rm')
    stroke(54,105,1064,105,faint,2)
    # Transparent drive chamber and static guides.
    d.rounded_rectangle((*P(-340,-211),*P(340,10)),radius=54,fill='#C6CABC')
    d.rounded_rectangle((*P(-340,-215),*P(340,6)),radius=54,fill=ink)
    d.rounded_rectangle((*P(-334,-209),*P(334,0)),radius=49,fill='#285653')
    d.rounded_rectangle((*P(-192,-16),*P(192,35)),radius=22,fill='#D8C7AC',outline=ink,width=2)
    d.rounded_rectangle((*P(-110,-195),*P(110,-25)),radius=25,fill=petrol)
    for side in (-1,1):
        for x,y in [(308,-181),(308,-27),(135,-181)]:disc(*P(side*x,y),5,'#729A8F',petrol,1)
        for x,y in [(36,-54),(235,-18)]:wheel(side*x,y)
        d.rounded_rectangle((*P(275*side-46,1),*P(275*side+46,23)),radius=10,fill='#738F83',outline=white,width=2)
    label(240,222,'01    Tambur',24,white,'s')
    label(240,258,'R 15 mm',21,cloud,'m')
    stroke(418,220,505,220,muted,1);stroke(505,220,533,197,muted,1)
    label(732,220,'02    Yüzer makara',24,white,'s')
    label(732,256,'R 18 mm',21,cloud,'m')
    stroke(668,286,714,251,muted,1)
    for y in range(251,333,10):stroke(576,y,576,y+4,muted)
    # Different shades identify the model and the physical case.
    h=case['d']/2;w=case['w']/2;xc=case['dx'];yc=case.get('ybase',35)+h
    x,y=P(xc,yc)
    d.ellipse((*P(xc-w,yc-h),*P(xc+w,yc+h)),fill='#DFE8DC',outline='#609187',width=2)
    for b in (5,9):
        d.ellipse((*P(xc-w+b,yc-h+b),*P(xc+w-b,yc+h-b)),outline='#C7D9CB',width=1)
    for i in range(455,766,14):stroke(x,i,x,i+6,'#B8D3C4')
    d.rectangle((x-115,y-73,x+115,y+66),fill='#DFE8DC')
    label(x,y-45,'TEST MANKENİ',20,green,'s','mm')
    label(x,y,'330 × 300',32,ink,'b','mm')
    label(x,y+44,'+40 mm  →',24,green,'m','mm')
    stroke(x-124,y+87,x+124,y+87,'#76A396',1)
    label(x,y+111,'ölçüler mm',18,green,'r','mm')
    stroke(54,1006,1064,1006,faint,2)
    for a,c,s in [(57,amber,'Çekme teli'),(302,'#758783','Yay omurga'),(553,green,'Sol kol'),(736,'#BA532C','Sağ kol')]:
        stroke(a,1039,a+35,1039,c,5);label(a+48,1039,s,21,ink,'s')
    label(1061,1039,'2B',22,green,'m','rm')
    label(1187,69,'TEK MOTOR   /   ASİMETRİK TEMAS',22,orange,'m')
    for y in [222,404,563,895]:stroke(1187,y,1843,y,'#3E6563',2)
    for x,title in [(1187,'Ortak gerilim'),(1540,'Makara stroku')]:label(x,266,title,24,cloud,'r')
    for x,title,c in [(1187,'L   Sol tel çekişi',sea),(1540,'R   Sağ tel çekişi',orange)]:
        label(x,448,title,23,c,'s')
    label(1187,611,'Toplam normal yük',27,white,'s')
    for x,c,tt in [(1189,sea,'L'),(1538,orange,'R')]:
        disc(x+9,668,7,c)
        label(x+28,668,tt,23,c,'s')
    for i in range(0,13,3):
        x=plotx(i);stroke(x,708,x,819,'#365D5D')
        label(x,850,str(i)+' s',18,muted,'m','mm')
    for i,y in enumerate((819,767,715)):
        stroke(1196,y,1830,y,'#456D68')
        label(1180,y,fmt(i*.4,1),18,muted,'m','rm')
    label(1187,940,'Yarı statik model   /   33 denge konumu',23,white,'s')
    label(1187,984,'Süre ve ters oynatılan açılma temsilidir.',21,cloud)
    label(1187,1023,'İnsan kullanımı için doğrulanmadı.',21,cloud)
    return im
def ploty(y):return 819-y*130
base=makebase()
ts=np.linspace(0,12,289)
curve={k:[(plotx(t),ploty(sample(t)[k])) for t in ts] for k in ('FL','FR')}
def render(t):
    global d
    im=base.copy();d=ImageDraw.Draw(im)
    fr=sample(t);y=-82-fr['s']
    for k in (-1,1):stroke(*P(28*k,-82),*P(28*k,-116),'#5D857D',4)
    wheel(0,y,angle=(fr['pullL']-fr['pullR'])/36*180/math.pi)
    wheel(-15,-168,15,-fr['s']/15*180/math.pi)
    # The drive pulls the axle toward -Y via its rear yoke.
    x0,y0=P(0,y)
    stroke(*P(0,-168),*P(0,y-26),orange,4)
    for k in (-1,1):
        a=np.vstack(([[253,10]],arc(235,-18,18,0,-90),arc(36,-54,18,90,180),arc(0,y,18,0,-90)))
        a[:,0]*=k
        line(mp(a),'#643E2D',7);line(mp(a),orange,4)
    d.rounded_rectangle((x0-6,y0-32,x0+6,y0+6),radius=6,fill='#91B1A7',outline=white)
    disc(x0,y0,4,ink)
    for side in ('L','R'):arm(fr,side)
    title,sub=stage(t,fr)
    label(1185,127,title,44,white,'b')
    label(1846,132,fmt(t,1)+' s',25,orange,'m','rm')
    label(1188,185,sub,23,cloud,'r')
    for x,y,key,unit,col,sz in [(1187,337,'T','N',white,57),(1540,337,'s','mm',white,57),
                                (1187,503,'pullL','mm',sea,43),(1540,503,'pullR','mm',orange,43)]:
        label(x,y,fmt(fr[key],2),sz,col,'s')
        label(x+round(d.textlength(fmt(fr[key],2),font=font(sz,'s')))+12,y+9,unit,24,col,'r')
    for x,key,c in ((1255,'FL',sea),(1603,'FR',orange)):
        label(x,668,fmt(fr[key],3)+' N',26,c,'m')
        pts=curve[key];line(pts,'#48766F' if key=='FL' else '#836D53',2)
        tail=(plotx(t),ploty(fr[key]))
        line(pts[:int(t*24)+1]+[tail],c,4)
        disc(*tail,6,c,petrol,1)
    stroke(plotx(t),708,plotx(t),819,white,1)
    return im
if __name__=='__main__':
    render(5.85).save(out/'Sarilma.jpg',quality=96,subsampling=0)
    if '--poster' not in sys.argv:
        cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
             '-s','1920x1080','-r',str(FPS),'-i','-','-an','-vcodec','libx264','-threads','2','-preset','veryfast','-tune','zerolatency','-crf','16',
             '-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Sarilma.mp4')]
        p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        for i in range(SEC*FPS):
            img=render(i/FPS)
            for y in range(0,H,60):
                p.stdin.write(img.crop((0,y,W,y+60)).tobytes())
            img.close()
        p.stdin.close()
        if p.wait(): raise RuntimeError('ffmpeg failed')
