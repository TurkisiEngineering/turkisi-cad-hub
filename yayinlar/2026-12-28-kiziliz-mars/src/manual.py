from book import *
def build():
    topics='karar rehber reconcile yerlesim rotor flight descent interlock grains crosscheck checkstep body mobility terrain flex bridge mast arm_mech arm sky entry budgets autonomy review_mass edl_link descent_R11 drone_mech flight_R11 pitch r2sortie program takim belgeler'.split()
    reports=[root/'rapor'/f'{p}.md' for p in topics]
    book('Muhendislik.html','Mühendislik raporu',reports,'R2.1 ön tasarım incelemesi. İlk on bir bölüm son kararları ve denetimleri içerir. Ardından alt sistem hesapları ve önceki tasarım seçenekleri gelir. D24–D30 güncellemeleri önceki kabullerin yerini alır.')
    f=root/'rapor'/'Muhendislik.html';s=f.read_text('utf-8')
    for i,j in enumerate(topics):s=s.replace('href="'+j+'.md"','href="#s'+str(i)+'"')
    f.write_text(s,'utf-8')
    for f in [root/'rapor'/'Arastirma.html',root/'rapor'/'Muhendislik.html']:
        s=f.read_text('utf-8')
        print(f.name,'sections',s.count('<article'),len(s))
        for link in set(re.findall(r'(?:src|href)="(.*?)"',s)):
            if link.startswith(('http','#','data:')):continue
            if not (f.parent/link.split('#')[0]).exists():print('broken',link)
if __name__=='__main__':build()
