"""Analitik BRep, XCAF ürün ağacı ve üçgenleştirme. OpenCascade 8."""
from model import *
from OCP.gp import gp_Pnt,gp_Dir,gp_Vec,gp_Ax2,gp_Trsf
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox,BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakeCone,BRepPrimAPI_MakePrism
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE,TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.TopLoc import TopLoc_Location
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.XCAFDoc import XCAFDoc_DocumentTool as D,XCAFDoc_ColorGen
from OCP.TDocStd import TDocStd_Document
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString as S
from OCP.Quantity import Quantity_Color,Quantity_TOC_sRGB
from OCP.IFSelect import IFSelect_RetDone
from OCP.Message import Message
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
Message.DefaultMessenger_s().ChangePrinters().Clear()
def wire(pts):
    w=BRepBuilderAPI_MakePolygon()
    for p in pts:w.Add(gp_Pnt(*p))
    w.Close()
    return w.Wire()
def normal(pts):
    p=np.asarray(pts)
    return np.cross(p,np.roll(p,-1,axis=0)).sum(axis=0)
def shape(sh):
    k,a,b,h=sh
    if k=='box':return BRepPrimAPI_MakeBox(gp_Pnt(-a/2,-b/2,-h/2),a,b,h).Shape()
    if k=='poly':
        mk=BRepBuilderAPI_MakeFace(wire(a),True)
        for hole in h:mk.Add(wire(hole if normal(hole)@normal(a)<0 else hole[::-1]))
        return BRepPrimAPI_MakePrism(mk.Face(),gp_Vec(*b)).Shape()
    axis=gp_Ax2(gp_Pnt(0,0,-h/2),gp_Dir(0,0,1))
    if k=='cone' and a!=b:return BRepPrimAPI_MakeCone(axis,a,b,h).Shape()
    c=BRepPrimAPI_MakeCylinder(axis,a,h).Shape()
    if k=='cyl' and b>0:c=BRepAlgoAPI_Cut(c,BRepPrimAPI_MakeCylinder(axis,b,h).Shape()).Shape()
    return c
def loc(T):
    tr=gp_Trsf()
    tr.SetValues(*np.array(T)[:3,:4].ravel())
    return TopLoc_Location(tr)
def mesh(s):
    BRepMesh_IncrementalMesh(s,.65,False,.26,False)
    exp=TopExp_Explorer(s,TopAbs_FACE)
    out=[]
    while exp.More():
        face=TopoDS.Face(exp.Current())
        l=TopLoc_Location()
        tri=BRep_Tool.Triangulation_s(face,l)
        if tri:
            pts=np.array([tri.Node(i).Transformed(l.Transformation()).Coord() for i in range(1,tri.NbNodes()+1)])
            ids=np.array([tri.Triangle(i).Get() for i in range(1,tri.NbTriangles()+1)])-1
            if face.Orientation()==TopAbs_REVERSED:ids=ids[:,::-1]
            if len(ids):out.append(pts[ids])
        exp.Next()
    return np.vstack(out).astype('f')
def save_step(s,f):
    w=STEPControl_Writer();w.Transfer(s,STEPControl_AsIs)
    assert w.Write(str(f))==IFSelect_RetDone
def name(lab,txt):TDataStd_Name.Set_s(lab,S(txt,True))
def asm(parts,ss,file,title):
    doc=TDocStd_Document(S('MDTV-XCAF'))
    st=D.ShapeTool_s(doc.Main());ct=D.ColorTool_s(doc.Main()); tree=st.NewShape()
    name(tree,title)
    gs={};lib={}
    for n,p in enumerate(parts):
        g=p['group'];id=p['id'];mat=p['mat']
        if g not in gs:
            gs[g]=st.NewShape();name(gs[g],g);name(st.AddComponent(tree,gs[g],TopLoc_Location()),g)
        key=id,mat,p['name']
        if key not in lib:
            lab=st.NewShape();st.SetShape(lab,ss[id]);lib[key]=lab
            name(lab,id+' '+p['name'])
            ct.SetColor(lab,Quantity_Color(*[i/255 for i in bytes.fromhex(PALETTE[mat])],Quantity_TOC_sRGB),XCAFDoc_ColorGen)
        inst=st.AddComponent(gs[g],lib[key],loc(p['T']))
        name(inst,'%s-%04d '%(g,n+1)+p['name'])
    st.UpdateAssemblies()
    w=STEPCAFControl_Writer();w.SetNameMode(True);w.SetColorMode(True)
    assert w.Transfer(doc,STEPControl_AsIs)
    assert w.Write(str(file))==IFSelect_RetDone
def run(args):
    d=json.loads((CAD/'scene.json').read_text('utf-8'))
    parts=d['parts'];ss={};meshes={};vols={}
    for path in ['parts','groups','systems']:(CAD/path).mkdir(exist_ok=True)
    for id,sh in d['shapes'].items():
        s=shape(sh); ss[id]=s
        if not BRepCheck_Analyzer(s).IsValid():raise ValueError((id,sh[0],next(p['name'] for p in parts if p['id']==id)))
        props=GProp_GProps();BRepGProp.VolumeProperties_s(s,props)
        vols[id]=props.Mass()
        assert vols[id]>0,(id,sh[0])
        meshes[id]=mesh(s)
    np.savez(CAD/'mesh.npz',**meshes)
    (CAD/'volumes.json').write_text(json.dumps(vols))
    print('valid',len(ss),'tris',sum(len(meshes[p['id']]) for p in parts),flush=True)
    if 'test' in args:return
    if 'groups' in args or not args:
        for g in dict.fromkeys(p['group'] for p in parts):
            pp=[p for p in parts if p['group']==g]
            asm(pp,ss,CAD/'groups'/(g+'.step'),g)
            print('group',g,len(pp),flush=True)
    if 'full' in args or not args:
        # Üst kademe bağlıyken direği arka kilide döndür.
        from pose import rot
        j=d['joints']['MAST']
        fold=rot(j['axis'],-90,j['p'])
        packed=[dict(p,T=fold@p['T']) if p['group'] in {'MAST','PAN','TILT'} else p for p in parts]
        asm(packed,ss,CAD/'KIZILIZ.step','KIZILIZ 01')
        asm([p for p in parts if p['sys']!='sky'],ss,CAD/'KIZILIZ_Yuzey.step','KIZILIZ Surface')
        for sysname in dict.fromkeys(p['sys'] for p in parts):
            asm([p for p in parts if p['sys']==sysname],ss,CAD/'systems'/(sysname+'.step'),sysname)
        for id,s in ss.items():save_step(s,CAD/'parts'/(id+'.step'))
        print('STEP done',flush=True)
if __name__=='__main__':run(sys.argv[1:])


