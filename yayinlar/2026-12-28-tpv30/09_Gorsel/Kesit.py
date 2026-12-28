"""MİHENK 30 · 24 angular samples/rev, 30.36 fps. No fluid solver."""
import os,sys,math,time
from pathlib import Path
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
from numba import njit
import imageio_ffmpeg as ff
P=Path(__file__).resolve().parent
raw=np.fromfile(P.parent/'03_CAD/Mesh/S01.stl',dtype=[('n','<f4',(3,)),('v','<f4',(3,3)),('tag','u2')],offset=84)
v=raw['v'].astype('f4');n=raw['n'].astype('f4')
print('S01',v.shape,flush=True)
@njit(cache=True)
def project(v,n,phi,s,left,top,depth,img):
 co,si=math.cos(phi),math.sin(phi)
 H,W=depth.shape
 for i in range(len(v)):
  nx,ny,nz=n[i,0],n[i,1]*co-n[i,2]*si,n[i,2]*co+n[i,1]*si
  if ny>0:continue
  x0,x1,x2=v[i,0,0]*s+left,v[i,1,0]*s+left,v[i,2,0]*s+left
  z0,z1,z2=top-(v[i,0,2]*co+v[i,0,1]*si)*s,top-(v[i,1,2]*co+v[i,1,1]*si)*s,top-(v[i,2,2]*co+v[i,2,1]*si)*s
  y0,y1,y2=v[i,0,1]*co-v[i,0,2]*si,v[i,1,1]*co-v[i,1,2]*si,v[i,2,1]*co-v[i,2,2]*si
  den=(z1-z2)*(x0-x2)+(x2-x1)*(z0-z2)
  if abs(den)<1e-8:continue
  L=max(0,math.ceil(min(x0,x1,x2))); R=min(W-1,math.floor(max(x0,x1,x2)))
  T=max(0,math.ceil(min(z0,z1,z2))); B=min(H-1,math.floor(max(z0,z1,z2)))
  for j in range(T,B+1):
   for k in range(L,R+1):
    u=((z1-z2)*(k-x2)+(x2-x1)*(j-z2))/den
    w=((z2-z0)*(k-x2)+(x0-x2)*(j-z2))/den
    a=1-u-w
    if u<-.00001 or w<-.00001 or a<-.00001:continue
    y=y0*u+y1*w+y2*a
    if y>=depth[j,k]:continue
    depth[j,k]=y
    z=(top-j)/s
    r=math.sqrt(y*y+z*z)
    N=z/(r+.001) if abs(nx)<.07 else nz
    V=-y/(r+.001) if abs(nx)<.07 else -ny
    t=80+82*max(0,.65*N+.68*V-.35*nx)+93*math.exp(-30*(N-.36)**2)*V+65*math.exp(-70*(N+.73)**2)*V
    if r<14.8:t*=.78
    img[j,k,0]=min(255,t*.93);img[j,k,1]=min(255,t*1.04);img[j,k,2]=min(255,t*1.09)
def rgb(h):return tuple(bytes.fromhex(h))
navy=rgb('102531');line=rgb('375463');teal=rgb('32DAC4');gold=rgb('FFB556');white=rgb('EDF6F6');muted=rgb('9CB7C2')
W,H=1600,900
pic=Image.new('RGB',(W,H),navy)
d=ImageDraw.Draw(pic)
def text(x,y,s,size=23,c=white,b=False):
 f=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',size)
 d.text((x,y),s,font=f,fill=c)
text(58,31,'TÜRKİŞİ    /    ENGINEERING',24,teal,True);text(1315,31,'MİHENK   30     /   B',24,teal,True)
text(55,77,'Kovan içinde TPV akışı',51,white,True)
text(825,96,'Ø30 mm     /     28D     /     75,9 dev/dk     /     7 kg/sa hedef',26)
d.line((60,162,1540,162),line,2)
sx=1.41; zc=324
def X(x):return round(130+sx*x)
def Y(y):return round(zc-sx*y)
def rect(x1,y1,x2,y2,c):d.rectangle((X(x1),Y(y2),X(x2),Y(y1)),fill=c)
rect(-40,-35,850,35,rgb('617B88'));rect(-40,-15,850,15,navy)
for x in range(-40,840,7):
 for y in (-35,15):d.line((X(x),Y(y),X(x+12),Y(y+20)),rgb('849BA5'))
