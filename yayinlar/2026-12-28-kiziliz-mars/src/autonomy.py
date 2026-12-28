"""KIZILİZ D16. Senaryo düzeyinde karar mantığı ve bağımsız olay tekrarları."""
import csv, heapq, json, math
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sim = ROOT/'sim'
tests = []
def test(name, actual, expected):
    tests.append(dict(case=name,observed=bool(actual),expected=bool(expected),pass_test=bool(actual)==bool(expected)))
    assert tests[-1]['pass_test'],name

# Grid indexed as (row, column) everywhere except exported XY in metres.
res=0.25
Y,X=np.mgrid[0:22.001:res,0:36.001:res]
Z=.24*np.sin(.47*X+.13*Y)+.13*np.cos(.6*Y)+1.7*np.exp(-((X-22)**2+(Y-3.5)**2)/9)
dzdy,dzdx=np.gradient(Z,res)
slope=np.degrees(np.arctan(np.hypot(dzdx,dzdy)))
unc=.12+.62*np.exp(-((X-12)**2+(Y-18)**2)/11)+.24*np.exp(-((X-24)**2+(Y-14)**2)/21)
rocks=[(8,4,.85),(9,16,.9),(18,18,.74),(26,18,.5),(27,8,.88),(32,5,.7)]
def blocked(points):
    return np.logical_or.reduce([(X-x)**2+(Y-y)**2<=r*r for x,y,r in points])
def layers(points):
    hazard=blocked(points)|(slope>12)|(unc>.45)
    hazard[[0,-1],:]=True
    hazard[:,[0,-1]]=True
    dist=distance_transform_edt(~hazard)*res
    # Radius margin includes cell centre discretisation.
    veto=dist<=2.45
    return veto,1+.45*(slope/12)**2+.75*unc+.25*np.exp(-np.maximum(0,dist-2.45)),dist

