#!/usr/bin/env python3
"""Preview/install Antigravity global skills without overwriting existing folders."""
import argparse
import collections
import json
import shutil
from pathlib import Path
import activate_vendor as vendor

ROOT = vendor.ROOT
DEFAULT_DIR = Path.home() / ".gemini" / "config" / "skills"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def exists(path):
    return path.exists() or path.is_symlink()


def original_skills():
    registry = read_json(ROOT / "SKILLS_REGISTRY.json")
    rows = []
    names = set()
    for item in registry:
        path = ROOT / item["path"]
        folder = path.parent
        name = vendor.skill_name(folder)
        if name != item["name"] or name != folder.name or name in names:
            raise ValueError("Original registry/name mismatch: " + str(folder))
        if any(p.is_symlink() for p in folder.rglob("*")):
            raise ValueError("Original skill contains symlinks: " + str(folder))
        names.add(name)
        rows.append((name, folder))
    return rows


def external_inventory(dest):
    original_names = {name for name, _ in original_skills()}
    result = []
    for source in vendor.LOCK["sources"]:
        root = ROOT / source["checkout"]
        candidates = vendor.candidates(source)
        if not candidates:
            print("UNAVAILABLE_OR_DIRTY:", source["id"])
        for folder in candidates:
            relative = folder.relative_to(root).as_posix()
            row = {
                "source": source["id"],
                "commit": source["commit"],
                "path": relative,
                "licenseHint": source["license"],
                "licenseFiles": [p.name for p in folder.iterdir()
                                 if p.is_file() and p.name.lower().startswith(("license", "notice", "copying"))],
                "license": "",
                "reviewer": "",
                "approved_for_local_activation": False,
                "reviewNotes": "",
            }
            try:
                name = vendor.skill_name(folder)
                row["name"] = name
                row["conflictsWithOriginal"] = name in original_names
                row["existingGlobalFolder"] = exists(dest / name)
                row["containsSymlinks"] = any(p.is_symlink() for p in folder.rglob("*"))
            except (ValueError, OSError, UnicodeError) as exc:
                row["name"] = None
                row["problem"] = str(exc)
            result.append(row)
    counts = collections.Counter(row["name"] for row in result if row["name"])
    for row in result:
        row["externalNameCount"] = counts.get(row["name"], 0)
    return result


def write_new(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as handle:
        json.dump(obj, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def approved_reviews(path):
    if path is None:
        return []
    data = read_json(path)
    if not isinstance(data, dict) or not isinstance(data.get("skills"), list):
        raise ValueError("Review manifest must contain a skills list")
    reviewed = []
    seen = set()
    selected_names = set()
    for row in data["skills"]:
        if row.get("approved_for_local_activation") is not True:
            continue
        key = (row.get("source"), row.get("commit"), row.get("path"))
        if key in seen:
            raise ValueError("Duplicate reviewed source/commit/path")
        seen.add(key)
        source = next((s for s in vendor.LOCK["sources"] if s["id"] == row.get("source")), None)
        if not source or row.get("commit") != source["commit"]:
            raise ValueError("Unknown source or commit mismatch: " + str(key))
        if not row.get("license") or not row.get("reviewer") or not row.get("reviewNotes"):
            raise ValueError("Approved skills need license, reviewer and reviewNotes: " + str(key))
        root = ROOT / source["checkout"]
        folder = (root / row["path"]).resolve()
        if folder not in vendor.candidates(source):
            raise ValueError("Unpinned, dirty or non-allowlisted source: " + str(key))
        name = vendor.skill_name(folder)
        if name != row.get("name"):
            raise ValueError("Reviewed name does not match source: " + str(key))
        if name in selected_names:
            raise ValueError("Select only one external variant per skill name: " + name)
        selected_names.add(name)
        reviewed.append((name, source, folder, row))
    return reviewed


def copy_original(folder, target):
    shutil.copytree(folder, target)
    if target.name == "frontend-master-orchestrator":
        ref = target / "references"
        ref.mkdir(exist_ok=True)
        for name in ("SKILLS_REGISTRY.json", "DESIGN.md"):
            path = ref / name
            if not exists(path):
                shutil.copy2(ROOT / name, path)


def install_plan(dest, apply=False, include_snapshot=False, review_file=None):
    originals = original_skills()
    reviews = approved_reviews(review_file)
    plan = [(name, "original", folder, None, None) for name, folder in originals]
    if include_snapshot:
        folder = ROOT / "vendor-snapshots" / "anthropic" / "frontend-design"
        if not (folder / "LICENSE.txt").is_file() or vendor.skill_name(folder) != "frontend-design":
            raise ValueError("Anthropic snapshot not valid")
        plan.append(("frontend-design", "anthropic-snapshot", folder, None, None))
    for name, source, folder, row in reviews:
        plan.append((name, source["id"], folder, source, row))
    if apply:
        dest.mkdir(parents=True, exist_ok=True)
    reserved = set()
    results = []
    for name, origin, folder, source, review in plan:
        target = dest / name
        normalized = name.casefold()
        if normalized in reserved:
            status = "SKIPPED_NAME_COLLISION"
        elif exists(target):
            status = "SKIPPED_EXISTING"
        elif any(p.is_symlink() for p in folder.rglob("*")):
            status = "SKIPPED_SYMLINK_REVIEW"
        elif not apply:
            status = "WOULD_COPY"
        elif source is not None:
            status = vendor.install(source, folder, dest, review)["status"]
        else:
            copy_original(folder, target)
            status = "COPIED_FOR_LOCAL_ACTIVATION"
        reserved.add(normalized)
        results.append({"name": name, "origin": origin, "status": status})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["inventory", "install"])
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_DIR)
    parser.add_argument("--review-out", type=Path)
    parser.add_argument("--review-file", type=Path)
    parser.add_argument("--anthropic-snapshot", action="store_true")
    parser.add_argument("--apply", action="store_true", help="Write to the selected skill directory")
    args = parser.parse_args()
    dest = args.skills_dir.expanduser().resolve()
    # Preserve the canonical checkout and do not write into upstream source folders.
    if dest == ROOT or ROOT in dest.parents:
        parser.error("Use a directory outside the toolkit checkout")
    if args.action == "inventory":
        if args.apply or args.review_file or args.anthropic_snapshot:
            parser.error("Inventory is read-only except for an explicit new --review-out file")
        rows = external_inventory(dest)
        for row in rows:
            print(row["source"], row["name"] or "INVALID_NAME", row["path"],
                  "CUSTOM_COLLISION" if row.get("conflictsWithOriginal") else "",
                  "EXTERNAL_DUPLICATE" if row["externalNameCount"] > 1 else "",
                  "EXISTING_GLOBAL" if row.get("existingGlobalFolder") else "")
        print("External candidates:", len(rows))
        print("Distinct valid external names:", len({r["name"] for r in rows if r["name"]}))
        if args.review_out:
            write_new(args.review_out.expanduser(), {"version": 1, "skills": rows})
            print("Review file created; no approvals granted:", args.review_out)
        return
    if args.review_out:
        parser.error("--review-out is only supported with inventory")
    result = install_plan(dest, args.apply, args.anthropic_snapshot, args.review_file)
    for row in result:
        print(row["status"], row["name"], row["origin"])
    summary = dict(collections.Counter(r["status"] for r in result))
    print(json.dumps({"destination": str(dest), "dryRun": not args.apply,
                      "summary": summary, "hostDiscovery": "NOT_TESTED"}, indent=2))
    if not args.apply:
        print("Preview only. Repeat with --apply when satisfied.")


if __name__ == "__main__":
    main()
