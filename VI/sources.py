import html,subprocess,re
for id in ['1810.08575','2211.10435','2408.03314','2305.20050','2203.11171','2308.09687','2305.10601','2006.08381','1603.08983','2303.11366','2310.06770']:
 u='https://arxiv.org/abs/'+id
 s=subprocess.run(['curl','-Ls','--max-time','15',u],stdout=subprocess.PIPE).stdout.decode(errors='replace')
 title=re.search('<title>(.*?)</title>',s,re.S)
 ab=re.search('<meta name="citation_abstract" content="([^"]+)',s)
 print('##',html.unescape(title[1]) if title else id,'\n\n',u,'\n\n',html.unescape(ab[1]) if ab else 'No abstract retrieved','\n')
