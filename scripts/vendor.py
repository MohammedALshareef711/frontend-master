#!/usr/bin/env python3
"""Pinned upstream checks; never runs upstream code."""
import argparse,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LOCK=json.loads((ROOT/'SKILLS_LOCK.json').read_text(encoding='utf-8'))
def git(*args,cwd=ROOT):
    return subprocess.check_output(['git',*args],cwd=cwd,text=True,stderr=subprocess.STDOUT).strip()
def verify():
    failed=0
    for s in LOCK['sources']:
        path=ROOT/s['checkout']
        try:
            actual=git('rev-parse','HEAD',cwd=path)
            top=Path(git('rev-parse','--show-toplevel',cwd=path)).resolve()
            if top!=path.resolve() or actual!=s['commit']: raise ValueError('not initialized or commit mismatch')
            if git('status','--porcelain',cwd=path): raise ValueError('local modifications')
            missing=[p for p in s['paths'] if not (path/p).exists()]
            if missing: raise ValueError('missing paths: '+str(missing))
            print(s['id'],actual,'CHECKED_OUT; REVIEW_REQUIRED')
        except (OSError,ValueError,subprocess.CalledProcessError) as e:
            failed+=1;print(s['id'],'FAILED',str(e))
    return failed
def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['fetch','verify']);a=p.parse_args()
    if a.action=='fetch':
        for s in LOCK['sources']:
            subprocess.run(['git','-c','protocol.file.allow=never','submodule','update','--init','--',s['checkout']],cwd=ROOT,check=True)
    sys.exit(bool(verify()))
if __name__=='__main__':main()
