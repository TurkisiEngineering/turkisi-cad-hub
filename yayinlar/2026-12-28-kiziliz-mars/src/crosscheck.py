"""D28. R2 BRep denetimi ve güvenli tarafta kalan dış zarflar. mm."""
from kernel import shape,loc,BRepGProp,GProp_GProps
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from pose import K,ROOT,data
import numpy as np
import json,hashlib
from functools import lru_cache
k=K()
parts=k.d['parts']
geo=k.d['shapes']
G=np.array([p['group'] for p in parts])
S=np.array([p['sys'] for p in parts])
I=np.arange(len(parts))
T=np.array([p['T'] for p in parts])
ids=[p['id'] for p in parts]
groups=list(dict.fromkeys(G))
def children(g):
    return [g]+[v for c,j in k.j.items() if j['parent']==g for v in children(c)]
u=children('UAV')
flying=np.isin(G,u)
assert len(u)==17 and set(G[S=='drone'])==set(u+['BODY','SHIELD'])
N=np.array([groups.index(g) for g in G])
def desc(i):return str(i+1)+' '+S[i]+'/'+G[i]+' '+parts[i]['name']
def mm(A):
    B=A.copy()
    B[:3,3]*=1000.
    return B
def world(q):
    P=k.pose(q)
    return np.array([mm(P[g]) for g in groups])[N]@T
def box(i,M):
    kind,a,b,h=geo[ids[i]]
    A=M[:3,:3];d=M[:3,3]
    if kind=='box':
        e=np.abs(A)@([a/2,b/2,h/2])
        return np.array([d-e,d+e])
    if kind=='poly':
        p=np.array(a)@A.T+d
        z=A@b
        return np.array([p.min(0)+np.minimum(z,0),p.max(0)+np.maximum(z,0)])
    z=A[:,2]*h/2
    w=np.sqrt(A[:,0]**2+A[:,1]**2)
    v=a if kind=='cyl' else b
    return np.array([d+np.minimum(-z-a*w,z-v*w),d+np.maximum(-z+a*w,z+v*w)])
base=np.array([box(i,T[i]) for i in I])
@lru_cache(None)
def getshape(z):return shape(geo[z])
def placed(i,M):return getshape(ids[i]).Moved(loc(M))
memo={}
errors=[]
def common(i,j,A):
    key=(int(i),int(j),np.round(A[i],7).tobytes(),np.round(A[j],7).tobytes())
    if key in memo:return memo[key]
    try:
        alg=BRepAlgoAPI_Common(placed(i,A[i]),placed(j,A[j]))
        if not alg.IsDone():raise RuntimeError('Common failed')
        pr=GProp_GProps()
        BRepGProp.VolumeProperties_s(alg.Shape(),pr)
        v=abs(pr.Mass())
    except Exception as exc:
        errors.append([desc(i),desc(j),str(exc)])
        v=-1
    memo[key]=v
    return v
def hits(B,x,y):
    l=B[:,0];u=B[:,1]
    v=(l[x,None,0]<u[None,y,0]-1e-6)&(u[x,None,0]>l[None,y,0]+1e-6)
    for n in (1,2):
        v&=(l[x,None,n]<u[None,y,n]-1e-6)&(u[x,None,n]>l[None,y,n]+1e-6)
    r,s=np.nonzero(v)
    return x[r],y[s]
results={}
def check(name,q,mode='all'):
    A=world(q)
    B=base.copy()
    for i in I[np.max(np.abs(A-T),axis=(1,2))>1e-8]:B[i]=box(i,A[i])
    def report(x,y):
        a,b=hits(B,x,y)
        f=(S[a]!=S[b])
        if mode in ['all','surface']:f&=a<b
        return a[f],b[f]
    if mode=='shield':a,b=hits(B,I[flying],I[G=='SHIELD'])
    elif mode=='lift':a,b=report(I[np.isin(S,['mobility','wheels'])],I[~np.isin(S,['mobility','wheels'])])
    elif mode=='arm':a,b=report(I[(S=='arm')&(G!='BODY')],I[(S!='arm')&(S!='sky')])
    elif mode=='mast':a,b=report(I[(S=='mast')&(G!='BODY')],I[(S!='mast')&(S!='sky')])
    elif mode=='road':a,b=report(I[np.isin(S,['mobility','wheels'])],I[~np.isin(S,['mobility','wheels','sky'])])
    elif mode=='surface':a,b=report(I[S!='sky'],I[S!='sky'])
    else:a,b=report(I,I)
    bad=[]
    for i,j in zip(a,b):
        v=common(i,j,A)
        if v>.01:bad.append([desc(i),desc(j),round(v,6)])
    results[name]=dict(candidates=len(a),overlaps=bad)
    if bad or mode=='all': print(name,len(a),len(bad),bad[:4],flush=True)
