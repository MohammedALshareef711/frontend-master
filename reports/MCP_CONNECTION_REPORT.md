# MCP CONNECTION REPORT — six tools

Tested on Windows, Node v26.14.0, `@modelcontextprotocol` TS SDK (`@modelcontextprotocol/server` 2.4.0 / `core` 2.4.0 / `node` 2.1.2 in `libraries/mcp`). Protocol probe = custom read-only `scripts/mcp_handshake.mjs` (stdio, JSON-RPC `initialize`→`notifications/initialized`→`tools/list`→optional read `tools/call`) + `scripts/mcp_http_probe.mjs` (Streamable HTTP readonly). **Package presence ≠ MCP handshake** (`libraries/mcp/verify.mjs` only checks presence; our probes test protocol). No secrets stored/printed; tokens read from env at runtime. No write tools called. No unnecessary permissions. Evidence: `reports/mcp-tests/*.json`. Client version: our probe `frontend-master-mcp-probe/0.1.0`, protocolVersion `2024-11-05`. `agy` v1.5.22 + Antigravity IDE 1.107.0 installed.

**Status vocabulary**: DOWNLOADED / REVIEWED / INSTALLED / DISCOVERED / TESTED / BLOCKED.

## Summary

| # | Tool | Official docs | Pinned local version | Auth / permissions | Handshake | Tool discovery | Real call | Status |
|---|------|---------------|----------------------|--------------------|-----------|----------------|-----------|--------|
| 1 | **Playwright MCP** | github.com/microsoft/playwright-mcp | `@playwright/mcp@0.0.86` (node_modules + `npx` pinned) | none for local; not `--dangerously-skip-permissions`; runs headless Chromium | ✅ | ✅ 25 tools | ✅ `browser_navigate about:blank` isError=false | INSTALLED + TESTED |
| 2 | **Chrome DevTools MCP** | github.com/ChromeDevTools/chrome-devtools-mcp | `chrome-devtools-mcp@1.15.0` | none; Chrome/Chromium needed; `--no-usage-statistics --no-performance-crux`; NOT `--allow-unrestricted-paths`; file tools restricted to OS temp unless roots negotiated | ✅ (v1.15.0) | ✅ 33 tools | (handshake+list tested; no sensitive page) | INSTALLED + TESTED |
| 3 | **shadcn MCP** | ui.shadcn.com/docs/mcp | `shadcn@4.23.1 mcp` | none for public registry; private registries need `REGISTRY_TOKEN`/`API_KEY` env in `.env.local` (not committed); review before install; **pinned (we do NOT run `npx shadcn@latest`)** | ✅ (shadcn 1.0.0) | ✅ 7 tools | needs `components.json` in target project; `init_project` etc; not called here | INSTALLED + TESTED |
| 4 | **Context7** | github.com/upstash/context7 | `@upstash/context7-mcp@4.9.2` | optional Context7 API key env (not stored); public docs work without; don't put private data in queries | ✅ (v4.9.2) | ✅ 2 tools `resolve-library-id`,`query-docs` | ✅ `resolve-library-id`→`/reactjs/react.dev` | INSTALLED + TESTED |
| 5 | **Figma MCP** | developers.figma.com/docs/figma-mcp-server/ | official **remote** `https://mcp.figma.com/mcp`; local pinned alternative `figma-developer-mcp@0.13.2` (community, NOT approved); OpenAI `figma-*` skills NOT approved | **requires Figma auth** (PAT `X-Figma-Token` or OAuth); **401 without token**; no secret stored | ❌ 401 | ❌ 0 tools (401) | not called | DOWNLOADED + REVIEWED + **BLOCKED-for-auth** |
| 6 | **GitHub MCP** | github.com/github/github-mcp-server | **official remote readonly `https://api.githubcopilot.com/mcp/readonly`** (tested); official local `github/github-mcp-server` via `ghcr.io/github/github-mcp-server` (Docker, pinned tag); `@modelcontextprotocol/server-github@2025.4.8` tested ad-hoc BUT NOT committed (npm audit 3 high; not github org); `@github/github-mcp-server` NOT on npm | **auth required**; readonly; `gh auth token` passed as `MCP_BEARER_TOKEN`/`GITHUB_PERSONAL_ACCESS_TOKEN` env at runtime; NOT stored; local gh token scope `repo,read:org,workflow,gist`; readonly recommended; no write tools called | ✅ | ✅ remote 28 tools (readonly); local `github-mcp-server@0.6.2` 26 tools | ✅ remote readonly `initialize` 200 | INSTALLED + TESTED (readonly); write tools BLOCKED; local reference NOT committed |

## Pinned versions (libraries/mcp/package.json + package-lock.json)

