"""D21 • Periyodik kuşak ve ayrık enine kirişler. Newton, mm, MPa."""
from pathlib import Path
import os,csv
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
root=Path(__file__).resolve().parents[1]
E=114000.;nu=.33;t=2.;L=180.;R=286.;C=2*np.pi*R;p=C/20
D=E*t**3/(12*(1-nu**2));P=619.
def section(i,b):
    z,w=np.polynomial.legendre.leggauss(4)
    h=[13,13,7][i]
    u=(z+1)*h/2
    if i==0:
        width=2*((1-u/h)*287*np.sin(.014)+(u/h)*300*np.sin(.009))
        weights=w*width*h/2
    else:
        thick=1.2
        u=np.r_[u,(z+1)*(h-thick)/2]
        weights=np.r_[w*8*h/2,-w*(8-2*thick)*(h-thick)/2]
    area=weights.sum()
    cen=(np.sum(weights*(u+t/2)))/(b*t+area)
    I=np.sum(weights*(u+t/2-cen)**2)+b*t*cen**2
    return area,I,h+t/2-cen
def model(code,b=20,nm=25,km=240,contact=5):
    # skin simply supported at y=0,L. axial displacement by sine expansion
    x=np.linspace(0,p,101)
    rx=np.arange(40)*p/2
    secs=[section(i,b) for i in range(3)]
    ids=np.tile([0,0] if code==0 else [1,2],20)
    I=np.array([secs[i][1] for i in ids]);c=np.array([secs[i][2] for i in ids])
    if code==0:I[1::2]=0
    if code==2:I*=0
    k=np.arange(km+1)*2*np.pi/C
    F=lambda xx:np.concatenate((np.cos(np.outer(xx,k)),np.sin(np.outer(xx,k))),axis=1)
    T=F(rx);V=F(x)
    load=V.T*np.tile(np.sinc(k*contact/(2*np.pi)),2)[:,None]*(2*P/L)
    disp=np.zeros(len(x));curv=np.zeros((len(rx),len(x)));sxx=np.zeros_like(x);syy=np.zeros_like(x)
    for n in range(1,nm+1,2):
        l=n*np.pi/L
        g=np.tile((1+(k>0))/(C*D*(k**2+l**2)**2),2)
        # W=(Dplate+T' K T)^(-1) f, via 40 discrete rib reactions.
        GT=T*g
        lhs=np.eye(len(rx))+(GT@T.T)*(E*l**4*I)[None,:]
        wt=np.linalg.solve(lhs,GT@load)
        sol=g[:,None]*(load-T.T@((E*l**4*I)[:,None]*wt))
        f=np.sinc(l*22/(2*np.pi))
        curv+=wt*(l**2*f)
        d=np.einsum('ij,ji->i',V,sol)*f
        ddx=np.einsum('ij,ji->i',V,sol*np.tile(k*k,2)[:,None])*f
        disp+=d;sxx+=ddx;syy+=d*l**2
    skin=E*t/2/(1-nu**2)*(syy+nu*sxx)
    stress=E*np.max(abs(curv*(c*(I>0))[:,None]),axis=0)
    return disp,skin,stress
