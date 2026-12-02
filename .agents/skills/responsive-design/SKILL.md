---
name: responsive-design
description: "Adapt layout to available space. Activate when this capability is required by the current frontend task."
---
# Responsive Design

## Scope and activation
Adapt layout to available space. Use only when this task calls for responsive design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Start intrinsic layouts.
2. define content-driven breakpoints.
3. test 320,768,1440 widths.
4. check zoom and long content.

## Acceptance and test
- No horizontal overflow except intentional scrolling regions.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://web.dev/learn/design/