def sweep(groups,shift,remove=(),at=(0,0,0)):
    """Enclose the full path in a conservative AABB union for each translated part."""
    mv=np.isin(G,groups)
    fx=(S!='sky')&~np.isin(G,remove)&~mv
    x,y=I[mv],I[fx]
    box=base.copy()
    # Teker dönüşü Y koordinatını değiştirmez. XZ düzleminde tam daireyi kapsa.
    for g in ('WL0','WL1','WL2','WR0','WR1','WR2'):
        center=np.array(k.j[g]['p'])
        assert np.allclose(np.abs(k.j[g]['axis']),[0,1,0])
        for i in I[G==g]:
            radius=np.linalg.norm(np.max(np.abs(base[i]-center),axis=0)[[0,2]])
            box[i,0,[0,2]]=center[[0,2]]-radius
            box[i,1,[0,2]]=center[[0,2]]+radius
    box[x]+=np.array(at)
    box[x,0]+=np.minimum(shift,0)
    box[x,1]+=np.maximum(shift,0)
    lo,hi=box[:,0],box[:,1]
    gap=np.maximum(0,np.maximum(lo[x,None]-hi[None,y],lo[None,y]-hi[x,None]))
    dist=np.linalg.norm(gap,axis=2)
    i,j=np.unravel_index(dist.argmin(),dist.shape)
    a,b=hits(box,x,y)
    return dict(n=int(len(x)*len(y)),candidates=len(a),lower_bound_mm=round(float(dist.min()),6),closest=[desc(x[i]),desc(y[j])],pairs=[[desc(i),desc(j)] for i,j in zip(a,b)][:8])
def bounds():
    # Maximum displacement from a pitch change, then enclose arbitrary azimuth.
    B=base.copy()
    for i in I[flying & (G!='UAV')]:
        g=G[i]
        if g[-1] in 'AB':
            r=np.linalg.norm(np.abs(B[i]-k.j[g]['p']).max(0)[1:])
            e=2*r*np.sin(np.radians(3)/2)
            B[i,:,1:]+=np.array([[-e],[e]])
        if g[-1]=='T' or k.j[g]['kind']=='slider':
            B[i,:,2]+=[-.8,.8]
        if g[-1] in 'ABT' or g.startswith('ROT'):
            r=np.linalg.norm(np.max(np.abs(B[i,:,:2]),axis=0))
            B[i,:,:2]=[[-r,-r],[r,r]]
    return B
