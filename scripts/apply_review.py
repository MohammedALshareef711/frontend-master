#!/usr/bin/env python3
"""Populate reports/global-review.local.json with an evidence-based per-skill review.

Reviewer label is a role, not a human. Sets approved_for_local_activation only
for skills that are: valid SKILL.md, no symlinks, no name collision, no
pipe-to-shell / exfiltration / unreviewed binary execution, permissively
licensed (Apache-2.0 / MIT with attribution preserved), and not one of the
documented conflicts. This only marks local activation eligibility; it does
NOT mark a skill as tested.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "reports" / "global-review.local.json"
REVIEWER = "frontend-master-agent"

# source -> license string
SRC_LICENSE = {
    "anthropic-frontend-design": "Apache-2.0 (LICENSE.txt bundled in each skill; attribution preserved; snapshot frontend-design has LICENSE.txt)",
    "ui-ux-pro-max": "MIT (upstream repo-root LICENSE; dataset provenance in data/data-provenance.json; bundled @phosphor-icons/core MIT; Google Fonts licences in data/google-font-licenses.json; separate data/asset review applied)",
    "openai-frontend-app-builder": "MIT (plugin .codex-plugin/plugin.json declares license=MIT; no license file shipped in plugin; OpenAI Terms/PP referenced; not redistributed)",
    "impeccable": "Apache-2.0 (upstream repo-root LICENSE + NOTICE.md; skill dir ships no extra license; attribution preserved; bundled self-downloading binary not executed)",
    "vercel-agent-skills": "MIT (upstream README 'License: MIT' + per-skill license: MIT frontmatter; no license file in pinned checkout; attribution preserved)",
    "emil-design-engineering": "MIT (upstream repo-root LICENSE; attribution preserved)",
    "openai-skills": "Apache-2.0 (LICENSE.txt + NOTICE.txt bundled; see per-skill notes; EXCEPT figma-* = Figma Developer Terms Beta not permissive OSS; imagegen/playwright/screenshot/playwright-interactive Apache-2.0)",
}

OPENAI_PLUGIN = "openai-frontend-app-builder"

# names that are reviewed but NOT approved, with reason
NOT_APPROVED = {
    "frontend-design": "Name collision with pinned Anthropic snapshot frontend-design and existing global frontend-design; identical pinned content; activate via --anthropic-snapshot instead. Reviewed; not approved in review file (see SKILL_CONFLICT_REPORT).",
    "data-visualization": "Name collision with original .agents/skills/data-visualization; install would skip; proposed alias data-visualization-openai requires explicit user approval. Reviewed; not approved.",
    "animation-performance": "Name collision with original .agents/skills/animation-performance; install would skip; proposed alias animation-performance-emil requires explicit user approval. Reviewed; not approved.",
    "imagegen": "Requires Codex built-in image_gen tool (unavailable in Antigravity) or OPENAI_API_KEY + image API CLI (secret; cannot test). Reviewed; not approved for local activation in this environment.",
    "playwright-interactive": "Requires Codex js_repl persistent-REPL tool (unavailable in Antigravity); use @playwright/mcp or openai playwright instead. Reviewed; not approved.",
    "screenshot": "OS-level desktop capture (privacy); needs OS screenshot tooling; cannot test without capturing user screen; prefer Playwright/@playwright/mcp element capture. Reviewed; not approved.",
    "figma": "Figma Developer Terms (Beta), not permissive OSS; requires Figma MCP + authentication; cannot test. Reviewed; not approved for activation/redistribution; kept pinned in vendor.",
    "figma-create-design-system-rules": "Figma Developer Terms (Beta); requires Figma MCP + write access + auth; cannot test. Reviewed; not approved; kept pinned in vendor.",
    "figma-generate-design": "Figma Developer Terms (Beta); requires Figma MCP + write access + auth; cannot test. Reviewed; not approved; kept pinned in vendor.",
    "figma-generate-library": "Figma Developer Terms (Beta); requires Figma MCP + write access + auth; cannot test. Reviewed; not approved; kept pinned in vendor.",
    "figma-implement-design": "Figma Developer Terms (Beta); requires Figma MCP + auth; cannot test. Reviewed; not approved; kept pinned in vendor.",
}

# per-name compatibility / dependency / safety notes (added to reviewNotes)
SPECIFIC = {
    "brand-guidelines": "Applies Anthropic brand identity; only use when Anthropic look-and-feel is wanted; mentions python-pptx for pptx; no scripts bundled.",
    "canvas-design": "Needs a canvas/PDF renderer and downloadable fonts (canvas-fonts); outputs .md/.pdf/.png; Claude-targeted wording; no scripts bundled; verify fonts.",
    "theme-factory": "Reads bundled themes/*.md + theme-showcase.pdf; shows file, asks user; no scripts; preserves license.",
    "web-artifacts-builder": "SAFETY: scripts/init-artifact.sh runs `npm install -g pnpm`, `pnpm create vite` (unpinned latest), `pnpm install`, unpinned `pnpm add`, `npm install`, extracts bundled shadcn-components.tar.gz; bundle-artifact.sh runs `rm -rf dist bundle.html` in target project and `pnpm add`. Requires bash + Node18+ + pnpm + network. NOT executed; reviewed. Claude-artifacts oriented. NOTE: unpinned package fetching inside script conflicts with pinned policy; run only in a scratch dir with user approval.",
    "webapp-testing": "Requires Python + Playwright (chromium) installed; scripts/with_server.py manages dev servers; launches headless chromium; reviewed; not executed. Playwright available in libraries/mcp.",
    "banner-design": "Self-contained; optional browser research + optional image-gen; PNG export needs browser screenshot; no scripts; MIT (frontmatter).",
    "brand": "Node scripts (inject-brand-context.cjs, sync-brand-to-tokens.cjs, validate-asset.cjs, extract-colors.cjs); sync stops on existing tokens, needs --force (explicit); writes project docs/brand-guidelines.md + assets/design-tokens.* relative to project; no network; reviewed. NOTE: sibling `../<skill>` paths assume bundled sub-skills installed alongside (brand/design-system/ui-styling/design).",
    "design": "Router + bundled brand/design-system/ui-styling siblings; Python scripts (logo/cip/icon) use BM25 + optional external image providers Gemini/Atlas Cloud/MuAPI/UberLLM needing GEMINI_API_KEY/MUAPI_API_KEY/UBERLLM_API_KEY; `pip install google-genai pillow`; image-gen subfeatures need keys + network; CORE routing + search.py work offline. NOTE: hardcoded `../<skill>` sibling paths. Partial.",
    "design-system": "Node token scripts (generate-tokens.cjs, validate-tokens.cjs) + Python slide scripts; no network; writes token outputs; reviewed. NOTE: sibling `../<skill>` paths.",
    "ui-styling": "shadcn/ui + Tailwind; scripts shadcn_add.py (invokes shadcn CLI + network + writes components; check existing config; `npx shadcn@latest` unpinned inside skill references!), tailwind_config_gen.py (refuses overwrite unless --force); Python requirements.txt inside scripts (scripts/requirements.txt) needs `pip install`; reviewed; NOT executed.",
    "ui-ux-pro-max": "MIT; Python 3 stdlib only; local CSV data; BM25 search; `--design-system`; `--tokens dtcg|css`; `--persist` writes design-system/<slug>; `--preview`; `--rtl`; 23 stacks; no network. PHASE-4 TESTED. Dataset provenance + licenses in data/.",
    "frontend-app-builder": "Codex-specific: requires Image Gen + `view_image` + Browser plugin/IAB + `request_user_input` + `@imagegen` + `openai-developers:openai-platform-api-key`; hard-stop fidelity workflow. Compatible in spirit; FULL fidelity NOT achievable in Antigravity without image-gen + browser; reviewed; not executed.",
    "frontend-testing-debugging": "Requires Browser plugin (Codex) else Playwright; we have @playwright/mcp + Playwright chromium; not Codex Browser plugin; reviewed.",
    "react-best-practices": "Doc-only; 64 React/Next rules; no scripts; Vercel-derived but name `react-best-practices`; no license file in skill (plugin MIT).",
    "shadcn": "Name `shadcn`; runs `npx shadcn@latest info` + `npx shadcn@latest ...` UNPINNED latest + network; requires shadcn project; NOTE: unpinned CLI usage conflicts with pinned policy; we have shadcn@4.23.1 in libraries/mcp. Original `shadcn-ui` separate. Reviewed; not executed.",
    "stripe-best-practices": "Doc-only; references Stripe docs; no scripts; requires Stripe keys + Stripe CLI for actual integration; NOT tested.",
    "supabase-postgres-best-practices": "Doc-only; no scripts; requires Postgres/Supabase; not tested.",
    "accessibility-and-inclusive-visualization": "Doc-only data-viz accessibility.",
    "canvas2d-data-visualization": "Doc-only Canvas2D.",
    "d3-data-visualization": "Doc-only D3.",
    "dashboards-and-real-time-visualization": "Doc-only dashboards/realtime.",
    "gantt-chart-visualization": "Doc-only Gantt.",
    "geospatial-and-cartographic-visualization": "Doc-only maps; external map data licensing must be checked per project.",
    "grammar-of-graphics-and-declarative-visualization": "Doc-only grammar-of-graphics.",
    "node-link-and-diagram-layout": "Doc-only diagram layout.",
    "react-and-nextjs-data-visualization": "Doc-only React/Next viz.",
    "reports-pdfs-and-slide-automation": "Doc-only; needs PDF/slide tooling in project.",
    "scrollytelling-and-parallax-data-visualization": "Doc-only; reduced-motion noted.",
    "statistical-and-uncertainty-visualization": "Doc-only stats.",
    "testing-data-visualizations": "Doc-only viz testing; needs test runner + browser.",
    "threejs-data-visualization": "Doc-only Three.js; needs three.js; reduced-motion.",
    "typescript-data-visualization-engineering": "Doc-only TS viz engineering.",
    "uml-and-software-architecture-visualization": "Doc-only UML.",
    "visualization-strategy-and-critique": "Doc-only.",
    "impeccable": "Apache-2.0 + NOTICE; ships scripts/impeccable launcher that downloads a self-contained binary once on first run (source not reviewable; NOT executed); `.cmd` for Windows; hardcodes `.agents/skills/impeccable/scripts` paths with skill-base-dir fallback; can install project hooks (impeccable hooks), write PRODUCT.md/DESIGN.md, pin shortcuts; references 30+; NOTE: in Antigravity global install path differs; verify launcher. PHASE-5: structure/review tested; runtime BLOCKED-for-execution.",
    "vercel-composition-patterns": "Doc-only React composition + React19; no scripts.",
    "vercel-react-best-practices": "Doc-only 64 rules; no scripts; React/Next.",
    "vercel-react-native-skills": "Doc-only; React Native required.",
    "vercel-react-view-transitions": "Doc-only; React 19 View Transitions.",
    "vercel-optimize": "Vercel-only; reads VERCEL_TOKEN/VERCEL_TEAM_ID env; calls Vercel API + `vercel` CLI; needs Vercel account + network; reads env for auth (documented); NOT tested; NOT executed. Licensed MIT.",
    "web-design-guidelines": "Doc-only UX guidelines; no scripts.",
    "animate": "Doc + RECIPES; no scripts.",
    "animation-vocabulary": "Doc glossary; no scripts.",
    "apple-design": "Doc-only.",
    "ask-sonner": "Doc-only; needs Sonner in project.",
    "break-ui": "Doc-only + renders demo toggle; needs runnable UI.",
    "choreograph": "Doc-only motion choreography.",
    "emil-design-eng": "Doc-only design-engineering.",
    "find-animation-opportunities": "Read-only proposer; no edits.",
    "fix-layout-shift": "Uses scripts/shifts.cjs + Playwright; loads pages slow; records before/after video; needs browser; NOT executed.",
    "gestures": "Doc-only.",
    "improve-animations": "Read-only audit + plans.",
    "learn-taste": "disable-model-invocation=true (user-invoked only); writes rules to DESIGN.md/project skill/lint.",
    "pick-ui-library": "disable-model-invocation=true; curated list.",
    "prototype": "disable-model-invocation=true; needs browser/visual picker; builds multiple variants.",
    "remove-animations": "Edits code to subtract only.",
    "review-animations": "disable-model-invocation=true; read-only review.",
    "playwright": "Apache-2.0 + NOTICE; needs `playwright-cli`; bundled scripts/playwright_cli.sh runs `npx --yes --package @playwright/cli playwright-cli` UNPINNED + network + NOT reviewed; NOT executed. We have @playwright/mcp@0.0.86 + Playwright chromium; prefer that. PHASE-5 partial.",
}

COMMON = ("Reviewed read-only: SKILL.md frontmatter valid + name match + no symlinks; references/scripts/databases/dependencies scanned; "
          "no pipe-to-shell, no eval/Invoke-Expression, no sudo, no rm -rf of roots, no secret exfiltration; no unreviewed vendor script executed. "
          "Reviewed!=tested; discovery in Antigravity not verified here.")


def main():
    data = json.loads(REVIEW.read_text(encoding="utf-8"))
    reviewed = approved = 0
    for row in data["skills"]:
        name = row["name"]
        src = row["source"]
        lic = SRC_LICENSE[src]
        if src == "openai-skills" and name.startswith("figma"):
            lic = "Figma Developer Terms (Beta); not permissive OSS; local use; not redistributed; requires Figma MCP + auth; https://www.figma.com/legal/developer-terms/"
        row["license"] = lic
        row["reviewer"] = REVIEWER
        notes = [COMMON, "license: " + lic]
        if name in SPECIFIC:
            notes.append(SPECIFIC[name])
        if row.get("conflictsWithOriginal"):
            notes.append("conflictsWithOriginal=true")
        if row.get("existingGlobalFolder"):
            notes.append("existingGlobalFolder=true; install will not overwrite")
        if name in NOT_APPROVED:
            notes.append("NOT_APPROVED: " + NOT_APPROVED[name])
            row["approved_for_local_activation"] = False
        else:
            row["approved_for_local_activation"] = True
            approved += 1
        row["reviewNotes"] = " | ".join(notes)
        reviewed += 1
    REVIEW.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("reviewed", reviewed, "approved", approved, "not_approved", reviewed - approved)


if __name__ == "__main__":
    main()
