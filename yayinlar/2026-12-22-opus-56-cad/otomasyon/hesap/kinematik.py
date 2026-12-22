"""Bütün makine: ana mil açısı teta -> her elemanın durumu. Tek kaynak: PAR sözlüğü ve OLAY zamanlaması."""
import sys; from mek import *
PAR=dict(workpiece_diameter=40,workpiece_height=20,bore=20,bush_id=14,station_count=6,table_pitch_diameter=200,main_shaft_rpm=30,
 geneva_center_distance=100,transfer_angle=90,lift_height=50,press_stroke=35,gripper_stroke=5,
 cam_y=100,cam_z=150,piv_y=180,piv_zu=205,piv_zl=95,follower_arm=60,follower_diameter=24,cam_base_radius=56,
 front_y=-230,toggle_L=55,toggle_end=3.0,z_part=380)
p=PAR; RT=p['table_pitch_diameter']/2; RR=160/np.sqrt(2)          # 160 mm = 2 R sin45
AX=RT+RR                                                            # robot ekseni x (y=0)
YC,ZC,YP,ZU,ZL,A=p['cam_y'],p['cam_z'],p['piv_y'],p['piv_zu'],p['piv_zl'],p['follower_arm']
RF=p['follower_diameter']/2; R0=p['cam_base_radius']+RF
ZW=p['z_part']; ZT=ZW+p['workpiece_height']
# --- genlikler (kol açısı derece) ------------------------------------------------------------------
Lk=YP                                                               # pivottan y=0'a
G_lift=2*np.degrees(np.arcsin(p['lift_height']/2/Lk)); ey=np.sqrt(Lk**2-(p['lift_height']/2)**2)
def sn(x):return np.sin(np.radians(x))
def cs(x):return np.cos(np.radians(x))
GR=8.0                                                               # kavrayıcı itme çubuğu strok (dikey)
G_grip=np.degrees(np.arcsin((-25+GR)/Lk)-np.arcsin(-25/Lk))
RP=24.0; RS=RP*np.pi/2; H_sw=140.0; G_sw=2*np.degrees(np.arcsin(RS/2/H_sw))
S_pl=32.0; G_pl=2*np.degrees(np.arcsin(S_pl/2/Lk))
L_ej=YP+RT*sn(60); S_ej=39.5; G_ej=2*np.degrees(np.arcsin(S_ej/2/L_ej))
S_bu=45.0; H_bu=434.0-ZU; G_bu=2*np.degrees(np.arcsin(S_bu/2/H_bu))
S_mg=65.0; H_mg=389.5-ZL; G_mg=2*np.degrees(np.arcsin(S_mg/2/H_mg)); H_fl=ZC-ZL
S_ep=62.0; H_ep=421.0-ZL; G_ep=2*np.degrees(np.arcsin(S_ep/2/H_ep))
# --- pres zinciri ----------------------------------------------------------------------------------
TL=p['toggle_L']; a1=p['toggle_end']; H1=2*TL*cs(a1); Hh=H1-p['press_stroke']; a0=np.degrees(np.arccos(Hh/2/TL))
Z_tip1=ZT; L_ram=125.0; Z_top=Z_tip1+L_ram+H1                         # üst mafsal
E_l=85.0; B=np.array([205.0,498.0]); Bh=60.0; Bv=90.0
def diz(al): return np.array([-TL*sn(al),Z_top-TL*cs(al)])
def cember(P,r,Q,s,isr):
    d=np.hypot(*(Q-P)); x=(d*d+r*r-s*s)/2/d; h=np.sqrt(np.maximum(r*r-x*x,0)); e=(Q-P)/d; return P+x*e+isr*h*np.array([-e[1],e[0]])
# çekme kolu uzunluğu: strok ortasında dik kol düşey
kn0,kn1=diz(a0),diz(a1)
from scipy.optimize import brentq,fsolve
# dik kol +-simetrik olsun: açılar 90+b0, 90-b1
def kol_uclari(Lp):
    # dik kol ucu: B merkezli Bv, diz merkezli Lp  (ucun diz'den +y tarafında, üstte)
    f=lambda k:cember(B,Bv,k,Lp,-1)
    return f(kn0),f(kn1)
def simetri(Lp): u0,u1=kol_uclari(Lp); return (u0[0]+u1[0])/2-B[0]
Lp=brentq(simetri,215,240)
u0,u1=kol_uclari(Lp); g0=np.degrees(np.arctan2(u0[1]-B[1],u0[0]-B[0])); g1_=np.degrees(np.arctan2(u1[1]-B[1],u1[0]-B[0]))
G_bell=g0-g1_                                                       # çan kolu dönüşü (saat yönü)
# yatay kol: ortada yatay (+y)
def yk(g): h=(g-(g0+g1_)/2); return B+Bh*np.array([cs(h),sn(h)])
h0,h1=yk(g0),yk(g1_)
# manivela arka kolu: ucu, orta konumda yatay; çubuk boyu Lr
Q=np.array([YP,ZU],float)
def kolr(e): return Q+E_l*np.array([cs(e),sn(e)])
def denk(x):
    e0,e1,Lr=x; return [np.hypot(*(kolr(e0)-h0))-Lr,np.hypot(*(kolr(e1)-h1))-Lr,e0+e1]
