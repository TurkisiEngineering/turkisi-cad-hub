"""Rebuild from the project root. Distributes no external CAD imports."""
from pathlib import Path
import sys,subprocess,json,shutil,tempfile
C=Path(__file__).resolve().parent
P=C.parent
def py(name,*args):subprocess.run([sys.executable,str(C/name),*args],cwd=P,check=True)
if __name__=='__main__':
 if '--vida' in sys.argv:py('vidab.py')
 if '--cad' in sys.argv or '--vida' in sys.argv:py('finish.py','--regen')
 if not shutil.which('solidcraft-cli'):sys.exit('SolidCraft CLI bulunamadı. PATH ayarını kontrol edin.')
 steps=json.loads((C/'Montaj_SC.json').read_text(encoding='utf8'))
 for s in steps:
  p=s['params']
  if 'path' in p:p['path']=str(P/p['path'].replace('D:/TPV30/',''))
 with tempfile.TemporaryDirectory(dir=C) as tmp:
  path=Path(tmp)/'jobs.json';path.write_text(json.dumps(steps,ensure_ascii=False),encoding='utf8')
  subprocess.run(['solidcraft-cli','run',str(path),'--save',str(C/'Yeni_MIHENK_30.sc'),'--quiet'],cwd=P,check=True)
 py('../08_Dogrulama/teslim.py')
