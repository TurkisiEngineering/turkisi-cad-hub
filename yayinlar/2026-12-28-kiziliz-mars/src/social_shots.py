"""KIZILİZ R2.1 • 30 fps, 1080 x 900 sosyal yayın penceresi.
python src/social_shots.py Orbit.mp4 Sahne.mp4
Çıktıyı bir 1080 x 1920 kompozisyonda 455 piksel üst ofsetle kullanın.
"""
from cinema import Movie, av, np, Image, smooth, tr, Renderer
from pathlib import Path
import sys
W,H=1080,900
scenes=[
    (147,183,17.85,20.85),(183,225,21.47,27.5),
    (225,260,53.0,56.25),(260,285,56.65,58.84),
    (285,326,62.34,66.25),(326,353,66.8,68.57),
    (353,391,78.67,80.88),(391,423,81.0,83.87),
    (423,500,0,0),(500,538,84.08,86.93),(538,566,87.05,90.55),
    (566,616,0,0),(616,675,98.3,103.85)]
class Roll(Movie):
    def __init__(self):
        super().__init__(W,H)
        self.studio=self.r
        self.blank={i:tr(0,0,-10000) for i in range(60,72)}
    def frame(self,i):
        A,B,start,end=next(x for x in scenes if x[0]<=i<x[1])
        u=(i-A)/(B-A-1)
        t=start+(end-start)*u
        if A==423:
            k=self.k
            q={'R1A':-3.8+12*smooth(u*1.5),'ROT1':-35+57*u,'ROT2':35-57*u}
            pose={g:M for g,M in k.pose(q).items() if g=='UAV' or g.startswith(('ROT','R1','R2'))}
            eye=[.047-.054*u,-.157+.021*u,.522-.024*u]
            return self.studio.render(pose,eye,[0,0,.477],34,span=.15,extras=self.blank)
        if A==566:
            k=self.k
            pose=k.pose({'MAST':-90})
            a=smooth(u)
            for g in pose:
                sysid=k.systems[g]
                sign=1 if g in ('L','B_L','STL0','STL2','WL0','WL1','WL2') else -1
                e={'body':[0,0,.14],'sky':[0,0,1.16],'drone':[0,0,-.59],'arm':[.86,0,.19],'mast':[0,.96,.54],'mobility':[0,.46*sign,0],'wheels':[0,1.04*sign,0]}[sysid]
                pose[g]=tr(*(np.array(e)*a))@pose[g]
            center=np.array([0,0,1.26+.25*a])
            eye=center+np.array([4.6+1.6*u,-5.3+1.25*u,1.98])*(1+.58*a)
            return self.studio.render(pose,eye,center,32,span=5.6,extras=self.blank)
        pose,eye,target,fov,mars,_,span,fog,o,sun=self.shot(t)
        target=np.array(target,dtype=float)
        eye=np.array(eye,dtype=float)
        if A==147:fog=.005;fov=26.5
        if A==183:fog=.008;fov=25+10*u
        if A==225:target[0]-=.48;target[2]=1.08;fov=33
        if A==260:target[2]=.49;fov=27
        if A==285:target[2]=.85;fov=38
        if A==326:fov=26
        if A==353:eye=[10.74,-.34,.21];target=[9.17,0,.287];fov=25
        if A==391:eye=[7.16,.7,.4];target=[9.41,0,.302];fov=24
        if A==500:fov=27+u*2
        if A==538:fov=21.3
        if A==616:
            x=12.15+1.85*(t-98)/6
            eye=[x+4.55-1.5*u,-4.15-u,1.22+.79*u]
            target=[x,0,1.02];fov=32;fog=.017
        return self.r.render(pose,eye,target,fov,mars,t,span,fog,o,sun)

def main(src,dest):
    roll=Roll()
    with av.open(str(src)) as avin,av.open(str(dest),'w') as avout:
        stream=avout.add_stream('libx264',rate=30)
        stream.width,stream.height,stream.pix_fmt=W,H,'yuv420p'
        stream.options={'crf':'14','preset':'veryfast'}
        stream.thread_count=4
        def put(im):
            for packet in stream.encode(av.VideoFrame.from_image(im)):avout.mux(packet)
        samples=iter([round(t) for t in np.linspace(0,239,147)])
        j=next(samples)
        for i,frame in enumerate(avin.decode(video=0)):
            if i==j:
                im=frame.to_image()
                put(im.crop((153,0,1383,1024)).resize((W,H),Image.Resampling.LANCZOS))
                j=next(samples,None)
        assert j is None
        for i in range(147,675):
            put(roll.frame(i))
            if i%90==0: print(i,flush=True)
        for packet in stream.encode():avout.mux(packet)
if __name__=='__main__':
    if sys.argv[2].endswith('.jpg'):
        r=Roll()
        im=Image.new('RGB',(6*200,7*167))
        for j,(a,b,_,_) in enumerate(scenes):
            for l,i in enumerate([a,(a+b)//2,b-1]):
                im.paste(r.frame(i).resize((200,167)),((j%2*3+l)*200,j//2*167))
        im.save(sys.argv[2],quality=92)
    else:main(*sys.argv[1:])
