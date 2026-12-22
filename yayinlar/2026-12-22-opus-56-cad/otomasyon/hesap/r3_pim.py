"""Makara pimi Ø12: tek kol sıkışması (guc.py K9 kuvvetleri), konsol 8 mm ve çatal içi pim. Analitik."""
import math
kon=lambda F,d,b=8:32*F*b/math.pi/d**3; cat=lambda F,d,L=17.4:32*F*L/4/math.pi/d**3
if __name__=="__main__":
    for ad,F in (("Salınım",4710),("Üst platform",5020),("Tahliye kaldırıcı",6220),("Burç itici",4470)): print(f"| {ad} | {F} | {kon(F,10):.0f} | {kon(F,12):.0f} |")
    print("çatal içinde Ø10, 6220 N:",round(cat(6220,10)),"MPa; Ø12 kol gözü kesiti 20x10 - 12x10, 6220 N:",round(6220/80),"MPa")
