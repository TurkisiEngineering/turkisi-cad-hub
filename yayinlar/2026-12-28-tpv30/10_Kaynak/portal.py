from pathlib import Path
from html import escape
import markdown,re,json
P=Path(__file__).resolve().parents[1]
files=[P/f for f in ['Rapor.md','KAYNAKLAR.md']]+[f for pref in ('02','03','05','06','07','08','01') for f in sorted(P.glob(pref+'_*/*.md'))]
def conv(f):
 html=markdown.markdown(f.read_text(encoding='utf-8-sig'),extensions=['tables','fenced_code','sane_lists'])
 def fix(m):
  href=m[1]
  if href.startswith(('https:','http:','#')):return m[0]
  try:p=(f.parent/href).resolve().relative_to(P)
  except ValueError:return m[0]
  return 'href="'+(('#p'+str(files.index(P/p))) if (P/p) in files else p.as_posix())+'"'
 return re.sub('href="([^"]+)"',fix,html)
menu='';body=''
for i,f in enumerate(files):
 title=f.read_text(encoding='utf-8-sig').strip().splitlines()[0].strip('# ').replace('MİHENK 30 · ','')
 if f.name=='Rapor.md':title='Teknik rapor'
 menu+=f'<a href="#p{i}">{escape(title)}</a>'
 body+=f'<article id="p{i}">{conv(f)}</article>'
html='''<!doctype html><html lang=tr><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Türkişi Engineering · MİHENK 30</title><style>
*{box-sizing:border-box}body{margin:0;background:#edf2f2;color:#122d38;font:16px/1.58 "Segoe UI",sans-serif}nav{position:fixed;inset:0 auto 0 0;overflow:auto;padding:25px;width:294px;background:#102531;color:#e5f2f3}nav a{display:block;border-bottom:1px solid #344f58;color:#c7dadd;text-decoration:none;padding:9px 0;font-size:14px}nav a:hover,nav b{color:#52dbbf}main{margin-left:294px}section,article{background:white;margin:20px auto;max-width:1160px;padding:clamp(16px,4vw,60px);overflow:auto}article{display:none}h1,h2,h3{line-height:1.17}h1{font-size:clamp(32px,4vw,52px);letter-spacing:-1.2px;margin:.55em 0}h2{font-size:25px;margin:1.4em 0 .6em}b{letter-spacing:1.5px}img,video{width:100%;display:block}.left{float:right;width:55%;margin-left:3%}.k{background:#d7f4ec;color:#006a5b;padding:15px;margin:15px 0}a{color:#006c68}table{border-collapse:collapse;display:block;overflow:auto;width:100%;font-size:14px}th,td{text-align:left;vertical-align:top;padding:9px;border-bottom:1px solid #b2c6c8}th{background:#eaf1f2}small{color:#536c76}nav input{width:100%;margin:12px 0;border-radius:4px;border:0;padding:10px}.films{display:grid;grid-template-columns:1fr 1fr;clear:both;gap:12px;padding-top:20px}pre{overflow:auto;padding:16px;background:#102531;color:white}.btn{padding:10px 12px;margin:4px 5px 4px 0;color:white;background:#006c68;display:inline-block;text-decoration:none;border-radius:5px}
@media(max-width:840px){nav{position:relative;width:100%;max-height:220px}main{margin:0}.left{float:none;width:100%;margin:0}.films{display:block}}
@media print{nav{display:none}main{margin:0}section,article{padding:0;margin:0}h2{break-after:avoid}tr{break-inside:avoid}}</style>
<nav><b>TÜRKİŞİ ENGINEERING</b><a href="#top">MİHENK 30　/　C</a><input placeholder="Belge ara" oninput="for(const a of document.querySelectorAll('nav a'))a.hidden=false,a.style.display=a.innerText.toLocaleLowerCase('tr').includes(this.value.toLocaleLowerCase('tr'))?'block':'none'">'''+menu+'''</nav>
<main><section id="top"><img class=left src="09_Gorsel/10_Mihenk.png"><b>TPV 　/　 REV C</b><h1>MİHENK 30</h1><p>Tek vidalı profil ekstrüderi</p><h2>Ø30 mm　·　28D</h2><p>840 mm etkin boy, üç bağımsız kovan bölgesi, 60 L kurutma ve üç klapeli ortak fan.</p><div class=k>7 kg/sa prototip hedefidir. İmalat ve sıcak çalışma onayı bekliyor.</div><a class=btn href="#p0">Teknik rapor</a><a class=btn href="03_CAD/MIHENK_30_RevC.sc">SolidCraft</a><a class=btn href="04_STEP/MIHENK_30.step">STEP</a><p><a href="05_Resim/MIHENK_30_GA.pdf">Yerleşim</a>　<a href="05_Resim/MIHENK_30_Imalat_S01B_B01.pdf">Vida ve kovan</a>　<a href="05_Resim/MIHENK_30_D_Tahrik.pdf">Tahrik</a>　<a href="05_Resim/MIHENK_30_H01_H04.pdf">Kalıp</a>　<a href="05_Resim/Parca_Atlas.pdf">Ölçü atlası</a></p>
<div class=films><div><video controls preload=none poster="09_Gorsel/Patlatma.png" src="09_Gorsel/Patlatma.mp4"></video><h3>Patlatılmış montaj</h3></div><div><video controls preload=none poster="09_Gorsel/Kesit.png" src="09_Gorsel/Kesit.mp4"></video><h3>Vida ve şematik akış</h3></div></div>
<img loading=lazy src="09_Gorsel/11_Servis.png"><h2>Tek fan, üç kanal</h2><img loading=lazy src="09_Gorsel/12_TekFan.png"><p><a href="07_Kilavuz/Parca_listesi.csv">Parça listesi</a>　<a href="07_Kilavuz/Maliyet.csv">Maliyet</a>　<a href="06_Otomasyon/IO.csv">I/O</a>　<a href="08_Dogrulama/Kabul_Bos.csv">Kabul şablonu</a></p></section>'''+body+'''</main><script>function show(){let el=document.getElementById(location.hash.slice(1))||document.getElementById('top');for(let e of document.querySelectorAll('article,section'))e.style.display=e==el?'block':'none';window.scrollTo(0,0)}onhashchange=show;show()</script></html>'''
(P/'INDEX.html').write_text(html,encoding='utf8')
print(len(files),'reports')
