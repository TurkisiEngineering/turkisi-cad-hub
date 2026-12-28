"""MİHENK 30 Rev C | CAD camera tracks, dimensions in mm."""
import sys, time, json
from pathlib import Path
import numpy as np
import imageio_ffmpeg as video
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import vtkmodules.vtkRenderingOpenGL2
from vtkmodules.vtkRenderingCore import vtkActor, vtkPolyDataMapper, vtkRenderer, vtkRenderWindow, vtkWindowToImageFilter, vtkLight, vtkTexture
from vtkmodules.vtkCommonCore import vtkPoints
from vtkmodules.vtkCommonDataModel import vtkPolyData, vtkCellArray, vtkImageData
from vtkmodules.vtkFiltersCore import vtkCleanPolyData, vtkPolyDataNormals
from vtkmodules.vtkFiltersSources import vtkPlaneSource
from vtkmodules.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
T=time.monotonic()
R=Path(__file__).resolve().parent
C=R.parent/'03_CAD'
W,H=1600,900
fps,nframes=30,240
ren=vtkRenderer();ren.SetBackground(.027,.073,.122);ren.SetBackground2(.136,.245,.32);ren.GradientBackgroundOn()
win=vtkRenderWindow();win.SetOffScreenRendering(True);win.SetSize(W,H);win.SetMultiSamples(4);win.AddRenderer(ren)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn()
for p,col,i in [((-3,-4,6),(1,.97,.93),.76),((5,-2,1),(.72,.88,1),.46),((-1,5,3),(.81,.94,1),.78),((-6,3,1),(.6,1,1),.24),((1,-7,-.25),(.88,.97,1),.24)]:
    l=vtkLight();l.SetPosition(*p);l.SetColor(*col);l.SetIntensity(i);ren.AddLight(l)

def solid(n,col):
    tri=np.fromfile(str(C/'Mesh'/(n+'.stl')),dtype=np.dtype([('n','3f4'),('v','(3,3)f4'),('s','u2')]),offset=84)
    pts=vtkPoints();pts.SetData(numpy_to_vtk(tri['v'].reshape(-1,3).copy(),deep=True))
    cells=vtkCellArray();cells.SetData(3,numpy_to_vtkIdTypeArray(np.arange(len(tri)*3,dtype=np.int64),deep=True))
    pol=vtkPolyData();pol.SetPoints(pts);pol.SetPolys(cells)
    if len(tri)<350000:
        clean=vtkCleanPolyData();clean.SetInputData(pol);clean.Update()
        norm=vtkPolyDataNormals();norm.SetInputConnection(clean.GetOutputPort());norm.SetFeatureAngle(33);norm.SplittingOn();norm.ConsistencyOff();norm.Update()
        pol=norm.GetOutput()
    else:pol.GetCellData().SetNormals(numpy_to_vtk(tri['n'].copy(),deep=True))
    mapper=vtkPolyDataMapper();mapper.SetInputData(pol)
    obj=vtkActor();obj.SetMapper(mapper)
    prop=obj.GetProperty();prop.SetInterpolationToPhong()
    prop.SetColor(*[int(col[i:i+2],16)/255 for i in (1,3,5)])
    metal=col in ('#D5DBDF','#BE874C','#96A5AD')
    prop.SetAmbient(.24);prop.SetDiffuse(.8);prop.SetSpecular(.47 if metal else .16);prop.SetSpecularPower(18 if metal else 38)
    ren.AddActor(obj);return obj

parts={a['id']:(solid(a['id'],a['color']),a['group']) for a in json.loads((C/'manifest.json').read_text(encoding='utf8'))}
assert len(parts)==324
def plane(name,group,im,p,q,s,unlit=True):
    p0=vtkPlaneSource();p0.SetOrigin(*p);p0.SetPoint1(*q);p0.SetPoint2(*s);p0.Update()
    mapper=vtkPolyDataMapper();mapper.SetInputData(p0.GetOutput())
    tex=vtkTexture();data=vtkImageData();data.SetDimensions(*im.size,1)
    data.GetPointData().SetScalars(numpy_to_vtk(np.asarray(im)[::-1].copy().reshape(-1,3),deep=True))
    tex.SetInputData(data);tex.InterpolateOn();tex.RepeatOff()
    obj=vtkActor();obj.SetMapper(mapper);obj.SetTexture(tex)
    if unlit:obj.GetProperty().LightingOff()
    else:
        prop=obj.GetProperty();prop.SetAmbient(.24);prop.SetDiffuse(.80);prop.SetSpecular(.16);prop.SetSpecularPower(38)
    ren.AddActor(obj);parts[name]=obj,group
