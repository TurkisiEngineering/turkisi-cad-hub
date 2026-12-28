"""Teknik hareket ve patlatılmış görünüşler. Birim dönüşümü pose.py."""
from cinema import *
from scipy.spatial import cKDTree
from PIL import ImageDraw
from math import sin,cos,pi
JOBS=[
 ('govde','Isı ve haberleşme','Görev gövdesi','Antenin iki ekseni  •  Ayrılabilir paneller',('body',),[0,0,.96],[3.45,-4.02,2.76],32),
 ('denge','Denge aktarımı','Rocker-bogie','İki rocker  •  Ters bağlı diferansiyel',('mobility','wheels'),[0,0,.58],[3.25,5.5,1.92],32),
 ('teker','Petek kesiti','Havasız teker','İki NiTi levha  •  40 hücre / levha',('wheels','mobility'),[1.1,1.11,.3],[1.57,2.2,.53],35),
 ('direk','Çevre taraması','Stereo ve LiDAR','90° açılma  •  Pan ve eğim',('mast',),[.25,.33,1.7],[1.68,-1.84,2.36],37),
 ('kol','Temas dizisi','Beş eksen','Takım ucu  •  Mineral örneği',('arm',),[1.88,-.07,.75],[2.61,-3.38,1.91],35),
 ('ucus','Uçuşa hazırlık','Çift rotor','Kalkan  •  Askı  •  Karşı dönüş',('drone',),[0,0,.30],[.76,-2.03,1.09],30),
 ('askı','Taşıma ve indirme','Sky Crane','Üç tambur  •  Sekiz motor',('sky',),[0,0,2.04],[4.25,-5.42,4.41],34),
 ('montaj','Görev konumu','KIZILİZ','Yedi alt sistem  •  Birleşim sırası',(),[0,0,1.28],[4.7,-6.17,3.29],32)]
