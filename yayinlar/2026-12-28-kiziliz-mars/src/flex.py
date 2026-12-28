"""KIZILİZ 2B petek, altı düğümlü üçgen, düzlem gerilme, mm/N/MPa."""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
import numpy as np, json
from pathlib import Path
from scipy.spatial import Delaunay, cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from matplotlib.path import Path as Loop
from model import Model
import wheels
ROOT=Path(__file__).resolve().parents[1]
F=619.
def profile(w):
    prev=wheels.WALL_FACTOR
    wheels.WALL_FACTOR=w
    m=Model()
    wheels.build(m)
    wheels.WALL_FACTOR=prev
    parts=[p for p in m.parts if p['group']=='WL0']
    rho=dict(alu=2700,black=2700,copper=2700,niti=6450,ti=4430,steel=7750)
    mass=0
    for p in parts:
        k,a,b,h=m.shapes[p['id']]
        if k=='poly':
            def area(poly):
                x,z=poly[:,0],poly[:,2]
                return abs(x@np.roll(z,1)-z@np.roll(x,1))/2
            vol=(area(a)-sum(area(v) for v in h))*abs(b[1])
            if p['mat']=='niti':
                loops=[(v+p['T'][:3,3]-[1100,1110,300])[:,[0,2]] for v in [a]+h]
                pair=vol*2*6450e-9
        elif k=='cyl':vol=np.pi*(a*a-b*b)*h
        else:vol=a*b*h
        mass+=vol*rho[p['mat']]*1e-9
    return loops,mass,pair

def mesh(loops,h):
    # Each hole edge belongs to the triangulation. Check exact area afterwards.
    pts=[];offsets=[0]
    for poly in loops:
        for a,b in zip(poly,np.roll(poly,-1,axis=0)):
            pts.extend(np.linspace(a,b,int(np.ceil(np.linalg.norm(b-a)/h)),endpoint=False))
        offsets.append(len(pts))
    n=offsets[1];roots=range(n,offsets[2])
    paths=[Loop(p) for p in loops]
    def inside(x):
        mask=paths[0].contains_points(x)
        for path in paths[1:]:mask &= ~path.contains_points(x)
        return mask
    ix,iy=np.meshgrid(np.arange(-290,291,h),np.arange(-290,291,h*.8660254))
    ix[::2]+=h/2
    q=np.column_stack([ix.ravel(),iy.ravel()]);q=q[inside(q)]
    q=q[cKDTree(pts).query(q)[0]>.68*h]
    pts=np.vstack([pts,q])
    faces=Delaunay(pts).simplices
    faces=faces[inside(pts[faces].mean(axis=1))]
    faces=faces[np.linalg.det(pts[faces[:,1:]]-pts[faces[:,:1]])>1e-8]
    nt=len(faces)
    # The 2 mm shell shares its 120-sided interface with the honeycomb.
    r=len(pts)
    pts=np.vstack([pts,pts[:n]*287/285])
    i=np.arange(n);j=(i+1)%n
    faces=np.vstack([faces,np.c_[i,i+r,j+r],np.c_[i,j+r,j]])
    edges=np.vstack([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]])
    unique,idx=np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True)
    mids=idx.reshape(3,-1).T+len(pts)
    bd=np.array([*roots]);fixed=np.r_[bd,np.where(np.isin(unique,bd).all(axis=1))[0]+len(pts)]
    outside=np.r_[i+r,np.where((unique>=r).all(axis=1))[0]+len(pts)]
    mesh6=np.c_[faces,mids]
    pts=np.vstack([pts,pts[unique].mean(axis=1)])
    a,b,c,d,e,f=mesh6.T
    tri=np.vstack([np.c_[a,d,f],np.c_[d,b,e],np.c_[e,c,f],np.c_[d,e,f]])
    return pts,mesh6,tri,fixed,outside,nt

