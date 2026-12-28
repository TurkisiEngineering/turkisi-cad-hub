"""KIZILİZ D01. Six unilateral contacts, trimmed to a supported quasistatic branch.

Run from the project using .venv/Scripts/python.exe src/terrain.py
Lengths mm, angles rad internally, deg exported, +X forward, +Y port, +Z up.
"""
import csv, json
from pathlib import Path
from math import sin, cos, degrees, pi
import numpy as np
from scipy.optimize import root, minimize_scalar

BASE = Path(__file__).resolve().parents[1]
R, W, G, M = 300., 230., 3.71, 820.
ROCKS = [[1750,1110,365,380,165],[2320,-1110,340,350,130],
         [3090,1110,320,360,115],[3470,-1110,300,360,95]]
NAMES = ['LF','LM','LA','RF','RM','RA']

def Ry(a):
    c,s=cos(a),sin(a)
    return np.array([[c,0,s],[0,1,0],[-s,0,c]])

def Rx(a):
    c,s=cos(a),sin(a)
    return np.array([[1,0,0],[0,c,-s],[0,s,c]])

def pose(x,q):
    z,r,p,a,b,c=q
    T=np.array([x,0,z*1000])
    A=Ry(p)@Rx(r)
    centers=[]; axes=[]; piv=[]
    for side,turn,bogie in ((1,a,b),(-1,-a,c)):
        B=A@Ry(turn)
        C=B@Ry(bogie)
        P=T+A@[0,835*side,850]
        Q=P+B@[-550,32*side,-240]
        centers.extend([P+B@[1100,275*side,-550], Q+C@[550,243*side,-310],
                        Q+C@[-550,243*side,-310]])
        axes.extend([B,C,C])
        piv.extend([P,Q])
    return np.array(centers),np.array(axes),np.array(piv),T+A@[0,0,850]

def contact(center,rot):
    """Plane and upper ellipsoid tests for the full cylindrical tread, not a point.

    On each wheel generator the squared ellipsoid norm is quadratic. Eliminate
    the lateral coordinate analytically. Minimise on the lower arc in the radial
    plane and compare against 1. Scale this implicit function to mm near contact.
    """
    u,v,w=rot.T
    side=-np.sign(v[2])*W*.5 if abs(v[2])>1.e-10 else 0
    radial=-(u*u[2]+w*w[2])
    P=center+side*v+R*radial/np.linalg.norm(radial)
    best=P[2],P,np.array([0.,0.,1.]),0
    for j,(x,y,rx,ry,h) in enumerate(ROCKS,1):
        if abs(center[0]-x)>rx+R+25 or abs(center[1]-y)>ry+W*.5+80: continue
        inv=1./np.array([rx,ry,h])
        d=(center-[x,y,0])*inv
        l=v*inv
        a,b=u*R*inv,w*R*inv
        m=1./(l@l)
        def f(t,pt=False):
            vec=d+a*sin(t)-b*cos(t)
            xi=min(W*.5,max(-W*.5,-m*(l@vec)))
            e=vec+xi*l
            if pt: return e
            return e@e
        t=minimize_scalar(f,method='bounded',bounds=(-1.49,1.49),options={'xatol':2.e-10}).x
        e=f(t,True)
        n=e*inv
        norm=np.linalg.norm(n)
        gap=(e@e-1.)/(2*max(norm,1.e-6))
        if gap<best[0]:
            best=gap,e/inv+[x,y,0],n/max(norm,1.e-6),j
    return best

def state(x,q):
    C,U,axes,cg=pose(x,q)
    contacts=[contact(p,A) for p,A in zip(C,U)]
    gap,pt,normal,which=map(np.array,zip(*contacts))
    return C,U,axes,cg,gap,pt,normal,which

def loads(U,axes,cg,pt,normal):
    """Screening equilibrium. Choose *vertical* net forces at each contact.
    Their normal/tangent split sets a per-contact friction demand, not a bound
    on feasible traction with a different contact-force allocation.
    """
    axis=U[0,:,1]
    H=np.zeros((6,6))
    H[0]=1
    H[1:3]=(pt-cg).T[:2]/1000
    def arm(points,pivot):
        dx,dy,_=(points-pivot).T
        return (axis[0]*dy-axis[1]*dx)/1000
    for i in range(2):
        k=3*i
        H[3,k:k+3]=(1-2*i)*arm(pt[k:k+3],axes[2*i])
        H[4+i,k+1:k+3]=arm(pt[k+1:k+3],axes[2*i+1])
    F=np.linalg.solve(H,[M*G,0,0,0,0,0])
    return F, F*normal[:,2], np.linalg.norm(normal[:,:2],axis=1)/normal[:,2]

