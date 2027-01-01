from pathlib import Path
import tempfile,subprocess,shutil,re,sys
root=Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp);(t/'dist').mkdir();shutil.copy(root/'stamp.py',t/'stamp.py')
    for name in ['index.html','luyen-noi-viet.html','v13.css','voice.js']:
        shutil.copy(root/'dist'/name,t/'dist'/name)
    def stamp():
        subprocess.run([sys.executable,'stamp.py'],cwd=t,check=True)
        return (t/'dist/revision.txt').read_text()
    v=stamp();assert re.fullmatch('[0-9a-f]{12}',v)
    html=(t/'dist/luyen-noi-viet.html').read_text();assert f'v13.css?v={v}' in html and f'voice.js?v={v}' in html,'iframe scripts/CSS were not cache-busted'
    assert f'name="revision" content="{v}"' in (t/'dist/index.html').read_text()
    assert stamp()==v,'stamp is not idempotent'
    p=t/'dist/v13.css';p.write_text(p.read_text()+'\n/* new file content */')
    new=stamp();assert new!=v and f'v13.css?v={new}' in (t/'dist/luyen-noi-viet.html').read_text()
print('PASS revision stamps both entry points, idempotence and asset change invalidation')
