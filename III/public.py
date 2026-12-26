import re,subprocess,json,pathlib,concurrent.futures,sys
def get(i):
 url=f'https://oeis.org/A{i:06d}/b{i:06d}.txt'
 try:
  raw=subprocess.check_output(['curl','-fsSL','--retry','1','--max-time','25',url]).decode()
  pairs=[list(map(int,l.split())) for l in raw.splitlines() if re.fullmatch(r'\s*-?\d+\s+-?\d+\s*',l)][:32]
  assert len(pairs)>=24 and all(y[0]==x[0]+1 for x,y in zip(pairs,pairs[1:]))
  return dict(url=url,start=pairs[0][0],values=[x[1] for x in pairs])
 except Exception as e:return dict(url=url,error=type(e).__name__)
ids=list(range(1,31))+[32,45,129,290,292,217,578,326,204,108,40,41]
with concurrent.futures.ThreadPoolExecutor(2) as pool:print(json.dumps(dict(zip(ids,pool.map(get,ids))),indent=1))
