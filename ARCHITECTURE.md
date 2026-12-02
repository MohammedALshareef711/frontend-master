# Architecture

`.agents/skills` is the canonical original skill store. `SKILLS_REGISTRY.json` indexes skills. `SOURCES.json` lists external sources; ignored `upstream/` stages clones for review. `design-system/tokens` contains CSS/JSON variables. `showcases` is a dependency-free browser prototype lab, not independent React applications. Scripts use Python standard library; browser tests require Playwright. Use isolated dependency installations for future React projects.
