#!/usr/bin/env python3
"""Install selected upstream skills after review; preserve existing skills."""
import argparse,json,re,shutil,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LOCK=json.loads((ROOT/'SKILLS_LOCK.json').read_text(encoding='utf-8'))
AGENTS={'antigravity':'.agents/skills','codex':'.agents/skills','claude-code':'.claude/skills','cursor':'.cursor/skills','github-copilot':'.github/skills'}
def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],text=True,stderr=subprocess.STDOUT).strip()
def candidates(source):
    root=ROOT/source['checkout']
    if not root.is_dir():return []
    try:
        if Path(git(root,'rev-parse','--show-toplevel')).resolve()!=root.resolve():return []
        if git(root,'rev-parse','HEAD')!=source['commit']:return []
        if git(root,'status','--porcelain'):return []
    except (OSError,subprocess.CalledProcessError):return []
    paths=set()
    for entry in source['paths']:
        p=root/entry
        if (p/'SKILL.md').is_file():paths.add(p)
        elif p.is_dir():
            for skill in p.glob('*/SKILL.md'):paths.add(skill.parent)
    return sorted(paths)
def skill_name(p):
    text=(p/'SKILL.md').read_text(encoding='utf-8-sig')
    if not text.startswith('---'):raise ValueError('missing frontmatter: '+str(p))
    fm=text.split('---',2)[1]
    m=re.search(r'^name:\s*["\']?([a-z0-9]+(?:-[a-z0-9]+)*)["\']?\s*$',fm,re.M)
    if not m:raise ValueError('invalid skill name: '+str(p))
    return m.group(1)
def install(source,skill,dest,review):
    root=ROOT/source['checkout']
    if skill not in candidates(source):raise ValueError('source absent, modified, unpinned, or outside allowlist')
    relative=skill.relative_to(root).as_posix()
    if review.get('commit')!=source['commit'] or review.get('path')!=relative or not review.get('license') or not review.get('reviewer') or not review.get('approved_for_local_activation'):raise ValueError('explicit per-skill review required')
    name=skill_name(skill);target=dest/name
    if target.exists():return {'name':name,'status':'SKIPPED_COLLISION','target':str(target)}
    if any(p.is_symlink() for p in skill.rglob('*')):raise ValueError('symlink requires manual installation')
    shutil.copytree(skill,target)
    notice_dir=target/'_upstream_notices';notice_dir.mkdir(exist_ok=True)
    for p in root.iterdir():
        if p.is_file() and not p.is_symlink() and re.match(r'^(LICENSE|LICENCE|NOTICE|COPYING)([.]|$)',p.name,re.I):shutil.copy2(p,notice_dir/p.name)
    (notice_dir/'frontend-master-source.json').write_text(json.dumps({'repository':source['repository'],'commit':source['commit'],'path':relative,'review':review},indent=2),encoding='utf-8')
    return {'name':name,'status':'COPIED_FOR_LOCAL_ACTIVATION','target':str(target)}
def install_snapshot(dest):
    source=ROOT/'vendor-snapshots/anthropic/frontend-design';target=dest/'frontend-design'
    if target.exists():return {'name':'frontend-design','status':'SKIPPED_COLLISION'}
    if not (source/'LICENSE.txt').is_file():raise ValueError('missing license')
    shutil.copytree(source,target)
    return {'name':'frontend-design','status':'COPIED_FOR_LOCAL_ACTIVATION'}
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='action',required=True)
    sub.add_parser('list')
    a=sub.add_parser('install');a.add_argument('--project',required=True);a.add_argument('--agent',choices=AGENTS,default='antigravity');a.add_argument('--source');a.add_argument('--path');a.add_argument('--review-file');a.add_argument('--anthropic-snapshot',action='store_true')
    a=p.parse_args()
    if a.action=='list':
        for s in LOCK['sources']:
            paths=candidates(s)
            print(s['id'],f'{len(paths)} candidate directories',s['license'])
            for q in paths:print(' ',q.relative_to(ROOT/s['checkout']).as_posix())
        return
    dest=Path(a.project).expanduser().resolve()/AGENTS[a.agent]
    if Path(a.project).expanduser().resolve()==ROOT:raise SystemExit('Use a target project; keep the canonical toolkit inventory unchanged.')
    dest.mkdir(parents=True,exist_ok=True)
    if a.anthropic_snapshot:
        if a.source or a.path or a.review_file:raise SystemExit('Choose snapshot or reviewed source, not both')
        result=install_snapshot(dest)
    else:
        if not (a.source and a.path and a.review_file):raise SystemExit('Provide --source --path --review-file')
        s=next((s for s in LOCK['sources'] if s['id']==a.source),None)
        if not s:raise SystemExit('Unknown source')
        q=(ROOT/s['checkout']/a.path).resolve()
        review=json.loads(Path(a.review_file).read_text(encoding='utf-8'))
        result=install(s,q,dest,review)
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
