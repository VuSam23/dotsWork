"""Export latest committed shift without .git, with history and independent SHA."""
from pathlib import Path
import zipfile,subprocess,tempfile,tarfile,hashlib,os
root=Path(__file__).resolve().parents[2];out=root.parent/'Hanzi_Lab_13h20h_checkpoint.zip'
assert not subprocess.check_output(['git','-C',str(root),'status','--porcelain']).strip(),'commit changes before checkpoint'
with tempfile.TemporaryDirectory() as tmp:
 stage=Path(tmp);archive=stage/'src.tar';archive.write_bytes(subprocess.check_output(['git','-C',str(root),'archive','HEAD']));tree=stage/'tree';tree.mkdir()
 with tarfile.open(archive) as t:t.extractall(tree,filter='data')
 subprocess.run(['git','-C',str(root),'bundle','create',str(tree/'Hanzi_Lab_history.bundle'),'auto'],check=True)
 with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for p in sorted(tree.rglob('*')):
   if p.is_file():z.write(p,str(p.relative_to(tree)))
with zipfile.ZipFile(out) as z:assert z.testzip() is None
sha=hashlib.file_digest(out.open('rb'),'sha256').hexdigest();out.with_suffix('.sha256').write_text(f'{sha}  {out.name}\n');print(out.name,out.stat().st_size,sha)
