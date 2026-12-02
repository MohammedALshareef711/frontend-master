---
name: visual-polish
description: "Fix visual inconsistencies before shipping. Activate when this capability is required by the current frontend task."
---
# Visual Polish

## Scope and activation
Fix visual inconsistencies before shipping. Use only when this task calls for visual polish. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Capture baseline screens.
2. check edge alignment, spacing and icon sizes.
3. correct state styling.
4. compare screenshots.

## Acceptance and test
- No unexplained token deviations; before/after evidence exists.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://playwright.dev/docs/test-snapshots