- `@playwright/mcp` 0.0.86
- `chrome-devtools-mcp` 1.15.0
- `shadcn` 4.23.1
- `@upstash/context7-mcp` 4.9.2
- GitHub official local `github/github-mcp-server` via Docker `ghcr.io/github/github-mcp-server` (pin tag); `@modelcontextprotocol/server-github@2025.4.8` tested ad-hoc NOT committed (npm audit 3 high; not github org; removed; `libraries/mcp` 0 vulnerabilities)
- Figma: official remote `https://mcp.figma.com/mcp` (cannot pin remote; `figma-developer-mcp@0.13.2` community pinned if local needed; NOT approved)
- GitHub official remote readonly `https://api.githubcopilot.com/mcp/readonly` (remote; auth; `github/github-mcp-server` official local via Docker/Go)

**Not using `@latest`** for our pinned servers. (Skills `shadcn` + `web-artifacts-builder` + `playwright` contain unpinned `npx ...@latest` inside; we do NOT execute those; flagged.) `config/mcp/antigravity.example.json` pinned. Project `.agents/mcp_config.json` (gitignored) created; **user `~/.gemini/config/mcp_config.json` NOT modified**.

## `agy mcp` status

**agy model-driven test BLOCKED:** `agy -p "...use skill..."` (`--mode plan`, no edits, scratch project) -> `RESOURCE_EXHAUSTED` 429 **AI credits balance too low**; not a skill defect; **only slash `/skills` discovery tested** (no model turn). `agy models` works; `agy -p /skills` works.

`agy.exe mcp list` currently **fails**: `~/.gemini/config/mcp_config.json` is **INVALID JSON** (multiple concatenated top-level objects) AND contains **plaintext secrets** (`X-Goog-Api-Key`, `x-api-key`) AND uses `@latest`. **We did not print, copy, store, or modify it.** Recommend: backup, rewrite valid single `{"mcpServers":{...}}`, move keys to env, pin versions, set readonly, then `agy mcp list`. Our servers were tested directly regardless. `agy mcp add` not used (would modify user config + need secrets).

**npm audit:** `libraries/mcp` **0 vulnerabilities** (we tested `@modelcontextprotocol/server-github@2025.4.8` ad-hoc, found `npm audit` 3 high + not github org, and **removed it**; GitHub = official remote readonly + official Docker).

## Official docs referenced (not claimed fully read)

- Playwright MCP: https://github.com/microsoft/playwright-mcp
- Chrome DevTools MCP: https://github.com/ChromeDevTools/chrome-devtools-mcp (+ `--no-usage-statistics`,`--no-performance-crux`,`--allow-unrestricted-paths`, roots, privacy warning observed)
- shadcn MCP: https://ui.shadcn.com/docs/mcp (fetched; `npx shadcn@latest mcp` upstream; we pin `shadcn@4.23.1`; `mcp init`; registry auth env; Windows `cmd /c npx`)
- Context7: https://github.com/upstash/context7
- Figma MCP: https://developers.figma.com/docs/figma-mcp-server/ (`https://mcp.figma.com/mcp`; 401 w/o auth; Beta for OpenAI figma skills)
- GitHub MCP: https://github.com/github/github-mcp-server (`https://api.githubcopilot.com/mcp/readonly`; `@modelcontextprotocol/server-github`; Docker `ghcr.io/github/github-mcp-server`; auth; readonly)
- Antigravity MCP: https://antigravity.google/docs/mcp/ (`mcpServers`, `command/args`, `serverUrl`, `disabled`, `cmd /c`, no overwrite, no tokens)
- Antigravity Skills: https://antigravity.google/docs/skills

## Least privilege

Only needed servers; readonly where possible; `disabled` for unauthed (figma/github-local); no `--allow-unrestricted-paths`; no `--allow-...-unrestricted`; no `--dangerously-skip-permissions`; no write tools; `--no-usage-statistics --no-performance-crux`; `.agents/mcp_config.json` + `.env*` + `~/.gemini/config/mcp_config.json` not committed (`.agents/mcp_config.json` gitignored; `.env` gitignored); no secrets in repo; `check_integrity` secret scan clean. No MCP server is granted extra repo/fs access. `.playwright-mcp/` scratch removed + gitignored.

## Windows notes

`cmd /c npx ...` if `npx` can't launch; we invoke `node <pkg>/bin.js` directly (no shell arg concatenation); Chrome at `%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe`; `${FRONTEND_MASTER_ROOT}` placeholder in project config.

## Not executed / BLOCKED

Figma (401 auth); GitHub write tools; shadcn install (needs reviewed `components.json`, would mutate project; not called); Context7 `query-docs` full render not asserted beyond `resolve-library-id`; Chrome DevTools on sensitive page not run; Playwright on untrusted content not run; unpinned `@latest`/`npx --yes` inside vendor skills not executed; `@modelcontextprotocol/server-github` write tools not called.
