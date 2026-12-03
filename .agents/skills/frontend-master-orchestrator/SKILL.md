---
name: frontend-master-orchestrator
description: "Route frontend tasks to minimal specialist skills. Start here for any frontend work. Auto-selects at most a few relevant skills by task type (planning, visual research, UX/UI, creative direction, design systems, typography, frontend architecture, React, Next.js, motion, accessibility, RTL, performance, testing, visual critique, final acceptance); never loads every skill."
---

# Frontend Master Orchestrator

Route frontend tasks to the **minimal** set of specialist skills. Preserve the project's existing architecture, user work and security boundaries. Record which skills were used and why, evidence for acceptance, and limitations. Never report an unexecuted check as a pass.

## 1. Always first

1. Read the target project's `AGENTS.md` and `DESIGN.md` if present; inspect existing stack, components, tokens, tests, and current changes. Do not overwrite user work.
2. If installed globally with no toolkit at project root, consult bundled `references/SKILLS_REGISTRY.json` and `references/DESIGN.md` as starting points only; project rules win. See `references/ROUTING.md`.
3. Consult `SKILLS_REGISTRY.json` (project) or bundled `references/SKILLS_REGISTRY.json`. Registry paths describe the source toolkit; **discover active skills by name through the host**; never assume an upstream skill is available merely because it is downloaded/vendored; never assume it is tested.
4. Default mode: read target project + registry, pick ≤3 initial specialist skills, resolve duplicate names in favor of the installed, reviewed variant.

## 2. Routing (pick minimal; see references/ROUTING.md for full table + aliases)

Choose the smallest set that covers the task. Order: understand → direction → system → implement → verify. Map to these categories; each category names primary + fallback skills; **not all are loaded**.

- **Planning / task breakdown / discovery**: `frontend-master-orchestrator`, `impeccable` (`shape`), `ui-ux-pro-max`, `emil-design-eng`, original `information-architecture`, `user-journey-design`. Ask once if readings diverge; label unknowns.
- **Visual research / inspiration**: `ui-ux-pro-max`, `brand`, `canvas-design`, `art-direction`, `visual-hierarchy`; optional browser research (Playwright MCP / Chrome DevTools MCP); cite sources; never invent product claims.
- **UX / UI**: `ui-ux-pro-max`, `impeccable`, `interaction-design`, `form-design`, `navigation-design`, `usability-engineering`, `empty-state-design`, `loading-state-design`, `error-state-design`. Core quality floor always applies (see §4).
- **Creative Direction**: `creative-direction`, `art-direction`, `anti-generic-ai-design`, `premium-interface-design`, `visual-identity`, `frontend-design` (Anthropic) / `frontend-design-master`, `impeccable` (`bolder`/`quieter`/`overdrive`). Commit to one direction; avoid generic AI defaults; preserve existing identity on refinement.
- **Design Systems**: `design-system-architect`, `design-system-audit`, `design-token-engineering`, `manage-design-system`, `design` + `design-system` (UI/UX Pro Max), `impeccable` (`extract`/`document`), `shadcn-ui`, `shadcn`, Figma MCP for Figma sources. Tokens: primitive→semantic→component; semantic CSS; logical properties.
- **Typography**: `typography-master`, `arabic-typography`, `design` (typeset), `impeccable` (`typeset`), `ui-ux-pro-max` (`typography`/`google-fonts` domains). Real content; no raw hex in components; preserve licenses; check Arabic shaping + bidi.
- **Frontend Architecture**: `frontend-master-orchestrator`, `senior-frontend-engineering`, `component-architecture`, `css-architecture`, `state-management`, `frontend-security`, `api-integration`, `bundle-optimization`. Minimal abstraction; preserve structure; no unrelated refactor.
- **React**: `react-architecture`, `react-components`, `reusable-component-design`, `vercel-react-best-practices`, `vercel-composition-patterns`, `react-best-practices`, `typescript-best-practices`. Follow repo React version.
- **Next.js**: `nextjs-architecture`, `vercel-react-best-practices`, `vercel-optimize`, `vercel-react-view-transitions`, `frontend-app-builder`. Confirm App Router vs Pages, server/client boundaries, RSC; do not assume.
- **Motion**: `motion-design`, `micro-interactions`, `advanced-animations`, `page-transitions`, `gesture-design`, `reduced-motion-accessibility`, plus Emil (`animate`, `choreograph`, `animation-vocabulary`, `apple-design`, `find-animation-opportunities`, `improve-animations`, `review-animations`, `remove-animations`, `fix-layout-shift`, `gestures`, `pick-ui-library`, `prototype`, `learn-taste`, `break-ui`, `ask-sonner`, `emil-design-eng`) and `animation-performance`. Restraint; transform/opacity; `prefers-reduced-motion`; no scattered fades. NOTE conflict (§3).
- **Accessibility**: `accessibility-engineering`, `wcag-audit`, `reduced-motion-accessibility`, `arabic-rtl-design`, `internationalization-testing`, `ui-ux-pro-max` (ux domain), `impeccable` (`audit`/`harden`), `accessibility-and-inclusive-visualization`. WCAG 2.2 AA; keyboard; focus; 4.5:1; test 320/768/1440; reduced motion.
- **RTL / Arabic**: `arabic-rtl-design`, `arabic-typography`, `bidirectional-layout`, `multilingual-interface-design`, `localization-engineering`, `internationalization-testing`, `ui-ux-pro-max --rtl`, `a11y`. Logical CSS props; `dir="rtl"`; no hardcoded LTR; test Arabic real content; icons/charts mirroring.
- **Performance**: `frontend-performance`, `performance-audit`, `bundle-optimization`, `vercel-optimize`, `vercel-react-best-practices`, `impeccable` (`optimize`), `lighthouse-audit`, `fix-layout-shift`. Core Web Vitals; no layout thrashing; measure, don't guess.
- **Testing**: `component-testing`, `browser-testing`, `playwright-testing`, `playwright`, `webapp-testing`, `frontend-testing-debugging`, `visual-testing`, `testing-data-visualizations`, `production-readiness`, `lighthouse-audit`, `wcag-audit`. Real runner + browser; report pending if not run; never fake pass. MCP: Playwright / Chrome DevTools.
- **Visual Critique**: `design-critique`, `visual-polish`, `ui-quality-audit`, `impeccable` (`critique`/`audit`/`polish`), `visualization-strategy-and-critique`, `review-animations`, `break-ui`, `anti-generic-ai-design`, `frontend-design`. Screenshots at real sizes; before/after; honest. MCP: Chrome DevTools screenshot / Playwright snapshot.
- **Final Acceptance**: `frontend-final-acceptance`, `production-readiness`, `frontend-final-acceptance`, `ui-quality-audit`, `wcag-audit`, `lighthouse-audit`, `skill-conflict-resolver`. Evidence-based; explicit pass/fail/pending; no claim without executed check; RTL + a11y explicit; list limitations + which skills used.

