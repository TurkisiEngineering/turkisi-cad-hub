"""Bağımsız STEP okuma ve analitik ölçü karşılaştırması. CAD salt okunur."""
import os, sys, json, math, hashlib, time, importlib
sys.dont_write_bytecode=True
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','TBB_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.Message import Message
from model import Model, ROOT, CAD
import OCP
Message.DefaultMessenger_s().ChangePrinters().Clear()
OUT=ROOT/'kontrol/checkstep.json'
MD=ROOT/'rapor/checkstep.md'
BTOL=.001
VTOL=1e-6
MODULES='body mobility wheels arm mast drone sky'.split()

def analytical(shape,T):
    # Altı zarf koordinatı ve net hacim. STEP yazıcı ve kernel.py çağrılmaz.
    R,t=T[:3,:3],T[:3,3]
    k,a,b,h=shape
    if k=='box':
        rad=np.abs(R)@np.array([a,b,h])/2.
        return np.r_[t-rad,t+rad,a*b*h]
    if k=='poly':
        def prism(ring):
            p=np.asarray(ring)
            return .5*abs(np.dot(np.cross(p,np.roll(p,-1,axis=0)).sum(axis=0),b))
        v=prism(a)-sum(prism(hole) for hole in h)
        p=np.vstack([a,np.asarray(a)+b])@R.T+t
        return np.r_[p.min(0),p.max(0),v]
    if k=='cyl':
        v=math.pi*(a*a-b*b)*h
        b=a
    else:
        assert k=='cone'
        v=math.pi*(a*a+a*b+b*b)*h/3.
    d=R[:,2]*h/2
    rr=np.linalg.norm(R[:,:2],axis=1)
    return np.r_[t+np.minimum(-d-a*rr,d-b*rr),t+np.maximum(-d+a*rr,d+b*rr),v]

def measured(path):
    r=STEPControl_Reader()
    if r.ReadFile(str(path))!=IFSelect_RetDone:raise ValueError('STEP okunamadı')
    nr=r.NbRootsForTransfer()
    if not nr or r.TransferRoots()!=nr:raise ValueError('Eksik STEP kökü')
    root=r.OneShape()
    if root.IsNull():raise ValueError('Boş şekil')
    exp=TopExp_Explorer(root,TopAbs_SOLID)
    bad=[];rows=[]
    while exp.More():
        s=exp.Current()
        if not BRepCheck_Analyzer(s).IsValid():bad.append(len(rows))
        bb=Bnd_Box()
        BRepBndLib.AddOptimal_s(s,bb,False,False)
        props=GProp_GProps()
        BRepGProp.VolumeProperties_s(s,props)
        rows.append((*bb.CornerMin().Coord(),*bb.CornerMax().Coord(),props.Mass()))
        exp.Next()
    if not rows:raise ValueError('Katı içermiyor')
    return np.array(rows),bad

