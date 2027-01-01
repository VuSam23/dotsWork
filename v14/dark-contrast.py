from pathlib import Path
import re
css=Path('dist/v13.css').read_text()
# These are the two regressions observed in the actual Chrome dark view.
def lum(color):
    rgb=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),rgb))
def contrast(a,b):
    x,y=sorted([lum(a),lum(b)]);return (y+.05)/(x+.05)
var=re.search(r':root\[data-theme=dark\]\{([^}]+)',css).group(1)
colors=dict(re.findall(r'--([\w-]+):(#[0-9a-fA-F]{6})',var))
assert re.search(r':root\[data-theme=dark\] body :is\(\.word,\.item \.zh,\.item \.desc\)\{color:var\(--ink\)\}',css)
assert re.search(r':root\[data-theme=dark\] body\.lab button:not\(\.go,\[aria-pressed=true\]\)\{background:var\(--paper\);color:var\(--ink\)\}',css)
a,b=colors['ink'],colors['paper']
assert contrast(a,b)>=4.5
print(f'PASS dark word/controls contrast: word before {contrast("#103c36",b):.2f}, buttons before {contrast(a,"#ffffff"):.2f}, both after {contrast(a,b):.2f}:1')
