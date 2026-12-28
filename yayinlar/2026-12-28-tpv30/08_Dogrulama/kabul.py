"""MİHENK 30 · Rev C · yalnız debi kabulü. Python 3.10+ stdlib."""
from pathlib import Path
import csv, math, statistics, sys
BASE = Path(__file__).resolve().parent
HEADER = 'kosu kap sure_s dara_g brut_g hurda_g um_g ut_s uortak_g uzaman_s lot kurutma_onay hava_onay kayit_onay'.split()

def rows():
    return [[str(j),str(k)]+['']*(len(HEADER)-2) for j in range(1,4) for k in range(1,13)]

def calc(data):
    if len(data)!=36:
        raise ValueError('Üç koşuda 36 satır gerekir.')
    report=[]
    for j in range(3):
        seq=data[12*j:12*j+12]
        val=[]
        for k,row in enumerate(seq):
            if len(row)!=len(HEADER) or row[:2]!=[str(j+1), str(k+1)]:
                raise ValueError('Satır, sıra ya da sütun sayısı geçersiz.')
            if not row[-4].strip() or row[-4].strip()!=data[0][-4].strip() or any(x.strip()!='1' for x in row[-3:]):
                raise ValueError(f'Koşu {j+1} kap {k+1} lot farklı veya kurutma, hava ya da kayıt onayı eksik.')
            v=[float(c.strip().replace(",", ".")) for c in row[2:-4]]
            t,d,b,h,um,ut,uc,tc=v
            if not all(map(math.isfinite,v)) or min(v)<0 or min(um,ut,d,b-d-h)<=0 or abs(t-300)>1:
                raise ValueError(f'Koşu {j+1} kap {k+1} ölçümü geçersiz.')
            val.append((t,b-d,h,um,ut,uc,tc))
        times,net,scrap,um,ut,uc,tc=zip(*val)
        T,M=sum(times),sum(net)
        if abs(T-3600)>1 or len(set(uc))!=1 or len(set(tc))!=1:
            raise ValueError('Koşu süresi ya da ortak belirsizlik girdileri hatalı.')
        q=3.6*M/T
        U=2*q*math.sqrt((sum(u*u for u in um)+uc[0]**2)/M**2+(sum(u*u for u in ut)+tc[0]**2)/T**2)
        rates=[3.6*m/t for m,t in zip(net,times)]
        cv=100*statistics.stdev(rates)/statistics.mean(rates)
        drift=100*abs(3.6*sum(net[:6])/sum(times[:6])-3.6*sum(net[6:])/sum(times[6:]))/q
        good=3.6*(M-sum(scrap))/T
        if not all(map(math.isfinite,[q,U,cv,drift,good])):
            raise ValueError('Aralık hatası.')
        report.append((j+1,q,U,q-U,cv,drift,good,q-U>=7 and cv<=2 and drift<=2))
    return report

def test():
    data=[r[:2]+['300','55','645','0','0.2','0.1','1','0.1','TEST','1','1','1'] for r in rows()]
    a=calc(data)
    assert all(r[-1] for r in a) and abs(a[0][1]-7.08)<1e-8
    for col in (-4,-3,-2,-1):
        old=data[12][col]
        data[12][col]='X'
        try:calc(data)
        except ValueError:pass
        else:raise AssertionError('Rev C geçersiz kayıt kabul edildi.')
        data[12][col]=old
    for r in data:
        r[4]=str(55+7000/12)
    assert not any(r[-1] for r in calc(data))
    data[0][4]='NaN'
    try:calc(data)
    except ValueError:pass
    else:raise AssertionError('NaN kabul edildi.')
    print('Sentetik birim testleri geçti. Fiziksel ölçüm yapılmadı.')

def main():
    arg=sys.argv[1] if len(sys.argv)==2 else ''
    if arg=='--sablon':
        with (BASE/'Kabul_Bos.csv').open('x',encoding='utf-8-sig',newline='') as f:
            csv.writer(f,delimiter=';').writerows([HEADER]+rows())
        return 0
    if arg=='--test':
        test()
        return 0
    if not arg:
        raise ValueError('Kullanım: python kabul.py olcum.csv')
    with open(arg,encoding='utf-8-sig',newline='') as f:
        rd=csv.reader(f,delimiter=';')
        if next(rd,[])!=HEADER:raise ValueError('CSV başlığı hatalı.')
        report=calc(list(rd))
    print('Koşu | q kg/sa | U(k=2) | alt sınır | CV % | kayma % | uygun kg/sa | kapasite')
    for j,*values,ok in report:
        print(j,' | ',' | '.join(f'{v:.5f}' for v in values),' | ','GEÇTİ' if ok else 'KALDI')
    ok=all(r[-1] for r in report)
    print('Üç koşu kapasitesi', 'GEÇTİ' if ok else 'KALDI')
    return 0 if ok else 1
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,OverflowError,csv.Error) as err:
        print('GEÇERSİZ',err)
        sys.exit(2)