def check(path,expected,ids):
    rec={'file':path.relative_to(CAD).as_posix(),'expected_n':len(expected),'pass':False}
    try:
        rec['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
        data,bad=measured(path)
        lo=data[:,:3].min(axis=0);hi=data[:,3:6].max(axis=0)
        rec.update(n=len(data),invalid=bad,min_mm=lo.tolist(),max_mm=hi.tolist(),size_mm=(hi-lo).tolist(),sum_volume_mm3=float(data[:,6].sum()))
        expected=np.array(expected)
        # Bire bir eşleştirme. Eş parçaların sayısını ve yerleşimini de koru.
        cost=cdist(expected[:,:6],data[:,:6],metric='chebyshev')/BTOL
        cost=np.maximum(cost,np.abs(data[:,6][None,:]/expected[:,6,None]-1)/VTOL)
        row,col=linear_sum_assignment(cost)
        e=np.abs(data[col,:6]-expected[row,:6]).max(axis=1)
        ev=np.abs(data[col,6]/expected[row,6]-1)
        fail=[dict(id=ids[row[i]],bound_mm=float(e[i]),volume_rel=float(ev[i])) for i in np.where((e>BTOL)|(ev>VTOL))[0]]
        rec.update(max_bound_mm=float(e.max()),max_volume_rel=float(ev.max()),mismatches=fail)
        rec['pass']=bool(not bad and not fail and len(data)==len(expected) and min(data[:,6])>0)
    except Exception as exc:rec['error']=repr(exc)
    return rec

def num(v,n=3):
    return f'{v:.{n}f}'.replace('.',',')

def main():
    start=time.time();m=Model()
    for n in MODULES:
        m.sys=n;importlib.import_module(n).build(m)
    # Katlı direk için +Y çevresinde -90 derece. Ortak CAD pivotu etrafında.
    fold=np.eye(4);fold[:3,:3]=[[0,0,-1],[0,1,0],[1,0,0]]
    pivot=np.array(m.joints['MAST']['p'])
    fold[:3,3]=pivot-fold[:3,:3]@pivot
    tasks=[]
    for key,parts in [('KIZILIZ',m.parts),('KIZILIZ_Yuzey',[p for p in m.parts if p['sys']!='sky'])]+[
          ('systems/'+mod,[p for p in m.parts if p['sys']==mod]) for mod in MODULES]:
        exp=[];ids=[]
        for p in parts:
            T=p['T']
            if key=='KIZILIZ' and p['group'] in {'MAST','PAN','TILT'}:T=fold@T
            exp.append(analytical(m.shapes[p['id']],T));ids.append(p['group']+'/'+p['id'])
        tasks.append((CAD/(key+'.step'),exp,ids))
    n_asm=len(tasks)
    for pid,sh in m.shapes.items():
        tasks.append((CAD/'parts'/(pid+'.step'),[analytical(sh,np.eye(4))],[pid]))
    unexpected=sorted(str(f.relative_to(CAD)) for f in [*CAD.glob('*.step'),*CAD.glob('systems/*.step'),*CAD.glob('parts/*.step')] if f not in {t[0] for t in tasks})
    result={'OCP':OCP.__version__,'tol_mm':BTOL,'tol_relative_volume':VTOL,'files':[],'unexpected':unexpected,'complete':False}
    print('Denetim',len(tasks),flush=True)
    for i,args in enumerate(tasks):
        rec=check(*args);result['files'].append(rec)
        if i<n_asm or i%50==0 or not rec['pass']:
            print(i+1,rec['file'],rec['n'] if 'n' in rec else rec.get('error'),rec['pass'],rec.get('size_mm'),rec.get('mismatches',[])[:1],flush=True)
            OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf-8')
    result['complete']=True
    result['elapsed_s']=round(time.time()-start,2)
    ok=sum(r['pass'] for r in result['files'])
    result['pass_count']=ok
    OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf-8')
    asm=result['files'][:n_asm];details=result['files'][n_asm:]
    max_b=max(r.get('max_bound_mm',0) for r in result['files'])
    max_v=max(r.get('max_volume_rel',0) for r in result['files'])
    rows=['# Bağımsız STEP yeniden okuma denetimi','',
          f"İki montaj, yedi alt sistem ve {len(details)} tekil geometri olmak üzere **{len(tasks)} dosyanın {ok} adedi** tüm denetimleri geçti. Tekil parçalarda {sum(f['pass'] for f in details)}/{len(details)} dosya geçti. Dosya başına SHA-256 özeti, sınır kutusu, hacim toplamı ve hata listesi `kontrol/checkstep.json` içinde yer alır.",'',
          '| Dosya | Beklenen | Okunan | X × Y × Z (mm) | Sonuç |','|---|---:|---:|---|---|']
    for a in asm:
        dims=' × '.join(num(x,2) for x in a.get('size_mm',[]))
        rows.append(f"| {a['file']} | {a['expected_n']} | {a.get('n','—')} | {dims} | {'Geçti' if a['pass'] else 'İncele'} |")
    rows+=['','## Yöntem ve sınırlamalar','',
        'Kaynak modüller `model.Model` ile bellekte tekrar üretildi. Ana montajda direk −90° katlı, yüzey sürümünde dik ve Sky Crane ayrılmıştır. Alt sistemler nominal konumda, tekil parça dosyaları yerel eksenlerdedir. Kutu, silindir, koni ve delikli prizma için altı koordinat sınırı ve hacim bağımsız analitik bağıntılarla çıkarıldı. Bir prizmanın hacmi, dış ve iç poligon alan vektörleri ile öteleme vektörünün skaler çarpım farklarından bulunur.','',
        f"OpenCascade {OCP.__version__} STEP okuyucu bütün dosya köklerini aktardıktan sonra her katı `BRepCheck_Analyzer` ile sınandı. Her ölçülen katı, sınır kutusu ve hacim farklarına göre tam bir referans parçaya atanır. Kabul sınırları her koordinat için {num(BTOL)} mm ve her hacim için bağıl 10⁻⁶ düzeyindedir. Eşleşmelerde en büyük koordinat sapması {max_b:.3g} mm, en büyük bağıl hacim sapması {max_v:.3g} olarak ölçüldü.",'',
        'Bu eşikler dosya aktarımına özgüdür. İmalat toleransı ya da uçuş onayı oluşturmaz. Aynı kutu ve hacmi veren farklı iç ayrıntılar, temaslar, mafsal hareketi, malzeme, renk ve ürün ağacındaki adlar bu testle doğrulanmaz. Yazıcı ve okuyucu aynı geometrik çekirdek ailesindendir. Farklı CAD çekirdeğinde yeniden açma ve ölçüm ayrıca önerilir. Hacimler olası örtüşmeler çıkarılmadan parça bazında toplanır.','',
        'Yeniden denetim için proje kökünde `.venv/Scripts/python.exe -B -X utf8 src/checkstep.py` çalıştırılır.']
    if ok<len(tasks):rows+=['','## İnceleme gereken dosyalar','',', '.join(a['file'] for a in result['files'] if not a['pass'])]
    if unexpected:rows+=['','Kapsam dışında bulunan STEP dosyaları '+', '.join(unexpected)]
    MD.write_text('\n'.join(rows)+'\n','utf-8')
    print('Sonuç',ok,len(tasks),max_b,max_v,result['elapsed_s'],flush=True)
    if ok!=len(tasks):sys.exit(1)
if __name__=='__main__':main()
