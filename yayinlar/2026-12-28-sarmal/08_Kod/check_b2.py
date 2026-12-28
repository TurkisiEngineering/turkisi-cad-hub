from pathlib import Path
r=Path(__file__).resolve()
s=(r.parent/'verify.py').read_text(encoding='utf-8')
s=s.replace('B1_D10','B2_D10').replace('B2_D10','B2_delta').replace("'D10.","'B2_delta.")
s=s.replace('    priority=',"""    changed={'AR_grip','AL_grip','AR_tab','AL_tab','F01_tray','F03_wall','P4_rail','T_tail','F02_lug-1_-150','F02_lug1_-150'}
    if not (a in changed or b in changed or a.startswith(('P4_standoff','P4_stud')) or b.startswith(('P4_standoff','P4_stud'))): continue
    priority=""")
s=s.replace('Her üç eksende','Yalnızca değişen parçaları içeren çiftler. Her üç eksende').replace('D10.json içinde','B2_delta.json içinde')
exec(compile(s,str(r),'exec'))
# Sweep rigid floating carrier against fixed solids, cable excluded as it changes path
swept=[]
for a in data:
    if a['group']!='float':continue
    for b in data:
        if b['group'] in ('line','float'):continue
        for t in range(0,35,2):
            trial=a['box'].copy(); trial[1]-=t;trial[4]-=t
            if overlap(trial,b['box'])<=.05:continue
            v=test(matches[a['name']].translate((0,-t,0)),matches[b['name']])
            swept.append((a['name'],b['name'],t,round(v,6)))
(out/'B2_sweep.json').write_text(json.dumps({'s_mm':list(range(0,35,2)),'tested':swept,'hits':[t for t in swept if t[-1]>.0001]},indent=1))
print('Swept',len(swept),[t for t in swept if t[-1]>.0001],flush=True)
