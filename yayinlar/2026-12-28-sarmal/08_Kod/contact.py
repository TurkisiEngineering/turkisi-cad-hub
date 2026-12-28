"""SARMAL | Quasi-static 2D tendon/contact model. All units mm, N, rad.
Run .venv/Scripts/python.exe 08_Kod/contact.py from SARMAL.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from pathlib import Path
import json, csv
from itertools import product
import numpy as np
from scipy.optimize import minimize

OUT=Path(__file__).resolve().parents[1]/'04_Analiz'
OUT.mkdir(exist_ok=True)
N=12; L=36.; r=22.; R=48.; xmax=58.; smax=54.; Tmax=8.
k=np.repeat([650.,530.,440.],4)
m=np.repeat([0.,30.,65.],4)
qmax=np.deg2rad(17.)
def fmt(x):return round(float(x),6)

class Arm:
    def __init__(self,w,d,dx,sub=6,kw=.008,ybase=35):
        self.a,self.b=w/2,d/2
        self.x0,self.y0=dx,ybase+self.b
        self.sub=sub
        self.h=L/sub
        self.H=np.clip((np.arange(N*sub)[:,None]+.5)/sub-np.arange(N)[None,:],0.,1.)
        self.kw=kw*self.h*np.r_[.5,np.ones(N*sub-1),.5]
    def eval(self,q,T,detail=False):
        # Midpoint integration of the tangent vector. Contact at all sampling points.
        alpha=self.H@q
        c,s=self.h*np.cos(alpha),self.h*np.sin(alpha)
        X=275.-np.r_[0,np.cumsum(s)]
        Y=10.+np.r_[0,np.cumsum(c)]
        x=X-self.x0; y=Y-self.y0
        a,b=self.a,self.b
        # Project onto closest ellipse quadrant. Dot product gives signed gap.
        x1,y1=np.abs(x),np.abs(y)
        phi=np.arctan2(a*y1,b*x1)
        e=b*b-a*a
        for _ in range(5):
            sn,cs=np.sin(phi),np.cos(phi)
            f=e*sn*cs+a*x1*sn-b*y1*cs
            fp=e*(cs*cs-sn*sn)+a*x1*cs+b*y1*sn
            phi=np.clip(phi-f/np.maximum(fp,1.e-8),0,np.pi/2)
        sn,cs=np.sin(phi),np.cos(phi)
        norm=np.hypot(cs/a,sn/b)
        nx,ny=cs/(a*norm),sn/(b*norm)
        gap=nx*(x1-a*cs)+ny*(y1-b*sn)-R
        nx*=np.sign(x); ny*=np.sign(y)
        p=np.maximum(-gap,0)
        F=self.kw*p
        energy=(k*q/2+m-r*T)@q+F@p/2
        fx=np.cumsum((F*nx)[:0:-1])[::-1]
        fy=np.cumsum((F*ny)[:0:-1])[::-1]
        grad=k*q+m-r*T+self.H.T@(c*fx+s*fy)
        if not detail: return energy,grad
        # Projected gradient in N mm, excluding reactions at the angle bounds.
        g=grad.copy()
        g[(q<1.e-8)&(g>0)]=0
        g[(q>qmax-1.e-8)&(g<0)]=0
        return dict(q=q.copy(),points=np.column_stack((X,Y))[::self.sub],
                    xmin=float(X.min()),pull=r*q.sum(),normal=F.sum(),
                    penetration=p.max(),arc=self.h*np.sum(p>0),
                    residual=np.max(np.abs(g)),energy=energy,
                    gap=gap.min(),px=X[p.argmax()],py=Y[p.argmax()],
                    total_vector=[F@nx,F@ny],potential=k@(q*q)/2+m@q)
    def solve(self,T,initial):
        free=np.clip((r*T-m)/k,0,qmax)
        test=self.eval(free,T,True)
        if test['gap']>=0:return test
        res=minimize(self.eval,initial,args=(T,),jac=True,method='L-BFGS-B',
                     bounds=[(0,qmax)]*N, options=dict(ftol=1.e-14,gtol=1.e-7,maxiter=350,maxls=50))
        sol=self.eval(res.x,T,True)
        if sol['residual']>.002:
            check=minimize(self.eval,res.x,args=(T,),jac=True,method='L-BFGS-B',
                     bounds=[(0,qmax)]*N, options=dict(ftol=1.e-15,gtol=1.e-8,maxiter=800,maxls=60))
            sol=self.eval(check.x,T,True)
        return sol

def run(w,d,dx,sub=6,kw=.008,ybase=35,arm_limit=float('inf')):
    ra=Arm(w,d,dx,sub,kw,ybase); la=Arm(w,d,-dx,sub,kw,ybase)
    Q=[np.zeros(N),np.zeros(N)]
    def pair(T):
        A=ra.solve(T,Q[0]);B=la.solve(T,Q[1]) if dx else A
        return A,B
    def limits(A,B):
        return np.array([A['xmin']-xmax,B['xmin']-xmax,smax-(A['pull']+B['pull'])/2,
            arm_limit-A['pull'],arm_limit-B['pull']])
    frames=[]; reason='gerilim'; lt=0.
    for t in np.arange(0,Tmax+.001,.25):
        A,B=pair(t)
        if min(limits(A,B))<0:
            lo,hi=lt,t
            for _ in range(18):
                mid=(lo+hi)/2; C,D=pair(mid)
                if min(limits(C,D))<0:hi=mid
                else:lo=mid
            t=lo; A,B=pair(t)
            reason=['x_R','x_L','strok','tel_R','tel_L'][np.argmin(limits(A,B))]
            if abs(A['xmin']-B['xmin'])<1e-4 and reason.startswith('x_'):reason='x_RL'
            if abs(A['pull']-B['pull'])<1e-4 and reason.startswith('tel_'):reason='tel_RL'
        frame=dict(T=fmt(t),s=fmt((A['pull']+B['pull'])/2))
        for label,z,mirror in [('R',A,1),('L',B,-1)]:
            frame[label]=(z['points']*[mirror,1]).round(6).tolist()
            frame['F'+label]=fmt(z['normal'])
            frame['q'+label]=np.rad2deg(z['q']).round(6).tolist()
            for name in ['pull','penetration','gap','xmin','residual','potential']:
                frame[name+label]=fmt(z[name])
        frames.append(frame); Q=A['q'],B['q'];lt=t
        if reason!='gerilim':break
    state=classify(frames)
    return dict(w=w,d=d,dx=dx,frames=frames,stop=reason,ybase=ybase,state=state)

def classify(frames):
    if min(frames[0]['gapR'],frames[0]['gapL'])<0:return 'giris_engelli'
    a,b=frames[-1]['FR'],frames[-1]['FL']
    return ('temassiz','tek_yan','iki_yan')[int(a>0)+int(b>0)]

def main():
    cases=[]; results=[]
    for w,d,dx in product([260,330,420],[190,240,300],[0,-40,40]):
        C=run(w,d,dx); cases.append(C)
        f=C['frames'][-1]
        row=dict(w=w,d=d,dx=dx,stop=C['stop'],state=C['state'])
        for key in ['T','s','pullR','pullL','FR','FL','gapR','gapL','xminR','xminL','potentialR','potentialL']:
            row[key]=f[key]
        row['max_residual']=max(v[k] for v in C['frames'] for k in ['residualR','residualL'])
        row['cover_gap_min']=min(v['xminR']+v['xminL']-2*R for v in C['frames'])
        row['min_start_gap']=min(C['frames'][0]['gapR'],C['frames'][0]['gapL'])
        results.append(row)
        print(w,d,dx,C['stop'],f['T'],f['s'],f['FR'],f['FL'],f['gapR'],f['gapL'],row['max_residual'],flush=True)
    (OUT/'poses.json').write_text(json.dumps(dict(units='N, mm, deg',cases=cases),separators=(',',':')),encoding='utf-8')
    with (OUT/'Temas.csv').open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.DictWriter(f,fieldnames=results[0].keys())
        writer.writeheader();writer.writerows(results)
    return cases,results

def sensitivity():
    alt=[]
    for w,d,dx in product([260,330,420],[190,240,300],[0,40]):
        if w==420 and dx: continue
        C=run(w,d,dx,ybase=90,arm_limit=34)
        f=C['frames'][-1]
        alt.append(dict(w=w,d=d,dx=dx,ybase=90,state=C['state'],stop=C['stop'],
                        T=f['T'],s=f['s'],FR=f['FR'],FL=f['FL'],gapR=f['gapR'],gapL=f['gapL'],
                        pullR=f['pullR'],pullL=f['pullL']))
        print(alt[-1],flush=True)
    with (OUT/'Mesafe.csv').open('w',newline='',encoding='utf-8-sig') as file:
        writer=csv.DictWriter(file,fieldnames=alt[0].keys());writer.writeheader();writer.writerows(alt)
    data=[]
    for sub,kw in [(3,.008),(6,.008),(12,.008),(6,.004),(6,.016)]:
        C=run(330,300,40,sub=sub,kw=kw); f=C['frames'][-1]
        data.append(dict(h_mm=36/sub,kw_N_mm2=kw,T=f['T'],s=f['s'],FR=f['FR'],FL=f['FL'],
                         depthR=f['penetrationR'],depthL=f['penetrationL']))
        print(data[-1],flush=True)
    with (OUT/'Duyarlilik.csv').open('w',newline='',encoding='utf-8-sig') as file:
        writer=csv.DictWriter(file,fieldnames=data[0].keys());writer.writeheader();writer.writerows(data)
if __name__=='__main__':
    cases,results=main()
    sensitivity()
