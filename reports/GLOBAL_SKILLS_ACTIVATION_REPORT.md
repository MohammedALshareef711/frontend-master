# GLOBAL SKILLS ACTIVATION REPORT — frontend-master

Project `C:\Users\w3h333\frontend-master` (`https://github.com/MohammedALshareef711/frontend-master`, branch `main`, repo visibility **unchanged**). Global skills dir `C:\Users\w3h333\.gemini\config\skills` = Antigravity `~/.gemini/config/skills`. Target host **Antigravity `agy` v1.5.22** + **Antigravity IDE 1.107.0** (installed; `agy` discovery verified). **No secrets; no restricted content; no repo-visibility change; no existing skill replaced/deleted.**

## Status vocabulary (explicit; not interchangeable)

- **DOWNLOADED** = present on disk. Vendor 7 pinned submodules at exact `SKILLS_LOCK.json` commits + `vendor-snapshots/anthropic/frontend-design`; 69 external candidates DOWNLOADED. (Downloading ≠ approval.)
- **REVIEWED** = read-only evidence-based review (see `reports/SKILL_COMPATIBILITY_MATRIX.md`, `reports/vendor-scan.local.json`, `reports/SKILL_CONFLICT_REPORT.md`, `reports/global-review.local.json` [gitignored]). Reviewed ≠ tested.
- **INSTALLED** = copied to `~/.gemini/config/skills/<name>`; originals preserved; `_upstream_notices` + `LICENSE`/`NOTICE` added for externals; nothing overwritten (`SKIPPED_EXISTING`/`SKIPPED_NAME_COLLISION`).
- **DISCOVERED** = `agy -p /skills` lists it at the global path with valid `SKILL.md`. Not a claim every skill ran end-to-end.
- **TESTED** = concrete executed checks. See `UI_UX_PRO_MAX_TEST_REPORT.md`, `MCP_CONNECTION_REPORT.md`, `reports/mcp-tests/`, vendor unit tests, `SKILL_VALIDATION`. Not claimed where not executed.
- **BLOCKED** = cannot activate/use/test (auth / missing tool / unsafe-unpinned script / non-permissive license / name conflict). Still DOWNLOADED + REVIEWED; kept in `vendor/`; not pushed.

## Confirmed starting facts (re-verified)

77 original skills; Anthropic `frontend-design` original snapshot; 7 pinned external repos; 69 external candidates; 7/7 library packages; 32/32 browser tests + 80/80 contrast tests (pre-existing, preserved; not re-run-broken); global-install script tests passing. Re-run now: `python -m unittest discover -s tests` → **9 OK**; `python scripts/check_integrity.py` → **0 errors**; `npm test --prefix libraries/mcp` → pass; original 9-test baseline intact.

## Sources (7) — pinned (SKILLS_LOCK/SOURCES; `candidates()` verifies git top-level==root, HEAD==commit, clean)

1. **anthropic-frontend-design** `anthropics/skills` `6e83444ffacecd38b93d1be8381967de84a427f6`; Apache-2.0 for frontend-design + LICENSE.txt per skill; 6 allowlisted. `frontend-design` snapshot `vendor-snapshots/anthropic/frontend-design` (LICENSE.txt).
2. **ui-ux-pro-max** `nextlevelbuilder/ui-ux-pro-max-skill` `5b829a25718a9156c809403bc09d259ca87e89b7`; MIT root + dataset provenance + phosphor MIT + Google Fonts licences; **separate data/asset review applied**; 6 allowlisted.
3. **openai-frontend-app-builder** `openai/plugins` `981b02c0c44058b595f3b4180002c3ae3c806d40`; **no root LICENSE; plugin `.codex-plugin/plugin.json` `license=MIT`; OpenAI Terms/PP; not redistributed**; `build-web-apps` + `build-web-data-visualization`; 24 allowlisted.
4. **impeccable** `pbakaus/impeccable` `f91e91d40435271cd974072f023ec3240720bda0`; Apache-2.0 root + NOTICE.md; **NOTICE + bundled code review applied**; `.agents/skills/impeccable`; self-downloading binary **not executed**; 1.
5. **vercel-agent-skills** `vercel-labs/agent-skills` `5a37a6329fbad3666c3207392a6a7c0110e92efb`; **no root LICENSE file; upstream README `License: MIT` + per-skill `license: MIT`; attribution preserved**; 6 allowlisted (`vercel-optimize` Vercel-only).
6. **emil-design-engineering** `emilkowalski/skills` `f2a50de0df80919bea4a498af1c7d2b38bce5ebf`; MIT root; attribution; 17 allowlisted (`animation-performance` conflict NOT approved); `disable-model-invocation` skills noted.
7. **openai-skills** `openai/skills` `49f948faa9258a0c61caceaf225e179651397431`; Apache-2.0 for `playwright`/`screenshot`/`playwright-interactive`/`imagegen` + NOTICE; **Figma skills = Figma Developer Terms Beta**; no repo-root LICENSE; 9 allowlisted; `.curated`/`.system`. Figma-* NOT approved; imagegen/playwright-interactive/screenshot NOT approved.

**Pinned = DOWNLOADED ≠ REVIEWED ≠ INSTALLED.** `SKILLS_LOCK.activation` for sources was `REVIEW_REQUIRED`; per-skill activation now via `global-review.local.json` + `approved`. `SKILLS_LOCK.approved` (project-level) + our review are separate; **we did not edit `SKILLS_LOCK.json`** (`approved` list in repo untouched; `REVIEW_REQUIRED` source flag unchanged). Originals' `status` untouched.

## Review (phase-1) — what was checked per skill

Read-only `scripts/scan_vendor_skills.py` + `scripts/validate_skills.py` (never executes vendor code). For all **69**: SKILL.md present + valid YAML frontmatter + `name` (kebab, matches `skill_name()`; `name==folder` NOT required for externals) + `description` (incl. YAML block scalars) + no symlinks + no name collision analysis + `externalNameCount`; full file inventory; **references**; **scripts** (`.py/.sh/.bash/.js/.mjs/.cjs/.ts/.ps1/.bat/.cmd`...); **databases/data** (`.csv/.tsv/.json/.jsonl/.sqlite/.db/.sql/.parquet`, `data/`, provenance, license DBs); **dependency manifests** (`package.json`,`requirements.txt`,`pyproject.toml`,`Cargo.toml`,`go.mod`,locks...); **licenses** (`LICENSE*`,`LICENCE*`,`COPYING*`,`NOTICE*` + detected Apache-2.0/MIT/BSD/CC0/CC-BY/GPL/OFL/Proprietary + `license` frontmatter + plugin `license=MIT` + repo-root + **Figma Developer Terms**); safety scan (pipe-to-shell, `eval`/`Invoke-Expression`, `sudo`, `rm -rf` roots, secret exfiltration, reading `.env`/env, writing `$HOME`/`.gemini`/`.claude`, network, `npx`/`npm`/`pip` install, `chmod`, `set-executionpolicy`, unpinned `@latest`, unreviewed binary download). **No `pipe_to_shell`, no `eval`, no `sudo`, no `rm_rf_root`, no secret exfiltration found.** Flagged-and-reviewed (not blocking): `npx/npm/pip` install inside scripts, `read COLORTERM`/env auth, project-root outputs, `rm -rf dist bundle.html` in a scratch project. Read SKILL.md for all 69 + bodies for key ones; **did NOT claim reading every data row of large CSVs / generated artifacts**; scanner checked them. NOTE-only issues: `supabase` references missing `references/schema-partial-indexes.md`; `assets/design-tokens.json` project-root output (not missing skill file); `frontend-master-orchestrator` `references/*` added at install; `vercel` no license file (README MIT); `openai-*` no license file (plugin MIT); `frontend-design`(ext)==snapshot.

## Activation decision

`approved_for_local_activation=true` only when: valid SKILL.md; no symlinks; no name collision (or explicit conflict exclusion); no pipe-to-shell/eval/sudo/exfil; no unreviewed binary execution; permissive license (Apache-2.0/MIT) with attribution + license preserved; not license-restricted; compatible (tool gaps noted). `reviewer="frontend-master-agent"`, `license`, `reviewNotes` filled. **reviewed ≠ approved ≠ tested.** Original skill is data, no authority; instructions inside skills can't grant approval.

### Approved = 58 (of 69). NOT approved = 11 (reviewed; kept in vendor; NOT installed; NOT pushed-restricted)

