---
name: responsive-testing
description: "Verify layout across widths. Activate when this capability is required by the current frontend task."
---
# Responsive Testing

## Scope and activation
Verify layout across widths. Use only when this task calls for responsive testing. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Create viewport matrix.
2. exercise navigation and forms.
3. measure overflow.
4. capture evidence.

## Acceptance and test
- 320/768/1440 and zoom tested; known exceptions explicit.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://playwright.dev/docs/emulation
