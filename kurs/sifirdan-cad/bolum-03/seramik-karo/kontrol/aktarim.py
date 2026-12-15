"""Onaylı Python kaynağından STEP aktarımı ve ayrı süreçte yeniden okuma.

.venv/Scripts/python.exe out/seramik-karo/kontrol/aktarim.py yaz
.venv/Scripts/python.exe out/seramik-karo/kontrol/aktarim.py oku
"""
from pathlib import Path
import hashlib
import json
import re
import runpy
import sys
from collections import Counter
import build123d as b

here = Path(__file__).resolve().parent
root = here.parent
stem = "seramik-karo-r1"
source = root / (stem + ".py")
target = root / (stem + ".step")
points = [(40,114), (45,35), (140,15), (110,100), (90,135), (50,75), (15,75), (100,40)]
abc = 'ABCDEFGH'
def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def measure(shape):
    box = shape.bounding_box()
    faces = list(shape.faces())
    solids = list(shape.solids())
    adjacency = Counter(sum(e.is_same(k) for f in faces for k in f.edges()) for e in shape.edges())
    assert len(solids)==1 and shape.is_valid and solids[0].is_valid and shape.is_manifold
    assert set(adjacency)=={2} and len(shape.shells())==1
    data = dict(version=b.__version__, count=len(solids), valid=bool(shape.is_valid),
                manifold=bool(shape.is_manifold), adjacency=dict(adjacency),
                volume=shape.volume, bounds=list(zip(tuple(box.min),tuple(box.max))),
                area={}, interval={}, outline={}, diagonal=[], topo=[len(faces),len(shape.edges()),len(shape.vertices())])
    planes=[f for f in faces if f.normal_at().Z > 0.999999]
    assert len(planes) == 8
    for key,(x,y) in zip(abc,points):
        ray=b.Axis((x,y,-2),(0,0,1))
        hits=sorted((p.Z,idx) for idx,f in enumerate(faces) for p,_ in f.find_intersection_points(ray))
        assert len(hits)==2 and abs(hits[0][0])<1e-7
        top=faces[hits[1][1]]
        assert top.normal_at().Z>0.999999 and not top.inner_wires()
        data["interval"][key]=[h[0] for h in hits]
        data["area"][key]=top.area
        wire=top.outer_wire()
        data["outline"][key]=[list(e.start_point())[:2] for e in wire.order_edges()]
        if key=='H':
            for e in top.edges():
                size=e.bounding_box().size
                if size.X>1.0 and size.Y>1.0:
                    data["diagonal"].append([e.length,list(e.start_point()),list(e.end_point())])
    data["diagonal"].sort(reverse=True)
    assert len(data["diagonal"])==2
    assert abs(sum(data["area"].values())-box.size.X*box.size.Y)<1e-5
    assert abs(sum(data["area"][k]*(v[1]-v[0]) for k,v in data["interval"].items())-data["volume"])<1e-5
    return data

