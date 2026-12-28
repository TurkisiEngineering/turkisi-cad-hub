"""KIZILİZ 5R. Frames in mm, degrees, seconds. Static wrench calculations in SI."""
from pathlib import Path
import csv, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parents[1]
O=np.array([1160.,-400.,930.])
length=np.array([830.,755.,280.])
q0=np.array([90.,18.,-162.,54.,0.])
limits=np.array([[-115,115],[-80,100],[-164,-8],[-125,125],[-175,175]])
g=3.71
def polar(yaw,elev):
    a,b=np.radians([yaw,elev])
    return np.array([np.cos(a)*np.cos(b), np.sin(a)*np.cos(b), np.sin(b)])
def fk(q):
    return np.vstack([O,O+np.cumsum([l*polar(q[0],a) for l,a in zip(length,np.cumsum(q[1:4]))],axis=0)])
def ik(target,elev,roll):
    x,y,z=target-O
    a=np.arctan2(y,x)
    r=np.hypot(x,y)-length[2]*np.cos(np.radians(elev))
    z-=length[2]*np.sin(np.radians(elev))
    b,c=length[:2]
    u=(r*r+z*z-b*b-c*c)/(2*b*c)
    if abs(u)>1+1e-11: raise ValueError("Hedef erişim dışında")
    elbow=-np.arccos(np.clip(u,-1,1))
    sh=np.arctan2(z,r)-np.arctan2(c*np.sin(elbow),b+c*np.cos(elbow))
    q=np.array([np.degrees(a),np.degrees(sh),np.degrees(elbow),elev-np.degrees(sh+elbow),roll])
    if np.any((q<limits[:,0])|(q>limits[:,1])): raise ValueError("Eklem sınırı")
    return q
def smooth(t):
    t=np.clip(t,0.,1.)
    return t**3*(10-15*t+6*t*t)
yaw=13.; elev=-80.
target=O+1360*polar(yaw,0);target[2]=195.
axis=polar(yaw,elev)
rock=target+205*axis
pre=ik(target-205*axis,elev,0.)
def position(i):
    k=min(i,360-i)
    if k<=50:
        q=q0.copy();q[0]+=(yaw-q0[0])*smooth(k/50);return q
    if k<117:
        folded=q0.copy();folded[0]=yaw
        return folded+(pre-folded)*smooth((k-50)/67)
    roll=165*smooth((i-158)/22)-165*smooth((i-180)/22)
    return ik(target-axis*205*(1-smooth((k-117)/41)),elev,roll)

Q=np.array([position(i) for i in range(361)])
P=np.array([fk(q) for q in Q])
time=np.arange(len(Q))*300/360
assert np.all((Q>=limits[:,0])&(Q<=limits[:,1]))
err=np.max(np.linalg.norm(P[158:203,-1]-target,axis=1))
assert err<1e-7 and np.allclose(Q[[0,-1]],q0)
assert np.allclose(np.linalg.norm(np.diff(P,axis=1),axis=2),length)
def check():
    # Capsule centreline, 5 mm spacing, subtract both spatial and temporal sample bounds.
    gaps=np.ones(5)*1e9
    for i,L in enumerate(length):
        u=np.linspace(0,1,int(np.ceil(L/5))+1)[None,:,None]
        p=P[:,i:i+1]*(1-u)+P[:,i+1:i+2]*u
        r=(75,70,65)[i] if i!=2 else 65*np.minimum(1,(1-u[0,:,0])*L/105)
        def test(a,idx):gaps[idx]=min(gaps[idx],np.min(a-r))
        test(np.linalg.norm(np.maximum(abs(p-[0,0,875])-[1000,700,225],0),axis=2),0)
        for x in (-1100,0,1100):
            dy=np.maximum(0,np.abs(np.abs(p[:,:,1])-1110)-115)
            dr=np.maximum(0,np.hypot(p[:,:,0]-x,p[:,:,2]-300)-300)
            test(np.hypot(dy,dr),1)
        test(p[:,:,2],2)
        test(np.linalg.norm(p-rock,axis=2)-205,3)
        if i==2:
            # Closest point on first link to each point on tool.
            arm=P[:,1:2]-O
            s=np.clip(((p-O)*arm).sum(axis=2,keepdims=True)/length[0]**2,0,1)
            test(np.linalg.norm(p-O-s*arm,axis=2)-75,4)
    return gaps
gap=check()
assert gap.min()>-1e-7,gap
mass=np.array([10.,17.,15.,12.])
def reactions(j,gravity,payload,force,moment):
    p=P[j]
    q=Q[j]
    mid=np.vstack([O,(p[1:]+p[:-1])/2])
    A=np.array([[0,0,1]]+[polar(q[0]-90,0)]*3+[polar(q[0],sum(q[1:4]))])
    T=[]
    for i,(o,a) in enumerate(zip(p[[0,0,1,2,2]],A)):
        m=np.cross((p[-1]-o)*.001,force-[0,0,payload*gravity])+moment
        for k in range(max(i,1),4):
            m+=np.cross((mid[k]-o)*.001,[0,0,-gravity*mass[k]])
        T.append(m@a)
    # Base balance excludes 54 kg arm. Remainder selected so stowed projection lies at origin.
    other=np.array([0.,0.,820*820])-mass@np.vstack([O,(P[0,1:]+P[0,:-1])/2])
    cg=(other+mass@mid+payload*p[-1])/(820+payload)
    W=(820+payload)*gravity
    ext=np.cross(cg*.001,[0,0,-W])+np.cross(p[-1]*.001,force)+moment
    cop=np.array([ext[1],-ext[0]])/(W-force[2])*1000
    return np.array(T),cg,cop