def fmt(a,d=2):return f"{a:.{d}f}".replace(".",",")
codes=['Dolu pabuç','Çift şapka','Kirişsiz kuşak']
if __name__=='__main__':
    z=[section(i,20) for i in range(3)]
    mass=np.array([v[0] for v in z])*20*228*4.43e-6
    delta=mass[1]+mass[2]-mass[0]
    f=open(root/'sim/bridge.csv','w',newline='',encoding='utf-8-sig')
    w=csv.writer(f,delimiter=';');w.writerow(['tip','etkin_flans_mm','yuk_N','yay_mm','sehim_mm','kusak_eksenel_MPa','nervur_eksenel_MPa'])
    res={}
    for i in range(3):
        for b in ([10,20,35] if i!=2 else [20]):
            r=model(i,b);res[i,b]=r
            for F in [281,507,619,1340]:
                for j,x in enumerate(np.linspace(0,p,101)):
                    w.writerow([codes[i],b,F,round(x,5),*[round(v[j]*F/P,6) for v in r]])
    f.close()
    a,B,base=[res[i,20] for i in range(3)]
    fine=[model(i,nm=45,km=420)[0] for i in [0,1]]
    err=max(np.max(abs(fine[i]-res[i,20][0]))/max(fine[i]) for i in [0,1])*100
    buck=[]
    for b in [p-2*287*np.sin(.014),p/2-8]:
        m=np.arange(1,21);coef=(m*b/L+L/(m*b))**2
        buck.append(np.min(coef)*np.pi**2*D/b**2/t)
    print('pitch',p,'areas,I,c',z,'mass',mass,delta,'buck',buck,'error',err)
    for i in range(3):
        for b in [10,20,35]:
            if (i,b) in res:
                print(i,b,np.round(np.array(res[i,b])[:,[0,25,50]],3),np.round(np.max(res[i,b],axis=1),3))
    fig,ax=plt.subplots(1,2,figsize=(13,5.5),dpi=145,gridspec_kw={'width_ratios':[1.32,1]})
    fig.patch.set_facecolor('#101b25');plt.subplots_adjust(top=.73,bottom=.21,left=.073,right=.955,wspace=.23)
    for a0 in ax:
        a0.set_facecolor('#101b25');a0.spines[:].set_visible(False);a0.tick_params(colors='#d2dae0',length=0,pad=7)
    fig.text(.06,.887,'KIZILİZ   /   D21      •      TEKER KUŞAĞI',color='#ff935c',weight='bold',fontsize=12)
    fig.text(.06,.798,'Kaya iki pabucun arasına geldiğinde',color='white',weight='bold',fontsize=22)
    col=['#ff925b','#66ded0','#a5b6c5'];x=np.linspace(0,p,101)
    for i,arr in enumerate([a,B,base]):
        ax[0].plot(x,arr[0],color=col[i],lw=2.3,label=codes[i],ls='--' if i==2 else '-')
    ax[0].set_xlim(0,p);ax[0].set_ylim(0,max(base[0])*1.32)
    ax[0].set_xticks([0,p/4,p/2,3*p/4,p],['0','22,5','44,9','67,4','89,8'])
    ax[0].set_xlabel('Yükün çevresel konumu, mm',color='white',labelpad=8)
    ax[0].set_ylabel('Yük merkezinde sehim, mm',color='white',labelpad=8);ax[0].grid(alpha=.14)
    ax[0].legend(fontsize=9,frameon=False,labelcolor='white',loc='upper center',ncol=3)
    a0=ax[1];a0.set_xlim(-9,99);a0.set_ylim(-15,64);a0.set_aspect('equal');a0.axis('off')
    for i,y in [(0,33),(1,-6)]:
        a0.add_patch(Rectangle((-7,y),104,2,color='#82909d'))
        for xx in [0,p] if i==0 else [0,p/2,p]:
            h=7 if xx==p/2 else 13
            if i==0:a0.fill([xx-4,xx+4,xx+2.7,xx-2.7],[y+2,y+2,y+15,y+15],color=col[i])
            else:
                a0.add_patch(Rectangle((xx-4,y+2),8,h,facecolor=col[i]))
                a0.add_patch(Rectangle((xx-2.8,y+2),5.6,h-1.2,facecolor='#101b25'))
        a0.text(-5,y+21,codes[i]+'   /   '+fmt(mass[0] if i==0 else mass[1]+mass[2])+' kg',color=col[i],fontsize=12,weight='bold')
    fig.text(.065,.045,'619 N   •   5 × 22 mm iz   •   180 mm açıklık   •   Gösterilen kütleler yalnızca 20 adımlık pabuç takımına aittir.',color='#bacbd7',fontsize=11)
    fig.savefig(root/'gorsel/bridge.png')

