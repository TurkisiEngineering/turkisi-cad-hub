from pathlib import Path
import re
from urllib.parse import urlparse
root=Path(__file__).resolve().parent
notes=sorted((root/'01_Arastirma').glob('R[0-9][0-9].md'))
links={}
for f in notes:
    s=f.read_text(encoding='utf-8-sig')
    urls=re.findall(r'https?://[^\s<>\]]+',s)
    print(f.stem,len(urls),s.splitlines()[0][:78])
    for u in urls:
        key=u.rstrip('.,);*_')
        if u.count('(')>0 and u.count('(')==u.count(')'):key=u
        links.setdefault(key,set()).add(f.stem)
with (root/'01_Arastirma/Kaynaklar.md').open('w',encoding='utf-8') as out:
    print('# Araştırma dizini\n\nBağlantıların kapsamı ve deney koşulları ilgili notlarda yer alır. Aynı yayının farklı bağlantıları ayrı satırlarda olabilir.\n',file=out)
    for f in notes:
        label=f.read_text(encoding='utf-8-sig').splitlines()[0].strip('# ')
        print(f'- [{label}]({f.name})',file=out)
    print('\n## Bağlantılar\n',file=out)
    for i,(url,refs) in enumerate(links.items(),1):
        print(f"{i}. [{urlparse(url).netloc}]({url}) — {', '.join(sorted(refs))}",file=out)
print('links',len(links))
