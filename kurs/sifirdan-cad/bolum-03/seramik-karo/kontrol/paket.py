"""Yerel teslim dosyalarını ve ölçüm kayıtlarını tek ZIP'e topla ve doğrula."""
from pathlib import Path
import json,hashlib,zipfile,re,posixpath
root=Path(__file__).resolve().parents[1]
job=json.loads((root/'WORKFLOW.json').read_text(encoding='utf-8'))
assert list(job['records'])==['intake','spec','model','verify','review','step','views','output-review']
assert all(d['verdict']=='OK' for d in job['records'].values())
def sha(b):
    return hashlib.sha256(b).hexdigest()
files=dict(job["inputs"]["files"])
for item in job['records'].values():
    files.update(item['hashes'])
for name in ['seramik-karo-r1-rapor.pdf','kontrol/kose.png','kontrol/kotlar.png',
             'kontrol/kaynak.json','kontrol/step.json','TESLIM.md','WORKFLOW.json',
             *(x.relative_to(root).as_posix() for x in sorted((root/"kontrol").glob("*.py")))]:
    files[name]=sha((root/name).read_bytes())
out=root/'seramik-karo-r1-teslim.zip'
with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
    for name,h in files.items():
        data=(root/name).read_bytes()
        assert sha(data)==h
        z.write(root/name,name)
    z.writestr('SHA256.txt',''.join(h+'  '+n+'\n' for n,h in sorted(files.items())))
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert sum(x.lower().endswith(('.step','.stp')) for x in z.namelist())==1
    for n,h in files.items():
        assert sha(z.read(n))==h
        if n.endswith('.md'):
            prose=re.sub(r'```.*?```|`[^`]*`','',z.read(n).decode('utf-8-sig'),flags=re.S)
            for href in re.findall(r'\]\(([^)]+)\)',prose):
                if '://' in href or href.startswith('#'):
                    continue
                dest=posixpath.normpath(posixpath.join(posixpath.dirname(n),href.split('#')[0]))
                assert dest in files, (n,href)
    print(len(z.namelist()),'dosya, CRC ve SHA-256 doğrulandı.')
print(out.name,out.stat().st_size,sha(out.read_bytes()))
