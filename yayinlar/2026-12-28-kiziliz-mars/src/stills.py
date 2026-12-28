from world import *
def setup(w,h):
    k=K();r=Renderer(k,w,h,4096)
    return k,r
if __name__=='__main__':
    k,r=setup(3200,1800)
    targets=[
    ('rover',[4.9,-5.45,2.65],[.02,0,1.01],26.7,{}),
    ('askida',[6.,-8.,4.4],[0,0,1.85],31,{'SKY':1450,'MAST':-90}),
    ('robot',[2.56,-1.85,1.63],[1.17,-.035,.865],33,{}),
    ('hava',[1.12,-1.34,.97],[0,0,.458],28,{'R1A':2.5,'ROT1':25,'ROT2':-25}),
    ('baslik',[.046,-.132,.519],[0,0,.477],33,{'R1A':3,'ROT1':-24,'ROT2':24}),
    ('kamera',[1.84,1.26,2.55],[.65,.33,2.1],23,{}),
    ('kademe',[4.35,4.15,4.27],[0,0,2.09],30,{})]
    for name,eye,t,fov,q in targets:
        pose=k.pose(q)
        if name=='askida':
            pose['LINES']=tr(0,0,1.18)@np.diag([1,1,(.65+1.45)/.65,1])@tr(0,0,-1.18)
        if name in ('hava','baslik'):pose={g:M for g,M in pose.items() if g=='UAV' or g.startswith(('ROT','R1','R2'))}
        elif name=='kademe':pose={g:M for g,M in pose.items() if g in ['SKY','DR0','DR1','DR2']}
        elif name!='askida':pose={g:M for g,M in pose.items() if k.systems[g]!='sky'}
        im=r.render(pose,eye,t,fov,span=.135 if name=='baslik' else (4.8 if name!='kamera' else 1.5))
        if name in ('baslik','hava'):im.resize((860,484)).save(ROOT/'kontrol'/(name+'.jpg'),quality=94)
        im.resize((2400,1350),Image.Resampling.LANCZOS).save(ROOT/'gorsel'/(name+'.png'))
    bufall=np.vstack([model_buf(k),ground(),gear()]);r.setscene(bufall)
    extras={i:tr(0,0,-6000) for i in range(63,71)}
    p={g:M for g,M in k.pose({'PAN':-18,'TILT':12}).items() if k.systems[g]!='sky'}
    t=time.perf_counter()
    im=r.render(p,[4.75,-4.77,1.23],[0,0,1.10],26,True,sun=[.5,-.77,.61],extras=extras,fog=.022)
    im.resize((2560,1440),Image.Resampling.LANCZOS).save(ROOT/'gorsel'/'Mars_Saha.png')
    im.resize((1104,621),Image.Resampling.LANCZOS).save(ROOT/'kontrol'/'test.jpg',quality=94)


