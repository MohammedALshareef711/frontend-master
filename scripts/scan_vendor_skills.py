#!/usr/bin/env python3
"""Read-only scanner for reviewing vendor skill candidates.

Produces a structured inventory per candidate: SKILL.md metadata, reference
files, scripts, data/database files, dependency manifests, license files and
flagged dangerous patterns. It never executes any vendor code.
"""
import json
import re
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

SCRIPT_EXTS = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".ps1", ".bat", ".cmd", ".rb", ".pl"}
DATA_EXTS = {".csv", ".tsv", ".jsonl", ".ndjson", ".sqlite", ".sqlite3", ".db", ".sql", ".parquet"}
MANIFEST_NAMES = {
    "package.json", "package-lock.json", "requirements.txt", "pyproject.toml", "setup.py", "setup.cfg",
    "Pipfile", "poetry.lock", "uv.lock", "Cargo.toml", "Cargo.lock", "Gemfile", "composer.json",
    "go.mod", "go.sum", "bun.lock", "pnpm-lock.yaml", "yarn.lock",
}
LICENSE_PREFIXES = ("license", "licence", "copying", "notice")
TEXT_EXTS = {".md", ".txt", ".json", ".yaml", ".yml", ".js", ".mjs", ".cjs", ".ts", ".py", ".sh", ".bash",
             ".ps1", ".bat", ".cmd", ".html", ".css", ".svg", ".xml", ".toml", ".csv", ".sql", ""}

DANGER_PATTERNS = [
    ("pipe_to_shell", re.compile(r"(curl|wget|iwr|Invoke-WebRequest)[^\n|;]*\|\s*(sudo\s+)?(sh|bash|zsh|iex|Invoke-Expression|powershell)", re.I)),
    ("invoke_expression", re.compile(r"\b(Invoke-Expression|\biex\b|eval\s*\()", re.I)),
    ("rm_rf_root", re.compile(r"\brm\s+(-[a-zA-Z]*r[a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*r)\s+(/|~|\$HOME|C:\\|\.\.)", re.I)),
    ("sudo", re.compile(r"\bsudo\b")),
    ("read_env_secrets", re.compile(r"(\.env\b|process\.env|os\.environ|getenv|Get-ChildItem\s+env:)", re.I)),
    ("write_home_global", re.compile(r"(\.gemini|\.claude|\.agents|\.cursor|~/|\$HOME|%USERPROFILE%|APPDATA)", re.I)),
    ("network_fetch", re.compile(r"(https?://|fetch\(|axios|requests\.(get|post)|urllib|http\.client|Invoke-RestMethod)", re.I)),
    ("package_install", re.compile(r"\b(npm|npx|pnpm|yarn|bun)\s+(i|install|add|x)\b|\bpip\s+install\b|\bpipx\b|\buv\s+(pip|add|x)\b|\bnpx\b", re.I)),
    ("chmod", re.compile(r"\bchmod\b|\bSet-ExecutionPolicy\b", re.I)),
    ("exfiltration_hint", re.compile(r"(api[_-]?key|secret|token|password|credential)", re.I)),
]

LICENSE_MARKERS = {
    "Apache-2.0": re.compile(r"Apache License,?\s*(Version)?\s*2\.0|Apache-2\.0", re.I),
    "MIT": re.compile(r"\bMIT License\b|\bMIT\b.*Permission is hereby granted", re.I | re.S),
    "BSD": re.compile(r"BSD \d-Clause|Redistribution and use", re.I),
    "CC0": re.compile(r"CC0|Creative Commons Zero", re.I),
    "CC-BY": re.compile(r"Creative Commons Attribution", re.I),
    "GPL": re.compile(r"GNU General Public License|\bGPL", re.I),
    "OFL": re.compile(r"SIL Open Font License|OFL", re.I),
    "Proprietary": re.compile(r"proprietary|all rights reserved", re.I),
}


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except (UnicodeDecodeError, OSError):
        try:
            return path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return ""


def frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    fm = {}
    for line in parts[1].splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return fm


def scan_candidate(folder: Path) -> dict:
    files = sorted(p for p in folder.rglob("*") if p.is_file())
    symlinks = sorted(str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_symlink())
    skill_md = folder / "SKILL.md"
    skill_text = read_text(skill_md)
    fm = frontmatter(skill_text)
    scripts, data_files, manifests, licenses, references = [], [], [], [], []
    flags = {name: [] for name, _ in DANGER_PATTERNS}
    total_bytes = 0
    for p in files:
        rel = p.relative_to(folder).as_posix()
        try:
            total_bytes += p.stat().st_size
        except OSError:
            pass
        low = p.name.lower()
        if p.suffix.lower() in SCRIPT_EXTS:
            scripts.append(rel)
        if p.suffix.lower() in DATA_EXTS or p.suffix.lower() == ".json" and "data" in rel.lower():
            data_files.append(rel)
        if p.name in MANIFEST_NAMES:
            manifests.append(rel)
        if any(low.startswith(pre) for pre in LICENSE_PREFIXES):
            text = read_text(p)
            lic = [name for name, pat in LICENSE_MARKERS.items() if pat.search(text[:20000])]
            licenses.append({"file": rel, "detected": lic or ["UNKNOWN"], "size": p.stat().st_size})
        if p != skill_md:
            references.append(rel)
        if p.suffix.lower() in TEXT_EXTS or p.suffix == "":
            text = read_text(p)
            for name, pat in DANGER_PATTERNS:
                if pat.search(text):
                    flags[name].append(rel)
    return {
        "folder": folder.as_posix(),
        "name": fm.get("name"),
        "description": fm.get("description", ""),
        "licenseFrontmatter": fm.get("license"),
        "allowedToolsFrontmatter": fm.get("allowed-tools") or fm.get("allowedTools"),
        "skillMdBytes": len(skill_text.encode("utf-8")),
        "totalBytes": total_bytes,
        "fileCount": len(files),
        "references": references,
        "scripts": scripts,
        "dataFiles": data_files,
        "dependencyManifests": manifests,
        "licenseFiles": licenses,
        "symlinks": symlinks,
        "flags": {k: v for k, v in flags.items() if v},
    }


def main():
    review_path = ROOT / "reports" / "global-review.local.json"
    review = json.loads(review_path.read_text(encoding="utf-8"))
    out = []
    for row in review["skills"]:
        root = ROOT / CHECKOUTS[row["source"]]
        folder = (root / row["path"]).resolve()
        info = scan_candidate(folder)
        info.update({
            "source": row["source"],
            "commit": row["commit"],
            "path": row["path"],
            "licenseHint": row["licenseHint"],
            "conflictsWithOriginal": row["conflictsWithOriginal"],
            "existingGlobalFolder": row["existingGlobalFolder"],
            "externalNameCount": row["externalNameCount"],
        })
        out.append(info)
    result = {"scanned": len(out), "skills": out}
    dest = ROOT / "reports" / "vendor-scan.local.json"
    dest.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("scanned", len(out), "->", dest)
    # summary
    n_scripts = sum(1 for s in out if s["scripts"])
    n_data = sum(1 for s in out if s["dataFiles"])
    n_manifests = sum(1 for s in out if s["dependencyManifests"])
    n_licenses = sum(1 for s in out if s["licenseFiles"])
    n_flags = sum(1 for s in out if s["flags"])
    print(f"with scripts={n_scripts} with data={n_data} with manifests={n_manifests} with license={n_licenses} with flags={n_flags}")
    flagged = [s["name"] for s in out if s["flags"]]
    print("flagged:", flagged)


if __name__ == "__main__":
    main()