def zoom(p,t,a):return (np.array(p)-t)*a+t
class Lab:
    def __init__(self,w=1280,h=720):
        self.k=K();self.r=Renderer(self.k,w,h,2048);self.w=w;self.h=h;self.scale=w/1280
        self.arm=data('arm')['frames'];self.road=data('terrain')['frames']
        self.flex=data('flex');self.dt=cKDTree(np.array(self.flex['nodes']))
        self.all=model_buf(self.k)
        self.meta=[];i=0
        for p,t in self.k.geometry():
            j=i+len(t)*3;self.meta.append((p,self.all[i:j]));i=j
    def setup(self,n,explode):
        id,a,b,u,sys,target,eye,fov=JOBS[n]
        self.n=n;self.ex=explode;self.id=id
        self.center=np.array(target);self.eye=np.array(eye);self.fov=fov
        if n==4 and explode:
            self.center=np.array([1.16,0.,.9]);self.eye=np.array([3.50,-1.43,1.25]);self.fov=30
        if n in (0,1,4,6,7):self.fov-=5
        xyz=[];off=[]
        for idx,(p,v) in enumerate(self.meta):
            g=p['group']
            if sys and p['sys'] not in sys:continue
            if n==2 and g!='WL0':continue
            v=v.copy()
            center=np.array(p['T'])[:3,3]*.001
            if explode:
                dv=(center-self.center)*.69
                # Göbekte eş eksenli parçaları mil boyunca ayır.
                if n==2:
                    dv=(center-self.center)*.38
                    dv[1]+=np.sign(center[1]-1.11)*(.1+abs(center[1]-1.11)*1.05)
                    if 'kuşak' in p['name']:dv[1]=-.39
                    if 'burcu' in p['name']:dv[1]+=.12
                if n==7:
                    dv={'body':[0,0,.15],'sky':[0,0,1.7],'drone':[0,0,-.74],'arm':[.98,0,.34],'mast':[0,1.43,.62],'mobility':[0,.63*np.sign(center[1]),0],'wheels':[0,1.24*np.sign(center[1]),0]}[p['sys']]
                e=np.broadcast_to(dv,v[:,:3].shape)
            elif n==2:
                xz=v[:,[0,2]]*1000-[1100,300]
                ix=self.dt.query(xz)[1]
                e=np.zeros_like(v[:,:3])
                factor=np.clip((np.linalg.norm(xz,axis=1)-147)/6,0,1)
                e[:,[0,2]]=np.array(self.flex['rock'])[ix]*self.flex['scale']*.001*factor[:,None]
            else:e=np.zeros_like(v[:,:3])
            if n==6 and g=='LINES' and not explode and 'halat' in p['name'].lower() or (n==6 and 'göbek hattı' in p['name'].lower() and g=='LINES' and not explode):
                e[:,2]=np.clip((v[:,2]-1.25)/.52,0,1)*7.
            xyz.append(v);off.append(e)
        self.r.setscene(np.vstack(xyz),np.vstack(off))
    def frame(self,t):
        n=self.n;k=self.k;w=self.w;h=self.h;r=self.r
        id,s,title,sub=JOBS[n][:4];c=self.center.copy();eye=self.eye.copy()
        q={};base=tr();r.sep=0
        val='';a=smooth(t)
        if self.ex:
            r.sep=f=smooth(min(t/.59,(1-t)/.27))
            if n==7:q['MAST']=-90
            val='Açılım     %'+str(round(100*f))
            eye=zoom(eye,c,1.07+(.59 if n in [2,7] else .41)*f)
            if n==7:c[2]+=.43*f;eye[2]+=.43*f
        elif n==0:
            q={'HGA_AZ':-96*sin(t*2*pi),'HGA_EL':48*sin(t*pi)}
            val='Azimut    %+.1f°'%q['HGA_AZ']
        elif n==1:
            q,base=k.road(frameat(self.road,t,1));base[0,3]=0
            val='Sol    %+.1f°     Sağ    %+.1f°'%(q['L'],q['R'])
        elif n==2:
            r.sep=sin(t*pi)**2
            sub='Kaya teması  •  Deformasyon ×'+str(self.flex['scale'])
            val='%.0f N    /    %.3f mm'%(619*r.sep,.0691*r.sep)
        elif n==3:
            q={'MAST':-90+90*smooth(t*2.4),'PAN':-85*sin(2*pi*max(0,t-.42)/.62),'TILT':25*sin(4*pi*max(0,t-.42))}
            val='Katlama    %+.1f°'%q['MAST']
        elif n==4:
            f=frameat(self.arm,t,1);q=k.arm(f)
            val='Uç kotu    %.0f mm'%f['tip'][2]
        elif n==5:
            u=smooth((t-.24)/.34);spin=max(0,t-.6)*2800
            q={'SHIELD':245*smooth(t*5),'UAV':295*u,'ROT1':spin,'ROT2':-spin,'R1A':2.7*sin(5*pi*max(0,t-.6))}
            val='Askı    %.0f mm'%q['UAV'] if t<.6 else 'Hatve    %+.2f°'%q['R1A']
            sub='Kalkan  •  İndirme  •  Çıkış sonrası düşük devir'
        elif n==6:
            q={'SKY':7000*a,**{'DR'+str(i):5347.606*a for i in range(3)}}
            r.sep=a;c[2]+=3.65*a;eye[2]+=3.65*a;eye=zoom(eye,c,1+1.82*a)
            val='Açılan hat    %.2f m'%(a*7)
        else:
            q={'MAST':-90+90*smooth((t-.51)*2.04),'SKY':7000*smooth(t*2),'LIFT':100*(1-smooth(t*3))}
            val='Kızak    %d mm'%round(q['LIFT'])
        pose=k.pose(q,base)
        if n==5 and not self.ex:
            if t>.22:pose.pop('SHIELD',None)
            if t>.60:pose.pop('BODY',None)
        if n==7 and not self.ex:pose.pop('LINES',None)
        eye=transform(eye,rot(Z,(-9+22*t) if not self.ex else 40*t-20,c))
        eye=zoom(eye,c,1.13)
        im=r.render(pose,eye,c,self.fov,span=5.7 if n!=2 else 1.5,tm=t)
        d=ImageDraw.Draw(im)
        if n==6 and not self.ex:
            for x,y in [(.76,-.62),(.76,.62),(-.85,0)]:
                def uv(z):
                    a=r.vp@np.array([x,y,z,1]);return (int((.5+.5*a[0]/a[3])*w),int((.5-.5*a[1]/a[3])*h))
                d.line([uv(1.21),uv(1.83+7*r.sep)],fill='#d6b57e',width=1)
        def label(x,y,v,size,col='#ebf2f3',anchor='la',b=False):
            d.text((x*w/1280,y*h/720),v,fill=col,font=font(size*self.scale,b),anchor=anchor,stroke_width=1,stroke_fill='#14212a')
        label(40,27,'TÜRKİŞİ   /   KIZILİZ      +      %02d'%(n+1),17,'#ff946a',b=True)
        label(40,55,title,33,b=True)
        label(1240,30,'PATLATILMIŞ MONTAJ' if self.ex else s.upper(),19,'#a2e4dc','ra',True)
        label(40,654,('Parçalar arası mesafeler gösterim amaçlıdır' if self.ex else sub),19)
        label(1240,651,val,22,'#a2e4dc','ra',True)
        d.rectangle([w*.033,h*.954,w*(.033+.934*t),h*.959],fill='#ff8055')
        return im
if __name__=='__main__':
    proof='proof' in sys.argv
    lab=Lab(640,360) if proof else Lab()
    sheet=Image.new('RGB',(1600,900))
    if not proof:
        enc=Encoder('Mekanizmalar.mp4',1280,720,20);exp=Encoder('Patlatilmis.mp4',1280,720,20)
    for n in range(8):
        for p in [False,True]:
            lab.setup(n,p)
            if proof:
                j=n+8*p
                sheet.paste(lab.frame(.62 if p else .55).resize((400,225)),(400*(j%4),225*(j//4)))
                continue
            m=100 if p else 160
            print(n,p,flush=True)
            for i in range(m):
                im=lab.frame(i/(m-1));(exp if p else enc).add(im)
                if p and i==59:im.save(ROOT/'gorsel'/('patlatma_%02d.png'%(n+1)))
    if proof:sheet.save(ROOT/'kontrol'/'tech.jpg',quality=93)
    else:enc.finish();exp.finish()

