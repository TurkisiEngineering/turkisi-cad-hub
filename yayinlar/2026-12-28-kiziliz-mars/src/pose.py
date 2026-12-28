"""Tek mafsal ağacı. CAD mm, görselleştirme m."""
from model import *
def tr(x=0,y=0,z=0):
    M=np.eye(4);M[:3,3]=[x,y,z];return M
def rot(a,d,p=(0,0,0)):
    M=np.eye(4);M[:3,:3]=Rotation.from_rotvec(np.radians(d)*unit(a)).as_matrix()
    M[:3,3]=np.array(p)-M[:3,:3]@p
    return M
def transform(points,M):return points@M[:3,:3].T+M[:3,3]
class K:
    def __init__(self):
        self.d=json.loads((CAD/'scene.json').read_text('utf-8'))
        self.j=self.d['joints'];self.groups=list(dict.fromkeys(p['group'] for p in self.d['parts']))
        self.systems={g:next(p['sys'] for p in self.d['parts'] if p['group']==g) for g in self.groups}
        self.v=np.load(CAD/'mesh.npz');self.mesh={k:self.v[k] for k in self.v.files}
    def pose(self,q={},base=None,extra=None):
        q=dict(q)
        for i in [1,2]:
            root='R'+str(i)
            q.setdefault(root+'T',q.get('ROT'+str(i),0))
            a=q.get(root+'A',q.get('R1A',0))
            for g in 'AB':q.setdefault(root+g,a)
            for g in ['S','P0','P1','P2']:q.setdefault(root+g,8*np.sin(np.deg2rad(a)))
        res={'BODY':np.eye(4) if base is None else base}
        def solve(g):
            if g in res:return res[g]
            j=self.j.get(g)
            if not j:
                res[g]=res['BODY'];return res[g]
            d=q.get(g,0);p=np.array(j['p'])/1000
            a=np.array(j['axis'])
            M=tr(*a*d*.001) if j['kind']=='slider' else rot(a,d,p)
            if extra and g in extra:res[g]=extra[g]
            else:res[g]=solve(j['parent'])@M
            return res[g]
        for g in self.groups:solve(g)
        return res
    def geometry(self):
        for p in self.d['parts']:
            yield p,transform(self.mesh[p['id']],np.array(p['T']))*.001
    def road(self,frame):
        q={i:frame[i] for i in ['L','R','B_L','B_R']}
        q['D_PIN']=-q['L']
        q.update(dict(zip(['WL0','WL1','WL2','WR0','WR1','WR2'],frame['spin'])))
        return q,tr(frame['x']*.001,0,frame['z']*.001)@rot([0,1,0],frame['pitch'])@rot([1,0,0],frame['roll'])
    def arm(self,f):return dict(zip(('A1','A2','A3','A4','A5'),np.array(f['q'])-[90,18,-162,54,0]))
def data(name):return json.loads((ROOT/'sim'/(name+'.json')).read_text('utf-8-sig'))

