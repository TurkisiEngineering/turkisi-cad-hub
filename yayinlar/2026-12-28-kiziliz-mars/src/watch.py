import json,re,time,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
jobs='Platformlar|Atmosferik giriş|Motor performansı|Askı ve ayrılma|Hassas iniş|Mars atmosferi|Diferansiyel|Zemin ve çekiş|Metal ağ teker|Petek hücreler|Teker hasarı|ExoMars|Ingenuity|Rotor tasarımı|Hava aracı bırakma|Robot kol|Numune yönetimi|Stereo algı|Lazer tarama|Otonom sürüş|Isı yönetimi|Enerji üretimi|Depolama|Haberleşme|Yapısal malzemeler|Toz ve sızdırmazlık|Radyasyon|Görev kayıpları|Bilim yükü|Planet koruma'.split('|')
def update():
    doc=[]
    for n,j in enumerate(jobs,1):
        f=root/'arastirma'/('%02d.md'%n)
        s=f.read_text('utf-8-sig') if f.exists() else ''
        doc.append([j,len(set(re.findall('https?://[^) ]+',s))),s.split('\n')[0].strip('# '),s!=''])
    news=(root/'kontrol/durum.txt').read_text('utf-8-sig').splitlines()
    images=[root/'gorsel/R2E.png'] if (root/'kontrol/bitir').exists() else sorted((root/'gorsel').glob('*.png'),key=lambda f:-f.stat().st_mtime)
    data=[doc,news,('gorsel/'+images[0].name) if images else '',time.strftime('%H:%M:%S')]
    (root/'pano.js').write_text('window.feed='+json.dumps(data),'utf-8')
if __name__=='__main__':
    for i in range(7200 if '--live' in sys.argv else 1):
        try:update()
        except OSError:pass
        if '--live' in sys.argv:
            if (root/'kontrol/bitir').exists():break
            time.sleep(5)
