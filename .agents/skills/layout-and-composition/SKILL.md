---
name: layout-and-composition
description: "Organize content with grid and whitespace. Activate when this capability is required by the current frontend task."
---
# Layout And Composition

## Scope and activation
Organize content with grid and whitespace. Use only when this task calls for layout and composition. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Map content groups.
2. select grid and container.
3. use intrinsic sizing and logical gaps.
4. inspect narrow and wide layouts.

## Acceptance and test
- No accidental overflow; aligned edges; meaningful whitespace.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout
