"""Weekly technical check for mohavocalcoach.github.io. Exits 1 when a problem is found."""
import re,sys,urllib.request,urllib.error,collections,concurrent.futures as cf,xml.etree.ElementTree as ET
B="https://mohavocalcoach.github.io"
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (compatible; Googlebot/2.1)"}),timeout=30)
        return r.status,r.read().decode("utf8","replace"),r.headers.get("X-Robots-Tag")
    except urllib.error.HTTPError as e: return e.code,"",None
    except Exception: return 0,"",None
problems=[]
for f in ["sitemap.xml","sitemap-index.xml","sitemap-en.xml","sitemap-ar.xml","robots.txt"]:
    s,b,_=get(B+"/"+f)
    if s!=200: problems.append(f"{f}: HTTP {s}")
    elif f.endswith(".xml"):
        try: ET.fromstring(b.encode())
        except Exception as e: problems.append(f"{f}: invalid XML {e}")
s,x,_=get(B+"/sitemap.xml")
locs=re.findall(r"<loc>(.*?)</loc>",x)
if len(locs)<400: problems.append(f"sitemap.xml has only {len(locs)} URLs")
titles=collections.defaultdict(list)
def one(u):
    s,b,xr=get(u); p=[]
    if s!=200: return u,[f"HTTP {s}"],None
    t=re.search(r"<title>(.*?)</title>",b,re.S)
    if not t or not t.group(1).strip(): p.append("missing title")
    if not re.search(r'<meta name="description" content="[^"]+"',b): p.append("missing description")
    c=re.search(r'<link rel="canonical" href="(.*?)"',b)
    if not c or c.group(1)!=u: p.append("canonical mismatch")
    if re.search(r'<meta name="robots" content="[^"]*noindex',b,re.I) or (xr and "noindex" in xr.lower()): p.append("noindex")
    return u,p,(t.group(1) if t else None)
with cf.ThreadPoolExecutor(10) as ex:
    for u,p,t in ex.map(one,locs):
        for q in p: problems.append(f"{u}: {q}")
        if t: titles[t].append(u)
for t,us in titles.items():
    if len(us)>1: problems.append("duplicate title: "+", ".join(us))
print(f"checked {len(locs)} URLs, {len(problems)} problems")
for p in problems: print(p)
sys.exit(1 if problems else 0)
