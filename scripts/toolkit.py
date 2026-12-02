#!/usr/bin/env python3
"""Standard-library toolkit. External sources are staged, never executed."""
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))
def validate():
    skills=read('SKILLS_REGISTRY.json')
    names=set(); errors=[]
    for s in skills:
        n=s['name']; p=ROOT/s['path']
        if n in names or not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',n): errors.append(n+': invalid/duplicate')
        names.add(n)
        if not p.is_file(): errors.append(n+': missing'); continue
        t=p.read_text(encoding='utf-8')
        if not t.startswith(f'---\nname: {n}\ndescription: ') or '\n---\n' not in t[4:]: errors.append(n+': frontmatter')
        if len(t)<300 or 'Acceptance' not in t or not s.get('category'): errors.append(n+': incomplete')
    actual={p.parent.name for p in (ROOT/'.agents/skills').glob('*/SKILL.md')}
    if actual!=names: errors.append('registry mismatch')
    sources=read('SOURCES.json')
    if len({s['id'] for s in sources})!=len(sources): errors.append('duplicate sources')
    if any(not s['url'].startswith('https://') for s in sources): errors.append('non-HTTPS source')
    print(f'{len(skills)} skill structures; {len(sources)} source entries; {len(errors)} errors')
    if errors: print('\n'.join(errors)); raise SystemExit(1)
def install(dest):
    dest=Path(dest).expanduser().resolve()
    if dest==ROOT: raise SystemExit('Target is source toolkit')
    src=ROOT/'.agents/skills'; target=dest/'.agents/skills'; target.mkdir(parents=True,exist_ok=True)
    copied=skipped=0
    for p in sorted(src.iterdir()):
        if not p.is_dir(): continue
        if (target/p.name).exists(): print('SKIP existing',p.name); skipped+=1; continue
        shutil.copytree(p,target/p.name); copied+=1
    for name in ['AGENTS.md','DESIGN.md','SKILLS_REGISTRY.json']:
        if not (dest/name).exists(): shutil.copy2(ROOT/name,dest/name)
        else: print('SKIP existing',name,'— reconcile instructions/registry manually')
    print(f'{copied} copied; {skipped} existing preserved')
def fetch(id):
    src=next((s for s in read('SOURCES.json') if s['id']==id and s['category']=='skills'),None)
    if not src: raise SystemExit('Unknown skill source')
    dest=ROOT/'upstream'/id; dest.parent.mkdir(exist_ok=True)
    if dest.exists(): raise SystemExit('Review existing checkout; no automatic overwrite')
    subprocess.run(['git','clone','--depth=1','--',src['repository'],str(dest)],check=True)
    sha=subprocess.check_output(['git','-C',str(dest),'rev-parse','HEAD'],text=True).strip()
    print('STAGED only',sha,'— review license, scripts and files; no install performed')
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('fetch-all'); sub.add_parser('validate')
    sub.add_parser('serve').add_argument('--port',type=int,default=8765)
    sub.add_parser('install-into-project').add_argument('path')
    sub.add_parser('fetch-source').add_argument('--id',required=True)
    a=p.parse_args()
    if a.cmd=='validate': validate()
    elif a.cmd=='install-into-project': install(a.path)
    elif a.cmd=='fetch-source': fetch(a.id)
    elif a.cmd=='fetch-all':
        failures=[]
        for source in read('SOURCES.json'):
            if source['category']!='skills': continue
            try: fetch(source['id'])
            except (subprocess.CalledProcessError,SystemExit) as e: failures.append((source['id'],str(e)))
        print('Review staging failures:',failures); sys.exit(bool(failures))
    elif a.cmd=='serve':
        print(f'http://127.0.0.1:{a.port}/showcases/',flush=True)
        ThreadingHTTPServer(('127.0.0.1',a.port),partial(SimpleHTTPRequestHandler,directory=str(ROOT))).serve_forever()
if __name__=='__main__': main()
