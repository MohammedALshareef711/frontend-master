---
name: gesture-design
description: "Support pointer gestures with alternatives. Activate when this capability is required by the current frontend task."
---
# Gesture Design

## Scope and activation
Support pointer gestures with alternatives. Use only when this task calls for gesture design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define pointer thresholds.
2. handle cancellation.
3. preserve scrolling.
4. offer keyboard/button equivalent.

## Acceptance and test
- All drag actions have non-drag alternatives; no scroll traps.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html
