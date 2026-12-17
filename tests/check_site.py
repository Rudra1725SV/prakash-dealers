"""Check all generated internal links, fragments and asset paths without third-party packages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re
root=Path(__file__).resolve().parents[1]/'frontend'
class Page(HTMLParser):
    def __init__(self): super().__init__();self.links=[];self.ids=set();self.images=[];self.h1=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='img':self.images.append(a)
        for key in ('href','src'):
            if a.get(key):self.links.append(a[key])
        if 'srcset' in a:self.links.extend(v.strip().split()[0] for v in a['srcset'].split(','))
pages={}
for path in root.rglob('*.html'):
    p=Page();p.feed(path.read_text(encoding='utf-8'));pages[path.resolve()]=p
errors=[]
for path,page in pages.items():
    if page.h1!=1:errors.append(f'{path.name}: expected one h1, found {page.h1}')
    for img in page.images:
        if 'alt' not in img:errors.append(f'{path.name}: missing alt')
    for url in page.links:
        u=urlsplit(url)
        if u.scheme or u.netloc:continue
        target=(path.parent/unquote(u.path)).resolve() if u.path else path
        if not target.is_relative_to(root.resolve()):errors.append(f'Path escape: {url}');continue
        if not target.exists():errors.append(f'{path.name}: missing {url}')
        if u.fragment and target in pages and u.fragment not in pages[target].ids:errors.append(f'{path.name}: missing fragment {url}')
js=(root/'scripts/main.js').read_text()
for pattern in (r'\bfetch\s*\(',r'localStorage',r'sessionStorage',r'document\.cookie',r'innerHTML\s*='):
    if re.search(pattern,js):errors.append(f'Unexpected sensitive operation: {pattern}')
print(json.dumps({'pages':len(pages),'errors':errors},indent=2))
raise SystemExit(bool(errors))