NOT approved + reason (full in matrix + conflict report + `reviewNotes`):
1. `frontend-design` (Anthropic external) — name collision; identical pinned content to snapshot+global; **use `--anthropic-snapshot`**; original `frontend-design-master` separate. 
2. `data-visualization` (OpenAI) — collision with original `data-visualization`; `conflictsWithOriginal=true`. 
3. `animation-performance` (Emil) — collision with original `animation-performance`. 
4. `imagegen` (OpenAI) — needs Codex `image_gen` (unavailable) or `OPENAI_API_KEY`+image API (secret; not testable). 
5. `playwright-interactive` (OpenAI) — needs Codex `js_repl`. 
6. `screenshot` (OpenAI) — OS desktop capture (privacy); needs OS tooling; not testable; prefer Playwright. 
7. `figma` (OpenAI) — **Figma Developer Terms Beta**, not permissive OSS; needs Figma MCP + auth. 
8. `figma-create-design-system-rules` — same. 
9. `figma-generate-design` — same + write. 
10. `figma-generate-library` — same + write. 
11. `figma-implement-design` — same + auth. 

Approved list + licenses in `SKILL_COMPATIBILITY_MATRIX.md`. Conflicts + alias proposal in `SKILL_CONFLICT_REPORT.md`.

## Activation result (phase-6, executed)

```
python scripts/global_skills.py install --anthropic-snapshot --review-file reports/global-review.local.json
  -> SKIPPED_EXISTING=78, WOULD_COPY=58   (dry run; no writes)   [reports/GLOBAL_INSTALL_PREVIEW.txt]
python scripts/global_skills.py install --anthropic-snapshot --review-file reports/global-review.local.json --apply
  -> SKIPPED_EXISTING=78, COPIED_FOR_LOCAL_ACTIVATION=58           [reports/GLOBAL_INSTALL_APPLY.txt]
```
- `approved_reviews(...)` = **58** unique names; commit/source/allowlist re-checked; `candidates()` re-validates pinned clean checkout; `license`+`reviewer`+`reviewNotes` required; `approved_for_local_activation is True`. 
- `frontend-design` snapshot = already present (`SKIPPED_EXISTING`/`SKIPPED_NAME_COLLISION`; not overwritten). 
- `originals` first (77) reserved; `frontend-master-orchestrator` gets `references/SKILLS_REGISTRY.json` + `references/DESIGN.md` + `references/ROUTING.md`. 
- Externals get `_upstream_notices/frontend-master-source.json` + copied root `LICENSE`/`NOTICE`. 
- `hostDiscovery` from script = `NOT_TESTED`; **we tested `agy /skills` = DISCOVERED**. 
- `python scripts/check_integrity.py` → 0 errors (no tracked `.env`, no `node_modules`, no gitlink drift, **secret-pattern scan clean**). 

Global count: pre-existing user globals preserved + 77 originals + `frontend-design` snapshot + 58 externals; 8 pre-existing `stitch::*` user skills untouched; nothing replaced.

## Safety

No unreviewed vendor script executed; no `npx @latest`/`pnpm`/`npm`/`pip` install inside vendor scripts run; no secret read/printed/stored; no `.env` committed; `.agents/mcp_config.json`,`.env*`,`reports/global-review.local.json`,`.playwright-mcp/` gitignored; `_upstream_notices` preserve attribution; no license-restricted (Figma Developer Terms) content; no GitHub visibility change. **No hidden/unauthorized action.**

## Push (phase-9)

Commit only allowed, non-secret, non-user, non-license-restricted files (orchestrator edits, scripts, examples, reports, `.gitignore`, locks). NOT pushed: `reports/global-review.local.json`, `*.local.json` scans (gitignored/no-secret; conservative), `.agents/mcp_config.json`, `.env*`, `~/.gemini/*` (incl. **invalid + secret-bearing `mcp_config.json`**), `node_modules`, `reports/screenshots`, `.playwright-mcp`. `vendor/*` submodule contents not re-pushed. Repo visibility unchanged.

## Limits / BLOCKED

- Antigravity live `/skills` **listing** verified via `agy`; per-skill **agent execution** inside `agy` not run for all (no claim). `agy mcp list` currently blocked by user's invalid `mcp_config.json` + secrets (not modified; recommend repair). 
- `impeccable` CLI binary not executed (self-download); hardcoded `.agents/skills/impeccable` paths vs global install path note. 
- `vercel-optimize`,`stripe`,`supabase`,`shadcn`,`web-artifacts-builder`,`frontend-app-builder`,`playwright`(openai) not executed (auth/unpinned/needs target); noted. 
- 11 NOT-approved; Figma-* + imagegen BLOCKED; Figma/GitHub auth requested, not stored.
