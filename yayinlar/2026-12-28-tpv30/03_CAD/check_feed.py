from feed import *
assert len(items)==38
def collision(a,b):
    aa,bb=a.BoundingBox(),b.BoundingBox()
    if all(min(getattr(aa,k+'max'),getattr(bb,k+'max'))-max(getattr(aa,k+'min'),getattr(bb,k+'min'))>1e-4 for k in 'xyz'):
        return a.intersect(b).Volume()
    return 0
print('MİHENK 30 / F / Rev B', flush=True)
clashes=[]
for i,p in enumerate(items):
    a=p['shape']
    assert a.isValid() and len(a.Solids())==1,p['id']
    for q in items[:i]:
        v=collision(a,q['shape'])
        if v>1e-4: clashes.append((p['id'],q['id'],v))
print('Valid solids',len(items),'pairs',len(items)*(len(items)-1)//2,'clashes',clashes,flush=True)
for d in (5,10,15,20,25,30):
    for p in items:
        if p['id'] in ('F18','F19'):
            a=p['shape'].translate((0,-d,0))
            for q in items:
                if q['id'] in ('F18','F19'): continue
                v=collision(a,q['shape'])
                if v>1e-4: clashes.append((d,p['id'],q['id'],v))
print('Slider at 5...30 mm in 5 mm steps, cumulative clashes',clashes,flush=True)
assert not clashes
