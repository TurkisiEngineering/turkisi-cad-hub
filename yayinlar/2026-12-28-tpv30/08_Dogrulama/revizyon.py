"""Rebuild modified parts in memory and repeat the affected pair checks."""
import sys
from carpisma import *
sys.path.insert(0,str(C))
import lib, barrel, frame
M={r['id']:r['shape'] for r in lib.items}
checks=[('B02','H06'),('MP02','MP03')]+[(f'Z{i}_R{j}',f'Z{i}_E{j}') for i in (1,2,3) for j in (1,2,3)]
output=[]
for a,b in checks:
 x=M[a];y=M[b] if b in M else shape(b)
 v=sum(abs(t.Volume()) for t in x.intersect(y).Solids())
 dst=x.distance(y)
 print(a,b,v,dst,flush=True)
 output.append(f'| {a} | {b} | {v:.7f} | {dst:.4f} | {x.Volume():.2f} | {y.Volume():.2f} |')
(V/'Revizyon.md').write_text(f"""# E11 · Düzeltme kontrolü

Bu tablo Carpisma.csv içindeki aynı çiftlerin önceki sürüm sonuçlarının yerini alır. H06 için STEP katısı, diğerleri için barrel.py ve frame.py ile bellekte yeniden oluşturulmuş CadQuery geometrileri kullanılır. [Hesap dosyası](revizyon.py). Yenilenmiş birleştirilmiş dosyada sürüm eşleşmesi ayrıca denetlenmelidir. Her üç düzeltmede başlangıç katısından malzeme çıkarılmış, başka bir parçaya doğru genişleme yapılmamıştır.

| Parça A | Parça B | Ortak hacim mm³ | En kısa açıklık mm | A hacmi mm³ | B hacmi mm³ |
|---|---|---:|---:|---:|---:|
""" + '\n'.join(output)+'\n',encoding='utf8')
