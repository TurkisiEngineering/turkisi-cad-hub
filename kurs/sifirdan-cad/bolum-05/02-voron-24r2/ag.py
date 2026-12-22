"""Görseller için AP214 katılarından doğrudan üçgen ağ üret."""
from olc import *
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopAbs import TopAbs_REVERSED
def mesh(shape):
 BRepMesh_IncrementalMesh(shape,.04,False,.18,False)
 pts=[];tri=[]
 for face in explore(shape,TopAbs_FACE):
  f=TopoDS.Face(face) if hasattr(TopoDS,'Face') else TopoDS.Face_s(face)
  loc=TopLoc_Location()
  t=BRep_Tool.Triangulation_s(f,loc)
  if t is None:continue
  tr=loc.Transformation();base=len(pts)-1
  for i in range(t.NbNodes()):
   v=t.Node(i+1).Transformed(tr);pts.append((round(v.X(),5),round(-v.Y(),5),round(-v.Z(),5)))
  for i in range(t.NbTriangles()):
   ids=t.Triangle(i+1).Get()
   if f.Orientation()==TopAbs_REVERSED:ids=ids[::-1]
   tri.append(tuple(j+base for j in ids))
 return pts,tri
def main():
 f=P/'01-Z-Drive-A.step'
 data=[]
 for i,(n,shape,path) in enumerate(walk(f),1):
  for j,body in enumerate(explore(shape,TopAbs_SOLID)):
   v,t=mesh(body)
   data.append(dict(id=i,part=j,vertices=v,triangles=t,name=n))
 print(len(data),sum(len(d['triangles']) for d in data))
 (P/'kaynak'/'mesh.tmp').write_text(json.dumps(data,separators=(',',':')),encoding='utf8')
if __name__=='__main__':main()
