import urllib.request,re,html,json,concurrent.futures
from pathlib import Path
R=Path(__file__).resolve().parents[1]; A=R/'Assets'
pages={'regan':'Regan_MacNeil','candyman':'Candyman_(character)','jason':'Jason_Voorhees','nun':'The_Nun_(2018_film)','orlock':'Count_Orlok'}
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read()
def fetch(item):
 n,p=item
 try:
  url='https://en.wikipedia.org/wiki/'+p.replace('(','%28').replace(')','%29')+'?useskin=vector'
  s=get(url).decode();(A/(n+'-v3.html')).write_text(s,encoding='utf8')
  m=re.search(r'<meta property="og:image" content="([^"]+)"',s)
  if m:img=html.unescape(m[1])
  else:
   imgs=re.findall(r'<img[^>]+src="([^"]+)"',s)
   img=next(html.unescape(i) for i in imgs if 'upload.wikimedia.org' in i and not '.svg' in i)
   if img.startswith('//'):img='https:'+img
  (A/(n+'.jpg')).write_bytes(get(img));return {'name':n,'page':url,'image':img}
 except Exception as e:return {'name':n,'error':str(e)}
r=list(concurrent.futures.ThreadPoolExecutor(2).map(fetch,pages.items()))
try:
 u='https://upload.wikimedia.org/wikipedia/en/7/74/Ghostface_costume_cutout_%28Scream_VI%29.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail_unscaled'
 (A/'ghostface.png').write_bytes(get(u));r.append({'name':'ghostface','image':u})
except Exception as e:print(e)
(R/'Sources/sources-v3.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
