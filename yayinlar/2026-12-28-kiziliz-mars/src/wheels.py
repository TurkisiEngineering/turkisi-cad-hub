"""İki sıralı, fazı kaydırılmış, radyal altıgen boşluklu teker."""
from math import sin,cos,pi,degrees
N=20
A=36
WALL_FACTOR=.932
def build(m):
    for side,s in [('L',1),('R',-1)]:
        for i,x in enumerate([1100,0,-1100]):
            g='W'+side+str(i)
            y=s*1110
            def v(r,t,d):return (x+r*cos(t),y+s*d,300+r*sin(t))
            def ann(n,mat,r,ri,a,b):m.cyl(g,n,mat,v(0,0,a),v(0,0,b),r,ri)
            par=('ST'+side+str(i) if i!=1 else 'B_'+side)
            m.joint(g,par,(x,y,300),(0,1,0),-3600,3600)
            ann('Tahrik kovanı','alu',62,53,-115,90)
            for a,b in [(-115,-90),(15,89)]:ann('Geçme burcu','alu',53,42,a,b)
            ann('Hız halkası','copper',69,62,40,65)
            ann('Dış poyra kapağı','black',60,0,90,100)
            ann('Enkoder','alu',39,0,100,106)
            ann('Göbek ağ flanşı','alu',151,148,-97,97)
            for k in range(8):
                t=2*pi*k/8
                m.beam(g,'Esnek tel','alu',v(62,t,-36),v(148,t+.17,27),12,13)
                m.cyl(g,'Poyra cıvatası','steel',v(50,t,100),v(50,t,110),5)
            loops=[]
            for row in range(2):
                rc=191+54*row
                for k in range(N):
                    p=k+row*.5
                    loops.append([v(rc+A*dr*WALL_FACTOR,(p+du*WALL_FACTOR)*2*pi/N,-94) for du,dr in [(0,1),(.5,.5),(.5,-.5),(0,-1),(-.5,-.5),(-.5,.5)]])
            def hoop(r):return [v(r,2*pi*k/120,-94) for k in range(120)]
            for delta in [0,180]:
                def shift(pts):return [(xx,yy+delta*s,zz) for xx,yy,zz in pts]
                m.poly(g,'Kademeli petek 2×20','niti',shift(hoop(285)),(0,s*8,0),[shift(h) for h in [hoop(151)]+loops])
            ann('Çevresel esnek kuşak','ti',287,285,-115,115)
            for k in range(N):
                t=2*pi*k/N
                m.poly(g,'Çekiş pabucu','ti',[v(r,t+a,-114) for r,a in [(287,-.014),(300,-.009),(300,.009),(287,.014)]],(0,s*228,0))