def astar(start,goal,veto,w):
    if veto[start] or veto[goal]:return []
    queue=[(math.dist(start,goal),0,start)]
    cost={start:0.};prev={}
    while queue:
        _,g,p=heapq.heappop(queue)
        if g>cost[p]:continue
        if p==goal:
            seq=[p]
            while p!=start:
                p=prev[p];seq.append(p)
            return seq[::-1]
        a,b=p
        for i,j in ((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(-1,1),(1,-1)):
            q=(a+i,b+j)
            if veto[q] or veto[a+i,b] or veto[a,b+j]:continue
            d=g+math.hypot(i,j)*(w[p]+w[q])/2
            if d<cost.get(q,math.inf):
                prev[q]=p;cost[q]=d
                heapq.heappush(queue,(d+math.dist(q,goal),d,q))
    return []
def length(path):return sum(math.dist(a,b)*res for a,b in zip(path,path[1:]))
def xy(p):return [float(X[p]),float(Y[p])]
A=(44,12);B=(44,132)
v0,w0,_=layers(rocks)
path=astar(A,B,v0,w0)
idx=next(i for i,p in enumerate(path) if X[p]>=10)
obs=next(p for p in path if X[p]>=17)
newrock=(*xy(obs),.8)
test('1,15 m yarıçaplı kayada geçiş',astar(path[idx],B,*layers(rocks+[(*xy(obs),1.15)])[:2]),False)
v,w,dist=layers(rocks+[newrock])
replanned=path[:idx]+astar(path[idx],B,v,w)
test('İlk rota yeni kaya ile kesiliyor',any(v[p] for p in path),True)
test('İkinci rota hedefe erişiyor',replanned[-1]==B,True)
test('İkinci rota engel sınırını ihlal ediyor',any(v[p] for p in replanned),False)
wall=v.copy();wall[:,80]=True
test('Koridor kapanınca geçiş',astar(path[idx],B,wall,w),False)
def drive(detached,stowed,route,slip,stamp):
    return detached and stowed and bool(route) and 0<=slip<=.25 and 0<=stamp<1.
for label,inp,want in [('Sürüş hazırlığı',(1,1,replanned,.1,.1),1),('Askı bağlı',(0,1,path,.1,.2),0),('Kol açık',(1,0,path,.1,.2),0),('Patinaj',(1,1,path,.35,.2),0),('Eski harita',(1,1,path,.1,2.5),0),('Boş rota',(1,1,[],.1,.1),0)]:
    test(label,drive(*inp),want)

# Independent replay using D02 kinematics and synthetic load indications.
with (sim/'descent_R11.csv').open(encoding='utf-8-sig') as f:
    data=[r for r in csv.DictReader(f) if 33<=float(r['t'])<=52.34]
assert data[-1]['phase']=='verify' and float(data[-1]['t'])==52.34
def release(fault):
    first=None
    for r in data:
        t,z,payout,dep,vel,cab=(float(r[k]) for k in ('t','z','payout','deploy','vz_stage','cable_N'))
        left=right=.5 if z==0 else 0.
        tension=cab*3/(820*3.71)
        valid=True
        if fault=='pulse' and 35.5<t<35.9:left=right=.5
        if fault=='early' and t<51.74:left=right=.5
        if fault=='single':right=0
        if fault=='loaded':tension=.35
        if fault=='negative':z=-.01
        if fault=='stale':valid=False
        if fault=='short' and 52.1<=t<=52.12:valid=False
        if fault.startswith('common') and 45<=t<46:
            left=right=.5;tension=z=vel=0.
        ok=valid and payout>=6.99 and dep>=1 and min(left,right)>.25 and 0<=tension<.15 and 0<=z<.08 and abs(vel)<.06
        if fault=='common_guard':
            # Independent illustrative skid travel switch simulated by contact geometry.
            ok=ok and float(r['z'])==0
        first=(t if first is None else first) if ok else None
        # Differential test of the 45-sample rule versus 0.45 elapsed seconds.
        if first is not None and t-first+(.01 if fault=='legacy' else 0)>=.45-1e-8:return t
    return None
times={f:release(f) for f in ['legacy','clean','pulse','early','single','loaded','negative','stale','short','common','common_guard']}
for f,t in times.items():
    test('Kesme izni / '+f,t is not None,f in ('legacy','clean','pulse','early','common','common_guard'))
test('Damga aralığı 450 ms',times['clean']==52.34 and times['legacy']==52.33,True)
test('İki yalancı yük sinyaline karşı gecikme',times['clean']==times['early']==times['pulse'],True)
test('Ortak nedenli erken kesme zafiyeti yeniden üretildi',times['common']<51.74,True)
test('Bağımsız mekanik izin varsayımıyla erken kesme',times['common_guard']<51.74,False)

arm=json.loads((sim/'arm.json').read_text('utf-8-sig'))
limits=np.array([[-115,115],[-80,100],[-164,-8],[-125,125],[-175,175]])
def sample(f,brakes,torque,ready,clean):
    q=np.asarray(f['q'])
    return brakes and ready and clean and 0<=torque<300 and np.all((limits[:,0]<=q)&(q<=limits[:,1])) and math.dist(f['tip'],arm['target'])<=2
for label,i,b,t,r,c,want in [('Örnekleme',171,1,147.3,1,1,1),('Hedef dışında',0,1,147.3,1,1,0),('Fren kapalı',171,0,147.3,1,1,0),('Aşırı tork',171,1,312,1,1,0),('Kap hazır değil',171,1,147.3,0,1,0),('Tanık kirli',171,1,147.3,1,0,0)]:
    test(label,sample(arm['frames'][i],b,t,r,c),want)

# D12 +3° available thrust inferred from its nominal thrust margins.
def flight(m,rho,hardware=True,safe=True,range_m=3.0,budget_wh=7.,winch_free=True):
    spare=float(np.interp(rho,[12.,14.5,16.,18.5],[1.018,1.23,1.357,1.569]))*1.95/m-1.
    go=12<=rho<=18.5 and spare>=.2 and hardware and safe and range_m>=3 and budget_wh>=4.73*1.25 and winch_free
    return dict(mass_kg=m,density_gm3=rho,margin_pct=round(spare*100,2),permission=go)
launch=[]
for label,m,rho,params,expected in [
        ('Hedef kütle ve koşullu kumanda',1.95,16,{},1),('Yoğunluk düşük',1.95,12,{},0),
        ('Nominal kütle tahmini',2.41,16,{},0),('Mevcut kumanda açığı',1.95,16,dict(hardware=False),0),
        ('Araç yakın',1.95,16,dict(range_m=2.7),0),('Vinç takılı',1.95,16,dict(winch_free=False),0),
        ('Dönüş enerjisi yetersiz',1.95,16,dict(budget_wh=5.),0),('İniş alanı belirsiz',1.95,16,dict(safe=False),0)]:
    a=flight(m,rho,**params);launch.append(dict(case=label,**a));test(label,a['permission'],expected)

result=dict(tests=tests,release_s=times,launch=launch,route=dict(grid_m=res,start=xy(A),goal=xy(B),detected_at=xy(path[idx]),obstacle=newrock,old_m=round(length(path),2),new_m=round(length(replanned),2),min_hazard_distance_m=round(min(dist[p] for p in replanned),3),max_slope_deg=round(max(slope[p] for p in replanned),2),old_xy_m=list(map(xy,path)),new_xy_m=list(map(xy,replanned))))
(sim/'autonomy.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf-8')
print(len(tests),times,launch[:3],length(path),length(replanned))

img=Image.new('RGB',(1600,900),'#101a22');d=ImageDraw.Draw(img)
orange='#ff8756'; sea='#7ae0d2'; white='#edf1f0'; gray='#b0c1ca'
def txt(x,y,label,sz=24,fill=white,b=False):
    ft=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',sz)
    d.text((x,y),label,fill=fill,font=ft)
def pix(x,y):return round(70+26*x),round(755-26*y)
def num(x,places=2):return f'{x:.{places}f}'.replace('.',',')
txt(62,36,'TÜRKİŞİ ENGINEERING    /    KIZILİZ                                           D16    /    KARAR TESTİ',25,orange,True)
txt(60,78,'Yeni kaya görüldüğünde rota değişimi',49,white,True)
risk=np.zeros((*X.shape,3),float)
risk[:]=[34,63,70];risk+=slope[...,None]*[2.,1.,.3];risk[v]=[82,65,64]
risk[slope>12]=[164,96,54];risk[unc>.45]=[99,115,145];risk[blocked(rocks)]=[196,153,118]
img.paste(Image.fromarray(risk[::-1].astype('uint8')).resize((937,573),Image.Resampling.NEAREST),(70,183))
for i in range(0,37,6):
    x,y=pix(i,0)
    d.line((x,183,x,755),fill='#48606a');txt(x-7,760,str(i),19,gray)
for j in range(0,23,4):
    x,y=pix(0,j);d.line((x,y,1006,y),fill='#48606a');txt(30,y-13,str(j),19,gray)
d.line([pix(*xy(p)) for p in path],fill='#dca569',width=4)
d.line([pix(*xy(p)) for p in replanned],fill=sea,width=8,joint='curve')
for p,label,color in [(A,'A',sea),(B,'B',sea),(path[idx],'Tespit',white),(obs,'Kaya',orange)]:
    x,y=pix(*xy(p));sz=21 if p==obs else 9
    d.ellipse((x-sz,y-sz,x+sz,y+sz),fill=color)
    txt(x-10,y+sz+5,label,21,white,True)
txt(70,805,'Metre    /    Kahverengi alanlar aracın merkezine yasak. Mavi bölge düşük görüntü güvenini gösterir.',22,gray)
txt(1060,180,'İLK ROTA',21,orange,True)
txt(1060,215,num(length(path))+' m',44,white,True)
txt(1060,299,'YENİ ROTA',21,sea,True)
txt(1060,331,num(length(replanned))+' m',44,white,True)
txt(1060,420,'Engel yarıçapı   0,80 m',24,white,True)
txt(1060,466,'A* üst koridordan geçiş buldu.',22,gray)
txt(1060,541,'Engel yarıçapı   1,15 m',24,white,True)
txt(1060,586,'İki koridor da kapandı.',22,gray)
txt(1060,663,'DUR  /  HARİTAYI YENİLE',25,orange,True)
txt(1060,714,'Sentetik yüzey   •   0,25 m ızgara',22,gray)
img.save(ROOT/'gorsel'/'autonomy.png')
