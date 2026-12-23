"""Zamanlama diyagramı (PNG + SVG): python diyagram.py cikti_klasoru"""
import sys,os; import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; import tasarim as T
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import sarma as SR,dip_son as DS,besleme as BS,agiz_taret as AT,mandren_taret as MT,dip_hazirlama as DH          # modüllerde uygulanan yasalar
t1=lambda x:f"{x:.1f}".replace(".",",")
plt.rcParams.update({"font.family":["Segoe UI","DejaVu Sans"],"svg.fonttype":"none"})
MAVI,MUREKKEP,IKINCI,IZGARA,YUZEY="#2a78d6","#0b0b0b","#52514e","#e1e0d9","#fcfcfb"
S=[("Taretler","Üç taret endeksi",lambda t:T.tau(t),"1/7, 1/7, 1/5 tur"),
 ("Besleme","Besleme tutucu pimi","pim_besleme",f"{t1(BS.PIM_UST-BS.PIM_ALT)} mm"),("","Taslak ısıtıcıları","isitici",f"{t1(BS.IS_STROK)} mm"),
 ("Dip hazırlama","Zımba (eksantrik)",lambda t:(1+np.cos(np.radians(t-DH.FZ)))/2,f"{t1(2*DH.E)} mm"),("","Çekme kafası","dh_cekme","44,5 mm"),("","Dip bandı ilerlemesi","dh_web",f"{t1(DH.ADIM)} mm"),
 ("Sarma","Kağıt pabucu","sarma_pabuc",f"{t1(SR.KURS)} mm"),("","Kanat A","sarma_A",f"{t1(abs(SR.BK-SR.BA))}°"),("","Kanat B","sarma_B",f"{t1(abs(SR.BK-SR.BA))}°"),("","Sarma tutucu pimi","pim_sarma",f"{t1(SR.PIM_K)} mm"),("","Dikiş kıskacı (1 = açık)","segman",f"{t1(MT.H_K)} mm"),
 ("Dip","Ön ve ana dip ısıtma","di","40 mm"),("","İçe kıvırma","ik","32 mm"),("","Dip son işlem, kızak 1","ds1","21,3 mm"),("","Dip son işlem, merdane açma",lambda t:DS.EK(t)/T.Y["ds2_ek"].strok,f"{t1(T.Y['ds2_ek'].strok*DS.TAN_R)} mm radyal"),
 ("Ağız","Bardağın kalıba geçişi","devir_bardak","118,1 mm"),("","Tampon ve yağlama","yaglama","45 mm"),("","Ön kıvırma","ok","32 mm"),("","Son kıvırma","sk","32 mm"),("","Tahliye iticisi",lambda t:np.maximum(AT.YASA(t+360*4),AT.YASA(t+360*5)),f"{t1(T.ITICI_STROK)} mm"),("","Bardak tahliyesi","tahliye_bardak","üfleme")]
def ciz(d):
    th=np.linspace(-60,360,841); n=len(S); f,a=plt.subplots(n,1,figsize=(12,.46*n+1.7),sharex=True,facecolor=YUZEY); f.subplots_adjust(left=.27,right=.875,top=.905,bottom=.065,hspace=.28)
    for ax,(g,ad,y,s) in zip(a,S):
        birikim=y in ("dh_web","devir_bardak","tahliye_bardak") or ad.startswith("Üç")          # her çevrimde bir adım ilerleyen hareket
        if birikim:
            (x0,_),(x1,_)=T.Y[y].d if isinstance(y,str) else ((T.ENDEKS_BAS,0),(T.ENDEKS_BAS+T.ENDEKS_ACI,1)); v=T.ms((np.mod(th,360)-x0)/(x1-x0))[0]; v=np.array(v); v[-1]=1; v[np.where(np.diff(v)<-.5)[0]]=np.nan
        elif isinstance(y,str): q=T.Y[y]; v=np.asarray(q(th),float); v=(v-min(b for _,b in q.d))/q.strok
        else: v=np.asarray(y(np.mod(th,360)),float)
        ax.set_facecolor(YUZEY); ax.axvspan(200,360,color="#eceae4",lw=0,zorder=0); ax.axvspan(-160,0,color="#eceae4",lw=0,zorder=0)
        ax.axhline(0,color=IZGARA,lw=.8,zorder=1); ax.fill_between(th,0,v,color=MAVI,alpha=.12,lw=0,zorder=2); ax.plot(th,v,color=MAVI,lw=2,zorder=3,solid_capstyle="round"); ax.set_ylim(-.08,1.12); ax.set_xlim(-60,360); ax.set_yticks([])
        for q in ax.spines.values(): q.set_visible(False)
        ax.tick_params(axis="x",length=0,colors=IKINCI,labelsize=9)
        for x in range(0,361,40): ax.axvline(x,color=IZGARA,lw=.7,zorder=1)
        ax.text(-.012,.5,ad,transform=ax.transAxes,ha="right",va="center",fontsize=10,color=MUREKKEP); ax.text(1.01,.5,s,transform=ax.transAxes,ha="left",va="center",fontsize=9.5,color=IKINCI)
        if g: ax.text(-.36,.5,g,transform=ax.transAxes,ha="left",va="center",fontsize=10,fontweight="bold",color=MUREKKEP)
    a[-1].set_xticks(range(-40,361,40)); a[-1].set_xlabel("Ana mil açısı θ (°)   ·   gri: taret endeksi 200–360°, beyaz: durak 0–200°",color=IKINCI,fontsize=10)
    f.text(.02,.965,"PMC-1002 modeli, zamanlama diyagramı",fontsize=15,fontweight="bold",color=MUREKKEP); f.text(.02,.938,"Bir çevrim = bir bardak = 0,200 s (300 adet/dk). Fazlar tasarım varsayımı; stroklar kaynak çizimlerinden ölçeklenmiş ya da varsayım. Dikey ölçek her şeritte kendi strokuna göre 0–1.",fontsize=9.5,color=IKINCI)
    for u in ("png","svg"): f.savefig(os.path.join(d,"zamanlama."+u),dpi=130,facecolor=YUZEY)
if __name__=="__main__": ciz(sys.argv[1])
