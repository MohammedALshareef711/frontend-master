---
name: mobile-first-design
description: "Prioritize touch and narrow screens. Activate when this capability is required by the current frontend task."
---
# Mobile First Design

## Scope and activation
Prioritize touch and narrow screens. Use only when this task calls for mobile first design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Map core mobile tasks.
2. stack content logically.
3. size touch targets.
4. avoid hover-only controls.

## Acceptance and test
- Primary flow works at 320px and touch input.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://web.dev/learn/design/
