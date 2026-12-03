# SKILL COMPATIBILITY MATRIX

Generated from `reports/global-review.local.json` + `reports/vendor-scan.local.json` + `reports/skill-validation.local.json`. Read-only review; **no vendor script executed**. Verified: `agy` v1.5.22 discovers installed skills (`agy -p /skills`, `reports/mcp-tests/antigravity-skills-discovery.txt`).

## Status vocabulary

- **DOWNLOADED**: pinned in `vendor/` at exact commit (or `vendor-snapshots/anthropic/frontend-design`); not implies approval.
- **REVIEWED**: read-only review: SKILL.md + inventory + references/scripts/databases/dependencies scan + license + safety scan. Reviewed != tested. NOT a claim every data row was read.
- **INSTALLED**: `approved_for_local_activation=true` + copied to `~/.gemini/config/skills/<name>` (COPIED_FOR_LOCAL_ACTIVATION); originals/vendor preserved; `_upstream_notices` added.
- **DISCOVERED**: present at documented global path + valid SKILL.md + `agy /skills` lists it. Not all skills verified end-to-end in a live agent run.
- **TESTED**: concrete executed checks recorded. See per-skill note + `reports/UI_UX_PRO_MAX_TEST_REPORT.md`, `reports/mcp-tests/`, vendor unit tests. NOT claimed for skills marked not tested.
- **BLOCKED**: cannot be used/tested here (auth/tool/license/name-conflict/unsafe-unpinned-script). See note.

## 69 external vendor candidates

