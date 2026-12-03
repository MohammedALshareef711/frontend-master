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

`agy.exe mcp list` **(was failing; now REPAIRED this run, re-tested):** was INVALID JSON + `@latest` + plaintext secrets; now valid single `mcpServers`, pinned, GitHub readonly; protected owner-only backup; **secrets preserved in place NOT printed/NOT moved** (user chose); `agy mcp list` lists 7. See `Phase 3 update`. (Earlier `agy mcp list` failed on invalid JSON; note retained for history.)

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


## Phase 3 update (this run): repair + inside-Antigravity verification

- **User `~/.gemini/config/mcp_config.json` REPAIRED (safe, reversible; not printed; not in repo).** Was INVALID JSON (multiple concatenated top-level objects) + `@latest` + plaintext secrets. `scripts/repair_mcp_config.py`: read w/o printing secrets; protected owner-only backup `mcp_config.json.bak-*`; merge concatenated -> single `{"mcpServers":{...}}`; preserve EVERY server + key/value incl. secrets in place; **no secret moved** (env-substitution `${VAR}` could not be verified against official Antigravity docs; **user chose keep local**); pin `@playwright/mcp@0.0.86`,`chrome-devtools-mcp@1.15.0`,`shadcn@4.23.1`,(+`@upstash/context7-mcp@4.9.2`,`@modelcontextprotocol/server-github@2025.4.8`); GitHub **readonly**; no token added; duplicate-name check (none; case preserved); **validate JSON before atomic replace**; restore path recorded; NOT repo.
- **Inside Antigravity `agy mcp list` (re-tested):** 7 servers `21st`,`Figma`,`chrome-devtools`,`github`,`playwright`,`shadcn`,`stitch`; correct TYPE; pinned; GitHub readonly `https://api.githubcopilot.com/mcp/readonly`; **no secrets printed**; `agy` works despite prior invalid file. `agy mcp add` official `--header`/`--env` documented (not used; no secrets handled).
- **Protocol re-tested independently** (`scripts/mcp_handshake.mjs`,`scripts/mcp_http_probe.mjs`): Playwright 25 + `browser_navigate`; ChromeDevTools 33; shadcn 7; Context7 2 + `resolve-library-id`; GitHub remote readonly 28 + 200; Figma **401**.
- **INSIDE-Antigravity model-driven MCP tool-call BLOCKED 429** (`agy -p`, insufficient AI credits). **Distinguish:** (a) `agy mcp list` config inside agy = OK; (b) protocol handshake outside agy = OK; (c) `agy`-model `tools/call` inside agy = BLOCKED 429; (d) **Figma auth = BLOCKED** (401; OAuth approved by user; cannot complete user's Figma login / cannot trigger Figma OAuth without `agy` model + not printing tokens; no Figma token stored). **Do not claim Figma works.**
- **Figma official OAuth** requested; user approves; least privilege; no token printed/uploaded; no design modification without approval; **can't complete**; Figma MCP `Figma` http enabled in config.
- **Figma re-review (5 skills):** still **NOT approved** (Figma Developer Terms Beta + needs Figma MCP auth); `license` corrected to Figma Developer Terms; source untouched; not pushed restricted.

## Impeccable (phase-5)

Official `impeccable` launcher `.agents/skills/impeccable/scripts/impeccable` + Windows `impeccable.cmd`; engine `VERSION`/`ENGINE_VERSION` **0.1.35**; skill `metadata.version` 4.13.1; **Apache-2.0 + NOTICE.md**; **`engine-checksums.txt` sha256** incl `impeccable-windows-x64.exe`, verified via `certutil`, **fail-closed**, engine-probe handshake, `IMPECCABLE_BIN`, `scripts/fetch-engine.mjs`; `.cmd` Windows; hardcoded `.agents/skills/impeccable` + base-dir fallback; global install `~/.gemini/config/skills/impeccable`. **NOT executed:** no prebuilt engine binary ships; would download once + verify; not running untrusted binary download. Structure + references + commands (`context`,`shot`,`doctor`,`hooks`,`pin`,`foundations`,`init`,`live`,`generate`,`craft`,`shape`,`audit`,`critique`,`polish`,...) reviewed; `impeccable context`/`doctor` **not run**. PHASE-5 runtime **BLOCKED-for-execution**; structure TESTED.
