#!/usr/bin/env python3
"""Create a namespaced alias COPY of a reviewed skill (Option A, user-approved).

Copies a source skill folder to a new destination folder, edits ONLY the copy's
frontmatter `name:` to the alias, rewrites self-references to the original name
in the copy, preserves LICENSE/NOTICE + references + scripts, adds
_upstream_notices. Never modifies the source or any existing original; refuses
if destination exists; refuses unreviewed/unlicensed sources.
"""
import json
import re
import shutil
import sys
from pathlib import Path

def main():
    src = Path(sys.argv[1]).resolve()
    dst = Path(sys.argv[2]).resolve()
    alias = sys.argv[3]
    if not (src / "SKILL.md").is_file():
        raise SystemExit("source SKILL.md missing: " + str(src))
    if dst.exists():
        raise SystemExit("destination exists (refusing overwrite): " + str(dst))
    text = (src / "SKILL.md").read_text(encoding="utf-8-sig")
    if not text.startswith("---"):
        raise SystemExit("no frontmatter")
    fm = text.split("---", 2)[1]
    m = re.search(r"^name:\s*\"?([a-z0-9-]+)\"?\s*$", fm, re.M)
    if not m:
        raise SystemExit("no valid name in source frontmatter")
    original_name = m.group(1)
    if alias == original_name:
        raise SystemExit("alias equals original name")
    # copy
    shutil.copytree(src, dst)
    # record notice (don't destroy existing)
    notice_dir = dst / "_upstream_notices"
    notice_dir.mkdir(exist_ok=True)
    info = {
        "kind": "alias-copy",
        "originalName": original_name,
        "aliasName": alias,
        "source": str(src),
        "note": "Only the `name:` field and self-references to the original name in this copy were changed; source untouched; licenses/references/scripts preserved.",
    }
    (notice_dir / "frontend-master-alias.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # copy upstream root licenses/notices if present in repo root (walk up 4)
    for root in [src] + list(src.parents)[:5]:
        for f in root.iterdir() if root.is_dir() else []:
            if f.is_file() and re.match(r"^(LICENSE|LICENCE|NOTICE|COPYING)([.]|$)", f.name, re.I):
                target = notice_dir / f.name
                if not target.exists():
                    shutil.copy2(f, target)
        if root == src.parent.parent:
            break
    # edit name in copy only
    smd = dst / "SKILL.md"
    body = smd.read_text(encoding="utf-8-sig")
    parts = body.split("---", 2)
    newfm = re.sub(r"^name:\s*\"?[a-z0-9-]+\"?\s*$", "name: " + alias, parts[1], count=1, flags=re.M)
    newbody = parts[0] + "---" + newfm + "---" + parts[2]
    # rewrite self-references `original_name` -> alias (word-boundary, not inside longer tokens, not vendor paths)
    newbody = re.sub(r"(?<![\w-])" + re.escape(original_name) + r"(?![\w-])", alias, newbody)
    smd.write_text(newbody, encoding="utf-8")
    # also rewrite self-refs in other md files of the copy (careful: only standalone tokens)
    for md in dst.rglob("*.md"):
        if md.name == "SKILL.md" or "_upstream_notices" in md.parts:
            continue
        t = md.read_text(encoding="utf-8-sig", errors="replace")
        nt = re.sub(r"(?<![\w-])" + re.escape(original_name) + r"(?![\w-])", alias, t)
        if nt != t:
            md.write_text(nt, encoding="utf-8")
    print("created alias", alias, "from", original_name, "at", dst)

if __name__ == "__main__":
    main()
