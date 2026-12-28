"""MİHENK 30 / Rev C · independent orthographic CAD animation in world millimetres."""
import json,math,time,sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg as video
import vtkmodules.vtkRenderingOpenGL2
from vtkmodules.vtkRenderingCore import vtkActor, vtkPolyDataMapper, vtkRenderer, vtkRenderWindow, vtkWindowToImageFilter, vtkLight
from vtkmodules.vtkCommonCore import vtkPoints
from vtkmodules.vtkCommonDataModel import vtkPolyData, vtkCellArray
from vtkmodules.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray, vtk_to_numpy

T=time.monotonic()
R=Path(__file__).resolve().parent
C=R.parent/'03_CAD'
parca=sum([json.loads((C/(m+'.json')).read_text(encoding='utf8')) for m in 'frame drive controls feed barrel head vidab revc'.split()],[])
assert len(parca)==324 and len({x['id'] for x in parca})==324
delta=json.loads((R/'mesafeler.json').read_text())
W,H=1440,900
fps=24
frames=fps*7
ren=vtkRenderer()
ren.SetBackground(.067,.122,.157)
ren.SetBackground2(.145,.226,.261)
ren.GradientBackgroundOn()
win=vtkRenderWindow()
win.SetOffScreenRendering(True)
win.SetSize(W,H)
win.SetMultiSamples(4)
win.AddRenderer(ren)
cam=ren.GetActiveCamera()
cam.ParallelProjectionOn()
for p,col,i in [((-3,-4,6),(1,.97,.93),.80),((5,-2,1),(.72,.88,1),.50),((-1,5,3),(.68,1,1),.59)]:
    l=vtkLight();l.SetPosition(*p);l.SetColor(*col);l.SetIntensity(i);ren.AddLight(l)

def actor(n,tri,col):
    pts=vtkPoints();pts.SetData(numpy_to_vtk(tri['v'].reshape(-1,3).copy(),deep=True))
    cells=vtkCellArray();cells.SetData(3,numpy_to_vtkIdTypeArray(np.arange(len(tri)*3,dtype=np.int64),deep=True))
    pol=vtkPolyData();pol.SetPoints(pts);pol.SetPolys(cells)
    pol.GetCellData().SetNormals(numpy_to_vtk(tri['n'].copy(),deep=True))
    mapper=vtkPolyDataMapper();mapper.SetInputData(pol)
    obj=vtkActor();obj.SetMapper(mapper)
    prop=obj.GetProperty()
    prop.SetColor(*[int(col[i:i+2],16)/255 for i in (1,3,5)])
    prop.SetAmbient(.32);prop.SetDiffuse(.78);prop.SetSpecular(.26);prop.SetSpecularPower(29)
    ren.AddActor(obj)
    return obj

parts=[]
dtype=np.dtype([('n','3f4'),('v','(3,3)f4'),('s','u2')])
for a in parca:
    n,g=a['id'],a['group']
    mesh=np.fromfile(str(C/'Mesh'/(n+'.stl')),dtype=dtype,offset=84)
    d=delta.get(g,[0,0,0])
    start,end={'Frame':(.04,.30),'Drive':(.14,.48),'Rotor':(.08,.35),'Control':(.45,.78),'Feed':(.29,.58),'Dryer':(.43,.79),'Shroud':(.60,.91),'Air':(.39,.65),'Screw':(.10,.51),'Head':(.31,.66),'Die':(.39,.73),'Enclosure':(.59,.93)}.get(g,(.21,.56))
    if g=='Enclosure':
        if n.startswith(('MP7','MP8')):d=[-790,250,650]
        elif n.startswith(('MP1','MP2','MP3','MP4','MP9')) and n!='MP94':d=[-950,-640,-220]
        else:d=[-550,760,-150]
    if g=='Control':d=[-300,-740,-150]
    if g=='Shroud':d=[260,400,760]
    if g=='Air':d=[345,750,-370]
    if g=='Dryer':d=[0,0,550]
    if g=='Frame':d=[0,0,-220]
    if g=='Drive':d=[-690,0,0]
    if g=='Die':d=[1650,0,0]
    if g=='Head':d=[1310,0,0]
    if g=='Screw':d=[1050,0,0]
    if g=='Rotor':d=[-300,0,0]
    box=np.array(a['bbox']).reshape(2,3)
    corners=np.array([[x,y,z] for x in box[:,0] for y in box[:,1] for z in box[:,2]])
    parts.append((actor(n,mesh,a['color']),np.array(d),start,end,corners))

