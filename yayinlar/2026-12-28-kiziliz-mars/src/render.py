"""Eş geometriden çevrimdışı OpenGL film ve ürün renderı."""
from pose import *
import moderngl as gl
from PIL import Image
import time
SRC=ROOT/'src'
def cam(position,target,up=[0,0,1]):
    z=unit(np.array(position)-target);x=unit(np.cross(up,z))
    m=np.eye(4);m[:3,:3]=np.stack([x,np.cross(z,x),z]);m[:3,3]=-m[:3,:3]@position
    return m
def proj(fov,aspect,n=.025,f=1400.):
    t=1/math.tan(math.radians(fov/2))
    return np.array([[t/aspect,0,0,0],[0,t,0,0],[0,0,-(f+n)/(f-n),-2*f*n/(f-n)],[0,0,-1,0]])
def shadow(sun,target,span):
    return np.diag([2/span,2/span,-1/32,1])@cam(target+sun*30,target)@np.eye(4)
def rgb(code):return np.array(list(bytes.fromhex(code)))/255
def buf(t,color,idx,mode=.55,nor=None):
    t=np.asarray(t).reshape(-1,3,3)
    if nor is None:
        n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n/=np.maximum(1e-16,np.linalg.norm(n,axis=1)[:,None]);nor=n[:,None,:]
    a=np.empty((len(t),3,11),dtype='f');a[:,:,:3]=t;a[:,:,3:6]=nor;a[:,:,6:9]=rgb(color) if isinstance(color,str) else color;a[:,:,9]=idx;a[:,:,10]=mode
    return a.reshape(-1,11)
def model_buf(k):
    m=[]
    for p,t in k.geometry():
        name=p['mat'];rough={'cyan':.14,'glass':.075,'ti':.42,'alu':.4,'steel':.26,'niti':.48,'gold':.38,'white':.78,'wire':.78,'black':.7}.get(name,.58)
        m.append(buf(t,PALETTE[name],k.groups.index(p['group']),rough))
    return np.vstack(m)
def write(prog,name,arr):
    if name in prog:prog[name].write(np.asarray(arr,dtype='f').swapaxes(-1,-2).copy().tobytes())
class Renderer:
    def __init__(self,k,width=1600,height=900,shadow_res=3072):
        self.k=k;self.ctx=c=gl.create_standalone_context();self.size=(width,height)
        self.aspect=width/height
        vert=(SRC/'vert.glsl').read_text()
        self.main=c.program(vertex_shader=vert,fragment_shader=(SRC/'frag.glsl').read_text())
        self.shade=c.program(vertex_shader=vert,fragment_shader='#version 330\nvoid main(){}')
        self.post=c.program(vertex_shader='#version 330\nout vec2 uv; void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*uv-1.,0,1);}',fragment_shader=(SRC/'post.glsl').read_text())
        self.quad=c.vertex_array(self.post,[])
        self.zmap=c.depth_texture((shadow_res,shadow_res));self.zmap.compare_func=''
        self.zmap.repeat_x=self.zmap.repeat_y=False;self.zmap.filter=(gl.LINEAR,gl.LINEAR)
        self.sfbo=c.framebuffer([],self.zmap)
        self.col=c.texture(self.size,4,dtype='f2');self.depth=c.depth_texture(self.size);self.depth.compare_func=''
        self.depth.repeat_x=self.depth.repeat_y=False
        self.fbo=c.framebuffer([self.col],self.depth)
        self.out=c.simple_framebuffer(self.size,components=3)
        self.setscene(model_buf(k))
    def setscene(self,bufdata,delta=None):
        if hasattr(self,'vbo'):
            for x in [self.vbo,self.vao,self.svao,self.off]:x.release()
        c=self.ctx;self.vbo=c.buffer(bufdata.astype('f').tobytes())
        self.off=c.buffer(bytes(len(bufdata)*12) if delta is None else delta.astype('f').tobytes())
        self.vao=c.vertex_array(self.main,[(self.vbo,'3f 3f 3f 1f 1f','position','normal','base','gid','finish'),(self.off,'3f','delta')])
        self.svao=c.vertex_array(self.shade,[(self.vbo,'3f 24x 1f 4x','position','gid'),(self.off,'3f','delta')])
        self.sep=0.
    def render(self,pose,eye,target,fov=36,mars=False,tm=0.,span=6.,fog=.026,extras={},sun=None,focus=None,up=[0,0,1]):
        sun=unit(sun if sun is not None else [.54,-.79,.8]);eye=np.array(eye);target=np.array(target)
        mats=np.tile(np.eye(4),(112,1,1))
        for i,g in enumerate(self.k.groups):mats[i]=pose.get(g,tr(0,0,-5000))
        for idx,mat in extras.items():mats[idx]=mat
        vp=proj(fov,self.aspect)@cam(eye,target,up)
        lt=shadow(sun,target if focus is None else np.array(focus),span);lt[2,3]-=30/32
        ctx=self.ctx;ctx.enable(gl.DEPTH_TEST);ctx.disable(gl.CULL_FACE)
        self.sfbo.use();self.sfbo.clear(depth=1)
        self.shade['separate'].value=self.sep;self.main['separate'].value=self.sep
        write(self.shade,'vp',lt);write(self.shade,'joints',mats);self.svao.render()
        self.zmap.use(0);self.fbo.use();self.fbo.clear()
        pro=self.main
        write(pro,'vp',vp);write(pro,'joints',mats);write(pro,'light',lt)
        pro['eye'].value=tuple(eye);pro['sun'].value=tuple(sun);pro['sunmap'].value=0;pro['fog'].value=fog;pro['mars'].value=int(mars)
        self.vao.render()
        ctx.disable(gl.DEPTH_TEST);self.out.use()
        pro=self.post;self.col.use(1);self.depth.use(2)
        pro['colbuf'].value=1;pro['zbuf'].value=2;pro['sun'].value=tuple(sun);pro['eye'].value=tuple(eye);pro['mars'].value=int(mars);pro['tm'].value=tm
        write(pro,'inv',np.linalg.inv(vp));self.quad.render(vertices=3)
        self.vp=vp
        return Image.frombytes('RGB',self.size,self.out.read(components=3,alignment=1),'raw','RGB',0,-1)
if __name__=='__main__':
    k=K();r=Renderer(k)
    im=r.render(k.pose(),[4.75,4.8,3.25],[0,0,.77],27)
    im.save(ROOT/'gorsel'/'sasi.png')
    im=r.render({g:v for g,v in k.pose().items() if g=='WL0'},[1.76,2.25,.73],[1.1,1.11,.3],32,span=1.35)
    im.save(ROOT/'gorsel'/'petek.png')

