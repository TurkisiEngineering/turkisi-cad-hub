from report import *
import re, os
def anchor(link,name):return '<a href="'+str(link).replace('\\','/')+'">'+name+'</a>'
def link(f):return anchor(f.relative_to(r),f.name)
def note(f):
    txt=f.read_text(encoding='utf-8-sig')
    title=html.escape(txt.splitlines()[0].strip('# '))
    htmlbody=markdown.markdown(txt,extensions=['tables','sane_lists'])
    def fix(m):
        url=m[1]
        if url.startswith(('http','mailto:','#')):return m[0]
        return 'href="'+os.path.relpath(f.parent/url,r).replace('\\','/')+'"'
    htmlbody=re.sub('href="([^"]+)"',fix,htmlbody)
    return '<details><summary>'+title+'</summary><div class="text">'+htmlbody+link(f)+'</div></details>'
def gallery():
    items=[('Açık ürün','Studio_open.png'),('Bükülmüş kollar','Studio_close.png'),('Tel güzergâhı','Kesit.png'),('Körükler','Koruk.png'),('Hareketli makara','IcYapi.png'),('Bırakma numunesi','C_Birakma.png')]
    return ''.join('<figure><a href="06_Studio/'+im+'"><img loading="lazy" src="06_Studio/'+im+'" alt="'+s+'"></a><figcaption>'+s+'</figcaption></figure>' for s,im in items)
def files():
    out=''
    for d in sorted(r.glob('0[1-9]_*')):
        names=[link(f) for f in sorted(d.iterdir()) if f.is_file() and not f.name.endswith(('.bak','.log')) and not f.name.startswith('rapor-')]
        out+='<details><summary>'+d.name.replace('_','   /   ')+'</summary><div class="files">'+' '.join(names)+'</div></details>'
    return out
cases=json.loads((r/'04_Analiz/poses.json').read_text())['cases']
for c in cases:
    init=c['frames'][0];c['bad']=min(init['gapR'],init['gapL'])<0
    c['frames']=[{k:f[k] for k in ('R','L','T','s','FR','FL','pullR','pullL')} for f in c['frames']]