def ease(x):
    v=min(1,max(0,x));return v*v*v*(10-15*v+6*v*v)
def config(t,draw=False):
    az=math.radians(31-13*ease(t));el=math.radians(19-4*ease(t))
    sa,ca,se,ce=math.sin(az),math.cos(az),math.sin(el),math.cos(el)
    eye=np.array([sa*ce,-ca*ce,se]);right=np.array([ca,sa,0]);up=np.cross(eye,right)
    world=[]
    for o,v,t0,t1,box in parts:
        offs=v*(1-ease((t-t0)/(t1-t0)))
        if draw:o.SetPosition(*offs)
        world.append(box+offs)
    A=np.concatenate(world)@np.array([right,up]).T
    lo=A.min(axis=0);hi=A.max(axis=0)
    return eye,right,up,(hi+lo)/2,max((hi[1]-lo[1])/.79,(hi[0]-lo[0])/(W/H*.90))

print('CAD',len(parts),time.monotonic()-T,flush=True)
grab=vtkWindowToImageFilter();grab.SetInput(win);grab.SetInputBufferTypeToRGB();grab.ReadFrontBufferOff();grab.ShouldRerenderOff()
font=lambda n,bold=False:ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if bold else '')+'.ttf',n)
large=font(36,True);medium=font(19,True);small=font(18);number=font(24,True)
teal='#4CDFCC';ivory='#ECF4F4';muted='#AAC7CF'
def scene(i):
    t=i/(frames-1)
    eye,right,up,c,h=config(t,True)
    focus=right*c[0]+up*(c[1]+h*.015)
    cam.SetPosition(*(focus+eye*9000));cam.SetFocalPoint(*focus);cam.SetViewUp(*up);cam.SetParallelScale(.5*h);cam.SetClippingRange(200,19000)
    win.Render();grab.Modified();grab.Update()
    pixels=vtk_to_numpy(grab.GetOutput().GetPointData().GetScalars()).reshape(H,W,3)
    img=Image.fromarray(pixels[::-1].copy())
    d=ImageDraw.Draw(img)
    d.text((45,19),'TÜRKİŞİ   /   ENGINEERING',fill=teal,font=medium)
    d.text((43,40),'MİHENK 30',fill=ivory,font=large)
    d.text((W-46,26),'TPV30   •   REV C',fill=ivory,font=medium,anchor='ra')
    d.text((W-46,53),'324 CAD bileşeni',fill=muted,font=small,anchor='ra')
    j=0 if t<.11 else 1 if t<.39 else 2 if t<.63 else 3 if t<.93 else 4
    title=['Patlatılmış görünüm','Şasi, tahrik ve vida','Isıtma bölgeleri ve kalıp','Kurutucu, soğutma ve muhafazalar','Makine montajı'][j]
    d.text((45,H-74),f'0{j+1}',font=number,fill=teal)
    d.text((96,H-74),title,font=number,fill=ivory)
    d.text((W-46,H-67),'Montaj gösterimi   /   Servis sırası temsili',fill=muted,font=small,anchor='ra')
    d.rectangle((46,H-28,W-46,H-25),fill='#375463');d.rectangle((46,H-28,46+int((W-92)*t),H-25),fill=teal)
    return img

write=video.write_frames(str(R/'Patlatma.mp4'),(W,H),fps=fps,codec='libx264',pix_fmt_out='yuv420p',macro_block_size=2,quality=8,output_params=['-threads','3','-preset','veryfast','-movflags','+faststart'])
write.send(None)
for i in range(frames):
    im=scene(i)
    if i in (0,80,167):
        im.save(R/('Patlatma.png' if i==0 else 'Montaj_%03d.png'%i))
    if i%24==0:print(i,round(time.monotonic()-T,2),flush=True)
    write.send(im.tobytes())
write.close()
win.Finalize()
print('ok',video.count_frames_and_secs(str(R/'Patlatma.mp4')),flush=True)