def run(n=501):
    rows=[]; frames=[]; q=np.zeros(6); spin=np.zeros(6)
    previous=None; errors=[]; paths=[]; records=[]
    for x in np.linspace(0,5000,n):
        fun=lambda v:state(x,v)[4]/1000.
        sol=root(fun,q,options={'xtol':1.e-10,'eps':1.e-13})
        if np.max(abs(fun(sol.x)))>1e-8:
            sol=root(fun,q,method='lm',options={'ftol':1e-11,'xtol':1e-11})
        q=sol.x
        q[abs(q)<1.e-11]=0.
        C,U,axes,cg,gap,pt,normal,which=state(x,q)
        F,N,fric=loads(U,axes,cg,pt,normal)
        assert min(N)>0 and max(abs(gap))<1.e-4, (x,q,gap,N)
        assert max(abs(q))<.5
        if previous is not None:
            C0,U0,pt0=previous
            def increment(A,P,t):
                # Relative forward slip per distance step without rotation about stub axle.
                offset=t-P
                tangent=-np.cross(A[:,:,1],offset)/R
                local=(A.transpose(0,2,1)@offset[...,None])
                motion=(C-C0)+((U-U0)@local)[:,:,0]
                return np.sum(motion*tangent,axis=1)/R
            spin+=.5*(increment(U, C, pt)+increment(U0,C0,pt0))
        previous=C,U,pt
        z,r,p,a,b,c=q
        frame=dict(x=float(x),z=z*1000,roll=degrees(r),pitch=degrees(p),L=degrees(a),
                   B_L=degrees(b),R=-degrees(a),B_R=degrees(c),spin=np.degrees(spin).tolist())
        frames.append(frame)
        errors.append(max(abs(gap)))
        records.append([F,N,fric])
        paths.append(C)
        rows.append([*list(frame.values())[:-1],*frame['spin'],*F,*N,*fric,*which,*gap,*C.flatten()])
    assert all(abs(k)<1e-6 for i in [0,-1] for k in list(frames[i].values())[1:-1])
    header=list(frame)[:-1]
    for metric in ['spin_deg','vertical_N','normal_N','mu_required','rock','gap_mm']:
        header.extend(f'{metric}_{w}' for w in NAMES)
    header.extend(f'{d}_mm_{w}' for w in NAMES for d in 'xyz')
    with (BASE/'sim/terrain.csv').open('w',newline='') as f:
        wr=csv.writer(f); wr.writerow(header); wr.writerows(np.round(rows,8))
    obj=dict(frames=frames,rocks=ROCKS)
    (BASE/'sim/terrain.json').write_text(json.dumps(obj,separators=(',',':'),allow_nan=False))
    return np.array(rows),np.array(paths),np.array(records),max(errors)

