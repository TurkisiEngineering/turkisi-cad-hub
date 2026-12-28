"""KIZILİZ. A3 mühendislik paftaları, 3B ağdan kesit ve görünür kenar çıkarımı.
Kullanım: .venv/Scripts/python.exe -X utf8 src/draw.py
"""
from pose import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor as color
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
import subprocess, cv2, moderngl as gl
from PIL import Image
from math import ceil
OUT=CAD/'drawings'
OUT.mkdir(exist_ok=True)
for f,p in [('rg','segoeui'),('bd','segoeuib'),('mono','consola'),('mb','consolab')]:
    fm.registerFont(TTFont(f,'C:/Windows/Fonts/'+p+'.ttf'))
ink='#142c3a'; rust='#b44920'; mint='#066b71'; pale='#e9f0ef';gray='#51646c'; linegray='#bdc9cd'
k=K()
allg=list(k.geometry())
ctx=gl.create_standalone_context()
prog=ctx.program(vertex_shader="""#version 330
in vec3 p; in vec3 n; in float idx; in float tone;
out vec3 N; flat out float id; flat out float level;
void main(){gl_Position=vec4(p,1.0); N=n; id=idx;level=tone;}""",fragment_shader="""#version 330
in vec3 N;flat in float id;flat in float level;
layout(location=0) out vec4 info;
layout(location=1) out vec4 tint;
void main(){vec3 v=N;if(v.z>0.)v=-v;
info=vec4(.5+.5*v,fract(id*.61803));
float value=.63+.23*max(0.,dot(v,normalize(vec3(-.32,.48,-.8))))+.16*level;
tint=vec4(mix(vec3(.77,.84,.86),vec3(.986,.994,.995),value*2.2-1.12),1.);
}""")
def view_parts(sys):
    pose=k.pose({'MAST':-90} if sys=='all' else {})
    return [(p,transform(t,pose[p['group']])*1000) for p,t in allg if
         sys=='all' or (sys=='rover' and p['sys']!='sky') or
         (sys=='wheels' and p['group']=='WL0') or (sys!='wheels' and p['sys']==sys)]
def img(pts,u,v,d,sign,bbox,w,h,cut):
    # Depth-buffer clipping at near plane. The foreground half is discarded.
    buf=[]
    x0,y0,z0,x1,y1,z1=bbox
    for i,(p,t) in enumerate(pts):
        pos=t[:,:,[u,v,d]].copy()
        if cut is not None and ((pos[:,:,2]-cut)*sign).min()>0:continue
        pos[:,:,2]*=-sign
        ab=pos[:,1]-pos[:,0];ac=pos[:,2]-pos[:,0]
        normal=np.cross(ab,ac)
        normal/=np.maximum(np.linalg.norm(normal,axis=1)[:,None],1e-15)
        pos=(pos-[x0,y0,z0])*[2/(x1-x0),2/(y1-y0),2/(z1-z0)]-1
        chunk=np.zeros((*pos.shape[:2],8),np.float32)
        chunk[:,:,:3]=pos;chunk[:,:,3:6]=normal[:,None,:];chunk[:,:,6]=i+1
        chunk[:,:,7]={'white':1.,'alu':.7,'ti':.4,'black':.05,'carbon':0.,'wire':0.}.get(p['mat'],.55)
        buf.append(chunk)
    vbo=ctx.buffer(np.vstack(buf).tobytes())
    vao=ctx.vertex_array(prog,[(vbo,'3f 3f f f','p','n','idx','tone')])
    tw,th=ceil(w*12),ceil(h*12)
    b1,b2=[ctx.texture((tw,th),4) for _ in range(2)]
    depth=ctx.depth_renderbuffer((tw,th))
    fbo=ctx.framebuffer([b1,b2],depth);ctx.enable(gl.DEPTH_TEST)
    fbo.use();fbo.clear(1,1,1,1);vao.render()
    a=np.frombuffer(b1.read(),np.uint8).reshape(th,tw,4)
    b=np.frombuffer(b2.read(),np.uint8).reshape(th,tw,4)[:,:,:3].copy()
    # Edges are silhouette, component boundaries or sharp changes in surface normal.
    delta=np.maximum(cv2.absdiff(a,np.roll(a,1,axis=0)),cv2.absdiff(a,np.roll(a,1,axis=1)))
    board=((delta[:,:,3]>0)|(np.max(delta[:,:,:3],axis=2)>75)).astype(np.uint8)
    b[cv2.dilate(board,np.ones((2,2),np.uint8))>0]=[36,60,70]
    for obj in [vbo,vao,fbo,b1,b2,depth]:obj.release()
    return Image.fromarray(b[::-1])
