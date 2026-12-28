"""B-rep reimport and nominal interference screening; all coordinates in mm."""
from pathlib import Path
import json, math, time, os, hashlib
from itertools import combinations
root=Path(__file__).resolve().parents[1]
out=root/'09_Kontrol'
data=json.loads((out/'parts.json').read_text(encoding='utf-8'))
def overlap(a,b):return min(min(a[i+3],b[i+3])-max(a[i],b[i]) for i in range(3))
def box(s):
    b=s.BoundingBox(); return [getattr(b,k) for k in ['xmin','ymin','zmin','xmax','ymax','zmax']]
def union(rows):
    return [(min if i<3 else max)(r[i] for r in rows) for i in range(6)]
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
src=root/'03_STEP/SARMAL_B.step'
checksum=hashlib.sha256(src.read_bytes()).hexdigest()
solids=cq.importers.importStep(str(src)).solids().vals()
print('STEP',len(solids),'source',len(data),flush=True)
info=[(s,box(s),s.Volume(),s.isValid()) for s in solids]
V=sum(t[2] for t in info)
vol0=sum(t['v'] for t in data)
bounds=union([r[1] for r in info]); orig=union([r['box'] for r in data])
M=dict(n=len(info),n0=len(data),valid=sum(t[3] for t in info),bbox=bounds,orig=orig,volume=V,source_volume=vol0,error_mm3=V-vol0)
M['sha256']=checksum
print(M,flush=True);(out/'B2_D10.json').write_text(json.dumps(M,indent=2))
remaining=set(range(len(info))); matches={}; offsets={}
for row in data:
    name=row['name']
    def cost(j):
        return max(abs(a-b) for a,b in zip(info[j][1],row['box']))+abs(info[j][2]-row['v'])/max(1,row['v'])
    if not remaining:break
    j=min(remaining,key=cost)
    remaining.remove(j); matches[name]=info[j][0];offsets[name]=cost(j)
print('Largest deviations',sorted(offsets.items(),key=lambda e:-e[1])[:6],flush=True)
M['max_match_cost']=max(offsets.values())
def test(x,y):
    common=BRepAlgoAPI_Common(x.wrapped,y.wrapped);common.SetRunParallel(False);common.Build()
    if not common.IsDone():raise ValueError('Common failed')
    q=cq.Shape.cast(common.Shape())
    return sum(s.Volume() for s in q.Solids())
tests=[]
for i,j in combinations(data,2):
    if overlap(i['box'],j['box'])<=.05:continue
    a,b=i['name'],j['name']; ga,gb=i['group'],j['group']
    if a not in matches or b not in matches:continue
    priority=(not any(n in ('P0_rim','P1_rim','AL_grip','AR_grip','T_tail','P4_rail') or n.startswith(('P4_stud','P4_standoff')) for n in [a,b]),ga==gb,ga in ('fold','drive','frame') or gb in ('fold','drive','frame'))
    tests.append((priority,a,b))
print('Candidates',len(tests),flush=True)
hits=[];failed=[]
for k,(_,a,b) in enumerate(sorted(tests)):
    try:
        v=test(matches[a],matches[b])
        if v>.0001:
            hits.append((a,b,v)); print('HIT',a,b,v,flush=True)
    except Exception as e:
        failed.append((a,b,str(e)))
    if k%25==0:print(k,flush=True)
M.update(pairs=len(tests),hits=hits,failed=failed)
(out/'B2_D10.json').write_text(json.dumps(M,indent=2))
notes=['# D10 · Bağımsız STEP denetimi','',f'Kaynak listede {len(data)} katı, geri okunan SARMAL_B.step içinde {len(info)} katı. Bunların {M["valid"]} tanesi OCCT geçerlilik kontrolünü geçti.',f'Kaynak hacim toplamı {vol0:.4f} mm³. Yeniden okunan toplam {V:.4f} mm³. Fark {V-vol0:.6f} mm³. Toplamlar parçaların bireysel hacimlerini içerir, birleşim hacmi değildir.',f'Kaynak ve STEP sınırları mm cinsinden xmin, ymin, zmin, xmax, ymax, zmax sırasıyla {orig} ve {[round(a,5) for a in bounds]}.','',f'Bağımsız olarak STEP katıları, eksenlere paralel sınır kutusu ve hacmin yardımıyla kaynak listeye eşlendi. En büyük eşleme maliyeti {M["max_match_cost"]:.6g} (mm cinsinden en büyük sınır farkı + bağıl hacim farkı).',f'Her üç eksende kutu örtüşmesi 0,05 mm üzerinde olan {len(tests)} çiftte geometrik kesişim arandı. 0,0001 mm³ üzerindeki kesişim sayısı {len(hits)}. İşlem hatası sayısı {len(failed)}.','']
if hits:notes+=['|A|B|Ortak hacim (mm³)|','|---|---|---:|']+[f'|{a}|{b}|{v:.6f}|' for a,b,v in hits]
notes+=['','Yalnız açık, nominal duruş incelendi. Kılıf, kablo gerilmesi, tolerans yığınları, mekanizma hareketi, fiziksel temas güvenliği ve üretilebilirlik bu hesapla doğrulanmış sayılmaz. Ayrıntılı kayıt D10.json içinde.']
notes.append('\nSTEP SHA-256 `'+checksum+'`')
(out/'B2_D10.md').write_text('\n'.join(notes).replace(' D10.json',' B2_D10.json'),encoding='utf-8')
print('DONE',len(hits),len(failed),flush=True)
