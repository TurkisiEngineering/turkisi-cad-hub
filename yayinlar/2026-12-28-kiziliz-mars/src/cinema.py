from world import *
from PIL import ImageFont, ImageDraw, ImageEnhance
from functools import lru_cache
import av
def mix(a,b,u):return (1-u)*np.array(a)+u*np.array(b)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
def frameat(l,t,d):
    z=max(0,min(1,t/d))*(len(l)-1);i=int(z);a=l[i];b=l[min(i+1,len(l)-1)]
    return {k:mix(v,b[k],z-i) if type(v) in [float,int,list] else v for k,v in a.items()}
@lru_cache(None)
def font(size,b=False):
    return ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',int(size))
class Encoder:
    def __init__(self,name,w,h,fps):
        self.v=av.open(str(ROOT/'film'/name),'w')
        self.s=s=self.v.add_stream('libx264',rate=fps)
        s.width=w;s.height=h;s.pix_fmt='yuv420p';s.thread_count=4
        s.options={'crf':'16','preset':'veryfast'}
    def add(self,im):
        for pkt in self.s.encode(av.VideoFrame.from_image(im)):self.v.mux(pkt)
    def finish(self):
        for pkt in self.s.encode():self.v.mux(pkt)
        self.v.close()
X=[1,0,0];Y=[0,1,0];Z=[0,0,1]
class Movie:
    def __init__(self,w,h):
        self.w=w;self.h=h
        self.k=k=K(); self.r=Renderer(k,w,h,3072)
        from livery import graphics
        rng=np.random.default_rng(107)
        grains=[]
        for i in range(-8,9):
            for j in range(-8,9):
                x=.000216*(i+.5*(j%2));y=.000189*j
                if x*x+y*y<.0018**2 and rng.random()<.57:
                    grains.append(ball([1.160+x,-.221430922+y,.46260624],[.0001]*3,6,8))
        grain=buf(np.vstack(grains),'b55327',71,.93)
        self.r.setscene(np.vstack([model_buf(k),graphics(k),ground(),gear(),grain]))
        self.des=data('descent')['frames'];self.road=data('terrain')['frames'];self.arm=data('arm')['frames'];self.fly=data('flight')['frames']
        rpm=np.array([f['rpm'] for f in self.fly])
        self.phases=np.r_[0,np.cumsum((rpm[1:]+rpm[:-1])*.12)]
    def shot(self,t):
        k=self.k; q={};base=tr();extra={};eye=[4,-5,1];target=[0,0,1];fov=32;span=6
        o={i:tr(0,0,-10000) for i in range(63,72)};sun=[.65,-.84,.54];mars=1;fog=.024
        if t<15:
            o.update({a:tr(0,0,-6000) for a in [60,61,62]})
            o[68]=tr(0,0,-.8);o[69]=o[68];pose={}
            if t<6:
                u=t/6;mars=2;sun=[-.74,-.85,.35];target=[-1.55+1.8*u,0,.62];eye=[3-3*u,-12+2*u,2.65+u*1.5];fov=34
                o[68]=o[69]=rot(Y,24-15*u)@rot(Z,20*t)
            elif t<10:
                u=(t-6)/4;mars=2;target=[0,0,.3];eye=[7.9-2*u,-8,-1.6+u*2.5];fov=36
                o[68]=o[69]=rot(Y,15)@rot(Z,120+15*(t-6))
            else:
                u=(t-10)/5;target=[0,0,14-7*u];eye=[31-13*u,-49+10*u,4+8*u];fov=46
                o[70]=tr(0,0,34.34)@np.diag([.15+.85*smooth(u*4),.15+.85*smooth(u*4),1,1])
                o[68]=tr(0,0,-.8-21*max(0,u-.49)**2*4)
                if u>.49:
                    pose=k.pose({'MAST':-90,'LIFT':100})
            return pose,eye,target,fov,mars,t,span,fog,o,sun
        if t<40:
            if t<21:
                u=(t-15)/6;td=31.330163*u**.68
            elif t<28:
                u=(t-21)/7;td=31.330163+6*u
            elif t<34:
                u=(t-28)/6;td=37.330163+(49.45-37.330163)*(u**.56)
            else:
                u=(t-34)/6;td=49.45+6*u
            f=frameat(self.des,td,self.des[-1]['t'])
            z=f['z'];v=f['stage'];s=f['payout'];dx=f['dx'];tilt=f['pitch']
            q={'MAST':-90,'LIFT':100*(1-f['deploy'])}
            for n in range(3):q['DR'+str(n)]=np.degrees(s/.075)
            swing=np.sin(np.radians(f['swing_deg']))*s
            base=tr(swing,0,z)
            sky=tr(dx,0,v)@rot(Y,tilt,(0,0,2.15))
            pose=k.pose(q,base,{'SKY':sky});pose.pop('LINES')
            if td<31.330163:
                base=sky
                pose=k.pose(q,base,{'SKY':sky});pose.pop('LINES')
            elif td<49.45:
                for i,h in [(63,1.21),(64,1.11)]:
                    o[i]=tr(swing,0,z+h);o[i][:3,2]=[-swing,0,1.83+s-h]
            if t<16.4:
                u1=(t-15)*5
                o[69]=tr(dx-u1,0,v-.80+u1*1.75)@rot(Y,-u1*5)
                o[70]=tr(dx-u1,0,v+34.34+u1*1.75)
            o[65]=sky
            if f['engines']>6:o[66]=sky
            if t<21:
                eye=[dx+6.3-4*u,-9.3+2*u,z+2.5-u*3.35];target=[dx,0,z+1.42];fov=30
            elif t<28:
                eye=[7.-3*u,-11.-8*u,z+2.5+4*u];target=[0,0,z+1.35+.5*s];fov=36;span=14
            elif t<31:
                eye=[3.7,-7,z+1.55];target=[0,0,z+.9];fov=30
            elif t<34:
                eye=[2.32,-2.42,.35];target=[.79,-1.04,.4+z*.82];fov=32
            else:
                target=[.08+dx*.35,0,4.5+.38*v];eye=[-5.,-22-u*7,1.7+4*u];fov=38;span=22
            return pose,eye,target,fov,mars,t,span,fog,o,sun
        if t<46:
            u=(t-40)/6;q['MAST']=-90+90*smooth(u*1.4)
            target=[.15+.40*u,.22,1.46+.23*u];eye=[2.32+u,-3.59+u,2.+u*.48];fov=31
        elif t<51:
            u=(t-46)/5;q['PAN']=-28+63*smooth(u);q['TILT']=18+8*math.sin(4*u);target=[.96,.28,1.27];eye=[4.9,-3.3,2.57];fov=32
        elif t<62:
            u=(t-51)/11;f=frameat(self.road,smooth(u),1);q,base=k.road(f);x=base[0,3]
            if t<56.3:
                target=[x+.55,-.41,.74];eye=[x+3.96,-4.72,1.03];fov=30
            elif t<59.4:
                target=[x-.42,1.05,.54];eye=[x+.81,3.6,.46];fov=31
            else:
                target=[x,0,1.02];eye=[x-3.2,-6,2.86];fov=26
        elif t<73:
            u=(t-62)/11;f=frameat(self.arm,u,1);q=k.arm(f);base=tr(5)
            if 68.64<=t<69.93:
                target=np.array(f['tip'])*.001+[5,0,.0005];eye=target+[-.033+.027*(t-68.64),-.047,-.031-.013*(t-68.64)];fov=14.8;span=.085
            elif 66.3<t<68.64:
                target=np.array(f['tip'])*.001+[4.95,0,.105];eye=target+[.55,-.85,.24];fov=29;span=1.6
            else:
                target=[6.19,-.07,.97];eye=[8.5+.85*u,-4.18,1.49+u*.47];fov=33
        elif t<84:
            # Kalkanı bırak, yeni düz alana ilerle, ağırlığı ayaklara aktar ve çık.
            r=smooth((t-73.45)/2); h=smooth((t-75.7)/2.6);a=smooth((t-78.7)/1.98);b=smooth((t-80.92)/3)
            x=5+4.15*h+3*b;base=tr(x)
            q['SHIELD']=245*r
            if t>=75.7:extra['SHIELD']=tr(5,0,-.245)
            if t>=78.5:
                extra['UAV']=tr(9.15,0,-.295*a)
                if 0<a<1:o[67]=tr(9.15,0,.625-.295*a)@np.diag([1,1,.295*a,1])
            q.update({k:math.degrees((x-5)/.30) for k in ('WL0','WL1','WL2','WR0','WR1','WR2')})
            if t<75.7:eye=[6.9,-.04,.18];target=[5,0,.34];fov=28
            elif t<78.5:eye=[6.55,5.1,.99];target=[6.68,0,.88];fov=39
            elif t<80.92:eye=[9.43,-.44,.24];target=[9.15,0,.315];fov=25
            else:eye=[6.,.58,.4];target=[8.1,0,.39];fov=32
        else:
            u=min(1,(t-84)/14); tf=u*44
            f=frameat(self.fly,tf,44)
            x,y,z=[f[k] for k in 'xyz'];U=np.array([9.15+x,y,z+.19])
            extra['UAV']=tr(*U)@rot(Z,f['yaw'])@rot(Y,f['pitch'])@rot(X,f['roll'])@tr(0,0,-.485)
            extra['SHIELD']=tr(5,0,-.245)
            a=np.interp(tf*25,np.arange(len(self.phases)),self.phases);q.update(ROT1=a,ROT2=-a,R1A=f['collective_deg'])
            base=tr(12.15)
            if t<87:target=U;eye=U+[-1.9,-1.97,.38];fov=26
            elif t<91.6:target=U;eye=U+[2.35,-2.48,1.4];fov=23
            elif t<94:target=[10,.5,2];eye=[1,9,7.5];fov=34;span=24
            elif t<98:target=U;eye=U+[-2.22,-1.03,1.14];fov=30
            else:
                a=(t-98)/6;base=tr(12.15+1.85*a);q['PAN']=22*a
                q.update({k:math.degrees(1.85*a/.3) for k in ('WL0','WL1','WL2','WR0','WR1','WR2')})
                eye=[6.8-a*4.85,-4.95-a*3,1.9+2.65*a];target=[10.8+a*.53,0,1.05];fov=34;span=10
        if t>=62:
            for name,spin in zip(['WL0','WL1','WL2','WR0','WR1','WR2'],self.road[-1]['spin']):
                q[name]=spin+math.degrees((base[0,3]-5)/.3)
        pose={g:M for g,M in k.pose(q,base,extra).items() if k.systems[g]!='sky'}
        if t>=68.265:o[71]=pose['A5']
        return pose,eye,target,fov,mars,t,span,fog,o,sun


