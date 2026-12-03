# SKILL CONFLICT REPORT — frontend-master

Scope: 77 original `.agents/skills` + 69 pinned vendor externals + global `~/.gemini/config/skills` + my harness.
Policy (AGENTS.md + docs/GLOBAL_SKILLS.ar.md + `global_skills.py`): **never replace or delete an existing skill without explicit user approval**; `install_plan` processes originals first, reserves names, `SKIPPED_EXISTING`/`SKIPPED_NAME_COLLISION`; conflicting externals remain in `vendor/`, not auto-activated; **choose only one external variant per skill name** in the review file. Nothing here was replaced or deleted.

## Requested conflicts (phase-3): frontend-design, data-visualization, animation-performance

### 1. frontend-design

Versions on disk (verified identical SKILL.md sha256 for 3 copies):
- **original** custom `.agents/skills/frontend-design-master` (name `frontend-design-master`; DIFFERENT content; always kept; NOT renamed `frontend-design`).
- **external** `vendor/anthropic-frontend-design/skills/frontend-design` (Apache-2.0 + LICENSE.txt) == `vendor-snapshots/anthropic/frontend-design` == global `~/.gemini/config/skills/frontend-design` (same hash).
- **external** `vendor/anthropic-frontend-design/skills/frontend-design` listed in review as name `frontend-design`.

Current state after install:
- global `frontend-design` = Anthropic snapshot (already present → not overwritten; `SKIPPED_EXISTING`/`SKIPPED_NAME_COLLISION`).
- external `frontend-design` in review file = **NOT approved** (name collision); use `--anthropic-snapshot`.
- original `frontend-design-master` installed separately. No version deleted.

### 2. data-visualization

- **original** `.agents/skills/data-visualization` (name `data-visualization`; RTL/a11y-first; ALWAYS active; NOT replaced; global `data-visualization` = original).
- **external** `vendor/openai-frontend-app-builder/plugins/build-web-data-visualization/skills/data-visualization` (name `data-visualization`; MIT plugin; `conflictsWithOriginal=true`).

Current state: external **NOT approved** (name collision); `SKIPPED_NAME_COLLISION` if attempted. Original still works. Its siblings `d3-data-visualization`, `testing-data-visualizations`, `accessibility-and-inclusive-visualization`, `react-and-nextjs-data-visualization`, `visualization-strategy-and-critique`, etc. ARE approved (distinct names) and complement the original. `web-design-guidelines` etc separate.

### 3. animation-performance

- **original** `.agents/skills/animation-performance` (name `animation-performance`; "Measure animation runtime"; NOT replaced; global = original; `agy /skills` shows original).
- **external** `vendor/emil-design-engineering/skills/animation-performance` (name `animation-performance`; MIT; `conflictsWithOriginal=true`).

Current state: external **NOT approved**; `SKIPPED_NAME_COLLISION`. Original still works. Emil's `animate`, `fix-layout-shift`, `review-animations`, `remove-animations`, `animation-vocabulary`, `apple-design`, `emil-design-eng`, etc. ARE approved (distinct names). `advanced-animations`, `motion-design`, `micro-interactions`, `page-transitions`, `reduced-motion-accessibility` originals separate.

## Other collisions found (not phase-3, informational; nothing changed)