def save(path,obj):
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def report(a,b2,schema):
    lines=['# STEP aktarımı · seramik-karo · r1','',
           '- Program ve alıcı — build123d '+a['version']+' → build123d '+b2['version']+' (program kartı draft)',
           '- Model — [seramik-karo-r1.py](seramik-karo-r1.py) → [seramik-karo-r1.step](seramik-karo-r1.step)',
           '- Şartname — [DESIGN_SPEC.md](DESIGN_SPEC.md) §6, 2026-12-15',
           '- Hazırlayan — step-exchange, 2026-12-15','',
           'Ders alıcısı AP214 ve AP242 kabul ediyor. Dosyanın gerçek FILE_SCHEMA değeri **'+schema+'**. '
           'Uzunluk birimi MILLI METRE. PMI talebi yok. Düzenlenebilir parametreler Python kaynağında korunur.','',
           'İlk Python sürecinde model yeniden oluşturuldu ve ölçüldü. Ardından mm cinsinden dışa aktarıldı. '
           'İkinci süreç yalnız STEP geometrisini yükledi. Aşağıdaki farklar aktarılan değerden kaynak değerinin çıkarılmasıyla bulundu. '
           'Toleranslar [R1 ders kararlarından](girdi/04-ders/kapsam.md) alındı.','',
           '| büyüklük | kaynak | aktarılan | fark | birim | nasıl ölçüldü | aktarım toleransı |',
           '|---|---|---|---|---|---|---|']
    def row(label,u,v,unit,how,tol='±0.01'):
        x,y=([u],[v]) if not isinstance(u,list) else (u,v)
        limit={'±0.01':0.01,'0':0,'±0.1%':a["volume"]*0.001}[tol]
        assert all(abs(i-j)<=limit for i,j in zip(x,y))
        lines.append('| '+' | '.join([label,'..'.join(map(str,x)),'..'.join(map(str,y)),
            ' / '.join(str(j-i) for i,j in zip(x,y)),unit,how,tol])+' |')
    row('katı sayısı',a['count'],b2['count'],'adet','solids()','0')
    row('hacim',a['volume'],b2['volume'],'mm³','Katının B-rep hacmi','±0.1%')
    for n,axis in enumerate("XYZ"):
        row('sınır kutusu '+axis,a['bounds'][n],b2['bounds'][n],'mm','bounding_box, iki uç')
    for i,k in enumerate(abc):
        def span(obj):
            lo,hi=obj['interval'][k]
            return hi-lo
        row('D'+str(18+i)+' '+k+' kalınlığı',span(a),span(b2),'mm',
            'Düşey doğru ve yüz kesişimleri, XY = '+str(points[i]))
    for i,k in enumerate('CDFH'):
        row('D'+str(36+i)+' '+k+' bağıl kotu',a['interval'][k][1]-a['interval']['A'][1],
            b2['interval'][k][1]-b2['interval']['A'][1],'mm','Üst yüzün A düzlemine göre yüksekliği')
    for i in range(2):
        row('K'+str(i+1)+' üst kenar',a['diagonal'][i][0],b2['diagonal'][i][0],'mm','H üst düzlemindeki eğik kenarın B-rep boyu')
    def tip(obj):
        segment=obj['diagonal'][0][1:]
        return min(segment,key=lambda p:p[1])
    def toe(obj):
        return min(p[0] for p in obj['diagonal'][1][1:])-min(p[0] for p in obj['outline']['H'])
    row('D6 bant alt kenarı',toe(a),toe(b2),'mm','H tabanında iki köşe arasında X farkı')
    for i,axis in enumerate('XY'):
        row('D'+str(34+i)+' alt uç '+axis,tip(a)[i],tip(b2)[i],'mm','Uzun eğik üst kenarın alt ucundaki koordinat')
    from math import dist
    distances=[]
    for k in abc:
        v1,v2=a['outline'][k],b2['outline'][k]
        assert len(v1)==len(v2)
        for p,q in ((v1,v2),(v2,v1)):
            distances.extend(min(dist(point,t) for t in q) for point in p)
    assert max(distances)<0.01
    lines.extend(['','## Topoloji ve yön','',
        'İki ölçümde de bir geçerli katı, bir kabuk ve kenar başına iki komşu yüz saptandı. '
        'Kaynak ve geri okuma için yüz, kenar ve köşe sayıları sırasıyla '+str(a['topo'])+' ve '+str(b2['topo'])+'. '
        'Düşey doğruların her biri Z=0 arka yüzü ile +Z yönündeki tek bir üst yüz arasında malzeme buldu. '
        'Sekiz XY konumunda aynı teraslar bulundu. Şeridin solda, üçgenin sağ altta olması eksen yönlerini de doğruluyor.','',
        'Her bölgenin sınırındaki tüm XY köşeleri iki yönde karşılaştırıldı. En büyük en yakın köşe uzaklığı '
        +str(max(distances))+' mm. Alt uçtaki kısa kenar geri okumada korundu. '
        'Bütün aktarım farkları ders eşiklerinde. Bu denetim nominal Rev C geometrisinin aktarımını kapsar.','',
        '## Tekrar kontrol','',
        'Yöntem [aktarim.py](kontrol/aktarim.py) içinde. Ham ölçüler [kaynak](kontrol/kaynak.json) ve [STEP](kontrol/step.json) kayıtlarında bulunur.','',
        'STEP SHA-256 `'+b2['hash']+'`',''])
    (root/'EXCHANGE_R1.md').write_text('\n'.join(lines), encoding='utf-8')

if __name__=='__main__':
    if sys.argv[1]=='yaz':
        job=json.loads((root/'WORKFLOW.json').read_text(encoding='utf8'))
        assert job['records']['review']['verdict']=='OK'
        assert (root/'REVIEW_R1.md').read_text(encoding='utf-8-sig').splitlines()[0]=='KARAR: APPROVED'
        assert job['records']['model']['hashes'][source.name]==digest(source)
        assert not target.exists(), 'Kayıtlı çıktıyı koru'
        model=runpy.run_path(str(source))['part']
        s=measure(model)
        s['hash']=digest(source)
        save(here/'kaynak.json',s)
        assert b.export_step(model,str(target),unit=b.Unit.MM)
    elif sys.argv[1]=='oku':
        s=measure(b.import_step(str(target)))
        s['hash']=digest(target)
        save(here/'step.json',s)
        header=target.read_text(encoding='ascii',errors='replace')
        schema=re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']+)",header).group(1)
        assert schema.startswith(('AUTOMOTIVE_DESIGN','AP242_MANAGED_MODEL_BASED_3D_ENGINEERING'))
        assert re.search(r"SI_UNIT\s*\(\s*\.MILLI\.\s*,\s*\.METRE\.",header)
        assert len(re.findall(r"=\s*MANIFOLD_SOLID_BREP\s*\(",header))==1
        report(json.loads((here/'kaynak.json').read_text()),s,schema)
    else:
        raise SystemExit('yaz veya oku')
    print({k:v for k,v in s.items() if k!='outline'})

