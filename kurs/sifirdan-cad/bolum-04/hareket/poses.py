from assembly import *
import numpy as np
def mat(a,p,t):
 s=sin(radians(a));c=cos(radians(a))
 r=np.array([[1.,0.,0.],[0.,c,s],[0.,-s,c]])
 m=np.eye(4);m[:3,:3]=r
 m[:3,3]=np.array(point(t))-r@np.array(point(p))
 return m
def matrices(x):
 B,C,q,beta,gamma,stroke=pose(x)
 m={k:np.eye(4) for k in parts}
 for k in ['P03','H1','H2-a','H2-b','H3-a','H3-b']:m[k]=mat(q,A,A)
 m['P04']=mat(beta,B0,B)
 m['P05']=mat(x,D,D)
 m['P06']=mat(gamma,C0,C)
 m['P07']=m['H4']=mat(gamma,T,T)
 return m
def curve(p,n=60,pauses=8):
 # rest at both ends, half-cosine arm sweep
 def ease(t):return (1-cos(pi*t))*.5
 return [0.]*pauses+[driver(p*ease(k/n)) for k in range(n)]+[driver(p)]*pauses+[driver(p*ease(1-k/n)) for k in range(n)]+[0.]
if __name__=='__main__':
 print('P05',driver(95),pose(driver(95)))
 for k in [0,30,60,95]:
  g=matrices(driver(k))
  print(k,max(np.linalg.norm((g[a]-g[b])@np.r_[point(p),1.]) for a,b,p in [('P02','P03',A),('P03','P04',B0),('P04','P05',C0),('P05','P06',C0),('P07','P01',T)]))
