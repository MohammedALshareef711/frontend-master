# UI/UX PRO MAX — TEST REPORT (phase-4)

Source: `vendor/ui-ux-pro-max` `nextlevelbuilder/ui-ux-pro-max-skill` `5b829a25718a9156c809403bc09d259ca87e89b7`, skill `.claude/skills/ui-ux-pro-max`, **MIT** + dataset provenance + bundled **@phosphor-icons/core 2.1.1 (MIT)** + **Google Fonts licenses** (`data/google-font-licenses.json`) + `data/data-provenance.json`. Reviewed read-only; **no vendor script modified**; **no network**; **no `--persist` `--force`**; outputs to `reports/ui-ux-pro-max-test/`. **TESTED.** Approved + INSTALLED + DISCOVERED. 

Tool: `python <skill>/scripts/search.py`. **Python 3.x, no external deps.** On Windows `python` (script forces UTF-8 stdout). Run from skill dir or use absolute path. 

## 1. Search engine — TESTED ✅

`python scripts/search.py "<query>" [--domain D] [--stack S] [-n N] [--json] [--full]`. BM25 over local CSVs. One dominant intent; 2–5 terms; verify domain/top result; **retry once**; if 0 results don't fabricate, fall back + say so. `--rtl`, `--rtl=full`. Auto domain detection; explicit `--domain`/`--stack`. No network. `reports/ui-ux-pro-max-test/domain-*.txt`, `stack-*.txt`, `rtl-style.txt`.

## 2. Design databases — TESTED ✅ (counts from `data/catalog-summary.json`, verifiedAt 2026-11-26)

Real local CSV/JSON, no network. sha256 snapshots recorded in catalog-summary; `data/data-provenance.json` per-record sources + SLA; `unlicensedFamiliesExcluded`; pending candidates listed.

- **styles**: 89 total / **80 searchable** / **51 active** / 29 supplemental / 9 deprecated (e.g. `data-dense-dashboard`, `glassmorphism`, `bento-box-grid`, OLED; `rtl_level` full/partial/caveats)
- **products**: 194; **palettes**: 194; **reasoningProfiles**: 194 (`ui-reasoning.csv`); product→style reasoning
- **fontPairings**: 74; **googleFonts**: 1934 (`google-fonts.csv` + `google-font-licenses.json`); license checked
- **curatedIcons**: 105 (`icons.csv`); **upstreamPhosphorIcons**: 1512 (`@phosphor-icons/core` 2.1.1 MIT)
- **uxGuidelines**: 141 (`ux-guidelines.csv`); **motionPresets**: 20 GSAP (`motion.csv`); **chartTypes**: 25 (`charts.csv`); **stacks**: 23; **stackGuidelines**: 1346
- **landing**: `landing.csv`; **reactPerformance**: `react-performance.csv`; **appInterface**: `app-interface.csv`; **google fonts domain** `google-fonts`
- `data/stacks/*.csv` 23 framework stacks

## 3. Domains (`--domain`) — TESTED ✅

`style, color, chart, landing, product, ux, typography, icons, gsap, react, web, google-fonts`. Tested: product, style, ux, color, typography, google-fonts, chart, icons, gsap, landing. Results cite **Source** + **Found** + identity + applicability. Accessibility risk + reduced-motion + contrast surfaced.

## 4. Design System generator (`--design-system`) — TESTED ✅ real run saved

Query `"arabic saas dashboard fintech"`, project `FrontendMasterTest`, output `reports/ui-ux-pro-max-test/`:
- `design-system-ascii.txt`, `design-system-markdown.md`, `design-system-ascii...`, `tokens-dtcg.json`, `tokens-css.txt`
- `persist/design-system/frontendmastertest/MASTER.md`, `tokens.json`, `pages/dashboard.md`, `preview.html`
- aggregates product/style/color/landing/typography + `ui-reasoning.csv`; returns **pattern**, **style**, **colors**, **typography**, **effects**, **anti-patterns**. Our run picked Pattern **Enterprise Gateway** + Style **Dark Mode (OLED)** etc. (Not a design we shipped; evidence of generator.)
- **Persist (Master + Overrides)**: `--persist --output-dir <root> -p Name` → `design-system/<slug>/MASTER.md` + `pages/`; `--page dashboard` → `pages/dashboard.md` (Master not overwritten); **skip-if-exists**; `--force` needs explicit auth; **not used**. Master=source of truth; page overrides; retrieval order documented. `--preview` → `preview.html` (skip-if-exists; `--force`). `--lang ar`,`--direction rtl`. 
- **Design dials**: `--variance 1-10`, `--motion 1-10` (attaches GSAP snippet), `--density 1-10`. (Available; not all combos re-asserted.)
- **Tokens**: `--tokens dtcg` (W3C DTCG `$value`/`$type`, color/font/semantic; dark resolved; `$description`) / `--tokens css` (`:root` `--color-*`,`--font-*`); `--persist` also `tokens.json` (+`tokens.css`). Validated `json.load`. **dtcg tokens tested.** 
- **Formats**: `-f ascii` / `-f markdown`, `--json`, `-n`. 
- **Note**: PowerShell `>` redirection writes UTF-16 on Windows; use `Out-File -Encoding utf8`. Tool itself emits UTF-8.

