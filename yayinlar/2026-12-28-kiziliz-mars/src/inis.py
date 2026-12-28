"""KIZILİZ R2.1 • İniş sekansı. src içinden python inis.py ile çalıştırın."""
import sys, math, subprocess, shutil
from cinema import Movie, smooth, frameat, transform, ROOT, np, Image, ImageDraw, av
import imageio_ffmpeg
OUT = ROOT/'medya'
OUT.mkdir(exist_ok=True)
fps=30
def camera(w,h):
    m=Movie(w,h)
    # Match the atmospheric horizon to the distant terrain. Keep the logo and
    # body legible in the ground dust and suppress flicker in the GIF palette.
    shader=(ROOT/'src/post.glsl').read_text(encoding='utf-8')
    shader=shader.replace('vec3(.92,.51,.3),vec3(.22,.135,.115),smoothstep(-.05,.95,ray.z)','vec3(.78,.42,.24),vec3(.12,.045,.039),smoothstep(.00,.66,ray.z)')
    shader=shader.replace('k*h*a*.97','k*h*a*.65').replace('*.013;','*.002;')
    shader=shader.replace('pixel=vec4(c,1);','pixel=vec4(clamp((c-.52)*1.115+.5+vec3(.014,.003,.006),0.,1.),1.);')
    ctx=m.r.ctx
    m.r.post=ctx.program(vertex_shader='#version 330\nout vec2 uv; void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*uv-1.,0,1);}',fragment_shader=shader)
    m.r.quad=ctx.vertex_array(m.r.post,[])
    return m

def scene(m,t):
    # R2.1 trajectory time, in seconds. Cuts keep the order of physical events.
    cuts=[0,1.4,3.6,4.9,6.0,7.8,10]
    j=int(np.searchsorted(cuts,t,side='right'))-1
    u=(t-cuts[j])/(cuts[j+1]-cuts[j])
    td=np.interp(t,cuts,[26.4,31.330163,38,47.1,49.45,55.2,55.2])
    f=frameat(m.des,td,m.des[-1]['t'])
    z=f['z'];v=f['stage'];s=f['payout'];dx=f['dx']
    if j<5:
        if td<31.330163: q=15+6*(td/31.330163)**(1/.68)
        elif td<37.330163: q=21+7*(td-31.330163)/6
        elif td<49.45: q=28+6*((td-37.330163)/(49.45-37.330163))**(1/.56)
        else: q=34+td-49.45
    else:q=40+5.35*u
    pose,eye,target,fov,mars,_,span,fog,o,sun=m.shot(q)
    fog=.010
    if j==0:
        a=1.01-.66*u
        eye=[6.90*math.sin(a),-6.90*math.cos(a),z+3.55-2.85*u];target=[0,0,z+1.35];fov=37
    elif j==1:
        # Zoom out at the rate of the cable payout.
        a=.35+.39*u
        r=6.90+1.10*s
        eye=[r*math.sin(a),-r*math.cos(a),z+.7+1.08*s]; target=[0,0,z+1.35+.49*s]
        fov=37+10*s/7;span=14.
    elif j==2:
        a=.23+.6*u
        eye=[5.55*math.sin(a),-5.55*math.cos(a),z+2.5-1.17*u]; target=[.02,0,z+.79]; fov=36
    elif j==3:
        eye=[2.01-.57*u,-2.46,.56];target=[.81,-1.04,.34+z*.58];fov=32
    elif j==4:
        eye=[-.45+3.66*u,-13.9+7.1*smooth((u-.24)/.76),1.05];target=[.18,0,4.35-3.52*smooth((u-.24)/.76)];fov=47-12*smooth((u-.20)/.8)
        span=22
    else:
        a=.44+.65*u
        eye=[6.68*math.sin(a),-6.68*math.cos(a),1.18+1.42*u];target=[.02,0,.83+.26*smooth(1.9*u)];fov=34
    im=m.r.render(pose,eye,target,fov,mars,q,span,fog,o,sun)
    w,h=im.size
    if j in (1,2,3):
        def proj(p):
            q=m.r.vp@np.r_[p,1];return tuple(np.rint([w*(.5+.5*q[0]/q[3]),h*(.5-.5*q[1]/q[3])]))
        ink=ImageDraw.Draw(im,'RGBA')
        for k,pts in [(63,[(-.85,0),(.76,-.62),(.76,.62)]),(64,[(-.85,.1)])]:
            for a,b in pts:
                p0=proj(transform(np.array([a,b,0]),o[k]));p1=proj(transform(np.array([a,b,1]),o[k]))
                if (m.r.vp@np.r_[transform(np.array([a,b,1]),o[k]),1])[3]>0 and j!=3:
                    ink.line([p0,p1],(48,35,29,180) if k==63 else (200,81,17,170),max(1,round(w/960)))
    return im,f,j
def preview():
    m=camera(640,480)
    sheet=Image.new('RGB',(1440,6*270))
    for i,t in enumerate((0,.48,.91,1.39,1.41,2.26,2.85,3.59,3.61,4,4.59,4.89,4.91,5.29,5.69,5.98,6,6.48,7.06,7.78,7.81,8.48,9.23,9.97)):
        im,f,j=scene(m,t)
        sheet.paste(im.resize((360,270)),(i%4*360,i//4*270))
    sheet.save(OUT/'plan.jpg',quality=91)


def gif(width=600,rate='25/2'):
    ff=imageio_ffmpeg.get_ffmpeg_exe()
    src=OUT/'KIZILIZ_Inis.mp4'
    name=OUT/'KIZILIZ_Inis.gif'
    subprocess.run([ff,'-y','-loglevel','error','-i',str(src),'-filter_complex_threads','4','-filter_complex',
        'fps='+rate+',scale='+str(width)+':-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:reserve_transparent=0[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle',
        '-an','-loop','0',str(name)],check=True)
    # Optional web compression, with the original frame count and timing.
    if shutil.which('gifsicle'):
        small=name.with_suffix('.tmp.gif')
        subprocess.run(['gifsicle','-O2','--lossy=120',str(name),'-o',str(small)],check=True)
        small.replace(name)
    print('GIF',name.stat().st_size)
def film():
    w,h=1440,1080
    m=camera(w,h)
    with av.open(str(OUT/'KIZILIZ_Inis.mp4'),'w',options={'movflags':'+faststart'}) as out:
        s=out.add_stream('libx264',rate=fps)
        s.width=w;s.height=h;s.pix_fmt='yuv420p';s.thread_count=5
        s.options={'crf':'15','preset':'fast','maxrate':'20000k','bufsize':'25000k'}
        for i in range(fps*10):
            im,f,j=scene(m,i/fps)
            if i==18:im.save(OUT/'Inis.jpg',quality=95,subsampling=0)
            for pkt in s.encode(av.VideoFrame.from_image(im)):out.mux(pkt)
            if i%60==0:print(i,flush=True)
        for pkt in s.encode():out.mux(pkt)
    gif()
if __name__=='__main__':
    if 'preview' in sys.argv:preview()
    elif 'gif' in sys.argv:gif()
    else:film()
