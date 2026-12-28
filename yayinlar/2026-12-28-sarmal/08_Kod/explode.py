"""Orthographic CAD presentation. Rasterize the individual STL meshes with a depth buffer.
The displacements are for illustration only, not collision-free assembly instructions."""
import os,sys,json,math,subprocess as sp
from pathlib import Path
import numpy as np
from numba import njit
from PIL import Image,ImageFont,ImageDraw
import imageio_ffmpeg
root=Path(__file__).resolve().parents[1]; out=root/'06_Studio'
paper=(243,240,232);ink='#15383A';accent='#B8502F'
@njit(cache=True)
def draw(data,move,W,H,scale,offset):
    depth=np.full((H,W),-2000.,np.float32)
    img=np.empty((H,W,3),np.uint8)
    for i in range(len(data)):
        t=data[i];j=int(t[12]);mx=move[j,0];my=move[j,1];mz=move[j,2]
        ax=(t[0]+mx)*scale+offset[0];ay=(t[1]+my)*scale+offset[1];az=t[2]+mz
        bx=(t[3]-t[0])*scale;by=(t[4]-t[1])*scale;bz=t[5]-t[2]
        cx=(t[6]-t[0])*scale;cy=(t[7]-t[1])*scale;cz=t[8]-t[2]
        det=bx*cy-by*cx
        if abs(det)<1e-7:continue
        x1=max(0,math.ceil(ax+min(0.,bx,cx)));x2=min(W,math.floor(ax+max(0.,bx,cx))+1)
        y1=max(0,math.ceil(ay+min(0.,by,cy)));y2=min(H,math.floor(ay+max(0.,by,cy))+1)
        for y in range(y1,y2):
            for x in range(x1,x2):
                u=((x-ax)*cy-(y-ay)*cx)/det
                if u<0:continue
                v=((y-ay)*bx-(x-ax)*by)/det
                if v<0 or u+v>1:continue
                z=az+u*bz+v*cz
                if z>depth[y,x]:
                    depth[y,x]=z
                    for k in range(3):img[y,x,k]=t[9+k]
    for y in range(H):
        for x in range(W):
            z=depth[y,x]
            if z<-1900:
                img[y,x,0]=243;img[y,x,1]=240;img[y,x,2]=232
            else:
                dark=0.
                for d in (1,4,10,21):
                    if x>d and x<W-d and y>d and y<H-d:
                        for zz in (depth[y,x+d],depth[y+d,x],depth[y,x-d],depth[y-d,x]):
                            if zz-z>2*d/scale:dark+=.033 if d>1 else .102
                            elif d==1 and z-zz>22:dark+=.102
                for k in range(3):img[y,x,k]=int(img[y,x,k]*(1-dark))
    return img
parts=json.loads((root/'09_Kontrol/parts.json').read_text())
def load(view,section=False):
    n=np.array(view,float);n/=np.linalg.norm(n)
    u=np.cross([0,0,1],n);u/=np.linalg.norm(u)
    mat=np.array([u,np.cross(u,n),n]).T
    rows=[];deltas=[];phases=[]
    for p in parts:
        g=p['group'];name=p['name']
        if section and (g in ['lid','pads'] or name in ['F03_wall','F05_base']):continue
        f=root/'08_Kod'/'mesh'/(name+'.stl')
        stl=np.fromfile(str(f),dtype=[('n','<3f'),('v','<9f'),('attr','<u2')],offset=84)
        vertices=stl['v'].reshape((-1,3,3)).astype(float)
        # Cut away upper half of the flexible shell only
        if section and g=='fold':
            ok=vertices[:,:,2].mean(axis=1)<=0;stl=stl[ok];vertices=vertices[ok]
        norm=stl['n']@mat
        shade=.68+.32*np.maximum(0,norm@[-.36,-.63,.684])+.13*(-norm[:,1])
        color=np.array(list(bytes.fromhex(p['color'][1:])))
        if g=='line':color=np.array([255.,124.,22.])
        rgb=np.clip(shade[:,None]*color+16*np.power(np.maximum(norm@[-.23,-.38,.894],0),20)[:,None],0,255)
        centroid=np.mean(p['box'][::3])
        sign=1 if centroid>0 else -1
        m,h={'lid':((0,0,330),4),'frame':((0,0,-95),-1),'drive':((-480,-50,64),0),'spool':((-480,-50,180),0),'rollers':((0,0,98),1),'line':((0,0,137),2),'float':((0,0,105),1),'armL':((-76,66,0),2),'armR':((76,66,0),2),'fold':((sign*156,66,110),3),'pads':((0,130,50),4)}[g]
        if name.startswith(('AR','AL')) and g=='pads':m=(sign*80,167,0)
        rows.append(np.column_stack(((vertices@mat).reshape((-1,9)),rgb,np.full(len(stl),len(deltas)))))
        deltas.append(np.array(m)@mat);phases.append(h)
    return np.vstack(rows).astype('f'),np.array(deltas),np.array(phases)
