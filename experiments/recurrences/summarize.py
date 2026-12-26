import statistics as st,csv,json
rows=list(csv.DictReader(open('scores.csv')))
print('Exclusions',[k for k,d in json.load(open('oeis.json')).items() if 'error' in d])
for tag in ['blind','poly','mixed','lucas']:
 print(tag,'method total answered correct right terms us peak')
 for m in sorted({r['method'] for r in rows}):
  z=[r for r in rows if r['group'].startswith(tag) and r['method']==m]
  print(m,*[sum(int(r[k]) for r in z) for k in ['size','answered','correct','right','terms']],round(st.median(float(r['us']) for r in z)),max(int(r['peak']) for r in z))
for L in ['3','5','8','14']:
 print('blind L',L,[(m,sum(int(r['correct']) for r in rows if r['L']==L and r['group'].startswith('blind') and r['method']==m)) for m in ['auto','single','joint','difference']])
s=list(csv.DictReader(open('symbols.csv')))
for name in dict.fromkeys(r['case'] for r in s):
 print(name,[(mode,[(r['rank'],round(float(r['us']))) for r in s if r['case']==name and r['mode']==mode and r['n']=='2000']) for mode in ('jump','step','numeric')])
