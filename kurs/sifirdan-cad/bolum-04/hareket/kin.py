from math import *
A=complex(-1.62,2.182);D=complex(-.37,.932);T=complex(-3.81,2.44);C0=D+2.5j;B0=A+1.25
def phase(x):return degrees(atan2(x.imag,x.real))
def vec(t):return complex(cos(radians(t)),sin(radians(t)))
def driver(q):
 B=A+1.25*vec(q);d=abs(B-D)
 a=degrees(acos(min(1,(d*d+2.5**2-1.25**2)/(2*d*2.5))))
 return phase(B-D)+a-90
def pose(p):
 C=D+2.5j*vec(p)
 B=(A+C)/2-(C-A)*1j*sqrt(max(0,(1.25/abs(C-A))**2-.25))
 return B,C,phase(B-A),phase((C-B)/1j),phase((C-T)/(C0-T)),25.4*(abs(C-T)-abs(C0-T))
if __name__=='__main__':
 for q in [0,10,25,45,60,75,85,90,95]:
  p=driver(q); print(q,round(p,6),pose(p))
