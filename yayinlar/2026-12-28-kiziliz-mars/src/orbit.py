"""KIZILİZ / yüzey aracının döngüsel 3B montaj sunumu.
src/orbit.py yol.mp4 veya src/orbit.py sayfa.jpg ile üretin.
Sunumda mafsal hareketi ile temsili patlatma ötelemesi ayrı hesaplanır.
"""
from cinema import K, Renderer, tr, model_buf, smooth, np, av, Image
from livery import graphics
from math import sin,cos,pi
from pathlib import Path
import sys

W,H=1536,1024
N=240
def setup():
    k=K()
    r=Renderer(k,W,H,3072)
    r.setscene(np.vstack([model_buf(k),graphics(k)]))
    return k,r

def shot(k,r,i):
    u=(i%N)/N
    phi=2*pi*u
    def open_(s):
        return smooth((u-.095-s)/.24)*smooth((.9+s*.2-u)/.235)
    a=open_(0)
    d=open_(.066)
    w=open_(-.042)
    q={'PAN':-34+37*sin(phi),'TILT':8-6*cos(phi*2),
       'HGA_AZ':-46*sin(phi),'HGA_EL':32*d,
       'ROT1':280*d,'ROT2':-280*d,'R1A':8*d}
    for g in ('WL0','WL1','WL2','WR0','WR1','WR2'):
        q[g]=-360*u
    pose={}
    for g,M in k.pose(q).items():
        system=k.systems[g]
        if system=='sky':continue
        sign=1 if g in ('L','B_L','STL0','STL2','WL0','WL1','WL2') else -1
        if g in ('LIFT','D_PIN'):shift=tr(0,0,-.09*a)
        elif system=='wheels':
            shift=tr([.24,0,-.24][int(g[-1])]*w,1.13*w*sign,-.11*a)
        elif system=='mobility':shift=tr(0,.54*a*sign,-.11*a)
        elif system=='arm':shift=tr(.85*d,-.1*d,.32*a)
        elif system=='mast':shift=tr(-.16*d,.13*d,.51*a)
        elif g=='SHIELD':shift=tr(0,0,-1.34*d)
        elif system=='drone':shift=tr(0,0,-.83*d)
        else:shift=tr()
        pose[g]=shift@M
    az=(-51+25*sin(phi-.52)+12*sin(.52))*pi/180
    el=(12+13*(1-cos(phi))*.5+6*sin(phi))*pi/180
    radius=6.70+2.35*w+.38*d+.08*sin(phi)
    focus=np.array([.025+.12*d,0.,.946-.06*d])
    camera=focus+radius*np.array([cos(az)*cos(el),sin(az)*cos(el),sin(el)])
    return r.render(pose,camera,focus,28.7,span=5.7,sun=[.59,-.82,.84])

if __name__=='__main__':
    path=Path(sys.argv[1])
    k,r=setup()
    if path.suffix.lower()=='.jpg':
        plan=Image.new('RGB',(1200,4*266))
        for j in range(12):
            im=shot(k,r,j*20)
            plan.paste(im.resize((400,266)),(j%3*400,j//3*266))
        plan.save(path,quality=93)
    elif path.suffix.lower()=='.mp4':
        with av.open(str(path),'w') as dest:
            stream=dest.add_stream('libx264',rate=30)
            stream.width,stream.height,stream.pix_fmt=W,H,'yuv420p'
            stream.thread_count=4
            stream.options={'crf':'14','preset':'fast'}
            for i in range(N):
                im=shot(k,r,i)
                for packet in stream.encode(av.VideoFrame.from_image(im)):
                    dest.mux(packet)
            for packet in stream.encode():dest.mux(packet)
    else:raise ValueError('mp4 veya jpg uzantısı kullanın')