## 5. Color suggestions — TESTED ✅

`--domain color`. 194 palettes + per-product reasoning; semantic tokens recommended; contrast-4.5 + accessible pairs + reduced-motion; light/dark; `--tokens`. `references/quick-reference.md` color-dark-mode + accessible-pairs. `domain-color.txt`.

## 6. Font selection — TESTED ✅

`--domain typography`, `--domain google-fonts`. 74 pairings + 1934 Google Fonts + **license** (`google-font-licenses.json`); `unlicensedFamiliesExcluded`; pending list; variable; weights; Arabic shaping consideration; `arabic-typography`; `google-fonts` source `google-fonts`/`googlefonts`. `domain-typography.txt`, `domain-google-fonts.txt`. Not claiming fonts are downloaded/installed.

## 7. Visual styles — TESTED ✅

80 searchable styles; keywords; colors; effects; best-for; framework compat (recharts/chartjs/d3...); performance `cost|drivers`; accessibility `risk|requires`; `rtl_level`; `--rtl`. `domain-style.txt`, `rtl-style.txt`. Anti-patterns in `--design-system`. 

## 8. UX recommendations — TESTED ✅

141 guidelines; priority 1–10 table; `--domain ux`; outcome queries; reduced-motion; focus; form-error; `pro-rules.md` pre-delivery; `quick-reference.md`. `domain-ux.txt`. 

## 9. Framework support — TESTED ✅

23 stacks: react, nextjs, vue, svelte, astro, swiftui, react-native, flutter, nuxtjs, nuxt-ui, html-tailwind, shadcn, jetpack-compose, threejs, angular, laravel, javafx, wpf, winui, avalonia, uno, uwp, pyside6-qss. `--stack`. Stack detection guidance (package.json/pubsub/Swift/composer...; never assume). tested react/nextjs/html-tailwind/shadcn. `stack-*.txt`. Also recommends chart libs; not installing. 

## 10. RTL / Arabic — TESTED ✅

`--rtl`, `--rtl=full`, `--direction rtl`, `--lang ar`; `rtl_level` full/partial/caveats; mirrorable alternative; Arabic fonts + shaping; `arabic-rtl-design`,`bidirectional-layout`,`arabic-typography`. `rtl-style.txt`. (Not a full Arabic page render.) 

## Vendor self-tests — TESTED ✅

`python -m unittest discover -s tests` in `.claude/skills/ui-ux-pro-max/scripts` → **252 tests OK** (35s). `scripts/validate_data.py`, `scripts/tests/fixtures`, relevance baselines. `scripts/preview.py`. 

## My structural test — TESTED ✅

`scripts/validate_skills.py` → `ui-ux-pro-max` ok; `scripts/` + `data/` + `references/` present; no symlinks; no dangerous patterns; MIT. `approved external 53/58` baseline + `ui-ux-pro-max` ok. 

## Honest scope / not claimed

- No image-gen; `design` sub-skill's **logo/CIP/icon AI generation needs GEMINI_API_KEY/MUAPI/UBERLLM + `pip install google-genai pillow` + network** — **not tested**, marked separately. Core `ui-ux-pro-max` + `design` search + `design-system` + `ui-styling` + `brand` + `banner-design` tested structurally; `ui-ux-pro-max` feature-tested. 
- `ui-styling` `shadcn_add.py` invokes shadcn CLI + network; **not executed**; `scripts/requirements.txt`. 
- `design-system`/`brand` sibling `../<skill>` paths assume bundled siblings. 
- No `--force`; no `--persist` overwrite; no `npx shadcn@latest`. No private data in queries. 
- Did not verify generated `preview.html` renders pixel-perfect in a browser (file exists; not screenshot-tested). 
- `agy` live discovery separate. 

## Artifacts

`reports/ui-ux-pro-max-test/**`, `reports/vendor-scan.local.json`, `reports/skill-validation.local.json`. 
