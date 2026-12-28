"""Film, teknik bölümler, bölüm dizini ve çözme denetimi."""
from pathlib import Path
import subprocess, sys, json, imageio_ffmpeg, av
R=Path(__file__).resolve().parents[1]
F=R/'film';folder=F/'bolumler';folder.mkdir(exist_ok=True)
exe=imageio_ffmpeg.get_ffmpeg_exe()
def run(*args):
    subprocess.run([exe,'-y','-loglevel','error','-threads','3']+[str(x) for x in args],check=True,cwd=F)
names=['01_govde','02_rocker','03_petek','04_direk','05_kol','06_drone','07_sky','08_montaj']
def technical():
    for title,kind,dur in [('Mekanizmalar','hareket',8),('Patlatilmis','patlatma',5)]:
        for i,id in enumerate(names):
            run('-ss',str(i*dur),'-i',title+'.mp4','-t',dur,'-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','faststart',folder/(id+'_'+kind+'.mp4'))
            print('ok',id,kind,flush=True)
def mission():
    times=[0,6,15,17.8,21,28,34,40,46,51,62,73,84,98,104]
    titles='Mars yaklaşımı|Atmosferik giriş|Arka kabuk|Motorlu alçalma|Askıya geçiş|Temas|Uzaklaşma|Direk|Tarama|Kaya geçişi|Örnekleme|Kalkan ve bırakma|Öncü uçuş|Yeni izler'.split('|')
    txt=';FFMETADATA1\ntitle=KIZILİZ • Mars görev senaryosu\nartist=Türkişi Engineering\ncomment=Ön tasarım, hızlandırılmış 3B canlandırma, temsili ses.\n'
    for i,t in enumerate(titles):txt+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(times[i]*1000)}\nEND={round(times[i+1]*1000)}\ntitle={i+1:02d} {t}\n'
    (F/'bolumler.txt').write_text(txt,encoding='utf8')
    run('-i','KIZILIZ_uzay.mp4','-i','Efekt.wav','-i','bolumler.txt','-map','0:v','-map','1:a','-map_metadata','2','-map_chapters','2','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','faststart','KIZILIZ.mp4')
def check():
    rows=[]
    for p in sorted(F.rglob('*.mp4')):
        with av.open(str(p)) as c:
            v=c.streams.video[0]
            v.thread_count=3
            n=0
            for frame in c.decode(v):n+=1
            assert n==v.frames and n>0,(p,n)
            n0={'KIZILIZ':2496,'KIZILIZ_uzay':2496,'Mekanizmalar':1280,'Patlatilmis':800}.get(p.stem,160 if 'hareket' in p.stem else 100)
            assert n==n0,(p,n,n0)
            rows.append([p.name,str(v.codec_context.name),v.width,v.height,n,float(v.average_rate),int(c.duration)/1000000,len(c.streams.audio)])
    print(len(rows),'video',sum(r[4] for r in rows),'decoded')
    (R/'kontrol'/'video.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    if 'tech' in sys.argv:technical()
    if 'mission' in sys.argv:mission()
    if 'check' in sys.argv:check()
