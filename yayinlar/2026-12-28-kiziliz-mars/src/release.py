"""Görev paketi. Yerel çalışma ortamı, ilk revizyon ve geçici kareler taşınmaz."""
from pathlib import Path
import hashlib,json,csv,re,zipfile,sys
from collections import Counter
from urllib.parse import unquote
R=Path(__file__).resolve().parents[1]
def check():
    docs=['MONTAJ.html','IZLE.html','KIZILIZ.html','app/index.html','rapor/Muhendislik.html','rapor/Arastirma.html']
    for n in docs:
        p=R/n;text=p.read_text('utf8')
        for ref in re.findall('(?:href|src)="([^"]+)"',text):
            if ref.startswith(('http:','https:','data:','mailto:')):continue
            if ref.startswith('#'):assert 'id="'+ref[1:]+'"' in text,(p,ref)
            else:
                link=(p.parent/unquote(ref).split('#')[0]).resolve()
                assert link.is_relative_to(R) and link.exists(),(p,ref)
    d=json.loads((R/'cad/scene.json').read_text('utf8'))
    rev=json.loads((R/'kontrol/rev2.json').read_text('utf8'))
    vol=json.loads((R/'cad/volumes.json').read_text('utf8'))
    meas=list(csv.reader((R/'kontrol/rev2.csv').open(encoding='utf8'),delimiter=';'))[1:]
    assert len(meas)==len(d['parts'])==rev['closed']==1342
    assert len(rev['joints'])==len(d['joints'])==49 and len(rev['links'])==19 and not rev['errors'] and not rev['conflicts']
    assert Counter(re.search(r'P[0-9]{4}',n)[0] for n,v,c in meas)==Counter(p['id'] for p in d['parts'])
    maxdelta=max(abs(vol[re.search(r'P[0-9]{4}',n)[0]]-float(v)) for n,v,c in meas)
    assert maxdelta<.01,maxdelta
    with zipfile.ZipFile(R/'cad/KIZILIZ.sc') as z:
        assert z.testzip() is None
        assert len([a for a in z.namelist() if a.endswith('.step')])==50
    assert len(list((R/'cad/parts').glob('*.step')))==498
    assert len(list((R/'cad/drawings').glob('*.dxf')))==9
    assert len(list((R/'arastirma').glob('??.md')))==30
    assert len(list((R/'film/bolumler').glob('*.mp4')))==16
    steps=json.loads((R/'kontrol/checkstep.json').read_text('utf8'))['files']
    assert len(steps)==507 and all(x['pass'] for x in steps)
    for item in steps:
        assert sha(R/'cad'/item['file'])==item['sha256'],item['file']
    films=json.loads((R/'kontrol/video.json').read_text('utf8'))
    assert len(films)==20 and sum(p[4] for p in films)==9152
    res={'version':'2.1','solidcraft_sha256':sha(R/'cad/KIZILIZ.sc'),'closed':1342,'max_volume_delta_mm3':maxdelta,'step_readback':len(steps),'tech_clips':16,'movie_frames':2496,'research_notes':30,'engineering_agents':30,'documents':docs}
    assert not rev['floating']
    cur=json.loads((R/'kontrol/test2.json').read_text())
    vals={p['id']:p['values'][0]['value'] for p in cur['joints'] if p['values']}
    assert not cur['errors'] and not cur['conflicts'] and not cur['floating']
    assert all(abs(vals[p['b']]-vals[p['a']]*p['ratio']-p['offset'])<1e-6 for p in cur['links'])
    assert all(abs(x['values'][0]['value']-(-90 if x['name']=='J_MAST' else 0))<1e-8 for x in rev['joints'] if x['values'])
    hashes=json.loads((R/'kontrol/viewer_r2.json').read_text('utf8'))['hashes']
    assert all(sha(R/file)==val for file,val in hashes.items())
    kit=json.loads((R/'kontrol/drive_kit.json').read_text())
    assert kit['solids']==229 and all(not t['hits'] for t in kit['tests'])
    with zipfile.ZipFile(R/'cad/variant/ONCU_R2E.sc') as z:assert z.testzip() is None
    e=json.loads((R/'kontrol/kit_sc.json').read_text())
    assert e['closed']==229 and len(e['joints'])==18 and len(e['links'])==14 and not e['errors'] and not e['conflicts']
    assert len(list((R/'cad/variant/R2E/parts').glob('*.step')))==87
    bo=json.loads((R/'kontrol/testboard.json').read_text())
    assert bo['design']==bo['research']==30 and bo['archive']==12 and bo['sky_locks'] and bo['manual_limit']==42.5
    assert len((R/'sim/vertical_sweep.csv').read_text().splitlines())==19
    assert not json.loads((R/'kontrol/events.json').read_text())['current'][-1]
    res.update(joints=49,links=19,drive_kit=229,kit_tests=sum(t['checks'] for t in kit['tests']))
    native=json.loads((R/'kontrol/native.json').read_text())
    library=json.loads((R/'kontrol/library.json').read_text())
    assert set(native)==set(library) and len(native)==7
    assert sum(s['closed'] for s in native.values())==1342
    assert all(sha(R/'cad/systems'/(name+'.sc'))==item['sha256'] for name,item in native.items())
    assert all(len(lst)==3 and all((R/ref).is_file() for ref in lst) for lst in library.values())
    res.update(native_systems=len(native),library_tests=21)
    print(res,flush=True)
    (R/'kontrol/kabul.json').write_text(json.dumps(res,indent=2),'utf8')
def sha(f):
    with f.open('rb') as b:return hashlib.file_digest(b,'sha256').hexdigest()
def bundle():
    own=['KIZILIZ.html','OKU.md','ARAYUZ.md','requirements.txt','CANLI.html','pano.js','IZLE.html','ekip.js','MONTAJ.html','montaj.js']
    files=[R/p for p in own]
    for d in ['app','arastirma','cad','gorsel','sim','src','rapor','film','kontrol']:
        files.extend(p for p in sorted((R/d).rglob('*')) if p.is_file() and '__pycache__' not in p.parts and 'rev10' not in p.parts and p.suffix.lower() not in ('.log','.pyc','.tmp') and p.name!='bitir')
    records=[sha(f)+'  '+f.relative_to(R).as_posix() for f in files]
    manifest=R/'SHA256.txt';manifest.write_text('\n'.join(records)+'\n','utf8')
    zz=R/'KIZILIZ_R21.zip'
    with zipfile.ZipFile(zz,'w',allowZip64=True) as z:
        for f in [*files,manifest]:
            z.write(f,'KIZILIZ_R21/'+f.relative_to(R).as_posix(),compress_type=zipfile.ZIP_STORED if f.suffix in ['.mp4','.jpg','.png','.sc','.pdf'] else zipfile.ZIP_DEFLATED,compresslevel=2)
    with zipfile.ZipFile(zz) as z:
        assert len(z.namelist())==len(files)+1
        for row in z.read('KIZILIZ_R21/SHA256.txt').decode('utf8').splitlines():
            digest,relative=row.split('  ',1)
            with z.open('KIZILIZ_R21/'+relative) as src:
                assert hashlib.file_digest(src,'sha256').hexdigest()==digest,relative
        print(len(files)+1,zz.stat().st_size,sha(zz),flush=True)
if __name__=='__main__':
    check()
    if '--zip' in sys.argv:bundle()