def solve(w,h,emod=40000):
    loops,mass,pair=profile(w)
    pts,elem,tri,fixed,outside,n=mesh(loops,h)
    nodes=pts[elem[:,:3]]
    det=np.linalg.det(nodes[:,1:]-nodes[:,:1])
    assert det.min()>0,det.min()
    assert abs(det[:n].sum()*8*6450e-9-pair)<1.e-6,(pair,det[:n].sum()*8*6450e-9)
    grad=(np.roll(nodes,-1,axis=1)-np.roll(nodes,1,axis=1))[:,:,[1,0]]*[1,-1]/det[:,None,None]
    def B(xi):
        u=np.array(xi)
        g=(4*u[None,:,None]-1)*grad
        v=4*(u[None,:,None]*np.roll(grad,-1,axis=1)+np.roll(u,-1)[None,:,None]*grad)
        dx,dz=np.concatenate([g,v],axis=1).transpose(2,0,1)
        B=np.zeros((len(det),3,12))
        B[:,0,::2]=B[:,2,1::2]=dx
        B[:,1,1::2]=B[:,2,::2]=dz
        return B
    nu=.33
    D=np.array([[1,nu,0],[nu,1,0],[0,0,(1-nu)/2]])/(1-nu**2)
    t=np.arange(len(det))<n
    E=np.where(t,emod,114000)
    Ke=0.
    for q in np.eye(3)*.5+1/6:
        b=B(q)
        Ke=Ke+b.transpose(0,2,1)@D@b
    Ke*=(det/6*E*np.where(t,16,230))[:,None,None]
    idx=(elem[:,:,None]*2+[0,1]).reshape(-1,12)
    r,c=np.broadcast_arrays(idx[:,:,None],idx[:,None,:])
    K=coo_matrix((Ke.ravel(),(r.ravel(),c.ravel())),shape=(2*len(pts),)*2).tocsc()
    free=np.ones(len(pts),bool);free[fixed]=False;free=np.repeat(free,2)
    load=np.zeros((len(pts)*2,2))
    # Smooth raised cosine footprint, centered on a grouser. Two specified load widths.
    for i,width in enumerate([22.,95.]):
        x,z=pts[outside].T
        g=(np.cos(np.clip(x/(width*.5),-1,1)*np.pi)+1)*(z<0)
        load[2*outside+1,i]=F*g/g.sum()
    U=np.zeros_like(load)
    U[free]=spsolve(K[free,:][:,free],load[free])
    assert np.max(abs((K@U-load)[free]))<1e-5
    react=(K@U-load).reshape(-1,2,2)[fixed].sum(axis=0)
    assert np.max(abs(react-np.array([[0,0],[-F,-F]])))<1e-4
    disp=(load*U).sum(axis=0)/F
    stress=E[:,None,None]*(D@B([1/3]*3)@U[idx])
    sx,sz,tau=stress.transpose(1,0,2)
    vm=np.sqrt(sx*sx-sx*sz+sz*sz+3*tau*tau)
    vals={'w':w,'h':h,'E':emod,'mass':mass,'web':pair,'n':len(pts),'defl':disp.tolist(),'ni99':np.percentile(vm[t],99,axis=0).tolist(),'niMax':vm[t].max(axis=0).tolist(),'tiMax':vm[~t].max(axis=0).tolist()}
    print(vals,flush=True)
    return vals,pts,tri,U.reshape(-1,2,2),vm

