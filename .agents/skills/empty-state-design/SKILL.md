---
name: empty-state-design
description: "Help users when data is absent. Activate when this capability is required by the current frontend task."
---
# Empty State Design

## Scope and activation
Help users when data is absent. Use only when this task calls for empty state design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Classify first-use, no-results and permission cases.
2. explain reason.
3. give relevant action.
4. avoid fake data.

## Acceptance and test
- Empty state says what happened and how to proceed.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.nngroup.com/articles/empty-state-interface-design/
