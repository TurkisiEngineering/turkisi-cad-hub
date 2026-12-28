"""R2.1 teslimler arası tutarlılık denetimi. Deneysel yeterliliği kapsamaz."""
from pathlib import Path
from collections import Counter
from urllib.parse import unquote
import hashlib,json,zipfile,csv,re,math
import numpy as np
import av
R=Path(__file__).resolve().parents[1]
def read(p):return (R/p).read_text('utf-8-sig')
def data(p):return json.loads(read(p))
def sha(p):
    with (R/p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def seal(p,files):
    with zipfile.ZipFile(R/p) as z:
        a=Counter(hashlib.sha256(z.read(x)).hexdigest() for x in z.namelist() if x.endswith('.step'))
    assert a==Counter(sha(x) for x in (R/files).glob('*.step'))
    return sum(a.values())
def run():
    proof={}
    docs=[p for d in ['.','app','arastirma','rapor'] for p in (R/d).glob('*') if p.suffix in ['.html','.md']]
    linked=set()
    for p in docs:
        text=p.read_text('utf-8-sig')
        pattern=r'(?:href|src)="([^"]+)"' if p.suffix=='.html' else r'\]\(([^)\n]+)\)'
        refs=re.findall(pattern,text)
        if p.name=='CANLI.html':
            for variable,actual in [("arastirma/'+id+'.md",['arastirma/%02d.md'%i for i in range(1,31)])]:
                if variable in refs:refs.remove(variable);refs.extend(actual)
        for dest in refs:
            if dest.startswith(('http:','https:','mailto:','data:')):continue
            token=unquote(dest.split('#')[0].split('?')[0])
            target=(p.parent/token).resolve() if token else p
            assert target.is_relative_to(R) and target.exists(),(p,dest)
            linked.add((p,dest))
    notes=list((R/'arastirma').glob('??.md'))
    links={link for p in notes for link in re.findall(r'https?://[^)\s\]]+',p.read_text('utf-8-sig'))}
    assert len(notes)==30 and len(links)==107
    assert len(re.findall(r'^\| D\d\d \|',read('rapor/takim.md'),re.M))==30
    proof['docs']=dict(files=len(docs),local_links=len(linked),sources=len(links),research=len(notes),design=30)
    geom=data('cad/scene.json');parts=geom['parts'];joint=geom['joints'];nm=Counter(p['name'] for p in parts)
    assert nm['Kademeli petek 2×20']==12 and nm['Çekiş pabucu']==120 and nm['Motor üst flanşı']==8
    assert nm['Stereo odak camı']==2 and nm['Lidar çıkış penceresi']==1 and nm['Yük halatı']==3
    assert all(joint[x]['kind']=='revolute' for x in ['MAST','PAN','TILT','L','R','B_L','B_R','D_PIN','ROT1','ROT2']+['A'+str(i) for i in range(1,6)])
    assert {p['group'] for p in parts if p['sys']=='wheels'}==set('WL0 WL1 WL2 WR0 WR1 WR2'.split())
    bom=list(csv.reader(read('cad/BOM.csv').splitlines(),delimiter=';'))[1:]
    assert len(bom)==len(parts)
    for p,row in zip(parts,bom):
        assert [p['sys'],p['group'],p['name']]==row[1:4] and p['id']==row[5] and row[4]
    native=data('kontrol/native.json');view=data('kontrol/viewer_r2.json')
    assert all(view['parts']['#part-'+k]['parts']==item['closed'] for k,item in native.items())
    assert not view['errors'] and all(view[k] for k in ['offline','playback','mobile','cut','explode','coupling','selection','lock'])
    proof['cad']=dict(BOM=len(bom),joints=len(joint),native=len(native),main_groups=seal('cad/KIZILIZ.sc','cad/groups'),R2E_groups=seal('cad/variant/ONCU_R2E.sc','cad/variant/R2E/groups'))
    inter=data('kontrol/crosscheck.json')
    assert all(sha(p)==h for p,h in inter['hashes'].items())
    assert len(inter['results'])==1088 and not inter['errors']
    hits={k:len(d['overlaps']) for k,d in inter['results'].items() if d['overlaps']}
    assert sorted(hits.values())==[6,30] and all(k.startswith('negative') for k in hits)
    proof['contact']=dict(clear=inter['normal_count'],negative=hits)
    road=data('sim/terrain.json')['frames']
    assert len(road)==501 and all(len(x['spin'])==6 and abs(x['L']+x['R'])<1e-5 for x in road)
    arm=data('sim/arm.json')['frames']
    assert len(arm)==361 and all(len(x['q'])==5 for x in arm) and data('sim/grains.json')['geometry_error_mm']<1.e-4
    flex=data('sim/flex.json')
    assert len(flex['nodes'])==len(flex['rock'])==len(flex['flat'])==43620 and len(flex['cases'])==5
    landing=data('sim/descent.json');gates=data('kontrol/events.json')
    assert gates['cuts']['clean']==49.45 and gates['cuts']['unprotected']==45.45 and not gates['current'][-1]
    assert {a['engines'] for a in landing['frames']}>={4,8}
    assert all(q['pass_test'] for q in data('sim/autonomy.json')['tests'])
    flight=data('sim/flight.json')['frames']
    assert len(flight)==1101 and flight[-1]['t']==44
    fields=data('kontrol/reconcile.json')
    assert fields['cad_sha256']==sha('cad/scene.json') and fields['instances']==188
    a,b=[x['air'] for x in fields['profiles']]
    assert a['peak_W']<530<b['peak_W'] and a['energy125_Wh']<5.14<b['energy125_Wh'] and b['axial_margin_pct']<20<a['axial_margin_pct']
    assert a['in_air_samples']==751 and abs(a['limit20_kg']-2.28990)<.00001
    energy=list(csv.DictReader(read('sim/budgets.csv').splitlines()))
    assert len(energy)==31059 and all(math.isfinite(float(r[k])) for r in energy for k in ['battery_C','box_C','load_W','SOC_pct'])
    proof['simulation']=dict(road=len(road),arm=len(arm),wheel_nodes=len(flex['nodes']),thermal=len(energy),flight=len(flight),landing=len(landing['frames']),limit20_kg=a['limit20_kg'])
    # R2.1 korunan filmlerde, tam çözme kaydı alınan R2 dosyalarının kimliği doğrulanır.
    films=data('kontrol/video.json')
    prior=R/'kontrol/filmler.sha256'
    if not prior.exists():prior=R.parent/'R2'/'SHA256.txt'
    known={p:h for h,p in [s.split('  ',1) for s in prior.read_text('utf8').splitlines()] if p.endswith('.mp4')}
    assert len(known)==len(films)==20 and all(sha(p)==h for p,h in known.items())
    (R/'kontrol/filmler.sha256').write_text(''.join(h+'  '+p+'\n' for p,h in sorted(known.items())),'utf8')
    with av.open(str(R/'film/KIZILIZ.mp4')) as v:
        assert len(v.streams.audio)==1 and v.streams.video[0].frames==2496
        marks=v.chapters()
        assert len(marks)==14
        assert np.allclose([x['start']*float(x['time_base']) for x in marks],[0,6,15,17.8,21,28,34,40,46,51,62,73,84,98])
    proof['media']=dict(identical_files=len(known),chapters=len(marks),frames=sum(x[4] for x in films))
    print(proof,flush=True)
    (R/'kontrol/teslim.json').write_text(json.dumps(proof,indent=2),'utf8')
if __name__=='__main__':run()

