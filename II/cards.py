import html,re,subprocess,concurrent.futures
def curl(u):return subprocess.check_output(['curl','-Ls','--max-time','45',u])
def card(p):
 try:
  s=html.unescape(curl('https://www.anthropic.com/'+p).decode())
  refs=re.findall('https://www.anthropic.com/document/[^" <>]+system-card',s)
  if refs:
   raw=curl(refs[0]);s+=html.unescape(raw.decode(errors='ignore'))
  links=list(dict.fromkeys(re.findall(r'https://(?:www-cdn.anthropic.com|assets.claude.com)/[^" <>\\]+?\.pdf',s)))
  if refs and raw.startswith(b'%PDF'):links=[refs[0]]
  if not links:return p+' sem PDF localizado'
  u=next((x for x in links if 'card' in x.lower()),links[0])
  doc=subprocess.run(['pdftotext','-','-'],input=raw if refs and u==refs[0] else curl(u),stdout=subprocess.PIPE,stderr=subprocess.DEVNULL).stdout.decode()
  t=' '.join(doc.split())
  return p+' '+u+' '+str(len(t))+' caracteres, ocorrências Model 7 / conjecture / without thinking '+str([len(re.findall(x,t,re.I)) for x in [r'\bmodel ?7\b','conjecture','without thinking']])+'\n'+'\n'.join(re.findall(r'.{0,90}(?:\bmodel ?7\b|conjecture).{0,110}',t,re.I)[:6])
 except Exception as e:return str(e)
with concurrent.futures.ThreadPoolExecutor(3) as pool: print('\n\n'.join(pool.map(card,['research/measuring-capabilities-pacing-frontier','claude-fable-and-mythos-5-2','claude-opus-5-6-and-sonnet-5-6','claude-opus-5-5','news/claude-fable-5-mythos-5','research/mythos-preview'])))
