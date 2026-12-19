import urllib.request,re,json,html,concurrent.futures
from pathlib import Path
R=Path(__file__).resolve().parents[1]; A=R/'Assets'
pages={'chucky':'Chucky_(character)','pinhead':'Pinhead_(Hellraiser)','billy':'Billy_the_Puppet','leatherface':'Leatherface','jason':'Jason_Voorhees','ghostface':'Ghostface_(Scream)'}
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
def fetch(item):
 n,p=item
 try:
  u='https://en.wikipedia.org/wiki/'+p.replace('(','%28').replace(')','%29')
  s=get(u).decode(); (A/(n+'.html')).write_text(s,encoding='utf8')
  m=re.search(r'<meta property="og:image" content="([^"]+)"',s)
  if not m:
   imgs=re.findall(r'<img[^>]+src="([^"]+)"',s)
   imgs=[i for i in imgs if '/wikipedia/en/' in i or '/wikipedia/commons/' in i and not '.svg' in i]
   if not imgs:raise ValueError('no image')
   img=html.unescape(imgs[0]);img=('https:'+img) if img.startswith('//') else img
  else:img=html.unescape(m[1])
  (A/(n+'.jpg')).write_bytes(get(img)); return {'name':n,'page':u,'image':img}
 except Exception as e:return {'name':n,'error':str(e)}
r=list(concurrent.futures.ThreadPoolExecutor(2).map(fetch,pages.items()))
(R/'Sources/sources-extra.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
