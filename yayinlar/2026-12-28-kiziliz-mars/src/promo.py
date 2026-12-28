"""python src/orbit.py Orbit.mp4
python src/promo.py Orbit.mp4 film
Yazı karakterleri için Windows yazı tipi dizini veya KIZILIZ_FONTS kullanılır.
"""
from pathlib import Path
import sys, os, subprocess, math
from functools import lru_cache
import av, imageio_ffmpeg as ff
from PIL import Image, ImageDraw, ImageFont

@lru_cache(None)
def font(name,n):
    return ImageFont.truetype(str(Path(os.getenv('KIZILIZ_FONTS','C:/Windows/Fonts'))/(name+'.ttf')),n)

def header(im,i):
    d=ImageDraw.Draw(im)
    white='#f3f7f8'
    orange='#ff9a51'
    d.line((56,64,114,64),orange,6)
    d.text((135,62),'TÜRKİŞİ ENGINEERING',font=font('consolab',25),fill=white,anchor='lm')
    d.text((51,92),'KIZILİZ',font=font('seguibl',83),fill=white,anchor='lt')
    d.text((56,193),'MARS   /   01',font=font('consolab',24),fill='#a2becd',anchor='lt')
    d.text((1382,82),'R2.1',font=font('consolab',30),fill=white,anchor='rm')
    x,y=1442,82
    d.ellipse((x-35,y-35,x+35,y+35),outline='#638193',width=3)
    d.arc((x-35,y-35,x+35,y+35),i*1.5-90,i*1.5+14,orange,6)
    d.ellipse((x-6,y-6,x+6,y+6),fill=white)
    return im

def make(src,dst):
    dst.mkdir(parents=True,exist_ok=True)
    f=dst/'KIZILIZ_3B.mp4'
    with av.open(str(src)) as inp, av.open(str(f),'w',options={'movflags':'+faststart'}) as out:
        s=out.add_stream('libx264',rate=30)
        s.width,s.height,s.pix_fmt=1536,1024,'yuv420p'
        s.options={'crf':'16','preset':'veryfast'}
        s.thread_count=4
        for i,frame in enumerate(inp.decode(video=0)):
            im=header(frame.to_image(),i)
            for pkt in s.encode(av.VideoFrame.from_image(im)):out.mux(pkt)
        for pkt in s.encode():out.mux(pkt)
        assert i==239
    cmd=[ff.get_ffmpeg_exe(),'-y','-loglevel','error','-i',str(f),'-filter_complex_threads','3',
         '-filter_complex','fps=15,scale=768:512:flags=lanczos,split[m][n];[m]palettegen=stats_mode=full:max_colors=208:reserve_transparent=0[p];[n][p]paletteuse=dither=none:diff_mode=rectangle',
         '-loop','0',str(dst/'KIZILIZ.gif')]
    subprocess.run(cmd,check=True)
    with Image.open(dst/'KIZILIZ.gif') as gif:
        assert gif.n_frames==120 and gif.info['loop']==0
        print(gif.n_frames,gif.size,(dst/'KIZILIZ.gif').stat().st_size)
if __name__=='__main__':make(Path(sys.argv[1]),Path(sys.argv[2]))
