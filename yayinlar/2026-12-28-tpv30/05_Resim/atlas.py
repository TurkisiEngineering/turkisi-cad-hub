from pathlib import Path
import numpy as np,json
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A3,landscape
P=Path(__file__).resolve().parents[1];C=P/'03_CAD'
for k,f in [('R','arial'),('B','arialbd')]:pm.registerFont(TTFont(k,'C:/Windows/Fonts/'+f+'.ttf'))
W,H=landscape(A3)
d=canvas.Canvas(str(P/'05_Resim'/'Parca_Atlas.pdf'),pagesize=(W,H),pageCompression=1)
d.setTitle('MİHENK 30 | Parça ve arayüz ölçü atlası • C')
ink='#132d3b';acc='#008a80';sub='#496375';edge='#ADC1C8'
def t(x,y,v,size=12,b=False,c=ink,align=0):
 d.setFont('B' if b else 'R',size);d.setFillColor(HexColor(c));[d.drawString,d.drawCentredString,d.drawRightString][align](x,y,str(v))
def line(x,y,X,Y,c=edge,w=.5):
 d.setLineWidth(w);d.setStrokeColor(HexColor(c));d.line(x,y,X,Y)
def dim(x,y,X,Y,v,vertical=False):
 d.saveState();d.translate(x,y)
 if vertical:d.rotate(90)
 u=Y-y if vertical else X-x
 line(0,0,u,0,acc,.85)
 for a in [0,u]:line(a-3,-4,a+3,4,acc,1.15)
 t(u/2,6,str(round(v,3)).replace('.',','),11,True,acc,1);d.restoreState()
def shape(a):
 raw=np.fromfile(str(C/'Mesh'/(a['id']+'.stl')),dtype=np.dtype('3f4,(3,3)f4,u2'),offset=84)
 tri=raw['f1'];pts,ix=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True)
 ix=ix.reshape(-1,3);e=np.vstack([ix[:,[0,1]],ix[:,[1,2]],ix[:,[2,0]]])
 e.sort(axis=1);ordr=np.lexsort((e[:,1],e[:,0]));e=e[ordr]
 ii=np.where((e[1:]==e[:-1]).all(axis=1))[0]
 a1=raw['f0'][ordr[ii]%len(raw)];a2=raw['f0'][ordr[ii+1]%len(raw)]
 return pts,e[ii],a1,a2
def view(axes,x,y,title):
 u,v,n=axes
 i,j=norm1[:,n],norm2[:,n]
 idx=((i>=0)!=(j>=0))|((i>0)!=(j>0))|sharp
 pair=vertices[edges[idx]][:,:,[u,v]].astype(float)
 pair=pair[np.linalg.norm(pair[:,0]-pair[:,1],axis=1)>0.0001]
 lo=vertices[:,[u,v]].min(axis=0);hi=vertices[:,[u,v]].max(axis=0);delta=hi-lo
 k=min(425/delta[0],201/delta[1]);a,b=delta*k/2
 pair=(pair-(lo+hi)/2)*k+(x,y)
 d.setStrokeColor(HexColor(ink));d.setLineWidth(.68)
 d.lines([tuple(r) for r in np.round(pair,2).reshape(-1,4).tolist()])
 for xx in [x-a,x+a]:line(xx,y-b-3,xx,y-b-32)
 for yy in [y-b,y+b]:line(x+a+3,yy,x+a+38,yy)
 dim(x-a,y-b-26,x+a,y-b-26,sz[u]);dim(x+a+31,y-b,x+a+31,y+b,sz[v],True)
 t(x-215,y+119,title,10,True,sub)
data=json.loads((C/'manifest.json').read_text(encoding='utf8'))
for page,r in enumerate(data,1):
 name=r['id'];bb=r['bbox'];sz=np.array(bb[3:])-bb[:3]
 vertices,edges,norm1,norm2=shape(r);sharp=(norm1*norm2).sum(axis=1)<.91
 d.bookmarkPage(name);d.addOutlineEntry(name+'   '+r['name'],name)
 t(42,H-54,'TÜRKİŞİ    /    ENGINEERING',14,True,acc)
 t(W-42,H-54,'MİHENK 30      /      REV C       •       '+str(page).zfill(3)+'   /   '+str(len(data)),13,True,ink,2)
 line(42,H-70,W-42,H-70,ink,1.3)
 view([0,2,1],293,602,'01     ÖN     X–Z');view([1,2,0],857,602,'02     SAĞ     Y–Z');view([0,1,2],293,292,'03     ÜST     X–Y')
 for idx,(attr,txt) in enumerate([('TAKIM',r['group']),('MALZEME',r['material']),('YÖNTEM',r['process']),('BAĞLANTI',r['interface']),('MODEL',str(r['solids'])+' katı   /   '+str(round(r['vol']/1000,2))+' cm³')]):
  yy=395-idx*38
  line(640,yy+20,W-46,yy+20);t(640,yy,attr,10,True,sub);t(758,yy,str(txt)[:64],11)
 t(640,195,'Dış ölçüler mm. Görünüşler sayfaya ayrı ölçeklendi.',12,True,acc)
 t(640,172,'Arka kenarlar da gösterilir. Ölçüleri çizimden ölçekle almayın.',11)
 t(640,153,'Zarf kontrolü içindir. İmalat onayı ve detay toleransları ayrıca gerekir.',11)
 line(42,116,W-42,116,ink,1.2)
 t(42,64,name,26,True,acc);t(230,65,r['name'],19,True)
 t(W-42,64,'A3     /     STEP     /     mm',12,True,sub,2)
 t(42,32,'Dünya konumu    •    X / Y / Z min    '+('    '.join(str(round(v,3)) for v in bb[:3]))+'      •      maks    '+('    '.join(str(round(v,3)) for v in bb[3:])),10,False,sub)
 d.showPage()
 if page%40==0: print(page,flush=True)
d.save();print('READY',len(data))
