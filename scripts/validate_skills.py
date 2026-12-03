#!/usr/bin/env python3
"""Read-only structural validation of skill folders.

Checks: SKILL.md present + valid frontmatter + name match + description +
no symlinks + referenced relative files (markdown links / `scripts/...`,
`references/...`, `rules/...`, `reference/...`, `themes/...`, `data/...`,
`templates/...` mentions) exist. Never executes anything.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKOUTS = {
    "anthropic-frontend-design": "vendor/anthropic-frontend-design",
    "ui-ux-pro-max": "vendor/ui-ux-pro-max",
    "openai-frontend-app-builder": "vendor/openai-frontend-app-builder",
    "impeccable": "vendor/impeccable",
    "vercel-agent-skills": "vendor/vercel-agent-skills",
    "emil-design-engineering": "vendor/emil-design-engineering",
    "openai-skills": "vendor/openai-skills",
}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
PATH_RE = re.compile(r"(?<![\w/])((?:scripts|references|reference|rules|themes|data|templates|assets|agents|examples|libraries)/[\w./-]+\.(?:md|py|cjs|mjs|json|js|ts|sh|ps1|csv|ya?ml|txt|png|pdf|svg|tar\.gz|swift))", re.I)


OUTPUT_OK = {"assets/design-tokens.json", "assets/design-tokens.css", "assets/design-tokens.js",
             "docs/brand-guidelines.md", "src", "src/",
             "references/DESIGN.md", "references/SKILLS_REGISTRY.json",
             ".agents/mcp_config.json", "agents/mcp_config.json", "~/.gemini/config/mcp_config.json"}


def valid_name(n: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", n or ""))


def validate(folder: Path) -> dict:
    issues = []
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return {"ok": False, "issues": ["missing SKILL.md"]}
    text = skill_md.read_text(encoding="utf-8-sig")
    if not text.startswith("---"):
        issues.append("missing frontmatter")
        fm = {}
    else:
        parts = text.split("---", 2)
        fm_block = parts[1]
        fm = {}
        lines = fm_block.splitlines()
        for idx, line in enumerate(lines):
            m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
            if not m:
                continue
            key, val = m.group(1), m.group(2).strip().strip('"').strip("'")
            if val in ("", ">", "|", ">-", "|-", ">+", "|+"):
                # gather indented continuation lines (YAML block/folded scalar)
                cont = []
                for nxt in lines[idx + 1:]:
                    if nxt.strip() and not re.match(r"^[A-Za-z0-9_-]+:", nxt) and nxt[:1] in (" ", "\t"):
                        cont.append(nxt.strip())
                    elif not nxt.strip():
                        continue
                    else:
                        break
                val = " ".join(cont)
            fm[key] = val
        body = parts[2] if len(parts) > 2 else ""
    name = fm.get("name", "")
    if not valid_name(name):
        issues.append("invalid name: " + repr(name))
    if not fm.get("description"):
        issues.append("missing description")
    if any(p.is_symlink() for p in folder.rglob("*")):
        issues.append("contains symlinks")
    # referenced files
    referenced = set()
    for m in LINK_RE.finditer(text):
        referenced.add(m.group(1))
    for m in PATH_RE.finditer(text):
        referenced.add(m.group(1))
    missing = []
    for ref in sorted(referenced):
        ref_clean = ref.split("#", 1)[0].split(" ", 1)[0]
        if not ref_clean or "://" in ref_clean or ref_clean.startswith("#") or ref_clean.startswith("$"):
            continue
        if ref_clean.startswith("<"):
            continue
        if ref_clean.endswith("/"):
            continue
        # project-root-relative OUTPUTS produced by scripts, not missing skill files
        # (skills say scripts read/write project files relative to project root).
        if ref_clean in OUTPUT_OK or ref_clean.startswith("assets/") or ref_clean.startswith("docs/"):
            continue
        target = (folder / ref_clean).resolve()
        try:
            target.relative_to(folder.resolve())
        except ValueError:
            continue
        if not (target.exists() or (folder / ref_clean).exists()):
            missing.append(ref_clean)
    if missing:
        issues.append("missing referenced files: " + ", ".join(missing))
    return {"ok": not issues, "name": name, "issues": issues,
            "hasScripts": (folder / "scripts").is_dir(), "hasReferences": any((folder / d).is_dir() for d in ("references", "reference", "rules"))}


def main():
    review_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "reports" / "global-review.local.json"
    data = json.loads(review_path.read_text(encoding="utf-8"))
    rows = [s for s in data["skills"] if s.get("approved_for_local_activation")]
    results = []
    for s in rows:
        folder = (ROOT / CHECKOUTS[s["source"]] / s["path"]).resolve()
        r = validate(folder)
        r.update({"name": s["name"], "source": s["source"]})
        results.append(r)
    # also validate the 77 originals
    originals = []
    registry = json.loads((ROOT / "SKILLS_REGISTRY.json").read_text(encoding="utf-8"))
    for item in registry:
        folder = (ROOT / item["path"]).parent
        r = validate(folder)
        r["name"] = item["name"]
        originals.append(r)
    out = {
        "approved_external": {"total": len(results), "ok": sum(1 for r in results if r["ok"]),
                              "results": results},
        "originals": {"total": len(originals), "ok": sum(1 for r in originals if r["ok"]),
                      "results": originals},
    }
    dest = ROOT / "reports" / "skill-validation.local.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("approved external:", out["approved_external"]["ok"], "/", out["approved_external"]["total"])
    print("originals:", out["originals"]["ok"], "/", out["originals"]["total"])
    for r in results + originals:
        if not r["ok"]:
            print("ISSUE", r.get("name"), r["issues"])
    print("->", dest)


if __name__ == "__main__":
    main()
