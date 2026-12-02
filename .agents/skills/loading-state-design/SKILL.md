---
name: loading-state-design
description: "Keep loading states stable and informative. Activate when this capability is required by the current frontend task."
---
# Loading State Design

## Scope and activation
Keep loading states stable and informative. Use only when this task calls for loading state design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Choose skeleton or progress by duration.
2. reserve dimensions.
3. announce status.
4. add timeout and cancellation.

## Acceptance and test
- No layout shift; loading does not trap focus; error recovery available.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html
