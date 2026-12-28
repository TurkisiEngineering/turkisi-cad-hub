from pathlib import Path
import re, markdown, html, json
root=Path(__file__).resolve().parents[1]
def book(file,title,files,lead):
    toc=[]; content=[]; urls=set()
    for f in files:
        raw=f.read_text('utf-8-sig')
        refs=set(re.findall(r'https?://[^)\s\]]+',raw))
        urls.update(refs)
        heading=next((l.strip('# ') for l in raw.splitlines() if l.startswith('# ')),f.stem)
        idx='s'+str(len(toc))
        toc.append(f'<a href="#{idx}">{html.escape(heading)}</a>')
        body=markdown.markdown(raw,extensions=['tables','fenced_code','sane_lists'])
        content.append(f'<article id="{idx}">{body}</article>')
    data=f"""<!doctype html><html lang=tr><meta charset=utf-8><title>KIZILİZ | {title}</title><meta name=viewport content="width=device-width,initial-scale=1">
<style>body{{margin:0;color:#1d2c36;background:#eff0ec;font:17px/1.58 'Segoe UI',sans-serif}}h1,h2,h3{{line-height:1.22}}header{{padding:5vw 7vw;background:#14232c;color:#ff9060;font-weight:700;letter-spacing:.1em}}header h1{{color:white;letter-spacing:-.04em;font-size:clamp(40px,6vw,90px);margin:12px 0}}header p{{font-weight:400;letter-spacing:0;color:#a5d8d1;max-width:75ch}}main{{margin:3vw auto;width:min(90%,1000px)}}nav{{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:.5em 2em;margin-bottom:50px}}a{{color:#006968;overflow-wrap:anywhere;text-underline-offset:3px}}nav a{{text-decoration:none;border-bottom:1px solid #c6d1cf;padding:8px 0}}article{{padding:3vw 4vw;background:white;margin:2em 0;border-top:4px solid #e2693c;overflow:auto}}article h1{{font-size:30px}}h2{{font-size:21px;margin-top:1.7em}}td,th{{font-size:14px;border-bottom:1px solid #c3cece;padding:7px;text-align:left}}table{{border-collapse:collapse;width:100%}}img,video{{max-width:100%}}code,pre{{white-space:pre-wrap;overflow-wrap:anywhere}}@media print{{article{{break-before:page;overflow:visible;padding:0}}body{{font-size:10pt}}h2{{break-after:avoid}}table,img{{break-inside:avoid}}main{{width:100%}}}}</style>
<header>TÜRKİŞİ ENGINEERING　 /　 KIZILİZ　 /　 PDR 02<h1>{title}</h1><p>{lead}</p></header>
<main><nav>{''.join(toc)}</nav>{''.join(content)}</main></html>"""
    (root/'rapor'/file).write_text(data,encoding='utf-8')
    print(file,len(files),len(urls))
if __name__=='__main__':
    paths=sorted((root/'arastirma').glob('??.md'))
    assert len(paths)==30 and all(len(set(re.findall('https?://[^) ]+',p.read_text('utf-8'))))>=2 for p in paths)
    book('Arastirma.html','Araştırma dosyası',paths,'30 araştırmacının incelediği uçuş verileri, patentler ve deneyler. Her bölümdeki ön hesap, öneri ve örnek çalışma koşulları ilgili literatürü yorumlar. KIZILİZ’in seçilen boyutları ile son hesapları mühendislik raporunda yer alır.')
