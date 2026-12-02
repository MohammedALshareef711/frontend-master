---
name: internationalization-testing
description: "Verify language and direction changes. Activate when this capability is required by the current frontend task."
---
# Internationalization Testing

## Scope and activation
Verify language and direction changes. Use only when this task calls for internationalization testing. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Test locale switch, pseudo-locales, mixed text and long names.
2. check focus and persisted preferences.

## Acceptance and test
- No missing keys, clipping or direction regressions.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/International/
