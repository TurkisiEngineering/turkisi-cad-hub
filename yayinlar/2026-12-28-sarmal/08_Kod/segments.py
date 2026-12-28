"""Export 28 open-pose STEP links for a discrete bend study of SARMAL.

R and L are positive and negative X. Pivots y=10+36*(i-1) at z=0.
Exaggerated 0.9 mm tendon radius in the moving cells is a viewing aid.
Use B2 for physical dimensions. Shoulder feed y<10 is in the driver.
"""
from model import cq, arms, parts, block, cy, out, metal
folder=out/'Hareket'
folder.mkdir(exist_ok=True)
arms()
bellows={}
for s in cq.importers.importStep(str(out/'Koruk.step')).solids().vals():
    b=s.BoundingBox()
    side='R' if b.xmin>0 else 'L'
    j=round((b.ymin-10)/36)+1
    assert abs(b.ymin-(10+36*(j-1)))<1e-4 and abs(b.ylen-36)<1e-4
    bellows[side,j]=s
assert len(bellows)==24
for side,f in [('R',1),('L',-1)]:
    x,u=275*f,253*f
    for j in range(14):
        name=f'{side}{j:02d}'
        a=cq.Assembly(name=name)
        def add(n,s,col):
            assert s.isValid() and len(s.Solids())==1,n
            a.add(s,name=name+'_'+n,color=cq.Color(col))
        def old(n):
            s,col,_=parts['A'+side+'_'+n]
            add(n,s,col)
        y=10+36*(j-1)
        if j==0:
            old('mount')
            for angle in [45,135,225,315]: old('snap'+str(angle))
            add('blade',block(x,9,0,.3,2,24),metal)
        else:
            old('disc%02d'%(j-1))
            old('eye%02d'%(j-1))
            if j==13:
                for component in ('tip','ear0','ear1','tab','cap','grip'):old(component)
                add('blade',block(x,y+1,0,.3,2,24),metal)
                add('wire',cy(u,y,0,.5,6),'#E96225')
            else:
                add('blade',block(x,y+18,0,.3,36,24),metal)
                add('wire',cy(u,y,0,.9,36),'#E96225')
                add('bellows',bellows[side,j],['#39837E','#75A89C','#ECD7AF'][(j-1)//4])
        a.export(str(folder/(name+'.step')))
        print(name,len(a.children),flush=True)
