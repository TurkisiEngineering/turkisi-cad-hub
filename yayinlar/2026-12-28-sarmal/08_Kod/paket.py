from pathlib import Path
import zipfile,json,hashlib
r=Path(__file__).resolve().parents[1]
def read(f):return json.loads((r/'09_Kontrol'/f).read_text(encoding='utf-8'))
d=read('B2_delta.json');sc=read('solidcraft.json')
assert d['valid']==d['n']==230 and d['hits']==[] and not d['failed']
assert not read('B2_sweep.json')['hits']
assert len(read('B2_sweep.json')['s_mm'])==18
assert sc[-1]['body_count']==230 and sc[-1]['total']['open_bodies_skipped']==0
assert read('manken.json')[-1]['body_count']==238
assert not sc[-4]['conflicts'] and not sc[-4]['errors']
assert abs(sc[-4]['joints'][1]['values'][0]['value']-31.62955)<.001
assert abs(sc[-2]['joints'][1]['values'][0]['value'])<.001
assert abs(d['volume']-sc[-1]['total']['volume_mm3'])<1
assert hashlib.sha256((r/'03_STEP/SARMAL_B.step').read_bytes()).hexdigest()==d['sha256']
for v,f in [('Montaj',144),('Sarilma',288)]:
    t=(r/'09_Kontrol'/f'{v}.txt').read_text()
    assert 'progress=end' in t and 'frame='+str(f) in t
for file in (r/'08_Kod/mesh').glob('*_lug*'):
    if '-170' in file.name: print('old mesh excluded',file)
paths=[r/name for name in ('SARMAL.html','BASLA.md','requirements.txt','kaynak.py','SARMAL_Oynat.cmd')]
paths.extend(r/name for name in ('README.md','.gitattributes','.gitignore') if (r/name).is_file())
for folder in sorted(r.glob('0[1-9]_*')):
    for f in sorted(folder.rglob('*')):
        if not f.is_file() or f.is_symlink():
            continue
        if any(part == '__pycache__' or part.lower().startswith('yedek') for part in f.relative_to(r).parts):
            continue
        if f.name.endswith(('.bak','.pyc','.log','.blend1','.lock')) or f.name.startswith('rapor-'):
            continue
        if '_lug' in f.name and '-170' in f.name:
            continue
        paths.append(f)
dest=r/'SARMAL_B2.zip'
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for f in paths:
        assert f.stat().st_size>0,f
        item=zipfile.ZipInfo('SARMAL/'+f.relative_to(r).as_posix())
        item.create_system=3
        item.external_attr=0o100644 << 16
        z.writestr(item, f.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
with zipfile.ZipFile(dest) as z:
    assert z.testzip() is None
print(len(paths),dest.stat().st_size,'bytes. CRC OK, STEP matched; 230 bodies, 238 rigged; both movie logs checked.')
