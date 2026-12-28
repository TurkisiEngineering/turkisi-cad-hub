"""Gövde baskısı için stüdyo katmanı. BRep ve parça kütlelerine eklenmez."""
from world import *
from PIL import Image,ImageFont,ImageDraw
def graphics(k):
    vertices=[]
    def label(origin,across,text,width,size):
        F=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',size)
        v=F.getbbox(text);u=Image.new('L',(v[2]-v[0],v[3]-v[1]))
        ImageDraw.Draw(u).text((-v[0],-v[1]),text,fill=255,font=F)
        b=np.asarray(u)>96
        for y,row in enumerate(b):
            borders=np.where(np.diff(np.r_[0,row,0])!=0)[0].reshape(-1,2)
            for l,r in borders:
                def pt(i,j):return np.array(origin)+width/u.width*((i-u.width*.5)*np.array(across)+np.array([0,0,u.height*.5-j]))
                a=pt(l,y);c=pt(r,y+1);vertices.extend([[a,pt(l,y+1),c],[a,c,pt(r,y)]])
    for sign in (-1,1):
        label([.694,sign*.6905,.92],[-sign,0,0],'KIZILİZ',.24,96)
        label([.694,sign*.6905,.848],[-sign,0,0],'TÜRKİŞİ ENGINEERING',.242,76)
        label([-.699,sign*.6905,.893],[-sign,0,0],'01',.152,112)
    label([1.0008,.182,.764],[0,1,0],'TÜRKİŞİ ENGINEERING',.46,76)
    return buf(vertices,'192d3a',k.groups.index('BODY'),.92)
if __name__=='__main__':
    k=K();r=Renderer(k,3840,2160,4096)
    v=np.vstack([model_buf(k),graphics(k)])
    r.setscene(v)
    pose={g:M for g,M in k.pose({'PAN':-22,'TILT':8}).items() if k.systems[g]!='sky'}
    for name,eye,tar,fov in [('Kimlik',[2.8,-4.69,1.83],[0,0,.998],34),('Detay',[1.71,-2.11,1.18],[.63,-.6,.884],15)]:
        im=r.render(pose,eye,tar,fov,span=4.6)
        im.resize((2880,1620),Image.Resampling.LANCZOS).save(ROOT/'gorsel'/(name+'.png'))
        im.resize((880,495),Image.Resampling.LANCZOS).save(ROOT/'kontrol'/(name+'.jpg'),quality=95)
    r.setscene(np.vstack([v,ground(),gear()]))
    extras={i:tr(0,0,-6000) for i in range(63,71)}
    im=r.render(pose,[4.85,-5.05,1.28],[-.02,0,1.032],26.8,True,sun=[.45,-.77,.53],extras=extras,fog=.031)
    im.resize((2880,1620),Image.Resampling.LANCZOS).save(ROOT/'gorsel'/'Mars.png')


