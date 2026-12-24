import subprocess,re,html,concurrent.futures
ids='2408.03314 2305.20050 2412.06769 2203.11171 2305.10601 2004.03082 1106.1819 2006.08381 2410.08146 2312.04511 2307.13702 2305.04388 2206.14858 2207.00747 1706.03762 1603.08983 2511.14258 2605.08776'.split()
def fetch(i):
 u='https://arxiv.org/abs/'+i
 s=subprocess.check_output(['curl','-Ls','--max-time','20',u]).decode()
 def field(k):return ' '.join(html.unescape(' '.join(re.findall('<meta name="citation_'+k+'" content="([^"]+)',s))).split())
 return '## '+i+' '+field('title')+'\n\n'+u+'\n\n'+field('author')+'\n\n'+field('abstract')+'\n'
with concurrent.futures.ThreadPoolExecutor(5) as pool: print('\n'.join(pool.map(fetch,ids)))