## 3. Conflicts (resolve; don't silently replace)

- Duplicate skill names across original + vendor + global: choose installed, reviewed variant; keep both on disk; never delete/replace without user approval.
- `frontend-design`: original `frontend-design-master` vs Anthropic `frontend-design`. Keep both. Use original `frontend-design-master` for toolkit-native workflows; Anthropic `frontend-design` for distinctive standalone direction. Proposed alias `frontend-design-anthropic`. NOT replaced.
- `data-visualization`: original `data-visualization` vs OpenAI `data-visualization`. Keep both. Use original for RTL/a11y-first rules; proposed alias `data-visualization-openai`. NOT replaced. Original still active.
- `animation-performance`: original `animation-performance` vs Emil `animation-performance`. Keep both. Use original for measurement; Emil for compositor budget; proposed alias `animation-performance-emil`. NOT replaced. Original still active. (`advanced-animations`,`motion-design` distinct.)
- `react-best-practices` (OpenAI, MIT) vs `vercel-react-best-practices` (Vercel, MIT): distinct names; both usable; prefer `vercel-react-best-practices` for Vercel stacks. `shadcn` vs `shadcn-ui`: distinct. `design`/`design-system`/`brand` vs `design-system-*`: distinct. `playwright` (OpenAI, needs `playwright-cli`) vs `playwright-testing` + Playwright MCP: prefer MCP. `figma-*` (OpenAI, Figma Developer Terms Beta) NOT approved; use Figma MCP directly. `imagegen`,`playwright-interactive`,`screenshot`: NOT approved; need unavailable tool/auth/privacy.
- Conflicting guidance between skills: prefer project rules > original frontend-master > reviewed external; note the conflict; don't average. `skill-conflict-resolver`.

## 4. Quality floor (always, regardless of which skill)

Responsive down to 320px; visible keyboard focus; `prefers-reduced-motion`; sufficient contrast; semantic HTML; real content; no generic-AI defaults; no unrelated changes; no secrets; no unreviewed scripts; no claiming unexecuted tests pass. Product-specific direction per DESIGN.md.

## 5. MCP (see `config/mcp/`, references; six tools; least privilege; no secrets in repo)

- Playwright MCP `@playwright/mcp@0.0.86`: browser automation, screenshots, snapshots, flows.
- Chrome DevTools MCP `chrome-devtools-mcp@1.15.0`: inspect real Chrome, console, network, perf, a11y; `--no-usage-statistics --no-performance-crux`; not `--allow-unrestricted-paths`; privacy warning.
- shadcn MCP `shadcn@4.23.1 mcp`: shadcn components/registries; needs `components.json`; review before install; pinned (not `npx shadcn@latest`).
- Context7 `@upstash/context7-mcp@4.9.2`: up-to-date library docs; `resolve-library-id` + `query-docs`; optional API key (env, not stored); don't put private data in queries.
- Figma MCP `https://mcp.figma.com/mcp`: Figma design→code; **requires Figma auth**; currently BLOCKED without token; `figma-*` OpenAI skills need it + not approved.
- GitHub MCP `https://api.githubcopilot.com/mcp/readonly` (official readonly) + pinned local `@modelcontextprotocol/server-github@2025.4.8`: repo read; **auth required**; readonly; never store token in repo; no write tools unless explicitly authorized.
- Only enable servers needed; `.agents/mcp_config.json` + `~/.gemini/config/mcp_config.json`; `.env` ignored; `.agents/mcp_config.json` ignored. On Windows `cmd /c npx ...` if `npx` can't launch. Request auth when needed.

## 6. Output

Changed implementation or decision record; skills used (+why +version/origin); evidence per acceptance check; executed vs pending; limitations; no unrelated refactor; no secrets.

## Reference

- https://agentskills.io/
- `references/ROUTING.md`, `references/SKILLS_REGISTRY.json`, `references/DESIGN.md`