def loops(t,u,v,d,cut):
    # Half-open intersection convention prevents vertex coincidences.
    q=t[:,:,d]-cut
    intersect=(q.min(axis=1)<0)&(q.max(axis=1)>0)
    if not np.any(intersect):return []
    q=q[intersect];t=t[intersect]
    i,j=np.where((q<0)!=(np.roll(q,-1,axis=1)<0))
    a,b=t[i,j],t[i,(j+1)%3]
    p=a+(b-a)*((cut-a[:,d])/(b[:,d]-a[:,d]))[:,None]
    edges=defaultdict(list)
    for a,b in np.round(p[:,[u,v]].reshape(-1,2,2),4):
        if np.array_equal(a,b):continue
        a,b=tuple(a),tuple(b);edges[a].append(b);edges[b].append(a)
    rings=[]
    while edges:
        start=next(iter(edges));pt=start;poly=[pt]
        while pt in edges:
            other=edges[pt].pop();edges[other].remove(pt)
            for key in [pt,other]:
                if not edges[key]:del edges[key]
            pt=other;poly.append(pt)
            if pt==start:break
        if len(poly)>3 and poly[-1]==start:rings.append(np.array(poly))
    return rings
def pt(x,y):return x*mm,(297-y)*mm
def text(x,y,val,h=3.3,f='rg',clr=ink,mid=0,angle=0):
    c.saveState();c.setFillColor(color(clr));c.setFont(f,h*mm)
    c.translate(*pt(x,y));c.rotate(angle)
    [c.drawString,c.drawCentredString,c.drawRightString][mid](0,0,val)
    c.restoreState()
def line(x,y,X,Y,w=.18,clr=ink,dash=False):
    c.saveState();c.setStrokeColor(color(clr));c.setLineWidth(w*mm)
    if dash:c.setDash([5*mm,1.5*mm,.7*mm,1.5*mm])
    c.line(*pt(x,y),*pt(X,Y));c.restoreState()
def rect(x,y,w,h,clr):
    c.setFillColor(color(clr));c.rect(*pt(x,y+h),w*mm,h*mm,fill=1,stroke=0)
def tri(x,y,dx,dy,clr=mint):
    p=c.beginPath();p.moveTo(*pt(x,y))
    for q in [-1,1]:p.lineTo(*pt(x+dx+dy*q*.16,y+dy-dx*q*.16))
    p.close();c.setFillColor(color(clr));c.drawPath(p,stroke=0,fill=1)
def nfmt(n):
    n=round(float(n),1)
    return (str(int(n)) if n.is_integer() else str(n)).replace('.',',')
def hdim(x,X,y,ey,n):
    for p,s in [(x,1),(X,-1)]:
        line(p,y,p,ey+.9,.15,mint);tri(p,y,s*3.4,0)
    line(x,y,X,y,.16,mint)
    text((x+X)/2,y-1.6,nfmt(n),3.65,'mb',mint,1)
def vdim(y,Y,x,ex,n):
    for p,s in [(y,1),(Y,-1)]:
        line(x,p,ex,p,.15,mint);tri(x,p,0,s*3.4)
    line(x,y,x,Y,.16,mint)
    text(x-1.5,(y+Y)/2,nfmt(n),3.65,'mb',mint,1,90)
