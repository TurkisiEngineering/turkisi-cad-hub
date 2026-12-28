"""KIZILİZ parametrik parça dizini. mm / derece. Ana kayıtlar scene.json."""
from pathlib import Path
from collections import defaultdict,Counter
from importlib import import_module
import csv, numpy as np, json, sys, math
from scipy.spatial.transform import Rotation
ROOT=Path(__file__).resolve().parents[1]
CAD=ROOT/'cad'
PALETTE=dict(white='e6e4d8',alu='9ba9af',steel='778090',ti='5e6065',gold='d59a3b',black='242b34',carbon='374552',copper='ed5923',cyan='4fdee4',glass='123445',red='c33224',blue='283964',niti='b2b6b1',wire='272022')
MATERIALS=dict(white='Al 6061-T6 / beyaz kaplama',alu='Al 6061-T6',steel='17-4 PH',ti='Ti-6Al-4V',gold='Alüminize poliimid MLI',black='Siyah anodize Al',carbon='CFRP',copper='Turuncu anodize Al',cyan='Kaplamalı silis',glass='Optik cam',red='İşaretli Al',blue='III-V güneş hücresi',niti='NiTi aday',wire='Poliimid izolasyon / Cu')
def unit(v):
    v=np.array(v,dtype=float)
    if np.linalg.norm(v)<1e-8:raise ValueError('Sıfır eksen')
    return v/np.linalg.norm(v)
def frame(z):
    z=unit(z)
    x=unit(np.cross([0,0,1] if abs(z[2])<.999999 else [0,1,0],z))
    return np.array([x,np.cross(z,x),z]).T
def vec(a):return np.array(a,dtype=float)
def serial(x):return json.loads(json.dumps(x,default=lambda q:q.tolist(),ensure_ascii=False))
class Model:
    def __init__(self):
        self.parts=[]; self.joints={}; self.shapes={};self.keys={};self.sys='core'
    def add(self,g,n,m,sh,c,R):
        assert m in PALETTE,(m,n)
        key=json.dumps(sh,default=lambda q:q.tolist(),ensure_ascii=False)
        id=self.keys.setdefault(key,'P%04d'%(1+len(self.keys)))
        self.shapes[id]=sh
        T=np.eye(4);T[:3,:3]=R;T[:3,3]=c
        self.parts.append(dict(id=id,group=g,name=n,mat=m,T=T,sys=self.sys))
    def box(self,group,name,mat,center,size,rot=(0,0,0)):
        assert min(size)>0,name
        self.add(group,name,mat,['box',*size],center,Rotation.from_euler('xyz',rot,degrees=True).as_matrix())
    def beam(self,group,name,mat,a,b,w,h):
        v=vec(b)-a
        self.add(group,name,mat,['box',w,h,round(np.linalg.norm(v),6)],(vec(a)+b)*.5,frame(v))
    def cyl(self,group,name,mat,a,b,r,ri=0):
        assert 0<=ri<r,(name,r,ri)
        v=vec(b)-a
        self.add(group,name,mat,['cyl',r,ri,round(np.linalg.norm(v),6)],(vec(a)+b)*.5,frame(v))
    def cone(self,group,name,mat,a,b,r1,r2):
        v=vec(b)-a
        self.add(group,name,mat,['cone',r1,r2,round(np.linalg.norm(v),6)],(vec(a)+b)*.5,frame(v))
    def poly(self,group,name,mat,points,vec,holes=[]):
        c=np.mean(points,axis=0)+np.array(vec)*.5
        self.add(group,name,mat,['poly',np.round(points-c,7),vec,[np.round(loop-c,7) for loop in holes]],c,np.eye(3))
    def joint(self,group,parent,pivot,axis,lo,hi,kind='revolute'):
        assert group not in self.joints,group
        self.joints[group]=dict(parent=parent,p=pivot,axis=unit(axis),limits=[lo,hi],kind=kind)
    def save(self):
        groups=set(p['group'] for p in self.parts)
        for g in groups-{'BODY'}-self.joints.keys(): print('Missing joint',g)
        self.parts=serial(self.parts)
        out=dict(palette=PALETTE,materials=MATERIALS,shapes=self.shapes,parts=self.parts,joints=self.joints)
        (CAD/'scene.json').write_text(json.dumps(serial(out),ensure_ascii=False,indent=None),'utf-8')
        with (CAD/'BOM.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f,delimiter=';')
            w.writerow(['Sıra','Sistem','Hareket grubu','Parça','Malzeme adayı','Geometri','X mm','Y mm','Z mm'])
            for i,p in enumerate(self.parts):w.writerow([i+1,p['sys'],p['group'],p['name'],MATERIALS[p['mat']],p['id'],*np.round(np.array(p['T'])[:3,3],3)])
        print('Katı, tip, grup, mafsal',len(self.parts),len(self.shapes),len(groups),len(self.joints),Counter(p['sys'] for p in self.parts))
def build(modules):
    m=Model()
    for mod in modules:
        m.sys=mod
        import_module(mod).build(m)
    m.save()
if __name__=='__main__':build(sys.argv[1:] or 'body mobility wheels arm mast drone sky'.split())