def mark(name,group,rows,x,y,z,w,h,bg='#E7ECE9'):
    im=Image.new('RGB',(4*w,4*h),bg);d=ImageDraw.Draw(im)
    for tx,ty,label,mm,col in rows:
        d.text((4*tx,4*ty),label,anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',4*mm),fill=col)
    plane(name,group,im,(x,y,z),(x+w,y,z),(x,y,z+h),False)
mark('badge','Enclosure',[(174,43,'TÜRKİŞİ',66,'#20323F'),(174,103,'E N G I N E E R I N G',21,'#008E83'),(510,50,'MİHENK  30',33,'#20323F'),(510,92,'TPV    /    28 D',18,'#516373')],-756,-209.1,-57,650,137)
mark('dry','Dryer',[(45,23,'82 °C',18,'#F0FBFF')],-287,-83.3,830,90,46,'#101A22')
mark('door1','Enclosure',[(129,22,'01    /    CONTROL',18,'#687E85')],-996,-296.25,-354,258,44)
mark('door2','Enclosure',[(129,22,'02    /    SERVICE',18,'#687E85')],-27,-296.25,-354,258,44)
for i in range(3):mark('G%d_label'%(i+1),'Shroud',[(41,18,'Z0%d'%(i+1),19,'#20323F')],240+i*250,-126.2,-15,82,36)
s=2048
v=np.linspace(-19000,19000,s,dtype=np.float32);X=v[None,:]+65;Y=-v[:,None]
field=np.exp(-((X/2450)**2+(Y/2350)**2));contact=1-.83*np.exp(-((X/1030)**4+(Y/345)**2))-.12*np.exp(-((X/1350)**4+(Y/495)**2))
ground=np.stack([(a+b*field)*contact for a,b in [(7,48),(19,70),(31,69)]],-1)
plane('floor','Studio',Image.fromarray(np.clip(ground,0,255).astype(np.uint8)),(-19000,-19000,-1001),(19000,-19000,-1001),(-19000,19000,-1001))
grab=vtkWindowToImageFilter();grab.SetInput(win);grab.SetInputBufferTypeToRGB();grab.ReadFrontBufferOff();grab.ShouldRerenderOff()
def ease(x):
    v=max(0,min(1,x));return v*v*v*(10-15*v+6*v*v)


# Kinematik bir patlatma gösterimi. Bakım veya söküm talimatı değildir.
from functools import lru_cache
import subprocess
@lru_cache(None)
def f(size,face='b'):
    return ImageFont.truetype('C:/Windows/Fonts/'+dict(b='segoeuib',r='segoeui',m='consola',h='segoeuiz')[face]+'.ttf',size)
white='#f4f9fd';mint='#4df0d3';gray='#b0c7d5';dim='#547486';warm='#ffbb76'
def label(d,x,y,s,sz,fill=white,face='b',anchor='lm'):
    d.text((int(x),int(y)),s,font=f(sz,face),fill=fill,anchor=anchor)
def bar(d,x,y,l,col):
    d.rectangle([int(x),int(y),int(x+l),int(y+3)],fill=col)
def brand(d):
    for j in range(3):
        x=66+14*j
        d.polygon([(x,72),(x+9,72),(x+20,43),(x+11,43)],mint)
    label(d,136,55,'TÜRKİŞİ',30)
    label(d,265,57,'ENGINEERING',23,gray,'r')
    label(d,1536,58,'TPV    /    REV C',24,gray,'m','rm')
def E(t,a,b):return ease((t-a)/(b-a))
def shift(g,n):
    if g=='Enclosure':
        if n.startswith(('MP7','MP8')) or n=='badge':return -860,300,675
        if n.startswith(('MP1','MP2','MP3','MP4','MP9','door')) and n!='MP94':return -790,-700,-240
        return -535,810,-150
    if g=='Shroud':return (int(n[1])-1)*175+90,250,840
    return dict(Drive=(-840,0,130),Rotor=(-475,0,0),Head=(1410,0,0),Die=(1690,0,0),
        Screw=(1080,0,0),Control=(-320,-840,150),Feed=(0,0,310),Air=(280,-560,-210),
        Dryer=(0,0,625),Zone1=(-50,0,340),Zone2=(50,0,340),Zone3=(150,0,340)).get(g,(0,0,0))
for n,(a,g) in parts.items():
    if g=='Screw':
        p=a.GetProperty();p.SetColor(.61,.78,.87);p.SetSpecular(.8);p.SetSpecularPower(12)
track={n:np.array(shift(g,n)) for n,(o,g) in parts.items()}
def scene(t):
    e=E(t,1.02,2.64)-E(t,5.24,7.05)
    move=E(t,.88,2.45)-E(t,5.35,7.02)
    head=1-E(t,.98,1.77)+E(t,6.44,7.2)
    z=E(t,2.64,3.42)-E(t,4.83,5.56)
    rot=E(t,0,3.50)-E(t,4.72,8)
    az=32-26*rot+5*np.sin(t*np.pi/4)
    el=15+9*move-14*z
    az,el=np.radians([az,el]);eye=np.array([np.sin(az)*np.cos(el),-np.cos(az)*np.cos(el),np.sin(el)])
    right=np.array([np.cos(az),np.sin(az),0.]);up=np.cross(eye,right)
    roll=(11-18*E(t,2.8,5.4))*z
    h=(2680+1330*move)*np.exp(-3.54*z)
    c0=np.array([0,0,68])-right*940
    c1=np.array([310,0,290])
    target=(1-z)*(c0*(1-move)+c1*move)+z*np.array([1080+92+605*E(t,2.74,5.55),0,0])
    for n,(o,g) in parts.items():
        v=e
        if g in ('Head','Die','Shroud','Enclosure','Control'):v=E(t,.97,2.1)-E(t,5.9,7.03)
        if g=='Screw':v=E(t,1.68,2.62)-E(t,5.24,6.27)
        if g=='Studio':v=0
        o.SetPosition(*(v*track[n]))
        o.SetVisibility(z<.915 or g=='Screw')
        if g=='Screw':o.SetOrientation(-360*1.265*t,0,0)
    cam.SetPosition(*(target+eye*9000));cam.SetFocalPoint(*target);cam.SetViewUp(*up);cam.Roll(roll)
    cam.SetParallelScale(h/2);cam.SetClippingRange(1000,32000)
    win.Render();grab.Modified();grab.Update()
    pixels=vtk_to_numpy(grab.GetOutput().GetPointData().GetScalars()).reshape(H,W,3)
    im=Image.fromarray(pixels[::-1].copy());d=ImageDraw.Draw(im)
    if z<.046 or z>.92:brand(d)
    if head>.001:
        x=64-780*(1-head)
        label(d,x+2,265,'TEK VİDALI TPV EKSTRÜDERİ',27,mint)
        label(d,x-6,351,'MİHENK',118)
        label(d,x+484,351,'30',118,mint)
        bar(d,x+3,449,600,dim);bar(d,x+3,449,95,mint)
        for j,(a,b) in enumerate([('Ø30 mm','Vida çapı'),('28 D','Etkin boy'),('3 bölge','Isıtma')]):
            label(d,x+4+j*214,514,a,41)
            label(d,x+5+j*214,563,b,25,gray,'r')
        label(d,x+4,818,'324 BİLEŞEN    /    SOLIDCRAFT',24,gray,'m')
    if head<.001 and z<.046:
        label(d,65,825,'324',43,mint)
        label(d,157,830,'CAD bileşeni',29)
        label(d,1535,826,'PATLATILMIŞ GÖRÜNÜM' if t<4 else 'MONTAJ',24,white,'b','rm')
    if z>.92:
        j=0 if t<3.51 else 1 if t<4.22 else 2
        label(d,65,160,'Ø30 mm   /   840 mm',39)
        label(d,1535,163,'S01   /   PROSES VİDASI',24,mint,'m','rm')
        for k,(name,ln) in enumerate([('Besleme',180),('Sıkıştırma',240),('Ölçüm',420)]):
            x=68+int(1460*[0,180,420][k]/840);size=1460*ln/840
            col=(mint,mint,warm)[k] if k==j else gray
            label(d,x,753,name,32,col);label(d,x,820,str(ln)+' mm',24,col,'m')
            bar(d,x,789,size-10,col if k==j else dim)
    return im

def gif(src,dst):
    cmd=[video.get_ffmpeg_exe(),'-loglevel','error','-y','-i',str(src),'-filter_complex',
         'fps=20,scale=896:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=224:reserve_transparent=1:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle',
         '-loop','0',str(dst)]
    subprocess.run(cmd,check=True)
if __name__=='__main__':
    src=R/'Mihenk30.mp4'
    if '--preview' in sys.argv:
        grid=Image.new('RGB',(1440,1350))
        for i,t in enumerate([0,1.53,2.55,3.05,3.68,4.55,5.18,5.64,6.7,7.82]):
            grid.paste(scene(t).resize((480,270),Image.Resampling.LANCZOS),(480*(i%3),270*(i//3)))
        grid.crop((0,0,1440,1080)).save(R/'test.png')
    else:
        out=video.write_frames(str(src),(W,H),fps=fps,codec='libx264',pix_fmt_out='yuv420p',macro_block_size=2,
            quality=None,output_params=['-crf','15','-threads','4','-preset','fast','-movflags','+faststart'])
        out.send(None)
        for i in range(nframes):
            im=scene(i/fps)
            out.send(im.tobytes())
            if not i%30:print(i,round(time.monotonic()-T,2),flush=True)
        out.close()
        gif(src,R/'Mihenk30.gif')
    win.Finalize()