def axis(i):return 'XYZ'[i]
def view(pts,u,v,cx,cy,den,cutaxis=None,cut=0,section=False):
    d=3-u-v; sign=int(np.sign(np.cross(np.eye(3)[u],np.eye(3)[v])[d]))
    arr=np.vstack([t for p,t in pts])
    mn=arr.min(axis=(0,1));mx=arr.max(axis=(0,1));span=mx-mn
    w,h=span[[u,v]]/den
    x,y=cx-w/2,cy-h/2
    z=sorted([-sign*mn[d],-sign*mx[d]])
    eps=.00023
    front=-(cut+eps)*sign if section else z[0]-1
    pad=den*.5
    bbox=[mn[u]-pad,mn[v]-pad,front,mx[u]+pad,mx[v]+pad,z[1]+1]
    base=img(pts,u,v,d,sign,bbox,w+1,h+1,cut if section else None)
    c.drawImage(ImageReader(base),*pt(x-.5,y+h+.5),(w+1)*mm,(h+1)*mm)
    if section:
        assert d==cutaxis
        for i,(part,t) in enumerate(pts):
            rings=loops(t,u,v,d,cut+eps)
            if not rings:continue
            path=c.beginPath();coords=[]
            for ring in rings:
                poly=(ring-mn[[u,v]])/[den,-den]+[x,y+h]
                coords.extend(poly)
                path.moveTo(*pt(*poly[0]))
                for p in poly[1:]:path.lineTo(*pt(*p))
                path.close()
            a,b=np.min(coords,axis=0);A,B=np.max(coords,axis=0)
            c.saveState();c.setFillColor(color('#fae5d6' if i%2==0 else '#f4ddca'))
            c.drawPath(path,stroke=0,fill=1,fillMode=0)
            c.clipPath(path,stroke=0,fill=0,fillMode=0)
            for h0 in np.arange(a-(B-b),A+1,1.95):
                line(h0,b if i%2 else B,h0+B-b,B if i%2 else b,.16,rust)
            c.restoreState()
            c.setLineWidth(.25*mm);c.setStrokeColor(color('#593524'));c.drawPath(path,stroke=1,fill=0)
    if not section:
        # Section viewing direction follows the orthogonal basis of the companion panel.
        if cutaxis==u:
            a=x+(cut-mn[u])/den
            sense=int(np.cross(np.eye(3)[d],np.eye(3)[v])[u])
            line(a,y-4,a,y+h+4,.23,rust,True)
            for yy in [y-4,y+h+4]:
                line(a,yy,a+sense*7,yy,.32,rust);tri(a,yy,3.2*sense,0,rust)
                text(a+sense*9.3,yy+1.2,'A',3.6,'mb',rust,1)
        else:
            a=y+h-(cut-mn[v])/den
            sense=int(np.cross(np.eye(3)[u],np.eye(3)[d])[v])
            line(x-4,a,x+w+4,a,.23,rust,True)
            for xx in [x-4,x+w+4]:
                line(xx,a,xx,a-sense*7,.32,rust);tri(xx,a,0,-sense*3.2,rust)
                text(xx,a-sense*9.8+1.2,'A',3.6,'mb',rust,1)
    hdim(x,x+w,y-10,y,span[u]);vdim(y,y+h,x-11,x,span[v])
    return (span,sign,d,w,h)
