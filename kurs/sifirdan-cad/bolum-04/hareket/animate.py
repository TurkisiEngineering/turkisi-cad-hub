import render as r
from render import *
import cv2
cv2.setNumThreads(2)
u=np.cross([0,1.,0],eye);u=u/np.linalg.norm(u)
v=np.cross(eye,u)
def project(pts):
 delta=pts-target
 return np.stack([delta@u,-delta@v],axis=-1)*H/252+[W/2,H/2]
def shadow():
 sh=np.zeros((H,W),np.float32)
 for pts,radius,w in [([[-36,0,-107],[-36,0,0],[36,0,0],[36,0,-107]],4,.29),([[-36,0,-107],[-36,0,0],[36,0,0],[36,0,-107]],18,.23),([[-32,0,-178],[-28,0,-78],[44,0,-78],[44,0,-178]],35,.11),([[-40,0,-70],[-25,0,48],[44,0,48],[44,0,-70]],35,.095)]:
  mask=np.zeros_like(sh)
  cv2.fillConvexPoly(mask,project(np.array(pts)).round().astype(np.int32),1.)
  sh+=cv2.GaussianBlur(mask,(0,0),radius)*w
 y,x=np.mgrid[:H,:W]
 bg=np.float32([250,252,254])[None,None,:]-(y/H)[:,:,None]*[23,17,12]-((x-W*.5)/W)[:,:,None]**2*14
 return np.clip(bg*(1-sh[:,:,None]*[1,.92,.80]),0,255).astype(np.uint8)
bg=shadow()
r.sky=cv2.resize(bg,(int(W*S),int(H*S)),interpolation=cv2.INTER_LINEAR)
def face(im):
 arr=np.asarray(im)
 mask=np.abs(arr.astype('int16')-arr[0,0]).max(2)
 arr=np.where((mask<=2)[:,:,None],bg,arr)
 return Image.fromarray(arr)
def gauge(im,frame):
 i=Image.new('RGBA',(670,260));d=ImageDraw.Draw(i)
 for x,label,value,color in [(0,'KOL AÇISI',f'{abs(frame[0]):.1f}°','#135581'),(287,'MİL ÇEKİLMESİ',f'{abs(frame[2]):.1f} mm','#864419')]:
  d.text((x,2),label,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',26),fill='#526678')
  d.text((x-3,37),value.replace('.',','),font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',54),fill=color)
  w=227 if x==0 else 278
  d.rounded_rectangle((x,132,x+w,138),3,fill='#d1dce4')
  progress=abs(frame[0])/95 if x==0 else abs(frame[2])/55.31822
  d.rounded_rectangle((x,132,x+max(6,round(w*progress)),138),3,fill=color)
 if -frame[2]>45.536524:
  d.ellipse((0,188,15,203),fill='#c24923')
  d.text((31,173),'Mil, yuva dibini geçiyor',font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',30),fill='#9e3819')
 im=im.copy();i=i.resize((335,130),Image.Resampling.LANCZOS);im.paste(i,(57,56),i)
 return im
def encode(fs,path):
 samp=Image.new('RGB',(360*3,250*4))
 for i,t in enumerate(np.linspace(0,60,12).astype(int)):samp.paste(fs[t].resize((360,250)),(i%3*360,i//3*250))
 pal=samp.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=0)
 a=[f.quantize(palette=pal,dither=0) for f in fs]
 seq=a+a[-2:0:-1]
 dur=[40]*len(seq);dur[0]=840;dur[60]=800
 seq[0].save(path,save_all=True,append_images=seq[1:],duration=dur,loop=0,disposal=1,optimize=False)
 print(path,Path(path).stat().st_size,flush=True)
for ang,file in [(95,'motion.export'),(53,'motion.export53')]:
 r.mats=[cmats(s) for s in read(file)['samples']]
 frames=[]
 for j in range(10,71):
  fr=shot(j);frames.append(fr)
  if j in [10,40,70]:gauge(fr,actual(r.mats[j])).save(f'sample{ang}-{j}.png')
 encode([gauge(fr,actual(r.mats[j+10])) for j,fr in enumerate(frames)],f'mengene-{ang}.gif')
 if ang==95:encode(frames,'mengene-sade.gif')
win.Finalize()
