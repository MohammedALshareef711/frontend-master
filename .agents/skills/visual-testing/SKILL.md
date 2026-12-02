---
name: visual-testing
description: "Detect unintended screenshot changes. Activate when this capability is required by the current frontend task."
---
# Visual Testing

## Scope and activation
Detect unintended screenshot changes. Use only when this task calls for visual testing. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Pin viewport and fonts.
2. use deterministic fixtures.
3. capture reference.
4. review diffs before approving.

## Acceptance and test
- Artifacts and threshold documented; no blind baseline updates.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://playwright.dev/docs/test-snapshots