| # | name | source | license | DOWNLOADED | REVIEWED | INSTALLED | DISCOVERED | TESTED | BLOCKED / capability notes |
|---|------|--------|---------|-----------|----------|-----------|------------|--------|---------------------------|
| 1 | `brand-guidelines` | anthropic-frontend-design | Apache-2.0 | yes | yes | yes | yes | no |  |
| 2 | `canvas-design` | anthropic-frontend-design | Apache-2.0 | yes | yes | yes | yes | no |  |
| 3 | `frontend-design` | anthropic-frontend-design | Apache-2.0 | yes | yes | no | no | no | NOT_APPROVED; Name collision with pinned Anthropic snapshot frontend-design and existing global frontend-design; identical pinned content; activate via --anthropic-snapshot instead. Reviewed; not approved in review file (see SKILL_CONFLICT_REPORT). |
| 4 | `theme-factory` | anthropic-frontend-design | Apache-2.0 | yes | yes | yes | yes | no |  |
| 5 | `web-artifacts-builder` | anthropic-frontend-design | Apache-2.0 | yes | yes | yes | yes | no | reviewed; scripts NOT executed (unpinned `pnpm/npm`, `npm install -g pnpm`, `rm -rf`); needs bash+Node+network; Claude-artifacts oriented. 2 script(s) |
| 6 | `webapp-testing` | anthropic-frontend-design | Apache-2.0 | yes | yes | yes | yes | no | needs Python Playwright + chromium; not executed; Playwright available. 4 script(s) |
| 7 | `banner-design` | ui-ux-pro-max | MIT | yes | yes | yes | yes | no |  |
| 8 | `brand` | ui-ux-pro-max | MIT | yes | yes | yes | yes | no | 5 script(s); struct-issues |
| 9 | `design` | ui-ux-pro-max | MIT | yes | yes | yes | yes | no | 14 script(s); struct-issues |
| 10 | `design-system` | ui-ux-pro-max | MIT | yes | yes | yes | yes | no | 12 script(s); struct-issues |
| 11 | `ui-styling` | ui-ux-pro-max | MIT | yes | yes | yes | yes | no | 4 script(s); deps:scripts/requirements.txt,scripts/tests/requirements.txt; struct-issues |
| 12 | `ui-ux-pro-max` | ui-ux-pro-max | MIT | yes | yes | yes | yes | yes | PHASE-4 TESTED: 252 vendor unit tests + search/domains/stacks + design-system + tokens + persist + preview + RTL; offline; Python3 stdlib. 30 script(s) |
| 13 | `frontend-app-builder` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no | Codex-specific (Image Gen + view_image + Browser plugin); full fidelity not achievable in Antigravity; not executed. |
| 14 | `frontend-testing-debugging` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no | needs Browser plugin (Codex) else Playwright; we have Playwright MCP; not executed. |
| 15 | `react-best-practices` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 16 | `shadcn` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no | reviewed; `npx shadcn@latest` UNPINNED inside skill (not executed); we ship shadcn@4.23.1 + shadcn MCP. |
| 17 | `stripe-best-practices` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no | doc-only; needs Stripe keys + CLI for real integration; not tested. |
| 18 | `supabase-postgres-best-practices` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no | doc-only; references missing `references/schema-partial-indexes.md` upstream; not tested. struct-issues |
| 19 | `accessibility-and-inclusive-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 20 | `canvas2d-data-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 21 | `d3-data-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 22 | `dashboards-and-real-time-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 23 | `data-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | no | no | no | NOT_APPROVED; Name collision with original .agents/skills/data-visualization; install would skip; proposed alias data-visualization-openai requires explicit user approval. Reviewed; not approved. |
| 24 | `gantt-chart-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 25 | `geospatial-and-cartographic-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 26 | `grammar-of-graphics-and-declarative-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 27 | `node-link-and-diagram-layout` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 28 | `react-and-nextjs-data-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 29 | `reports-pdfs-and-slide-automation` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 30 | `scrollytelling-and-parallax-data-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 31 | `statistical-and-uncertainty-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 32 | `testing-data-visualizations` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 33 | `threejs-data-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 34 | `typescript-data-visualization-engineering` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 35 | `uml-and-software-architecture-visualization` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 36 | `visualization-strategy-and-critique` | openai-frontend-app-builder | MIT(plugin) | yes | yes | yes | yes | no |  |
| 37 | `impeccable` | impeccable | Apache-2.0 | yes | yes | yes | yes | no | structure+references validated; CLI runtime NOT executed (self-downloading binary); hardcoded `.agents/skills/impeccable` paths; hooks/pin/doctor not run; Apache-2.0+NOTICE. 6 script(s) |
| 38 | `vercel-composition-patterns` | vercel-agent-skills | MIT | yes | yes | yes | yes | no |  |
| 39 | `vercel-react-best-practices` | vercel-agent-skills | MIT | yes | yes | yes | yes | no |  |
| 40 | `vercel-react-native-skills` | vercel-agent-skills | MIT | yes | yes | yes | yes | no |  |
| 41 | `vercel-react-view-transitions` | vercel-agent-skills | MIT | yes | yes | yes | yes | no |  |
| 42 | `vercel-optimize` | vercel-agent-skills | MIT | yes | yes | yes | yes | no | needs Vercel token + `vercel` CLI + network; not tested; reads env auth. 90 script(s) |
| 43 | `web-design-guidelines` | vercel-agent-skills | MIT | yes | yes | yes | yes | no |  |
| 44 | `animate` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 45 | `animation-performance` | emil-design-engineering | MIT | yes | yes | no | no | no | NOT_APPROVED; Name collision with original .agents/skills/animation-performance; install would skip; proposed alias animation-performance-emil requires explicit user approval. Reviewed; not approved. |
| 46 | `animation-vocabulary` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 47 | `apple-design` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 48 | `ask-sonner` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 49 | `break-ui` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 50 | `choreograph` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 51 | `emil-design-eng` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 52 | `find-animation-opportunities` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 53 | `fix-layout-shift` | emil-design-engineering | MIT | yes | yes | yes | yes | no | needs Playwright + browser + video; not executed. 1 script(s) |
| 54 | `gestures` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 55 | `improve-animations` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 56 | `learn-taste` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 57 | `pick-ui-library` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 58 | `prototype` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 59 | `remove-animations` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 60 | `review-animations` | emil-design-engineering | MIT | yes | yes | yes | yes | no |  |
| 61 | `figma` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; Figma Developer Terms (Beta), not permissive OSS; requires Figma MCP + authentication; cannot test. Reviewed; not approved for activation/redistribution; kept pinned in vendor. |
| 62 | `figma-create-design-system-rules` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; Figma Developer Terms (Beta); requires Figma MCP + write access + auth; cannot test. Reviewed; not approved; kept pinned in vendor. 1 script(s) |
| 63 | `figma-generate-design` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; Figma Developer Terms (Beta); requires Figma MCP + write access + auth; cannot test. Reviewed; not approved; kept pinned in vendor. |
| 64 | `figma-generate-library` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; Figma Developer Terms (Beta); requires Figma MCP + write access + auth; cannot test. Reviewed; not approved; kept pinned in vendor. 9 script(s) |
| 65 | `figma-implement-design` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; Figma Developer Terms (Beta); requires Figma MCP + auth; cannot test. Reviewed; not approved; kept pinned in vendor. |
| 66 | `playwright` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | yes | yes | no | needs `playwright-cli` (bundled wrapper uses unpinned `npx @playwright/cli`, NOT executed); prefer @playwright/mcp; not tested. 1 script(s) |
| 67 | `playwright-interactive` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; Requires Codex js_repl persistent-REPL tool (unavailable in Antigravity); use @playwright/mcp or openai playwright instead. Reviewed; not approved. |
| 68 | `screenshot` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; OS-level desktop capture (privacy); needs OS screenshot tooling; cannot test without capturing user screen; prefer Playwright/@playwright/mcp element capture. Reviewed; not approved. 3 script(s) |
| 69 | `imagegen` | openai-skills | Apache-2.0/FigmaTerms | yes | yes | no | no | no | NOT_APPROVED; Requires Codex built-in image_gen tool (unavailable in Antigravity) or OPENAI_API_KEY + image API CLI (secret; cannot test). Reviewed; not approved for local activation in this environment. 1 script(s) |

