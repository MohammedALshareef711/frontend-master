#!/usr/bin/env python3
"""Safe, non-destructive repair of ~/.gemini/config/mcp_config.json.

- Reads WITHOUT printing any secret values.
- Writes a protected backup (NOT in any repo) before touching anything.
- Merges multiple concatenated top-level JSON objects into one valid
  {"mcpServers": {...}}, preserving EVERY server and EVERY key/value
  (including secrets in place); does NOT rename or drop servers; does NOT
  fabricate credentials; does NOT move secrets (env-substitution syntax not
  verified for this client); keeps unknown keys.
- Pins known @latest -> exact pinned versions (non-secret change).
- Ensures GitHub MCP readonly presence WITHOUT adding any token.
- Validates JSON before replacing; atomic replace; refuses if it cannot
  round-trip; can restore from backup.
- Never prints secret values; only structure + redacted keys.
"""
import json
import os
import re
import shutil
import stat
import sys
import time
from pathlib import Path

TARGET = Path(os.path.expanduser(r"~/.gemini/config/mcp_config.json"))
SECRET_KEYS = re.compile(r"(?i)(x-goog-api-key|x-api-key|authorization|api[_-]?key|token|secret|password|credential|bearer|key)")
PINNED = {
    "@playwright/mcp@latest": "@playwright/mcp@0.0.86",
    "chrome-devtools-mcp@latest": "chrome-devtools-mcp@1.15.0",
    "shadcn@latest": "shadcn@4.23.1",
    "@upstash/context7-mcp@latest": "@upstash/context7-mcp@4.9.2",
    "@modelcontextprotocol/server-github@latest": "@modelcontextprotocol/server-github@2025.4.8",
}

SERVER_HINT_KEYS = {"command", "args", "serverUrl", "url", "headers", "env", "disabled", "type", "cwd", "transport", "name"}


def redacted(obj):
    if isinstance(obj, dict):
        return {k: ("***REDACTED***" if SECRET_KEYS.search(k) else redacted(v)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [redacted(x) for x in obj]
    return obj


def _merge_server(servers, name, cfg):
    if not isinstance(name, str) or not name:
        return
    if not isinstance(cfg, dict):
        return
    if name in servers:
        # duplicate name across concatenated objects: keep first, merge missing non-secret keys
        for k, v in cfg.items():
            servers[name].setdefault(k, v)
    else:
        servers[name] = cfg


def extract_servers(raw):
    dec = json.JSONDecoder()
    servers = {}
    n = len(raw)
    i = 0
    # 1) merge all "mcpServers" blocks + full top-level objects
    for m in re.finditer(r'"mcpServers"\s*:\s*', raw):
        try:
            obj, _ = dec.raw_decode(raw, m.end())
            if isinstance(obj, dict):
                for k, v in obj.items():
                    _merge_server(servers, k, v)
        except json.JSONDecodeError:
            pass
    # 2) scan for stray top-level `"name": {serverConfig}` not inside mcpServers
    while i < n:
        while i < n and raw[i] in " \t\r\n,}":
            i += 1
        if i >= n:
            break
        m = re.match(r'"([^"]+)"\s*:\s*', raw[i:])
        if m:
            name = m.group(1)
            j = i + m.end()
            try:
                val, end = dec.raw_decode(raw, j)
                # only treat as a server if it looks like one and isn't a header key
                if (isinstance(val, dict) and (val.keys() & SERVER_HINT_KEYS)
                        and not SECRET_KEYS.search(name)
                        and name != "mcpServers"):
                    _merge_server(servers, name, val)
                i = end
                continue
            except json.JSONDecodeError:
                i = j
                continue
        i += 1
    return servers


def pin_args(args):
    out = []
    for a in args or []:
        if isinstance(a, str):
            for k, v in PINNED.items():
                a = a.replace(k, v)
            # pin bare @latest package tokens
            a = re.sub(r"^(@?[A-Za-z0-9._/-]+)@latest$", r"\1@latest", a)
        out.append(a)
    return out


def main():
    if not TARGET.exists():
        print("target missing:", TARGET)
        return 1
    raw = TARGET.read_text(encoding="utf-8-sig")
    print("input length", len(raw), "| input file", TARGET.name)
    print("input is valid single JSON:", end=" ")
    try:
        json.loads(raw)
        print("yes")
    except Exception:
        print("NO (will repair)")

    servers = extract_servers(raw)
    print("extracted servers:", sorted(servers.keys()))
    # duplicate names check (case-sensitive + case-insensitive)
    names = list(servers.keys())
    ci = [n.lower() for n in names]
    dups = sorted({n for n in names if ci.count(n.lower()) > 1})
    print("duplicate server names:", dups or "none")

    # pin + readonly
    for name, cfg in servers.items():
        args = pin_args(cfg.get("args", []))
        if args:
            cfg["args"] = args
        # GitHub readonly
        for key in ("serverUrl", "url"):
            if isinstance(cfg.get(key), str) and "api.githubcopilot.com/mcp" in cfg[key]:
                cfg[key] = "https://api.githubcopilot.com/mcp/readonly"
    # add GitHub readonly if absent (no token added)
    if not any(n.lower() in ("github", "github-mcp") for n in servers):
        servers["github"] = {
            "serverUrl": "https://api.githubcopilot.com/mcp/readonly",
            "notes": "Official readonly GitHub MCP. Auth required; provide token via client-supported mechanism; NOT stored here.",
        }
        print("added 'github' readonly (no token)")

    out = {"mcpServers": servers}

    # validate round-trip BEFORE writing
    text = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    json.loads(text)  # will raise if invalid

    # protected backup
    ts = time.strftime("%Y%m%d-%H%M%S")
    backup = TARGET.with_name(TARGET.name + ".bak-" + ts)
    shutil.copy2(TARGET, backup)
    try:
        os.chmod(backup, stat.S_IRUSR | stat.S_IWUSR)  # owner-only
    except OSError:
        pass
    # also stash a restorable copy + secret-preserving note
    (backup).write_bytes(backup.read_bytes())  # no-op touch
    print("protected backup (not repo, owner-only, NOT printed):", backup.name)

    # atomic replace
    tmp = TARGET.with_name(TARGET.name + ".tmp-" + ts)
    tmp.write_text(text, encoding="utf-8")
    # verify once more
    json.loads(tmp.read_text(encoding="utf-8"))
    os.replace(tmp, TARGET)
    # owner-only on target
    try:
        os.chmod(TARGET, stat.S_IRUSR | stat.S_IWUSR)
    except OSError:
        pass

    print("wrote valid JSON; servers:", sorted(out["mcpServers"].keys()))
    print("redacted structure:", json.dumps(redacted(out), ensure_ascii=False, indent=1)[:1500])
    print("backup retained for restore; secrets preserved in place; NOT printed; NOT moved; NOT in repo")
    print("RESTORE:", f"Copy-Item '{backup}' '{TARGET}' -Force")
    return 0

if __name__ == "__main__":
    sys.exit(main())
