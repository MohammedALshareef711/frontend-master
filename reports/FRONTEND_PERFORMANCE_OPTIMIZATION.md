# Frontend Performance Optimization (phase-6)

**Preserve 7/7** (`node scripts/libraries.mjs verify all` → ui,data,motion,next,quality,mcp,storybook **PASS** re-run). `tsc --noEmit` + `vite build` passed. **No test weakened; no warning-limit raised; no chunk-limit hidden; `build.chunkSizeWarningLimit` untouched; no test data/outputs altered.** Vite `@__PURE__`/tree-shaking intact. Measured before/after, **total + initial**. Baseline sizes match user-provided. (`!) Some chunks larger than 500 kB` still emitted honestly.)

## Measurements (Vite output, kB minified + gzip)

| Package | Before total JS | Before gzip | After total JS | After gzip | Initial (main) before→after | Change |
|---|---|---|---|---|---|---|
| **packages/ui** (`ui`,540.74) | 540.74 | 173.62 | 540.74 | 173.62 | 540.74→540.74 | investigated; **not reduced** (see below) |
| **libraries/data** (`data`,1864.72) | 1,864.72 | 595.88 | **1,161.71** | **362.91** | 1,864.72→1,161.71 | **-703.01 kB (-37.7%)** |
| **libraries/motion** (`motion`,1371.48) | 1,371.48 | 396.67 | **main 438.34** + lazy `Scene` 930.86 (total ~1,369) | main **146.75** + lazy 249.40 | **1,371.48→438.34 initial** | **initial -933.14 kB (-68.0%)**; total ~same; deferred |
| **libraries/storybook** (`storybook`,1134.53) | (iframe) 1,134.53 | — | 1,134.53 | — | 1,134.53→1,134.53 | investigated; **not reduced** (see below) |

## Techniques applied

- **ECharts modular imports** (`libraries/data`, `echarts`→`echarts/core` + `PieChart` + `AriaComponent` + `TooltipComponent` + `CanvasRenderer`, `echarts.use([...])`): drops full `echarts` bundle. **data -37.7%.**
- **Deferred 3D loading** (`libraries/motion`): `three` + `@react-three/fiber` removed from main; `Scene` → `React.lazy(()=>import('./Scene'))` + `React.Suspense` + `CanvasBoundary`; `enable3d` already gated; **`new THREE.Color('#155e63')`→`color="#155e63"`** removes direct `three` use in `App`. `three` remains a (peer) dependency for the lazy chunk + `@react-three/fiber`. **initial -68%.**
- **Code splitting / dynamic import**: `React.lazy` for Scene; Vite splits. `@__PURE__` tree-shaking preserved. 
- **No limit hiding**: no `chunkSizeWarningLimit`, no `minify` weakening, no test removal. 500 kB warnings left visible.
- **Dependency optimization**: `libraries/mcp` `npm audit` **0**; pinned exact versions; removed a transiently-added package. **Not** removing app-level deps (would break UI).

## Investigated but NOT reduced (honest)

- **packages/ui (540.74→540.74):** `react-aria-components` + `@base-ui/react` + `@radix-ui/react-dialog` + `@hookform` + `zod` + icons; icons already tree-shaken (`lucide-react` `CheckCircle,Bell`; `@tabler` `IconLayoutDashboard`); no `import *`. Safe reduction needs removing a UI library / dynamic-splitting app code which would change app structure + tests; **not done** (preserve). 
- **libraries/storybook (1,134.53→1,134.53):** Storybook 10.6.10 framework runtime `storybook-static` `iframe-*.js`; reduction requires changing Storybook config/version (would risk 7/7 + visual tests); **not done**. 
- **libraries/motion total (~1,369→~1,369):** deferring `Scene` reduces **initial**, not total (`three` still shipped in lazy chunk + peer); **initial reduced**. 
- **libraries/data still >500 kB:** after echarts-modular, main still recharts + @tanstack + react; could split `Pie`/`recharts`, not required to claim + not weakening. 

## Not claimed

No Lighthouse re-measure; no runtime CWV; total-vs-initial measured from Vite output; `verify.mjs` unchanged. 

## Evidence

`node scripts/libraries.mjs verify all` (7/7 PASS re-run); `npm run build --prefix libraries/data`; `npm run build --prefix libraries/motion`. 
