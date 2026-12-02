---
name: accessibility-engineering
description: "Build accessible interactions. Activate when this capability is required by the current frontend task."
---
# Accessibility Engineering

## Scope and activation
Build accessible interactions. Use only when this task calls for accessibility engineering. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Use native elements first.
2. verify names, roles and states.
3. support keyboard.
4. test automated and manual access.

## Acceptance and test
- Keyboard flow and focus visible; limitations documented.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/ARIA/apg/
