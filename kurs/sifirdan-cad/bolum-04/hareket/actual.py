from poses import *
def cmats(sample):
 out={}
 for x in sample['positions']:
  b=list(parts)[int(x['occurrence'][:2])-1];v=x['pose']
  m=np.eye(4)
  m[:3,:]=np.array([v[k] for k in ['x','y','z','origin']]).T
  out[b]=m
 return out
def read(s):return json.loads(Path(s+'.json').read_text(encoding='utf8'))
def actual(ms):
 v=ms['P03']@np.r_[point(B0),1]
 a=degrees(atan2(v[1]-point(A)[1],v[2]-point(A)[2]))
 u=ms['P05']@np.r_[point(C0),1]
 p=degrees(atan2(point(D)[2]-u[2],u[1]-point(D)[1]))
 st=np.linalg.norm(u[:3]-point(T))-abs(T-C0)*25.4
 return a,p,st
def checks(s='motion.export'):
 rows=[]
 for i,sample in enumerate(read(s)['samples']):
  m=cmats(sample)
  a,p,stroke=actual(m)
  error=max(float(np.linalg.norm((m[u]-m[v])@np.r_[point(w),1])) for u,v,w in [('P02','P03',A),('P03','P04',B0),('P04','P05',C0),('P05','P06',C0),('P07','P01',T),('P02','P05',D)])
  nom=matrices(p)
  err=max(float(np.abs(m[k]-nom[k]).max()) for k in m)
  rows.append([i,a,p,stroke,error,err])
 r=np.array(rows)
 print(r.shape,r.min(0),r.max(0),r[-1]);print('q50',r[40])
 np.savetxt('hareket.csv',r,delimiter=',',header='frame,arm_deg,input_deg,stroke_mm,pin_err_mm,max_pose_delta',fmt='%.10g',comments='')
 assert r[:,4:].max()<.01 and abs(r[:,1].max()-95)<.05 and r.shape==(141,6)
if __name__=='__main__':checks()