def envelope():
    B=bounds()
    blades=np.array([p['name'].startswith('Pala kesimi') for p in parts])
    assert blades.sum()==20
    carrier=I[((~flying)&(S!='sky'))]
    stations=[]
    for h in [1,2]:
        layer=I[blades & np.isin(G,[f'R{h}A',f'R{h}B'])]
        z0=B[layer,0,2].min()
        z1=B[layer,1,2].max()
        radius=B[layer,1,0].max()
        def lower(j):
            r=np.linalg.norm(np.maximum(0,np.maximum(B[j,0,:2],-B[j,1,:2])))
            return np.hypot(max(0,r-radius),max(0,z0-B[j,1,2],B[j,0,2]-z1))
        a=min((float(lower(j)),int(j)) for j in carrier)
        stations.append(dict(radius_mm=float(radius),z0_mm=float(z0),z1_mm=float(z1),carrier_mm=a[0],nearest=desc(a[1])))
    # Bound the sphere in any orientation about the same reference as the film.
    radius=0.
    for i in I[flying]:
        delta=np.max(np.abs(B[i]-[0,0,485]),axis=0)
        if G[i][-1] in 'ABT' or G[i].startswith('ROT'):
            delta[1]=0 # X and Y are bounded by the same disk, not a rectangle.
        radius=max(radius,float(np.linalg.norm(delta)))
    rover=I[(~flying)&(G!='SHIELD')&(S!='sky')]
    # Advancing wheels rotate about Y. Overbound their entire possible rearward reach.
    xmin=float(base[rover,0,0].min())
    for i in I[S=='wheels']:
        if G[i] not in ('WL0','WL1','WL2','WR0','WR1','WR2'):continue
        c=np.array(k.j[G[i]]['p'])
        xmin=min(xmin,float(c[0]-np.linalg.norm(np.max(np.abs(base[i]-c),axis=0)[[0,2]])))
    frames=data('flight')['frames']
    dx=np.array([f['x'] for f in frames])*1000
    flight_rover=3000+xmin-max(dx)-radius
    flight_shield=4150+min(dx)-radius-base[G=='SHIELD',1,0].max()
    # Sky stage, folded mast and deployed wheels. Rotation of drums does not change
    # circular solids. Rigid stage vs rover only, lines are intentionally connected.
    mask=(S=='sky')&(G!='LINES')
    A=world(dict(MAST=-90))
    top=max(float(box(i,A[i])[1,2]) for i in I[S!='sky'])
    top=max(top,float(base[np.isin(S,['wheels','mobility']),1,2].max()+100))
    low=float(base[mask,0,2].min())
    X=float(np.abs(base[mask,:,0]).max())
    dz=float(np.abs(base[mask,:,2]-2150).max())
    terminal=data('descent')['frames']
    fly=[f for f in terminal if f['phase']=='flyaway']
    sep=min(1000*(f['stage']-f['z'])+2150-X*abs(np.sin(np.radians(f['pitch'])))-dz*abs(np.cos(np.radians(f['pitch'])))-top for f in fly)
    return dict(rotors=stations,axial_gap_mm=stations[1]['z0_mm']-stations[0]['z1_mm'],uav_radius_mm=radius,
        flight_rover_mm=flight_rover,flight_shield_mm=flight_shield,flight_samples=len(frames),
        sky_folded_mm=low-top,sky_departure_mm=sep,sky_samples=len(fly))
def finish():
    files=['cad/scene.json','sim/arm.json','sim/terrain.json','sim/flight.json','sim/descent.json','src/crosscheck.py']
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    out=dict(scene_hash=hashes['cad/scene.json'],hashes=hashes,results=results,common_calls=len(memo),errors=errors,sweeps=sweeps,
             envelope=env,drone_groups=u,drone_solids=int(flying.sum()),normal_count=len([x for x in results if not x.startswith('negative_')]))
    (ROOT/'kontrol/crosscheck.json').write_text(json.dumps(out,indent=1,ensure_ascii=False),'utf-8')
    return out
check('arrival',dict(MAST=-90,LIFT=100))
check('packed',dict(MAST=-90))
check('negative_mast_before_separation',dict(MAST=0))
check('surface',dict(MAST=0),'surface')
check('negative_drone_on_shield',dict(UAV=100),'shield')
sweeps=dict(shield_down=sweep(['SHIELD'],[0,0,-245]),shield_exit=sweep(['SHIELD'],[-4150,0,0],at=[0,0,-245]),drone_down=sweep(u,[0,0,-295],['SHIELD']),drone_exit=sweep(u,[-3000,0,0],['SHIELD'],at=[0,0,-295]))
env=envelope()
print(sweeps,env,flush=True)
finish()
for i in range(10,100,10):check('lift_'+str(i),dict(MAST=-90,LIFT=i),'lift')
for i in range(-90,1):check('mast_'+str(i),dict(MAST=i),'mast')
for i,t in enumerate(np.linspace(0,1,121)):
    check('scan_'+str(i),dict(PAN=-28+63*t*t*(3-2*t),TILT=18+8*np.sin(t*4)),'mast')
for i,f in enumerate(data('arm')['frames']):
    check('arm_'+str(i),k.arm(f),'arm')
print('arm+mast',len(results),len(memo),flush=True)
finish()
for i,f in enumerate(data('terrain')['frames']):
    q,_=k.road(f)
    check('road_'+str(i),q,'road')
print('complete',len(results),len(memo),len(errors),flush=True)
out=finish()
