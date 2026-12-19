import urllib.request, re, html, json, concurrent.futures
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'Assets'
pages={'ghostface':'Ghostface_(Scream)','myers':'Michael_Myers_(Halloween)','pennywise':'Pennywise','freddy':'Freddy_Krueger','jason':'Jason_Voorhees','hannibal':'Hannibal_Lecter'}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()
def fetch(item):
    name,page=item
    try:
        url='https://en.wikipedia.org/wiki/'+page
        pagehtml=get(url).decode()
        m=re.search(r'<meta property="og:image" content="([^"]+)"',pagehtml)
        if not m: raise ValueError('no image')
        img=html.unescape(m[1]); data=get(img)
        p=root/(name+'.jpg');p.write_bytes(data)
        return {'name':name,'page':url,'image':img,'path':str(p),'bytes':len(data)}
    except Exception as e: return {'name':name,'error':str(e)}
results=list(concurrent.futures.ThreadPoolExecutor(6).map(fetch,pages.items()))
(root.parent/'Sources/sources.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
