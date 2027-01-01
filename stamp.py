"""Invalidate cached content and notify already open tabs of the new release."""
from pathlib import Path
import hashlib,re
base=Path('dist')
# Normalize all entry points that directly load CSS/JS before hashing, avoiding
# a self-referential version and stale dependencies inside the practice iframe.
entries={'index.html','luyen-noi-viet.html'}
def normalize(html):
 html=re.sub(r'\?v=[a-f0-9]{12}(?=")','',html)
 return re.sub(r'name="revision" content="[^"]+"','name="revision" content="local"',html)
h=hashlib.sha256();pages={}
for p in sorted(base.rglob('*')):
 if not p.is_file() or p.name=='revision.txt':continue
 if p.parent==base and p.name in entries:
  html=normalize(p.read_text());pages[p]=html;h.update(html.encode())
 else:h.update(p.read_bytes())
version=h.hexdigest()[:12]
for p,html in pages.items():
 html=html.replace('name="revision" content="local"',f'name="revision" content="{version}"')
 html=re.sub(r'(\.css|\.js|\.svg)"',r'\1?v='+version+'"',html)
 p.write_text(html)
(base/'revision.txt').write_text(version)
