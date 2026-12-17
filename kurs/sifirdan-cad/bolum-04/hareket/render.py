from actual import *
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from PIL import Image,ImageFont,ImageDraw,ImageFilter
from math import *
W,H=1080,760
S=2
meshes=read('mesh')['bodies']
scenes=read('motion.export')['samples']
mats=[cmats(s) for s in scenes]
colors={'P01':'7e92a6','P02':'b4c0cb','P03':'216ea4','P04':'e2a04b','P05':'c86a26','P06':'d6e3ec','P07':'516c83','H1':'596573','H2-a':'c0ccd4','H2-b':'becbd5','H3-a':'4a5664','H3-b':'4a5664','H4':'adb5bd'}
def rgb(hex):return tuple(int(hex[i:i+2],16)/255 for i in (0,2,4))
def poly(b):
 v=np.array(b['positions'],dtype=float)
 f=np.concatenate([np.array(x['triangles'],dtype=np.int64).reshape(-1,3) for x in b['faces']])
 points=vtk.vtkPoints();points.SetData(numpy_to_vtk(v,deep=True))
 ca=vtk.vtkCellArray();ca.SetData(3,numpy_to_vtkIdTypeArray(f.ravel(),deep=True))
 poly=vtk.vtkPolyData();poly.SetPoints(points);poly.SetPolys(ca)
 n=vtk.vtkPolyDataNormals();n.SetInputData(poly);n.SetFeatureAngle(34);n.SplittingOn();n.ComputePointNormalsOn();n.ConsistencyOn();n.AutoOrientNormalsOn();n.Update()
 return n.GetOutput()
ren=vtk.vtkRenderer();ren.SetBackground(*rgb('e8eef3'));ren.SetBackground2(*rgb('fbfcfd'));ren.GradientBackgroundOn()
win=vtk.vtkRenderWindow();win.SetOffScreenRendering(True);win.AddRenderer(ren);win.SetSize(int(W*S),int(H*S));win.SetMultiSamples(0)
actors={}
for b in meshes:
 name=b['name']; p=poly(b)
 mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(p);mapper.ScalarVisibilityOff()
 act=vtk.vtkActor();act.SetMapper(mapper);ren.AddActor(act);actors[name]=act
 pr=act.GetProperty();pr.SetColor(*rgb(colors[name]));pr.SetInterpolationToPhong();pr.SetAmbient(.28);pr.SetDiffuse(.77);pr.SetSpecular(.42 if name not in ['P07','P03','P05'] else .23);pr.SetSpecularPower(32)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn()
target=np.array([0,82,-53]);eye=np.array([-.9,.31,.34]);eye/=np.linalg.norm(eye);cam.SetFocalPoint(*target);cam.SetPosition(*(target+eye*700));cam.SetViewUp(0,1,0);cam.SetParallelScale(126);cam.SetClippingRange(200,1300)
ren.AutomaticLightCreationOff()
for l,intensity in [((-.6,1,.65),.95),((.35,.7,-1),.72),((-.8,.12,-.7),.30),((.6,-.55,.4),.20)]:
 light=vtk.vtkLight();light.SetLightTypeToSceneLight();light.SetPosition(*(np.array(l)*300));light.SetFocalPoint(0,0,0);light.SetIntensity(intensity);ren.AddLight(light)
ren.UseSSAOOn();ren.SetSSAORadius(6);ren.SetSSAOBias(.18);ren.SetSSAOKernelSize(32);ren.SSAOBlurOn()
def shot(i):
 for k,a in actors.items():
  m=vtk.vtkMatrix4x4();m.DeepCopy(mats[i][k].ravel());a.SetUserMatrix(m)
 win.Render()
 w=vtk.vtkWindowToImageFilter();w.SetInput(win);w.ReadFrontBufferOff();w.ShouldRerenderOff();w.Update()
 arr=vtk_to_numpy(w.GetOutput().GetPointData().GetScalars()).reshape(int(H*S),int(W*S),3)
 arr=arr[::-1].copy()
 if 'sky' in globals():
  mask=np.all(arr==arr[0,0],axis=2)
  arr[mask]=sky[mask]
 return Image.fromarray(arr).resize((W,H),Image.Resampling.LANCZOS)
if __name__=='__main__':
 t=time.time()
 for i in [0,40,70]:
  shot(i).save(f'prev{i}.png');print(i,time.time()-t,flush=True)
 win.Finalize()
