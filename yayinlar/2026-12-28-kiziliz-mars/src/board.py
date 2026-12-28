"""Yalnız yerel dosyaları kullanan KIZILİZ görev panosu."""
from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1]
names=(R/'rapor/takim.md').read_text('utf8')
assign=re.findall(r'^\| (D\d\d) \| (.*?) \| \[.*?\]\((.*?)\)',names,re.M)
toc=re.findall(r'<a href="#(s\d+)">', (R/'rapor/Muhendislik.html').read_text('utf8'))
from manual import build
import inspect
items=re.search("topics='([^']+)'",inspect.getsource(build)).group(1).split()
index={v:'rapor/Muhendislik.html#'+toc[i] for i,v in enumerate(items)}
assert len(assign)==30
links=[]
for k,v,url in assign:
    loc=index.get(Path(url).stem,'rapor/'+url)
    assert (R/loc.split('#')[0]).is_file()
    links.append((k,v,loc))
assets=[('Mars yüzeyi ve keşif sistemi','gorsel/Mars.png'),('R2E · Motor ve servo yerleşimi','gorsel/R2E.png'),('Yedi alt sistem · Patlatma','gorsel/patlatma_08.png'),('Ø600 mm havasız teker','gorsel/petek.png'),('Bant davranışı ve noktasal yük','gorsel/bridge.png'),('Kamera ve lazer tarama başlığı','gorsel/kamera.png'),('5 eksen · Erişim ve takım','gorsel/arm.png'),('Hava aracı ve taşıma yatağı','cad/drawings/pafta-8.png'),('Öncü · Koşullu kısa tur','gorsel/sortie.png'),('İniş platformu · Sekiz motor','gorsel/kademe.png'),('Yatay ve düşey frenleme','gorsel/terminal.png'),('Görev filmi · Seçilmiş kareler','kontrol/cuts.jpg')]
assert all((R/url).exists() for _,url in assets)
(R/'ekip.js').write_text('window.handoff='+json.dumps([links,assets],ensure_ascii=False),'utf8')

