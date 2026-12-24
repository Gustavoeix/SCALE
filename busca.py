import json,urllib.parse,subprocess
for q in ['"convex order" "quantization"','"parametric" "shortest paths" algorithms','"adaptive approximation" "convex functions" piecewise linear','"multi-query optimization" sharing','"process advantage" reasoning','"reasoning compression" mathematical reasoning','"renormalization" tensor networks','"automated conjecturing" mathematics']:
 u='https://api.openalex.org/works?'+urllib.parse.urlencode(dict(search=q,per_page=5,select='title,doi,publication_year'))
 try:
  r=json.loads(subprocess.check_output(['curl','-Ls','--max-time','10',u]))
  print('##',q,'\n')
  for x in r['results']:print('-',x['publication_year'],x['title'],x['doi'])
  print()
 except Exception as e:print(q,str(e))
