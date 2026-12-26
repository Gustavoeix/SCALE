import csv,statistics as st
rows=list(csv.DictReader(open('experiments/flow.csv')))
for case in ['mixed','scattered','local','cut']:
 for k in ('12','36'):
  subset=[r for r in rows if (r['case'],r['k'])==(case,k)]
  def get(m,key):return [float(x[key]) for x in subset if x['method']==m]
  vals=[get(m,'us') for m in ['independent','left','both']]
  print(case,k,*[round(st.median(v)) for v in vals],sum(x<y for x,y in zip(vals[2],vals[0])),st.median(get('both','roots')),st.median(get('both','peak')))
