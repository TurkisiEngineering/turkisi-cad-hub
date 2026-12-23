"""Endeks kamı denetimi: STEP'teki kaburga yanaklarını (B-rep) sık parametre ağıyla örnekler, her θ'da kuramsal makara silindirine boşluğu verir.
python kam_temas.py kam.step T|M|A cikti.json   — boşluk>0: temas yok/girişim yok; iki yanağın boşluğu birlikte toplam oynamayı verir."""
import sys,os,json,math; import numpy as np; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
from build123d import import_step,GeomType; import endeks as E; from globoid import Globoid
def ornekle(step,k):
    s,g,Rd=E.SET[k]; G=Globoid(**g); c=E.c_kam(s); b=import_step(step).solids()[0]; P=[]; nf=0
    for f in b.faces():
        if f.geom_type in (GeomType.PLANE,GeomType.CYLINDER,GeomType.REVOLUTION,GeomType.CONE,GeomType.TORUS): continue
        nf+=1; q=[f.position_at(u,v) for u in np.linspace(0,1,241) for v in np.linspace(0,1,241)] if f.area>4000 else [f.position_at(u,v) for u in np.linspace(0,1,61) for v in np.linspace(0,1,61)]
        P.append(np.array([(p.X,p.Y,p.Z) for p in q]))
    P=(np.concatenate(P)-c.o)@c.R; r=np.hypot(P[:,1],P[:,2]); return P[(r<=Rd+.01)&(np.abs(P[:,0])<=G.W+.01)],G,nf
def boslukler(P,G,ths):
    """satır: θ, j, makara açısı, +u yanağı boşluğu, −u yanağı boşluğu"""
    R=[]
    for d in ths:
        gg=math.radians(d-G.faz); ta=G.yon*float(G.tau(gg)[0]); a=math.radians(d); co,si=math.cos(a),math.sin(a); Q=np.stack([P[:,0],co*P[:,1]-si*P[:,2],si*P[:,1]+co*P[:,2]],1); Q=Q[(Q[:,1]>0)&(np.abs(Q[:,2])<G.Ro+3)]
        for j in range(-G.Z,G.Z):
            f=(j+.5)*G.p+ta
            if abs(f)>math.radians(80): continue
            ax=np.array([math.sin(f),-math.cos(f),0]); w=Q-np.array([0,G.C,0]); t=w@ax; ic=np.abs(t-G.Rf)<G.B/2-.05
            if not ic.any(): continue
            u=w[ic]-t[ic,None]*ax; r=np.linalg.norm(u,axis=1)-G.Ro; y=u@np.array([math.cos(f),math.sin(f),0]); R.append((d,j,math.degrees(f),r[y>0].min() if (y>0).any() else np.nan,r[y<=0].min() if (y<=0).any() else np.nan))
    return np.array(R)
if __name__=="__main__":
    P,G,nf=ornekle(sys.argv[1],sys.argv[2]); R=boslukler(P,G,np.arange(0,360,4.0)); en=np.nanmin(R[:,3:]); art=[];eks=[]
    for th in np.unique(R[:,0]): q=R[R[:,0]==th]; art.append(np.nanmin(q[:,3])); eks.append(np.nanmin(q[:,4]))
    o=np.array(art)+np.array(eks); S=dict(kam=sys.argv[2],yuzey=nf,nokta=len(P),en_kucuk_bosluk=round(float(en),4),yanak_arti_en_kotu=round(float(max(art)),4),yanak_eksi_en_kotu=round(float(max(eks)),4),toplam_oynama_en_buyuk=round(float(o.max()),4),toplam_oynama_en_buyuk_teta=float(np.unique(R[:,0])[o.argmax()]),basinc_acisi=round(G.basinc(),1)); print(S); json.dump(S,open(sys.argv[3],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
