"""Temsilî, müziksiz ses tasarımı. Kayıt veya Mars akustik simülasyonu içermez."""
from pathlib import Path
from scipy.signal import butter,sosfilt
import numpy as np, wave
root=Path(__file__).resolve().parents[1]
sr=48000
rng=np.random.default_rng(651)
out=np.zeros((104*sr,2),np.float32)
def sound(a,b,g,lo,hi,fade=.16,pan=0,rot=0,fluct=0,decay=0):
    start=round(a*sr);end=min(len(out),round(b*sr))
    t=np.arange(end-start)/sr;n=len(t);dur=n/sr
    vol=np.clip(np.minimum(t,dur-t)/fade,0,1)*np.exp(-decay*t)
    def env(rate):
        j=max(4,int(dur*rate)+1)
        return np.interp(t,np.linspace(0,dur,j),rng.random(j))
    if rot:
        # Kanat geçişi ya da dişli sesi için kayar tekrarlama frekansı
        rate=np.interp(t,np.linspace(0,dur,len(rot)),rot)
        phase=np.cumsum(rate)/sr
        vol*=.26+.90*np.power(np.cos(np.pi*phase),6)
    if fluct:vol*=.5+.65*env(fluct)
    w=butter(3,[lo,hi],btype='bandpass',fs=sr,output='sos')
    def air():
        q=sosfilt(w,rng.normal(0.,1.,n))
        return q/(q.std()+1e-10)
    q=air()
    balance=np.linspace(*pan,n) if isinstance(pan,tuple) else pan
    for i in range(2):
        out[start:end,i]+=(q*.8+.25*air())*vol*g*(1+balance*(2*i-1))**.5
def pulse(a,g=.15):
    sound(a,a+.58,g,52,229,.005,decay=10)
    sound(a+.018,a+.23,g*.42,1550,5400,.001,decay=29)
    sound(a+.018,a+.52,g*.35,470,690,.002,decay=14)
# Kabin titreşimi, atmosfer girişi, paraşüt, frenleme
sound(.5,12,.061,22,72,3,fluct=2)
sound(5.6,10.9,.105,67,420,1.5,(-.55,.55),fluct=3)
sound(6,12,.045,950,3200,2,fluct=1.8)
pulse(10.13,.23);sound(10,16,.078,95,700,.55,fluct=3)
pulse(12.48,.14);pulse(15.04,.22)
sound(15,39.6,.123,29,104,.54,fluct=7)
sound(15.1,33.89,.066,195,690,.3,fluct=6)
sound(15,39.8,.034,900,4700,1.3,fluct=3)
sound(21,28,.045,390,560,.43,rot=[8,69,11])
pulse(21.45);pulse(27.34)
sound(25,40,.078,82,254,2.,fluct=4)
pulse(33.5,.21);pulse(34.03,.23)
sound(34.25,39.92,.093,41,390,2,(-.6,.88),fluct=5)
# Yüzeydeki rüzgâr ve gövde üzerinden duyulan mekanik sesler
sound(35,104,.039,52,230,2,fluct=1.1)
sound(37,103,.011,640,1970,3,fluct=.48)
for a,b,g in [(40.3,44.25,.049),(46,50.7,.028),(62.1,66.5,.052),(68.86,72.92,.054),(78.7,80.65,.035)]:
    pulse(a,.082)
    sound(a,b,g,278,470,.34,(-.25,.3),[15,59,50,15])
    sound(a,b,g*.58,840,908,.52,fluct=4)
    pulse(b,.068)
for a,b in [(51,62),(75.77,78.34),(80.94,83.9),(98,103.8)]:
    sound(a,b,.048,43,305,.55,(-.42,.43),[5,18,10],fluct=6)
    sound(a,b,.019,600,2100,.49,fluct=9)
    for i in range(int((b-a)*5)):
        pulse(a+.2+i*.187,rng.uniform(.011,.038))
sound(66.5,68.74,.046,454,1295,.28,rot=[36,153,168,60])
pulse(73.6);pulse(75.4,.118)
sound(84,98,.064,72,505,.95,(-.37,.29),[1,87,87,87,87,87,87,2])
sound(84.65,97.6,.026,680,2650,1.,(.33,-.25),[37,174,174,174,174,28])
sound(86,92,.042,96,460,2.4,(-.43,.75),fluct=3)
pulse(97.18,.072)
out=np.tanh(out*1.65)*.92
out[-sr:]*=np.linspace(1,0,sr)[:,None]
with wave.open(str(root/'film'/'Efekt.wav'),'wb') as f:
    f.setparams((2,2,sr,0,'NONE',''));f.writeframes((out*32767).astype('<i2').tobytes())
print('peak, rms',np.max(np.abs(out)),np.std(out))

