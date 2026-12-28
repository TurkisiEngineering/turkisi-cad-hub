"""C test coupon, separate from SARMAL B. Run with Python and SolidCraft CLI on PATH."""
from pathlib import Path
import json,subprocess
R=Path(__file__).resolve().parents[1]
def build(released=False):
    commands=[]
    def run(c,**d):commands.append(dict(command=c,params=d))
    def feature(c,name,cut,params):
        run(c,name=name,**params,**(dict(targets=[cut],operation='cut') if cut else dict(body_name=name,operation='new')))
    def box(n,x,y,z,w,d,h,cut=None):
        feature('solid.box',n,cut,dict(corner=[x,y,z],length=w,width=d,height=h))
    def rod(n,x,y,z,r,h,axis='Z',cut=None):
        feature('solid.cylinder',n,cut,dict(base=[x,y,z],axis=axis,radius=r,height=h))
    def paint(names,c,alpha=1):
        run('appearance.assign',bodies=names.split(),color=c,opacity=alpha)
    s,p=(49,19) if released else (0,0)
    box('Kovan',0,-14,-12,80,28,24)
    box('Kanal',-1,-8,-6,82,16,12,'Kovan')
    box('Arka',-5,-14,-12,5,28,24)
    box('On',80,-14,-12,5,28,24)
    rod('Cikis',79,0,0,1.6,7,'X','On')
    box('Tampon',77,-7.9,-5.9,3,15.8,11.8)
    rod('TamponDelik',76,0,0,1.8,5,'X','Tampon')
    box('Surgulu',4+s,-7.75,-5.75,24,15.5,11.5)
    rod('KapsulYatak',3+s,0,0,2.55,11,'X','Surgulu')
    rod('TelGecis',13+s,0,0,.8,16,'X','Surgulu')
    rod('Kapsul',6+s,0,0,2.375,8,'X')
    rod('Krimp',5+s,0,0,.5,10,'X','Kapsul')
    rod('Tel',6+s,0,0,.5,108,'X')
    box('Kopru',14,-14,12+p,10,28,4)
    rod('Sap',19,0,16+p,2.5,8)
    box('Kulp',12,-7,24+p,14,14,4)
    for j,f in enumerate((-1,1)):
        k=str(j)
        rod('PimKilavuz'+k,19,4.4*f,-13,1.7,26,'Z','Kovan')
        rod('PimYatak'+k,19+s,4.4*f,-7,1.65,14,'Z','Surgulu')
        rod('Kilit'+k,19,4.4*f,-10+p,1.5,22)
        rod('SaplamaDelik'+k,19,11*f,4,1.5,10,'Z','Kovan')
        rod('OmuzGecis'+k,19,11*f,11+p,2.15,6,'Z','Kopru')
        rod('Saplama'+k,19,11*f,4,1.48,8)
        rod('Omuz'+k,19,11*f,12,1.95,23)
        rod('Stoper'+k,19,11*f,35,3.5,3)
    for j,(y,z) in enumerate(((10,9),(-10,9),(10,-9),(-10,-9))):
        for f,a,b,n in [(0,-5,-8,'Arka'),(1,80,85,'On')]:
            k=str(j)+str(f)
            rod('KapakDelik'+k,a-1,y,z,1.7,7,'X',n)
            rod('VidaDelik'+k,71 if f else -1,y,z,1.5,10,'X','Kovan')
            rod('Vida'+k,72 if f else -5,y,z,1.48,13,'X')
            rod('Bas'+k,b,y,z,2.75,3,'X')
    paint('Kovan','#699A92',.36)
    paint('Arka On','#17494B')
    paint('Kulp Kopru Sap Kilit0 Kilit1','#DB583B')
    paint('Kapsul Tel','#E99F31')
    paint('Tampon','#1D3033')
    paint('Surgulu','#CB9858',.69)
    run('inspect.measure')
    name='C_Acik' if released else 'C_Birakma'
    spec=R/'08_Kod'/(name+'.json')
    spec.write_text(json.dumps(commands,indent=1))
    cad=R/'02_CAD'/(name+'.sc')
    subprocess.run(['solidcraft-cli','run',str(spec),'--save',str(cad),'--out',str(R/'03_STEP'/(name+'.step')),'--json-out',str(R/'09_Kontrol'/(name+'.json')),'--validation','off','--results'],check=True)
    print(name,json.loads((R/'09_Kontrol'/(name+'.json')).read_text())[-1]['total'],flush=True)
    return cad
if __name__=='__main__':
    first=build()
    build(True)
    subprocess.run(['solidcraft-cli','snapshot',str(first),'--out',str(R/'06_Studio/C_Birakma.png'),'--width','1100','--height','700','--view','iso','--no-grid','--no-axes'],check=True)