doc="""<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SARMAL • Mühendislik dosyası</title>
<style>*{box-sizing:border-box}html{background:#f5f2ea;color:#10373a;font:17px/1.56 system-ui;scroll-behavior:smooth}body{margin:auto;width:min(1280px,93%)}h1,h2,h3,p{margin:0 0 16px}h1{font-size:clamp(56px,7vw,105px);letter-spacing:-.07em;line-height:1}h2{font-size:clamp(28px,3vw,47px);line-height:1.1;letter-spacing:-.038em}a{color:#07675f;text-decoration-thickness:1px;text-underline-offset:4px}img,video{width:100%;display:block}small,.sub{font-size:.8rem;text-transform:uppercase;letter-spacing:.12em;font-weight:700;color:#a04424}header,.spread,.pair,nav,.g,.files{display:grid;gap:24px;align-items:center}header{grid-template-columns:4fr 6fr;padding:44px 0}nav{display:flex;flex-wrap:wrap;font-size:.9em;padding:19px 0;border-bottom:1px solid #b7c4be}nav b{margin-right:auto}section{padding:42px 0;border-top:1px solid #b7c4be}header p{max-width:36ch}strong{color:#A44A2A}.cta{display:inline-block;padding:11px 16px;background:#0b4545;color:#fff;border-radius:3px;text-decoration:none;margin:4px 4px 4px 0}figure{margin:0}figcaption{font-size:.86rem;padding-top:.6em}label,select{display:block}select,input{width:100%;font:inherit;color:inherit;accent-color:#b64820}select{background:#fffaf0;border:1px solid #a9c3bb;border-radius:3px;padding:9px}svg{width:100%;background:#ede9dc}#read{font-variant-numeric:tabular-nums}#state{font-weight:700;color:#a04424}.spread{grid-template-columns:1.4fr 1fr;gap:42px}.pair{grid-template-columns:1fr 1fr;align-items:start}.g{grid-template-columns:repeat(3,1fr);margin-top:24px}.g img{aspect-ratio:1.48;object-fit:contain}.files{display:flex;flex-wrap:wrap;word-break:break-word;padding:20px 0}.files a{font-size:.9em}details{border-top:1px solid #c5ccc1;padding:13px 0}summary{font-size:1.06em;cursor:pointer;font-weight:600}.text{max-width:100ch;margin:28px 0;overflow:auto}.text h1{font-size:1.6rem;line-height:1.3}.text h2{font-size:1.25rem;letter-spacing:0}.text p{margin:12px 0}td,th{padding:8px;border-bottom:1px solid #c0ccc8;text-align:left;vertical-align:top}footer{padding:24px 0 60px}#notes code{white-space:normal;overflow-wrap:anywhere}@media(max-width:800px){header,.spread,.g,.pair{grid-template-columns:1fr}nav{gap:10px}header{padding-top:28px}}
</style><nav><b>S A R M A L &nbsp; / &nbsp; B2</b><a href="#test">Benzetim</a><a href="#film">Filmler</a><a href="#cad">CAD</a><a href="#notes">İncelemeler</a><a href="#research">Araştırma</a></nav>
<header><div><small>Tek motor • İki esnek kol</small><h1>SARMAL</h1><p>Bir kol temas ettiğinde diğeri yoluna devam eder. Aynı telin iki ucu, gövdenin biçimine göre farklı miktarlarda çekilir.</p>
<p><strong>Destekli manken tezgâhı için tasarım.</strong> İnsan kullanımına ve enerjili tam montaj deneyine hazır değil.</p>
<a class="cta" href="07_Rapor/SARMAL.pdf">12 sayfalık rapor</a> <a class="cta" href="02_CAD/SARMAL_B.sc">SolidCraft</a></div><img src="06_Studio/Studio_close.png" alt="Krem ve petrol renkli makinenin kapalı konumu"></header>
<section id="test"><span class="sub">01 &nbsp; / &nbsp; Hesaplanmış 545 konum</span><h2>İlk temas nerede oluyor?</h2><div class="spread"><svg id="plot" viewBox="-360 -75 720 600" aria-label="Manken ve iki kolun üstten görünümü"></svg><div>
<label for="case">Manken eni × derinliği ve yanal kaçıklık</label><select id="case"></select><p id="state"></p><label for="idx">Ortak tel gerilimi · <b id="tension"></b></label><input id="idx" type="range" min="0" value="0"><div id="read"></div><p>Kaydırıcı modelin yük adımlarını gösterir. Kolların toplam normal yükü bölgesel basıncı vermez. Geometrik sınıra ulaşınca çözüm durur.</p><a href="04_Analiz/Temas.csv">27 yerleşimin sonuçları</a> · <a href="04_Analiz/Temas.png">Temas haritası</a></div></div></section>
<section id="film"><span class="sub">02 &nbsp; / &nbsp; Hareket</span><h2>Sarılma ve montaj</h2><div class="pair"><figure><video controls muted playsinline preload="metadata" src="06_Studio/Sarilma.mp4" poster="06_Studio/Sarilma.jpg"></video><figcaption>Temas çözümü. Bırakma, denge konumlarının ters oynatımıdır.</figcaption></figure><figure><video controls muted playsinline preload="metadata" src="06_Studio/Montaj.mp4" poster="06_Studio/Patlatilmis.png"></video><figcaption>B1 montajı. Parçaların ayrılma yolları gösterim amaçlıdır.</figcaption></figure></div></section>
<section id="cad"><span class="sub">03 &nbsp; / &nbsp; Dosyalar</span><h2>Modeli inceleyin</h2>
<p><a href="02_CAD/SARMAL_B.sc">Ana montaj</a> · <a href="02_CAD/Manken.sc">Destekli manken</a> · <a href="03_STEP/SARMAL_B.step">STEP</a> · <a href="02_CAD/Koruk.sc">Körük</a> · <a href="05_Cizim/Detay.pdf">Üç detay paftası</a> · <a href="05_Cizim/Taban.pdf">Tabla paftası</a> · <a href="07_Rapor/BOM.csv">Maliyet</a></p>
<p>SolidCraft içinde “Sar - Tut - Birak” çalışmasında tambur ve kızak bağlıdır. Telin katı geometrisi açık konuma aittir. Esnek şekli üstteki benzetimde inceleyin. Manken ve kılıfın ekli olduğu dosyada destek düzlemi idealdir.</p>
<div class="g">GALLERY</div></section>
<section><span class="sub">04 &nbsp; / &nbsp; Güvenlik</span><h2>Kilitli tamburda bırakma</h2><p>Uç pimlerinin tutuculuğu, ön bloklardan mekanik kumanda ve gevşek telin kapalı tutulması ana montajda eksik. Ayrı C numunesinde köprü 19 mm kalktığında sürgüye 49 mm geometrik yol açılır. Tek uç iki kolun toplam strokunu boşaltamaz. İki uçta bağımsız kartuş ve sıkışma altında doğrulama gereklidir. Bu parça B’ye ve bütçeye dahil değildir.</p><a href="02_CAD/C_Birakma.sc">Kurulu numune</a> · <a href="02_CAD/C_Acik.sc">Bırakılmış numune</a> · <a href="07_Rapor/D16.md">Yük yolu</a></section>
<section id="notes"><span class="sub">05 &nbsp; / &nbsp; Tasarım ve denetim</span><h2>Mühendislik notları</h2>NOTES</section><section id="research"><span class="sub">06 &nbsp; / &nbsp; Araştırma</span><h2>30 araştırma notu</h2><p>Kaynak bağlantıları ve deney önerileri her başlıkta yer alıyor. Çalışma bir patent serbestisi görüşü değildir.</p>RESEARCH</section><section><h2>Dosya dizini</h2>FILES</section><footer>Yalnızca sayısal tasarım · İnsan üzerinde denenmedi.</footer>
<script>
const data=DATAHERE, $=s=>document.getElementById(s), sel=$('case'), slider=$('idx'), fmt=v=>v.toFixed(2).replace('.',',');
data.forEach((c,i)=>{sel.add(new Option(c.w+' × '+c.d+' mm  /  '+(c.dx>0?'+':'')+c.dx+' mm',i));if(c.w===330&&c.d===300&&c.dx===40)sel.value=i});
function show(){let c=data[sel.value],f=c.frames[+slider.value],b=c.d/2,el='<rect x="-339" y="-68" width="678" height="75" rx="19" fill="#10373a"/><rect x="-188" y="-12" width="376" height="47" rx="14" fill="#b9aa91"/><ellipse cx="'+c.dx+'" cy="'+(35+b)+'" rx="'+c.w/2+'" ry="'+b+'" stroke="#8f7868" stroke-width="2" fill="#d4c4ad"/>';
for(let side of ['L','R']){let color=side==='L'?'#127f78':'#ce603b',p=f[side].map(q=>q.join(',')).join(' ');el+='<polyline points="'+p+'" stroke="'+color+'" stroke-width="96" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="'+p+'" stroke="#ffedce" stroke-width="2" fill="none"/>';for(let [x,y] of f[side])el+='<circle cx="'+x+'" cy="'+y+'" r="4" fill="white"/>'}
$('plot').innerHTML=el;$('tension').textContent=fmt(f.T)+' N';$('state').textContent=c.bad?'Giriş çakışması • çevrim dışı':f.FL>0&&f.FR>0?'İki kol temas ediyor':f.FR>0?'Sağ kol temasta':f.FL>0?'Sol kol temasta':'Henüz temas yok';
$('read').innerHTML=c.bad?'<p>Açık konumda çakışma olduğu için çekiş gösterilmiyor.</p>':'<table><tr><th></th><th>Sol</th><th>Sağ</th></tr><tr><td>Tel yolu (mm)</td><td>'+fmt(f.pullL)+'</td><td>'+fmt(f.pullR)+'</td></tr><tr><td>Normal yük (N)</td><td>'+fmt(f.FL)+'</td><td>'+fmt(f.FR)+'</td></tr></table><p>Kızak <b>'+fmt(f.s)+' mm</b> · Tambur <b>'+fmt(f.s/15*180/Math.PI)+'°</b></p>'}
function change(){let c=data[sel.value];slider.max=c.bad?0:c.frames.length-1;slider.value=slider.max;slider.disabled=c.bad;show()}sel.onchange=change;slider.oninput=show;change()
</script></html>"""
notes=''.join(note(f) for d in ('04_Analiz','07_Rapor','09_Kontrol','06_Studio') for f in sorted((r/d).glob('*.md')))
research=''.join(note(f) for f in sorted((r/'01_Arastirma').glob('R??.md')))
doc=doc.replace('GALLERY',gallery()).replace('NOTES',notes).replace('RESEARCH',research).replace('FILES',files()).replace('DATAHERE',json.dumps(cases,separators=(',',':')))
(r/'SARMAL.html').write_text(doc,encoding='utf-8')
missing={s for s in re.findall('(?:href|src|poster)="([^"]+)"',doc) if not s.startswith(('http','#')) and not (r/s).exists()}
print('Broken local links',missing)
print('Notes',research.count('<details>'),notes.count('<details>'))
