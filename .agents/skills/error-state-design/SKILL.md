---
name: error-state-design
description: "Enable recovery from failures. Activate when this capability is required by the current frontend task."
---
# Error State Design

## Scope and activation
Enable recovery from failures. Use only when this task calls for error state design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Classify field, network and permission errors.
2. use actionable copy.
3. preserve user work.
4. add retry and safe diagnostics.

## Acceptance and test
- Failure path tested; no sensitive details in UI; retry works.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html
