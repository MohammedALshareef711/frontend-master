---
name: usability-engineering
description: "Measure task completion and reduce friction. Activate when this capability is required by the current frontend task."
---
# Usability Engineering

## Scope and activation
Measure task completion and reduce friction. Use only when this task calls for usability engineering. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define task scenarios.
2. observe completion and errors.
3. classify severity.
4. retest fixes.

## Acceptance and test
- Metrics and observations reported separately; critical tasks recoverable.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.nngroup.com/articles/usability-101-introduction-to-usability/
