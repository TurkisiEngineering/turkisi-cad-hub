from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
def change(p,a,b):
    f=R/p; data=f.read_text('utf8')
    if b in data:return
    assert a in data,(p,a)
    f.write_text(data.replace(a,b),'utf8')
change('src/manual.py','flight pitch autonomy','flight pitch r2sortie autonomy')
change('src/manual.py','D01–D22','D01–D23')
change('rapor/takim.md','22 ek oturumda','23 ek oturumda')
change('rapor/takim.md','| [Bağlantı hesabı](edl_link.md) |','| [Bağlantı hesabı](edl_link.md) |\n| D23 | Kısa sorti ve atalet karşılaştırması | [R2 uçuş incelemesi](r2sortie.md) |')
change('rapor/program.md','**İşletme.**','''**Kısa deney alternatifi.** D23'teki 72 senaryonun 12’si sayısal ön elemeden geçti. Tam keşif turu hiçbirinde %25 dönüş payıyla enerjiye sığmadı. 18,5 g/m³ ve 2,242 kg hesap kütlesinde 8 s devirlenme içeren 42 saniyelik kısa tur yaklaşık 522 W tepe ve dönüş payı dahil 4,505 Wh istiyor. 5,14 Wh sınırı ve varsayılan servo kütlesi test edilmeden bu koşulda da kalkışa izin verilmez. Ana CAD'e eklenmeyen [R2 seçeneği](pitch.md) ile [uçuş taraması](r2sortie.md) birlikte okunmalıdır.

**İşletme.**''')
change('OKU.md','D17 ve D22 incelemelerindedir','D17, D22 ve D23 incelemelerindedir')
change('OKU.md','`pitch.py`, `autonomy.py`','`pitch.py`, `r2sortie.py`, `autonomy.py`')
change('KIZILIZ.html','117 katılı değişken hatve seçeneği ayrıca incelendi.','117 katılı değişken hatve seçeneği ayrıca incelendi. 72 tarama koşulunun 12’si kısa tur için ön elemeden geçti. Tam rota enerji sınırını aştı.')
change('KIZILIZ.html','0,6,10+5,17.8','0,6,15,17.8')
change('KIZILIZ.html','Yörüngeden kaya damarına','Mars yaklaşımından kaya damarına')
p=R/'kontrol/durum.txt';s=p.read_text('utf8').splitlines();s[0]='KIZILİZ · Ön tasarım dosyası hazır'
if not s[-1].startswith('Son denetim'):
    s+=['D23 · 72 koşulda yalnız kısa tur için deney aralığı bulundu. Ana uçuş izni kapalı.','Son denetim · 30 araştırma, 23 tasarım ve doğrulama oturumu. 483 ana STEP ve 9.152 video karesi denetlendi.']
p.write_text('\n'.join(s),'utf8')
(R/'kontrol/bitir').touch()
