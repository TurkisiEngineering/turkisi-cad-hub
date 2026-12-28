from cinema import *
from PIL import ImageFilter
import math,sys
shots=[(0,'01','K I Z I L İ Z','TÜRKİŞİ ENGINEERING     /     MARS'),(6,'02','Atmosfere giriş','ISI KALKANI   /   PARAŞÜT'),(15,'03','Arka kabuk ayrılıyor','KADEMENİN SERBEST KALMASI'),(17.8,'04','Motorlu alçalma','8 MOTOR   /   FRENLEME'),(21,'05','Askıya geçiş','3 YÜK HATTI   /   7 m AÇILIM'),(28,'06','Altı teker teması','100 mm KIZAK   /   YÜK AKTARIMI'),(34,'07','Uzaklaşma','ASKI SERBEST   /   SAPMA MANEVRASI'),(40,'08','Gözlem direği','KATLAMA MAFSALI   /   90°'),(46,'09','Yüzey taraması','STEREO   +   LİDAR'),(51,'10','Çapraz engel','DÖRT KAYA   /   5 m İZ'),(62,'11','Mineral damarı','BEŞ EKSEN   /   RAMAN VE ÖRNEKLEME'),(73,'12','Karın altı istasyon','KALKAN   /   İNDİRME   /   ÇIKIŞ'),(84,'13','Öncü uçuşu','2,242 kg   /   44 s   /   KOŞULLU UÇUŞ'),(98,'14','Yeni izler','TÜRKİŞİ ENGINEERING     /     KIZILİZ')]
class Cut(Movie):
    def image(self,t):
        shot=list(self.shot(t))
        pose,eye,target,fov,mars,_,span,fog,o,sun=shot
        if t<6:
            u=t/6;eye=[5.4-u*2,-15+u*4,-3.5+u*3];target=[-2.45+u*1.7,0,1.44];fov=33
        elif t<10:
            u=(t-6)/4;eye=[7.9-u*3,-8.55,-1.5];target=[0,0,1.42];fov=38
        elif t<15:
            eye=[35,-56+(t-10)*3,8];fov=49;target=[0,0,17.5];fog=.0038
        elif t<21:fog=.008
        elif t<28:fog=.011;fov=38
        elif 34<=t<40:
            u=(t-34)/6
            if u<.5:target=[0,0,4.85+u*6.3];eye=[-6,-19.8,1.5];fov=47;fog=.011
            else:
                s=u*2-1;target=[9.8*s,0,18.1+s*13];eye=[-11+14*s,-20,4+11*s];fov=31;fog=.013
        elif 51<=t<56.3:target[2]=.99;fov=31
        if 75.7<=t<78.5:eye=[7,6.9,1.22];target=[7.07,0,.94];fov=38
        elif 78.5<=t<80.92:eye=[10.69,-.48,.224];target=[9.17,0,.315]
        elif 80.92<=t<84:eye=[7.32,.7,.44];target=[9.41,0,.39]
        elif t>=98:eye[0]+=1.25;target[0]+=1.25
        im=self.r.render(pose,eye,target,fov,mars,t,span,fog,o,sun)
        s=self.w/1600;w=self.w;h=self.h
        lay=Image.new('RGBA',im.size);d=ImageDraw.Draw(lay)
        def projpt(x):
            q=self.r.vp@np.r_[x,1];return (round(w*(.5+.5*q[0]/q[3])),round(h*(.5-.5*q[1]/q[3])))
        if 46<t<51:
            g=pose['TILT'];p=transform(np.array([.756,.33,2.18]),g)
            pts=[]
            for a in np.linspace(-.15,.15,37):
                ray=g[:3,:3]@np.array([1,a,0]);point=p-ray*p[2]/ray[2]
                pts.append(projpt(point))
            d.polygon([projpt(p)]+pts,(61,255,245,37))
            d.line(pts,(158,255,245,234),max(1,int(4*s)))
            pt=pts[int((.5+.49*math.sin(t*27))*len(pts))]
            d.line((projpt(p),pt),(135,255,238,220),max(1,int(2*s)))
            for a,b in pts[::4]:d.ellipse((a-2,b-2,a+2,b+2),fill='#b6fff7')
        if 21<=t<28:
            for j in [63,64]:
                for a,b in ([(-.85,0),(.76,-.62),(.76,.62)] if j==63 else [(-.85,.1)]):
                    u=projpt(transform(np.array([a,b,0]),o[j]))
                    v=projpt(transform(np.array([a,b,1]),o[j]))
                    d.line([u,v],(49,34,29,198),max(1,int(s*1.55)))
        if 6<t<10:
            v=math.sin(math.pi*(t-6)/4)
            for j in range(34):
                a=j*.185+t*.8;x=2.46*math.cos(a);y=2.46*math.sin(a)
                if y>0:continue
                p=projpt(transform(np.array([x,y,.65]),o[68]))
                q=projpt(transform(np.array([x*1.4,y*1.4,2+1.8*(.5+.5*math.cos(35*t+j))]),o[68]))
                d.line([p,q],(255,107,29,int(187*v)),int(35*s))
            lay=lay.filter(ImageFilter.GaussianBlur(23*s));d=ImageDraw.Draw(lay)
        if 66.85<t<68.05:
            rng=np.random.default_rng(int(t*30))
            for i in range(30):
                x,y=projpt([7.485,-.094,.194])
                x+=rng.normal()*s*36;y+=rng.normal()*s*5
                d.ellipse([x-3,y-3,x+3,y+3],(202,141,91,149))
        if 68.64<=t<69.93:
            d.text((60*s,h-74*s),'Manyetik mikroörnek     /     4 mm uç     •     varsayımsal tutunma',font=font(24*s,True),fill='#fff6ea',stroke_width=2,stroke_fill='#1b2534')
        start,idx,name,sub=next(x for x in shots[::-1] if x[0]<=t)
        alpha=smooth((t-start)/.35)*smooth((start+(5.7 if idx in ('01','14') else 2.75)-t)/.5)
        if alpha>0:
            x=int(74*s);y=int(h-115*s)
            if idx=='01':y=int(.57*h)
            for j in range(int(180*s)):
                opacity=int(136*alpha*j/(180*s))
                d.line((0,h-180*s+j,w,h-180*s+j),(13,17,19,opacity))
            def txt(a,b,text,sz,col,bold=False):
                d.text((a,b),text,font=font(max(9,sz*s),bold),fill=(*col,int(255*alpha)),stroke_width=max(1,int(s)),stroke_fill=(12,16,21,int(alpha*80)))
            d.rectangle([x,y,x+4*s,y+64*s],fill=(255,109,50,int(255*alpha)))
            txt(x+19*s,y-10*s,name,46 if idx=='01' else 34,(255,252,246),True)
            txt(x+20*s,y+(49 if idx=='01' else 38)*s,sub,16,(244,226,206),True)
        if 6<t<98:
            d.text((w-68*s,41*s),idx+'   /   14',anchor='ra',font=font(max(10,17*s),True),fill=(255,255,249,208),stroke_width=1,stroke_fill=(16,25,31,72))
        im.paste(lay,(0,0),lay)
        f=min(smooth(t/.85),smooth((104-t)/1.35))
        if f<1:im=ImageEnhance.Brightness(im).enhance(f)
        return im
if __name__=='__main__':
    if 'proof' in sys.argv:
        m=Cut(640,360);im=Image.new('RGB',(1600,900))
        for j,t in enumerate([15.04,18.4,29,31.25,32.75,33.9,39.75,66.78,68.25,68.64,68.70,68.90,69.6,69.92,88,95]):
            im.paste(m.image(t).resize((400,225)),(400*(j%4),225*(j//4)))
        im.save(ROOT/'kontrol'/'cuts.jpg',quality=95)
    else:
        fps=24;m=Cut(1600,900)
        enc=Encoder('KIZILIZ_uzay.mp4',1600,900,fps)
        for i in range(104*fps):
            im=m.image(i/fps);enc.add(im)
            if i%120==36:
                print('frame',i,flush=True)
                im.resize((960,540)).save(ROOT/'kontrol'/'son.jpg',quality=92)
        enc.finish()


