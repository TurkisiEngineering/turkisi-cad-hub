"""Teslim görselleri: standart görünüşler ve kesitler, SolidCraft snapshot ile (ortografik, ızgarasız).
Kullanım: python gorsel.py model.sc views_klasoru onek [ad ad ...]
Kesit, düzlemin artı tarafını kaldırır; bu yüzden x kesitine sağdan, y kesitine arkadan, z kesitine üstten bakılır."""
import sys,os,subprocess,time
from sc import CLI
G=dict(izo=["iso"],on=["front"],ust=["top"],sag=["right"],arka=["back"],**{"kesit-x0":["right","x=0"],"kesit-y0":["back","y=0"],"kesit-z267":["top","z=267"],"kesit-z-334":["top","z=-334"]})
def cek(m,png,g,w=2400,h=1650):
    a=[CLI,"snapshot",m,"--out",png,"--width",str(w),"--height",str(h),"--view",g[0],"--no-grid","--no-axes"]+(["--section",g[1]] if len(g)>1 else [])
    for i in range(8):
        r=subprocess.run(a,capture_output=True,text=True,encoding="utf-8",errors="replace")
        if r.returncode==0 and os.path.exists(png): return True
        print("yeniden",i,r.returncode,(r.stderr or r.stdout)[-200:],flush=True); time.sleep(30)
    return False
if __name__=="__main__":
    m,d,on=sys.argv[1:4]; os.makedirs(d,exist_ok=True)
    for ad in sys.argv[4:] or list(G): t=time.time(); print(ad,cek(m,os.path.join(d,f"{on}-{ad}.png"),G[ad]),f"{time.time()-t:.0f} s",flush=True)