e0,e1,Lr=fsolve(denk,[8,-8,293]); G_pr=e0-e1
def pres(psi):
    """psi: manivelanın makara yönünde dönüşü (0..G_pr) -> koç ucu z, diz, çan kolu, açı"""
    P1=kolr(e0-psi); 
    # P1 merkez Lr, B merkez Bh
    k=cember(B,Bh,P1,Lr,1); hh=np.degrees(np.arctan2(k[1]-B[1],k[0]-B[0])); g=hh+(g0+g1_)/2
    U=B+Bv*np.array([cs(g),sn(g)])
    # diz: üst mafsal (0,Z_top) yarıçap TL, U yarıçap Lp
    T=np.array([0,Z_top]); kn=cember(T,TL,U,Lp,-1)
    if kn[0]>0.5: kn=cember(T,TL,U,Lp,1)
    al=np.degrees(np.arctan2(-kn[0],Z_top-kn[1])); zp=kn[1]-np.sqrt(TL**2-kn[0]**2)
    return dict(P1=P1,h=k,g=g,U=U,kn=kn,al=al,tip=zp-L_ram)
# --- zamanlama --------------------------------------------------------------------------------------
FAZ=0.137    # bütün olaylara eklenen ortak faz (joint.cam 1 derece örneklemesiyle parça ek yerlerinin çakışmasını önler)
_O=dict(
 kaldirma=[(2,52,G_lift,"345"),(98,52,-G_lift,"345"),(176,52,G_lift,"345"),(274,52,-G_lift,"345")],
 salinim=[(40,68,G_sw,"ms"),(214,68,-G_sw,"ms")],
 kavrayici=[(2,52,G_lift,"345"),(98,52,-G_lift,"345"),(151,24,G_grip,"sik"),(176,52,G_lift,"345"),(274,52,-G_lift,"345"),(327,29,-G_grip,"sik")],
 platen=[(195,60,G_pl,"345"),(275,60,-G_pl,"345")],
 pres=[(140,110,G_pr,"345"),(262,85,-G_pr,"345")],
 kaldirici=[(126,54,G_ej,"345"),(250,55,-G_ej,"345")],
 itici=[(182,60,G_ep,"sik"),(262,65,-G_ep,"sik")],
 magazin=[(90,60,-G_mg,"sik"),(170,60,G_mg,"sik")],
 burc=[(125,60,-G_bu,"sik"),(200,60,G_bu,"sik")])
OLAY={k:[(t+FAZ,b,g,y) for t,b,g,y in v] for k,v in _O.items()}
def durum(th):
    th=np.atleast_1d(np.asarray(th,float)); f=lambda k:yasa(OLAY[k],th)[0]; r={'th':th}
    r['tabla'],_,_=cenevre(th-FAZ); r['cenevre_mil']=-th
    l0=np.degrees(np.arcsin(-25/Lk)); l=f('kaldirma'); r['z_robot']=Lk*(sn(l0+l)-sn(l0))
    v=f('kavrayici'); r['kavr_itme']=Lk*(sn(l0+v)-sn(l0+l)); r['cene']=r['kavr_itme']*p['gripper_stroke']/GR
    s=f('salinim'); y0=-RS/2; r['kremayer']=H_sw*(sn(-G_sw/2+s)+sn(G_sw/2)); r['robot_aci']=-np.degrees(r['kremayer']/RP)
    q=f('platen'); r['platen']=-Lk*(sn(-G_pl/2+q)+sn(G_pl/2))
    e=f('kaldirici'); r['kaldirici']=L_ej*(sn(-G_ej/2+e)+sn(G_ej/2))
    b=f('burc'); r['burc_itici']=-H_bu*(sn(G_bu/2)-sn(G_bu/2+b))
    m=f('magazin'); r['magazin_itici']=H_mg*(sn(G_mg/2)-sn(G_mg/2+m))
    t=f('itici'); r['tahliye_itici']=-H_ep*(sn(-G_ep/2+t)+sn(G_ep/2))
    pr=f('pres'); r['pres_kol']=pr; r['koc_ucu']=np.array([pres(x)['tip'] for x in pr]); r['alfa']=np.array([pres(x)['al'] for x in pr])
    return r
if __name__=="__main__":
    sys.stdout.reconfigure(encoding='utf-8')
    print("AX",AX,"RR",RR); print("G: lift %.3f grip %.3f sw %.3f pl %.3f ej %.3f bu %.3f mg %.3f ep %.3f pr %.3f"%(G_lift,G_grip,G_sw,G_pl,G_ej,G_bu,G_mg,G_ep,G_pr))
    print("pres: H1 %.3f Z_top %.3f a0 %.3f Lp %.3f bell %.3f g0 %.3f g1 %.3f e0 %.3f e1 %.3f Lr %.3f"%(H1,Z_top,a0,Lp,G_bell,g0,g1_,e0,e1,Lr)); print('diz',kn0,kn1,'u',u0,u1,'h',h0,h1)
    d=durum([0,30,60,98,120,151,175,200,250,262,300,341,359.9])
    for k,v in d.items(): print(f"{k:14s}",np.round(v,3))