for x in [80,330,580]:
 for r in [40,125,210]:
  for y in [-40,35]:rect(x+r-15,y,x+r+15,y+5,rgb('D39E64'))
rect(6,15,54,35,navy)
for sign in [-1,1]:
 pts=[(X(-9 if sign<0 else 69),Y(89)),(X(6 if sign<0 else 54),Y(35)),(X(6 if sign<0 else 54),Y(15))]
 d.line(pts,rgb('BBCCD4'),5)
for ix,(start,end) in enumerate([(850,870),(872,891),(893,933),(935,998)]):
 r=[51,51,51,33][ix]
 rect(start,-r,end,r,rgb('7A96A2') if ix%2 else rgb('ABC2CA'))
rect(840,-15,934,15,gold)
d.polygon([(X(934),Y(15)),(X(962),Y(2)),(X(962),Y(-2)),(X(934),Y(-15))],gold)
rect(962,-1.8,1029,1.8,gold)
for y in range(-15,15,5):rect(892,y,906,y+1,navy)
text(64,174,'Granül',20,teal,True);text(1349,186,'Ø3 test kalıbı',20,gold,True)
for ix,(a,t) in enumerate([(80,'Z1     175 °C'),(330,'Z2     180 °C'),(580,'Z3     190 °C')]):
 d.line((X(a)+6,233,X(a+250)-6,233),line,3)
 text(X(a)+111,193,t,22,white,True)
for x in [0,180,420,840]:
 d.line((X(x),398,X(x),415),line,2)
 text(X(x)-10,422,str(x),20,muted)
d.line((X(0),407,X(840),407),line,2)
text(1358,422,'Eksen   /   mm',20,muted)
centers=[100,320,675]; xoff=[60,565,1070]
for i,(name,sub,tex) in enumerate([('Besleme','6 tur    /    180 mm','4,50 mm kanal'),('Sıkıştırma','8 tur    /    240 mm','Kök çapı büyür'),('Ölçüm','14 tur    /    420 mm','1,70 mm kanal')]):
 x=xoff[i];color=[teal,rgb('A6DEBD'),gold][i]
 d.rounded_rectangle((x,480,x+470,785),radius=13,fill=rgb('183543'))
 text(x+19,495,'0'+str(i+1),24,color,True);text(x+75,491,name,29,white,True)
 text(x+20,732,sub,20,muted);text(x+285,732,tex,19,color)
text(60,814,'S01   /   3B vida ve boyuna kesitler',23,white,True)
text(589,814,'Malzeme hareketi şematiktir. CFD veya fiziksel deney sonucu değildir.',22,muted)
d.line((60,869,1540,869),line,2)
base=np.asarray(pic).copy()
def rotor(j):
 phase=-2*math.pi*j/24
 img=np.zeros((168,4320,3),np.uint8);dep=np.full(img.shape[:2],999,'f4')
 project(v,n,phase,sx*3,175*3,84,dep,img)
 return cv2.resize(img,(1440,56),interpolation=cv2.INTER_AREA)