- `react-best-practices` (OpenAI plugin, MIT) vs `vercel-react-best-practices` (Vercel, MIT): **distinct names**; both can be active. Not a collision. Prefer `vercel-react-best-practices` on Vercel; note OpenAI `react-best-practices` name.
- `shadcn` (OpenAI, MIT; runs `npx shadcn@latest` UNPINNED) vs original `shadcn-ui` vs shadcn MCP `shadcn@4.23.1`: **distinct**; `shadcn` approved; prefer original `shadcn-ui` + pinned `shadcn` MCP; NOT auto-running `npx shadcn@latest`.
- `design`, `design-system`, `brand`, `banner-design`, `ui-styling` (UI/UX Pro Max, MIT) vs original `design-*`, `design-system-*`, `visual-identity`, `design-token-engineering`, `typography-master`, `reusable-component-design`: **distinct names**; no collision. UI/UX Pro Max `design` references sibling `../<skill>`; it installs its bundled siblings.
- `figma`, `figma-*` (OpenAI, Figma Developer Terms Beta): NOT approved; no name collision; needs Figma MCP + auth.
- `imagegen` (OpenAI): NOT approved; no collision; needs image tool + key.
- `playwright` (OpenAI, Apache-2.0): no collision with original `playwright-testing`; needs `playwright-cli`; Playwright MCP preferred.
- `animation-performance` external `conflictsWithOriginal=true`, `data-visualization` `conflictsWithOriginal=true`, `frontend-design` `existingGlobalFolder=true`: as above.
- `externalNameCount` = 1 for all 69 (no external-vs-external duplicate names). No symlinks. Original `frontend-master-orchestrator` `references/*` added at install.
- 8 pre-existing user globals `stitch::*` (code-to-design, extract-design-md, extract-static-html, generate-design, manage-design-system, react-components, react-native, upload-to-stitch) + `stitch-loop`: NOT from this repo; NOT touched; NOT counted in 77; name `stitch::x` ≠ folder. Left as-is. `agy /skills` lists them.
- `animation-performance` external NOT active, original active. `data-visualization` external NOT active, original active. `frontend-design` external == snapshot active; original `frontend-design-master` active.

## Proposal to keep BOTH versions (no replacement, no deletion) — requires explicit user approval

Because `global_skills.py` reserves a name once and never overwrites, and `approved_reviews` forbids two variants of one name, both versions can't share a name in the same dir. Options (pick one; nothing executed):

**Option A — namespace alias copy. IMPLEMENTED (user-approved).** Keep `<name>` = original (+ Anthropic `frontend-design` snapshot). Add a SECOND copy under a clearly-suffixed alias `<name>-<source>`, e.g.:
- `frontend-design` (Anthropic, already) + original `frontend-design-master`; alias already effectively present. Add nothing. (No `frontend-design-anthropic` needed.)
- `data-visualization` (original) + `data-visualization-openai` (copy of OpenAI external; **edit only the COPY's `name:` field**, leave source untouched; preserve `_upstream_notices`, MIT plugin attribution, no license-restricted content pushed).
- `animation-performance` (original) + `animation-performance-emil` (copy of Emil external; edit copy `name:`, keep MIT + attribution).

**Implemented** `scripts/make_alias_skill.py`. Created global `~/.gemini/config/skills/data-visualization-openai` + `animation-performance-emil`; edit ONLY copy `name:` + self-references; vendor + originals untouched; `_upstream_notices` + LICENSE/NOTICE preserved; MIT(plugin)/MIT verified; no license-restricted; `data-visualization-openai` adds `_upstream_notices/LICENSE-NOTICE.txt`. **No extra Anthropic frontend-design copy** (already exists). `agy -p /skills` DISCOVERED both. `frontend-master-orchestrator` updated. **counts: 138 system-owned** (77+1+58+2; +16 pre-existing user = 154 total global). `check_integrity` 0; **9 tests OK**; 7/7. NOT pushed restricted; repo `.agents/skills` stays 77 (not added to SKILLS_REGISTRY to keep tests); alias copies global-local.

**Option B — keep separate, orchestrator routes.** Don't create alias copies; `frontend-master-orchestrator` picks original vs external per task (original RTL/a11y + measurement vs Emil compositor budget vs OpenAI viz breadth vs Anthropic direction). Both remain installed under their real names; for `data-visualization`/`animation-performance` externals aren't installed under same name (collision) so "both" = original + read vendor source read-only. Option A is needed for both under agy discovery.

**License/reference constraints respected:** Apache-2.0/MIT kept; `_upstream_notices` + `LICENSE`/`NOTICE` preserved; original SKILL.md + references + rights untouched; vendor source unchanged; **no license-restricted content pushed to GitHub**; Figma-Developer-Terms skills NOT approved/pushed; secrets not added.

## Verification (executed)

- `python scripts/global_skills.py install --anthropic-snapshot --review-file reports/global-review.local.json` → `SKIPPED_EXISTING=78, WOULD_COPY=58`.
- `... --apply` → `SKIPPED_EXISTING=78, COPIED_FOR_LOCAL_ACTIVATION=58`.
- `approved_reviews(...)` → 58 unique names. `check_integrity` → 0 errors. `unittest` → 9 OK. `agy -p /skills` → discovered. No original/vendor file modified; no secret scan hits.
