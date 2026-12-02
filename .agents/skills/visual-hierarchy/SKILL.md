---
name: visual-hierarchy
description: "Clarify visual priority. Activate when this capability is required by the current frontend task."
---
# Visual Hierarchy

## Scope and activation
Clarify visual priority. Use only when this task calls for visual hierarchy. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Rank tasks.
2. align emphasis using scale, weight and spacing.
3. reduce secondary noise.
4. compare reading order.

## Acceptance and test
- One primary action per task; logical heading and DOM order.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