def run(gravity):
    rows=[reactions(i,gravity,0.5 if i>=180 else 0.,-axis*30. if 158<=i<=202 else np.zeros(3),
                    axis*4*(-1 if i<=180 else 1) if 158<=i<=202 else np.zeros(3)) for i in range(len(P))]
    return [np.array(x) for x in zip(*rows)]
T,cg,cop=run(g)
Te,_,_=run(9.80665)
margin=np.min(np.array([1100,1110])-np.abs(cop))
peak=np.max(np.abs(T),axis=0)
with (root/'sim/arm.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow(['t_s']+['q%d_deg'%i for i in range(1,6)]+['tip_'+k+'_mm' for k in 'xyz']+
               ['tau%d_Nm'%i for i in range(1,6)]+['cg_'+k+'_mm' for k in 'xyz']+['cop_x_mm','cop_y_mm'])
    w.writerows(np.round(np.column_stack([time,Q,P[:,-1],T,cg,cop]),6))
(root/'sim/arm.json').write_text(json.dumps(dict(target=target.tolist(),rock=[*rock,205],
    frames=[dict(t=round(t,6),q=q.round(7).tolist(),tip=p[-1].round(7).tolist()) for t,p,q in zip(time,P,Q)])),encoding='utf-8')
print('target',target,'rock',rock,'pre',pre,'contact',Q[158])
print('cm',cg.min(0),cg.max(0),'margin',margin,'gap',gap,'peak',peak,'earth',abs(Te).max(0))
print('speed',abs(np.gradient(Q,time,axis=0)).max(0))

# Workspace Monte Carlo. Restrict all endpoints to z>=0, x>1000.
rng=np.random.default_rng(222)
qs=rng.uniform(limits[:,0],limits[:,1],(75000,5))
a=np.radians(qs[:,0:1]);e=np.radians(qs[:,1:4].cumsum(axis=1))
rr=(length*np.cos(e)).cumsum(axis=1)
x=O[0]+rr*np.cos(a);y=O[1]+rr*np.sin(a);z=O[2]+(length*np.sin(e)).cumsum(axis=1)
valid=(x>1000).all(axis=1)&(z>=0).all(axis=1)
cells=np.unique(np.floor(np.column_stack([x[valid,-1],y[valid,-1],z[valid,-1]])/100),axis=0)
print('voxels',len(cells))
plt.rcParams.update({'axes.facecolor':'#13232e','figure.facecolor':'#101b23','text.color':'#e5eeef',
                     'xtick.color':'#a4bfc8','ytick.color':'#a4bfc8','axes.labelcolor':'#c1d4d9',
                     'axes.edgecolor':'#48616c','font.family':'DejaVu Sans','font.size':12})
fig,(ax,bx)=plt.subplots(1,2,figsize=(16,8),gridspec_kw={'width_ratios':[1.1,1]})
fig.subplots_adjust(top=.79,bottom=.18,left=.07,right=.96,wspace=.22)
fig.text(.07,.93,'TÜRKİŞİ ENGINEERING    /    KIZILİZ     +     05R',color='#ff8c50',weight='bold')
fig.text(.07,.855,'Numune alma   /   erişim ve yükler',size=26,weight='bold')
ax.scatter(x[valid,-1]/1000,z[valid,-1]/1000,s=2,c='#5597a2',alpha=.12,edgecolors='none')
ax.add_patch(plt.Rectangle((0,.65),1,.45,color='#8c9ba1',alpha=.8))
ax.add_patch(plt.Circle(rock[[0,2]]/1000,.205,color='#be7548'))
ax.plot(P[:,-1,0]/1000,P[:,-1,2]/1000,'--',color='#ffb18b',lw=1.8,label='Takım yolu')
for i,c,label in [(0,'#b5bdc4','Katlı'),(117,'#72d8ca','Yaklaşma'),(180,'#ff8654','Temas')]:
    ax.plot(P[i,:,0]/1000,P[i,:,2]/1000,'o-',color=c,lw=3,ms=7,label=label)
ax.set(xlim=(.3,3.2),ylim=(0,2.98),xlabel='İleri X  (m)',ylabel='Yükseklik Z  (m)')
ax.set_title('Uç noktaların yandan izdüşümü',loc='left',pad=15)
for k,c,label in [(1,'#ff8654','Omuz'),(2,'#72d8ca','Dirsek'),(3,'#adc3d0','Bilek')]:
    bx.plot(time,abs(T[:,k]),label=label,color=c,lw=2.5)
bx.axvspan(time[158],time[202],color='#ff8654',alpha=.12)
bx.set(xlim=(0,300),ylim=(0,peak.max()*1.34),xlabel='Görev süresi  (s)',ylabel='Mutlak moment  (N·m)')
bx.set_title('Mars yerçekiminde statik eklem yükü',loc='left',pad=15)
for aa in (ax,bx):
    aa.grid(alpha=.16)
    aa.legend(loc='upper left',framealpha=.9,fontsize=11,ncol=2)
fig.text(.07,.058,'Ön hesap   /   54 kg kol  •  30 N eksenel tepki  •  0,5 kg dönüş yükü  •  Nokta bulutu erişim örnekleridir.',color='#a4bfc8')
fig.savefig(root/'gorsel/arm.png',dpi=105)
