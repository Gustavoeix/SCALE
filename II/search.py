import subprocess,json,urllib.parse,concurrent.futures
qs=['"piecewise linear approximation" "convex functions" optimal approximation','"adaptive convex approximation" univariate','"downgrading" "upgrading" quantization channels power law','"weak error" quantization convex Lipschitz functions','"equivalence" probabilistic automata Tzeng','"weighted automata" forward space minimization','"invariant generation" affine Karr','"computationally bounded" usable information','"Model 7" Anthropic mathematical conjecture','"adaptive sampling" "convex" function approximation secant']
def query(q):
 u='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.bibliographic':q,'rows':5})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',u]))
  return '## '+q+'\n\n'+'\n'.join('- %s %s %s'%(i.get('published',{}).get('date-parts',[[None]])[0][0],i.get('title',[''])[0],'https://doi.org/'+i['DOI']) for i in d['message']['items'])
 except Exception as e:return q+str(e)
with concurrent.futures.ThreadPoolExecutor(4) as pool:print('\n\n'.join(pool.map(query,qs)))
