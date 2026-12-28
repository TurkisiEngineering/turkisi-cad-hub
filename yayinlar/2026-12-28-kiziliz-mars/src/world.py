"""Sayısal zemin, örnek alanı ve atmosferik giriş varlıkları."""
from render import *
from scipy.spatial import ConvexHull
from scipy.ndimage import gaussian_filter
RNG=np.random.default_rng(155)
def ball(c,s,rings=12,seg=24,ripple=0):
    a,b=np.meshgrid(np.linspace(-np.pi/2,np.pi/2,rings),np.linspace(0,2*np.pi,seg+1))
    p=np.stack([np.cos(b)*np.cos(a),np.sin(b)*np.cos(a),np.sin(a)],axis=-1)
    return grid(p*s+c)
def grid(p):
    return np.vstack([np.stack([p[:-1,:-1],p[1:,:-1],p[1:,1:]],axis=2).reshape(-1,3,3),np.stack([p[:-1,:-1],p[1:,1:],p[:-1,1:]],axis=2).reshape(-1,3,3)])
def lathe(curve,n=48):
    a,r=np.meshgrid(np.linspace(0,2*np.pi,n+1),np.array(curve)[:,0])
    return grid(np.stack([r*np.cos(a),r*np.sin(a),np.broadcast_to(np.array(curve)[:,1,None],a.shape)],axis=2))
def line(a,b,r,n=8):
    vec=np.array(b)-a
    return lathe([(r,0),(r,np.linalg.norm(vec))],n)@frame(vec).T+a
def ground():
    a=np.linspace(-1,1,211)
    x,y=np.meshgrid(5+120*a**3,120*a**3)
    radius=np.hypot(x-4,y)
    t=np.arctan2(y,x-4)
    z=np.zeros_like(x)-.001
    for i in range(1,6):
        z+=np.minimum(1,np.maximum(0,np.maximum(abs(y)-2,np.abs(x-5)-10)/6))*(np.sin(x*.35*i+y*.63)*np.cos(y*.74*i)*.17/i)
    for r0,height,phase in [(33,4.2,0),(54,7.4,2),(86,13,4)]:
        h=height*(1.3+.37*np.cos(4*t+phase)+.49*np.sin(13*t+phase)+.19*np.cos(27*t)+.14*np.sin(39*t)+.055*np.sin(77*t))
        z+=.31*h*np.exp(-((radius-r0+np.cos(7*t)*7)/9)**2)
    z+=RNG.normal(0,.12,z.shape)*np.clip((radius-13)/10,0,1)
    z+=RNG.normal(0,.003,z.shape)*np.clip(abs(y)-1.6,0,1)
    a=[buf(grid(np.stack([x,y,z],axis=-1)),'955236',60,10)]
    # Yamacın arka tarafında ufka kadar uzanan taban
    a.append(buf(grid(np.array([[[-2500,-2500,-.45],[-2500,2500,-.45]],[[2500,-2500,-.45],[2500,2500,-.45]]])),'af6e47',60,10))
    for x0,y0,rx,ry,h in np.array(data('terrain')['rocks'])*.001:
        a.append(buf(ball([x0,y0,0],[rx,ry,h],22,32),'774c3c',61,10))
    x,y,z,r=np.array(data('arm')['rock'])*.001
    a.append(buf(ball([5+x,y,z],[r]*3,22,36),'94604b',62,10))
    for i in range(6):
        off=(i-3)*.004
        a.append(buf(line([5+x-.066,y-.135+off,.130],[5+x-.032,y+.01+off,.197],.003),'d9b283',62,.95))
    # Rüzgarla aşınmış bloklar ve küçük, kırık taşlar.
    stones=[]
    for i in range(24):
        p=RNG.uniform(-1,1,(16,3));p[:,2]*=.72
        stones.append(p[ConvexHull(p).simplices])
    for i in range(3000):
        xc,yc=RNG.uniform([-13,-14],[23,14])
        size=.018+RNG.random()**6*.45
        if abs(yc)<1.75 and -2<xc<15:size*=.038
        if -.35<yc<.35 and 4<xc<11:continue
        if abs(yc)<2:size*=.54
        stone=stones[i%len(stones)]*size+[xc,yc,0]
        a.append(buf(stone,RNG.choice(['6a483e','815547','985e44','aa6b52','684239']),60,10))
    return np.vstack(a)
def gear():
    a=[]
    for x,y in [(.76,-.62),(.76,.62),(-.85,0),(-.85,.1)]:
        a.append(buf(line((x,y,0),(x,y,1),.006 if y!=.1 else .008),'32333a' if y!=.1 else 'f68139',63 if y!=.1 else 64,.6))
    for x in [-1.19,-.89,.89,1.19]:
        for y in [-1.3,1.3]:
            d=[0,np.sign(y)*.259,-.966]
            for r,l,c in [(.065,.34,'ff8b37'),(.042,.19,'ffe89f')]:
                a.append(buf(lathe([(r,0),(r*.7,l*.18),(.002,l)],12)@frame(d).T+[x,y,1.66],c,65 if abs(x)>1 else 66,12))
    a.append(buf(line([0,0,0],[0,0,1],.003),'f1a759',67,.4))
    # İki parçalı giriş kabuğu ve süpersonik paraşüt temsili
    a.append(buf(lathe([(0,.012),(.76,.124),(2.54,.51),(2.62,.58),(2.62,.68),(2.49,.7),(0,.30)]),'5c4541',68,.86))
    a.append(buf(lathe([(2.62,.68),(2.53,1.75),(1.8,3.25),(.8,3.75),(.46,3.8),(.46,4.04),(0,4.04)]),'eee7d9',69,.75))
    for z,r in [(1.,2.6),(1.67,2.544),(3.25,1.816),(3.62,1.08)]:a.append(buf(lathe([(r,z),(r,z+.037)]),'c57944',69,.46))
    for i in range(36):
        angles=np.linspace(i*np.pi/18,(i+1)*np.pi/18,5)
        color='d14723' if (i%7 in [1,2,3] or i%11==4) else 'e7daca'
        for shape in [[(1.1,5.3),(3,5.1),(6,4.27),(8.9,2.4),(10,1.05)],[(10,.6),(9.95,-.33)]]:
            S=np.array(shape);v=np.zeros((len(shape),len(angles),3));rr=S[:,0,None]*(1+np.sin(np.linspace(0,np.pi,5))*.023)
            v[:,:,0]=rr*np.cos(angles);v[:,:,1]=rr*np.sin(angles);v[:,:,2]=S[:,1,None]+np.sin(np.linspace(0,np.pi,5))*.11
            a.append(buf(grid(v),color,70,.84))
        a.append(buf(line([.0,.0,-27],[9.95*np.cos(angles[0]),9.95*np.sin(angles[0]),-.33],.026,4),'ded9c2',70,.63))
    a.append(buf(line([0,0,-31.1],[0,0,-27],.102),'d28963',70,.64))
    return np.vstack(a)

