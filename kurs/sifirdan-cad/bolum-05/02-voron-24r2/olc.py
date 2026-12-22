"""Alt montajların XCAF ürün ağacı, gerçek katıları ve global sınır ölçüleri."""
from pathlib import Path
import sys,json,time,csv,math
P=Path(__file__).resolve().parent
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from OCP.XCAFDoc import XCAFDoc_DocumentTool as X, XCAFDoc_ShapeTool as S
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDF import TDF_Label
try:from OCP.collections import Sequence_TDF_Label as TDF_LabelSequence
except ImportError:from OCP.TDF import TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.Bnd import Bnd_Box
from OCP.TopLoc import TopLoc_Location
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID,TopAbs_FACE
from OCP.TopoDS import TopoDS
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder
def name(label):
 a=TDataStd_Name()
 if label.FindAttribute(TDataStd_Name.GetID_s(),a):
  return a.Get().ToExtString()
 return '?'
def bbox(shape):
 box=Bnd_Box()
 BRepBndLib.AddOptimal_s(shape,box,False,False)
 return [round(v,5) for p in (box.CornerMin(),box.CornerMax()) for v in (p.X(),p.Y(),p.Z())]
def explore(shape,kind):
 e=TopExp_Explorer(shape,kind)
 while e.More():
  yield e.Current()
  e.Next()
def cyls(shape):
 rows={}
 for face in explore(shape,TopAbs_FACE):
  fs=BRepAdaptor_Surface(TopoDS.Face_s(face) if hasattr(TopoDS,'Face_s') else TopoDS.Face(face))
  if fs.GetType()!=GeomAbs_Cylinder:continue
  c=fs.Cylinder()
  axis=c.Axis()
  d=axis.Direction();v=(d.X(),d.Y(),d.Z())
  key=tuple(round(abs(z),6) for z in v)
  if max(key)<.99999:continue
  pt=axis.Location();p=[pt.X(),pt.Y(),pt.Z()];p[key.index(max(key))]=None
  q=tuple(None if v is None else round(v,4) for v in p)
  r=round(c.Radius(),5)
  a=round(abs(fs.LastUParameter()-fs.FirstUParameter()),4)
  t=round(abs(fs.LastVParameter()-fs.FirstVParameter()),4)
  rows[(q,r,t)]=rows.get((q,r,t),0)+a
 return sorted([[p,r,l,round(ang,4)] for (p,r,l),ang in rows.items() if ang>5.8],key=lambda v:-v[1])
def walk(path):
 rd=STEPCAFControl_Reader()
 doc=TDocStd_Document(TCollection_ExtendedString("MDTV-XCAF"))
 assert rd.ReadFile(str(path))==IFSelect_RetDone and rd.Transfer(doc)
 tool=X.ShapeTool_s(doc.Main())
 roots=TDF_LabelSequence();tool.GetFreeShapes(roots)
 assert roots.Length()==1
 def visit(label,loc,path):
  if S.IsReference_s(label):
   loc=loc.Multiplied(S.GetLocation_s(label))
   t=TDF_Label();S.GetReferredShape_s(label,t);label=t
  shape=S.GetShape_s(label)
  nm=name(label)
  if S.IsAssembly_s(label):
   kids=TDF_LabelSequence();S.GetComponents_s(label,kids)
   for i in range(kids.Length()):yield from visit(kids.Value(i+1),loc,path+[nm])
  else:
   yield nm,shape.Moved(loc),path
 yield from visit(roots.Value(1),TopLoc_Location(),[])
def run(src):
 rows=[]
 for index,(n,shape,path) in enumerate(walk(src),1):
  b=bbox(shape)
  sizes=[round(b[i+3]-b[i],5) for i in range(3)]
  centers=[round((b[i+3]+b[i])/2,5) for i in range(3)]
  count=sum(1 for s in explore(shape,TopAbs_SOLID))
  valid=BRepCheck_Analyzer(shape).IsValid()
  a=cyls(shape) if any(t in n for t in ('GT2','Shaft','NEMA','F695','Motor','Tension')) else []
  rows.append(dict(id=index,name=n,tree=path,solids=count,valid=valid,bbox=b,dimensions=sizes,center=centers,cylinders=a))
  if src.name.startswith('01'):print(index,n,count,valid,sizes,centers,flush=True)
 print(src.name,len(rows),sum(v['solids'] for v in rows),'invalid',[(x['id'],x['name']) for x in rows if not x['valid']],flush=True)
 (P/(src.stem+'.json')).write_text(json.dumps(rows,ensure_ascii=False,indent=1),encoding='utf8')
 with (P/(src.stem+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';')
  w.writerow(['No','Bileşen','Katı','Geçerli','X mm','Y mm','Z mm','Merkez X','Merkez Y','Merkez Z','Montaj'])
  for r in rows:w.writerow([r['id'],r['name'],r['solids'],r['valid'],*r['dimensions'],*r['center'],' / '.join(r['tree'])])
if __name__=='__main__':
 for src in sorted(P.glob('0*.step')): run(src)