def font(size,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/'+('arialbd' if bold else 'arial')+'.ttf',size)
def smooth(x):
    x=np.clip(x,0,1);return x*x*(3-2*x)
def plate(t,section=False):
    W,H=1440,900
    frac=1-smooth((t-.9-1.05*phases)/1.55)
    frac[phases<0]=1-smooth((t-.7)/6.2)
    if section:frac[:]=0
    move=deltas*frac[:,None]
    s=1.44 if section else .855+.29*smooth((t-5.3)/1.85)
    coords=data[:,0:3]+move[data[:,12].astype(int)]
    lo=coords[:,:2].min(axis=0);hi=coords[:,:2].max(axis=0)
    s=min(s,1020/(hi[0]-lo[0]),782/(hi[1]-lo[1]))
    a=np.array([873,453])-s*(lo+hi)*.5
    im=Image.fromarray(draw(data,move,W*2,H*2,s*2,a*2)).resize((W,H),Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(im)
    def label(x,y,value,size,col=ink,b=False):d.text((x,y),value,font=font(size,b),fill=col)
    label(42,42,'S A R M A L     /     B',23,ink,True)
    label(42,99,'İç yapı' if section else 'Montaj',54,ink,True)
    label(44,170,'ÜST KESİT   /   02' if section else 'PATLATILMIŞ GÖRÜNÜM',17,accent,True)
    items=['Tek motor ve tambur','Yüzer makara','Ortak çekme teli','Yay çelik şerit','Körük ve kılavuz'] if section else ['Tahrik kartuşu','Makara ve kızak','Omurga ve tel','Körükler','Kapak ve pedler']
    for j,name in enumerate(items):
        y=295+73*j; act=section or t>1+1.05*j
        d.line((42,y-18,314,y-18),'#CFCBBF',1)
        label(43,y,'0'+str(j+1),18,accent if act else '#928F86',True)
        label(87,y-1,name,20,ink,act)
    label(42,745,'230 katı    /    1 motor',21,ink,True)
    label(42,786,'Tezgâh prototipi  ·  Sayısal model',16)
    label(42,811,'İnsan kullanımı için doğrulanmadı.',16)
    d.line((42,859,1397,859),'#CCC7BB',2)
    d.line((42,859,42+1355*min(1,t/8),859),accent,3)
    label(987,807,'Üst yarı ve kapak gizlendi' if section else 'Parça hareketleri montaj sırasını temsil eder.',16)
    return im
data,deltas,phases=load([.56,1.,1.06])
print(data.shape,flush=True)
plate(0).save(out/'Patlatilmis.png')
D0=data,deltas,phases
data,deltas,phases=load([.13,.38,1],True);plate(8,True).save(out/'IcYapi.png')
data,deltas,phases=D0
print('posters ok',flush=True)
if '--stills' not in sys.argv:
    ff=imageio_ffmpeg.get_ffmpeg_exe()
    proc=sp.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-s','1440x900','-pix_fmt','rgb24','-r','18','-i','-','-an','-vcodec','libx264','-crf','18','-threads','2','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Montaj.mp4')],stdin=sp.PIPE)
    for i in range(144):
        proc.stdin.write(plate(i/18).tobytes())
        if i%24==0:print(i,flush=True)
    proc.stdin.close();assert proc.wait()==0
