---
name: frontend-final-acceptance
description: "Decide whether a frontend release is ready. Activate when this capability is required by the current frontend task."
---
# Frontend Final Acceptance

## Scope and activation
Decide whether a frontend release is ready. Use only when this task calls for frontend final acceptance. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Review requirements and test evidence.
2. inspect UI at supported widths.
3. classify blockers and known limits.
4. verify deployment instructions.

## Acceptance and test
- Acceptance matrix has evidence for every claim; no unresolved critical issues.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/TR/WCAG22/