def graph(rows,paths,records):
    import matplotlib as mpl
    mpl.use('Agg')
    import matplotlib.pyplot as plt
    navy='#111e29'; text='#dfeaf1'; sea='#68ded2'; amber='#ff8957'
    plt.rcParams.update({'figure.facecolor':navy,'axes.facecolor':navy,'text.color':text,
        'axes.labelcolor':text,'axes.edgecolor':navy,'xtick.color':text,'ytick.color':text,
        'font.size':12,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(15,8.45),dpi=125)
    grid=fig.add_gridspec(3,2,left=.075,right=.97,top=.79,bottom=.13,wspace=.21,hspace=.36)
    ax=fig.add_subplot(grid[0,:])
    x=rows[:,0]/1000.
    fig.text(.075,.931,'TÜRKİŞİ ENGINEERING      /      KIZILİZ                                  D01     •     HAREKET',color=amber,weight='bold')
    fig.text(.074,.86,'Dört kaya üzerinde altı temas',fontsize=28,weight='bold')
    fig.text(.96,.86,'Kinematik benzetim    /    820 kg    /    3,71 m/s²',ha='right')
    def style(a,unit):
        a.set_xlim(0,5); a.grid(color='#2b404c',alpha=.8); a.set_ylabel(unit)
        a.set_xticks(np.arange(0,5.01,.5))
    style(ax,'Yükselme (mm)')
    ax.plot(x,paths[:,0,2]-R,color=sea,lw=2,label='Sol ön göbek')
    ax.plot(x,paths[:,3,2]-R,color=amber,lw=2,label='Sağ ön göbek')
    ax.plot(x,rows[:,1],color=text,lw=2,label='Gövde referansı')
    ax.legend(loc='upper right',ncols=2,frameon=False,fontsize=11)
    for j,(title,h,k) in enumerate([('Gövde (°)',2,3),('Bogie (°)',5,7)]):
        a=fig.add_subplot(grid[1,j]); style(a,title)
        for col,color,label in [(h,sea,['Yatış','Sol'][j]),(k,amber,['Yunuslama','Sağ'][j])]:
            a.plot(x,rows[:,col],label=label,color=color)
        a.legend(loc='upper right',ncols=2,frameon=True,facecolor=navy,framealpha=1,
                 edgecolor=navy,fontsize=10,bbox_to_anchor=(1,.995 if j==0 else .29))
    ax=fig.add_subplot(grid[2,:]);style(ax,'Normal kuvvet (N)')
    n=records[:,1]
    ax.fill_between(x,n.min(1),n.max(1),color=sea,alpha=.20,label='Altı teker aralığı')
    ax.plot(x,n.min(1),color=sea,lw=1.5)
    ax.plot(x,n.max(1),color=sea,lw=1.5)
    ax.axhline(M*G/6,c=amber,ls='--',label='Düz zemin')
    ax.legend(loc='lower left',ncols=2,frameon=False,fontsize=10)
    ax.set_xlabel('Gövdenin ileri konumu (m)')
    fig.text(.075,.023,'Düşey bileşke kuvvet varsayımı. Zemin batması, darbe ve petek esnemesi bu çözümün dışında.',color='#a5becb',fontsize=11)
    fig.savefig(BASE/'gorsel/terrain.png'); plt.close(fig)

def check():
    """Re-open exported data. Sample entire lower arc independently of minimizer."""
    obj=json.loads((BASE/'sim/terrain.json').read_text())
    a=np.loadtxt(BASE/'sim/terrain.csv',skiprows=1,delimiter=',')
    assert len(obj['frames'])==len(a)==501
    assert np.allclose(a[:,4]+a[:,6],0)
    assert abs(a[:,14:20].sum(1)-M*G).max()<1e-5
    err=0.
    t=np.arange(-1500,1501)*0.001
    for i in range(0,len(a),10):
        x,z,r,p,l,bl,rr,br=a[i,:8]
        q=[z/1000,*np.radians([r,p,l,bl,br])]
        C,U,*_=pose(x,q)
        assert np.allclose(C,a[i,-18:].reshape(6,3))
        for center,A in zip(C,U):
            u,v,w=A.T
            closest=center[2]-R*(u[2]**2+w[2]**2)**.5-W*.5*abs(v[2])
            for xc,yc,rx,ry,h in ROCKS:
                if abs(xc-center[0])>rx+R+W/2 or abs(yc-center[1])>ry+R+W/2:continue
                e=((center-[xc,yc,0])+R*np.sin(t[:,None])*u-R*np.cos(t[:,None])*w)/[rx,ry,h]
                k=v/[rx,ry,h]
                axial=np.clip(-np.sum(e*k,1)/np.dot(k,k),-W/2,W/2)
                d=np.linalg.norm(e+axial[:,None]*k,axis=1).min()
                closest=min(closest,(d-1)*h)
            err=max(err,abs(closest))
    print('51-frame envelope crosscheck error equivalent mm',err)
    print('Peak demand x mm',a[a[:,26:32].max(1).argmax(),0])
    assert err<.001

if __name__=='__main__':
    import sys
    if '--check' in sys.argv:
        check()
        sys.exit()
    rows,paths,records,err=run()
    print('extrema x z roll pitch L B_L R B_R',rows[:,:8].min(0),rows[:,:8].max(0))
    print('spin',rows[-1,8:14],'gap',err,'resid',max(abs(records[:,0].sum(1)-M*G)))
    print('extrema F,N,mu',records.min((0,2)),records.max((0,2)),flush=True)
    graph(rows,paths,records)
    check()