# Sheet spec: name, main plane, cut axis/coordinate, scales, view title, materials, notes.
PAGES=[
('all','Kademeli iniş montajı',0,2,0,760,20,20,'Sağ görünüş  /  Direk kapalı','Al 6061-T6, Ti-6Al-4V, CFRP',
 'Ön askı pimleri X = 760, Y = ±620, Z = 1180 konumunda. Arka pim X = −850 düzleminde.',
 'Kesit ön iki taşıyıcı hattı gösterir. Elektrik göbek hattı taşıyıcı değildir. Tekerlekler açık konumdadır.'),
('rover','Yüzey keşif aracı',0,2,0,0,16,20,'Sağ görünüş  /  Direk dik','Al 6061-T6, CFRP, NiTi',
 'Ön ve arka teker eksenleri arası 2200. Sol ve sağ teker merkezleri arası 2220.',
 'Kesit orta tekerleri ve hava aracı yuvasını keser. Ana taşıyıcı tabanın alt kotu 650.'),
('body','Şasi ve servis hacmi',0,2,0,363,15,10,'Sağ görünüş  /  Kapaklar takılı','Al 6061-T6, Ti-6Al-4V, MLI',
 'Boyuna kutu kiriş dış ölçüleri 100 × 58, et kalınlığı 4. Üst panelde dört servis kaseti vardır.',
 'Kesit iki batarya modülünden geçer. Dolu elektronik hacimleri bileşenlerin dış sınırlarını gösterir.'),
('mobility','Rocker-bogie ve diferansiyel',0,2,0,0,12,20,'Sağ görünüş  /  Tekerler hariç','Ti-6Al-4V, Al 6061-T6, 17-4 PH',
 'Ana mafsal Z = 850, bogie mafsalı Z = 610. Kızak hareketi 100. Rocker dönüşleri ters işaretlidir.',
 'Kesit ana milin içinden geçer. Yan dişliler ve ara pinyon nominal zarflarıyla gösterilmiştir.'),
('wheels','Sol ön teker ve tahrik çıkışı',0,2,0,1100,5,5,'İç yüz  /  WL0','NiTi, Ti-6Al-4V, Al 6061-T6',
 'İki plakada da iki sıra yirmişer hücre vardır. Plaka kalınlığı 8, çelik tork şaftının çapı 28.',
 'Teker dönme ekseni Y yönündedir. Kesit iki petek levha arasındaki açıklığı ve 2 mm kalınlığındaki kuşağı gösterir.'),
('mast','Katlanır keşif direği',1,2,1,330,8,8,'Ön görünüş  /  Düşey konum','CFRP, Ti-6Al-4V, optik cam',
 'Stereo optik merkezleri arası 340. Katlama ve eğim eksenleri arası düşey mesafe 950.',
 'Kesit orta lazer açıklığı ve direk borusundan geçer. Katlama aralığı −90° ile 0° arasındadır.'),
('arm','Beş eksenli numune kolu',1,2,1,-400,6,6,'Ön görünüş  /  Park konumu','CFRP, Ti-6Al-4V, 17-4 PH',
 'Omuz, dirsek ve bilek arasındaki eksen mesafeleri 830 ve 755. Bilekten takım ucuna mesafe 280.',
 'Kesit omuz yatağı ve tahrikinden geçer. Park açıları sırasıyla 90°, 18°, −162°, 54° ve 0°.'),
('drone','Hava aracı ve taşıma yatağı',0,2,0,0,8,6,'Sağ görünüş  /  Rotorlar kilitli','CFRP, Al 6061-T6, 17-4 PH',
 'Rotor çapı 1280, rotor düzlemleri arası 76. İniş pabuçlarının ilk yerden yüksekliği 295.',
 'Kesit eş eksenli tahriki gösterir. Önce taş kalkanı ayrı bir alanda bırakılır. Yatak sabitleri dahildir.'),
('sky','Sekiz motorlu iniş kademesi',0,1,1,565,20,20,'Üst görünüş  /  Askı başlangıcı','Al 6061-T6, Ti-6Al-4V, MLI',
 'İki motor sırasının çıkış düzlemindeki merkezleri arası 2600. Her motor düşeye göre 15° eğiktir.',
 'Kesit bir tankın dış zarfını gösterir. Tank gövde çapı 480. Askı hattının etkin açılma mesafesi 7000.')
]
def dxf(num,spec):
    # Closed plane-intersection contours at 1:1, grouped by solid instance.
    name,title,u,v,ax,cut=spec[:6]
    dep=3-u-v
    u,v=(dep,v) if ax==u else (u,dep)
    pairs=[]
    def emit(*vals):
        pairs.extend(str(x) for x in vals)
    emit(0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1015',9,'$INSUNITS',70,4,9,'$MEASUREMENT',70,1,0,'ENDSEC')
    paths=[]
    for i,(p,t) in enumerate(view_parts(name)):
        for r in loops(t,u,v,ax,cut+.00023):
            paths.append((f"{p['group']}_{p['id']}_{i+1:04d}",r[:-1]))
    assert paths
    layers=sorted({l for l,r in paths}|{'0'})
    emit(0,'SECTION',2,'TABLES',0,'TABLE',2,'LTYPE',70,1,0,'LTYPE',100,'AcDbSymbolTableRecord',
        100,'AcDbLinetypeTableRecord',2,'CONTINUOUS',70,0,3,'Solid line',72,65,73,0,40,0.0,0,'ENDTAB')
    emit(0,'TABLE',2,'LAYER',70,len(layers))
    for layer in layers:
        emit(0,'LAYER',100,'AcDbSymbolTableRecord',100,'AcDbLayerTableRecord',2,layer,70,0,62,7,6,'CONTINUOUS')
    emit(0,'ENDTAB',0,'ENDSEC',0,'SECTION',2,'ENTITIES')
    for i,(layer,ring) in enumerate(paths):
        emit(0,'LWPOLYLINE',5,f'{1024+i:X}',100,'AcDbEntity',8,layer,100,'AcDbPolyline',90,len(ring),70,1)
        for x,y in ring:emit(10,f'{x:.4f}',20,f'{y:.4f}')
    emit(0,'ENDSEC',0,'EOF')
    path=OUT/f'KIZ-{num:02d}_AA.dxf'
    path.write_text('\n'.join(pairs)+'\n',encoding='ascii')
    out=path.read_text(encoding='ascii').splitlines()
    assert len(out)%2==0 and out.count('LWPOLYLINE')==len(paths) and out[-1]=='EOF'
    print(path.name,len(paths),flush=True)
def sheet(num,spec):
    sysname,title,u,v,ax,cut,scale,sc2,title1,mats,n1,n2=spec
    pts=view_parts(sysname)
    code=f'KIZ-{num:02d}'
    c.bookmarkPage(code);c.addOutlineEntry(code+'   '+title,code)
    rect(9,9,402,1,ink);rect(9,9,33,1,rust)
    text(12,18,'TÜRKİŞİ ENGINEERING    /    KIZILİZ    /    MEKANİK SİSTEMLER',3.2,'mb',mint)
    text(12,31,title,8.5,'bd')
    text(408,19,code,5.9,'mb',ink,2)
    text(408,29,'ÖN TASARIM      /      REV 02',3.5,'mb',rust,2)
    line(9,36,411,36,.28)
    line(242,36,242,218,.17,linegray)
    d=3-u-v
    sign=int(np.cross(np.eye(3)[u],np.eye(3)[v])[d])
    u2,v2=(d,v) if ax==u else (u,d)
    sign2=int(np.cross(np.eye(3)[u2],np.eye(3)[v2])[ax])
    def axis_tag(dim,sign):
        return ('+' if sign==1 else '−')+axis(dim)
    text(13,44,'01   '+title1,3.8,'bd')
    text(238,44,axis_tag(d,sign)+'    /    1:'+str(scale),3.3,'mb',gray,2)
    text(247,44,'02   A-A kesiti',3.8,'bd',rust)
    text(407,44,axis_tag(ax,sign2)+'    /    1:'+str(sc2),3.3,'mb',gray,2)
    view(pts,u,v,130,134,scale,ax,cut)
    view(pts,u2,v2,333,134,sc2,ax,cut,True)
    line(9,218,411,218,.27)
    text(13,226,'MONTAJ NOTLARI',3.15,'mb',mint)
    text(13,235,n1,3.65)
    text(13,243,n2,3.65)
    text(13,251,'Ölçüler üçgen ağdaki izdüşüm sınırlarından 0,1 mm düzeyine yuvarlandı. Üretim için toleranslandırma gerekir.',3.12,'rg',gray)
    line(242,218,242,257,.17,linegray)
    text(247,226,'KESİT DÜZLEMİ',3.15,'mb',rust)
    text(247,237,axis(ax)+' = '+nfmt(cut)+' mm',4.8,'mb')
    text(247,247,'Tarama kesilen malzemeyi gösterir.',3.25,'rg',gray)
    text(323,226,'PARÇA ADEDİ',3.15,'mb',mint)
    text(323,237,str(len(pts)),4.8,'mb')
    text(366,226,'GEOMETRİ TİPİ',3.15,'mb',mint)
    text(366,237,str(len(set(p['id'] for p,t in pts))),4.8,'mb')
    rect(9,257,402,23,pale)
    for x,key,value in [(13,'PROJE','KIZILİZ  /  PDR 01'),(80,'MALZEME ADAYLARI',mats),(202,'KOORDİNAT SİSTEMİ','+X ileri   +Y sol   +Z yukarı'),(288,'BİRİM','mm'),(320,'KÂĞIT','A3   /   %100'),(373,'PAFTA',f'{num+1:02d}  /  09')]:
        if x>13:line(x-4,257,x-4,280,.18,linegray)
        text(x,264,key,3,'mb',mint);text(x,274,value,3.6,'bd')
    line(9,257,411,257,.26);line(9,280,411,280,.25)
    text(10,287,'KAYNAK   cad/scene.json   +   cad/mesh.npz      /      Ortografik bakış yönü işareti gözlemci tarafını belirtir.',3,'mono',gray)
    text(410,287,'MONTAJ İNCELEMESİ',3,'mb',rust,2)
    c.showPage()
    print(code,len(pts),flush=True)
if __name__=='__main__':
    for i,page in enumerate(PAGES):dxf(i,page)
    if '--dxf' in sys.argv:sys.exit()
    pdf=OUT/'KIZILIZ_Teknik.pdf'
    c=canvas.Canvas(str(pdf),pagesize=(420*mm,297*mm),pageCompression=1)
    c.setTitle('KIZILİZ | Mekanik montaj ve kesitler');c.setAuthor('Türkişi Engineering')
    for i,page in enumerate(PAGES):sheet(i,page)
    c.save()
    subprocess.run(['pdftoppm','-png','-scale-to','1030',str(pdf),str(OUT/'pafta')],check=True)
    subprocess.run(['pdftoppm','-png','-f','5','-l','5','-singlefile','-scale-to','2600',str(pdf),str(OUT/'Kesit')],check=True)
    thumbs=[]
    for f in sorted(OUT.glob('pafta*.png')):
        im=Image.open(f).convert('RGB');im.thumbnail((580,410));thumbs.append(np.asarray(im))
    Image.fromarray(np.vstack([np.hstack(thumbs[i:i+3]) for i in (0,3,6)])).save(OUT/'Dizin.jpg',quality=92)


