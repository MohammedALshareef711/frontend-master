---
name: browser-testing
description: "Verify behavior across browser engines. Activate when this capability is required by the current frontend task."
---
# Browser Testing

## Scope and activation
Verify behavior across browser engines. Use only when this task calls for browser testing. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Run Chromium, Firefox and WebKit if available.
2. record versions.
3. compare supported features.
4. triage differences.

## Acceptance and test
- Results reported per engine; unavailable engines not counted as pass.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://playwright.dev/docs/browsers
