# Routing reference — frontend-master-orchestrator

Load only what the task needs. Prefer installed, reviewed variants. Discover active skills by name. Unknown availability → say so, don't assume. Max a handful at once; read references inside a skill on demand.

## Signal → skills (primary → fallback)

| Task signal | Primary | Fallback |
|---|---|---|
| break down / plan / clarify scope | frontend-master-orchestrator, impeccable(shape) | information-architecture, user-journey-design, ui-ux-pro-max |
| new page / component from scratch | frontend-design-master / frontend-design, ui-ux-pro-max, react-components | impeccable, frontend-app-builder, vercel-composition-patterns |
| visual research / moodboard / references | ui-ux-pro-max, art-direction, brand | canvas-design, visual-hierarchy, Playwright MCP, Chrome DevTools MCP |
| creative direction / "make it distinctive" | creative-direction, art-direction, anti-generic-ai-design | premium-interface-design, frontend-design, impeccable(bolder) |
| "too generic / AI slop" | anti-generic-ai-design, impeccable(critique) | visual-polish, design-critique, ui-ux-pro-max |
| reduce / tone down | impeccable(quieter), remove-animations | distill, visual-polish |
| design system / tokens | design-system-architect, design-token-engineering | manage-design-system, design+design-system, impeccable(extract), shadcn-ui, Figma MCP |
| audit design system | design-system-audit | ui-quality-audit, impeccable(audit) |
| typography / fonts | typography-master, ui-ux-pro-max(typography,google-fonts) | impeccable(typeset), arabic-typography |
| Arabic / RTL | arabic-rtl-design, bidirectional-layout | arabic-typography, multilingual-interface-design, ui-ux-pro-max(--rtl), internationalization-testing |
| architecture / structure | senior-frontend-engineering, component-architecture | css-architecture, state-management, frontend-security |
| React | react-architecture, react-components | vercel-react-best-practices, vercel-composition-patterns, react-best-practices, typescript-best-practices |
| Next.js | nextjs-architecture | vercel-react-best-practices, vercel-optimize, frontend-app-builder, vercel-react-view-transitions |
| shadcn/ui | shadcn-ui, shadcn | ui-styling, design-system, shadcn MCP |
| animation / motion | motion-design, animate | emil-design-eng, choreograph, micro-interactions, advanced-animations, page-transitions |
| performance jank / CLS | animation-performance + animation-performance-emil, fix-layout-shift | vercel-react-best-practices, remove-animations, reduced-motion-accessibility |
| reduce motion / a11y motion | reduced-motion-accessibility, remove-animations | motion-design, animation-performance |
| accessibility | accessibility-engineering, wcag-audit | impeccable(audit/harden), ui-ux-pro-max(ux), accessibility-and-inclusive-visualization |
| testing / QA | component-testing, browser-testing, playwright-testing | playwright, webapp-testing, frontend-testing-debugging, visual-testing, Playwright MCP, Chrome DevTools MCP |
| visual regression / screenshots | visual-testing, visual-polish, Chrome DevTools MCP | playwright-testing, screenshot, impeccable(shot) |
| visual critique | design-critique, ui-quality-audit, impeccable(critique/audit/polish) | visual-polish, review-animations, break-ui |
| data viz | data-visualization (original) + data-visualization-openai + build-web-data-visualization skills | testing-data-visualizations, accessibility-and-inclusive-visualization, visualization-strategy-and-critique |
| animation vocabulary | animation-vocabulary | pick-ui-library |
| choose UI library | pick-ui-library, shadcn-ui | ui-styling, Context7 |
| final acceptance | frontend-final-acceptance, production-readiness | ui-quality-audit, wcag-audit, lighthouse-audit, skill-conflict-resolver |
| Figma | Figma MCP + figma skills (NOT approved; need auth) | code-to-design, extract-design-md, shadcn MCP |
| docs / library APIs | Context7 | web docs |
| GitHub | GitHub MCP (readonly) | gh CLI |
| conflicting skills | skill-conflict-resolver | this table |

## Original 77 (names)

See `SKILLS_REGISTRY.json`. Includes planning/IA, design, tokens, components, motion, a11y, RTL, performance, testing, acceptance, shadcn-ui, react, next, stitch-* helpers, etc.

## Approved external (reviewed; see reports/SKILL_COMPATIBILITY_MATRIX.md; discovery in Antigravity must be verified)

- Anthropic (Apache-2.0): brand-guidelines, canvas-design, theme-factory, web-artifacts-builder, webapp-testing, + frontend-design (snapshot). (`frontend-design` conflict → kept original + snapshot.)
- UI/UX Pro Max (MIT): ui-ux-pro-max, design, design-system, ui-styling, brand, banner-design.
- OpenAI Frontend App Builder (MIT plugin): frontend-app-builder, frontend-testing-debugging, react-best-practices, shadcn, stripe-best-practices, supabase-postgres-best-practices, + build-web-data-visualization skills (see matrix; `data-visualization` conflict NOT approved).
- Impeccable (Apache-2.0): impeccable (+ CLI runtime BLOCKED; not executed).
- Vercel (MIT): vercel-composition-patterns, vercel-react-best-practices, vercel-react-native-skills, vercel-react-view-transitions, vercel-optimize, web-design-guidelines.
- Emil (MIT): animate, animation-vocabulary, apple-design, ask-sonner, break-ui, choreograph, emil-design-eng, find-animation-opportunities, fix-layout-shift, gestures, improve-animations, learn-taste, pick-ui-library, prototype, remove-animations, review-animations, + `animation-performance` conflict NOT approved.
- OpenAI Official (Apache-2.0): playwright. NOT approved: imagegen, playwright-interactive, screenshot, figma-*. (`data-visualization` conflict NOT approved.)

## NOT approved (reviewed; blocked)

imagegen, playwright-interactive, screenshot, figma, figma-create-design-system-rules, figma-generate-design, figma-generate-library, figma-implement-design, `frontend-design`(external dup; snapshot used), `data-visualization`(external dup), `animation-performance`(external dup). Reasons in reports/SKILL_COMPATIBILITY_MATRIX.md.

## MCP order

Context7 for docs; Playwright/Chrome DevTools for verify; shadcn for components; Figma for design (auth); GitHub readonly for repo. Never pass secrets to tools; never store tokens in repo.