if __name__=='__main__':
    vals,pts,tri,U,vm=solve(.932,2.55)
    coarse=solve(.932,3.8)[0]
    heavy=solve(.90,2.55)[0]
    light=solve(.95,2.55)[0]
    high=solve(.932,2.55,75000)[0]
    from math import pi
    b=2*(191-18*.932)*np.sin(pi*(1-.932)/20)
    L=.932*36
    euler=pi**2*40000*8*b**3/12/L**2
    span=180
    for strip in [95,22]:
        inertia=strip*2**3/12
        print('Ti strip / width mm, deflection mm, shear-free bending stress MPa',
              strip,F*span**3/(48*114000*inertia),F*span/4/inertia)
    scale=int(7/np.linalg.norm(U[:,:,0],axis=1).max())
    result=dict(load_N=F,scale=scale,units='mm',nodes=pts.round(5).tolist(),triangles=tri.tolist(),rock=U[:,:,0].round(9).tolist(),flat=U[:,:,1].round(9).tolist(),cases=[vals,coarse,heavy,light,high],euler_N=euler)
    (ROOT/'sim/flex.json').write_text(json.dumps(result,separators=(',',':')),'utf-8')
    print('scale',scale,b,euler,flush=True)
def plot(result):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    from matplotlib.colors import LinearSegmentedColormap
    vals=result['cases'][0]
    pts=np.array(result['nodes']);t=np.array(result['triangles'])
    e=np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),axis=1)
    e,n=np.unique(e,axis=0,return_counts=True);e=e[n==1]
    scale=result['scale']
    cmap=LinearSegmentedColormap.from_list('iz',['#41788B','#60CBBE','#A8F2C8','#F4D476','#FC7148'])
    orange='#ff8a5b';ink='#101c25';paper='#eef1ec';pale='#aec0c6'
    fig=plt.figure(figsize=(16,9),dpi=120,facecolor=ink)
    def note(x,y,s,size=14,color=paper,weight='normal',**kw):
        fig.text(x,y,s,fontsize=size,color=color,weight=weight,**kw)
    note(.055,.93,'TÜRKİŞİ ENGINEERING     /     KIZILİZ     +     MEKANİK     03',13,orange,'bold')
    note(.055,.84,'Petek tekerin yük altında esnemesi',32,paper,'bold')
    note(.055,.785,'619 N tek teker yükü     ·     İki adet 8 mm NiTi levha     ·     2 mm titanyum kuşak     ·     Düzlem gerilme',15,pale)
    um=1000*np.linalg.norm(result['rock'],axis=1).max()
    for i,typ in enumerate(['rock','flat']):
        full=i==1
        u=np.array(result[typ])
        ax=fig.add_axes([.015 if i==0 else .512,.22,.47,.455])
        ax.set_aspect('equal');ax.axis('off')
        defo=pts+u*scale
        cm=ax.tripcolor(*defo.T,t,1000*np.linalg.norm(u,axis=1),cmap=cmap,vmin=0,vmax=um,shading='gouraud')
        ax.add_collection(LineCollection(pts[e],linewidths=.57,colors='#f9f9f3',alpha=.78))
        ax.set(xlim=(-164,164),ylim=(-310,-117))
        for x in np.linspace(-1,1,7)*(11 if not full else 47.5):
            ax.annotate('',xy=(x,-288),xytext=(x,-302),arrowprops=dict(arrowstyle='-|>',lw=1.55,color=orange))
        note(.055+.495*i,.705,('01    DAR KAYA  /  22 mm','02    GENİŞ İZ  /  95 mm')[i],13,paper,'bold')
        note(.445+.495*i,.705,('%.1f µm'%(vals['defl'][i]*1000)).replace('.',','),16,orange,'bold',ha='right')
    cbar=fig.colorbar(cm,cax=fig.add_axes([.055,.17,.4,.017]),orientation='horizontal')
    cbar.outline.set_visible(False);cbar.ax.tick_params(colors=pale,labelsize=11)
    note(.055,.076,'Düğüm yer değiştirmesi   /   µm',13,pale)
    note(.54,.168,'Kesit çiziminde hareket ×%i'%scale,16,orange,'bold')
    note(.54,.116,'Beyaz hat yüksüz şekli gösterir. Başlıklardaki sehim,',13,pale)
    note(.54,.075,'kuvvetle ağırlıklandırılmış düşey ortalamadır.',13,pale)
    fig.savefig(ROOT/'gorsel/flex.png')
    plt.close(fig)
if __name__=='__main__':plot(result)