## 77 original frontend-master skills

All 77 in `.agents/skills/`, registered in `SKILLS_REGISTRY.json`, **REVIEWED by project** (pass `check_integrity`, `original_skills()` name==folder, no symlinks; 9 unit tests OK; `agy /skills` discovers), **INSTALLED** to global (SKIPPED_EXISTING/not overwritten), **DISCOVERED**. TESTED = repo test-suite + per-skill `tests` references; not every skill executed. Categories: design/engineering/motion/orchestration/qa/rtl/ux. `frontend-master-orchestrator` enhanced (phase-7). `frontend-design-master`, `data-visualization`, `animation-performance` remain; conflicts NOT replaced.

| name | category | status |
|------|----------|--------|
| `accessibility-engineering` | qa | CREATED |
| `admin-panel-design` | ux | CREATED |
| `advanced-animations` | motion | CREATED |
| `ai-chat-interface-design` | ux | CREATED |
| `animation-performance` | motion | CREATED |
| `anti-generic-ai-design` | design | CREATED |
| `api-integration` | engineering | CREATED |
| `arabic-rtl-design` | rtl | CREATED |
| `arabic-typography` | rtl | CREATED |
| `art-direction` | design | CREATED |
| `bidirectional-layout` | rtl | CREATED |
| `browser-compatibility` | engineering | CREATED |
| `browser-testing` | qa | CREATED |
| `bundle-optimization` | engineering | CREATED |
| `color-system-design` | design | CREATED |
| `component-architecture` | engineering | CREATED |
| `component-testing` | qa | CREATED |
| `creative-direction` | design | CREATED |
| `css-architecture` | engineering | CREATED |
| `dashboard-design` | ux | CREATED |
| `data-visualization` | ux | CREATED |
| `design-critique` | design | CREATED |
| `design-system-architect` | design | CREATED |
| `design-system-audit` | qa | CREATED |
| `design-token-engineering` | design | CREATED |
| `ecommerce-design` | ux | CREATED |
| `empty-state-design` | ux | CREATED |
| `error-state-design` | ux | CREATED |
| `form-design` | ux | CREATED |
| `frontend-design-master` | design | CREATED |
| `frontend-final-acceptance` | qa | CREATED |
| `frontend-performance` | engineering | CREATED |
| `frontend-security` | engineering | CREATED |
| `gesture-design` | motion | CREATED |
| `iconography-and-illustration` | design | CREATED |
| `information-architecture` | ux | CREATED |
| `interaction-design` | ux | CREATED |
| `internationalization-testing` | rtl | CREATED |
| `landing-page-design` | ux | CREATED |
| `layout-and-composition` | design | CREATED |
| `lighthouse-audit` | qa | CREATED |
| `loading-state-design` | ux | CREATED |
| `localization-engineering` | rtl | CREATED |
| `micro-interactions` | motion | CREATED |
| `mobile-first-design` | engineering | CREATED |
| `motion-design` | motion | CREATED |
| `multilingual-interface-design` | rtl | CREATED |
| `navigation-design` | ux | CREATED |
| `nextjs-architecture` | engineering | CREATED |
| `onboarding-design` | ux | CREATED |
| `page-transitions` | motion | CREATED |
| `performance-audit` | qa | CREATED |
| `playwright-testing` | qa | CREATED |
| `premium-interface-design` | design | CREATED |
| `production-readiness` | engineering | CREATED |
| `react-architecture` | engineering | CREATED |
| `reduced-motion-accessibility` | motion | CREATED |
| `responsive-design` | engineering | CREATED |
| `responsive-testing` | qa | CREATED |
| `reusable-component-design` | engineering | CREATED |
| `saas-product-design` | ux | CREATED |
| `senior-frontend-engineering` | engineering | CREATED |
| `state-management` | engineering | CREATED |
| `tailwind-engineering` | engineering | CREATED |
| `typescript-best-practices` | engineering | CREATED |
| `typography-master` | design | CREATED |
| `ui-quality-audit` | qa | CREATED |
| `ui-ux-research` | ux | CREATED |
| `usability-engineering` | ux | CREATED |
| `user-journey-design` | ux | CREATED |
| `visual-hierarchy` | design | CREATED |
| `visual-identity` | design | CREATED |
| `visual-polish` | design | CREATED |
| `visual-testing` | qa | CREATED |
| `wcag-audit` | qa | CREATED |
| `frontend-master-orchestrator` | orchestration | CREATED |
| `skill-conflict-resolver` | orchestration | CREATED |
