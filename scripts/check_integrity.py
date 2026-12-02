"""Read-only integrity checks of tracked project content (not comprehensive security audit)."""
from pathlib import Path
import json,re,subprocess,sys
root=Path(__file__).resolve().parents[1]
lock=json.loads((root/'SKILLS_LOCK.json').read_text(encoding='utf-8'))
errors=[]
links={}
for line in subprocess.check_output(['git','ls-files','--stage'],cwd=root,text=True).splitlines():
    metadata,path=line.split('\t',1)
    mode,sha,stage=metadata.split()
    if mode=='160000':links[path]=sha;continue
    if Path(path).name.startswith('.env') and Path(path).name!='.env.example':errors.append('tracked env: '+path)
    if 'node_modules' in Path(path).parts:errors.append('tracked dependency directory: '+path)
    p=root/path
    if p.is_file() and p.stat().st_size<2000000:
        text=p.read_text(encoding='utf-8',errors='ignore')
        # Deliberately split markers so scanner does not match its own examples.
        if re.search(r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-[A-Za-z0-9_-]{30,}',text):errors.append('possible secret: '+path)
        if ('-----BEGIN '+ 'PRIVATE KEY-----') in text:errors.append('possible key: '+path)
expected={s['checkout']:s['commit'] for s in lock['sources']}
if links!=expected:errors.append('gitlinks differ from pinned lock')
modules=(root/'.gitmodules').read_text(encoding='utf-8')
for s in lock['sources']:
    if s['checkout'] not in modules or s['repository']+'.git' not in modules:errors.append('submodule config missing '+s['id'])
print('Gitlink and basic secret-pattern checks:',len(errors),'errors')
for e in errors: print(e)
sys.exit(bool(errors))