def detail(i,j):
 # Diametral profile from exact nominal pitch, axial land width, tapered root and two radiused fillets
 m=2;w,h=470*m,176*m
 img=np.full((h,w,3),rgb('112A37'),np.uint8)
 scale=4.4*m;mid=h//2
 a=centers[i]-w/scale/2; x=np.arange(w)/scale+a
 for sign in [1,-1]:
  angle=sign*.25+j/24
  u=(x-30*angle+15)%30-15
  q=np.clip(np.abs(u)-1.5,0,1.25)
  root=10.46+2.8*np.clip((x-180)/240,0,1)
  rr=np.where(abs(u)<1.50,14.96,root+1.25-np.sqrt(np.maximum(0,1.25**2-(1.25-q)**2)))
  y=mid-sign*rr*scale
  wall=round(mid-sign*15*scale)
  cv2.rectangle(img,(0,wall),(w,0 if sign>0 else h),rgb('7495A4'),-1)
  for b in range(-40,w,19):cv2.line(img,(b,wall),(b+26,wall-sign*40),rgb('ABC4CE'),1)
  if i:
   for b in range(w):
    top=round(mid-sign*(15 if i==2 else 13.2+.6*math.sin(x[b]*.31-j*.26))*scale)
    img[min(top,mid):max(top,mid),b,:]=rgb('DE8B3E') if i==2 else rgb('A4B48F')
  if i<2:
   for b in range(32):
    px=round(((b*3.75+30*j/24+2*i)*scale)%(120*scale))
    py=round(mid-sign*(13.1+(.85 if i==0 else .65)*math.sin(3*math.pi*b/4+2*math.pi*j/24))*scale)
    cv2.circle(img,(px,py),11 if i==0 else 8,teal if i==0 else rgb('FDC674'),-1,cv2.LINE_AA)
    cv2.circle(img,(px-2,py-3),3,white,-1,cv2.LINE_AA)
  else:
   for b in range(8):
    px=round(((b*15+30*j/24)*scale)%(120*scale))
    cv2.line(img,(px,wall+sign*6),(px+42,wall+sign*6),rgb('FFDFA3'),3,cv2.LINE_AA)
  pts=np.column_stack([np.arange(w),np.rint(y).astype(int)]).astype(np.int32)
  cv2.fillPoly(img,[np.vstack([pts,[[w-1,mid],[0,mid]]]).astype(np.int32)],rgb('88A7B6'))
  cv2.polylines(img,[pts],False,white,2,cv2.LINE_AA)
 for x0 in range(0,w,32):cv2.line(img,(x0,mid),(x0+17,mid),rgb('496979'),2)
 return cv2.resize(img,(470,176),interpolation=cv2.INTER_AREA)
def phase(j):
 img=base.copy()
 for b in range(5):
  for k in range(7):
   y=15+((k*11-j*1.38+5.2*b)%70)
   x=30+(b-2)*(8+y*.045)+1.5*math.sin(k)
   cv2.circle(img,(X(x),Y(y)),5,teal,-1,cv2.LINE_AA)
 for i in range(840):
  t=min(1,max(0,(i-180)/240));c=tuple(int(teal[k]*(1-t)+gold[k]*t) for k in range(3))
  if i>=22:cv2.line(img,(X(i),Y(15)),(X(i),Y(-15)),c,2)
 r=rotor(j)
 region=img[296:352,:1440+130-175]
 r=r[:,45:]
 mask=r[:,:,1]>0;region[mask]=r[mask]
 for i,x in enumerate(xoff):img[545:721,x:x+470]=detail(i,j)
 return img
def run():
 cache=[]
 for j in range(24):
  img=phase(j);cache.append(img)
  if j==0:Image.fromarray(img).save(P/'Kesit.png');print('frame ready',flush=True)
 writer=ff.write_frames(str(P/'Kesit.mp4'),(W,H),fps=30.36,codec='libx264',macro_block_size=1,output_params=['-crf','17','-preset','veryfast','-threads','3','-movflags','+faststart'],quality=None)
 writer.send(None)
 N=336
 for j in range(N):
  img=cache[j%24].copy()
  x=X(998);end=X(1029)
  cv2.line(img,(x,zc),(end,zc),gold,5,cv2.LINE_AA)
  for u in range(2):
   p=x+int((j*4+u*20)%max(1,end-x))
   cv2.line(img,(p,zc),(min(end,p+6),zc),white,1,cv2.LINE_AA)
  cv2.line(img,(60,869),(60+round(j/(N-1)*1480),869),teal,3)
  writer.send(img)
 writer.close()
 cap=cv2.VideoCapture(str(P/'Kesit.mp4'))
 print('video',cap.get(7),cap.get(5),cap.get(3),cap.get(4),cap.read()[0],flush=True)
if __name__=='__main__':run()
