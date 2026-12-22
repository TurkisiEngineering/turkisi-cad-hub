"""Marvin Bot Max, 22.12.2026. Özgün STEP salt okunur. Yerel OCP 8 ile modüler okuma."""
import sys, mmap, re, json, hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
import numpy as np
from OCP.TDF import TDF_Label
from OCP.collections import Sequence_TDF_Label as Labels
from OCP.TCollection import TCollection_ExtendedString as Str
from OCP.TDataStd import TDataStd_Name
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from OCP.TopLoc import TopLoc_Location
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID, TopAbs_FACE, TopAbs_REVERSED
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.TopoDS import TopoDS
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepCheck import BRepCheck_Analyzer
cache=D/'ara'
cache.mkdir(exist_ok=True)
def modules():
 with (D/'marvin_bot_max.step').open('rb') as f:
  assert hashlib.file_digest(f,'sha256').hexdigest()==json.loads((D/'kaynak.json').read_text())['step_sha256']
  with mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as d:
   reg=rb"#\d+ = SHAPE_DEFINITION_REPRESENTATION\([^;]+;\s*#\d+ = PRODUCT_DEFINITION_SHAPE\([^;]+;\s*#\d+ = PRODUCT_DEFINITION\([^;]+;\s*#\d+ = PRODUCT_DEFINITION_FORMATION\([^;]+;\s*#\d+ = PRODUCT\('([^']+)'[^;]*;\s*#\d+ = PRODUCT_CONTEXT\([^;]+;\s*#\d+ = PRODUCT_DEFINITION_CONTEXT\([^;]+;\s*#\d+ = SHAPE_REPRESENTATION\("
   found=[]
   for m in re.finditer(reg,d):
    start=m.start()
    if re.search(rb"NEXT_ASSEMBLY_USAGE_OCCURRENCE\([^;]+?,\s*#5\s*,\s*#\d+,\$\);",d[start:start+17000]):
     if m[1] not in [b'marvin_bot_max']:found.append((m[1].decode(),start))
   assert len(found)==28,found
   head=d[:found[0][1]]
   tail=d.find(b';',d.rfind(b'PRODUCT_RELATED_PRODUCT_CATEGORY'))+1
   boundaries=[x[1] for x in found[1:]]+[tail]
   for (name,start),end in sorted(zip(found,boundaries),key=lambda x:x[0][0]):
    assert re.fullmatch('[a-z0-9_]+',name)
    module=d[start:end]
    fstep=cache/(name+'.step')
    fstep.write_bytes(head+module+b'\nENDSEC;\nEND-ISO-10303-21;\n')
    expected=module.count(b'MANIFOLD_SOLID_BREP')+module.count(b'BREP_WITH_VOIDS')
    yield name,fstep,expected

def read(f):
 doc=TDocStd_Document(Str('BinXCAF'))
 reader=STEPCAFControl_Reader()
 reader.SetColorMode(False)
 reader.SetNameMode(True)
 assert reader.ReadFile(str(f))==IFSelect_RetDone
 assert reader.Transfer(doc)
 st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
 roots=Labels()
 st.GetFreeShapes(roots)
 assert roots.Length()==1,roots.Length()
 def walk(label,loc,names):
  if st.IsReference_s(label):
   ref=TDF_Label()
   assert st.GetReferredShape_s(label,ref)
   yield from walk(ref,loc.Multiplied(st.GetLocation_s(label)),names)
   return
  name=TDataStd_Name()
  text=name.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(),name) else '?'
  if st.IsAssembly_s(label):
   children=Labels()
   st.GetComponents_s(label,children)
   for ix in range(1,children.Length()+1):
    yield from walk(children.Value(ix),loc,names+[text])
  else:
   yield names+[text],st.GetShape_s(label).Moved(loc)
 yield from walk(roots.Value(1),TopLoc_Location(),[])

def each(shape,kind):
 it=TopExp_Explorer(shape,kind)
 while it.More():
  yield it.Current()
  it.Next()

def export(shape,f):
 w=STEPControl_Writer();assert w.Transfer(shape,STEPControl_AsIs)==IFSelect_RetDone
 assert w.Write(str(f))==IFSelect_RetDone

def measure(shape):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(shape,b,False,False)
 lohi=b.CornerMin().Coord()+b.CornerMax().Coord()
 p=GProp_GProps()
 BRepGProp.VolumeProperties_s(shape,p,True)
 return dict(solids=len(list(each(shape,TopAbs_SOLID))),bounds=[round(x,6) for x in lohi],volume_mm3=round(p.Mass(),6),faces=len(list(each(shape,TopAbs_FACE))))

def analyze(name,f,expected):
 target=cache/(name+'.json')
 if target.exists():
  return json.loads(target.read_text('utf8'))
 rows=[]
 for path,shape in read(f):
  item=measure(shape)
  item['name']=path[-1]
  item['module']=name
  item['path']=path
  rows.append(item)
  BRepMesh_IncrementalMesh(shape,.20,False,.34,True)
  stl=StlAPI_Writer();stl.ASCIIMode=False
  assert stl.Write(shape,str(cache/(item['name']+'.stl')))
  if name in ['head_link','left_foot_link','right_foot_link'] and 'magnet' not in item['name']:
   item['valid']=BRepCheck_Analyzer(shape).IsValid()
   export(shape,cache/(item['name']+'.stp'))
   print(item,flush=True)
 total=sum(x['solids'] for x in rows)
 print(name,expected,total,len(rows), flush=True)
 if total!=expected:print('Dikkat',name,expected,total,[(a['name'],a['solids']) for a in rows if a['solids']!=1],flush=True)
 target.write_text(json.dumps(rows,indent=2),'utf8')
 return rows

if __name__=='__main__':
 rows=[]
 for name,f,expected in modules():
  if len(sys.argv)>1 and name not in sys.argv[1:]:continue
  rows.extend(analyze(name,f,expected))
 if len(sys.argv)>1:sys.exit()
 bounds=np.array([x['bounds'] for x in rows])
 lo,hi=bounds[:,:3].min(axis=0),bounds[:,3:].max(axis=0)
 report=dict(n_components=len(rows),n_solids=sum(x['solids'] for x in rows),n_faces=sum(x['faces'] for x in rows),bounds_mm=[lo.tolist(),hi.tolist()],dimensions_mm=np.round(hi-lo,5).tolist(),sum_volume_mm3=sum(abs(x['volume_mm3']) for x in rows if x['solids']),modules=len(set(x['module'] for x in rows)))
 print(report)
 report['components']=rows
 (D/'olcumler.json').write_text(json.dumps(report,indent=2),'utf8')
