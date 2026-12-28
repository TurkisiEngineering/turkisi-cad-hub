import cadquery as cq,json,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1]
items=sum([json.loads((P/'03_CAD'/(m+'.json')).read_text(encoding='utf8')) for m in 'controls drive vidab'.split()],[])
for r in items:
 if r['id'] in ('K060','K061','D21','D20','S01'):
  s=cq.importers.importStep(str(P/'04_STEP'/'Parca'/(r['id']+'.step'))).val()
  print(r['id'],r['vol'],s.Volume(),s.isValid(),len(s.Faces()),flush=True)
  if not s.isValid():
   for i,f in enumerate(s.Faces()):
    if not f.isValid(): print(i,f.geomType(),f.Center(),f.Area(),flush=True)
