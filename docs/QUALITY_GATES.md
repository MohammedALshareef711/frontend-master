# Quality gates

- `python scripts/toolkit.py validate`: original skill structure and registry.
- `python tests/test_toolkit.py` and `python tests/test_vendor_activation.py`: local installation, collision protection and server checks.
- `python scripts/vendor.py verify`: seven pinned checkouts and selected paths.
- `python scripts/validate_design.py`: token contrast (not full WCAG).
- `python tests/browser_test.py`: local demo behavior and width checks.
- `node scripts/libraries.mjs verify all`: build/test individual library profiles.
- Manual audit: keyboard, screen readers, visible focus, real zoom, touch, bidi and reduced motion; capture findings and acceptance.
- Performance: run Lighthouse against production URLs and distinguish lab metrics from field data. Targets: LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 where applicable. Never claim passing until measured.
