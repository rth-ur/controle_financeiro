from pathlib import Path
import re,hashlib,zipfile,subprocess,shutil,sys,uuid
from datetime import datetime
root=Path('entrega/FinTrack')
root.mkdir(parents=True,exist_ok=True)
if root.is_symlink() or not root.resolve().is_relative_to(Path.cwd()):raise ValueError
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
d=Path('docs/projeto-final')
e=d/'evidencias'
files=set(subprocess.check_output(['git','ls-files','-z']).decode().strip('\0').split('\0'))
files.update(['scripts/apresentacao.py','fintrack.cmd','CHECKLIST_FINAL.md','ENTREGA_FINAL.md'])
files.update(str(d/x) for x in ('AUDITORIA_FINAL.md','CHECKLIST_ENTREGA.md','PENDENCIAS_FINAIS.md'))
files.update(str(e/x) for x in ('INDICE_EVIDENCIAS.md','MATERIAL_DOCUMENTO_EVIDENCIAS.md'))
items=re.findall(r'^E(\d+) \| \[([^\]]+)\].*?([a-f0-9]{64})', (e/'INDICE_EVIDENCIAS.md').read_text(encoding='utf8'),re.M)
assert len(items)==53
for n,name,h in items:
 p=e/name
 assert digest(p)==h
 files.add(str(p))
paths=sorted({Path(f) for f in files})
for p in paths:
 assert p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(Path.cwd())
 assert not set(p.parts)&{'.git','node_modules','__pycache__','.venv','venv','entrega','backups','imports','reports','.cache','.pytest_cache','.ruff_cache'}
 assert not p.name.startswith('.env') or p.name=='.env.example'
 assert p.suffix.lower() not in ('.zip','.log','.db','.sqlite','.sqlite3','.tmp','.pyc','.key','.pem','.dump','.bak')
 if p.suffix not in ('.png','.ttf'):
  assert not re.search(rb'eyJ[\w-]{20,}\.[\w-]+\.|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|Bearer [a-zA-Z0-9_.-]{32,}',p.read_bytes()),p
z=root/'FinTrack_Fonte.zip'
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED) as a:
 for p in paths:a.write(p,'FinTrack/'+p.as_posix())
for pattern,folder,num in [('0[1-7]*.pdf','PDF',7),('0[1-7]*.*x','Editaveis',7)]:
 out=root/folder;out.mkdir(exist_ok=True)
 batch=list(d.glob(pattern))
 assert len(batch)==num
 for p in batch:
  shutil.copyfile(p,out/p.name)
  assert digest(p)==digest(out/p.name)
for file in ['CHECKLIST_FINAL.md','ENTREGA_FINAL.md']:shutil.copyfile(file,root/file)
with zipfile.ZipFile(z) as a:
 assert a.testzip() is None
 dest=Path('.venv')/('ensaio'+uuid.uuid4().hex[:8])
 a.extractall(dest)
 assert all(digest(dest/'FinTrack'/p)==digest(p) for p in paths)
 Path('.venv/local.txt').write_text((dest/'FinTrack').as_posix(),encoding='ascii')
 print(len(paths),digest(z),dest)

